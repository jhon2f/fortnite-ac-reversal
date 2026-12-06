# Devirtualized pseudocode — chain bdll_18039d56f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039d56f` |
| seed | `0xae8c138fa7cdab92` |
| insns_emulated | `3468` |
| expected_insns | `1002` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xba55b3fbcac310d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 979 |
| raw mem_writes | 6097 |
| stmts after lifting | 2452 |
| constant-only writes before fold | 1277 |
| constant-only writes after fold  | 1277 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 663 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0xba55b3fbcac2fe6e
   rcx = 0x0
   rdx = 0x0
   r12 = 0x28177c96e4b9632e
   r13 = 0x106654a6309c4588
   rsp = 0x7fff001fef78
   rip = 0xba55b3fbcac310d4
```

## CSE common sub-expressions

```
    t1 = (v3444 + v3042)
    t2 = (v3695 ^ v3693)
    t3 = (v3699 * v3693)
    t4 = (v3710 >> 0x3c)
    t5 = (v3719 >> 0x20)
    t6 = (v3721 >> (zext<64>(extract<7:0>(v3712)) & 0x3f))
    t7 = (v3728 ^ v3706)
    t8 = (v3755 * v3693)
    t9 = (v3768 ^ v3766)
   t10 = (v3772 * v3766)
   t11 = (v3783 >> 0x3c)
   t12 = (v3792 >> 0x20)
   t13 = (v3794 >> (zext<64>(extract<7:0>(v3785)) & 0x3f))
   t14 = (v3801 ^ v3779)
   t15 = (v3808 * v3766)
   t16 = (v3815 ^ v3762)
   t17 = (v3826 ^ v3819)
   t18 = (v3850 ^ v3848)
   t19 = (v3852 * v3848)
   t20 = (v3863 >> 0x3c)
   t21 = (v3872 >> 0x20)
   t22 = (v3874 >> (zext<64>(extract<7:0>(v3865)) & 0x3f))
   t23 = (v3881 ^ v3859)
   t24 = (v3888 * v3848)
   t25 = (v3895 ^ v3762)
   t26 = (v3908 ^ v3906)
   t27 = (v3923 * v3906)
   t28 = (v3934 >> 0x3c)
   t29 = (v3943 >> 0x20)
   t30 = (v3945 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t31 = (v3959 ^ v3899)
   t32 = (v3952 ^ v3930)
   t33 = (v3981 * v3906)
   t34 = (v3988 ^ v3762)
   t35 = (v3999 ^ v3992)
   t36 = (v4085 | v3835)
   t37 = (v4087 | v4008)
   t38 = concat(0x0, ((v4106 == 1) ? 0x1 : 0x0))
   t39 = (v4112 ^ v4110)
   t40 = (v4114 * v4110)
   t41 = (v4125 >> 0x3c)
   t42 = (v4134 >> 0x20)
   t43 = (v4136 >> (zext<64>(extract<7:0>(v4127)) & 0x3f))
   t44 = (v4143 ^ v4121)
   t45 = (v4150 * v4110)
   t46 = (v4157 ^ v3762)
   t47 = (v4187 - v4179)
   t48 = (v4197 + v4189)
   t49 = zext<?>(v4209)
   t50 = (v4199 * v4210)
   t51 = (v4228 + v4179)
   t52 = (v4286 - v4232)
   t53 = (v4306 ^ v4304)
   t54 = (v4308 * v4304)
   t55 = (v4319 >> 0x3c)
   t56 = (v4328 >> 0x20)
   t57 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t58 = (v4359 - v4344)
   t59 = (v4337 ^ v4315)
   t60 = (v4371 * v4304)
   t61 = (v4384 ^ v4382)
   t62 = (v4386 * v4382)
   t63 = (v4397 >> 0x3c)
   t64 = (v4406 >> 0x20)
   t65 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t66 = (v4415 ^ v4393)
   t67 = (v4422 * v4382)
   t68 = (v4378 ^ v4429)
   t69 = (v4501 ^ v4494)
   t70 = concat(0x7fff001fee, ((v4508 == 1) ? 0x1 : 0x0))
   t71 = (v4529 ^ v4527)
   t72 = (v4531 * v4527)
   t73 = (v4542 >> 0x3c)
   t74 = (v4551 >> 0x20)
   t75 = (v4553 >> (zext<64>(extract<7:0>(v4544)) & 0x3f))
   t76 = (v4560 ^ v4538)
   t77 = (v4567 * v4527)
   t78 = (v4574 ^ v4429)
   t79 = (v4585 ^ v4578)
   t80 = concat(extract<63:8>(v3910), ((v4592 == 1) ? 0x1 : 0x0))
   t81 = (v4613 ^ v4611)
   t82 = (v4626 * v4611)
   t83 = (v4637 >> 0x3c)
   t84 = (v4646 >> 0x20)
   t85 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
   t86 = (v4655 ^ v4633)
   t87 = (v4662 * v4611)
   t88 = (v4669 ^ v4429)
   t89 = (v4680 ^ v4673)
   t90 = concat(extract<63:8>(v4477), ((v4687 == 1) ? 0x1 : 0x0))
   t91 = (v4708 ^ v4706)
   t92 = (v4710 * v4706)
   t93 = (v4721 >> 0x3c)
   t94 = (v4730 >> 0x20)
   t95 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t96 = (v4739 ^ v4717)
   t97 = (v4746 * v4706)
   t98 = (v4753 ^ v4429)
   t99 = (v4775 - v4232)
  t100 = (v4785 - v4481)
  t101 = (v4845 + v4793)
  t102 = zext<?>(v4919)
  t103 = concat(extract<63:8>(v4920), (((v4592 == 1) ? 0x1 : 0x0) & ((v4508 == 1) ? 0x1 : 0x0)))
  t104 = concat(extract<63:8>(v4920), ((((v4592 == 1) ? 0x1 : 0x0) & ((v4508 == 1) ? 0x1 : 0x0)) & ((v4687 == 1) ? 0x1 : 0x0)))
  t105 = zext<?>(v4937)
  t106 = zext<?>(v4942)
  t107 = (v4847 * v4943)
  t108 = (v5435 - v4232)
  t109 = (v5452 - v5460)
  t110 = (v5462 - v4961)
  t111 = (v5478 + v5470)
  t112 = (v4232 + v5148)
  t113 = (v5496 + v5460)
  t114 = (v5504 + v4961)
  t115 = (v5520 + v5512)
  t116 = (v5522 + v5539)
  t117 = (v5572 * v5574)
  t118 = (v5574 + v5580)
  t119 = (v5582 + v5568)
  t120 = (v5624 | v4210)
  t121 = (v5638 * v5590)
  t122 = (v5576 - v5640)
  t123 = (v5598 + v5644)
  t124 = (v5652 * v5666)
  t125 = (v5590 - v5668)
  t126 = (v5672 - v5640)
  t127 = (v5640 + v5662)
  t128 = (v5688 + v5668)
  t129 = (v5704 + v5696)
  t130 = (v5706 + v5714)
  t131 = (v5746 - v5739)
  t132 = (v5756 + v5748)
  t133 = (v5766 | v3828)
  t134 = (v5768 | v3961)
  t135 = concat(extract<63:8>(v5788), ((v5793 == 0) ? 0x1 : 0x0))
  t136 = concat(extract<63:8>(v5788), (((v5793 == 0) ? 0x1 : 0x0) & 0x4))
  t137 = (v5543 | v5666)
  t138 = (v5608 | v5813)
  t139 = zext<?>(v5828)
  t140 = (v5820 | v5829)
  t141 = (v5831 * v5758)
  t142 = (v5844 + v5838)
  t143 = (v5900 * v3446)
  t144 = (v6052 & v5213)
  t145 = (v6054 + v6054)
  t146 = (v6044 + v5213)
  t147 = (v6069 - v6061)
  t148 = (v5213 >> 0x22)
  t149 = zext<?>(v6101)
  t150 = (v6081 & v6109)
  t151 = (v6071 & v6109)
  t152 = (v6083 >> 0x23)
  t153 = zext<?>(v6147)
  t154 = (v6073 & v6109)
  t155 = zext<?>(v6171)
  t156 = (v6172 << 0x23)
  t157 = (v6180 + v6156)
  t158 = (v6195 - v5951)
  t159 = (v6187 + v6197)
  t160 = (v5951 + v2929)
  t161 = (v6213 + v6221)
  t162 = (v6256 * v6258)
  t163 = (v6252 + v6258)
  t164 = (v6258 - v6248)
  t165 = (v6348 * v4210)
  t166 = (v6260 - v6326)
  t167 = (v6360 + v6334)
  t168 = (v6368 - v6356)
  t169 = (v6388 | v4464)
  t170 = (v6284 - v6326)
  t171 = (v6397 - v6356)
  t172 = (v6413 * v6390)
  t173 = (v6425 - v6326)
  t174 = (v6427 + v6334)
  t175 = (v6457 - v6356)
  t176 = (v6449 + v6356)
  t177 = (v6475 - v6421)
  t178 = (v6483 + v6421)
  t179 = (v6499 + v6507)
  t180 = (v6528 - v6521)
  t181 = (v6538 + v6530)
  t182 = (v5813 | v5631)
  t183 = (v6548 * v6540)
  t184 = (v6561 + v6555)
  t185 = (v6732 * v6756)
  t186 = (v6696 - v6758)
  t187 = (v6740 - v6758)
  t188 = (v6712 - v6758)
  t189 = (v6748 + v6758)
  t190 = (v6808 - v6826)
  t191 = (v6800 - v6826)
  t192 = (v6816 + v6826)
  t193 = (v6830 * v4943)
  t194 = (v6838 - v6854)
  t195 = (v6846 + v6854)
  t196 = (v6866 + v6874)
  t197 = concat(extract<63:8>(v6758), ((v4687 == 1) ? 0x1 : 0x0))
  t198 = concat(extract<63:8>(v6758), (((v4687 == 1) ? 0x1 : 0x0) & ((v4592 == 1) ? 0x1 : 0x0)))
  t199 = concat(extract<63:8>(v6758), ((((v4687 == 1) ? 0x1 : 0x0) & ((v4592 == 1) ? 0x1 : 0x0)) & ((v4508 == 1) ? 0x1 : 0x0)))
  t200 = zext<?>(v6945)
  t201 = zext<?>(v6950)
  t202 = (v7105 | v4587)
  t203 = (v7107 | v4503)
  t204 = concat(extract<63:8>(v7184), ((v7119 == 0) ? 0x1 : 0x0))
  t205 = zext<?>(v7240)
  t206 = (v7241 | v6225)
  t207 = (v7250 * v7243)
  t208 = (v7256 + v7252)
  t209 = (v7321 + v4161)
  t210 = (v7323 + v7335)
  t211 = (v7343 * v6756)
  t212 = (v7351 + v7313)
  t213 = (v7363 - v7355)
  t214 = (v7373 + v7365)
  t215 = (v7395 - v7387)
  t216 = (v7405 + v7387)
  t217 = (v7397 * v7415)
  t218 = (v7407 + v7417)
  t219 = (v7478 * v7415)
  t220 = (v7488 + v7496)
  t221 = (v7545 + v4757)
  t222 = (v7563 - v7571)
  t223 = (v7583 + v7575)
  t224 = (v7585 * v7415)
  t225 = (v7603 + v7611)
  t226 = (v7712 * v7695)
  t227 = (v7702 - v7720)
  t228 = (v7732 + v7724)
  t229 = (v7724 - v7742)
  t230 = (v7754 + v7746)
  t231 = (v7756 * v7415)
  t232 = (v7746 - v7764)
  t233 = (v7776 + v7768)
  t234 = (v7798 + v7720)
  t235 = (v7806 + v7742)
  t236 = (v7814 + v7764)
  t237 = (v7822 + v7786)
  t238 = (v7838 + v7830)
  t239 = (v7840 + v5545)
  t240 = (v8085 * v8083)
  t241 = (v8091 >> 0x20)
  t242 = (v8100 >> 0x3c)
  t243 = (v8093 >> (zext<64>(extract<7:0>(v8102)) & 0x3f))
  t244 = (v8109 ^ v8087)
  t245 = (v8116 * v8083)
  t246 = (v8123 ^ v8075)
  t247 = (v8134 * v8127)
  t248 = -(v8136)
  t249 = (v8152 * v8127)
  t250 = -(v8154)
  t251 = (v8081 * v8127)
  t252 = -(v8170)
  t253 = (v8186 * v8127)
  t254 = (v8192 ^ v8075)
  t255 = (v8194 ^ v8188)
  t256 = (v8079 * v8127)
  t257 = (v8212 - v8208)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2050)
  t266 = extract<55:48>(v2050)
  t267 = extract<47:40>(v2050)
  t268 = extract<39:32>(v2050)
  t269 = extract<31:24>(v2050)
  t270 = extract<23:16>(v2050)
  t271 = extract<15:8>(v2050)
  t272 = extract<63:56>(v2056)
  t273 = extract<55:48>(v2056)
  t274 = extract<47:40>(v2056)
  t275 = extract<39:32>(v2056)
  t276 = extract<31:24>(v2056)
  t277 = extract<23:16>(v2056)
  t278 = extract<15:8>(v2056)
  t279 = extract<63:56>(v2048)
  t280 = extract<55:48>(v2048)
  t281 = extract<47:40>(v2048)
  t282 = extract<39:32>(v2048)
  t283 = extract<31:24>(v2048)
  t284 = extract<23:16>(v2048)
  t285 = extract<15:8>(v2048)
  t286 = extract<63:56>(v2049)
  t287 = extract<55:48>(v2049)
  t288 = extract<47:40>(v2049)
  t289 = extract<39:32>(v2049)
  t290 = extract<31:24>(v2049)
  t291 = extract<23:16>(v2049)
  t292 = extract<15:8>(v2049)
  t293 = extract<63:56>(v2055)
  t294 = extract<55:48>(v2055)
  t295 = extract<47:40>(v2055)
  t296 = extract<39:32>(v2055)
  t297 = extract<31:24>(v2055)
  t298 = extract<23:16>(v2055)
  t299 = extract<15:8>(v2055)
  t300 = extract<63:56>(v2054)
  t301 = extract<55:48>(v2054)
  t302 = extract<47:40>(v2054)
  t303 = extract<39:32>(v2054)
  t304 = extract<31:24>(v2054)
  t305 = extract<23:16>(v2054)
  t306 = extract<15:8>(v2054)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2247)
  t315 = extract<55:48>(v2247)
  t316 = extract<47:40>(v2247)
  t317 = extract<39:32>(v2247)
  t318 = extract<31:24>(v2247)
  t319 = extract<23:16>(v2247)
  t320 = extract<15:8>(v2247)
  t321 = extract<63:56>(v2058)
  t322 = extract<55:48>(v2058)
  t323 = extract<47:40>(v2058)
  t324 = extract<39:32>(v2058)
  t325 = extract<31:24>(v2058)
  t326 = extract<23:16>(v2058)
  t327 = extract<15:8>(v2058)
  t328 = extract<63:56>(v2053)
  t329 = extract<55:48>(v2053)
  t330 = extract<47:40>(v2053)
  t331 = extract<39:32>(v2053)
  t332 = extract<31:24>(v2053)
  t333 = extract<23:16>(v2053)
  t334 = extract<15:8>(v2053)
  t335 = extract<63:56>(v2057)
  t336 = extract<55:48>(v2057)
  t337 = extract<47:40>(v2057)
  t338 = extract<39:32>(v2057)
  t339 = extract<31:24>(v2057)
  t340 = extract<23:16>(v2057)
  t341 = extract<15:8>(v2057)
  t342 = extract<63:56>(v3446)
  t343 = extract<55:48>(v3446)
  t344 = extract<47:40>(v3446)
  t345 = extract<39:32>(v3446)
  t346 = extract<31:24>(v3446)
  t347 = extract<23:16>(v3446)
  t348 = extract<15:8>(v3446)
  t349 = extract<63:56>(v3828)
  t350 = extract<55:48>(v3828)
  t351 = extract<47:40>(v3828)
  t352 = extract<39:32>(v3828)
  t353 = extract<31:24>(v3828)
  t354 = extract<23:16>(v3828)
  t355 = extract<15:8>(v3828)
  t356 = extract<63:56>(v3770)
  t357 = extract<55:48>(v3770)
  t358 = extract<47:40>(v3770)
  t359 = extract<39:32>(v3770)
  t360 = extract<31:24>(v3770)
  t361 = extract<23:16>(v3770)
  t362 = extract<15:8>(v3770)
  t363 = extract<63:56>(v3961)
  t364 = extract<55:48>(v3961)
  t365 = extract<47:40>(v3961)
  t366 = extract<39:32>(v3961)
  t367 = extract<31:24>(v3961)
  t368 = extract<23:16>(v3961)
  t369 = extract<15:8>(v3961)
  t370 = extract<63:56>(v4001)
  t371 = extract<55:48>(v4001)
  t372 = extract<47:40>(v4001)
  t373 = extract<39:32>(v4001)
  t374 = extract<31:24>(v4001)
  t375 = extract<23:16>(v4001)
  t376 = extract<15:8>(v4001)
  t377 = extract<63:56>(v4161)
  t378 = extract<55:48>(v4161)
  t379 = extract<47:40>(v4161)
  t380 = extract<39:32>(v4161)
  t381 = extract<31:24>(v4161)
  t382 = extract<23:16>(v4161)
  t383 = extract<15:8>(v4161)
  t384 = (extract<31:0>(v4108) & 0x1)
  t385 = extract<63:56>(v4210)
  t386 = extract<55:48>(v4210)
  t387 = extract<47:40>(v4210)
  t388 = extract<39:32>(v4210)
  t389 = extract<31:24>(v4209)
  t390 = extract<23:16>(v4209)
  t391 = extract<15:8>(v4209)
  t392 = extract<63:56>(v4477)
  t393 = extract<55:48>(v4477)
  t394 = extract<47:40>(v4477)
  t395 = extract<39:32>(v4477)
  t396 = extract<31:24>(v4477)
  t397 = extract<23:16>(v4477)
  t398 = extract<15:8>(v4477)
  t399 = extract<63:56>(v4503)
  t400 = extract<55:48>(v4503)
  t401 = extract<47:40>(v4503)
  t402 = extract<39:32>(v4503)
  t403 = extract<31:24>(v4503)
  t404 = extract<23:16>(v4503)
  t405 = extract<15:8>(v4503)
  t406 = ((v4508 == 1) ? 0x1 : 0x0)
  t407 = extract<63:56>(v4587)
  t408 = extract<55:48>(v4587)
  t409 = extract<47:40>(v4587)
  t410 = extract<39:32>(v4587)
  t411 = extract<31:24>(v4587)
  t412 = extract<23:16>(v4587)
  t413 = extract<15:8>(v4587)
  t414 = ((v4592 == 1) ? 0x1 : 0x0)
  t415 = extract<63:56>(v4302)
  t416 = extract<55:48>(v4302)
  t417 = extract<47:40>(v4302)
  t418 = extract<39:32>(v4302)
  t419 = extract<31:24>(v4302)
  t420 = extract<23:16>(v4302)
  t421 = extract<15:8>(v4302)
  t422 = extract<63:56>(v4682)
  t423 = extract<55:48>(v4682)
  t424 = extract<47:40>(v4682)
  t425 = extract<39:32>(v4682)
  t426 = extract<31:24>(v4682)
  t427 = extract<23:16>(v4682)
  t428 = extract<15:8>(v4682)
  t429 = ((v4687 == 1) ? 0x1 : 0x0)
  t430 = extract<63:56>(v4757)
  t431 = extract<55:48>(v4757)
  t432 = extract<47:40>(v4757)
  t433 = extract<39:32>(v4757)
  t434 = extract<31:24>(v4757)
  t435 = extract<23:16>(v4757)
  t436 = extract<15:8>(v4757)
  t437 = extract<31:0>(v4605)
  t438 = ((((v4592 == 1) ? 0x1 : 0x0) & ((v4508 == 1) ? 0x1 : 0x0)) & ((v4687 == 1) ? 0x1 : 0x0))
  t439 = zext<?>(v4936)
  t440 = (v4937 & 0x1)
  t441 = extract<63:56>(v4943)
  t442 = extract<55:48>(v4943)
  t443 = extract<47:40>(v4943)
  t444 = extract<39:32>(v4943)
  t445 = extract<31:24>(v4942)
  t446 = extract<23:16>(v4942)
  t447 = extract<15:8>(v4942)
  t448 = extract<63:56>(v5161)
  t449 = extract<55:48>(v5161)
  t450 = extract<47:40>(v5161)
  t451 = extract<39:32>(v5161)
  t452 = extract<31:24>(v5161)
  t453 = extract<23:16>(v5161)
  t454 = extract<15:8>(v5161)
  t455 = extract<63:56>(v5187)
  t456 = extract<55:48>(v5187)
  t457 = extract<47:40>(v5187)
  t458 = extract<39:32>(v5187)
  t459 = extract<31:24>(v5187)
  t460 = extract<23:16>(v5187)
  t461 = extract<15:8>(v5187)
  t462 = extract<63:56>(v5200)
  t463 = extract<55:48>(v5200)
  t464 = extract<47:40>(v5200)
  t465 = extract<39:32>(v5200)
  t466 = extract<31:24>(v5200)
  t467 = extract<23:16>(v5200)
  t468 = extract<15:8>(v5200)
  t469 = extract<63:56>(v5545)
  t470 = extract<55:48>(v5545)
  t471 = extract<47:40>(v5545)
  t472 = extract<39:32>(v5545)
  t473 = extract<31:24>(v5545)
  t474 = extract<23:16>(v5545)
  t475 = extract<15:8>(v5545)
  t476 = extract<63:56>(v5718)
  t477 = extract<55:48>(v5718)
  t478 = extract<47:40>(v5718)
  t479 = extract<39:32>(v5718)
  t480 = extract<31:24>(v5718)
  t481 = extract<23:16>(v5718)
  t482 = extract<15:8>(v5718)
  t483 = (((v5793 == 0) ? 0x1 : 0x0) & 0x4)
  t484 = zext<?>(v5827)
  t485 = extract<63:56>(v5852)
  t486 = extract<55:48>(v5852)
  t487 = extract<47:40>(v5852)
  t488 = extract<39:32>(v5852)
  t489 = extract<31:24>(v5852)
  t490 = extract<23:16>(v5852)
  t491 = extract<15:8>(v5852)
  t492 = (extract<31:0>(v6085) & 0x122e10a9)
  t493 = (v6118 - v6111)
  t494 = ((0x9170854 + extract<31:0>(v6125)) + zext<?>(v6141))
  t495 = (v6118 - v6156)
  t496 = (v6147 - (v6101 + zext<?>(v6165)))
  t497 = extract<63:56>(v6227)
  t498 = extract<55:48>(v6227)
  t499 = extract<47:40>(v6227)
  t500 = extract<39:32>(v6227)
  t501 = extract<31:24>(v6227)
  t502 = extract<23:16>(v6227)
  t503 = extract<15:8>(v6227)
  t504 = extract<63:56>(v6569)
  t505 = extract<55:48>(v6569)
  t506 = extract<47:40>(v6569)
  t507 = extract<39:32>(v6569)
  t508 = extract<31:24>(v6569)
  t509 = extract<23:16>(v6569)
  t510 = extract<15:8>(v6569)
  t511 = ((((v4687 == 1) ? 0x1 : 0x0) & ((v4592 == 1) ? 0x1 : 0x0)) & ((v4508 == 1) ? 0x1 : 0x0))
  t512 = zext<?>(v6944)
  t513 = (v6945 & 0x1)
  t514 = extract<63:56>(v7121)
  t515 = extract<55:48>(v7121)
  t516 = extract<47:40>(v7121)
  t517 = extract<39:32>(v7121)
  t518 = extract<31:24>(v7121)
  t519 = extract<23:16>(v7121)
  t520 = extract<15:8>(v7121)
  t521 = extract<63:56>(v7134)
  t522 = extract<55:48>(v7134)
  t523 = extract<47:40>(v7134)
  t524 = extract<39:32>(v7134)
  t525 = extract<31:24>(v7134)
  t526 = extract<23:16>(v7134)
  t527 = extract<15:8>(v7134)
  t528 = extract<63:56>(v7147)
  t529 = extract<55:48>(v7147)
  t530 = extract<47:40>(v7147)
  t531 = extract<39:32>(v7147)
  t532 = extract<31:24>(v7147)
  t533 = extract<23:16>(v7147)
  t534 = extract<15:8>(v7147)
  t535 = extract<63:56>(v7160)
  t536 = extract<55:48>(v7160)
  t537 = extract<47:40>(v7160)
  t538 = extract<39:32>(v7160)
  t539 = extract<31:24>(v7160)
  t540 = extract<23:16>(v7160)
  t541 = extract<15:8>(v7160)
  t542 = extract<63:56>(v6511)
  t543 = extract<55:48>(v6511)
  t544 = extract<47:40>(v6511)
  t545 = extract<39:32>(v6511)
  t546 = extract<31:24>(v6511)
  t547 = extract<23:16>(v6511)
  t548 = extract<15:8>(v6511)
  t549 = extract<63:56>(v7184)
  t550 = extract<55:48>(v7184)
  t551 = extract<47:40>(v7184)
  t552 = extract<39:32>(v7184)
  t553 = extract<31:24>(v7184)
  t554 = extract<23:16>(v7184)
  t555 = extract<15:8>(v7184)
  t556 = extract<63:56>(v6878)
  t557 = extract<55:48>(v6878)
  t558 = extract<47:40>(v6878)
  t559 = extract<39:32>(v6878)
  t560 = extract<31:24>(v6878)
  t561 = extract<23:16>(v6878)
  t562 = extract<15:8>(v6878)
  t563 = ((v7119 == 0) ? 0x1 : 0x0)
  t564 = zext<?>(v7239)
  t565 = extract<63:56>(v7421)
  t566 = extract<55:48>(v7421)
  t567 = extract<47:40>(v7421)
  t568 = extract<39:32>(v7421)
  t569 = extract<31:24>(v7421)
  t570 = extract<23:16>(v7421)
  t571 = extract<15:8>(v7421)
  t572 = extract<63:56>(v7500)
  t573 = extract<55:48>(v7500)
  t574 = extract<47:40>(v7500)
  t575 = extract<39:32>(v7500)
  t576 = extract<31:24>(v7500)
  t577 = extract<23:16>(v7500)
  t578 = extract<15:8>(v7500)
  t579 = extract<63:56>(v7615)
  t580 = extract<55:48>(v7615)
  t581 = extract<47:40>(v7615)
  t582 = extract<39:32>(v7615)
  t583 = extract<31:24>(v7615)
  t584 = extract<23:16>(v7615)
  t585 = extract<15:8>(v7615)
  t586 = extract<63:56>(v7904)
  t587 = extract<55:48>(v7904)
  t588 = extract<47:40>(v7904)
  t589 = extract<39:32>(v7904)
  t590 = extract<31:24>(v7904)
  t591 = extract<23:16>(v7904)
  t592 = extract<15:8>(v7904)
  t593 = extract<63:56>(v7908)
  t594 = extract<55:48>(v7908)
  t595 = extract<47:40>(v7908)
  t596 = extract<39:32>(v7908)
  t597 = extract<31:24>(v7908)
  t598 = extract<23:16>(v7908)
  t599 = extract<15:8>(v7908)
  t600 = extract<63:56>(v7928)
  t601 = extract<55:48>(v7928)
  t602 = extract<47:40>(v7928)
  t603 = extract<39:32>(v7928)
  t604 = extract<31:24>(v7928)
  t605 = extract<23:16>(v7928)
  t606 = extract<15:8>(v7928)
  t607 = extract<63:56>(v7924)
  t608 = extract<55:48>(v7924)
  t609 = extract<47:40>(v7924)
  t610 = extract<39:32>(v7924)
  t611 = extract<31:24>(v7924)
  t612 = extract<23:16>(v7924)
  t613 = extract<15:8>(v7924)
  t614 = extract<63:56>(v7882)
  t615 = extract<55:48>(v7882)
  t616 = extract<47:40>(v7882)
  t617 = extract<39:32>(v7882)
  t618 = extract<31:24>(v7882)
  t619 = extract<23:16>(v7882)
  t620 = extract<15:8>(v7882)
  t621 = extract<63:56>(v7938)
  t622 = extract<55:48>(v7938)
  t623 = extract<47:40>(v7938)
  t624 = extract<39:32>(v7938)
  t625 = extract<31:24>(v7938)
  t626 = extract<23:16>(v7938)
  t627 = extract<15:8>(v7938)
  t628 = extract<63:56>(v7916)
  t629 = extract<55:48>(v7916)
  t630 = extract<47:40>(v7916)
  t631 = extract<39:32>(v7916)
  t632 = extract<31:24>(v7916)
  t633 = extract<23:16>(v7916)
  t634 = extract<15:8>(v7916)
  t635 = extract<63:56>(v7898)
  t636 = extract<55:48>(v7898)
  t637 = extract<47:40>(v7898)
  t638 = extract<39:32>(v7898)
  t639 = extract<31:24>(v7898)
  t640 = extract<23:16>(v7898)
  t641 = extract<15:8>(v7898)
  t642 = extract<63:56>(v8208)
  t643 = extract<55:48>(v8208)
  t644 = extract<47:40>(v8208)
  t645 = extract<39:32>(v8208)
  t646 = extract<31:24>(v8208)
  t647 = extract<23:16>(v8208)
  t648 = extract<15:8>(v8208)
  t649 = extract<7:0>(v8225)
  t650 = (0x2 * extract<7:0>(v8225))
  t651 = (0x3 * extract<7:0>(v8225))
  t652 = (0x4 * extract<7:0>(v8225))
  t653 = (0x5 * extract<7:0>(v8225))
  t654 = (0x6 * extract<7:0>(v8225))
  t655 = (0x7 * extract<7:0>(v8225))
  t656 = (0x8 * extract<7:0>(v8225))
  t657 = (0x9 * extract<7:0>(v8225))
  t658 = (0xa * extract<7:0>(v8225))
  t659 = (0xb * extract<7:0>(v8225))
  t660 = (0xc * extract<7:0>(v8225))
  t661 = (0xd * extract<7:0>(v8225))
  t662 = (0xe * extract<7:0>(v8225))
  t663 = (0xf * extract<7:0>(v8225))
  t664 = (0x10 * extract<7:0>(v8225))
  t665 = (0x11 * extract<7:0>(v8225))
  t666 = (0x12 * extract<7:0>(v8225))
  t667 = (0x13 * extract<7:0>(v8225))
  t668 = (0x14 * extract<7:0>(v8225))
  t669 = (0x15 * extract<7:0>(v8225))
  t670 = (0x16 * extract<7:0>(v8225))
  t671 = (0x17 * extract<7:0>(v8225))
  t672 = (0x18 * extract<7:0>(v8225))
  t673 = (0x19 * extract<7:0>(v8225))
  t674 = (0x1a * extract<7:0>(v8225))
  t675 = (0x1b * extract<7:0>(v8225))
  t676 = (0x1c * extract<7:0>(v8225))
  t677 = (0x1d * extract<7:0>(v8225))
  t678 = (0x1e * extract<7:0>(v8225))
  t679 = (0x1f * extract<7:0>(v8225))
  t680 = (0x20 * extract<7:0>(v8225))
  t681 = (0x21 * extract<7:0>(v8225))
  t682 = (0x22 * extract<7:0>(v8225))
  t683 = (0x23 * extract<7:0>(v8225))
  t684 = (0x24 * extract<7:0>(v8225))
  t685 = (0x25 * extract<7:0>(v8225))
  t686 = (0x26 * extract<7:0>(v8225))
  t687 = (0x27 * extract<7:0>(v8225))
  t688 = (0x28 * extract<7:0>(v8225))
  t689 = (0x29 * extract<7:0>(v8225))
  t690 = (0x2a * extract<7:0>(v8225))
  t691 = (0x2b * extract<7:0>(v8225))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18153cc9a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811bbe8c: mov rbp, rsp
    rbp = v2809;

    // 0x1811bbe96: mov r15, r12
    r15 = v2673;

    // 0x1811bbe99: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x1811bbed8: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1811bbf22: imul rdx, r11
    rdx = v2950;

    // 0x1811bbff1: mov rsi, rcx
    rsi = v3181;

    // 0x1811bbff4: mov r9, rcx
    r9 = v3181;

    // 0x1811bbff7: xor rsi, rax
    rsi = v3183;

    // 0x1811bbffe: mov rcx, rsi
    rcx = v3196;

    // 0x1811bc005: mov r12, rsi
    r12 = v3196;

    // 0x1811bc02d: mov rsi, r9
    rsi = v3187;

    // 0x1811bc030: mov rbx, r9
    rbx = v3187;

    // 0x1811bc033: xor rsi, rax
    rsi = v3246;

    // 0x1811bc03a: mov rcx, rsi
    rcx = v3259;

    // 0x1811bc041: mov rdx, rsi
    rdx = v3259;

    // 0x1811bc058: xor r9, r8
    r9 = v3295;

    // 0x1811bc05f: mov rcx, r9
    rcx = v3304;

    // 0x1811bc066: mov rsi, r9
    rsi = v3304;

    // 0x1811bc088: mov r8, rbx
    r8 = v3250;

    // 0x1811bc08b: mov r14, rbx
    r14 = v3250;

    // 0x1811bc095: xor r8, rax
    r8 = v3355;

    // 0x1811bc09c: mov rcx, r8
    rcx = v3379;

    // 0x1811bc0a3: mov r9, r8
    r9 = v3379;

    // 0x1811bc0aa: shr r9, cl
    r9 = v3394;

    // 0x1811bc0d1: mov rax, qword ptr [r15 + 0x78]
    rax = v2048;

    // 0x1811bc0d5: add rax, qword ptr [rbp - 0x28]
    rax = t1;

    // 0x1811bc0e4: mov rax, qword ptr [rbp - 0x10]
    rax = v3088;

    // 0x1811bc0e8: imul rax, r11
    rax = v3476;

    // 0x1811bc0f0: imul r10, r11
    r10 = v3156;

    // 0x1811bc108: imul rdi, r11
    rdi = v3227;

    // 0x1811bc146: mov r8, r14
    r8 = v3359;

    // 0x1811bc149: xor r8, rsi
    r8 = v3612;

    // 0x1811bc150: mov rcx, r8
    rcx = v3623;

    // 0x1811bc157: mov r9, r8
    r9 = v3623;

    // 0x1811bc17d: mov r9, rdx
    r9 = v3687;

    // 0x1811bc180: mov rcx, qword ptr [r15 + 8]
    rcx = v2059;

    // 0x1811bc18e: mov r8, rcx
    r8 = v3691;

    // 0x1811bc191: mov rdi, rcx
    rdi = v3691;

    // 0x1811bc194: xor r8, rdx
    r8 = t2;

    // 0x1811bc197: imul r8, rdx
    r8 = t3;

    // 0x1811bc19b: mov rcx, r8
    rcx = v3706;

    // 0x1811bc19e: shr rcx, 0x3c
    rcx = t4;

    // 0x1811bc1a2: mov rsi, r8
    rsi = v3706;

    // 0x1811bc1a5: shr rsi, 0x20
    rsi = t5;

    // 0x1811bc1a9: shr rsi, cl
    rsi = t6;

    // 0x1811bc1af: mov r11, r9
    r11 = v3735;

    // 0x1811bc1b6: xor rsi, r8
    rsi = t7;

    // 0x1811bc1b9: imul rsi, rdx
    rsi = t8;

    // 0x1811bc1c7: mov r8, rdi
    r8 = v3697;

    // 0x1811bc1ca: mov r10, rdi
    r10 = v3697;

    // 0x1811bc1cd: xor r8, rdx
    r8 = t9;

    // 0x1811bc1d0: imul r8, rdx
    r8 = t10;

    // 0x1811bc1d4: mov rcx, r8
    rcx = v3779;

    // 0x1811bc1d7: shr rcx, 0x3c
    rcx = t11;

    // 0x1811bc1db: mov r9, r8
    r9 = v3779;

    // 0x1811bc1de: shr r9, 0x20
    r9 = t12;

    // 0x1811bc1e2: shr r9, cl
    r9 = t13;

    // 0x1811bc1e5: xor r9, r8
    r9 = t14;

    // 0x1811bc1e8: imul r9, rdx
    r9 = t15;

    // 0x1811bc1ec: xor r9, rsi
    r9 = t16;

    // 0x1811bc1f9: xor rcx, r9
    rcx = t17;

    // 0x1811bc1fc: mov rdi, rcx
    rdi = v3828;

    // 0x1811bc210: mov r9, r10
    r9 = v3770;

    // 0x1811bc213: xor r9, r8
    r9 = t18;

    // 0x1811bc216: imul r9, r8
    r9 = t19;

    // 0x1811bc21a: mov rcx, r9
    rcx = v3859;

    // 0x1811bc21d: shr rcx, 0x3c
    rcx = t20;

    // 0x1811bc221: mov rdx, r9
    rdx = v3859;

    // 0x1811bc224: shr rdx, 0x20
    rdx = t21;

    // 0x1811bc228: shr rdx, cl
    rdx = t22;

    // 0x1811bc22b: xor rdx, r9
    rdx = t23;

    // 0x1811bc22e: imul rdx, r8
    rdx = t24;

    // 0x1811bc232: xor rdx, rsi
    rdx = t25;

    // 0x1811bc23f: mov r9, r10
    r9 = v3770;

    // 0x1811bc242: mov r14, r10
    r14 = v3770;

    // 0x1811bc24c: xor r9, r8
    r9 = t26;

    // 0x1811bc24f: imul r9, r8
    r9 = t27;

    // 0x1811bc253: mov rcx, r9
    rcx = v3930;

    // 0x1811bc256: shr rcx, 0x3c
    rcx = t28;

    // 0x1811bc25a: mov r10, r9
    r10 = v3930;

    // 0x1811bc25d: shr r10, 0x20
    r10 = t29;

    // 0x1811bc261: shr r10, cl
    r10 = t30;

    // 0x1811bc26e: xor rcx, rdx
    rcx = t31;

    // 0x1811bc271: mov rbx, rcx
    rbx = v3961;

    // 0x1811bc27b: xor r10, r9
    r10 = t32;

    // 0x1811bc27e: imul r10, r8
    r10 = t33;

    // 0x1811bc282: xor r10, rsi
    r10 = t34;

    // 0x1811bc28f: xor rcx, r10
    rcx = t35;

    // 0x1811bc292: mov r8, rcx
    r8 = v4001;

    // 0x1811bc2c5: sub rdx, rax
    rdx = v4071;

    // 0x1811bc2c8: imul rdx, rcx
    rdx = v4073;

    // 0x1811bc2cc: mov rcx, rbx
    rcx = v3968;

    // 0x1811bc2cf: or rcx, rdi
    rcx = t36;

    // 0x1811bc2d5: or rcx, r8
    rcx = t37;

    // 0x1811bc2d8: sete r10b
    r10 = t38;

    // 0x1811bc2e6: mov r9, r14
    r9 = v3910;

    // 0x1811bc2e9: xor r9, r8
    r9 = t39;

    // 0x1811bc2ec: imul r9, r8
    r9 = t40;

    // 0x1811bc2f0: mov rcx, r9
    rcx = v4121;

    // 0x1811bc2f3: shr rcx, 0x3c
    rcx = t41;

    // 0x1811bc2f7: mov r11, r9
    r11 = v4121;

    // 0x1811bc2fa: shr r11, 0x20
    r11 = t42;

    // 0x1811bc2fe: shr r11, cl
    r11 = t43;

    // 0x1811bc301: xor r11, r9
    r11 = t44;

    // 0x1811bc304: imul r11, r8
    r11 = t45;

    // 0x1811bc308: xor r11, rsi
    r11 = t46;

    // 0x1811bc312: add rdx, rax
    rdx = v4081;

    // 0x1811bc315: mov rax, r11
    rax = v4161;

    // 0x1811bc318: sub rax, rdx
    rax = t47;

    // 0x1811bc325: add r9, rax
    r9 = t48;

    // 0x1811bc32b: and r10d, r12d
    r10 = t49;

    // 0x1811bc332: imul r9, r10
    r9 = t50;

    // 0x1811bc336: add r9, rdx
    r9 = t51;

    // 0x1811bc339: mov r12, r15
    r12 = v2831;

    // 0x1811bc33c: mov rax, qword ptr [r15 + 0x1a8]
    rax = v2755;

    // 0x1811bc364: sub rcx, r9
    rcx = t52;

    // 0x1811bc36b: mov r10, rcx
    r10 = v4296;

    // 0x1811bc36e: mov rsi, qword ptr [r15 + 0x120]
    rsi = v2058;

    // 0x1811bc37f: mov r8, rsi
    r8 = v4302;

    // 0x1811bc382: xor r8, rax
    r8 = t53;

    // 0x1811bc385: imul r8, rax
    r8 = t54;

    // 0x1811bc389: mov rcx, r8
    rcx = v4315;

    // 0x1811bc38c: shr rcx, 0x3c
    rcx = t55;

    // 0x1811bc390: mov rdi, r8
    rdi = v4315;

    // 0x1811bc393: shr rdi, 0x20
    rdi = t56;

    // 0x1811bc397: shr rdi, cl
    rdi = t57;

    // 0x1811bc39a: lea rcx, [r9 + r10]
    rcx = v4232;

    // 0x1811bc39e: mov r11, r10
    r11 = v4300;

    // 0x1811bc3b2: sub r10, rcx
    r10 = t58;

    // 0x1811bc3b5: mov rbx, r10
    rbx = v4361;

    // 0x1811bc3b8: xor rdi, r8
    rdi = t59;

    // 0x1811bc3bb: imul rdi, rax
    rdi = t60;

    // 0x1811bc3c9: mov r10, rsi
    r10 = v4302;

    // 0x1811bc3cc: xor r10, r8
    r10 = t61;

    // 0x1811bc3cf: imul r10, r8
    r10 = t62;

    // 0x1811bc3d3: mov rcx, r10
    rcx = v4393;

    // 0x1811bc3d6: shr rcx, 0x3c
    rcx = t63;

    // 0x1811bc3da: mov rax, r10
    rax = v4393;

    // 0x1811bc3dd: shr rax, 0x20
    rax = t64;

    // 0x1811bc3e1: shr rax, cl
    rax = t65;

    // 0x1811bc3e4: xor rax, r10
    rax = t66;

    // 0x1811bc3e7: imul rax, r8
    rax = t67;

    // 0x1811bc3fa: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2908;

    // 0x1811bc40b: imul rbx, rcx
    rbx = v4369;

    // 0x1811bc40f: mov r10, rbx
    r10 = v4477;

    // 0x1811bc419: xor rdi, rax
    rdi = t68;

    // 0x1811bc426: xor rcx, rdi
    rcx = t69;

    // 0x1811bc430: sete r15b
    r15 = t70;

    // 0x1811bc442: mov rdi, rsi
    rdi = v4302;

    // 0x1811bc445: xor rdi, rdx
    rdi = t71;

    // 0x1811bc448: imul rdi, rdx
    rdi = t72;

    // 0x1811bc44c: mov rcx, rdi
    rcx = v4538;

    // 0x1811bc44f: shr rcx, 0x3c
    rcx = t73;

    // 0x1811bc453: mov r8, rdi
    r8 = v4538;

    // 0x1811bc456: shr r8, 0x20
    r8 = t74;

    // 0x1811bc45a: shr r8, cl
    r8 = t75;

    // 0x1811bc45d: xor r8, rdi
    r8 = t76;

    // 0x1811bc460: imul r8, rdx
    r8 = t77;

    // 0x1811bc464: xor r8, rax
    r8 = t78;

    // 0x1811bc471: xor rcx, r8
    rcx = t79;

    // 0x1811bc47b: sete r14b
    r14 = t80;

    // 0x1811bc48d: mov rdi, rsi
    rdi = v4302;

    // 0x1811bc497: xor rdi, rdx
    rdi = t81;

    // 0x1811bc49a: imul rdi, rdx
    rdi = t82;

    // 0x1811bc49e: mov rcx, rdi
    rcx = v4633;

    // 0x1811bc4a1: shr rcx, 0x3c
    rcx = t83;

    // 0x1811bc4a5: mov r8, rdi
    r8 = v4633;

    // 0x1811bc4a8: shr r8, 0x20
    r8 = t84;

    // 0x1811bc4ac: shr r8, cl
    r8 = t85;

    // 0x1811bc4af: xor r8, rdi
    r8 = t86;

    // 0x1811bc4b2: imul r8, rdx
    r8 = t87;

    // 0x1811bc4b6: xor r8, rax
    r8 = t88;

    // 0x1811bc4c3: xor rcx, r8
    rcx = t89;

    // 0x1811bc4cd: sete bl
    rbx = t90;

    // 0x1811bc4dd: mov rdi, rsi
    rdi = v4302;

    // 0x1811bc4e0: xor rdi, rdx
    rdi = t91;

    // 0x1811bc4e3: imul rdi, rdx
    rdi = t92;

    // 0x1811bc4e7: mov rcx, rdi
    rcx = v4717;

    // 0x1811bc4ea: shr rcx, 0x3c
    rcx = t93;

    // 0x1811bc4ee: mov rsi, rdi
    rsi = v4717;

    // 0x1811bc4f1: shr rsi, 0x20
    rsi = t94;

    // 0x1811bc4f5: shr rsi, cl
    rsi = t95;

    // 0x1811bc4f8: xor rsi, rdi
    rsi = t96;

    // 0x1811bc4fb: imul rsi, rdx
    rsi = t97;

    // 0x1811bc4ff: xor rsi, rax
    rsi = t98;

    // 0x1811bc509: mov rax, rsi
    rax = v4757;

    // 0x1811bc50c: sub rax, r9
    rax = t99;

    // 0x1811bc50f: sub rax, r11
    rax = v4777;

    // 0x1811bc512: sub rax, r10
    rax = t100;

    // 0x1811bc515: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1811bc527: mov r10, rcx
    r10 = v4801;

    // 0x1811bc52a: mov rsi, rcx
    rsi = v4801;

    // 0x1811bc52d: xor r10, r8
    r10 = v4803;

    // 0x1811bc534: mov rcx, r10
    rcx = v4816;

    // 0x1811bc53b: mov rdx, r10
    rdx = v4816;

    // 0x1811bc54f: add r11, rax
    r11 = t101;

    // 0x1811bc563: mov rax, rsi
    rax = v4807;

    // 0x1811bc566: mov r10, rsi
    r10 = v4807;

    // 0x1811bc569: xor r10, r8
    r10 = v4866;

    // 0x1811bc570: mov rcx, r10
    rcx = v4879;

    // 0x1811bc577: mov rsi, r10
    rsi = v4879;

    // 0x1811bc588: mov ecx, r14d
    rcx = t102;

    // 0x1811bc58b: and cl, r15b
    rcx = t103;

    // 0x1811bc58e: and cl, bl
    rcx = t104;

    // 0x1811bc590: movzx ecx, cl
    rcx = t105;

    // 0x1811bc593: mov rdi, r13
    rdi = v4455;

    // 0x1811bc596: and ecx, edi
    rcx = t106;

    // 0x1811bc59c: imul r11, rcx
    r11 = t107;

    // 0x1811bc5c8: mov r8, rax
    r8 = v4868;

    // 0x1811bc5cb: mov rbx, rax
    rbx = v4868;

    // 0x1811bc5ce: xor r8, rdx
    r8 = v5002;

    // 0x1811bc5d5: mov rcx, r8
    rcx = v5015;

    // 0x1811bc5dc: mov r10, r8
    r10 = v5015;

    // 0x1811bc615: mov r13, rbx
    r13 = v5006;

    // 0x1811bc618: mov r10, rbx
    r10 = v5006;

    // 0x1811bc622: xor r13, rdx
    r13 = v5080;

    // 0x1811bc629: mov rcx, r13
    rcx = v5104;

    // 0x1811bc630: mov rbx, r13
    rbx = v5104;

    // 0x1811bc64c: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1811bc657: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x1811bc663: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1811bc66f: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x1811bc67e: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1811bc68d: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x1811bc6b3: mov r15, qword ptr [r12 + 0x198]
    r15 = v2729;

    // 0x1811bc6c2: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x1811bc6d8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2958;

    // 0x1811bc6e1: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3118;

    // 0x1811bc6e5: mov r12, qword ptr [rbp - 0x10]
    r12 = v3478;

    // 0x1811bc720: xor r10, rbx
    r10 = v5367;

    // 0x1811bc727: mov rcx, r10
    rcx = v5376;

    // 0x1811bc72e: mov r13, r10
    r13 = v5376;

    // 0x1811bc738: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3493;

    // 0x1811bc744: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3532;

    // 0x1811bc75d: sub r13, r9
    r13 = t108;

    // 0x1811bc760: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4300;

    // 0x1811bc767: sub r13, rcx
    r13 = v5442;

    // 0x1811bc76a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4477;

    // 0x1811bc771: sub r13, rsi
    r13 = t109;

    // 0x1811bc774: sub r13, r11
    r13 = t110;

    // 0x1811bc781: add rax, r13
    rax = t111;

    // 0x1811bc784: add r9, qword ptr [rbp - 0xa8]
    r9 = t112;

    // 0x1811bc78b: add r9, rcx
    r9 = v5488;

    // 0x1811bc78e: add r9, rsi
    r9 = t113;

    // 0x1811bc791: add r9, r11
    r9 = t114;

    // 0x1811bc79e: add rcx, r9
    rcx = t115;

    // 0x1811bc7a6: imul rax, rdx
    rax = v5480;

    // 0x1811bc7aa: mov r11, rdx
    r11 = v5532;

    // 0x1811bc7ad: add rcx, rax
    rcx = t116;

    // 0x1811bc7be: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5174;

    // 0x1811bc7d3: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3770;

    // 0x1811bc7da: imul rsi, rdx
    rsi = t117;

    // 0x1811bc7e8: add rdx, rax
    rdx = t118;

    // 0x1811bc7eb: add rdx, rcx
    rdx = t119;

    // 0x1811bc7f1: mov rax, qword ptr [rbp - 0x18]
    rax = v4464;

    // 0x1811bc7f5: or rax, qword ptr [rbp - 0x70]
    rax = v5606;

    // 0x1811bc7f9: mov rbx, rax
    rbx = v5608;

    // 0x1811bc800: or rbx, qword ptr [rbp - 0x30]
    rbx = v5617;

    // 0x1811bc804: or rbx, qword ptr [rbp - 0x78]
    rbx = t120;

    // 0x1811bc808: mov rdi, rbx
    rdi = v5631;

    // 0x1811bc80b: imul rdi, rdx
    rdi = t121;

    // 0x1811bc80f: sub rsi, rdi
    rsi = t122;

    // 0x1811bc812: add rcx, rsi
    rcx = t123;

    // 0x1811bc823: mov r13, qword ptr [rbp - 0x68]
    r13 = v4943;

    // 0x1811bc827: imul rcx, r13
    rcx = t124;

    // 0x1811bc82b: sub rdx, rcx
    rdx = t125;

    // 0x1811bc82e: sub rdx, rdi
    rdx = t126;

    // 0x1811bc831: add rdi, rsi
    rdi = t127;

    // 0x1811bc834: add rdi, rcx
    rdi = t128;

    // 0x1811bc841: add rcx, rdi
    rcx = t129;

    // 0x1811bc844: imul rdx, r11
    rdx = v5680;

    // 0x1811bc848: add rcx, rdx
    rcx = t130;

    // 0x1811bc85d: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5161;

    // 0x1811bc864: sub rsi, rcx
    rsi = t131;

    // 0x1811bc871: add rdx, rsi
    rdx = t132;

    // 0x1811bc874: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4001;

    // 0x1811bc87b: or rdi, qword ptr [rbp - 0x108]
    rdi = t133;

    // 0x1811bc890: or rdi, qword ptr [rbp - 0x110]
    rdi = t134;

    // 0x1811bc897: setne dil
    rdi = t135;

    // 0x1811bc89b: or dil, r9b
    rdi = t135;

    // 0x1811bc89e: and dil, sil
    rdi = t136;

    // 0x1811bc8a1: mov r12, r11
    r12 = v5543;

    // 0x1811bc8a4: or r11, r13
    r11 = t137;

    // 0x1811bc8a7: or rax, r11
    rax = t138;

    // 0x1811bc8aa: movzx esi, dil
    rsi = t139;

    // 0x1811bc8ae: or rax, rsi
    rax = t140;

    // 0x1811bc8b1: imul rax, rdx
    rax = t141;

    // 0x1811bc8c2: add rdx, rax
    rdx = t142;

    // 0x1811bc8db: or r14, r13
    r14 = v5666;

    // 0x1811bc8de: mov r10, r13
    r10 = v5666;

    // 0x1811bc8eb: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5006;

    // 0x1811bc8f2: mov rsi, rdi
    rsi = v5911;

    // 0x1811bc8f5: xor rsi, rdx
    rsi = v5909;

    // 0x1811bc8fc: mov rcx, rsi
    rcx = v5922;

    // 0x1811bc903: mov rax, rsi
    rax = v5922;

    // 0x1811bc90d: imul r14, qword ptr [rbp - 0x58]
    r14 = t143;

    // 0x1811bc923: xor rdi, rdx
    rdi = v5966;

    // 0x1811bc92a: mov rcx, rdi
    rcx = v5975;

    // 0x1811bc931: mov rsi, rdi
    rsi = v5975;

    // 0x1811bc938: shr rsi, cl
    rsi = v5990;

    // 0x1811bc963: mov rcx, rdi
    rcx = v6044;

    // 0x1811bc966: and rcx, r8
    rcx = t144;

    // 0x1811bc969: add rcx, rcx
    rcx = t145;

    // 0x1811bc96c: lea rax, [rdi + r8]
    rax = t146;

    // 0x1811bc970: mov rdx, rax
    rdx = v6069;

    // 0x1811bc973: sub rax, rcx
    rax = t147;

    // 0x1811bc976: mov r9, r8
    r9 = v5213;

    // 0x1811bc979: mov r15, r8
    r15 = v5213;

    // 0x1811bc97c: shr r8, 0x22
    r8 = t148;

    // 0x1811bc980: mov rcx, rdi
    rcx = v6044;

    // 0x1811bc987: and r8d, edi
    r8 = t149;

    // 0x1811bc994: and r9, rdi
    r9 = t150;

    // 0x1811bc997: and rdx, rdi
    rdx = t151;

    // 0x1811bc99a: shr r15, 0x23
    r15 = t152;

    // 0x1811bc9a5: adc ecx, r15d
    rcx = t153;

    // 0x1811bc9a8: and rax, rdi
    rax = t154;

    // 0x1811bc9ae: sbb ecx, r8d
    rcx = t155;

    // 0x1811bc9b1: shl rcx, 0x23
    rcx = t156;

    // 0x1811bc9b5: add rcx, rax
    rcx = t157;

    // 0x1811bc9b8: mov rax, qword ptr [rbp - 0x28]
    rax = v3042;

    // 0x1811bc9bc: sub rax, r14
    rax = t158;

    // 0x1811bc9bf: add rcx, rax
    rcx = t159;

    // 0x1811bc9c2: add r14, qword ptr [rbp - 0x168]
    r14 = t160;

    // 0x1811bc9c9: imul rcx, r12
    rcx = v6205;

    // 0x1811bc9cd: mov r13, r12
    r13 = v5811;

    // 0x1811bc9d0: add r14, rcx
    r14 = t161;

    // 0x1811bc9e1: mov rax, qword ptr [rbp - 0x90]
    rax = v5254;

    // 0x1811bc9e8: mov rdx, rax
    rdx = v6248;

    // 0x1811bc9f9: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5187;

    // 0x1811bca00: imul rdi, r8
    rdi = t162;

    // 0x1811bca04: lea r9, [rdx + r8]
    r9 = t163;

    // 0x1811bca08: sub r8, rax
    r8 = t164;

    // 0x1811bca0b: mov r14, qword ptr [rbp - 0x120]
    r14 = v4435;

    // 0x1811bca1a: add r9, rsi
    r9 = v6264;

    // 0x1811bca1d: mov r15, qword ptr [rbp - 0x30]
    r15 = v3735;

    // 0x1811bca25: add r8, rax
    r8 = v6248;

    // 0x1811bca36: sub rax, r15
    rax = v6308;

    // 0x1811bca39: mov r12, qword ptr [rbp - 0xf0]
    r12 = v4240;

    // 0x1811bca40: imul rax, qword ptr [rbp - 0x38]
    rax = v6312;

    // 0x1811bca45: add rax, r15
    rax = v6322;

    // 0x1811bca48: add rsi, rdx
    rsi = v6252;

    // 0x1811bca5c: imul rdx, qword ptr [rbp - 0x78]
    rdx = t165;

    // 0x1811bca61: sub rdi, rax
    rdi = t166;

    // 0x1811bca64: add rdi, rsi
    rdi = t167;

    // 0x1811bca67: sub rdi, rdx
    rdi = t168;

    // 0x1811bca6f: mov r15, r10
    r15 = v5907;

    // 0x1811bca72: or r15, qword ptr [rbp - 0x18]
    r15 = t169;

    // 0x1811bca76: sub r9, rax
    r9 = t170;

    // 0x1811bca79: sub r9, rdx
    r9 = t171;

    // 0x1811bca7c: sub r9, rdi
    r9 = v6405;

    // 0x1811bca7f: imul r9, r15
    r9 = t172;

    // 0x1811bca83: mov r10, qword ptr [rbp - 0xe0]
    r10 = v5200;

    // 0x1811bca8a: sub r10, rax
    r10 = t173;

    // 0x1811bca8d: add r10, rsi
    r10 = t174;

    // 0x1811bcaa1: mov rax, r10
    rax = v6435;

    // 0x1811bcaa4: sub rax, rdx
    rax = t175;

    // 0x1811bcaa7: add rcx, rdx
    rcx = t176;

    // 0x1811bcaaa: sub rax, rdi
    rax = v6459;

    // 0x1811bcaad: add rcx, rdi
    rcx = v6467;

    // 0x1811bcab0: sub rax, r9
    rax = t177;

    // 0x1811bcab3: add rcx, r9
    rcx = t178;

    // 0x1811bcab6: imul rax, r13
    rax = v6491;

    // 0x1811bcaba: add rcx, rax
    rcx = t179;

    // 0x1811bcacb: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4302;

    // 0x1811bcad2: sub rdi, rdx
    rdi = t180;

    // 0x1811bcadf: add rax, rdi
    rax = t181;

    // 0x1811bcae2: or r11, rbx
    r11 = t182;

    // 0x1811bcae5: imul r11, rax
    r11 = t183;

    // 0x1811bcaf6: add rax, r11
    rax = t184;

    // 0x1811bcafd: mov rax, qword ptr [rbp - 0x88]
    rax = v5006;

    // 0x1811bcb04: mov r8, rax
    r8 = v6588;

    // 0x1811bcb07: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5241;

    // 0x1811bcb3b: mov rbx, rdx
    rbx = v6592;

    // 0x1811bcb42: lea r11, [rbx + rax]
    r11 = v6622;

    // 0x1811bcb4a: add r11, rdi
    r11 = v6626;

    // 0x1811bcb4d: mov r15, qword ptr [rbp - 0x30]
    r15 = v3735;

    // 0x1811bcb55: add r8, rdx
    r8 = v6592;

    // 0x1811bcb66: sub rdx, r15
    rdx = v6656;

    // 0x1811bcb69: imul rdx, qword ptr [rbp - 0x38]
    rdx = v6660;

    // 0x1811bcb6e: add rdx, r15
    rdx = v6668;

    // 0x1811bcb71: add rdi, rbx
    rdi = v6622;

    // 0x1811bcba5: mov r15, qword ptr [rbp - 0x78]
    r15 = v4210;

    // 0x1811bcba9: imul rbx, r15
    rbx = t185;

    // 0x1811bcbad: sub r9, rbx
    r9 = t186;

    // 0x1811bcbb0: sub r11, rbx
    r11 = t187;

    // 0x1811bcbb3: sub r10, rbx
    r10 = t188;

    // 0x1811bcbb6: add rdi, rbx
    rdi = t189;

    // 0x1811bcbb9: mov r14, qword ptr [rbp - 0x70]
    r14 = v4273;

    // 0x1811bcbc1: sub r11, r9
    r11 = v6770;

    // 0x1811bcbc4: sub r10, r9
    r10 = v6778;

    // 0x1811bcbc7: add rdi, r9
    rdi = v6786;

    // 0x1811bcbca: mov rdx, r11
    rdx = v6800;

    // 0x1811bcbcd: imul rdx, qword ptr [rbp - 0x18]
    rdx = v6824;

    // 0x1811bcbd2: sub r10, rdx
    r10 = t190;

    // 0x1811bcbd5: sub r11, rdx
    r11 = t191;

    // 0x1811bcbd8: add rdi, rdx
    rdi = t192;

    // 0x1811bcbdb: imul r10, qword ptr [rbp - 0x68]
    r10 = t193;

    // 0x1811bcbe0: sub r11, r10
    r11 = t194;

    // 0x1811bcbe3: add rdi, r10
    rdi = t195;

    // 0x1811bcbe6: imul r11, r13
    r11 = v6858;

    // 0x1811bcbea: add rdi, r11
    rdi = t196;

    // 0x1811bcbed: mov r10, qword ptr [rbp - 0x188]
    r10 = v2975;

    // 0x1811bcbf4: mov r8, qword ptr [rbp - 0x130]
    r8 = v5228;

    // 0x1811bcc08: mov rax, qword ptr [rbp - 0x138]
    rax = v5215;

    // 0x1811bcc22: mov bl, byte ptr [rbp - 5]
    rbx = t197;

    // 0x1811bcc25: and bl, byte ptr [rbp - 6]
    rbx = t198;

    // 0x1811bcc28: and bl, byte ptr [rbp - 7]
    rbx = t199;

    // 0x1811bcc2b: movzx r8d, bl
    r8 = t200;

    // 0x1811bcc2f: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2908;

    // 0x1811bcc36: and r8d, r11d
    r8 = t201;

    // 0x1811bcc39: or r8, qword ptr [rbp - 0x40]
    r8 = v6951;

    // 0x1811bcc51: mov r11, qword ptr [rbp - 0x140]
    r11 = v4989;

    // 0x1811bcc79: sub r9, r8
    r9 = v7009;

    // 0x1811bcc7c: sbb rsi, rax
    rsi = v7019;

    // 0x1811bcca1: add r8, qword ptr [rbp - 0xb8]
    r8 = v3002;

    // 0x1811bccaf: add r8, rdx
    r8 = v7067;

    // 0x1811bccb5: mov rsi, rax
    rsi = v7095;

    // 0x1811bccb8: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4682;

    // 0x1811bccbf: or rdx, qword ptr [rbp - 0x150]
    rdx = t202;

    // 0x1811bccc6: or rdx, qword ptr [rbp - 0x158]
    rdx = t203;

    // 0x1811bcccd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5545;

    // 0x1811bccd5: mov rax, qword ptr [rbp - 0x48]
    rax = v5718;

    // 0x1811bccde: mov rax, qword ptr [rbp - 0x60]
    rax = v5852;

    // 0x1811bcce7: mov rax, qword ptr [rbp - 0x28]
    rax = v6227;

    // 0x1811bccf8: mov rax, qword ptr [rbp - 0x20]
    rax = v6569;

    // 0x1811bcd1c: setne al
    rax = t204;

    // 0x1811bcd1f: or al, byte ptr [rbp - 1]
    rax = t204;

    // 0x1811bcd22: movzx eax, al
    rax = t205;

    // 0x1811bcd25: or rax, r13
    rax = t206;

    // 0x1811bcd32: imul rcx, rax
    rcx = t207;

    // 0x1811bcd40: add rax, rcx
    rax = t208;

    // 0x1811bcd64: mov r8, qword ptr [rbp - 0x30]
    r8 = v3735;

    // 0x1811bcd76: sub rcx, rax
    rcx = v7297;

    // 0x1811bcd79: mov r9, qword ptr [rbp - 0x38]
    r9 = v4053;

    // 0x1811bcd7d: imul rcx, r9
    rcx = v7299;

    // 0x1811bcd81: add rcx, rax
    rcx = v7309;

    // 0x1811bcd8e: add rax, qword ptr [rbp - 0x170]
    rax = t209;

    // 0x1811bcd95: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5148;

    // 0x1811bcd9c: mov rdx, rsi
    rdx = v7331;

    // 0x1811bcda2: add rax, rdx
    rax = t210;

    // 0x1811bcda5: imul rax, r15
    rax = t211;

    // 0x1811bcda9: add rax, rcx
    rax = t212;

    // 0x1811bcdac: mov rcx, rsi
    rcx = v7331;

    // 0x1811bcdaf: sub rcx, rax
    rcx = t213;

    // 0x1811bcdbc: add rdx, rcx
    rdx = t214;

    // 0x1811bcdc3: add rdx, rax
    rdx = v7355;

    // 0x1811bcdd0: sub rax, rdx
    rax = t215;

    // 0x1811bcddd: add rcx, rdx
    rcx = t216;

    // 0x1811bcde0: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4943;

    // 0x1811bcde4: imul rax, rbx
    rax = t217;

    // 0x1811bcde8: add rcx, rax
    rcx = t218;

    // 0x1811bce12: sub rcx, rax
    rcx = v7454;

    // 0x1811bce15: imul rcx, r9
    rcx = v7456;

    // 0x1811bce19: add rcx, rax
    rcx = v7464;

    // 0x1811bce36: imul rax, rbx
    rax = t219;

    // 0x1811bce3a: add rdx, rax
    rdx = t220;

    // 0x1811bce63: mov rdx, rsi
    rdx = v7331;

    // 0x1811bce6a: sub rdx, rax
    rdx = v7539;

    // 0x1811bce7a: add rdx, qword ptr [rbp - 0x160]
    rdx = t221;

    // 0x1811bce81: imul rsi, r9
    rsi = v7555;

    // 0x1811bce85: sub rdx, rsi
    rdx = t222;

    // 0x1811bce92: add rdi, rdx
    rdi = t223;

    // 0x1811bce95: add rsi, rax
    rsi = v7571;

    // 0x1811bcea5: imul rdi, rbx
    rdi = t224;

    // 0x1811bcea9: add rax, rdi
    rax = t225;

    // 0x1811bcec9: add rcx, rax
    rcx = v7531;

    // 0x1811bcefa: add rcx, rdx
    rcx = v7679;

    // 0x1811bcefd: imul rcx, r9
    rcx = v7681;

    // 0x1811bcf01: mov rdi, r15
    rdi = v6756;

    // 0x1811bcf04: or rdi, r14
    rdi = v7693;

    // 0x1811bcf17: imul rsi, rdi
    rsi = t226;

    // 0x1811bcf1b: sub rdx, rsi
    rdx = t227;

    // 0x1811bcf28: add rdi, rdx
    rdi = t228;

    // 0x1811bcf2b: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7734;

    // 0x1811bcf30: sub rdx, rdi
    rdx = t229;

    // 0x1811bcf3d: add r8, rdx
    r8 = t230;

    // 0x1811bcf40: imul r8, rbx
    r8 = t231;

    // 0x1811bcf44: sub rdx, r8
    rdx = t232;

    // 0x1811bcf51: add r9, rdx
    r9 = t233;

    // 0x1811bcf54: imul r9, r13
    r9 = v7778;

    // 0x1811bcf58: add rax, qword ptr [rbp - 0xb0]
    rax = v5174;

    // 0x1811bcf62: add rax, rsi
    rax = t234;

    // 0x1811bcf65: add rax, rdi
    rax = t235;

    // 0x1811bcf68: add rax, r8
    rax = t236;

    // 0x1811bcf6b: add rax, r9
    rax = t237;

    // 0x1811bcf78: add rcx, rax
    rcx = t238;

    // 0x1811bcf7b: add rcx, qword ptr [rbp - 0x10]
    rcx = t239;

    // 0x1811bcf86: pop rbp
    rbp = v2057;

    // 0x1803a0db1: mov rsp, r12
    rsp = v6320;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7134;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7147;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7160;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6511;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7184;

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
    rax = v6878;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7266;

    // 0x18019956d: mov r14, rcx
    r14 = v7896;

    // 0x180199570: movabs rbp, 0xf57e61d515101e84
    rbp = 0xf57e61d515101e84;

    // 0x180199598: mov rdx, rcx
    rdx = v7896;

    // 0x18019959b: imul rdx, rax
    rdx = t240;

    // 0x18019959f: mov r12, rdx
    r12 = v8087;

    // 0x1801995a2: shr r12, 0x20
    r12 = t241;

    // 0x1801995a6: mov rcx, rdx
    rcx = v8087;

    // 0x1801995a9: shr rcx, 0x3c
    rcx = t242;

    // 0x1801995ad: shr r12, cl
    r12 = t243;

    // 0x1801995b0: xor r12, rdx
    r12 = t244;

    // 0x1801995b3: imul r12, rax
    r12 = t245;

    // 0x1801995b7: xor r12, r14
    r12 = t246;

    // 0x1801995c4: imul rax, r12
    rax = t247;

    // 0x1801995cf: neg rax
    rax = t248;

    // 0x1801995d2: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801995e0: imul rax, r12
    rax = t249;

    // 0x1801995eb: neg rax
    rax = t250;

    // 0x1801995ee: mov r15, qword ptr [rdx + rax]
    r15 = 0x0;

    // 0x1801995f2: imul r13, r12
    r13 = t251;

    // 0x1801995fd: neg r13
    r13 = t252;

    // 0x180199600: mov rdx, qword ptr [rax + r13]
    rdx = 0x0;

    // 0x18019960e: imul rax, r12
    rax = t253;

    // 0x18019961c: xor rdi, r14
    rdi = t254;

    // 0x18019961f: xor rdi, rax
    rdi = t255;

    // 0x180199622: imul r8, r12
    r8 = t256;

    // 0x180199632: sub rax, r8
    rax = t257;

    // 0x180199635: mov r8, rdi
    r8 = v8201;

    // 0x180199638: call rax
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t258;
    *(uint8_t*)0x7fff001fee4e = t259;
    *(uint8_t*)0x7fff001fee4d = t260;
    *(uint8_t*)0x7fff001fee4c = t261;
    *(uint8_t*)0x7fff001fee4b = t262;
    *(uint8_t*)0x7fff001fee4a = t263;
    *(uint8_t*)0x7fff001fee49 = t264;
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
    *(uint8_t*)0x7fff001fee7f = t265;
    *(uint8_t*)0x7fff001fee7e = t266;
    *(uint8_t*)0x7fff001fee7d = t267;
    *(uint8_t*)0x7fff001fee7c = t268;
    *(uint8_t*)0x7fff001fee7b = t269;
    *(uint8_t*)0x7fff001fee7a = t270;
    *(uint8_t*)0x7fff001fee79 = t271;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t272;
    *(uint8_t*)0x7fff001fee26 = t273;
    *(uint8_t*)0x7fff001fee25 = t274;
    *(uint8_t*)0x7fff001fee24 = t275;
    *(uint8_t*)0x7fff001fee23 = t276;
    *(uint8_t*)0x7fff001fee22 = t277;
    *(uint8_t*)0x7fff001fee21 = t278;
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
    *(uint8_t*)0x7fff001feebf = t279;
    *(uint8_t*)0x7fff001feebe = t280;
    *(uint8_t*)0x7fff001feebd = t281;
    *(uint8_t*)0x7fff001feebc = t282;
    *(uint8_t*)0x7fff001feebb = t283;
    *(uint8_t*)0x7fff001feeba = t284;
    *(uint8_t*)0x7fff001feeb9 = t285;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t286;
    *(uint8_t*)0x7fff001feec6 = t287;
    *(uint8_t*)0x7fff001feec5 = t288;
    *(uint8_t*)0x7fff001feec4 = t289;
    *(uint8_t*)0x7fff001feec3 = t290;
    *(uint8_t*)0x7fff001feec2 = t291;
    *(uint8_t*)0x7fff001feec1 = t292;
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
    *(uint8_t*)0x7fff001feee7 = t293;
    *(uint8_t*)0x7fff001feee6 = t294;
    *(uint8_t*)0x7fff001feee5 = t295;
    *(uint8_t*)0x7fff001feee4 = t296;
    *(uint8_t*)0x7fff001feee3 = t297;
    *(uint8_t*)0x7fff001feee2 = t298;
    *(uint8_t*)0x7fff001feee1 = t299;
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
    *(uint8_t*)0x7fff001feeff = t300;
    *(uint8_t*)0x7fff001feefe = t301;
    *(uint8_t*)0x7fff001feefd = t302;
    *(uint8_t*)0x7fff001feefc = t303;
    *(uint8_t*)0x7fff001feefb = t304;
    *(uint8_t*)0x7fff001feefa = t305;
    *(uint8_t*)0x7fff001feef9 = t306;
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
    *(uint8_t*)0x7fff001fef0f = t307;
    *(uint8_t*)0x7fff001fef0e = t308;
    *(uint8_t*)0x7fff001fef0d = t309;
    *(uint8_t*)0x7fff001fef0c = t310;
    *(uint8_t*)0x7fff001fef0b = t311;
    *(uint8_t*)0x7fff001fef0a = t312;
    *(uint8_t*)0x7fff001fef09 = t313;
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
    *(uint8_t*)0x7fff001fef37 = t314;
    *(uint8_t*)0x7fff001fef36 = t315;
    *(uint8_t*)0x7fff001fef35 = t316;
    *(uint8_t*)0x7fff001fef34 = t317;
    *(uint8_t*)0x7fff001fef33 = t318;
    *(uint8_t*)0x7fff001fef32 = t319;
    *(uint8_t*)0x7fff001fef31 = t320;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef7f = t328;
    *(uint8_t*)0x7fff001fef7e = t329;
    *(uint8_t*)0x7fff001fef7d = t330;
    *(uint8_t*)0x7fff001fef7c = t331;
    *(uint8_t*)0x7fff001fef7b = t332;
    *(uint8_t*)0x7fff001fef7a = t333;
    *(uint8_t*)0x7fff001fef79 = t334;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t335;
    *(uint8_t*)0x7fff001fefbe = t336;
    *(uint8_t*)0x7fff001fefbd = t337;
    *(uint8_t*)0x7fff001fefbc = t338;
    *(uint8_t*)0x7fff001fefbb = t339;
    *(uint8_t*)0x7fff001fefba = t340;
    *(uint8_t*)0x7fff001fefb9 = t341;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039d586: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18153ccab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18153ccb9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18153cccb: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18153ccdd: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18153ccf2: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1811bbe8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t335;
    *(uint8_t*)0x7fff001fee36 = t336;
    *(uint8_t*)0x7fff001fee35 = t337;
    *(uint8_t*)0x7fff001fee34 = t338;
    *(uint8_t*)0x7fff001fee33 = t339;
    *(uint8_t*)0x7fff001fee32 = t340;
    *(uint8_t*)0x7fff001fee31 = t341;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811bbeab: cmp r13, rax
    *(bytes<0>*)<sym> = 0x296d6c13ac4867ad;

    // 0x1811bbeae: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1811bbebc: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3f4d5fcbd632abc1;

    // 0x1811bbecf: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3f4d5fcbd632abc2;

    // 0x1811bbed5: mov dword ptr [rbp - 0x18], ecx
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1811bbeed: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x296d6c13ac4867ae;

    // 0x1811bbf11: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xf1;
    *(uint64_t*)0x7fff001fecc8 = v2929;

    // 0x1811bbf26: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2958;

    // 0x1811bbf37: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = 0x7c;
    *(uint8_t*)0x7fff001fecae = 0x8b;
    *(uint8_t*)0x7fff001fecad = 0x57;
    *(uint8_t*)0x7fff001fecac = 0x3f;
    *(uint8_t*)0x7fff001fecab = 0x88;
    *(uint8_t*)0x7fff001fecaa = 0x4e;
    *(uint8_t*)0x7fff001feca9 = 0x5a;
    *(uint64_t*)0x7fff001feca8 = v2975;

    // 0x1811bbf4d: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3002;

    // 0x1811bbf58: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3021;

    // 0x1811bbf6c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3042;

    // 0x1811bbf90: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3088;

    // 0x1811bbfae: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3118;

    // 0x1811bc08e: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3250;

    // 0x1811bc0d9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t342;
    *(uint8_t*)0x7fff001fedde = t343;
    *(uint8_t*)0x7fff001feddd = t344;
    *(uint8_t*)0x7fff001feddc = t345;
    *(uint8_t*)0x7fff001feddb = t346;
    *(uint8_t*)0x7fff001fedda = t347;
    *(uint8_t*)0x7fff001fedd9 = t348;
    *(uint64_t*)0x7fff001fedd8 = v3446;

    // 0x1811bc0dd: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2908;

    // 0x1811bc0ec: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3478;

    // 0x1811bc0f4: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3493;

    // 0x1811bc105: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1811bc10c: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3532;

    // 0x1811bc11a: mov byte ptr [rbp - 3], al
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1811bc120: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x9f;
    *(uint8_t*)0x7fff001feca6 = 0x85;
    *(uint8_t*)0x7fff001feca5 = 0x54;
    *(uint8_t*)0x7fff001feca4 = 0x46;
    *(uint8_t*)0x7fff001feca3 = 0x9f;
    *(uint8_t*)0x7fff001feca2 = 0xeb;
    *(uint8_t*)0x7fff001feca1 = 0x9;
    *(uint64_t*)0x7fff001feca0 = v3568;

    // 0x1811bc177: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x675dd7928b3a268c;

    // 0x1811bc1b2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3735;

    // 0x1811bc1ff: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t349;
    *(uint8_t*)0x7fff001fed2e = t350;
    *(uint8_t*)0x7fff001fed2d = t351;
    *(uint8_t*)0x7fff001fed2c = t352;
    *(uint8_t*)0x7fff001fed2b = t353;
    *(uint8_t*)0x7fff001fed2a = t354;
    *(uint8_t*)0x7fff001fed29 = t355;
    *(uint64_t*)0x7fff001fed28 = v3828;

    // 0x1811bc245: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t356;
    *(uint8_t*)0x7fff001fed3e = t357;
    *(uint8_t*)0x7fff001fed3d = t358;
    *(uint8_t*)0x7fff001fed3c = t359;
    *(uint8_t*)0x7fff001fed3b = t360;
    *(uint8_t*)0x7fff001fed3a = t361;
    *(uint8_t*)0x7fff001fed39 = t362;
    *(uint64_t*)0x7fff001fed38 = v3770;

    // 0x1811bc274: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t363;
    *(uint8_t*)0x7fff001fed26 = t364;
    *(uint8_t*)0x7fff001fed25 = t365;
    *(uint8_t*)0x7fff001fed24 = t366;
    *(uint8_t*)0x7fff001fed23 = t367;
    *(uint8_t*)0x7fff001fed22 = t368;
    *(uint8_t*)0x7fff001fed21 = t369;
    *(uint64_t*)0x7fff001fed20 = v3961;

    // 0x1811bc295: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t370;
    *(uint8_t*)0x7fff001fed36 = t371;
    *(uint8_t*)0x7fff001fed35 = t372;
    *(uint8_t*)0x7fff001fed34 = t373;
    *(uint8_t*)0x7fff001fed33 = t374;
    *(uint8_t*)0x7fff001fed32 = t375;
    *(uint8_t*)0x7fff001fed31 = t376;
    *(uint64_t*)0x7fff001fed30 = v4001;

    // 0x1811bc2a6: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x4;

    // 0x1811bc2ac: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x1811bc2b7: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4053;

    // 0x1811bc30b: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t377;
    *(uint8_t*)0x7fff001fecc6 = t378;
    *(uint8_t*)0x7fff001fecc5 = t379;
    *(uint8_t*)0x7fff001fecc4 = t380;
    *(uint8_t*)0x7fff001fecc3 = t381;
    *(uint8_t*)0x7fff001fecc2 = t382;
    *(uint8_t*)0x7fff001fecc1 = t383;
    *(uint64_t*)0x7fff001fecc0 = v4161;

    // 0x1811bc32b: and r10d, r12d
    *(bytes<0>*)<sym> = t384;

    // 0x1811bc32e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t385;
    *(uint8_t*)0x7fff001fedbe = t386;
    *(uint8_t*)0x7fff001fedbd = t387;
    *(uint8_t*)0x7fff001fedbc = t388;
    *(uint8_t*)0x7fff001fedbb = t389;
    *(uint8_t*)0x7fff001fedba = t390;
    *(uint8_t*)0x7fff001fedb9 = t391;
    *(uint64_t*)0x7fff001fedb8 = v4210;

    // 0x1811bc343: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x78;
    *(uint8_t*)0x7fff001fecbe = 0xd4;
    *(uint8_t*)0x7fff001fecbd = 0x29;
    *(uint8_t*)0x7fff001fecbc = 0x30;
    *(uint8_t*)0x7fff001fecbb = 0x6e;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0x27;
    *(uint64_t*)0x7fff001fecb8 = v4242;

    // 0x1811bc356: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4273;

    // 0x1811bc3a1: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4300;

    // 0x1811bc3f0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4435;

    // 0x1811bc407: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4464;

    // 0x1811bc412: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t392;
    *(uint8_t*)0x7fff001fed66 = t393;
    *(uint8_t*)0x7fff001fed65 = t394;
    *(uint8_t*)0x7fff001fed64 = t395;
    *(uint8_t*)0x7fff001fed63 = t396;
    *(uint8_t*)0x7fff001fed62 = t397;
    *(uint8_t*)0x7fff001fed61 = t398;
    *(uint64_t*)0x7fff001fed60 = v4477;

    // 0x1811bc429: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t399;
    *(uint8_t*)0x7fff001fecde = t400;
    *(uint8_t*)0x7fff001fecdd = t401;
    *(uint8_t*)0x7fff001fecdc = t402;
    *(uint8_t*)0x7fff001fecdb = t403;
    *(uint8_t*)0x7fff001fecda = t404;
    *(uint8_t*)0x7fff001fecd9 = t405;
    *(uint64_t*)0x7fff001fecd8 = v4503;

    // 0x1811bc434: mov byte ptr [rbp - 7], r15b
    *(uint8_t*)0x7fff001fee29 = t406;
    *(uint8_t*)0x7fff001fee29 = t406;

    // 0x1811bc474: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t407;
    *(uint8_t*)0x7fff001fece6 = t408;
    *(uint8_t*)0x7fff001fece5 = t409;
    *(uint8_t*)0x7fff001fece4 = t410;
    *(uint8_t*)0x7fff001fece3 = t411;
    *(uint8_t*)0x7fff001fece2 = t412;
    *(uint8_t*)0x7fff001fece1 = t413;
    *(uint64_t*)0x7fff001fece0 = v4587;

    // 0x1811bc47f: mov byte ptr [rbp - 6], r14b
    *(uint8_t*)0x7fff001fee2a = t414;
    *(uint8_t*)0x7fff001fee2a = t414;

    // 0x1811bc490: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t415;
    *(uint8_t*)0x7fff001fed0e = t416;
    *(uint8_t*)0x7fff001fed0d = t417;
    *(uint8_t*)0x7fff001fed0c = t418;
    *(uint8_t*)0x7fff001fed0b = t419;
    *(uint8_t*)0x7fff001fed0a = t420;
    *(uint8_t*)0x7fff001fed09 = t421;
    *(uint64_t*)0x7fff001fed08 = v4302;

    // 0x1811bc4c6: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t422;
    *(uint8_t*)0x7fff001fecee = t423;
    *(uint8_t*)0x7fff001feced = t424;
    *(uint8_t*)0x7fff001fecec = t425;
    *(uint8_t*)0x7fff001feceb = t426;
    *(uint8_t*)0x7fff001fecea = t427;
    *(uint8_t*)0x7fff001fece9 = t428;
    *(uint64_t*)0x7fff001fece8 = v4682;

    // 0x1811bc4d0: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t429;
    *(uint8_t*)0x7fff001fee2b = t429;

    // 0x1811bc502: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t430;
    *(uint8_t*)0x7fff001fecd6 = t431;
    *(uint8_t*)0x7fff001fecd5 = t432;
    *(uint8_t*)0x7fff001fecd4 = t433;
    *(uint8_t*)0x7fff001fecd3 = t434;
    *(uint8_t*)0x7fff001fecd2 = t435;
    *(uint8_t*)0x7fff001fecd1 = t436;
    *(uint64_t*)0x7fff001fecd0 = v4757;

    // 0x1811bc588: mov ecx, r14d
    *(bytes<0>*)<sym> = t437;

    // 0x1811bc590: movzx ecx, cl
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x1811bc596: and ecx, edi
    *(bytes<0>*)<sym> = t440;

    // 0x1811bc598: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t441;
    *(uint8_t*)0x7fff001fedce = t442;
    *(uint8_t*)0x7fff001fedcd = t443;
    *(uint8_t*)0x7fff001fedcc = t444;
    *(uint8_t*)0x7fff001fedcb = t445;
    *(uint8_t*)0x7fff001fedca = t446;
    *(uint8_t*)0x7fff001fedc9 = t447;
    *(uint64_t*)0x7fff001fedc8 = v4943;

    // 0x1811bc5b0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bc5b7: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4989;

    // 0x1811bc5fa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bc608: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1811bc61b: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5006;

    // 0x1811bc645: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v4240;

    // 0x1811bc650: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x78;
    *(uint8_t*)0x7fff001fed8e = 0x8e;
    *(uint8_t*)0x7fff001fed8d = 0xe9;
    *(uint8_t*)0x7fff001fed8c = 0x47;
    *(uint8_t*)0x7fff001fed8b = 0xbb;
    *(uint8_t*)0x7fff001fed8a = 0x4d;
    *(uint8_t*)0x7fff001fed89 = 0xfe;
    *(uint64_t*)0x7fff001fed88 = v5148;

    // 0x1811bc65c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t448;
    *(uint8_t*)0x7fff001fed6e = t449;
    *(uint8_t*)0x7fff001fed6d = t450;
    *(uint8_t*)0x7fff001fed6c = t451;
    *(uint8_t*)0x7fff001fed6b = t452;
    *(uint8_t*)0x7fff001fed6a = t453;
    *(uint8_t*)0x7fff001fed69 = t454;
    *(uint64_t*)0x7fff001fed68 = v5161;

    // 0x1811bc668: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v5174;

    // 0x1811bc677: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t455;
    *(uint8_t*)0x7fff001fed4e = t456;
    *(uint8_t*)0x7fff001fed4d = t457;
    *(uint8_t*)0x7fff001fed4c = t458;
    *(uint8_t*)0x7fff001fed4b = t459;
    *(uint8_t*)0x7fff001fed4a = t460;
    *(uint8_t*)0x7fff001fed49 = t461;
    *(uint64_t*)0x7fff001fed48 = v5187;

    // 0x1811bc686: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t462;
    *(uint8_t*)0x7fff001fed56 = t463;
    *(uint8_t*)0x7fff001fed55 = t464;
    *(uint8_t*)0x7fff001fed54 = t465;
    *(uint8_t*)0x7fff001fed53 = t466;
    *(uint8_t*)0x7fff001fed52 = t467;
    *(uint8_t*)0x7fff001fed51 = t468;
    *(uint64_t*)0x7fff001fed50 = v5200;

    // 0x1811bc69d: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5215;

    // 0x1811bc6ac: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5228;

    // 0x1811bc6bb: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x4f;
    *(uint8_t*)0x7fff001fed9e = 0x47;
    *(uint8_t*)0x7fff001fed9d = 0x70;
    *(uint8_t*)0x7fff001fed9c = 0x8a;
    *(uint8_t*)0x7fff001fed9b = 0xb5;
    *(uint8_t*)0x7fff001fed9a = 0xa5;
    *(uint8_t*)0x7fff001fed99 = 0xb;
    *(uint64_t*)0x7fff001fed98 = v5241;

    // 0x1811bc6ca: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x5e;
    *(uint8_t*)0x7fff001feda6 = 0x55;
    *(uint8_t*)0x7fff001feda5 = 0x5b;
    *(uint8_t*)0x7fff001feda4 = 0x78;
    *(uint8_t*)0x7fff001feda3 = 0xff;
    *(uint8_t*)0x7fff001feda2 = 0x3e;
    *(uint8_t*)0x7fff001feda1 = 0x6e;
    *(uint64_t*)0x7fff001feda0 = v5254;

    // 0x1811bc6dc: movups xmmword ptr [rcx + r15], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x1811bc6e9: mov qword ptr [r12 + r15], rcx
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v5290;

    // 0x1811bc70b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811bc713: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x1811bc740: mov dword ptr [rcx + r15], r14d
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint8_t*)0x7fff001ff118 = 0x0;
    *(uint32_t*)0x7fff001ff118 = 0x0;

    // 0x1811bc74f: mov byte ptr [rcx + r15], r14b
    *(uint8_t*)0x7fff001ff11c = 0x0;

    // 0x1811bc7b0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t469;
    *(uint8_t*)0x7fff001fee26 = t470;
    *(uint8_t*)0x7fff001fee25 = t471;
    *(uint8_t*)0x7fff001fee24 = t472;
    *(uint8_t*)0x7fff001fee23 = t473;
    *(uint8_t*)0x7fff001fee22 = t474;
    *(uint8_t*)0x7fff001fee21 = t475;
    *(uint64_t*)0x7fff001fee20 = v5545;

    // 0x1811bc84b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t476;
    *(uint8_t*)0x7fff001fedee = t477;
    *(uint8_t*)0x7fff001feded = t478;
    *(uint8_t*)0x7fff001fedec = t479;
    *(uint8_t*)0x7fff001fedeb = t480;
    *(uint8_t*)0x7fff001fedea = t481;
    *(uint8_t*)0x7fff001fede9 = t482;
    *(uint64_t*)0x7fff001fede8 = v5718;

    // 0x1811bc8aa: movzx esi, dil
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x1811bc8c5: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t485;
    *(uint8_t*)0x7fff001fedd6 = t486;
    *(uint8_t*)0x7fff001fedd5 = t487;
    *(uint8_t*)0x7fff001fedd4 = t488;
    *(uint8_t*)0x7fff001fedd3 = t489;
    *(uint8_t*)0x7fff001fedd2 = t490;
    *(uint8_t*)0x7fff001fedd1 = t491;
    *(uint64_t*)0x7fff001fedd0 = v5852;

    // 0x1811bc8d7: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5882;

    // 0x1811bc945: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xf2;
    *(uint8_t*)0x7fff001fedde = 0x3f;
    *(uint8_t*)0x7fff001feddd = 0x21;
    *(uint8_t*)0x7fff001feddc = 0x1a;
    *(uint8_t*)0x7fff001feddb = 0xda;
    *(uint8_t*)0x7fff001fedda = 0x19;
    *(uint8_t*)0x7fff001fedd9 = 0x94;
    *(uint64_t*)0x7fff001fedd8 = v6015;

    // 0x1811bc987: and r8d, edi
    *(bytes<0>*)<sym> = t492;

    // 0x1811bc9a2: cmp rdx, r9
    *(bytes<0>*)<sym> = t493;

    // 0x1811bc9a5: adc ecx, r15d
    *(bytes<0>*)<sym> = t494;

    // 0x1811bc9ab: cmp rdx, rax
    *(bytes<0>*)<sym> = t495;

    // 0x1811bc9ae: sbb ecx, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x1811bc9d3: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = t497;
    *(uint8_t*)0x7fff001fee0e = t498;
    *(uint8_t*)0x7fff001fee0d = t499;
    *(uint8_t*)0x7fff001fee0c = t500;
    *(uint8_t*)0x7fff001fee0b = t501;
    *(uint8_t*)0x7fff001fee0a = t502;
    *(uint8_t*)0x7fff001fee09 = t503;
    *(uint64_t*)0x7fff001fee08 = v6227;

    // 0x1811bcaf9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t504;
    *(uint8_t*)0x7fff001fee16 = t505;
    *(uint8_t*)0x7fff001fee15 = t506;
    *(uint8_t*)0x7fff001fee14 = t507;
    *(uint8_t*)0x7fff001fee13 = t508;
    *(uint8_t*)0x7fff001fee12 = t509;
    *(uint8_t*)0x7fff001fee11 = t510;
    *(uint64_t*)0x7fff001fee10 = v6569;

    // 0x1811bcc2b: movzx r8d, bl
    *(bytes<0>*)<sym> = t511;
    *(bytes<0>*)<sym> = t512;

    // 0x1811bcc36: and r8d, r11d
    *(bytes<0>*)<sym> = t513;

    // 0x1811bccd1: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t514;
    *(uint8_t*)0x7fff001fee46 = t515;
    *(uint8_t*)0x7fff001fee45 = t516;
    *(uint8_t*)0x7fff001fee44 = t517;
    *(uint8_t*)0x7fff001fee43 = t518;
    *(uint8_t*)0x7fff001fee42 = t519;
    *(uint8_t*)0x7fff001fee41 = t520;
    *(uint64_t*)0x7fff001fee40 = v7121;

    // 0x1811bccd9: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
    *(uint64_t*)0x7fff001fee48 = v7134;

    // 0x1811bcce2: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t528;
    *(uint8_t*)0x7fff001fee7e = t529;
    *(uint8_t*)0x7fff001fee7d = t530;
    *(uint8_t*)0x7fff001fee7c = t531;
    *(uint8_t*)0x7fff001fee7b = t532;
    *(uint8_t*)0x7fff001fee7a = t533;
    *(uint8_t*)0x7fff001fee79 = t534;
    *(uint64_t*)0x7fff001fee78 = v7147;

    // 0x1811bcceb: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t535;
    *(uint8_t*)0x7fff001feebe = t536;
    *(uint8_t*)0x7fff001feebd = t537;
    *(uint8_t*)0x7fff001feebc = t538;
    *(uint8_t*)0x7fff001feebb = t539;
    *(uint8_t*)0x7fff001feeba = t540;
    *(uint8_t*)0x7fff001feeb9 = t541;
    *(uint64_t*)0x7fff001feeb8 = v7160;

    // 0x1811bccf0: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t542;
    *(uint8_t*)0x7fff001feec6 = t543;
    *(uint8_t*)0x7fff001feec5 = t544;
    *(uint8_t*)0x7fff001feec4 = t545;
    *(uint8_t*)0x7fff001feec3 = t546;
    *(uint8_t*)0x7fff001feec2 = t547;
    *(uint8_t*)0x7fff001feec1 = t548;
    *(uint64_t*)0x7fff001feec0 = v6511;

    // 0x1811bccfc: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t549;
    *(uint8_t*)0x7fff001fef66 = t550;
    *(uint8_t*)0x7fff001fef65 = t551;
    *(uint8_t*)0x7fff001fef64 = t552;
    *(uint8_t*)0x7fff001fef63 = t553;
    *(uint8_t*)0x7fff001fef62 = t554;
    *(uint8_t*)0x7fff001fef61 = t555;
    *(uint64_t*)0x7fff001fef60 = v7184;

    // 0x1811bcd04: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t556;
    *(uint8_t*)0x7fff001fefb6 = t557;
    *(uint8_t*)0x7fff001fefb5 = t558;
    *(uint8_t*)0x7fff001fefb4 = t559;
    *(uint8_t*)0x7fff001fefb3 = t560;
    *(uint8_t*)0x7fff001fefb2 = t561;
    *(uint8_t*)0x7fff001fefb1 = t562;
    *(uint64_t*)0x7fff001fefb0 = v6878;

    // 0x1811bcd0c: mov qword ptr [r12 + 0x180], r8
    *(uint64_t*)0x7fff001fefc0 = v7087;

    // 0x1811bcd14: mov qword ptr [r12 + 0x188], rsi
    *(uint64_t*)0x7fff001fefc8 = v7103;

    // 0x1811bcd22: movzx eax, al
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1811bcd4b: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v7266;

    // 0x1811bcdeb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t565;
    *(uint8_t*)0x7fff001fefde = t566;
    *(uint8_t*)0x7fff001fefdd = t567;
    *(uint8_t*)0x7fff001fefdc = t568;
    *(uint8_t*)0x7fff001fefdb = t569;
    *(uint8_t*)0x7fff001fefda = t570;
    *(uint8_t*)0x7fff001fefd9 = t571;
    *(uint64_t*)0x7fff001fefd8 = v7421;

    // 0x1811bce3d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t572;
    *(uint8_t*)0x7fff001fefe6 = t573;
    *(uint8_t*)0x7fff001fefe5 = t574;
    *(uint8_t*)0x7fff001fefe4 = t575;
    *(uint8_t*)0x7fff001fefe3 = t576;
    *(uint8_t*)0x7fff001fefe2 = t577;
    *(uint8_t*)0x7fff001fefe1 = t578;
    *(uint64_t*)0x7fff001fefe0 = v7500;

    // 0x1811bceac: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t579;
    *(uint8_t*)0x7fff001fefee = t580;
    *(uint8_t*)0x7fff001fefed = t581;
    *(uint8_t*)0x7fff001fefec = t582;
    *(uint8_t*)0x7fff001fefeb = t583;
    *(uint8_t*)0x7fff001fefea = t584;
    *(uint8_t*)0x7fff001fefe9 = t585;
    *(uint64_t*)0x7fff001fefe8 = v7615;

    // 0x1811bcecc: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v7648;

    // 0x1803a0db4: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x1803a0db9;

    // 0x1803a0dc1: call 0x180199558
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x1803a0dc6;

    // 0x180199558: push r15
    *(uint8_t*)0x7fff001feff7 = t586;
    *(uint8_t*)0x7fff001feff6 = t587;
    *(uint8_t*)0x7fff001feff5 = t588;
    *(uint8_t*)0x7fff001feff4 = t589;
    *(uint8_t*)0x7fff001feff3 = t590;
    *(uint8_t*)0x7fff001feff2 = t591;
    *(uint8_t*)0x7fff001feff1 = t592;
    *(uint64_t*)0x7fff001feff0 = v7904;

    // 0x18019955a: push r14
    *(uint8_t*)0x7fff001fefef = t593;
    *(uint8_t*)0x7fff001fefee = t594;
    *(uint8_t*)0x7fff001fefed = t595;
    *(uint8_t*)0x7fff001fefec = t596;
    *(uint8_t*)0x7fff001fefeb = t597;
    *(uint8_t*)0x7fff001fefea = t598;
    *(uint8_t*)0x7fff001fefe9 = t599;
    *(uint64_t*)0x7fff001fefe8 = v7908;

    // 0x18019955c: push r13
    *(uint8_t*)0x7fff001fefe7 = t600;
    *(uint8_t*)0x7fff001fefe6 = t601;
    *(uint8_t*)0x7fff001fefe5 = t602;
    *(uint8_t*)0x7fff001fefe4 = t603;
    *(uint8_t*)0x7fff001fefe3 = t604;
    *(uint8_t*)0x7fff001fefe2 = t605;
    *(uint8_t*)0x7fff001fefe1 = t606;
    *(uint64_t*)0x7fff001fefe0 = v7928;

    // 0x18019955e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7918;

    // 0x180199560: push rsi
    *(uint8_t*)0x7fff001fefd7 = t607;
    *(uint8_t*)0x7fff001fefd6 = t608;
    *(uint8_t*)0x7fff001fefd5 = t609;
    *(uint8_t*)0x7fff001fefd4 = t610;
    *(uint8_t*)0x7fff001fefd3 = t611;
    *(uint8_t*)0x7fff001fefd2 = t612;
    *(uint8_t*)0x7fff001fefd1 = t613;
    *(uint64_t*)0x7fff001fefd0 = v7924;

    // 0x180199561: push rdi
    *(uint8_t*)0x7fff001fefcf = t614;
    *(uint8_t*)0x7fff001fefce = t615;
    *(uint8_t*)0x7fff001fefcd = t616;
    *(uint8_t*)0x7fff001fefcc = t617;
    *(uint8_t*)0x7fff001fefcb = t618;
    *(uint8_t*)0x7fff001fefca = t619;
    *(uint8_t*)0x7fff001fefc9 = t620;
    *(uint64_t*)0x7fff001fefc8 = v7882;

    // 0x180199562: push rbp
    *(uint8_t*)0x7fff001fefc7 = t621;
    *(uint8_t*)0x7fff001fefc6 = t622;
    *(uint8_t*)0x7fff001fefc5 = t623;
    *(uint8_t*)0x7fff001fefc4 = t624;
    *(uint8_t*)0x7fff001fefc3 = t625;
    *(uint8_t*)0x7fff001fefc2 = t626;
    *(uint8_t*)0x7fff001fefc1 = t627;
    *(uint64_t*)0x7fff001fefc0 = v7938;

    // 0x180199563: push rbx
    *(uint8_t*)0x7fff001fefbf = t628;
    *(uint8_t*)0x7fff001fefbe = t629;
    *(uint8_t*)0x7fff001fefbd = t630;
    *(uint8_t*)0x7fff001fefbc = t631;
    *(uint8_t*)0x7fff001fefbb = t632;
    *(uint8_t*)0x7fff001fefba = t633;
    *(uint8_t*)0x7fff001fefb9 = t634;
    *(uint64_t*)0x7fff001fefb8 = v7916;

    // 0x180199568: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = t635;
    *(uint8_t*)0x7fff001fefb6 = t636;
    *(uint8_t*)0x7fff001fefb5 = t637;
    *(uint8_t*)0x7fff001fefb4 = t638;
    *(uint8_t*)0x7fff001fefb3 = t639;
    *(uint8_t*)0x7fff001fefb2 = t640;
    *(uint8_t*)0x7fff001fefb1 = t641;
    *(uint64_t*)0x7fff001fefb0 = v7898;

    // 0x18019962d: mov qword ptr [rsp + 0x20], r8
    *(uint8_t*)0x7fff001fefa7 = t642;
    *(uint8_t*)0x7fff001fefa6 = t643;
    *(uint8_t*)0x7fff001fefa5 = t644;
    *(uint8_t*)0x7fff001fefa4 = t645;
    *(uint8_t*)0x7fff001fefa3 = t646;
    *(uint8_t*)0x7fff001fefa2 = t647;
    *(uint8_t*)0x7fff001fefa1 = t648;
    *(uint64_t*)0x7fff001fefa0 = v8208;

    // 0x180199638: call rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x19;
    *(uint8_t*)0x7fff001fef79 = 0x96;
    *(uint64_t*)0x7fff001fef78 = 0x18019963a;

    // 0xba55b3fbcac2fe6e: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t649;
    *(uint8_t*)0xba55b3fbcac2fe6e = t649;

    // 0xba55b3fbcac2fe70: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t650;
    *(uint8_t*)0xba55b3fbcac2fe6e = t650;

    // 0xba55b3fbcac2fe72: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t651;
    *(uint8_t*)0xba55b3fbcac2fe6e = t651;

    // 0xba55b3fbcac2fe74: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t652;
    *(uint8_t*)0xba55b3fbcac2fe6e = t652;

    // 0xba55b3fbcac2fe76: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t653;
    *(uint8_t*)0xba55b3fbcac2fe6e = t653;

    // 0xba55b3fbcac2fe78: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t654;
    *(uint8_t*)0xba55b3fbcac2fe6e = t654;

    // 0xba55b3fbcac2fe7a: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t655;
    *(uint8_t*)0xba55b3fbcac2fe6e = t655;

    // 0xba55b3fbcac2fe7c: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t656;
    *(uint8_t*)0xba55b3fbcac2fe6e = t656;

    // 0xba55b3fbcac2fe7e: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t657;
    *(uint8_t*)0xba55b3fbcac2fe6e = t657;

    // 0xba55b3fbcac2fe80: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t658;
    *(uint8_t*)0xba55b3fbcac2fe6e = t658;

    // 0xba55b3fbcac2fe82: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t659;
    *(uint8_t*)0xba55b3fbcac2fe6e = t659;

    // 0xba55b3fbcac2fe84: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t660;
    *(uint8_t*)0xba55b3fbcac2fe6e = t660;

    // 0xba55b3fbcac2fe86: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t661;
    *(uint8_t*)0xba55b3fbcac2fe6e = t661;

    // 0xba55b3fbcac2fe88: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t662;
    *(uint8_t*)0xba55b3fbcac2fe6e = t662;

    // 0xba55b3fbcac2fe8a: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t663;
    *(uint8_t*)0xba55b3fbcac2fe6e = t663;

    // 0xba55b3fbcac2fe8c: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t664;
    *(uint8_t*)0xba55b3fbcac2fe6e = t664;

    // 0xba55b3fbcac2fe8e: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t665;
    *(uint8_t*)0xba55b3fbcac2fe6e = t665;

    // 0xba55b3fbcac2fe90: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t666;
    *(uint8_t*)0xba55b3fbcac2fe6e = t666;

    // 0xba55b3fbcac2fe92: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t667;
    *(uint8_t*)0xba55b3fbcac2fe6e = t667;

    // 0xba55b3fbcac2fe94: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t668;
    *(uint8_t*)0xba55b3fbcac2fe6e = t668;

    // 0xba55b3fbcac2fe96: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t669;
    *(uint8_t*)0xba55b3fbcac2fe6e = t669;

    // 0xba55b3fbcac2fe98: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t670;
    *(uint8_t*)0xba55b3fbcac2fe6e = t670;

    // 0xba55b3fbcac2fe9a: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t671;
    *(uint8_t*)0xba55b3fbcac2fe6e = t671;

    // 0xba55b3fbcac2fe9c: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t672;
    *(uint8_t*)0xba55b3fbcac2fe6e = t672;

    // 0xba55b3fbcac2fe9e: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t673;
    *(uint8_t*)0xba55b3fbcac2fe6e = t673;

    // 0xba55b3fbcac2fea0: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t674;
    *(uint8_t*)0xba55b3fbcac2fe6e = t674;

    // 0xba55b3fbcac2fea2: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t675;
    *(uint8_t*)0xba55b3fbcac2fe6e = t675;

    // 0xba55b3fbcac2fea4: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t676;
    *(uint8_t*)0xba55b3fbcac2fe6e = t676;

    // 0xba55b3fbcac2fea6: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t677;
    *(uint8_t*)0xba55b3fbcac2fe6e = t677;

    // 0xba55b3fbcac2fea8: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t678;
    *(uint8_t*)0xba55b3fbcac2fe6e = t678;

    // 0xba55b3fbcac2feaa: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t679;
    *(uint8_t*)0xba55b3fbcac2fe6e = t679;

    // 0xba55b3fbcac2feac: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t680;
    *(uint8_t*)0xba55b3fbcac2fe6e = t680;

    // 0xba55b3fbcac2feae: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t681;
    *(uint8_t*)0xba55b3fbcac2fe6e = t681;

    // 0xba55b3fbcac2feb0: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t682;
    *(uint8_t*)0xba55b3fbcac2fe6e = t682;

    // 0xba55b3fbcac2feb2: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t683;
    *(uint8_t*)0xba55b3fbcac2fe6e = t683;

    // 0xba55b3fbcac2feb4: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t684;
    *(uint8_t*)0xba55b3fbcac2fe6e = t684;

    // 0xba55b3fbcac2feb6: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t685;
    *(uint8_t*)0xba55b3fbcac2fe6e = t685;

    // 0xba55b3fbcac2feb8: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t686;
    *(uint8_t*)0xba55b3fbcac2fe6e = t686;

    // 0xba55b3fbcac2feba: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t687;
    *(uint8_t*)0xba55b3fbcac2fe6e = t687;

    // 0xba55b3fbcac2febc: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t688;
    *(uint8_t*)0xba55b3fbcac2fe6e = t688;

    // 0xba55b3fbcac2febe: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t689;
    *(uint8_t*)0xba55b3fbcac2fe6e = t689;

    // 0xba55b3fbcac2fec0: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t690;
    *(uint8_t*)0xba55b3fbcac2fe6e = t690;

    // 0xba55b3fbcac2fec2: add byte ptr [rax], al
    *(uint8_t*)0xba55b3fbcac2fe6e = t691;
    *(uint8_t*)0xba55b3fbcac2fe6e = t691;
```
