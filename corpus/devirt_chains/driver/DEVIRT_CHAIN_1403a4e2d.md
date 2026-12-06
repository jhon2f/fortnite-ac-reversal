# Devirtualized pseudocode — chain driver_1403a4e2d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a4e2d` |
| seed | `0x679ccf0e1a8ef20c` |
| insns_emulated | `3150` |
| expected_insns | `951` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd71dbdc7c624da13` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 906 |
| raw mem_writes | 5422 |
| stmts after lifting | 2138 |
| constant-only writes before fold | 927 |
| constant-only writes after fold  | 927 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 440 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0xd71dbdc7c624c961
   rcx = 0x0
   rdx = 0x7fff001ff300
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xd71dbdc7c624da15
```

## CSE common sub-expressions

```
    t1 = (v2955 + v3023)
    t2 = (v2940 + v3225)
    t3 = (v3537 + v3254)
    t4 = (v3780 ^ v3778)
    t5 = (v3782 * v3778)
    t6 = (v3793 >> 0x3c)
    t7 = (v3830 >> 0x3c)
    t8 = zext<?>(v3841)
    t9 = (v3834 >> (zext<64>(extract<7:0>(v3795)) & 0x3f))
   t10 = (v3872 ^ v3870)
   t11 = (v3874 * v3870)
   t12 = (v3885 >> 0x3c)
   t13 = (v3894 >> 0x3c)
   t14 = zext<?>(v3905)
   t15 = (v3898 >> (zext<64>(extract<7:0>(v3887)) & 0x3f))
   t16 = (v3844 ^ v3789)
   t17 = (v3915 * v3778)
   t18 = (v3908 ^ v3881)
   t19 = (v3926 * v3870)
   t20 = (v3922 ^ v3933)
   t21 = (v3946 ^ v3944)
   t22 = (v3948 * v3944)
   t23 = (v3959 >> 0x3c)
   t24 = (v3968 >> 0x3c)
   t25 = zext<?>(v3979)
   t26 = (v3972 >> (zext<64>(extract<7:0>(v3961)) & 0x3f))
   t27 = (v3989 + v3937)
   t28 = (v3982 ^ v3955)
   t29 = (v3999 * v3944)
   t30 = (v4006 ^ v3933)
   t31 = (v4019 ^ v4017)
   t32 = (v4021 * v4017)
   t33 = (v4032 >> 0x3c)
   t34 = (v4041 >> 0x3c)
   t35 = zext<?>(v4052)
   t36 = (v4045 >> (zext<64>(extract<7:0>(v4034)) & 0x3f))
   t37 = (v4062 ^ v4010)
   t38 = (v4055 ^ v4028)
   t39 = (v4071 * v4017)
   t40 = (v4078 ^ v3933)
   t41 = (v4089 ^ v4082)
   t42 = (v4091 | v4064)
   t43 = concat(0x0, ((v4110 == 1) ? 0x1 : 0x0))
   t44 = (v2940 ^ v4114)
   t45 = (v4116 * v4114)
   t46 = (v4127 >> 0x3c)
   t47 = (v4136 >> 0x3c)
   t48 = zext<?>(v4147)
   t49 = (v4140 >> (zext<64>(extract<7:0>(v4129)) & 0x3f))
   t50 = (v4150 ^ v4123)
   t51 = (v4172 * v4114)
   t52 = (v4179 ^ v3933)
   t53 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4204)
   t55 = (v4229 ^ v4225)
   t56 = (v4231 * v4225)
   t57 = (v4242 >> 0x3c)
   t58 = (v4270 >> 0x36)
   t59 = zext<?>(v4281)
   t60 = (v4274 >> (zext<64>(extract<7:0>(v4244)) & 0x3f))
   t61 = (v4284 ^ v4238)
   t62 = (v4300 ^ v4298)
   t63 = (v4302 * v4298)
   t64 = (v4313 >> 0x3c)
   t65 = (v4322 >> 0x36)
   t66 = zext<?>(v4333)
   t67 = (v4326 >> (zext<64>(extract<7:0>(v4315)) & 0x3f))
   t68 = (v4291 * v4225)
   t69 = (v4336 ^ v4309)
   t70 = (v4347 * v4298)
   t71 = (v4354 ^ v4343)
   t72 = (v4367 ^ v4365)
   t73 = (v4369 * v4365)
   t74 = (v4380 >> 0x3c)
   t75 = (v4389 >> 0x36)
   t76 = zext<?>(v4400)
   t77 = (v4393 >> (zext<64>(extract<7:0>(v4382)) & 0x3f))
   t78 = (v4410 ^ v4358)
   t79 = (v4403 ^ v4376)
   t80 = (v4419 * v4365)
   t81 = (v4426 ^ v4343)
   t82 = (v4437 ^ v4430)
   t83 = (v3991 * v4212)
   t84 = (v4472 - v4446)
   t85 = (v4439 | v4412)
   t86 = concat(extract<63:8>(v4212), ((v4491 == 1) ? 0x1 : 0x0))
   t87 = (v4514 ^ v4512)
   t88 = (v4516 * v4512)
   t89 = (v4527 >> 0x3c)
   t90 = (v4536 >> 0x36)
   t91 = zext<?>(v4547)
   t92 = (v4540 >> (zext<64>(extract<7:0>(v4529)) & 0x3f))
   t93 = (v4550 ^ v4523)
   t94 = (v4572 * v4512)
   t95 = concat(0x0, (0x1 & ((v4491 == 1) ? 0x1 : 0x0)))
   t96 = (v4579 ^ v4343)
   t97 = concat(0x0, ((v4614 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4621)
   t99 = (v4626 ^ v4624)
  t100 = (v4628 * v4624)
  t101 = (v4639 >> 0x3c)
  t102 = (v4648 >> 0x36)
  t103 = zext<?>(v4661)
  t104 = (v4654 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
  t105 = zext<?>(v4671)
  t106 = (v4664 ^ v4650)
  t107 = (v4690 * v4624)
  t108 = (v4697 ^ v4343)
  t109 = (v4482 + v4446)
  t110 = (v4727 - v4719)
  t111 = (v4737 + v4729)
  t112 = (v4739 * v4672)
  t113 = (v4792 ^ v4788)
  t114 = (v4794 * v4788)
  t115 = (v4805 >> 0x3c)
  t116 = (v4833 >> 0x2c)
  t117 = zext<?>(v4844)
  t118 = (v4837 >> (zext<64>(extract<7:0>(v4807)) & 0x3f))
  t119 = (v4751 + v4719)
  t120 = (v4866 ^ v4864)
  t121 = (v4868 * v4864)
  t122 = (v4879 >> 0x3c)
  t123 = (v4888 >> 0x2c)
  t124 = zext<?>(v4899)
  t125 = (v4892 >> (zext<64>(extract<7:0>(v4881)) & 0x3f))
  t126 = (v4847 ^ v4801)
  t127 = (v4909 * v4788)
  t128 = (v4902 ^ v4875)
  t129 = (v4920 * v4864)
  t130 = (v4927 ^ v4916)
  t131 = (v4940 ^ v4938)
  t132 = (v4942 * v4938)
  t133 = (v4953 >> 0x3c)
  t134 = (v4962 >> 0x2c)
  t135 = zext<?>(v4973)
  t136 = (v4966 >> (zext<64>(extract<7:0>(v4955)) & 0x3f))
  t137 = (v4983 ^ v4931)
  t138 = (v4976 ^ v4949)
  t139 = (v5005 * v4938)
  t140 = (v5012 ^ v4916)
  t141 = (v5023 ^ v5016)
  t142 = (v5065 - v4862)
  t143 = (v5081 | v5025)
  t144 = concat(extract<63:8>(v4875), ((v5088 == 1) ? 0x1 : 0x0))
  t145 = (v5094 ^ v5092)
  t146 = (v5096 * v5092)
  t147 = (v5107 >> 0x3c)
  t148 = (v5116 >> 0x2c)
  t149 = zext<?>(v5127)
  t150 = (v5120 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
  t151 = (v5130 ^ v5103)
  t152 = (v5137 * v5092)
  t153 = concat(0x0, (0x1 & ((v5088 == 1) ? 0x1 : 0x0)))
  t154 = (v5144 ^ v4916)
  t155 = (v5162 ^ v5155)
  t156 = concat(0x0, ((v5169 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5187)
  t158 = zext<?>(v5190)
  t159 = (v5213 ^ v5211)
  t160 = (v5215 * v5211)
  t161 = (v5226 >> 0x3c)
  t162 = (v5235 >> 0x2c)
  t163 = zext<?>(v5246)
  t164 = (v5239 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
  t165 = (v5249 ^ v5222)
  t166 = (v5256 * v5211)
  t167 = (v5263 ^ v4916)
  t168 = (v5285 - v4862)
  t169 = (v5287 - v5079)
  t170 = (v5329 ^ v5327)
  t171 = (v5331 * v5327)
  t172 = (v5342 >> 0x3c)
  t173 = (v5379 >> 0x20)
  t174 = zext<?>(v5390)
  t175 = (v5383 >> (zext<64>(extract<7:0>(v5344)) & 0x3f))
  t176 = (v5400 + v5306)
  t177 = (v5393 ^ v5338)
  t178 = (v5410 * v5327)
  t179 = (v5423 ^ v5421)
  t180 = (v5427 * v5421)
  t181 = (v5438 >> 0x3c)
  t182 = (v5447 >> 0x20)
  t183 = zext<?>(v5460)
  t184 = (v5453 >> (zext<64>(extract<7:0>(v5440)) & 0x3f))
  t185 = (v5463 ^ v5434)
  t186 = (v5470 * v5421)
  t187 = (v5477 ^ v5417)
  t188 = (v5488 ^ v5481)
  t189 = (v5499 ^ v5497)
  t190 = (v5501 * v5497)
  t191 = (v5512 >> 0x3c)
  t192 = (v5521 >> 0x20)
  t193 = zext<?>(v5536)
  t194 = (v5529 >> (zext<64>(extract<7:0>(v5514)) & 0x3f))
  t195 = (v5539 ^ v5508)
  t196 = (v5546 * v5497)
  t197 = (v5553 ^ v5417)
  t198 = (v5564 ^ v5557)
  t199 = (v5402 * v5198)
  t200 = (v5314 + v5573)
  t201 = (v5599 + v4862)
  t202 = (v5620 - v5601)
  t203 = (v5566 | v5490)
  t204 = concat(extract<63:8>(v5490), ((v5663 == 1) ? 0x1 : 0x0))
  t205 = concat(extract<63:8>(v5490), (((v5663 == 1) ? 0x1 : 0x0) & 0x1))
  t206 = (v5676 ^ v5674)
  t207 = (v5678 * v5674)
  t208 = (v5689 >> 0x3c)
  t209 = (v5698 >> 0x20)
  t210 = zext<?>(v5709)
  t211 = (v5702 >> (zext<64>(extract<7:0>(v5691)) & 0x3f))
  t212 = (v5712 ^ v5685)
  t213 = (v5719 * v5674)
  t214 = (v5726 ^ v5417)
  t215 = concat(0x0, ((v5745 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v5752)
  t217 = zext<?>(v5755)
  t218 = (v5765 * v5767)
  t219 = (v5769 + v5775)
  t220 = (v5791 * v5767)
  t221 = (v5797 * v5767)
  t222 = (v5775 + v5767)
  t223 = (v5793 + v5775)
  t224 = (v5799 + v5775)
  t225 = (v5775 + v5425)
  t226 = (v5829 * v5425)
  t227 = (v5850 * v5848)
  t228 = (v5867 * v5425)
  t229 = (v5831 ^ v5878)
  t230 = (v5880 * v5878)
  t231 = (v5891 >> 0x3c)
  t232 = concat(extract<63:8>(v5852), 0x20)
  t233 = (v5900 >> 0x20)
  t234 = zext<?>(v5911)
  t235 = (v5904 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
  t236 = (v5914 ^ v5887)
  t237 = (v5921 * v5878)
  t238 = (v5928 ^ v5417)
  t239 = (v5932 - v4862)
  t240 = (v5939 - v5079)
  t241 = (v5947 - v5573)
  t242 = (v5955 - v5963)
  t243 = (v5973 + v5965)
  t244 = (v5983 + v2792)
  t245 = (v5985 + v5963)
  t246 = (v6003 + v6001)
  t247 = (v5975 * v5763)
  t248 = (v6005 + v6024)
  t249 = (v5783 - v6051)
  t250 = (v6058 * v6066)
  t251 = (v5803 - v6051)
  t252 = (v6072 - v6068)
  t253 = (v5805 - v6051)
  t254 = (v6088 - v6068)
  t255 = (v5813 - v6051)
  t256 = (v6104 - v6068)
  t257 = (v5821 - v6051)
  t258 = (v6120 - v6068)
  t259 = (v6138 + v6068)
  t260 = (v6096 - v6156)
  t261 = (v6112 - v6156)
  t262 = (v6128 - v6156)
  t263 = (v6146 + v6156)
  t264 = (v6160 * v6192)
  t265 = (v6168 - v6194)
  t266 = (v6176 - v6194)
  t267 = (v6184 + v6194)
  t268 = (v6222 | v5052)
  t269 = (v6198 * v6224)
  t270 = (v6206 - v6242)
  t271 = (v6214 + v6242)
  t272 = (v6262 + v6254)
  t273 = (v6272 | v6274)
  t274 = (v6246 * v6276)
  t275 = (v6264 + v6294)
  t276 = (v6306 * v6308)
  t277 = (v6324 | v6154)
  t278 = (v6344 * v6316)
  t279 = (v6310 - v6350)
  t280 = (v6358 * v6192)
  t281 = (v6346 + v6368)
  t282 = (v6316 - v6374)
  t283 = (v6401 - v6366)
  t284 = (v6366 + v6368)
  t285 = (v6403 - v6368)
  t286 = (v6382 * v6427)
  t287 = (v6411 + v6429)
  t288 = (v6419 - v6429)
  t289 = (v6449 + v6441)
  t290 = (v6451 * v6459)
  t291 = (v6461 + v6433)
  t292 = (v6475 + v5852)
  t293 = (v6487 + v6479)
  t294 = (v6501 + v6497)
  t295 = (v5874 - v6497)
  t296 = (v6519 | v6372)
  t297 = (v6521 | v6427)
  t298 = (v6528 | v5763)
  t299 = (v6537 * v6511)
  t300 = (v6544 + v6503)
  t301 = (v6556 | v4985)
  t302 = concat(extract<63:8>(v6511), 0x0)
  t303 = (v6558 | v5025)
  t304 = concat(extract<63:8>(v6548), ((v6583 == 0) ? 0x1 : 0x0))
  t305 = concat(extract<63:8>(v6548), (((v6583 == 0) ? 0x1 : 0x0) & 0xb2))
  t306 = zext<?>(v6650)
  t307 = (v6651 | v6459)
  t308 = (v6660 * v6653)
  t309 = (v6666 + v6662)
  t310 = (v6668 * v6136)
  t311 = (v6691 + v3042)
  t312 = (v6742 * v6744)
  t313 = (v6734 + v6744)
  t314 = (v6746 + v6734)
  t315 = (v6770 * v6778)
  t316 = (v6796 - v6780)
  t317 = (v6818 * v6778)
  t318 = (v6824 + v6820)
  t319 = (v6853 | v6851)
  t320 = (v6862 - v6780)
  t321 = (v6870 - v6814)
  t322 = (v6878 * v6851)
  t323 = (v6890 - v6780)
  t324 = (v6898 - v6814)
  t325 = (v6906 - v6886)
  t326 = (v6914 * v6535)
  t327 = (v6750 * v6855)
  t328 = (v6752 - v6926)
  t329 = (v6930 * v6535)
  t330 = (v6820 - v6838)
  t331 = (v6950 + v6942)
  t332 = (v6952 * v6851)
  t333 = (v6942 - v6960)
  t334 = (v6972 + v6964)
  t335 = (v6974 * v6535)
  t336 = (v6535 | v6855)
  t337 = (v6986 * v6693)
  t338 = (v6997 - v6993)
  t339 = (v7013 + v7005)
  t340 = (v7027 + v6993)
  t341 = (v7043 + v7035)
  t342 = (v7015 * v7053)
  t343 = (v7045 + v7055)
  t344 = (v7082 - v6780)
  t345 = (v6780 + v3254)
  t346 = (v7090 - v6814)
  t347 = (v7098 + v6814)
  t348 = (v7106 - v6886)
  t349 = (v7114 + v6886)
  t350 = (v7122 - v6922)
  t351 = (v7130 + v6922)
  t352 = (v7138 * v7053)
  t353 = (v7146 + v7154)
  t354 = (v6926 + v6714)
  t355 = (v7025 - v7188)
  t356 = (v7196 + v7181)
  t357 = (v7204 - v6938)
  t358 = (v7220 + v7212)
  t359 = (v7222 * v7053)
  t360 = (v7188 + v6938)
  t361 = (v7242 + v7234)
  t362 = (v7244 + v7230)
  t363 = (v7271 + v4701)
  t364 = (v7273 * v6851)
  t365 = (v7285 - v7281)
  t366 = (v7299 - v7281)
  t367 = (v7301 - v7295)
  t368 = (v7319 + v7317)
  t369 = (v7321 * v5191)
  t370 = (v7281 + v2792)
  t371 = (v7333 + v7295)
  t372 = (v7349 + v7341)
  t373 = (v7351 + v7329)
  t374 = (v7378 * v4205)
  t375 = (v6964 - v6982)
  t376 = (v7392 + v7384)
  t377 = (v7384 - v7402)
  t378 = (v7414 + v7406)
  t379 = (v7416 * v5763)
  t380 = (v7380 + v2921)
  t381 = (v7428 + v6834)
  t382 = (v7436 + v6960)
  t383 = (v7444 + v6982)
  t384 = (v7452 + v7402)
  t385 = (v7460 + v7424)
  t386 = (v7476 + v7468)
  t387 = (v7478 + v6028)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2050)
  t396 = extract<55:48>(v2050)
  t397 = extract<47:40>(v2050)
  t398 = extract<39:32>(v2050)
  t399 = extract<31:24>(v2050)
  t400 = extract<23:16>(v2050)
  t401 = extract<15:8>(v2050)
  t402 = extract<63:56>(v2054)
  t403 = extract<55:48>(v2054)
  t404 = extract<47:40>(v2054)
  t405 = extract<39:32>(v2054)
  t406 = extract<31:24>(v2054)
  t407 = extract<23:16>(v2054)
  t408 = extract<15:8>(v2054)
  t409 = extract<63:56>(v2058)
  t410 = extract<55:48>(v2058)
  t411 = extract<47:40>(v2058)
  t412 = extract<39:32>(v2058)
  t413 = extract<31:24>(v2058)
  t414 = extract<23:16>(v2058)
  t415 = extract<15:8>(v2058)
  t416 = extract<63:56>(v2056)
  t417 = extract<55:48>(v2056)
  t418 = extract<47:40>(v2056)
  t419 = extract<39:32>(v2056)
  t420 = extract<31:24>(v2056)
  t421 = extract<23:16>(v2056)
  t422 = extract<15:8>(v2056)
  t423 = extract<63:56>(v2051)
  t424 = extract<55:48>(v2051)
  t425 = extract<47:40>(v2051)
  t426 = extract<39:32>(v2051)
  t427 = extract<31:24>(v2051)
  t428 = extract<23:16>(v2051)
  t429 = extract<15:8>(v2051)
  t430 = extract<63:56>(v2053)
  t431 = extract<55:48>(v2053)
  t432 = extract<47:40>(v2053)
  t433 = extract<39:32>(v2053)
  t434 = extract<31:24>(v2053)
  t435 = extract<23:16>(v2053)
  t436 = extract<15:8>(v2053)
  t437 = extract<63:56>(v2055)
  t438 = extract<55:48>(v2055)
  t439 = extract<47:40>(v2055)
  t440 = extract<39:32>(v2055)
  t441 = extract<31:24>(v2055)
  t442 = extract<23:16>(v2055)
  t443 = extract<15:8>(v2055)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v2403)
  t452 = extract<55:48>(v2403)
  t453 = extract<47:40>(v2403)
  t454 = extract<39:32>(v2403)
  t455 = extract<31:24>(v2403)
  t456 = extract<23:16>(v2403)
  t457 = extract<15:8>(v2403)
  t458 = extract<63:56>(v2059)
  t459 = extract<55:48>(v2059)
  t460 = extract<47:40>(v2059)
  t461 = extract<39:32>(v2059)
  t462 = extract<31:24>(v2059)
  t463 = extract<23:16>(v2059)
  t464 = extract<15:8>(v2059)
  t465 = extract<63:56>(v2049)
  t466 = extract<55:48>(v2049)
  t467 = extract<47:40>(v2049)
  t468 = extract<39:32>(v2049)
  t469 = extract<31:24>(v2049)
  t470 = extract<23:16>(v2049)
  t471 = extract<15:8>(v2049)
  t472 = extract<63:56>(v2805)
  t473 = extract<55:48>(v2805)
  t474 = extract<47:40>(v2805)
  t475 = extract<39:32>(v2805)
  t476 = extract<31:24>(v2805)
  t477 = extract<23:16>(v2805)
  t478 = extract<15:8>(v2805)
  t479 = extract<63:56>(v2818)
  t480 = extract<55:48>(v2818)
  t481 = extract<47:40>(v2818)
  t482 = extract<39:32>(v2818)
  t483 = extract<31:24>(v2818)
  t484 = extract<23:16>(v2818)
  t485 = extract<15:8>(v2818)
  t486 = extract<63:56>(v2831)
  t487 = extract<55:48>(v2831)
  t488 = extract<47:40>(v2831)
  t489 = extract<39:32>(v2831)
  t490 = extract<31:24>(v2831)
  t491 = extract<23:16>(v2831)
  t492 = extract<15:8>(v2831)
  t493 = extract<63:56>(v2844)
  t494 = extract<55:48>(v2844)
  t495 = extract<47:40>(v2844)
  t496 = extract<39:32>(v2844)
  t497 = extract<31:24>(v2844)
  t498 = extract<23:16>(v2844)
  t499 = extract<15:8>(v2844)
  t500 = extract<63:56>(v2942)
  t501 = extract<55:48>(v2942)
  t502 = extract<47:40>(v2942)
  t503 = extract<39:32>(v2942)
  t504 = extract<31:24>(v2942)
  t505 = extract<23:16>(v2942)
  t506 = extract<15:8>(v2942)
  t507 = extract<31:24>(v2940)
  t508 = extract<23:16>(v2940)
  t509 = extract<15:8>(v2940)
  t510 = extract<7:0>(v2940)
  t511 = extract<31:0>(v2940)
  t512 = extract<63:56>(v3042)
  t513 = extract<55:48>(v3042)
  t514 = extract<47:40>(v3042)
  t515 = extract<39:32>(v3042)
  t516 = extract<31:24>(v3042)
  t517 = extract<23:16>(v3042)
  t518 = extract<15:8>(v3042)
  t519 = extract<31:0>(v3795)
  t520 = extract<31:0>(v3887)
  t521 = extract<31:0>(v3961)
  t522 = extract<31:0>(v4034)
  t523 = extract<31:0>(v4129)
  t524 = extract<63:56>(v3552)
  t525 = extract<55:48>(v3552)
  t526 = extract<47:40>(v3552)
  t527 = extract<39:32>(v3552)
  t528 = extract<31:24>(v3552)
  t529 = extract<23:16>(v3552)
  t530 = extract<15:8>(v3552)
  t531 = (v4183 - v4190)
  t532 = (extract<31:0>(v4202) & extract<31:0>(v4112))
  t533 = extract<63:56>(v4205)
  t534 = extract<55:48>(v4205)
  t535 = extract<47:40>(v4205)
  t536 = extract<39:32>(v4205)
  t537 = extract<31:24>(v4204)
  t538 = extract<23:16>(v4204)
  t539 = extract<15:8>(v4204)
  t540 = extract<31:0>(v4244)
  t541 = extract<31:0>(v4315)
  t542 = extract<31:0>(v4382)
  t543 = extract<31:0>(v4529)
  t544 = (v4592 - v4599)
  t545 = (0x1 & ((v4491 == 1) ? 0x1 : 0x0))
  t546 = zext<?>(v4620)
  t547 = extract<31:0>(v4641)
  t548 = (extract<31:0>(v4618) & v4621)
  t549 = extract<63:56>(v4672)
  t550 = extract<55:48>(v4672)
  t551 = extract<47:40>(v4672)
  t552 = extract<39:32>(v4672)
  t553 = extract<31:24>(v4671)
  t554 = extract<23:16>(v4671)
  t555 = extract<15:8>(v4671)
  t556 = extract<63:56>(v4701)
  t557 = extract<55:48>(v4701)
  t558 = extract<47:40>(v4701)
  t559 = extract<39:32>(v4701)
  t560 = extract<31:24>(v4701)
  t561 = extract<23:16>(v4701)
  t562 = extract<15:8>(v4701)
  t563 = extract<31:0>(v4807)
  t564 = extract<31:0>(v4881)
  t565 = extract<31:0>(v4955)
  t566 = extract<63:56>(v4985)
  t567 = extract<55:48>(v4985)
  t568 = extract<47:40>(v4985)
  t569 = extract<39:32>(v4985)
  t570 = extract<31:24>(v4985)
  t571 = extract<23:16>(v4985)
  t572 = extract<15:8>(v4985)
  t573 = extract<63:56>(v5025)
  t574 = extract<55:48>(v5025)
  t575 = extract<47:40>(v5025)
  t576 = extract<39:32>(v5025)
  t577 = extract<31:24>(v5025)
  t578 = extract<23:16>(v5025)
  t579 = extract<15:8>(v5025)
  t580 = extract<31:0>(v5109)
  t581 = extract<63:56>(v5164)
  t582 = extract<55:48>(v5164)
  t583 = extract<47:40>(v5164)
  t584 = extract<39:32>(v5164)
  t585 = extract<31:24>(v5164)
  t586 = extract<23:16>(v5164)
  t587 = extract<15:8>(v5164)
  t588 = (0x1 & ((v5088 == 1) ? 0x1 : 0x0))
  t589 = zext<?>(v5186)
  t590 = (extract<31:0>(v5184) & v5187)
  t591 = extract<63:56>(v5191)
  t592 = extract<55:48>(v5191)
  t593 = extract<47:40>(v5191)
  t594 = extract<39:32>(v5191)
  t595 = extract<31:24>(v5190)
  t596 = extract<23:16>(v5190)
  t597 = extract<15:8>(v5190)
  t598 = extract<31:0>(v5228)
  t599 = extract<63:56>(v5267)
  t600 = extract<55:48>(v5267)
  t601 = extract<47:40>(v5267)
  t602 = extract<39:32>(v5267)
  t603 = extract<31:24>(v5267)
  t604 = extract<23:16>(v5267)
  t605 = extract<15:8>(v5267)
  t606 = extract<63:56>(v4862)
  t607 = extract<55:48>(v4862)
  t608 = extract<47:40>(v4862)
  t609 = extract<39:32>(v4862)
  t610 = extract<31:24>(v4862)
  t611 = extract<23:16>(v4862)
  t612 = extract<15:8>(v4862)
  t613 = extract<63:56>(v5079)
  t614 = extract<55:48>(v5079)
  t615 = extract<47:40>(v5079)
  t616 = extract<39:32>(v5079)
  t617 = extract<31:24>(v5079)
  t618 = extract<23:16>(v5079)
  t619 = extract<15:8>(v5079)
  t620 = extract<31:0>(v5344)
  t621 = extract<31:0>(v5440)
  t622 = extract<31:0>(v5514)
  t623 = extract<63:56>(v5573)
  t624 = extract<55:48>(v5573)
  t625 = extract<47:40>(v5573)
  t626 = extract<39:32>(v5573)
  t627 = extract<31:24>(v5573)
  t628 = extract<23:16>(v5573)
  t629 = extract<15:8>(v5573)
  t630 = extract<63:56>(v5601)
  t631 = extract<55:48>(v5601)
  t632 = extract<47:40>(v5601)
  t633 = extract<39:32>(v5601)
  t634 = extract<31:24>(v5601)
  t635 = extract<23:16>(v5601)
  t636 = extract<15:8>(v5601)
  t637 = extract<63:56>(v5643)
  t638 = extract<55:48>(v5643)
  t639 = extract<47:40>(v5643)
  t640 = extract<39:32>(v5643)
  t641 = extract<31:24>(v5643)
  t642 = extract<23:16>(v5643)
  t643 = extract<15:8>(v5643)
  t644 = extract<31:0>(v5691)
  t645 = (v5730 - v5737)
  t646 = (((v5663 == 1) ? 0x1 : 0x0) & 0x1)
  t647 = zext<?>(v5751)
  t648 = (extract<31:0>(v5749) & v5752)
  t649 = extract<63:56>(v5833)
  t650 = extract<55:48>(v5833)
  t651 = extract<47:40>(v5833)
  t652 = extract<39:32>(v5833)
  t653 = extract<31:24>(v5833)
  t654 = extract<23:16>(v5833)
  t655 = extract<15:8>(v5833)
  t656 = extract<63:56>(v5852)
  t657 = extract<55:48>(v5852)
  t658 = extract<47:40>(v5852)
  t659 = extract<39:32>(v5852)
  t660 = extract<31:24>(v5852)
  t661 = extract<23:16>(v5852)
  t662 = extract<15:8>(v5852)
  t663 = extract<31:0>(v5893)
  t664 = extract<63:56>(v5763)
  t665 = extract<55:48>(v5763)
  t666 = extract<47:40>(v5763)
  t667 = extract<39:32>(v5763)
  t668 = extract<31:24>(v5755)
  t669 = extract<23:16>(v5755)
  t670 = extract<15:8>(v5755)
  t671 = extract<63:56>(v6028)
  t672 = extract<55:48>(v6028)
  t673 = extract<47:40>(v6028)
  t674 = extract<39:32>(v6028)
  t675 = extract<31:24>(v6028)
  t676 = extract<23:16>(v6028)
  t677 = extract<15:8>(v6028)
  t678 = extract<63:56>(v6224)
  t679 = extract<55:48>(v6224)
  t680 = extract<47:40>(v6224)
  t681 = extract<39:32>(v6224)
  t682 = extract<31:24>(v6224)
  t683 = extract<23:16>(v6224)
  t684 = extract<15:8>(v6224)
  t685 = extract<63:56>(v6276)
  t686 = extract<55:48>(v6276)
  t687 = extract<47:40>(v6276)
  t688 = extract<39:32>(v6276)
  t689 = extract<31:24>(v6276)
  t690 = extract<23:16>(v6276)
  t691 = extract<15:8>(v6276)
  t692 = extract<63:56>(v6326)
  t693 = extract<55:48>(v6326)
  t694 = extract<47:40>(v6326)
  t695 = extract<39:32>(v6326)
  t696 = extract<31:24>(v6326)
  t697 = extract<23:16>(v6326)
  t698 = extract<15:8>(v6326)
  t699 = extract<63:56>(v6587)
  t700 = extract<55:48>(v6587)
  t701 = extract<47:40>(v6587)
  t702 = extract<39:32>(v6587)
  t703 = extract<31:24>(v6587)
  t704 = extract<23:16>(v6587)
  t705 = extract<15:8>(v6587)
  t706 = extract<63:56>(v6298)
  t707 = extract<55:48>(v6298)
  t708 = extract<47:40>(v6298)
  t709 = extract<39:32>(v6298)
  t710 = extract<31:24>(v6298)
  t711 = extract<23:16>(v6298)
  t712 = extract<15:8>(v6298)
  t713 = extract<63:56>(v6465)
  t714 = extract<55:48>(v6465)
  t715 = extract<47:40>(v6465)
  t716 = extract<39:32>(v6465)
  t717 = extract<31:24>(v6465)
  t718 = extract<23:16>(v6465)
  t719 = extract<15:8>(v6465)
  t720 = extract<63:56>(v6548)
  t721 = extract<55:48>(v6548)
  t722 = extract<47:40>(v6548)
  t723 = extract<39:32>(v6548)
  t724 = extract<31:24>(v6548)
  t725 = extract<23:16>(v6548)
  t726 = extract<15:8>(v6548)
  t727 = (((v6583 == 0) ? 0x1 : 0x0) & 0xb2)
  t728 = zext<?>(v6649)
  t729 = extract<63:56>(v6676)
  t730 = extract<55:48>(v6676)
  t731 = extract<47:40>(v6676)
  t732 = extract<39:32>(v6676)
  t733 = extract<31:24>(v6676)
  t734 = extract<23:16>(v6676)
  t735 = extract<15:8>(v6676)
  t736 = extract<63:56>(v6693)
  t737 = extract<55:48>(v6693)
  t738 = extract<47:40>(v6693)
  t739 = extract<39:32>(v6693)
  t740 = extract<31:24>(v6693)
  t741 = extract<23:16>(v6693)
  t742 = extract<15:8>(v6693)
  t743 = extract<63:56>(v6834)
  t744 = extract<55:48>(v6834)
  t745 = extract<47:40>(v6834)
  t746 = extract<39:32>(v6834)
  t747 = extract<31:24>(v6834)
  t748 = extract<23:16>(v6834)
  t749 = extract<15:8>(v6834)
  t750 = extract<63:56>(v7059)
  t751 = extract<55:48>(v7059)
  t752 = extract<47:40>(v7059)
  t753 = extract<39:32>(v7059)
  t754 = extract<31:24>(v7059)
  t755 = extract<23:16>(v7059)
  t756 = extract<15:8>(v7059)
  t757 = extract<63:56>(v7158)
  t758 = extract<55:48>(v7158)
  t759 = extract<47:40>(v7158)
  t760 = extract<39:32>(v7158)
  t761 = extract<31:24>(v7158)
  t762 = extract<23:16>(v7158)
  t763 = extract<15:8>(v7158)
  t764 = extract<63:56>(v7252)
  t765 = extract<55:48>(v7252)
  t766 = extract<47:40>(v7252)
  t767 = extract<39:32>(v7252)
  t768 = extract<31:24>(v7252)
  t769 = extract<23:16>(v7252)
  t770 = extract<15:8>(v7252)
  t771 = extract<63:56>(v7359)
  t772 = extract<55:48>(v7359)
  t773 = extract<47:40>(v7359)
  t774 = extract<39:32>(v7359)
  t775 = extract<31:24>(v7359)
  t776 = extract<23:16>(v7359)
  t777 = extract<15:8>(v7359)
  t778 = extract<7:0>(v7552)
  t779 = (0x2 * extract<7:0>(v7552))
  t780 = (0x3 * extract<7:0>(v7552))
  t781 = (0x4 * extract<7:0>(v7552))
  t782 = (0x5 * extract<7:0>(v7552))
  t783 = (0x6 * extract<7:0>(v7552))
  t784 = (0x7 * extract<7:0>(v7552))
  t785 = (0x8 * extract<7:0>(v7552))
  t786 = (0x9 * extract<7:0>(v7552))
  t787 = (0xa * extract<7:0>(v7552))
  t788 = (0xb * extract<7:0>(v7552))
  t789 = (0xc * extract<7:0>(v7552))
  t790 = (0xd * extract<7:0>(v7552))
  t791 = (0xe * extract<7:0>(v7552))
  t792 = (0xf * extract<7:0>(v7552))
  t793 = (0x10 * extract<7:0>(v7552))
  t794 = (0x11 * extract<7:0>(v7552))
  t795 = (0x12 * extract<7:0>(v7552))
  t796 = (0x13 * extract<7:0>(v7552))
  t797 = (0x14 * extract<7:0>(v7552))
  t798 = (0x15 * extract<7:0>(v7552))
  t799 = (0x16 * extract<7:0>(v7552))
  t800 = (0x17 * extract<7:0>(v7552))
  t801 = (0x18 * extract<7:0>(v7552))
  t802 = (0x19 * extract<7:0>(v7552))
  t803 = (0x1a * extract<7:0>(v7552))
  t804 = (0x1b * extract<7:0>(v7552))
  t805 = (0x1c * extract<7:0>(v7552))
  t806 = (0x1d * extract<7:0>(v7552))
  t807 = (0x1e * extract<7:0>(v7552))
  t808 = (0x1f * extract<7:0>(v7552))
  t809 = (0x20 * extract<7:0>(v7552))
  t810 = (0x21 * extract<7:0>(v7552))
  t811 = (0x22 * extract<7:0>(v7552))
  t812 = (0x23 * extract<7:0>(v7552))
  t813 = (0x24 * extract<7:0>(v7552))
  t814 = (0x25 * extract<7:0>(v7552))
  t815 = (0x26 * extract<7:0>(v7552))
  t816 = (0x27 * extract<7:0>(v7552))
  t817 = (0x28 * extract<7:0>(v7552))
  t818 = (0x29 * extract<7:0>(v7552))
  t819 = (0x2a * extract<7:0>(v7552))
  t820 = (0x2b * extract<7:0>(v7552))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14102846c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140dd94e3: mov rbp, rsp
    rbp = v2770;

    // 0x140dd94ed: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140dd94f8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140dd9501: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140dd950a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140dd9513: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140dd951f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140dd9539: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140dd9555: mov rcx, rsi
    rcx = v2878;

    // 0x140dd9558: mov r9, rsi
    r9 = v2878;

    // 0x140dd956e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140dd957d: imul rsi, rbx
    rsi = v2913;

    // 0x140dd9581: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x140dd9589: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x140dd9591: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x140dd95a0: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x140dd95c9: mov rcx, r9
    rcx = v2893;

    // 0x140dd95e3: mov rdi, rcx
    rdi = v2993;

    // 0x140dd95f0: add r8, rdi
    r8 = t1;

    // 0x140dd95f7: imul rsi, rbx
    rsi = v2983;

    // 0x140dd9622: mov rdx, rax
    rdx = v3100;

    // 0x140dd9635: imul rsi, rdi
    rsi = v3120;

    // 0x140dd965f: imul r8, rbx
    r8 = v3159;

    // 0x140dd96b2: mov rcx, rax
    rcx = v3100;

    // 0x140dd96c9: imul rdx, rdi
    rdx = v3294;

    // 0x140dd96f8: imul rcx, rdi
    rcx = v3374;

    // 0x140dd9709: mov rdi, r14
    rdi = v2857;

    // 0x140dd9725: imul rdx, rbx
    rdx = v3415;

    // 0x140dd972c: mov rsi, r10
    rsi = v2938;

    // 0x140dd973d: mov rax, rsi
    rax = v3453;

    // 0x140dd9743: mov rcx, rax
    rcx = v3464;

    // 0x140dd977c: lea r10, [r11 + r13]
    r10 = t2;

    // 0x140dd9780: imul r10, rbx
    r10 = v3535;

    // 0x140dd9788: add r10, r15
    r10 = t3;

    // 0x140dd9798: add rax, rcx
    rax = v3469;

    // 0x140dd97ab: add r9, r9
    r9 = v3587;

    // 0x140dd97b8: lea rcx, [rax + r14]
    rcx = v3602;

    // 0x140dd97bc: mov r15, rcx
    r15 = v3604;

    // 0x140dd97bf: sub rcx, r9
    rcx = v3604;

    // 0x140dd97c5: mov r9, rax
    r9 = v3569;

    // 0x140dd9811: mov rax, r9
    rax = v3716;

    // 0x140dd9831: mov rsi, rax
    rsi = v3764;

    // 0x140dd9834: imul r14, rbx
    r14 = v3754;

    // 0x140dd9842: mov r13, r11
    r13 = v2940;

    // 0x140dd9845: xor r13, r9
    r13 = t4;

    // 0x140dd9848: imul r13, r9
    r13 = t5;

    // 0x140dd984c: mov rdx, r13
    rdx = v3789;

    // 0x140dd984f: shr rdx, 0x3c
    rdx = t6;

    // 0x140dd9860: mov r12, r13
    r12 = v3789;

    // 0x140dd9865: shr r12, cl
    r12 = t7;

    // 0x140dd9868: mov ecx, edx
    rcx = t8;

    // 0x140dd986a: shr r12, cl
    r12 = t9;

    // 0x140dd987e: mov rdx, r11
    rdx = v2940;

    // 0x140dd9881: xor rdx, r14
    rdx = t10;

    // 0x140dd9884: imul rdx, r14
    rdx = t11;

    // 0x140dd9888: mov r15, rdx
    r15 = v3881;

    // 0x140dd988b: shr r15, 0x3c
    r15 = t12;

    // 0x140dd988f: mov rsi, rdx
    rsi = v3881;

    // 0x140dd9894: shr rsi, cl
    rsi = t13;

    // 0x140dd9897: mov ecx, r15d
    rcx = t14;

    // 0x140dd989a: shr rsi, cl
    rsi = t15;

    // 0x140dd989d: xor r12, r13
    r12 = t16;

    // 0x140dd98a0: imul r12, r9
    r12 = t17;

    // 0x140dd98a4: xor rsi, rdx
    rsi = t18;

    // 0x140dd98a7: imul rsi, r14
    rsi = t19;

    // 0x140dd98ab: xor r12, rsi
    r12 = t20;

    // 0x140dd98b8: mov r13, r11
    r13 = v2940;

    // 0x140dd98bb: xor r13, r15
    r13 = t21;

    // 0x140dd98be: imul r13, r15
    r13 = t22;

    // 0x140dd98c2: mov rdx, r13
    rdx = v3955;

    // 0x140dd98c5: shr rdx, 0x3c
    rdx = t23;

    // 0x140dd98c9: mov r14, r13
    r14 = v3955;

    // 0x140dd98ce: shr r14, cl
    r14 = t24;

    // 0x140dd98d1: mov ecx, edx
    rcx = t25;

    // 0x140dd98d3: shr r14, cl
    r14 = t26;

    // 0x140dd98e0: add r9, r12
    r9 = t27;

    // 0x140dd98e3: xor r14, r13
    r14 = t28;

    // 0x140dd98e6: imul r14, r15
    r14 = t29;

    // 0x140dd98ea: xor r14, rsi
    r14 = t30;

    // 0x140dd98f7: mov r12, r11
    r12 = v2940;

    // 0x140dd98fa: xor r12, r15
    r12 = t31;

    // 0x140dd98fd: imul r12, r15
    r12 = t32;

    // 0x140dd9901: mov rdx, r12
    rdx = v4028;

    // 0x140dd9904: shr rdx, 0x3c
    rdx = t33;

    // 0x140dd9908: mov r13, r12
    r13 = v4028;

    // 0x140dd990d: shr r13, cl
    r13 = t34;

    // 0x140dd9910: mov ecx, edx
    rcx = t35;

    // 0x140dd9912: shr r13, cl
    r13 = t36;

    // 0x140dd991f: xor rcx, r14
    rcx = t37;

    // 0x140dd9922: xor r13, r12
    r13 = t38;

    // 0x140dd9925: imul r13, r15
    r13 = t39;

    // 0x140dd9929: xor r13, rsi
    r13 = t40;

    // 0x140dd9936: xor rdx, r13
    rdx = t41;

    // 0x140dd993c: or rdx, rcx
    rdx = t42;

    // 0x140dd993f: sete r12b
    r12 = t43;

    // 0x140dd994d: xor r11, r14
    r11 = t44;

    // 0x140dd9950: imul r11, r14
    r11 = t45;

    // 0x140dd9954: mov rdx, r11
    rdx = v4123;

    // 0x140dd9957: shr rdx, 0x3c
    rdx = t46;

    // 0x140dd995b: mov r15, r11
    r15 = v4123;

    // 0x140dd9960: shr r15, cl
    r15 = t47;

    // 0x140dd9963: mov ecx, edx
    rcx = t48;

    // 0x140dd9965: shr r15, cl
    r15 = t49;

    // 0x140dd9972: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3187;

    // 0x140dd997a: xor r15, r11
    r15 = t50;

    // 0x140dd997d: imul r15, r14
    r15 = t51;

    // 0x140dd9981: xor r15, rsi
    r15 = t52;

    // 0x140dd9996: sete al
    rax = t53;

    // 0x140dd9999: and eax, r12d
    rax = t54;

    // 0x140dd999c: mov rbx, rax
    rbx = v4205;

    // 0x140dd99ad: mov r15, qword ptr [rbp - 0x50]
    r15 = v2831;

    // 0x140dd99b1: mov r10, r15
    r10 = v4227;

    // 0x140dd99b4: xor r10, rsi
    r10 = t55;

    // 0x140dd99b7: imul r10, rsi
    r10 = t56;

    // 0x140dd99bb: mov rdx, r10
    rdx = v4238;

    // 0x140dd99be: shr rdx, 0x3c
    rdx = t57;

    // 0x140dd99c2: mov r12, rdi
    r12 = v3395;

    // 0x140dd99cc: mov rdi, r10
    rdi = v4238;

    // 0x140dd99d1: shr rdi, cl
    rdi = t58;

    // 0x140dd99d4: mov ecx, edx
    rcx = t59;

    // 0x140dd99d6: shr rdi, cl
    rdi = t60;

    // 0x140dd99d9: xor rdi, r10
    rdi = t61;

    // 0x140dd99e6: mov r14, r15
    r14 = v4227;

    // 0x140dd99e9: xor r14, r11
    r14 = t62;

    // 0x140dd99ec: imul r14, r11
    r14 = t63;

    // 0x140dd99f0: mov rdx, r14
    rdx = v4309;

    // 0x140dd99f3: shr rdx, 0x3c
    rdx = t64;

    // 0x140dd99f7: mov r10, r14
    r10 = v4309;

    // 0x140dd99fc: shr r10, cl
    r10 = t65;

    // 0x140dd99ff: mov ecx, edx
    rcx = t66;

    // 0x140dd9a01: shr r10, cl
    r10 = t67;

    // 0x140dd9a04: imul rdi, rsi
    rdi = t68;

    // 0x140dd9a08: xor r10, r14
    r10 = t69;

    // 0x140dd9a0b: imul r10, r11
    r10 = t70;

    // 0x140dd9a0f: xor r10, rdi
    r10 = t71;

    // 0x140dd9a1c: mov r11, r15
    r11 = v4227;

    // 0x140dd9a1f: xor r11, rsi
    r11 = t72;

    // 0x140dd9a22: imul r11, rsi
    r11 = t73;

    // 0x140dd9a26: mov rdx, r11
    rdx = v4376;

    // 0x140dd9a29: shr rdx, 0x3c
    rdx = t74;

    // 0x140dd9a2d: mov r14, r11
    r14 = v4376;

    // 0x140dd9a32: shr r14, cl
    r14 = t75;

    // 0x140dd9a35: mov ecx, edx
    rcx = t76;

    // 0x140dd9a37: shr r14, cl
    r14 = t77;

    // 0x140dd9a44: xor rcx, r10
    rcx = t78;

    // 0x140dd9a47: xor r14, r11
    r14 = t79;

    // 0x140dd9a4a: imul r14, rsi
    r14 = t80;

    // 0x140dd9a4e: xor r14, rdi
    r14 = t81;

    // 0x140dd9a5b: xor rdx, r14
    rdx = t82;

    // 0x140dd9a5e: imul r9, rbx
    r9 = t83;

    // 0x140dd9a65: mov r13, qword ptr [rbp - 0x38]
    r13 = v3091;

    // 0x140dd9a7a: sub rsi, r9
    rsi = t84;

    // 0x140dd9a7d: imul rsi, r10
    rsi = v4474;

    // 0x140dd9a81: or rdx, rcx
    rdx = t85;

    // 0x140dd9a8e: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3336;

    // 0x140dd9a9a: sete bl
    rbx = t86;

    // 0x140dd9aa7: mov r11, r15
    r11 = v4227;

    // 0x140dd9aaa: xor r11, r10
    r11 = t87;

    // 0x140dd9aad: imul r11, r10
    r11 = t88;

    // 0x140dd9ab1: mov rdx, r11
    rdx = v4523;

    // 0x140dd9ab4: shr rdx, 0x3c
    rdx = t89;

    // 0x140dd9ab8: mov r14, r11
    r14 = v4523;

    // 0x140dd9abd: shr r14, cl
    r14 = t90;

    // 0x140dd9ac0: mov ecx, edx
    rcx = t91;

    // 0x140dd9ac2: shr r14, cl
    r14 = t92;

    // 0x140dd9acf: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3851;

    // 0x140dd9ad7: xor r14, r11
    r14 = t93;

    // 0x140dd9ada: imul r14, r10
    r14 = t94;

    // 0x140dd9ade: mov r8, r13
    r8 = v4452;

    // 0x140dd9ae1: and r8b, bl
    r8 = t95;

    // 0x140dd9ae4: xor r14, rdi
    r14 = t96;

    // 0x140dd9af6: sete dl
    rdx = t97;

    // 0x140dd9af9: mov r11, rdx
    r11 = v4616;

    // 0x140dd9afc: movzx ebx, r8b
    rbx = t98;

    // 0x140dd9b0a: mov rcx, r15
    rcx = v4227;

    // 0x140dd9b0d: xor rcx, r8
    rcx = t99;

    // 0x140dd9b10: imul rcx, r8
    rcx = t100;

    // 0x140dd9b14: mov rdx, rcx
    rdx = v4635;

    // 0x140dd9b17: shr rdx, 0x3c
    rdx = t101;

    // 0x140dd9b1b: mov r10, rcx
    r10 = v4635;

    // 0x140dd9b1e: mov r14, rcx
    r14 = v4635;

    // 0x140dd9b23: shr r10, cl
    r10 = t102;

    // 0x140dd9b26: mov ecx, edx
    rcx = t103;

    // 0x140dd9b28: shr r10, cl
    r10 = t104;

    // 0x140dd9b2b: and r11d, ebx
    r11 = t105;

    // 0x140dd9b32: xor r10, r14
    r10 = t106;

    // 0x140dd9b35: imul r10, r8
    r10 = t107;

    // 0x140dd9b39: xor r10, rdi
    r10 = t108;

    // 0x140dd9b43: add rsi, r9
    rsi = t109;

    // 0x140dd9b46: mov rax, r10
    rax = v4701;

    // 0x140dd9b49: sub rax, rsi
    rax = t110;

    // 0x140dd9b56: add rcx, rax
    rcx = t111;

    // 0x140dd9b59: imul rcx, r11
    rcx = t112;

    // 0x140dd9b5d: mov r11, rcx
    r11 = v4747;

    // 0x140dd9b6a: mov rcx, r12
    rcx = v4251;

    // 0x140dd9b91: mov r14, qword ptr [rbp - 0x18]
    r14 = v2844;

    // 0x140dd9b95: mov r10, r14
    r10 = v4790;

    // 0x140dd9b98: xor r10, r9
    r10 = t113;

    // 0x140dd9b9b: imul r10, r9
    r10 = t114;

    // 0x140dd9b9f: mov rdx, r10
    rdx = v4801;

    // 0x140dd9ba2: shr rdx, 0x3c
    rdx = t115;

    // 0x140dd9ba8: mov r15, r12
    r15 = v4251;

    // 0x140dd9baf: mov r8, r10
    r8 = v4801;

    // 0x140dd9bb4: shr r8, cl
    r8 = t116;

    // 0x140dd9bb7: mov ecx, edx
    rcx = t117;

    // 0x140dd9bb9: shr r8, cl
    r8 = t118;

    // 0x140dd9bbc: add r11, rsi
    r11 = t119;

    // 0x140dd9bbf: mov r12, r11
    r12 = v4854;

    // 0x140dd9bcc: mov rbx, r14
    rbx = v4790;

    // 0x140dd9bcf: xor rbx, r11
    rbx = t120;

    // 0x140dd9bd2: imul rbx, r11
    rbx = t121;

    // 0x140dd9bd6: mov rdx, rbx
    rdx = v4875;

    // 0x140dd9bd9: shr rdx, 0x3c
    rdx = t122;

    // 0x140dd9bdd: mov rsi, rbx
    rsi = v4875;

    // 0x140dd9be2: shr rsi, cl
    rsi = t123;

    // 0x140dd9be5: mov ecx, edx
    rcx = t124;

    // 0x140dd9be7: shr rsi, cl
    rsi = t125;

    // 0x140dd9bea: xor r8, r10
    r8 = t126;

    // 0x140dd9bed: imul r8, r9
    r8 = t127;

    // 0x140dd9bf1: xor rsi, rbx
    rsi = t128;

    // 0x140dd9bf4: imul rsi, r11
    rsi = t129;

    // 0x140dd9bf8: xor rsi, r8
    rsi = t130;

    // 0x140dd9c05: mov r10, r14
    r10 = v4790;

    // 0x140dd9c08: xor r10, r9
    r10 = t131;

    // 0x140dd9c0b: imul r10, r9
    r10 = t132;

    // 0x140dd9c0f: mov rdx, r10
    rdx = v4949;

    // 0x140dd9c12: shr rdx, 0x3c
    rdx = t133;

    // 0x140dd9c16: mov r11, r10
    r11 = v4949;

    // 0x140dd9c1b: shr r11, cl
    r11 = t134;

    // 0x140dd9c1e: mov ecx, edx
    rcx = t135;

    // 0x140dd9c20: shr r11, cl
    r11 = t136;

    // 0x140dd9c2d: xor rcx, rsi
    rcx = t137;

    // 0x140dd9c30: mov rdx, rcx
    rdx = v4985;

    // 0x140dd9c3a: xor r11, r10
    r11 = t138;

    // 0x140dd9c3d: imul r11, r9
    r11 = t139;

    // 0x140dd9c41: xor r11, r8
    r11 = t140;

    // 0x140dd9c4e: xor rsi, r11
    rsi = t141;

    // 0x140dd9c6e: sub r9, r12
    r9 = t142;

    // 0x140dd9c71: imul r9, rcx
    r9 = v5067;

    // 0x140dd9c75: mov r13, r9
    r13 = v5075;

    // 0x140dd9c78: mov rcx, rdx
    rcx = v4992;

    // 0x140dd9c7b: or rcx, rsi
    rcx = t143;

    // 0x140dd9c7e: sete bl
    rbx = t144;

    // 0x140dd9c8b: mov r9, r14
    r9 = v4790;

    // 0x140dd9c8e: xor r9, rsi
    r9 = t145;

    // 0x140dd9c91: imul r9, rsi
    r9 = t146;

    // 0x140dd9c95: mov rdx, r9
    rdx = v5103;

    // 0x140dd9c98: shr rdx, 0x3c
    rdx = t147;

    // 0x140dd9c9c: mov r10, r9
    r10 = v5103;

    // 0x140dd9ca1: shr r10, cl
    r10 = t148;

    // 0x140dd9ca4: mov ecx, edx
    rcx = t149;

    // 0x140dd9ca6: shr r10, cl
    r10 = t150;

    // 0x140dd9ca9: xor r10, r9
    r10 = t151;

    // 0x140dd9cac: imul r10, rsi
    r10 = t152;

    // 0x140dd9cb0: and dil, bl
    rdi = t153;

    // 0x140dd9cb3: xor r10, r8
    r10 = t154;

    // 0x140dd9cc0: xor rcx, r10
    rcx = t155;

    // 0x140dd9ccf: sete dl
    rdx = t156;

    // 0x140dd9cd2: movzx ecx, dil
    rcx = t157;

    // 0x140dd9cd6: and edx, ecx
    rdx = t158;

    // 0x140dd9cd8: mov r11, rdx
    r11 = v5191;

    // 0x140dd9ce9: mov rdi, r14
    rdi = v4790;

    // 0x140dd9cec: xor rdi, rsi
    rdi = t159;

    // 0x140dd9cef: imul rdi, rsi
    rdi = t160;

    // 0x140dd9cf3: mov rdx, rdi
    rdx = v5222;

    // 0x140dd9cf6: shr rdx, 0x3c
    rdx = t161;

    // 0x140dd9cfa: mov r9, rdi
    r9 = v5222;

    // 0x140dd9cff: shr r9, cl
    r9 = t162;

    // 0x140dd9d02: mov ecx, edx
    rcx = t163;

    // 0x140dd9d04: shr r9, cl
    r9 = t164;

    // 0x140dd9d07: xor r9, rdi
    r9 = t165;

    // 0x140dd9d0a: imul r9, rsi
    r9 = t166;

    // 0x140dd9d0e: xor r9, r8
    r9 = t167;

    // 0x140dd9d18: mov rax, r9
    rax = v5267;

    // 0x140dd9d1b: sub rax, r12
    rax = t168;

    // 0x140dd9d25: sub rax, r13
    rax = t169;

    // 0x140dd9d28: mov r8, r13
    r8 = v5079;

    // 0x140dd9d3c: mov r9, r14
    r9 = v4790;

    // 0x140dd9d3f: xor r9, rsi
    r9 = t170;

    // 0x140dd9d42: imul r9, rsi
    r9 = t171;

    // 0x140dd9d46: mov rdx, r9
    rdx = v5338;

    // 0x140dd9d49: shr rdx, 0x3c
    rdx = t172;

    // 0x140dd9d5a: mov r13, r9
    r13 = v5338;

    // 0x140dd9d60: shr r13, cl
    r13 = t173;

    // 0x140dd9d63: mov ecx, edx
    rcx = t174;

    // 0x140dd9d65: shr r13, cl
    r13 = t175;

    // 0x140dd9d72: add rbx, rax
    rbx = t176;

    // 0x140dd9d75: xor r13, r9
    r13 = t177;

    // 0x140dd9d78: imul r13, rsi
    r13 = t178;

    // 0x140dd9d86: mov rsi, r14
    rsi = v4790;

    // 0x140dd9d89: mov rdi, r14
    rdi = v4790;

    // 0x140dd9d8c: xor rsi, rax
    rsi = t179;

    // 0x140dd9d8f: imul rsi, rax
    rsi = t180;

    // 0x140dd9d93: mov rdx, rsi
    rdx = v5434;

    // 0x140dd9d96: shr rdx, 0x3c
    rdx = t181;

    // 0x140dd9d9a: mov r9, rsi
    r9 = v5434;

    // 0x140dd9da3: shr r9, cl
    r9 = t182;

    // 0x140dd9da6: mov ecx, edx
    rcx = t183;

    // 0x140dd9da8: shr r9, cl
    r9 = t184;

    // 0x140dd9dab: xor r9, rsi
    r9 = t185;

    // 0x140dd9dae: imul r9, rax
    r9 = t186;

    // 0x140dd9db2: xor r9, r13
    r9 = t187;

    // 0x140dd9dbf: xor rax, r9
    rax = t188;

    // 0x140dd9dcc: mov r9, rdi
    r9 = v5425;

    // 0x140dd9dcf: xor r9, rsi
    r9 = t189;

    // 0x140dd9dd2: imul r9, rsi
    r9 = t190;

    // 0x140dd9dd6: mov rdx, r9
    rdx = v5508;

    // 0x140dd9dd9: shr rdx, 0x3c
    rdx = t191;

    // 0x140dd9ddd: mov r10, r9
    r10 = v5508;

    // 0x140dd9de7: shr r10, cl
    r10 = t192;

    // 0x140dd9dea: mov ecx, edx
    rcx = t193;

    // 0x140dd9dec: shr r10, cl
    r10 = t194;

    // 0x140dd9def: xor r10, r9
    r10 = t195;

    // 0x140dd9df2: imul r10, rsi
    r10 = t196;

    // 0x140dd9df6: xor r10, r13
    r10 = t197;

    // 0x140dd9e03: xor rcx, r10
    rcx = t198;

    // 0x140dd9e06: imul rbx, r11
    rbx = t199;

    // 0x140dd9e14: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2876;

    // 0x140dd9e1b: lea r9, [r8 + rbx]
    r9 = t200;

    // 0x140dd9e1f: add r9, r12
    r9 = t201;

    // 0x140dd9e30: sub r8, r9
    r8 = t202;

    // 0x140dd9e3a: imul r8, rdx
    r8 = v5622;

    // 0x140dd9e45: or rcx, rax
    rcx = t203;

    // 0x140dd9e48: sete al
    rax = t204;

    // 0x140dd9e4b: and al, sil
    rax = t205;

    // 0x140dd9e58: mov r11, rdi
    r11 = v5425;

    // 0x140dd9e5b: xor r11, r10
    r11 = t206;

    // 0x140dd9e5e: imul r11, r10
    r11 = t207;

    // 0x140dd9e62: mov rdx, r11
    rdx = v5685;

    // 0x140dd9e65: shr rdx, 0x3c
    rdx = t208;

    // 0x140dd9e69: mov rbx, r11
    rbx = v5685;

    // 0x140dd9e6f: shr rbx, cl
    rbx = t209;

    // 0x140dd9e72: mov ecx, edx
    rcx = t210;

    // 0x140dd9e74: shr rbx, cl
    rbx = t211;

    // 0x140dd9e77: xor rbx, r11
    rbx = t212;

    // 0x140dd9e7a: imul rbx, r10
    rbx = t213;

    // 0x140dd9e7e: xor rbx, r13
    rbx = t214;

    // 0x140dd9e93: sete cl
    rcx = t215;

    // 0x140dd9e96: movzx eax, al
    rax = t216;

    // 0x140dd9e99: and ecx, eax
    rcx = t217;

    // 0x140dd9e9b: mov rsi, rcx
    rsi = v5756;

    // 0x140dd9ea8: mov rax, qword ptr [rbp - 0x30]
    rax = v2805;

    // 0x140dd9eac: imul r14, rax
    r14 = t218;

    // 0x140dd9ebe: add r14, rbx
    r14 = t219;

    // 0x140dd9ecb: imul r10, rax
    r10 = t220;

    // 0x140dd9ed9: imul r15, rax
    r15 = t221;

    // 0x140dd9edd: lea r12, [rbx + rax]
    r12 = t222;

    // 0x140dd9ee1: add r10, rbx
    r10 = t223;

    // 0x140dd9ee4: add r15, rbx
    r15 = t224;

    // 0x140dd9ee7: add rbx, rdi
    rbx = t225;

    // 0x140dd9ef4: mov rax, rdi
    rax = v5425;

    // 0x140dd9ef7: imul rcx, rdi
    rcx = t226;

    // 0x140dd9f0c: mov rcx, rdi
    rcx = v5425;

    // 0x140dd9f0f: imul rcx, r9
    rcx = t227;

    // 0x140dd9f1d: imul r9, rdi
    r9 = t228;

    // 0x140dd9f2b: xor rax, r8
    rax = t229;

    // 0x140dd9f2e: imul rax, r8
    rax = t230;

    // 0x140dd9f32: mov rdi, rax
    rdi = v5887;

    // 0x140dd9f35: shr rdi, 0x3c
    rdi = t231;

    // 0x140dd9f39: mov rdx, rax
    rdx = v5887;

    // 0x140dd9f3c: mov cl, byte ptr [rbp - 1]
    rcx = t232;

    // 0x140dd9f3f: shr rdx, cl
    rdx = t233;

    // 0x140dd9f42: mov ecx, edi
    rcx = t234;

    // 0x140dd9f44: shr rdx, cl
    rdx = t235;

    // 0x140dd9f47: xor rdx, rax
    rdx = t236;

    // 0x140dd9f4a: imul rdx, r8
    rdx = t237;

    // 0x140dd9f4e: xor rdx, r13
    rdx = t238;

    // 0x140dd9f51: sub rdx, qword ptr [rbp - 0xc0]
    rdx = t239;

    // 0x140dd9f58: sub rdx, qword ptr [rbp - 0xc8]
    rdx = t240;

    // 0x140dd9f5f: sub rdx, qword ptr [rbp - 0xd0]
    rdx = t241;

    // 0x140dd9f66: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v5643;

    // 0x140dd9f6d: sub rdx, rdi
    rdx = t242;

    // 0x140dd9f7a: add rax, rdx
    rax = t243;

    // 0x140dd9f7d: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5601;

    // 0x140dd9f81: add rcx, qword ptr [rbp - 0xa0]
    rcx = t244;

    // 0x140dd9f88: add rcx, rdi
    rcx = t245;

    // 0x140dd9f8b: mov rdx, rcx
    rdx = v5993;

    // 0x140dd9f98: add rcx, rdx
    rcx = t246;

    // 0x140dd9f9f: imul rax, rsi
    rax = t247;

    // 0x140dd9fa3: add rcx, rax
    rcx = t248;

    // 0x140dd9fb4: mov r11, qword ptr [rbp - 0x80]
    r11 = v4816;

    // 0x140dd9fbb: sub r14, rdx
    r14 = t249;

    // 0x140dd9fbe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4205;

    // 0x140dd9fc2: imul r14, rdi
    r14 = t250;

    // 0x140dd9fc6: sub r12, rdx
    r12 = t251;

    // 0x140dd9fc9: sub r12, r14
    r12 = t252;

    // 0x140dd9fcc: sub r10, rdx
    r10 = t253;

    // 0x140dd9fcf: sub r10, r14
    r10 = t254;

    // 0x140dd9fd2: sub r15, rdx
    r15 = t255;

    // 0x140dd9fd5: sub r15, r14
    r15 = t256;

    // 0x140dd9fd8: sub rbx, rdx
    rbx = t257;

    // 0x140dd9fdb: sub rbx, r14
    rbx = t258;

    // 0x140dd9fde: mov r13, qword ptr [rbp - 0x78]
    r13 = v2893;

    // 0x140dd9fe5: add rdx, r14
    rdx = t259;

    // 0x140dd9fe8: mov r14, qword ptr [rbp - 0x40]
    r14 = v4454;

    // 0x140dd9fec: imul r12, r14
    r12 = v6080;

    // 0x140dd9ff0: sub r10, r12
    r10 = t260;

    // 0x140dd9ff3: sub r15, r12
    r15 = t261;

    // 0x140dd9ff6: sub rbx, r12
    rbx = t262;

    // 0x140dd9ff9: add rdx, r12
    rdx = t263;

    // 0x140dd9ffc: mov r12, qword ptr [rbp - 0x38]
    r12 = v4672;

    // 0x140dda000: imul r10, r12
    r10 = t264;

    // 0x140dda004: sub r15, r10
    r15 = t265;

    // 0x140dda007: sub rbx, r10
    rbx = t266;

    // 0x140dda00a: add rdx, r10
    rdx = t267;

    // 0x140dda00d: mov rax, qword ptr [rbp - 0x48]
    rax = v5191;

    // 0x140dda011: or rax, qword ptr [rbp - 0x50]
    rax = t268;

    // 0x140dda019: imul r15, rax
    r15 = t269;

    // 0x140dda01d: sub rbx, r15
    rbx = t270;

    // 0x140dda020: add rdx, r15
    rdx = t271;

    // 0x140dda02d: add rcx, rdx
    rcx = t272;

    // 0x140dda030: mov rax, rsi
    rax = v5763;

    // 0x140dda033: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5630;

    // 0x140dda037: or rax, rsi
    rax = t273;

    // 0x140dda03e: imul rbx, rax
    rbx = t274;

    // 0x140dda042: add rcx, rbx
    rcx = t275;

    // 0x140dda04f: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2818;

    // 0x140dda053: imul rax, rdx
    rax = t276;

    // 0x140dda057: mov r10, qword ptr [rbp - 0x60]
    r10 = v4497;

    // 0x140dda05b: sub rdx, r10
    rdx = v6308;

    // 0x140dda05e: mov rbx, rdi
    rbx = v6066;

    // 0x140dda061: or rbx, r14
    rbx = t277;

    // 0x140dda068: mov r8, rbx
    r8 = v6326;

    // 0x140dda06b: imul r8, rdx
    r8 = t278;

    // 0x140dda06f: add r10, r8
    r10 = v6346;

    // 0x140dda072: sub rax, r10
    rax = t279;

    // 0x140dda075: mov rbx, r10
    rbx = v6350;

    // 0x140dda078: imul rax, r12
    rax = t280;

    // 0x140dda07c: mov rdi, r12
    rdi = v6192;

    // 0x140dda07f: add r8, rax
    r8 = t281;

    // 0x140dda082: sub rdx, r8
    rdx = t282;

    // 0x140dda08f: mov r15, r11
    r15 = v6049;

    // 0x140dda095: mov r10, r8
    r10 = v6394;

    // 0x140dda098: sub r10, rbx
    r10 = t283;

    // 0x140dda09b: add rbx, rax
    rbx = t284;

    // 0x140dda09e: sub r10, rax
    r10 = t285;

    // 0x140dda0a1: mov r12, qword ptr [rbp - 0x58]
    r12 = v6224;

    // 0x140dda0a5: imul rdx, r12
    rdx = t286;

    // 0x140dda0a9: add rbx, rdx
    rbx = t287;

    // 0x140dda0ac: sub r10, rdx
    r10 = t288;

    // 0x140dda0b9: add rdx, r10
    rdx = t289;

    // 0x140dda0bc: mov r11, qword ptr [rbp - 0x18]
    r11 = v6276;

    // 0x140dda0c0: imul rdx, r11
    rdx = t290;

    // 0x140dda0c4: add rdx, rbx
    rdx = t291;

    // 0x140dda0d5: add rax, qword ptr [rbp - 0xa8]
    rax = t292;

    // 0x140dda0e6: add r10, rax
    r10 = t293;

    // 0x140dda0e9: imul r10, r14
    r10 = v6489;

    // 0x140dda0ed: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5833;

    // 0x140dda0f4: add rbx, r10
    rbx = t294;

    // 0x140dda0f7: sub r9, r10
    r9 = t295;

    // 0x140dda0fa: mov rax, rsi
    rax = v6274;

    // 0x140dda0fd: or rax, rdi
    rax = t296;

    // 0x140dda100: or rax, r12
    rax = t297;

    // 0x140dda103: mov rdi, r12
    rdi = v6427;

    // 0x140dda106: or rax, qword ptr [rbp - 0x28]
    rax = t298;

    // 0x140dda10a: imul rax, r9
    rax = t299;

    // 0x140dda10e: add rax, rbx
    rax = t300;

    // 0x140dda111: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v5164;

    // 0x140dda118: or rsi, qword ptr [rbp - 0xe0]
    rsi = t301;

    // 0x140dda124: mov r9b, byte ptr [rbp - 2]
    r9 = t302;

    // 0x140dda12b: or rsi, qword ptr [rbp - 0xe8]
    rsi = t303;

    // 0x140dda132: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2673;

    // 0x140dda139: mov r10, qword ptr [rbp - 0x30]
    r10 = v6028;

    // 0x140dda14f: setne al
    rax = t304;

    // 0x140dda152: or al, r9b
    rax = t304;

    // 0x140dda155: and al, bl
    rax = t305;

    // 0x140dda157: movzx eax, al
    rax = t306;

    // 0x140dda15a: or rax, r11
    rax = t307;

    // 0x140dda167: imul rcx, rax
    rcx = t308;

    // 0x140dda175: add rax, rcx
    rax = t309;

    // 0x140dda178: imul rax, r13
    rax = t310;

    // 0x140dda18d: add rax, qword ptr [rbp - 0x70]
    rax = t311;

    // 0x140dda1bd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v2942;

    // 0x140dda1c4: imul r11, rcx
    r11 = t312;

    // 0x140dda1c8: lea rbx, [rax + rcx]
    rbx = t313;

    // 0x140dda1cc: add r11, rax
    r11 = t314;

    // 0x140dda1d9: mov rax, qword ptr [rbp - 0x100]
    rax = v2938;

    // 0x140dda1e4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3225;

    // 0x140dda1eb: add r14, rsi
    r14 = v6768;

    // 0x140dda1ee: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4205;

    // 0x140dda1f2: imul r14, rcx
    r14 = t315;

    // 0x140dda212: add rax, rsi
    rax = v6768;

    // 0x140dda215: sub rax, r14
    rax = t316;

    // 0x140dda218: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4454;

    // 0x140dda21c: imul rax, rdx
    rax = v6804;

    // 0x140dda22a: imul r13, rcx
    r13 = t317;

    // 0x140dda238: add rcx, r13
    rcx = t318;

    // 0x140dda23b: imul rcx, rdx
    rcx = v6826;

    // 0x140dda23f: mov rdx, rcx
    rdx = v6834;

    // 0x140dda246: mov r10, qword ptr [rbp - 0x38]
    r10 = v4672;

    // 0x140dda24a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6326;

    // 0x140dda24e: or rcx, r10
    rcx = t319;

    // 0x140dda251: add r15, rsi
    r15 = v6768;

    // 0x140dda254: sub r15, r14
    r15 = t320;

    // 0x140dda257: sub r15, rax
    r15 = t321;

    // 0x140dda25a: imul r15, r10
    r15 = t322;

    // 0x140dda25e: add r12, rsi
    r12 = v6768;

    // 0x140dda261: sub r12, r14
    r12 = t323;

    // 0x140dda264: sub r12, rax
    r12 = t324;

    // 0x140dda267: sub r12, r15
    r12 = t325;

    // 0x140dda26a: imul r12, rdi
    r12 = t326;

    // 0x140dda26e: imul rbx, rcx
    rbx = t327;

    // 0x140dda272: sub r11, rbx
    r11 = t328;

    // 0x140dda275: imul r11, rdi
    r11 = t329;

    // 0x140dda279: sub r13, rdx
    r13 = t330;

    // 0x140dda286: add rsi, r13
    rsi = t331;

    // 0x140dda289: imul rsi, r10
    rsi = t332;

    // 0x140dda28d: sub r13, rsi
    r13 = t333;

    // 0x140dda29a: add rdx, r13
    rdx = t334;

    // 0x140dda29d: imul rdx, rdi
    rdx = t335;

    // 0x140dda2a1: or rdi, rcx
    rdi = t336;

    // 0x140dda2a4: imul rdi, qword ptr [rbp - 0x70]
    rdi = t337;

    // 0x140dda2b0: sub r8, rdi
    r8 = t338;

    // 0x140dda2bd: add r9, r8
    r9 = t339;

    // 0x140dda2c0: mov r8, qword ptr [rbp - 0x128]
    r8 = v3003;

    // 0x140dda2c7: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2893;

    // 0x140dda2ce: add r8, rdi
    r8 = t340;

    // 0x140dda2db: add rdi, r8
    rdi = t341;

    // 0x140dda2de: mov r8, qword ptr [rbp - 0x18]
    r8 = v6276;

    // 0x140dda2e2: imul r9, r8
    r9 = t342;

    // 0x140dda2e6: add rdi, r9
    rdi = t343;

    // 0x140dda2e9: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x140dda2f7: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3716;

    // 0x140dda305: sub rdi, r14
    rdi = t344;

    // 0x140dda308: add r14, qword ptr [rbp - 0x110]
    r14 = t345;

    // 0x140dda30f: sub rdi, rax
    rdi = t346;

    // 0x140dda312: add r14, rax
    r14 = t347;

    // 0x140dda315: sub rdi, r15
    rdi = t348;

    // 0x140dda318: add r14, r15
    r14 = t349;

    // 0x140dda31b: sub rdi, r12
    rdi = t350;

    // 0x140dda31e: add r14, r12
    r14 = t351;

    // 0x140dda321: imul rdi, r8
    rdi = t352;

    // 0x140dda325: add r14, rdi
    r14 = t353;

    // 0x140dda32f: mov r12, r9
    r12 = v7067;

    // 0x140dda340: add rbx, qword ptr [rbp - 0x60]
    rbx = t354;

    // 0x140dda344: sub rcx, rbx
    rcx = t355;

    // 0x140dda347: add rcx, rax
    rcx = t356;

    // 0x140dda34a: sub rcx, r11
    rcx = t357;

    // 0x140dda357: add rax, rcx
    rax = t358;

    // 0x140dda35a: imul rax, r8
    rax = t359;

    // 0x140dda35e: add rbx, r11
    rbx = t360;

    // 0x140dda36b: add rdi, rbx
    rdi = t361;

    // 0x140dda36e: add rdi, rax
    rdi = t362;

    // 0x140dda382: add rax, qword ptr [rbp - 0xf8]
    rax = t363;

    // 0x140dda389: imul rax, r10
    rax = t364;

    // 0x140dda397: sub rdi, rax
    rdi = t365;

    // 0x140dda39a: imul rdi, qword ptr [rbp - 0x50]
    rdi = v7287;

    // 0x140dda39f: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5267;

    // 0x140dda3a6: sub r8, rax
    r8 = t366;

    // 0x140dda3a9: sub r8, rdi
    r8 = t367;

    // 0x140dda3ac: mov r9, r8
    r9 = v7309;

    // 0x140dda3b9: add r8, r9
    r8 = t368;

    // 0x140dda3bc: imul r8, qword ptr [rbp - 0x48]
    r8 = t369;

    // 0x140dda3c1: add rax, qword ptr [rbp - 0xa0]
    rax = t370;

    // 0x140dda3c8: add rax, rdi
    rax = t371;

    // 0x140dda3d5: add rdi, rax
    rdi = t372;

    // 0x140dda3d8: add rdi, r8
    rdi = t373;

    // 0x140dda3ed: imul rax, qword ptr [rbp - 0x10]
    rax = t374;

    // 0x140dda3f2: sub r13, rdx
    r13 = t375;

    // 0x140dda3ff: add rdi, r13
    rdi = t376;

    // 0x140dda402: imul rdi, qword ptr [rbp - 0x20]
    rdi = v7394;

    // 0x140dda407: sub r13, rdi
    r13 = t377;

    // 0x140dda414: add r8, r13
    r8 = t378;

    // 0x140dda417: imul r8, qword ptr [rbp - 0x28]
    r8 = t379;

    // 0x140dda41c: add rax, qword ptr [rbp - 0x98]
    rax = t380;

    // 0x140dda423: add rax, qword ptr [rbp - 0x40]
    rax = t381;

    // 0x140dda427: add rax, rsi
    rax = t382;

    // 0x140dda42a: add rax, rdx
    rax = t383;

    // 0x140dda42d: add rax, rdi
    rax = t384;

    // 0x140dda430: add rax, r8
    rax = t385;

    // 0x140dda43d: add rcx, rax
    rcx = t386;

    // 0x140dda440: add rcx, qword ptr [rbp - 0x30]
    rcx = t387;

    // 0x140dda44b: pop rbp
    rbp = v2057;

    // 0x1403d8d51: mov rsp, r12
    rsp = v7177;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6298;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6465;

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
    rsi = v6548;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7059;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7158;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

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
    rdx = v7252;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d8d61: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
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
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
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
    *(uint8_t*)0x7fff001fee97 = t402;
    *(uint8_t*)0x7fff001fee96 = t403;
    *(uint8_t*)0x7fff001fee95 = t404;
    *(uint8_t*)0x7fff001fee94 = t405;
    *(uint8_t*)0x7fff001fee93 = t406;
    *(uint8_t*)0x7fff001fee92 = t407;
    *(uint8_t*)0x7fff001fee91 = t408;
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
    *(uint8_t*)0x7fff001feecf = t409;
    *(uint8_t*)0x7fff001feece = t410;
    *(uint8_t*)0x7fff001feecd = t411;
    *(uint8_t*)0x7fff001feecc = t412;
    *(uint8_t*)0x7fff001feecb = t413;
    *(uint8_t*)0x7fff001feeca = t414;
    *(uint8_t*)0x7fff001feec9 = t415;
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
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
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
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t430;
    *(uint8_t*)0x7fff001fef3e = t431;
    *(uint8_t*)0x7fff001fef3d = t432;
    *(uint8_t*)0x7fff001fef3c = t433;
    *(uint8_t*)0x7fff001fef3b = t434;
    *(uint8_t*)0x7fff001fef3a = t435;
    *(uint8_t*)0x7fff001fef39 = t436;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t437;
    *(uint8_t*)0x7fff001fef46 = t438;
    *(uint8_t*)0x7fff001fef45 = t439;
    *(uint8_t*)0x7fff001fef44 = t440;
    *(uint8_t*)0x7fff001fef43 = t441;
    *(uint8_t*)0x7fff001fef42 = t442;
    *(uint8_t*)0x7fff001fef41 = t443;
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
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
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
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t458;
    *(uint8_t*)0x7fff001fef9e = t459;
    *(uint8_t*)0x7fff001fef9d = t460;
    *(uint8_t*)0x7fff001fef9c = t461;
    *(uint8_t*)0x7fff001fef9b = t462;
    *(uint8_t*)0x7fff001fef9a = t463;
    *(uint8_t*)0x7fff001fef99 = t464;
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
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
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

    // 0x1403a4e44: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14102847d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14102848e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140dd94e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140dd94f1: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xec;
    *(uint8_t*)0x7fff001fed96 = 0x4b;
    *(uint8_t*)0x7fff001fed95 = 0x54;
    *(uint8_t*)0x7fff001fed94 = 0x8a;
    *(uint8_t*)0x7fff001fed93 = 0xe6;
    *(uint8_t*)0x7fff001fed92 = 0x72;
    *(uint8_t*)0x7fff001fed91 = 0x7;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x140dd94fd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t472;
    *(uint8_t*)0x7fff001fee06 = t473;
    *(uint8_t*)0x7fff001fee05 = t474;
    *(uint8_t*)0x7fff001fee04 = t475;
    *(uint8_t*)0x7fff001fee03 = t476;
    *(uint8_t*)0x7fff001fee02 = t477;
    *(uint8_t*)0x7fff001fee01 = t478;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140dd9506: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t479;
    *(uint8_t*)0x7fff001fedce = t480;
    *(uint8_t*)0x7fff001fedcd = t481;
    *(uint8_t*)0x7fff001fedcc = t482;
    *(uint8_t*)0x7fff001fedcb = t483;
    *(uint8_t*)0x7fff001fedca = t484;
    *(uint8_t*)0x7fff001fedc9 = t485;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x140dd950f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t486;
    *(uint8_t*)0x7fff001fede6 = t487;
    *(uint8_t*)0x7fff001fede5 = t488;
    *(uint8_t*)0x7fff001fede4 = t489;
    *(uint8_t*)0x7fff001fede3 = t490;
    *(uint8_t*)0x7fff001fede2 = t491;
    *(uint8_t*)0x7fff001fede1 = t492;
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x140dd951b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t493;
    *(uint8_t*)0x7fff001fee1e = t494;
    *(uint8_t*)0x7fff001fee1d = t495;
    *(uint8_t*)0x7fff001fee1c = t496;
    *(uint8_t*)0x7fff001fee1b = t497;
    *(uint8_t*)0x7fff001fee1a = t498;
    *(uint8_t*)0x7fff001fee19 = t499;
    *(uint64_t*)0x7fff001fee18 = v2844;

    // 0x140dd9533: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1474ec23465265e6;

    // 0x140dd9576: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2921;

    // 0x140dd9599: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t500;
    *(uint8_t*)0x7fff001fed1e = t501;
    *(uint8_t*)0x7fff001fed1d = t502;
    *(uint8_t*)0x7fff001fed1c = t503;
    *(uint8_t*)0x7fff001fed1b = t504;
    *(uint8_t*)0x7fff001fed1a = t505;
    *(uint8_t*)0x7fff001fed19 = t506;
    *(uint64_t*)0x7fff001fed18 = v2942;

    // 0x140dd95a8: mov dword ptr [rsi + rax], r11d
    *(uint8_t*)0x7fff001ff033 = t507;
    *(uint8_t*)0x7fff001ff032 = t508;
    *(uint8_t*)0x7fff001ff031 = t509;
    *(uint8_t*)0x7fff001ff030 = t510;
    *(uint32_t*)0x7fff001ff030 = t511;

    // 0x140dd95dc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xae;
    *(uint8_t*)0x7fff001fed0e = 0x14;
    *(uint8_t*)0x7fff001fed0d = 0x7b;
    *(uint8_t*)0x7fff001fed0c = 0xf;
    *(uint8_t*)0x7fff001fed0b = 0x82;
    *(uint8_t*)0x7fff001fed0a = 0xd8;
    *(uint8_t*)0x7fff001fed09 = 0xa8;
    *(uint64_t*)0x7fff001fed08 = v3003;

    // 0x140dd95e9: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x51;
    *(uint8_t*)0x7fff001fed16 = 0xeb;
    *(uint8_t*)0x7fff001fed15 = 0x4;
    *(uint8_t*)0x7fff001fed14 = 0xf1;
    *(uint8_t*)0x7fff001fed13 = 0x7d;
    *(uint8_t*)0x7fff001fed12 = 0x7;
    *(uint8_t*)0x7fff001fed11 = 0x67;
    *(uint64_t*)0x7fff001fed10 = v3023;

    // 0x140dd95f3: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t512;
    *(uint8_t*)0x7fff001fedc6 = t513;
    *(uint8_t*)0x7fff001fedc5 = t514;
    *(uint8_t*)0x7fff001fedc4 = t515;
    *(uint8_t*)0x7fff001fedc3 = t516;
    *(uint8_t*)0x7fff001fedc2 = t517;
    *(uint8_t*)0x7fff001fedc1 = t518;
    *(uint64_t*)0x7fff001fedc0 = v3042;

    // 0x140dd9614: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x9c31cf2c3f50d830;

    // 0x140dd961b: mov dword ptr [rsi + rax], r11d
    *(uint8_t*)0x7fff001ff02b = t507;
    *(uint8_t*)0x7fff001ff02a = t508;
    *(uint8_t*)0x7fff001ff029 = t509;
    *(uint8_t*)0x7fff001ff028 = t510;
    *(uint32_t*)0x7fff001ff028 = t511;

    // 0x140dd9666: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v3187;

    // 0x140dd9687: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0xa0;
    *(uint8_t*)0x7fff001feda6 = 0xf0;
    *(uint8_t*)0x7fff001feda5 = 0xa;
    *(uint8_t*)0x7fff001feda4 = 0xa2;
    *(uint8_t*)0x7fff001feda3 = 0xb1;
    *(uint8_t*)0x7fff001feda2 = 0xdf;
    *(uint8_t*)0x7fff001feda1 = 0x40;
    *(uint64_t*)0x7fff001feda0 = v3225;

    // 0x140dd969e: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x5f;
    *(uint8_t*)0x7fff001fed26 = 0xf;
    *(uint8_t*)0x7fff001fed25 = 0xf5;
    *(uint8_t*)0x7fff001fed24 = 0x5d;
    *(uint8_t*)0x7fff001fed23 = 0x4e;
    *(uint8_t*)0x7fff001fed22 = 0x20;
    *(uint8_t*)0x7fff001fed21 = 0xbf;
    *(uint64_t*)0x7fff001fed20 = v3254;

    // 0x140dd96c5: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3091;

    // 0x140dd96d0: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2893;

    // 0x140dd96d7: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3336;

    // 0x140dd9760: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2938;

    // 0x140dd9784: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2876;

    // 0x140dd97e5: cmp r15, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd97ef: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140dd9803: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xd7;
    *(uint8_t*)0x7fff001fed2e = 0x1d;
    *(uint8_t*)0x7fff001fed2d = 0xbd;
    *(uint8_t*)0x7fff001fed2c = 0xc7;
    *(uint8_t*)0x7fff001fed2b = 0xc6;
    *(uint8_t*)0x7fff001fed2a = 0x24;
    *(uint8_t*)0x7fff001fed29 = 0xc9;
    *(uint64_t*)0x7fff001fed28 = v3716;

    // 0x140dd9859: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x140dd9868: mov ecx, edx
    *(bytes<0>*)<sym> = t519;

    // 0x140dd9870: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3851;

    // 0x140dd9897: mov ecx, r15d
    *(bytes<0>*)<sym> = t520;

    // 0x140dd98d1: mov ecx, edx
    *(bytes<0>*)<sym> = t521;

    // 0x140dd9910: mov ecx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x140dd9963: mov ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x140dd9976: mov qword ptr [rax + rcx], r10
    *(uint8_t*)0x7fff001ff027 = t524;
    *(uint8_t*)0x7fff001ff026 = t525;
    *(uint8_t*)0x7fff001ff025 = t526;
    *(uint8_t*)0x7fff001ff024 = t527;
    *(uint8_t*)0x7fff001ff023 = t528;
    *(uint8_t*)0x7fff001ff022 = t529;
    *(uint8_t*)0x7fff001ff021 = t530;
    *(uint64_t*)0x7fff001ff020 = v3552;

    // 0x140dd998e: cmp r15, rax
    *(bytes<0>*)<sym> = t531;

    // 0x140dd9999: and eax, r12d
    *(bytes<0>*)<sym> = t532;

    // 0x140dd999f: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t533;
    *(uint8_t*)0x7fff001fee26 = t534;
    *(uint8_t*)0x7fff001fee25 = t535;
    *(uint8_t*)0x7fff001fee24 = t536;
    *(uint8_t*)0x7fff001fee23 = t537;
    *(uint8_t*)0x7fff001fee22 = t538;
    *(uint8_t*)0x7fff001fee21 = t539;
    *(uint64_t*)0x7fff001fee20 = v4205;

    // 0x140dd99d4: mov ecx, edx
    *(bytes<0>*)<sym> = t540;

    // 0x140dd99ff: mov ecx, edx
    *(bytes<0>*)<sym> = t541;

    // 0x140dd9a35: mov ecx, edx
    *(bytes<0>*)<sym> = t542;

    // 0x140dd9a6c: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4454;

    // 0x140dd9a96: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4497;

    // 0x140dd9ac0: mov ecx, edx
    *(bytes<0>*)<sym> = t543;

    // 0x140dd9ad3: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = 0xd7;
    *(uint8_t*)0x7fff001ff00e = 0x1d;
    *(uint8_t*)0x7fff001ff00d = 0xbd;
    *(uint8_t*)0x7fff001ff00c = 0xc7;
    *(uint8_t*)0x7fff001ff00b = 0xc6;
    *(uint8_t*)0x7fff001ff00a = 0x24;
    *(uint8_t*)0x7fff001ff009 = 0xc9;
    *(uint64_t*)0x7fff001ff008 = v4559;

    // 0x140dd9af3: cmp r14, rcx
    *(bytes<0>*)<sym> = t544;

    // 0x140dd9afc: movzx ebx, r8b
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x140dd9b26: mov ecx, edx
    *(bytes<0>*)<sym> = t547;

    // 0x140dd9b2b: and r11d, ebx
    *(bytes<0>*)<sym> = t548;

    // 0x140dd9b2e: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t549;
    *(uint8_t*)0x7fff001fedfe = t550;
    *(uint8_t*)0x7fff001fedfd = t551;
    *(uint8_t*)0x7fff001fedfc = t552;
    *(uint8_t*)0x7fff001fedfb = t553;
    *(uint8_t*)0x7fff001fedfa = t554;
    *(uint8_t*)0x7fff001fedf9 = t555;
    *(uint64_t*)0x7fff001fedf8 = v4672;

    // 0x140dd9b3c: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t556;
    *(uint8_t*)0x7fff001fed3e = t557;
    *(uint8_t*)0x7fff001fed3d = t558;
    *(uint8_t*)0x7fff001fed3c = t559;
    *(uint8_t*)0x7fff001fed3b = t560;
    *(uint8_t*)0x7fff001fed3a = t561;
    *(uint8_t*)0x7fff001fed39 = t562;
    *(uint64_t*)0x7fff001fed38 = v4701;

    // 0x140dd9b6d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x31f8db68e9225491;

    // 0x140dd9b70: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140dd9b80: cmp r12, rax
    *(bytes<0>*)<sym> = 0x31f8db68e9225492;

    // 0x140dd9bb7: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x140dd9be5: mov ecx, edx
    *(bytes<0>*)<sym> = t564;

    // 0x140dd9c1e: mov ecx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x140dd9c33: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t566;
    *(uint8_t*)0x7fff001fed56 = t567;
    *(uint8_t*)0x7fff001fed55 = t568;
    *(uint8_t*)0x7fff001fed54 = t569;
    *(uint8_t*)0x7fff001fed53 = t570;
    *(uint8_t*)0x7fff001fed52 = t571;
    *(uint8_t*)0x7fff001fed51 = t572;
    *(uint64_t*)0x7fff001fed50 = v4985;

    // 0x140dd9c51: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t573;
    *(uint8_t*)0x7fff001fed4e = t574;
    *(uint8_t*)0x7fff001fed4d = t575;
    *(uint8_t*)0x7fff001fed4c = t576;
    *(uint8_t*)0x7fff001fed4b = t577;
    *(uint8_t*)0x7fff001fed4a = t578;
    *(uint8_t*)0x7fff001fed49 = t579;
    *(uint64_t*)0x7fff001fed48 = v5025;

    // 0x140dd9c60: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5052;

    // 0x140dd9ca4: mov ecx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x140dd9cc3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t581;
    *(uint8_t*)0x7fff001fed5e = t582;
    *(uint8_t*)0x7fff001fed5d = t583;
    *(uint8_t*)0x7fff001fed5c = t584;
    *(uint8_t*)0x7fff001fed5b = t585;
    *(uint8_t*)0x7fff001fed5a = t586;
    *(uint8_t*)0x7fff001fed59 = t587;
    *(uint64_t*)0x7fff001fed58 = v5164;

    // 0x140dd9cd2: movzx ecx, dil
    *(bytes<0>*)<sym> = t588;
    *(bytes<0>*)<sym> = t589;

    // 0x140dd9cd6: and edx, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x140dd9cdb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t591;
    *(uint8_t*)0x7fff001fedee = t592;
    *(uint8_t*)0x7fff001feded = t593;
    *(uint8_t*)0x7fff001fedec = t594;
    *(uint8_t*)0x7fff001fedeb = t595;
    *(uint8_t*)0x7fff001fedea = t596;
    *(uint8_t*)0x7fff001fede9 = t597;
    *(uint64_t*)0x7fff001fede8 = v5191;

    // 0x140dd9d02: mov ecx, edx
    *(bytes<0>*)<sym> = t598;

    // 0x140dd9d11: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t599;
    *(uint8_t*)0x7fff001fed46 = t600;
    *(uint8_t*)0x7fff001fed45 = t601;
    *(uint8_t*)0x7fff001fed44 = t602;
    *(uint8_t*)0x7fff001fed43 = t603;
    *(uint8_t*)0x7fff001fed42 = t604;
    *(uint8_t*)0x7fff001fed41 = t605;
    *(uint64_t*)0x7fff001fed40 = v5267;

    // 0x140dd9d1e: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = t606;
    *(uint8_t*)0x7fff001fed76 = t607;
    *(uint8_t*)0x7fff001fed75 = t608;
    *(uint8_t*)0x7fff001fed74 = t609;
    *(uint8_t*)0x7fff001fed73 = t610;
    *(uint8_t*)0x7fff001fed72 = t611;
    *(uint8_t*)0x7fff001fed71 = t612;
    *(uint64_t*)0x7fff001fed70 = v4862;

    // 0x140dd9d2b: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t613;
    *(uint8_t*)0x7fff001fed6e = t614;
    *(uint8_t*)0x7fff001fed6d = t615;
    *(uint8_t*)0x7fff001fed6c = t616;
    *(uint8_t*)0x7fff001fed6b = t617;
    *(uint8_t*)0x7fff001fed6a = t618;
    *(uint8_t*)0x7fff001fed69 = t619;
    *(uint64_t*)0x7fff001fed68 = v5079;

    // 0x140dd9d4d: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xf5;
    *(uint8_t*)0x7fff001fedb6 = 0xde;
    *(uint8_t*)0x7fff001fedb5 = 0x8f;
    *(uint8_t*)0x7fff001fedb4 = 0xf6;
    *(uint8_t*)0x7fff001fedb3 = 0xe1;
    *(uint8_t*)0x7fff001fedb2 = 0xda;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v4816;

    // 0x140dd9d63: mov ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x140dd9da6: mov ecx, edx
    *(bytes<0>*)<sym> = t621;

    // 0x140dd9de3: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = 0x20;

    // 0x140dd9dea: mov ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x140dd9e0a: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t623;
    *(uint8_t*)0x7fff001fed66 = t624;
    *(uint8_t*)0x7fff001fed65 = t625;
    *(uint8_t*)0x7fff001fed64 = t626;
    *(uint8_t*)0x7fff001fed63 = t627;
    *(uint8_t*)0x7fff001fed62 = t628;
    *(uint8_t*)0x7fff001fed61 = t629;
    *(uint64_t*)0x7fff001fed60 = v5573;

    // 0x140dd9e22: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t630;
    *(uint8_t*)0x7fff001fedde = t631;
    *(uint8_t*)0x7fff001feddd = t632;
    *(uint8_t*)0x7fff001feddc = t633;
    *(uint8_t*)0x7fff001feddb = t634;
    *(uint8_t*)0x7fff001fedda = t635;
    *(uint8_t*)0x7fff001fedd9 = t636;
    *(uint64_t*)0x7fff001fedd8 = v5601;

    // 0x140dd9e36: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5630;

    // 0x140dd9e3e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t637;
    *(uint8_t*)0x7fff001fed7e = t638;
    *(uint8_t*)0x7fff001fed7d = t639;
    *(uint8_t*)0x7fff001fed7c = t640;
    *(uint8_t*)0x7fff001fed7b = t641;
    *(uint8_t*)0x7fff001fed7a = t642;
    *(uint8_t*)0x7fff001fed79 = t643;
    *(uint64_t*)0x7fff001fed78 = v5643;

    // 0x140dd9e72: mov ecx, edx
    *(bytes<0>*)<sym> = t644;

    // 0x140dd9e8b: cmp rbx, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x140dd9e96: movzx eax, al
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x140dd9e99: and ecx, eax
    *(bytes<0>*)<sym> = t648;

    // 0x140dd9efb: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t649;
    *(uint8_t*)0x7fff001fed86 = t650;
    *(uint8_t*)0x7fff001fed85 = t651;
    *(uint8_t*)0x7fff001fed84 = t652;
    *(uint8_t*)0x7fff001fed83 = t653;
    *(uint8_t*)0x7fff001fed82 = t654;
    *(uint8_t*)0x7fff001fed81 = t655;
    *(uint64_t*)0x7fff001fed80 = v5833;

    // 0x140dd9f13: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t656;
    *(uint8_t*)0x7fff001fed8e = t657;
    *(uint8_t*)0x7fff001fed8d = t658;
    *(uint8_t*)0x7fff001fed8c = t659;
    *(uint8_t*)0x7fff001fed8b = t660;
    *(uint8_t*)0x7fff001fed8a = t661;
    *(uint8_t*)0x7fff001fed89 = t662;
    *(uint64_t*)0x7fff001fed88 = v5852;

    // 0x140dd9f42: mov ecx, edi
    *(bytes<0>*)<sym> = t663;

    // 0x140dd9f9b: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t664;
    *(uint8_t*)0x7fff001fee0e = t665;
    *(uint8_t*)0x7fff001fee0d = t666;
    *(uint8_t*)0x7fff001fee0c = t667;
    *(uint8_t*)0x7fff001fee0b = t668;
    *(uint8_t*)0x7fff001fee0a = t669;
    *(uint8_t*)0x7fff001fee09 = t670;
    *(uint64_t*)0x7fff001fee08 = v5763;

    // 0x140dd9fa6: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t671;
    *(uint8_t*)0x7fff001fee06 = t672;
    *(uint8_t*)0x7fff001fee05 = t673;
    *(uint8_t*)0x7fff001fee04 = t674;
    *(uint8_t*)0x7fff001fee03 = t675;
    *(uint8_t*)0x7fff001fee02 = t676;
    *(uint8_t*)0x7fff001fee01 = t677;
    *(uint64_t*)0x7fff001fee00 = v6028;

    // 0x140dda015: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t678;
    *(uint8_t*)0x7fff001fedde = t679;
    *(uint8_t*)0x7fff001feddd = t680;
    *(uint8_t*)0x7fff001feddc = t681;
    *(uint8_t*)0x7fff001feddb = t682;
    *(uint8_t*)0x7fff001fedda = t683;
    *(uint8_t*)0x7fff001fedd9 = t684;
    *(uint64_t*)0x7fff001fedd8 = v6224;

    // 0x140dda03a: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t685;
    *(uint8_t*)0x7fff001fee1e = t686;
    *(uint8_t*)0x7fff001fee1d = t687;
    *(uint8_t*)0x7fff001fee1c = t688;
    *(uint8_t*)0x7fff001fee1b = t689;
    *(uint8_t*)0x7fff001fee1a = t690;
    *(uint8_t*)0x7fff001fee19 = t691;
    *(uint64_t*)0x7fff001fee18 = v6276;

    // 0x140dda064: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t692;
    *(uint8_t*)0x7fff001fedce = t693;
    *(uint8_t*)0x7fff001fedcd = t694;
    *(uint8_t*)0x7fff001fedcc = t695;
    *(uint8_t*)0x7fff001fedcb = t696;
    *(uint8_t*)0x7fff001fedca = t697;
    *(uint8_t*)0x7fff001fedc9 = t698;
    *(uint64_t*)0x7fff001fedc8 = v6326;

    // 0x140dda13d: mov qword ptr [rsi], r10
    *(uint8_t*)0x7fff001fee47 = t699;
    *(uint8_t*)0x7fff001fee46 = t700;
    *(uint8_t*)0x7fff001fee45 = t701;
    *(uint8_t*)0x7fff001fee44 = t702;
    *(uint8_t*)0x7fff001fee43 = t703;
    *(uint8_t*)0x7fff001fee42 = t704;
    *(uint8_t*)0x7fff001fee41 = t705;
    *(uint64_t*)0x7fff001fee40 = v6587;

    // 0x140dda140: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t706;
    *(uint8_t*)0x7fff001fee4e = t707;
    *(uint8_t*)0x7fff001fee4d = t708;
    *(uint8_t*)0x7fff001fee4c = t709;
    *(uint8_t*)0x7fff001fee4b = t710;
    *(uint8_t*)0x7fff001fee4a = t711;
    *(uint8_t*)0x7fff001fee49 = t712;
    *(uint64_t*)0x7fff001fee48 = v6298;

    // 0x140dda144: mov qword ptr [rsi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t713;
    *(uint8_t*)0x7fff001fee76 = t714;
    *(uint8_t*)0x7fff001fee75 = t715;
    *(uint8_t*)0x7fff001fee74 = t716;
    *(uint8_t*)0x7fff001fee73 = t717;
    *(uint8_t*)0x7fff001fee72 = t718;
    *(uint8_t*)0x7fff001fee71 = t719;
    *(uint64_t*)0x7fff001fee70 = v6465;

    // 0x140dda148: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t720;
    *(uint8_t*)0x7fff001feece = t721;
    *(uint8_t*)0x7fff001feecd = t722;
    *(uint8_t*)0x7fff001feecc = t723;
    *(uint8_t*)0x7fff001feecb = t724;
    *(uint8_t*)0x7fff001feeca = t725;
    *(uint8_t*)0x7fff001feec9 = t726;
    *(uint64_t*)0x7fff001feec8 = v6548;

    // 0x140dda157: movzx eax, al
    *(bytes<0>*)<sym> = t727;
    *(bytes<0>*)<sym> = t728;

    // 0x140dda17c: mov qword ptr [rsi + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t729;
    *(uint8_t*)0x7fff001feeee = t730;
    *(uint8_t*)0x7fff001feeed = t731;
    *(uint8_t*)0x7fff001feeec = t732;
    *(uint8_t*)0x7fff001feeeb = t733;
    *(uint8_t*)0x7fff001feeea = t734;
    *(uint8_t*)0x7fff001feee9 = t735;
    *(uint64_t*)0x7fff001feee8 = v6676;

    // 0x140dda191: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t736;
    *(uint8_t*)0x7fff001fedc6 = t737;
    *(uint8_t*)0x7fff001fedc5 = t738;
    *(uint8_t*)0x7fff001fedc4 = t739;
    *(uint8_t*)0x7fff001fedc3 = t740;
    *(uint8_t*)0x7fff001fedc2 = t741;
    *(uint8_t*)0x7fff001fedc1 = t742;
    *(uint64_t*)0x7fff001fedc0 = v6693;

    // 0x140dda1a2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x61;
    *(uint8_t*)0x7fff001fedd6 = 0x4d;
    *(uint8_t*)0x7fff001fedd5 = 0xf0;
    *(uint8_t*)0x7fff001fedd4 = 0xc7;
    *(uint8_t*)0x7fff001fedd3 = 0x63;
    *(uint8_t*)0x7fff001fedd2 = 0xa5;
    *(uint8_t*)0x7fff001fedd1 = 0x65;
    *(uint64_t*)0x7fff001fedd0 = v6714;

    // 0x140dda242: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t743;
    *(uint8_t*)0x7fff001fedf6 = t744;
    *(uint8_t*)0x7fff001fedf5 = t745;
    *(uint8_t*)0x7fff001fedf4 = t746;
    *(uint8_t*)0x7fff001fedf3 = t747;
    *(uint8_t*)0x7fff001fedf2 = t748;
    *(uint8_t*)0x7fff001fedf1 = t749;
    *(uint64_t*)0x7fff001fedf0 = v6834;

    // 0x140dda2f0: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t750;
    *(uint8_t*)0x7fff001fef2e = t751;
    *(uint8_t*)0x7fff001fef2d = t752;
    *(uint8_t*)0x7fff001fef2c = t753;
    *(uint8_t*)0x7fff001fef2b = t754;
    *(uint8_t*)0x7fff001fef2a = t755;
    *(uint8_t*)0x7fff001fef29 = t756;
    *(uint64_t*)0x7fff001fef28 = v7059;

    // 0x140dda328: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t757;
    *(uint8_t*)0x7fff001fef36 = t758;
    *(uint8_t*)0x7fff001fef35 = t759;
    *(uint8_t*)0x7fff001fef34 = t760;
    *(uint8_t*)0x7fff001fef33 = t761;
    *(uint8_t*)0x7fff001fef32 = t762;
    *(uint8_t*)0x7fff001fef31 = t763;
    *(uint64_t*)0x7fff001fef30 = v7158;

    // 0x140dda371: mov qword ptr [r9 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t764;
    *(uint8_t*)0x7fff001fefb6 = t765;
    *(uint8_t*)0x7fff001fefb5 = t766;
    *(uint8_t*)0x7fff001fefb4 = t767;
    *(uint8_t*)0x7fff001fefb3 = t768;
    *(uint8_t*)0x7fff001fefb2 = t769;
    *(uint8_t*)0x7fff001fefb1 = t770;
    *(uint64_t*)0x7fff001fefb0 = v7252;

    // 0x140dda3db: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t771;
    *(uint8_t*)0x7fff001fefde = t772;
    *(uint8_t*)0x7fff001fefdd = t773;
    *(uint8_t*)0x7fff001fefdc = t774;
    *(uint8_t*)0x7fff001fefdb = t775;
    *(uint8_t*)0x7fff001fefda = t776;
    *(uint8_t*)0x7fff001fefd9 = t777;
    *(uint64_t*)0x7fff001fefd8 = v7359;

    // 0x1403d8d54: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x8d;
    *(uint64_t*)0x7fff001fee38 = 0x1403d8d59;

    // 0x1403d8d61: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x8d;
    *(uint64_t*)0x7fff001feff8 = 0x1403d8d65;

    // 0xd71dbdc7c624c961: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t778;
    *(uint8_t*)0xd71dbdc7c624c961 = t778;

    // 0xd71dbdc7c624c963: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t779;
    *(uint8_t*)0xd71dbdc7c624c961 = t779;

    // 0xd71dbdc7c624c965: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t780;
    *(uint8_t*)0xd71dbdc7c624c961 = t780;

    // 0xd71dbdc7c624c967: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t781;
    *(uint8_t*)0xd71dbdc7c624c961 = t781;

    // 0xd71dbdc7c624c969: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t782;
    *(uint8_t*)0xd71dbdc7c624c961 = t782;

    // 0xd71dbdc7c624c96b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t783;
    *(uint8_t*)0xd71dbdc7c624c961 = t783;

    // 0xd71dbdc7c624c96d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t784;
    *(uint8_t*)0xd71dbdc7c624c961 = t784;

    // 0xd71dbdc7c624c96f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t785;
    *(uint8_t*)0xd71dbdc7c624c961 = t785;

    // 0xd71dbdc7c624c971: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t786;
    *(uint8_t*)0xd71dbdc7c624c961 = t786;

    // 0xd71dbdc7c624c973: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t787;
    *(uint8_t*)0xd71dbdc7c624c961 = t787;

    // 0xd71dbdc7c624c975: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t788;
    *(uint8_t*)0xd71dbdc7c624c961 = t788;

    // 0xd71dbdc7c624c977: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t789;
    *(uint8_t*)0xd71dbdc7c624c961 = t789;

    // 0xd71dbdc7c624c979: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t790;
    *(uint8_t*)0xd71dbdc7c624c961 = t790;

    // 0xd71dbdc7c624c97b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t791;
    *(uint8_t*)0xd71dbdc7c624c961 = t791;

    // 0xd71dbdc7c624c97d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t792;
    *(uint8_t*)0xd71dbdc7c624c961 = t792;

    // 0xd71dbdc7c624c97f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t793;
    *(uint8_t*)0xd71dbdc7c624c961 = t793;

    // 0xd71dbdc7c624c981: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t794;
    *(uint8_t*)0xd71dbdc7c624c961 = t794;

    // 0xd71dbdc7c624c983: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t795;
    *(uint8_t*)0xd71dbdc7c624c961 = t795;

    // 0xd71dbdc7c624c985: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t796;
    *(uint8_t*)0xd71dbdc7c624c961 = t796;

    // 0xd71dbdc7c624c987: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t797;
    *(uint8_t*)0xd71dbdc7c624c961 = t797;

    // 0xd71dbdc7c624c989: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t798;
    *(uint8_t*)0xd71dbdc7c624c961 = t798;

    // 0xd71dbdc7c624c98b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t799;
    *(uint8_t*)0xd71dbdc7c624c961 = t799;

    // 0xd71dbdc7c624c98d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t800;
    *(uint8_t*)0xd71dbdc7c624c961 = t800;

    // 0xd71dbdc7c624c98f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t801;
    *(uint8_t*)0xd71dbdc7c624c961 = t801;

    // 0xd71dbdc7c624c991: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t802;
    *(uint8_t*)0xd71dbdc7c624c961 = t802;

    // 0xd71dbdc7c624c993: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t803;
    *(uint8_t*)0xd71dbdc7c624c961 = t803;

    // 0xd71dbdc7c624c995: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t804;
    *(uint8_t*)0xd71dbdc7c624c961 = t804;

    // 0xd71dbdc7c624c997: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t805;
    *(uint8_t*)0xd71dbdc7c624c961 = t805;

    // 0xd71dbdc7c624c999: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t806;
    *(uint8_t*)0xd71dbdc7c624c961 = t806;

    // 0xd71dbdc7c624c99b: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t807;
    *(uint8_t*)0xd71dbdc7c624c961 = t807;

    // 0xd71dbdc7c624c99d: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t808;
    *(uint8_t*)0xd71dbdc7c624c961 = t808;

    // 0xd71dbdc7c624c99f: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t809;
    *(uint8_t*)0xd71dbdc7c624c961 = t809;

    // 0xd71dbdc7c624c9a1: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t810;
    *(uint8_t*)0xd71dbdc7c624c961 = t810;

    // 0xd71dbdc7c624c9a3: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t811;
    *(uint8_t*)0xd71dbdc7c624c961 = t811;

    // 0xd71dbdc7c624c9a5: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t812;
    *(uint8_t*)0xd71dbdc7c624c961 = t812;

    // 0xd71dbdc7c624c9a7: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t813;
    *(uint8_t*)0xd71dbdc7c624c961 = t813;

    // 0xd71dbdc7c624c9a9: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t814;
    *(uint8_t*)0xd71dbdc7c624c961 = t814;

    // 0xd71dbdc7c624c9ab: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t815;
    *(uint8_t*)0xd71dbdc7c624c961 = t815;

    // 0xd71dbdc7c624c9ad: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t816;
    *(uint8_t*)0xd71dbdc7c624c961 = t816;

    // 0xd71dbdc7c624c9af: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t817;
    *(uint8_t*)0xd71dbdc7c624c961 = t817;

    // 0xd71dbdc7c624c9b1: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t818;
    *(uint8_t*)0xd71dbdc7c624c961 = t818;

    // 0xd71dbdc7c624c9b3: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t819;
    *(uint8_t*)0xd71dbdc7c624c961 = t819;

    // 0xd71dbdc7c624c9b5: add byte ptr [rax], al
    *(uint8_t*)0xd71dbdc7c624c961 = t820;
    *(uint8_t*)0xd71dbdc7c624c961 = t820;
```
