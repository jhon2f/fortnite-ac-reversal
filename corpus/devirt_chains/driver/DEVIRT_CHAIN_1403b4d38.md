# Devirtualized pseudocode — chain driver_1403b4d38

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b4d38` |
| seed | `0x21b60083fe3ce4c2` |
| insns_emulated | `3282` |
| expected_insns | `836` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x515a08d09627b60c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 799 |
| raw mem_writes | 5752 |
| stmts after lifting | 1867 |
| constant-only writes before fold | 989 |
| constant-only writes after fold  | 989 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 453 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x515a08d09627a36c
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x515a08d09627b60e
```

## CSE common sub-expressions

```
    t1 = (v4024 ^ v4022)
    t2 = (v4026 * v4022)
    t3 = (v4037 >> 0x3c)
    t4 = (v4046 >> 0x20)
    t5 = (v4048 >> (zext<64>(extract<7:0>(v4039)) & 0x3f))
    t6 = (v4055 ^ v4033)
    t7 = (v4080 * v4022)
    t8 = (v4095 ^ v4093)
    t9 = (v4097 * v4093)
   t10 = (v4108 >> 0x3c)
   t11 = (v4117 >> 0x20)
   t12 = (v4119 >> (zext<64>(extract<7:0>(v4110)) & 0x3f))
   t13 = (v4126 ^ v4104)
   t14 = (v4142 ^ v4140)
   t15 = (v4144 * v4140)
   t16 = (v4155 >> 0x3c)
   t17 = (v4164 >> 0x20)
   t18 = (v4166 >> (zext<64>(extract<7:0>(v4157)) & 0x3f))
   t19 = (v4133 * v4093)
   t20 = (v4173 ^ v4151)
   t21 = (v4184 * v4140)
   t22 = (v4091 ^ v4180)
   t23 = (v4239 + v4221)
   t24 = (v4191 ^ v4180)
   t25 = (v4256 ^ v4249)
   t26 = concat(0x0, ((v4270 == 0) ? 0x1 : 0x0))
   t27 = (v4287 ^ v4285)
   t28 = (v4289 * v4285)
   t29 = (v4300 >> 0x3c)
   t30 = (v4309 >> 0x20)
   t31 = (v4311 >> (zext<64>(extract<7:0>(v4302)) & 0x3f))
   t32 = (v4318 ^ v4296)
   t33 = (v4325 * v4285)
   t34 = (v4332 ^ v4180)
   t35 = (v4343 ^ v4336)
   t36 = concat(0x0, ((v4357 == 0) ? 0x1 : 0x0))
   t37 = (v4352 | v4265)
   t38 = concat(0x0, ((v4380 == 1) ? 0x1 : 0x0))
   t39 = (v3990 ^ v4384)
   t40 = (v4386 * v4384)
   t41 = (v4397 >> 0x3c)
   t42 = (v4406 >> 0x20)
   t43 = (v4408 >> (zext<64>(extract<7:0>(v4399)) & 0x3f))
   t44 = (v4415 ^ v4393)
   t45 = (v4422 * v4384)
   t46 = (v4429 ^ v4180)
   t47 = concat(0x0, ((v4462 == 0) ? 0x1 : 0x0))
   t48 = concat(0x0, ((v4462 == 1) ? 0x1 : 0x0))
   t49 = (v4483 ^ v4481)
   t50 = (v4485 * v4481)
   t51 = (v4496 >> 0x3c)
   t52 = (v4505 >> 0x20)
   t53 = (v4507 >> (zext<64>(extract<7:0>(v4498)) & 0x3f))
   t54 = zext<?>(v4594)
   t55 = (v4514 ^ v4492)
   t56 = (v4613 * v4481)
   t57 = (v4626 ^ v4624)
   t58 = (v4628 * v4624)
   t59 = (v4639 >> 0x3c)
   t60 = (v4648 >> 0x20)
   t61 = (v4650 >> (zext<64>(extract<7:0>(v4641)) & 0x3f))
   t62 = (v4657 ^ v4635)
   t63 = (v4664 * v4624)
   t64 = (v4620 ^ v4671)
   t65 = (v4684 ^ v4682)
   t66 = (v4686 * v4682)
   t67 = (v4697 >> 0x3c)
   t68 = (v4706 >> 0x20)
   t69 = (v4708 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
   t70 = (v4722 ^ v4675)
   t71 = (v4715 ^ v4693)
   t72 = (v4742 * v4682)
   t73 = (v4749 ^ v4671)
   t74 = (v4760 ^ v4753)
   t75 = (v4241 * v4595)
   t76 = (v4808 - v4780)
   t77 = (v4724 | v4762)
   t78 = concat(0x0, ((v4827 == 1) ? 0x1 : 0x0))
   t79 = (v4833 ^ v4831)
   t80 = (v4835 * v4831)
   t81 = (v4846 >> 0x3c)
   t82 = (v4855 >> 0x20)
   t83 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t84 = (v4864 ^ v4842)
   t85 = (v4871 * v4831)
   t86 = (v4878 ^ v4671)
   t87 = (v4898 ^ v4891)
   t88 = concat(0x0, ((v4905 == 1) ? 0x1 : 0x0))
   t89 = (v4479 ^ v4944)
   t90 = (v4946 * v4944)
   t91 = (v4957 >> 0x3c)
   t92 = (v4966 >> 0x20)
   t93 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t94 = (v4975 ^ v4953)
   t95 = (v4982 * v4944)
   t96 = (v4989 ^ v4671)
   t97 = (v4993 - v5000)
   t98 = (v5016 + v5008)
   t99 = (v5032 ^ v5030)
  t100 = (v5034 * v5030)
  t101 = (v5045 >> 0x3c)
  t102 = (v5054 >> 0x20)
  t103 = (v5056 >> (zext<64>(extract<7:0>(v5047)) & 0x3f))
  t104 = (v5063 ^ v5041)
  t105 = (v5078 * v5030)
  t106 = (v5091 ^ v5089)
  t107 = (v5093 * v5089)
  t108 = (v5104 >> 0x3c)
  t109 = (v5113 >> 0x20)
  t110 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
  t111 = (v5122 ^ v5100)
  t112 = (v5129 * v5089)
  t113 = (v5085 ^ v5136)
  t114 = (v5147 ^ v5140)
  t115 = (v5171 ^ v5169)
  t116 = (v5173 * v5169)
  t117 = (v5184 >> 0x3c)
  t118 = (v5193 >> 0x20)
  t119 = (v5195 >> (zext<64>(extract<7:0>(v5186)) & 0x3f))
  t120 = (v5202 ^ v5180)
  t121 = (v5209 * v5169)
  t122 = (v5216 ^ v5136)
  t123 = (v5227 ^ v5220)
  t124 = (v5258 - v5070)
  t125 = (v5260 + 0x7c5d6)
  t126 = (v5293 | v5229)
  t127 = concat(extract<63:8>(v5008), ((v5300 == 1) ? 0x1 : 0x0))
  t128 = (v5306 ^ v5304)
  t129 = (v5308 * v5304)
  t130 = (v5319 >> 0x3c)
  t131 = (v5328 >> 0x20)
  t132 = (v5330 >> (zext<64>(extract<7:0>(v5321)) & 0x3f))
  t133 = concat(extract<63:8>(v5008), 0x0)
  t134 = (v5337 ^ v5315)
  t135 = (v5351 * v5304)
  t136 = (v5358 ^ v5136)
  t137 = (v5369 ^ v5362)
  t138 = concat(0x0, ((v5383 == 1) ? 0x1 : 0x0))
  t139 = (v4551 ^ v5400)
  t140 = (v5402 * v5400)
  t141 = (v5413 >> 0x3c)
  t142 = (v5422 >> 0x20)
  t143 = (v5424 >> (zext<64>(extract<7:0>(v5415)) & 0x3f))
  t144 = (v5431 ^ v5409)
  t145 = (v5458 * v5400)
  t146 = (v5465 ^ v5136)
  t147 = (v5476 - v5070)
  t148 = (v5494 + v5486)
  t149 = (v5531 ^ v5529)
  t150 = (v5533 * v5529)
  t151 = (v5544 >> 0x3c)
  t152 = (v5553 >> 0x20)
  t153 = (v5555 >> (zext<64>(extract<7:0>(v5546)) & 0x3f))
  t154 = (v5562 ^ v5540)
  t155 = (v5578 ^ v5576)
  t156 = (v5580 * v5576)
  t157 = (v5591 >> 0x3c)
  t158 = (v5600 >> 0x20)
  t159 = (v5602 >> (zext<64>(extract<7:0>(v5593)) & 0x3f))
  t160 = (v5569 * v5529)
  t161 = (v5609 ^ v5587)
  t162 = (v5620 * v5576)
  t163 = (v5616 ^ v5627)
  t164 = (v5640 ^ v5638)
  t165 = (v5642 * v5638)
  t166 = (v5653 >> 0x3c)
  t167 = (v5662 >> 0x20)
  t168 = (v5664 >> (zext<64>(extract<7:0>(v5655)) & 0x3f))
  t169 = (v5678 ^ v5631)
  t170 = (v5671 ^ v5649)
  t171 = (v5687 * v5638)
  t172 = (v5694 ^ v5627)
  t173 = (v5705 ^ v5698)
  t174 = (v5707 | v5680)
  t175 = (v5723 ^ v5721)
  t176 = (v5738 * v5721)
  t177 = (v5749 >> 0x3c)
  t178 = (v5758 >> 0x20)
  t179 = (v5760 >> (zext<64>(extract<7:0>(v5751)) & 0x3f))
  t180 = (v5767 ^ v5745)
  t181 = (v5774 * v5721)
  t182 = (v5781 ^ v5627)
  t183 = (v5792 ^ v5785)
  t184 = (v5822 - v5814)
  t185 = (v5794 | v5714)
  t186 = concat(0x0, ((v5861 == 1) ? 0x1 : 0x0))
  t187 = (v5867 ^ v5865)
  t188 = (v5869 * v5865)
  t189 = (v5880 >> 0x3c)
  t190 = (v5889 >> 0x20)
  t191 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
  t192 = (v5898 ^ v5876)
  t193 = (v5912 * v5865)
  t194 = (v5919 ^ v5627)
  t195 = (v5930 - v5070)
  t196 = (v5964 + v5956)
  t197 = (v5814 + v4523)
  t198 = (v5990 + v5982)
  t199 = (v6043 - v6045)
  t200 = (v6055 * v6047)
  t201 = (v6080 - v6045)
  t202 = (v6099 - v6057)
  t203 = (v6047 - v6057)
  t204 = (v6057 + v6045)
  t205 = (v6212 | v5229)
  t206 = concat(extract<63:8>(v6135), 0xde)
  t207 = concat(extract<63:8>(v5876), 0x1)
  t208 = concat(extract<63:8>(v6135), 0xdf)
  t209 = (v6214 | v5149)
  t210 = concat(0x0, ((v6237 == 0) ? 0x1 : 0x0))
  t211 = zext<?>(v6241)
  t212 = zext<?>(v6244)
  t213 = zext<?>(v6254)
  t214 = concat(0x0, (((v6237 == 0) ? 0x1 : 0x0) | 0x1))
  t215 = concat(0x0, ((((v6237 == 0) ? 0x1 : 0x0) | 0x1) & 0xdf))
  t216 = zext<?>(v6295)
  t217 = zext<?>(v6298)
  t218 = (v6313 * v6306)
  t219 = (v6319 + v6315)
  t220 = (v6321 * v4549)
  t221 = (v6333 * v6306)
  t222 = (v6339 + v6335)
  t223 = (v6341 * v2792)
  t224 = (v6371 * v4595)
  t225 = (v6361 + v6373)
  t226 = (v6385 - v6377)
  t227 = (v6363 - v6399)
  t228 = -(v6377)
  t229 = (v6467 - v6070)
  t230 = (v6477 + v6469)
  t231 = (v6487 | v4762)
  t232 = concat(extract<63:8>(v6377), 0xde)
  t233 = concat(extract<63:8>(v6377), 0xdf)
  t234 = (v6489 | v4724)
  t235 = concat(extract<63:8>(v6469), ((v6512 == 0) ? 0x1 : 0x0))
  t236 = concat(extract<63:8>(v6469), (((v6512 == 0) ? 0x1 : 0x0) | 0x1))
  t237 = concat(extract<63:8>(v6469), ((((v6512 == 0) ? 0x1 : 0x0) | 0x1) & 0xdf))
  t238 = zext<?>(v6592)
  t239 = (v6595 * v6479)
  t240 = (v6602 + v6080)
  t241 = (v6671 - v6673)
  t242 = (v5469 - v6687)
  t243 = (v6703 + v6695)
  t244 = (v6721 * v6717)
  t245 = (v6723 + v6727)
  t246 = (v6727 - v6687)
  t247 = (v6755 + v6747)
  t248 = (v6737 + v5923)
  t249 = (v6793 + v6785)
  t250 = (v6687 + v4523)
  t251 = (v6831 + v6823)
  t252 = (v6719 * v6860)
  t253 = (v6866 + v6862)
  t254 = (v6717 + v6880)
  t255 = (v6908 + v6900)
  t256 = (v6946 + v6938)
  t257 = (v6948 + v6516)
  t258 = extract<63:56>(v2048)
  t259 = extract<55:48>(v2048)
  t260 = extract<47:40>(v2048)
  t261 = extract<39:32>(v2048)
  t262 = extract<31:24>(v2048)
  t263 = extract<23:16>(v2048)
  t264 = extract<15:8>(v2048)
  t265 = extract<63:56>(v2050)
  t266 = extract<55:48>(v2050)
  t267 = extract<47:40>(v2050)
  t268 = extract<39:32>(v2050)
  t269 = extract<31:24>(v2050)
  t270 = extract<23:16>(v2050)
  t271 = extract<15:8>(v2050)
  t272 = extract<63:56>(v2054)
  t273 = extract<55:48>(v2054)
  t274 = extract<47:40>(v2054)
  t275 = extract<39:32>(v2054)
  t276 = extract<31:24>(v2054)
  t277 = extract<23:16>(v2054)
  t278 = extract<15:8>(v2054)
  t279 = extract<63:56>(v2058)
  t280 = extract<55:48>(v2058)
  t281 = extract<47:40>(v2058)
  t282 = extract<39:32>(v2058)
  t283 = extract<31:24>(v2058)
  t284 = extract<23:16>(v2058)
  t285 = extract<15:8>(v2058)
  t286 = extract<63:56>(v2056)
  t287 = extract<55:48>(v2056)
  t288 = extract<47:40>(v2056)
  t289 = extract<39:32>(v2056)
  t290 = extract<31:24>(v2056)
  t291 = extract<23:16>(v2056)
  t292 = extract<15:8>(v2056)
  t293 = extract<63:56>(v2051)
  t294 = extract<55:48>(v2051)
  t295 = extract<47:40>(v2051)
  t296 = extract<39:32>(v2051)
  t297 = extract<31:24>(v2051)
  t298 = extract<23:16>(v2051)
  t299 = extract<15:8>(v2051)
  t300 = extract<63:56>(v2053)
  t301 = extract<55:48>(v2053)
  t302 = extract<47:40>(v2053)
  t303 = extract<39:32>(v2053)
  t304 = extract<31:24>(v2053)
  t305 = extract<23:16>(v2053)
  t306 = extract<15:8>(v2053)
  t307 = extract<63:56>(v2055)
  t308 = extract<55:48>(v2055)
  t309 = extract<47:40>(v2055)
  t310 = extract<39:32>(v2055)
  t311 = extract<31:24>(v2055)
  t312 = extract<23:16>(v2055)
  t313 = extract<15:8>(v2055)
  t314 = extract<63:56>(v2057)
  t315 = extract<55:48>(v2057)
  t316 = extract<47:40>(v2057)
  t317 = extract<39:32>(v2057)
  t318 = extract<31:24>(v2057)
  t319 = extract<23:16>(v2057)
  t320 = extract<15:8>(v2057)
  t321 = extract<63:56>(v2403)
  t322 = extract<55:48>(v2403)
  t323 = extract<47:40>(v2403)
  t324 = extract<39:32>(v2403)
  t325 = extract<31:24>(v2403)
  t326 = extract<23:16>(v2403)
  t327 = extract<15:8>(v2403)
  t328 = extract<63:56>(v2059)
  t329 = extract<55:48>(v2059)
  t330 = extract<47:40>(v2059)
  t331 = extract<39:32>(v2059)
  t332 = extract<31:24>(v2059)
  t333 = extract<23:16>(v2059)
  t334 = extract<15:8>(v2059)
  t335 = extract<63:56>(v2049)
  t336 = extract<55:48>(v2049)
  t337 = extract<47:40>(v2049)
  t338 = extract<39:32>(v2049)
  t339 = extract<31:24>(v2049)
  t340 = extract<23:16>(v2049)
  t341 = extract<15:8>(v2049)
  t342 = extract<63:56>(v4221)
  t343 = extract<55:48>(v4221)
  t344 = extract<47:40>(v4221)
  t345 = extract<39:32>(v4221)
  t346 = extract<31:24>(v4221)
  t347 = extract<23:16>(v4221)
  t348 = extract<15:8>(v4221)
  t349 = ((v4357 == 0) ? 0x1 : 0x0)
  t350 = extract<31:0>(v4359)
  t351 = (v4433 - v4440)
  t352 = ((v4462 == 0) ? 0x1 : 0x0)
  t353 = extract<31:0>(v4464)
  t354 = extract<63:56>(v4536)
  t355 = extract<55:48>(v4536)
  t356 = extract<47:40>(v4536)
  t357 = extract<39:32>(v4536)
  t358 = extract<31:24>(v4536)
  t359 = extract<23:16>(v4536)
  t360 = extract<15:8>(v4536)
  t361 = extract<63:56>(v4566)
  t362 = extract<55:48>(v4566)
  t363 = extract<47:40>(v4566)
  t364 = extract<39:32>(v4566)
  t365 = extract<31:24>(v4566)
  t366 = extract<23:16>(v4566)
  t367 = extract<15:8>(v4566)
  t368 = (extract<31:0>(v4475) & extract<31:0>(v4382))
  t369 = extract<63:56>(v4595)
  t370 = extract<55:48>(v4595)
  t371 = extract<47:40>(v4595)
  t372 = extract<39:32>(v4595)
  t373 = extract<31:24>(v4594)
  t374 = extract<23:16>(v4594)
  t375 = extract<15:8>(v4594)
  t376 = extract<63:56>(v4724)
  t377 = extract<55:48>(v4724)
  t378 = extract<47:40>(v4724)
  t379 = extract<39:32>(v4724)
  t380 = extract<31:24>(v4724)
  t381 = extract<23:16>(v4724)
  t382 = extract<15:8>(v4724)
  t383 = extract<63:56>(v4762)
  t384 = extract<55:48>(v4762)
  t385 = extract<47:40>(v4762)
  t386 = extract<39:32>(v4762)
  t387 = extract<31:24>(v4762)
  t388 = extract<23:16>(v4762)
  t389 = extract<15:8>(v4762)
  t390 = extract<63:56>(v4900)
  t391 = extract<55:48>(v4900)
  t392 = extract<47:40>(v4900)
  t393 = extract<39:32>(v4900)
  t394 = extract<31:24>(v4900)
  t395 = extract<23:16>(v4900)
  t396 = extract<15:8>(v4900)
  t397 = extract<63:56>(v5149)
  t398 = extract<55:48>(v5149)
  t399 = extract<47:40>(v5149)
  t400 = extract<39:32>(v5149)
  t401 = extract<31:24>(v5149)
  t402 = extract<23:16>(v5149)
  t403 = extract<15:8>(v5149)
  t404 = extract<63:56>(v5229)
  t405 = extract<55:48>(v5229)
  t406 = extract<47:40>(v5229)
  t407 = extract<39:32>(v5229)
  t408 = extract<31:24>(v5229)
  t409 = extract<23:16>(v5229)
  t410 = extract<15:8>(v5229)
  t411 = extract<63:56>(v5378)
  t412 = extract<55:48>(v5378)
  t413 = extract<47:40>(v5378)
  t414 = extract<39:32>(v5378)
  t415 = extract<31:24>(v5378)
  t416 = extract<23:16>(v5378)
  t417 = extract<15:8>(v5378)
  t418 = extract<63:56>(v4549)
  t419 = extract<55:48>(v4549)
  t420 = extract<47:40>(v4549)
  t421 = extract<39:32>(v4549)
  t422 = extract<31:24>(v4549)
  t423 = extract<23:16>(v4549)
  t424 = extract<15:8>(v4549)
  t425 = extract<63:56>(v6015)
  t426 = extract<55:48>(v6015)
  t427 = extract<47:40>(v6015)
  t428 = extract<39:32>(v6015)
  t429 = extract<31:24>(v6015)
  t430 = extract<23:16>(v6015)
  t431 = extract<15:8>(v6015)
  t432 = (v6241 | extract<31:0>(v4359))
  t433 = (extract<31:0>(v6252) | v6244)
  t434 = ((((v6237 == 0) ? 0x1 : 0x0) | 0x1) & 0xdf)
  t435 = zext<?>(v6294)
  t436 = (v6254 & v6295)
  t437 = extract<63:56>(v6516)
  t438 = extract<55:48>(v6516)
  t439 = extract<47:40>(v6516)
  t440 = extract<39:32>(v6516)
  t441 = extract<31:24>(v6516)
  t442 = extract<23:16>(v6516)
  t443 = extract<15:8>(v6516)
  t444 = extract<63:56>(v6204)
  t445 = extract<55:48>(v6204)
  t446 = extract<47:40>(v6204)
  t447 = extract<39:32>(v6204)
  t448 = extract<31:24>(v6204)
  t449 = extract<23:16>(v6204)
  t450 = extract<15:8>(v6204)
  t451 = extract<63:56>(v6329)
  t452 = extract<55:48>(v6329)
  t453 = extract<47:40>(v6329)
  t454 = extract<39:32>(v6329)
  t455 = extract<31:24>(v6329)
  t456 = extract<23:16>(v6329)
  t457 = extract<15:8>(v6329)
  t458 = extract<63:56>(v6349)
  t459 = extract<55:48>(v6349)
  t460 = extract<47:40>(v6349)
  t461 = extract<39:32>(v6349)
  t462 = extract<31:24>(v6349)
  t463 = extract<23:16>(v6349)
  t464 = extract<15:8>(v6349)
  t465 = extract<63:56>(v6459)
  t466 = extract<55:48>(v6459)
  t467 = extract<47:40>(v6459)
  t468 = extract<39:32>(v6459)
  t469 = extract<31:24>(v6459)
  t470 = extract<23:16>(v6459)
  t471 = extract<15:8>(v6459)
  t472 = ((((v6512 == 0) ? 0x1 : 0x0) | 0x1) & 0xdf)
  t473 = zext<?>(v6591)
  t474 = extract<63:56>(v6606)
  t475 = extract<55:48>(v6606)
  t476 = extract<47:40>(v6606)
  t477 = extract<39:32>(v6606)
  t478 = extract<31:24>(v6606)
  t479 = extract<23:16>(v6606)
  t480 = extract<15:8>(v6606)
  t481 = extract<63:56>(v6841)
  t482 = extract<55:48>(v6841)
  t483 = extract<47:40>(v6841)
  t484 = extract<39:32>(v6841)
  t485 = extract<31:24>(v6841)
  t486 = extract<23:16>(v6841)
  t487 = extract<15:8>(v6841)
  t488 = extract<7:0>(v7022)
  t489 = (0x2 * extract<7:0>(v7022))
  t490 = (0x3 * extract<7:0>(v7022))
  t491 = (0x4 * extract<7:0>(v7022))
  t492 = (0x5 * extract<7:0>(v7022))
  t493 = (0x6 * extract<7:0>(v7022))
  t494 = (0x7 * extract<7:0>(v7022))
  t495 = (0x8 * extract<7:0>(v7022))
  t496 = (0x9 * extract<7:0>(v7022))
  t497 = (0xa * extract<7:0>(v7022))
  t498 = (0xb * extract<7:0>(v7022))
  t499 = (0xc * extract<7:0>(v7022))
  t500 = (0xd * extract<7:0>(v7022))
  t501 = (0xe * extract<7:0>(v7022))
  t502 = (0xf * extract<7:0>(v7022))
  t503 = (0x10 * extract<7:0>(v7022))
  t504 = (0x11 * extract<7:0>(v7022))
  t505 = (0x12 * extract<7:0>(v7022))
  t506 = (0x13 * extract<7:0>(v7022))
  t507 = (0x14 * extract<7:0>(v7022))
  t508 = (0x15 * extract<7:0>(v7022))
  t509 = (0x16 * extract<7:0>(v7022))
  t510 = (0x17 * extract<7:0>(v7022))
  t511 = (0x18 * extract<7:0>(v7022))
  t512 = (0x19 * extract<7:0>(v7022))
  t513 = (0x1a * extract<7:0>(v7022))
  t514 = (0x1b * extract<7:0>(v7022))
  t515 = (0x1c * extract<7:0>(v7022))
  t516 = (0x1d * extract<7:0>(v7022))
  t517 = (0x1e * extract<7:0>(v7022))
  t518 = (0x1f * extract<7:0>(v7022))
  t519 = (0x20 * extract<7:0>(v7022))
  t520 = (0x21 * extract<7:0>(v7022))
  t521 = (0x22 * extract<7:0>(v7022))
  t522 = (0x23 * extract<7:0>(v7022))
  t523 = (0x24 * extract<7:0>(v7022))
  t524 = (0x25 * extract<7:0>(v7022))
  t525 = (0x26 * extract<7:0>(v7022))
  t526 = (0x27 * extract<7:0>(v7022))
  t527 = (0x28 * extract<7:0>(v7022))
  t528 = (0x29 * extract<7:0>(v7022))
  t529 = (0x2a * extract<7:0>(v7022))
  t530 = (0x2b * extract<7:0>(v7022))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140116054: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429af9b3: mov rbp, rsp
    rbp = v2770;

    // 0x1429af9bd: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1429af9cc: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1429afa08: mov rdi, rcx
    rdi = v2858;

    // 0x1429afa0f: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x1429afa6a: sub rdx, rax
    rdx = v2952;

    // 0x1429afa84: add r8, rax
    r8 = v2990;

    // 0x1429afa87: add r8, rcx
    r8 = v2998;

    // 0x1429afa9f: mov rsi, r9
    rsi = v2873;

    // 0x1429afab0: mov rax, rsi
    rax = v3040;

    // 0x1429afab6: mov rdi, rax
    rdi = v3051;

    // 0x1429afab9: mov r8, rdx
    r8 = v3052;

    // 0x1429afac9: mov rax, rcx
    rax = v3060;

    // 0x1429afad8: add rax, rdi
    rax = v3056;

    // 0x1429afb10: mov rdi, rax
    rdi = v3088;

    // 0x1429afb1d: mov r11, rax
    r11 = v3088;

    // 0x1429afb51: mov r14, rax
    r14 = v3088;

    // 0x1429afbba: mov rax, rsi
    rax = v3040;

    // 0x1429afbc0: mov rdi, rax
    rdi = v3457;

    // 0x1429afbca: add rsi, rdx
    rsi = v3458;

    // 0x1429afbd7: mov rax, rcx
    rax = v3060;

    // 0x1429afbdd: mov r8, rdx
    r8 = v3481;

    // 0x1429afbe0: add rax, rdi
    rax = v3462;

    // 0x1429afc11: mov r11, rax
    r11 = v3487;

    // 0x1429afc1e: mov r13, rax
    r13 = v3487;

    // 0x1429afc50: mov rcx, rax
    rcx = v3487;

    // 0x1429afc68: mov r10, rax
    r10 = v3487;

    // 0x1429afca5: mov rdx, r8
    rdx = v3495;

    // 0x1429afcd0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2805;

    // 0x1429afd0a: mov r14, qword ptr [rbp - 0x60]
    r14 = v2673;

    // 0x1429afd0e: mov rax, qword ptr [r14 + 0x50]
    rax = v2054;

    // 0x1429afd22: btr r11, 0x3f
    r11 = v3869;

    // 0x1429afd31: mov rdi, rax
    rdi = v3990;

    // 0x1429afd34: xor rdi, rsi
    rdi = t1;

    // 0x1429afd37: imul rdi, rsi
    rdi = t2;

    // 0x1429afd3b: mov rcx, rdi
    rcx = v4033;

    // 0x1429afd3e: shr rcx, 0x3c
    rcx = t3;

    // 0x1429afd42: mov r8, rdi
    r8 = v4033;

    // 0x1429afd45: shr r8, 0x20
    r8 = t4;

    // 0x1429afd49: shr r8, cl
    r8 = t5;

    // 0x1429afd56: xor r8, rdi
    r8 = t6;

    // 0x1429afd59: imul r8, rsi
    r8 = t7;

    // 0x1429afd5d: mov r10, r8
    r10 = v4087;

    // 0x1429afd6a: mov rdi, rax
    rdi = v3990;

    // 0x1429afd6d: xor rdi, rdx
    rdi = t8;

    // 0x1429afd70: imul rdi, rdx
    rdi = t9;

    // 0x1429afd74: mov rcx, rdi
    rcx = v4104;

    // 0x1429afd77: shr rcx, 0x3c
    rcx = t10;

    // 0x1429afd7b: mov rsi, rdi
    rsi = v4104;

    // 0x1429afd7e: shr rsi, 0x20
    rsi = t11;

    // 0x1429afd82: shr rsi, cl
    rsi = t12;

    // 0x1429afd85: xor rsi, rdi
    rsi = t13;

    // 0x1429afd92: mov r8, rax
    r8 = v3990;

    // 0x1429afd95: xor r8, rdi
    r8 = t14;

    // 0x1429afd98: imul r8, rdi
    r8 = t15;

    // 0x1429afd9c: mov rcx, r8
    rcx = v4151;

    // 0x1429afd9f: shr rcx, 0x3c
    rcx = t16;

    // 0x1429afda3: mov r9, r8
    r9 = v4151;

    // 0x1429afda6: shr r9, 0x20
    r9 = t17;

    // 0x1429afdaa: shr r9, cl
    r9 = t18;

    // 0x1429afdad: imul rsi, rdx
    rsi = t19;

    // 0x1429afdb1: xor r9, r8
    r9 = t20;

    // 0x1429afdb4: imul r9, rdi
    r9 = t21;

    // 0x1429afdb8: mov rdi, r11
    rdi = v4062;

    // 0x1429afdbb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3435;

    // 0x1429afdc2: mov r15, qword ptr [rbp - 0x10]
    r15 = v2858;

    // 0x1429afdca: add rdi, rcx
    rdi = v4197;

    // 0x1429afdcd: xor r10, rsi
    r10 = t22;

    // 0x1429afde1: add rdx, r10
    rdx = t23;

    // 0x1429afde4: xor r9, rsi
    r9 = t24;

    // 0x1429afdf3: xor r8, r9
    r8 = t25;

    // 0x1429afdf6: setne cl
    rcx = t26;

    // 0x1429afe0a: mov r10, rax
    r10 = v3990;

    // 0x1429afe0d: xor r10, r9
    r10 = t27;

    // 0x1429afe10: imul r10, r9
    r10 = t28;

    // 0x1429afe14: mov rcx, r10
    rcx = v4296;

    // 0x1429afe17: shr rcx, 0x3c
    rcx = t29;

    // 0x1429afe1b: mov r11, r10
    r11 = v4296;

    // 0x1429afe1e: shr r11, 0x20
    r11 = t30;

    // 0x1429afe22: shr r11, cl
    r11 = t31;

    // 0x1429afe25: xor r11, r10
    r11 = t32;

    // 0x1429afe28: imul r11, r9
    r11 = t33;

    // 0x1429afe2c: xor r11, rsi
    r11 = t34;

    // 0x1429afe3b: xor rcx, r11
    rcx = t35;

    // 0x1429afe3e: setne bl
    rbx = t36;

    // 0x1429afe46: or rcx, r8
    rcx = t37;

    // 0x1429afe49: sete bl
    rbx = t38;

    // 0x1429afe56: xor rax, r8
    rax = t39;

    // 0x1429afe59: imul rax, r8
    rax = t40;

    // 0x1429afe5d: mov rcx, rax
    rcx = v4393;

    // 0x1429afe60: shr rcx, 0x3c
    rcx = t41;

    // 0x1429afe64: mov r9, rax
    r9 = v4393;

    // 0x1429afe67: shr r9, 0x20
    r9 = t42;

    // 0x1429afe6b: shr r9, cl
    r9 = t43;

    // 0x1429afe6e: xor r9, rax
    r9 = t44;

    // 0x1429afe71: imul r9, r8
    r9 = t45;

    // 0x1429afe75: xor r9, rsi
    r9 = t46;

    // 0x1429afe89: setne sil
    rsi = t47;

    // 0x1429afe90: sete cl
    rcx = t48;

    // 0x1429afe93: mov r10, rcx
    r10 = v4473;

    // 0x1429afe96: mov rax, r14
    rax = v3988;

    // 0x1429afe99: mov rsi, qword ptr [r14 + 0x158]
    rsi = v2059;

    // 0x1429afeaa: mov r14, rsi
    r14 = v4479;

    // 0x1429afead: xor r14, r8
    r14 = t49;

    // 0x1429afeb0: imul r14, r8
    r14 = t50;

    // 0x1429afeb4: mov rcx, r14
    rcx = v4492;

    // 0x1429afeb7: shr rcx, 0x3c
    rcx = t51;

    // 0x1429afebb: mov r9, r14
    r9 = v4492;

    // 0x1429afebe: shr r9, 0x20
    r9 = t52;

    // 0x1429afec2: shr r9, cl
    r9 = t53;

    // 0x1429afec5: mov rcx, rax
    rcx = v4477;

    // 0x1429afec8: mov rax, qword ptr [rax]
    rax = v2710;

    // 0x1429afecf: mov rax, qword ptr [rcx + 8]
    rax = v2048;

    // 0x1429afed7: mov r12, qword ptr [rcx + 0x30]
    r12 = v2050;

    // 0x1429afedb: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x1429afee2: mov r11, qword ptr [rcx + 0xc0]
    r11 = v2390;

    // 0x1429afeed: mov rcx, qword ptr [rcx + 0x100]
    rcx = v2055;

    // 0x1429aff02: mov r11, qword ptr [rbp - 0x18]
    r11 = v3006;

    // 0x1429aff0a: and r10d, ebx
    r10 = t54;

    // 0x1429aff11: xor r9, r14
    r9 = t55;

    // 0x1429aff14: imul r9, r8
    r9 = t56;

    // 0x1429aff22: mov rbx, rsi
    rbx = v4479;

    // 0x1429aff25: xor rbx, r8
    rbx = t57;

    // 0x1429aff28: imul rbx, r8
    rbx = t58;

    // 0x1429aff2c: mov rcx, rbx
    rcx = v4635;

    // 0x1429aff2f: shr rcx, 0x3c
    rcx = t59;

    // 0x1429aff33: mov rdi, rbx
    rdi = v4635;

    // 0x1429aff36: shr rdi, 0x20
    rdi = t60;

    // 0x1429aff3a: shr rdi, cl
    rdi = t61;

    // 0x1429aff3d: xor rdi, rbx
    rdi = t62;

    // 0x1429aff40: imul rdi, r8
    rdi = t63;

    // 0x1429aff44: xor r9, rdi
    r9 = t64;

    // 0x1429aff51: mov rbx, rsi
    rbx = v4479;

    // 0x1429aff54: xor rbx, r8
    rbx = t65;

    // 0x1429aff57: imul rbx, r8
    rbx = t66;

    // 0x1429aff5b: mov rcx, rbx
    rcx = v4693;

    // 0x1429aff5e: shr rcx, 0x3c
    rcx = t67;

    // 0x1429aff62: mov r14, rbx
    r14 = v4693;

    // 0x1429aff65: shr r14, 0x20
    r14 = t68;

    // 0x1429aff69: shr r14, cl
    r14 = t69;

    // 0x1429aff76: xor rcx, r9
    rcx = t70;

    // 0x1429aff80: xor r14, rbx
    r14 = t71;

    // 0x1429aff83: imul r14, r8
    r14 = t72;

    // 0x1429aff87: xor r14, rdi
    r14 = t73;

    // 0x1429aff94: xor r8, r14
    r8 = t74;

    // 0x1429aff9e: imul rdx, r10
    rdx = t75;

    // 0x1429affa2: mov r10, qword ptr [rbp - 0x38]
    r10 = v2805;

    // 0x1429affa9: mov r11, r15
    r11 = v4207;

    // 0x1429affbd: sub r9, rdx
    r9 = t76;

    // 0x1429affc4: or rcx, r8
    rcx = t77;

    // 0x1429affc7: sete bl
    rbx = t78;

    // 0x1429affd4: mov r14, rsi
    r14 = v4479;

    // 0x1429affd7: xor r14, r8
    r14 = t79;

    // 0x1429affda: imul r14, r8
    r14 = t80;

    // 0x1429affde: mov rcx, r14
    rcx = v4842;

    // 0x1429affe1: shr rcx, 0x3c
    rcx = t81;

    // 0x1429affe5: mov r15, r14
    r15 = v4842;

    // 0x1429affe8: shr r15, 0x20
    r15 = t82;

    // 0x1429affec: shr r15, cl
    r15 = t83;

    // 0x1429affef: xor r15, r14
    r15 = t84;

    // 0x1429afff2: imul r15, r8
    r15 = t85;

    // 0x1429afff6: mov rcx, r11
    rcx = v4788;

    // 0x1429afffb: xor r15, rdi
    r15 = t86;

    // 0x1429b0008: xor r8, r15
    r8 = t87;

    // 0x1429b0018: sete r8b
    r8 = t88;

    // 0x1429b0022: mov r11, r8
    r11 = v4924;

    // 0x1429b0033: xor rsi, r8
    rsi = t89;

    // 0x1429b0036: imul rsi, r8
    rsi = t90;

    // 0x1429b003a: mov rcx, rsi
    rcx = v4953;

    // 0x1429b003d: shr rcx, 0x3c
    rcx = t91;

    // 0x1429b0041: mov rbx, rsi
    rbx = v4953;

    // 0x1429b0044: shr rbx, 0x20
    rbx = t92;

    // 0x1429b0048: shr rbx, cl
    rbx = t93;

    // 0x1429b004b: xor rbx, rsi
    rbx = t94;

    // 0x1429b004e: imul rbx, r8
    rbx = t95;

    // 0x1429b0052: xor rbx, rdi
    rbx = t96;

    // 0x1429b0055: add r9, rdx
    r9 = v4780;

    // 0x1429b0058: sub rbx, r9
    rbx = t97;

    // 0x1429b0065: add r14, rbx
    r14 = t98;

    // 0x1429b0076: mov r8, rax
    r8 = v4551;

    // 0x1429b0079: xor r8, rdx
    r8 = t99;

    // 0x1429b007c: imul r8, rdx
    r8 = t100;

    // 0x1429b0080: mov rcx, r8
    rcx = v5041;

    // 0x1429b0083: shr rcx, 0x3c
    rcx = t101;

    // 0x1429b0087: mov rsi, r8
    rsi = v5041;

    // 0x1429b008a: shr rsi, 0x20
    rsi = t102;

    // 0x1429b008e: shr rsi, cl
    rsi = t103;

    // 0x1429b0091: add r14, r9
    r14 = v5000;

    // 0x1429b0094: xor rsi, r8
    rsi = t104;

    // 0x1429b0097: imul rsi, rdx
    rsi = t105;

    // 0x1429b00a5: mov r9, rax
    r9 = v4551;

    // 0x1429b00a8: xor r9, r8
    r9 = t106;

    // 0x1429b00ab: imul r9, r8
    r9 = t107;

    // 0x1429b00af: mov rcx, r9
    rcx = v5100;

    // 0x1429b00b2: shr rcx, 0x3c
    rcx = t108;

    // 0x1429b00b6: mov rdx, r9
    rdx = v5100;

    // 0x1429b00b9: shr rdx, 0x20
    rdx = t109;

    // 0x1429b00bd: shr rdx, cl
    rdx = t110;

    // 0x1429b00c0: xor rdx, r9
    rdx = t111;

    // 0x1429b00c3: imul rdx, r8
    rdx = t112;

    // 0x1429b00c7: xor rsi, rdx
    rsi = t113;

    // 0x1429b00d4: xor rcx, rsi
    rcx = t114;

    // 0x1429b00d7: mov r11, rcx
    r11 = v5149;

    // 0x1429b00eb: mov r8, rax
    r8 = v4551;

    // 0x1429b00ee: xor r8, rsi
    r8 = t115;

    // 0x1429b00f1: imul r8, rsi
    r8 = t116;

    // 0x1429b00f5: mov rcx, r8
    rcx = v5180;

    // 0x1429b00f8: shr rcx, 0x3c
    rcx = t117;

    // 0x1429b00fc: mov r9, r8
    r9 = v5180;

    // 0x1429b00ff: shr r9, 0x20
    r9 = t118;

    // 0x1429b0103: shr r9, cl
    r9 = t119;

    // 0x1429b0106: xor r9, r8
    r9 = t120;

    // 0x1429b0109: imul r9, rsi
    r9 = t121;

    // 0x1429b010d: xor r9, rdx
    r9 = t122;

    // 0x1429b011a: xor rsi, r9
    rsi = t123;

    // 0x1429b0127: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2937;

    // 0x1429b0138: sub r15, r14
    r15 = t124;

    // 0x1429b013b: add r15, 0x7c5d6
    r15 = t125;

    // 0x1429b014d: mov rcx, r11
    rcx = v5156;

    // 0x1429b0150: or rcx, rsi
    rcx = t126;

    // 0x1429b0153: sete bl
    rbx = t127;

    // 0x1429b0160: mov r8, rax
    r8 = v4551;

    // 0x1429b0163: xor r8, rsi
    r8 = t128;

    // 0x1429b0166: imul r8, rsi
    r8 = t129;

    // 0x1429b016a: mov rcx, r8
    rcx = v5315;

    // 0x1429b016d: shr rcx, 0x3c
    rcx = t130;

    // 0x1429b0171: mov r9, r8
    r9 = v5315;

    // 0x1429b0174: shr r9, 0x20
    r9 = t131;

    // 0x1429b0178: shr r9, cl
    r9 = t132;

    // 0x1429b017b: and bl, dil
    rbx = t133;

    // 0x1429b017e: xor r9, r8
    r9 = t134;

    // 0x1429b0181: imul r9, rsi
    r9 = t135;

    // 0x1429b0185: xor r9, rdx
    r9 = t136;

    // 0x1429b0194: xor rsi, r9
    rsi = t137;

    // 0x1429b019e: sete cl
    rcx = t138;

    // 0x1429b01a1: mov r8, rcx
    r8 = v5396;

    // 0x1429b01ae: xor rax, rsi
    rax = t139;

    // 0x1429b01b1: imul rax, rsi
    rax = t140;

    // 0x1429b01b5: mov rcx, rax
    rcx = v5409;

    // 0x1429b01b8: shr rcx, 0x3c
    rcx = t141;

    // 0x1429b01bc: mov r11, rax
    r11 = v5409;

    // 0x1429b01bf: shr r11, 0x20
    r11 = t142;

    // 0x1429b01c3: shr r11, cl
    r11 = t143;

    // 0x1429b01d0: xor r11, rax
    r11 = t144;

    // 0x1429b01d3: imul r11, rsi
    r11 = t145;

    // 0x1429b01d7: xor r11, rdx
    r11 = t146;

    // 0x1429b01da: mov rax, r11
    rax = v5469;

    // 0x1429b01dd: sub rax, r14
    rax = t147;

    // 0x1429b01e0: sub rax, r15
    rax = v5478;

    // 0x1429b01ed: add rdi, rax
    rdi = t148;

    // 0x1429b0201: mov rsi, r10
    rsi = v4784;

    // 0x1429b0215: mov r9, r12
    r9 = v4549;

    // 0x1429b0218: xor r9, r8
    r9 = t149;

    // 0x1429b021b: imul r9, r8
    r9 = t150;

    // 0x1429b021f: mov rcx, r9
    rcx = v5540;

    // 0x1429b0222: shr rcx, 0x3c
    rcx = t151;

    // 0x1429b0226: mov rax, r9
    rax = v5540;

    // 0x1429b0229: shr rax, 0x20
    rax = t152;

    // 0x1429b022d: shr rax, cl
    rax = t153;

    // 0x1429b0230: xor rax, r9
    rax = t154;

    // 0x1429b023d: mov r9, r12
    r9 = v4549;

    // 0x1429b0240: xor r9, rbx
    r9 = t155;

    // 0x1429b0243: imul r9, rbx
    r9 = t156;

    // 0x1429b0247: mov rcx, r9
    rcx = v5587;

    // 0x1429b024a: shr rcx, 0x3c
    rcx = t157;

    // 0x1429b024e: mov rdx, r9
    rdx = v5587;

    // 0x1429b0251: shr rdx, 0x20
    rdx = t158;

    // 0x1429b0255: shr rdx, cl
    rdx = t159;

    // 0x1429b0258: imul rax, r8
    rax = t160;

    // 0x1429b025c: xor rdx, r9
    rdx = t161;

    // 0x1429b025f: imul rdx, rbx
    rdx = t162;

    // 0x1429b0263: xor rax, rdx
    rax = t163;

    // 0x1429b0270: mov r9, r12
    r9 = v4549;

    // 0x1429b0273: xor r9, r8
    r9 = t164;

    // 0x1429b0276: imul r9, r8
    r9 = t165;

    // 0x1429b027a: mov rcx, r9
    rcx = v5649;

    // 0x1429b027d: shr rcx, 0x3c
    rcx = t166;

    // 0x1429b0281: mov rbx, r9
    rbx = v5649;

    // 0x1429b0284: shr rbx, 0x20
    rbx = t167;

    // 0x1429b0288: shr rbx, cl
    rbx = t168;

    // 0x1429b0295: xor rcx, rax
    rcx = t169;

    // 0x1429b0298: xor rbx, r9
    rbx = t170;

    // 0x1429b029b: imul rbx, r8
    rbx = t171;

    // 0x1429b029f: xor rbx, rdx
    rbx = t172;

    // 0x1429b02ac: xor r8, rbx
    r8 = t173;

    // 0x1429b02af: or r8, rcx
    r8 = t174;

    // 0x1429b02bc: mov r9, r12
    r9 = v4549;

    // 0x1429b02bf: mov r10, r12
    r10 = v4549;

    // 0x1429b02c9: xor r9, rax
    r9 = t175;

    // 0x1429b02cc: imul r9, rax
    r9 = t176;

    // 0x1429b02d0: mov rcx, r9
    rcx = v5745;

    // 0x1429b02d3: shr rcx, 0x3c
    rcx = t177;

    // 0x1429b02d7: mov rbx, r9
    rbx = v5745;

    // 0x1429b02da: shr rbx, 0x20
    rbx = t178;

    // 0x1429b02de: shr rbx, cl
    rbx = t179;

    // 0x1429b02e1: xor rbx, r9
    rbx = t180;

    // 0x1429b02e4: imul rbx, rax
    rbx = t181;

    // 0x1429b02e8: xor rbx, rdx
    rbx = t182;

    // 0x1429b02f5: xor rcx, rbx
    rcx = t183;

    // 0x1429b02fb: mov r12, rsi
    r12 = v5517;

    // 0x1429b0305: add rbx, r14
    rbx = v5070;

    // 0x1429b0312: sub rax, rbx
    rax = t184;

    // 0x1429b0324: or rcx, r8
    rcx = t185;

    // 0x1429b0327: sete r9b
    r9 = t186;

    // 0x1429b0335: mov r8, r10
    r8 = v5725;

    // 0x1429b0338: xor r8, rsi
    r8 = t187;

    // 0x1429b033b: imul r8, rsi
    r8 = t188;

    // 0x1429b033f: mov rcx, r8
    rcx = v5876;

    // 0x1429b0342: shr rcx, 0x3c
    rcx = t189;

    // 0x1429b0346: mov r10, r8
    r10 = v5876;

    // 0x1429b0349: shr r10, 0x20
    r10 = t190;

    // 0x1429b034d: shr r10, cl
    r10 = t191;

    // 0x1429b0353: xor r10, r8
    r10 = t192;

    // 0x1429b0356: imul r10, rsi
    r10 = t193;

    // 0x1429b035a: xor r10, rdx
    r10 = t194;

    // 0x1429b035d: mov rcx, r10
    rcx = v5923;

    // 0x1429b0360: sub rcx, r14
    rcx = t195;

    // 0x1429b0363: sub rcx, r15
    rcx = v5932;

    // 0x1429b0366: sub rcx, rdi
    rcx = v5940;

    // 0x1429b0369: sub rcx, rax
    rcx = v5948;

    // 0x1429b0376: add rdx, rcx
    rdx = t196;

    // 0x1429b0379: add rbx, qword ptr [rbp - 0x78]
    rbx = t197;

    // 0x1429b037d: add rbx, rax
    rbx = v5974;

    // 0x1429b038a: add rax, rbx
    rax = t198;

    // 0x1429b0398: add rax, rdx
    rax = v5992;

    // 0x1429b03a2: mov r15, qword ptr [rbp - 0x10]
    r15 = v4924;

    // 0x1429b03a6: or r15, qword ptr [rbp - 0x28]
    r15 = v4790;

    // 0x1429b03aa: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4536;

    // 0x1429b03ae: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4566;

    // 0x1429b03b2: sub rdi, rbx
    rdi = t199;

    // 0x1429b03b5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4595;

    // 0x1429b03b9: imul rdx, rdi
    rdx = t200;

    // 0x1429b03df: sub rsi, rbx
    rsi = t201;

    // 0x1429b03e2: sub rsi, rdx
    rsi = t202;

    // 0x1429b03e5: sub rdi, rdx
    rdi = t203;

    // 0x1429b03e8: add rdx, rbx
    rdx = t204;

    // 0x1429b03ef: add rdx, rsi
    rdx = v6123;

    // 0x1429b03f2: sub rdi, rsi
    rdi = v6115;

    // 0x1429b03f5: or r13, qword ptr [rbp - 0x48]
    r13 = v5832;

    // 0x1429b03f9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5276;

    // 0x1429b03fd: or rsi, qword ptr [rbp - 0x20]
    rsi = v5440;

    // 0x1429b0401: mov rbx, r13
    rbx = v6151;

    // 0x1429b0408: or rbx, rsi
    rbx = v6160;

    // 0x1429b040b: mov r9, rsi
    r9 = v6160;

    // 0x1429b0416: add rdi, rdx
    rdi = v6135;

    // 0x1429b0419: mov rax, qword ptr [rbp - 0xa0]
    rax = v5378;

    // 0x1429b0420: or rax, qword ptr [rbp - 0xa8]
    rax = t205;

    // 0x1429b0427: mov dl, byte ptr [rbp - 1]
    rdx = t206;

    // 0x1429b042a: mov r8b, byte ptr [rbp - 2]
    r8 = t207;

    // 0x1429b042e: or dl, r8b
    rdx = t208;

    // 0x1429b0431: or rax, qword ptr [rbp - 0xb0]
    rax = t209;

    // 0x1429b0438: setne sil
    rsi = t210;

    // 0x1429b043c: mov eax, dword ptr [rbp - 0x3c]
    rax = t211;

    // 0x1429b043f: or eax, dword ptr [rbp - 0x40]
    rax = t212;

    // 0x1429b0442: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4272;

    // 0x1429b0449: or r14d, eax
    r14 = t213;

    // 0x1429b044c: or sil, r8b
    rsi = t214;

    // 0x1429b044f: and sil, dl
    rsi = t215;

    // 0x1429b0456: or r14d, r15d
    r14 = t213;

    // 0x1429b0459: movzx edx, sil
    rdx = t216;

    // 0x1429b045d: and r14d, edx
    r14 = t217;

    // 0x1429b0460: or r14, r13
    r14 = v6299;

    // 0x1429b046d: imul rdx, r14
    rdx = t218;

    // 0x1429b047b: add r13, rdx
    r13 = t219;

    // 0x1429b047e: imul r13, qword ptr [rbp - 0x88]
    r13 = t220;

    // 0x1429b0490: imul rdx, r14
    rdx = t221;

    // 0x1429b049e: add r12, rdx
    r12 = t222;

    // 0x1429b04a1: imul r12, qword ptr [rbp - 0xf0]
    r12 = t223;

    // 0x1429b04b3: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2873;

    // 0x1429b04be: mov r14, qword ptr [rbp - 0x68]
    r14 = v3435;

    // 0x1429b04c5: mov rdx, rsi
    rdx = v6363;

    // 0x1429b04c8: imul rdx, qword ptr [rbp - 0x18]
    rdx = t224;

    // 0x1429b04cd: add r14, rdx
    r14 = t225;

    // 0x1429b04d0: mov rax, qword ptr [rbp - 0xd8]
    rax = v4062;

    // 0x1429b04d7: sub rax, r14
    rax = t226;

    // 0x1429b04de: add rdx, rax
    rdx = v6373;

    // 0x1429b04e1: sub rsi, rdx
    rsi = t227;

    // 0x1429b04e4: sub r8, r14
    r8 = t228;

    // 0x1429b04e7: lea rdx, [r14 + rax]
    rdx = v6377;

    // 0x1429b04eb: sub r8, rax
    r8 = v6415;

    // 0x1429b04f2: add rdx, rsi
    rdx = v6423;

    // 0x1429b04f5: sub r8, rsi
    r8 = v6425;

    // 0x1429b04f8: mov r9, qword ptr [rbp - 0x80]
    r9 = v6151;

    // 0x1429b0500: add r8, rdx
    r8 = v6437;

    // 0x1429b0503: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4566;

    // 0x1429b0507: sub rdx, rcx
    rdx = t229;

    // 0x1429b0514: add rax, rdx
    rax = t230;

    // 0x1429b0517: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4900;

    // 0x1429b051e: or rcx, qword ptr [rbp - 0xc0]
    rcx = t231;

    // 0x1429b0529: mov r14b, byte ptr [rbp - 1]
    r14 = t232;

    // 0x1429b052d: or r14b, sil
    r14 = t233;

    // 0x1429b0530: or rcx, qword ptr [rbp - 0xc8]
    rcx = t234;

    // 0x1429b0537: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x1429b053b: mov r15, qword ptr [rbp - 0x90]
    r15 = v6015;

    // 0x1429b055b: mov r12, rcx
    r12 = v6514;

    // 0x1429b055e: setne dl
    rdx = t235;

    // 0x1429b0561: or dl, sil
    rdx = t236;

    // 0x1429b0564: and dl, r14b
    rdx = t237;

    // 0x1429b0567: movzx edx, dl
    rdx = t238;

    // 0x1429b056a: or rdx, rbx
    rdx = v6593;

    // 0x1429b056d: imul rdx, rax
    rdx = t239;

    // 0x1429b0571: add rdx, qword ptr [rbp - 0x30]
    rdx = t240;

    // 0x1429b059b: mov r14, r9
    r14 = v6453;

    // 0x1429b05a8: add rax, rdx
    rax = v6650;

    // 0x1429b05bc: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4221;

    // 0x1429b05c3: sub rax, rcx
    rax = t241;

    // 0x1429b05cb: add rax, rcx
    rax = v6673;

    // 0x1429b05ce: sub r11, rax
    r11 = t242;

    // 0x1429b05db: add rdi, r11
    rdi = t243;

    // 0x1429b05ed: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4595;

    // 0x1429b05f1: mov rsi, rcx
    rsi = v6719;

    // 0x1429b05f4: imul rsi, r9
    rsi = t244;

    // 0x1429b05f8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4553;

    // 0x1429b05fc: add rsi, rdx
    rsi = t245;

    // 0x1429b05ff: sub rdx, rax
    rdx = t246;

    // 0x1429b0602: mov r8, rdx
    r8 = v6737;

    // 0x1429b0605: sub r8, rdi
    r8 = v6745;

    // 0x1429b0612: add r11, r8
    r11 = t247;

    // 0x1429b061a: add rdx, r10
    rdx = t248;

    // 0x1429b061d: sub rdx, rdi
    rdx = v6769;

    // 0x1429b0620: sub rdx, r11
    rdx = v6777;

    // 0x1429b062d: add r8, rdx
    r8 = t249;

    // 0x1429b0638: add rax, qword ptr [rbp - 0x78]
    rax = t250;

    // 0x1429b063c: add rax, rdi
    rax = v6807;

    // 0x1429b063f: add rax, r11
    rax = v6815;

    // 0x1429b064c: add rdx, rax
    rdx = t251;

    // 0x1429b064f: add rdx, r8
    rdx = v6833;

    // 0x1429b0664: imul rcx, rax
    rcx = t252;

    // 0x1429b0672: add rax, rcx
    rax = t253;

    // 0x1429b067a: sub rcx, rax
    rcx = v6862;

    // 0x1429b067d: add r9, rcx
    r9 = t254;

    // 0x1429b0685: sub rcx, r9
    rcx = v6880;

    // 0x1429b0692: add rdx, rcx
    rdx = t255;

    // 0x1429b0699: add rsi, rax
    rsi = v6729;

    // 0x1429b069c: add rsi, r9
    rsi = v6922;

    // 0x1429b069f: add rsi, rdx
    rsi = v6930;

    // 0x1429b06ac: add rax, rsi
    rax = t256;

    // 0x1429b06af: add rax, r15
    rax = t257;

    // 0x1429b06b9: pop rbp
    rbp = v2057;

    // 0x14041d1d8: mov rsp, r12
    rsp = v6573;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6204;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6329;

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
    rax = v6459;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6606;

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
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041d1e8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t258;
    *(uint8_t*)0x7fff001fee4e = t259;
    *(uint8_t*)0x7fff001fee4d = t260;
    *(uint8_t*)0x7fff001fee4c = t261;
    *(uint8_t*)0x7fff001fee4b = t262;
    *(uint8_t*)0x7fff001fee4a = t263;
    *(uint8_t*)0x7fff001fee49 = t264;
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
    *(uint8_t*)0x7fff001fee77 = t265;
    *(uint8_t*)0x7fff001fee76 = t266;
    *(uint8_t*)0x7fff001fee75 = t267;
    *(uint8_t*)0x7fff001fee74 = t268;
    *(uint8_t*)0x7fff001fee73 = t269;
    *(uint8_t*)0x7fff001fee72 = t270;
    *(uint8_t*)0x7fff001fee71 = t271;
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
    *(uint8_t*)0x7fff001fee97 = t272;
    *(uint8_t*)0x7fff001fee96 = t273;
    *(uint8_t*)0x7fff001fee95 = t274;
    *(uint8_t*)0x7fff001fee94 = t275;
    *(uint8_t*)0x7fff001fee93 = t276;
    *(uint8_t*)0x7fff001fee92 = t277;
    *(uint8_t*)0x7fff001fee91 = t278;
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
    *(uint8_t*)0x7fff001feecf = t279;
    *(uint8_t*)0x7fff001feece = t280;
    *(uint8_t*)0x7fff001feecd = t281;
    *(uint8_t*)0x7fff001feecc = t282;
    *(uint8_t*)0x7fff001feecb = t283;
    *(uint8_t*)0x7fff001feeca = t284;
    *(uint8_t*)0x7fff001feec9 = t285;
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
    *(uint8_t*)0x7fff001fee27 = t286;
    *(uint8_t*)0x7fff001fee26 = t287;
    *(uint8_t*)0x7fff001fee25 = t288;
    *(uint8_t*)0x7fff001fee24 = t289;
    *(uint8_t*)0x7fff001fee23 = t290;
    *(uint8_t*)0x7fff001fee22 = t291;
    *(uint8_t*)0x7fff001fee21 = t292;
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
    *(uint8_t*)0x7fff001fef2f = t293;
    *(uint8_t*)0x7fff001fef2e = t294;
    *(uint8_t*)0x7fff001fef2d = t295;
    *(uint8_t*)0x7fff001fef2c = t296;
    *(uint8_t*)0x7fff001fef2b = t297;
    *(uint8_t*)0x7fff001fef2a = t298;
    *(uint8_t*)0x7fff001fef29 = t299;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t300;
    *(uint8_t*)0x7fff001fef3e = t301;
    *(uint8_t*)0x7fff001fef3d = t302;
    *(uint8_t*)0x7fff001fef3c = t303;
    *(uint8_t*)0x7fff001fef3b = t304;
    *(uint8_t*)0x7fff001fef3a = t305;
    *(uint8_t*)0x7fff001fef39 = t306;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t307;
    *(uint8_t*)0x7fff001fef46 = t308;
    *(uint8_t*)0x7fff001fef45 = t309;
    *(uint8_t*)0x7fff001fef44 = t310;
    *(uint8_t*)0x7fff001fef43 = t311;
    *(uint8_t*)0x7fff001fef42 = t312;
    *(uint8_t*)0x7fff001fef41 = t313;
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
    *(uint8_t*)0x7fff001fef67 = t314;
    *(uint8_t*)0x7fff001fef66 = t315;
    *(uint8_t*)0x7fff001fef65 = t316;
    *(uint8_t*)0x7fff001fef64 = t317;
    *(uint8_t*)0x7fff001fef63 = t318;
    *(uint8_t*)0x7fff001fef62 = t319;
    *(uint8_t*)0x7fff001fef61 = t320;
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
    *(uint8_t*)0x7fff001fef97 = t321;
    *(uint8_t*)0x7fff001fef96 = t322;
    *(uint8_t*)0x7fff001fef95 = t323;
    *(uint8_t*)0x7fff001fef94 = t324;
    *(uint8_t*)0x7fff001fef93 = t325;
    *(uint8_t*)0x7fff001fef92 = t326;
    *(uint8_t*)0x7fff001fef91 = t327;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t328;
    *(uint8_t*)0x7fff001fef9e = t329;
    *(uint8_t*)0x7fff001fef9d = t330;
    *(uint8_t*)0x7fff001fef9c = t331;
    *(uint8_t*)0x7fff001fef9b = t332;
    *(uint8_t*)0x7fff001fef9a = t333;
    *(uint8_t*)0x7fff001fef99 = t334;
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
    *(uint8_t*)0x7fff001fefb7 = t335;
    *(uint8_t*)0x7fff001fefb6 = t336;
    *(uint8_t*)0x7fff001fefb5 = t337;
    *(uint8_t*)0x7fff001fefb4 = t338;
    *(uint8_t*)0x7fff001fefb3 = t339;
    *(uint8_t*)0x7fff001fefb2 = t340;
    *(uint8_t*)0x7fff001fefb1 = t341;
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

    // 0x1403b4d4f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140116065: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140116076: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429af9b2: push rbp
    *(uint8_t*)0x7fff001fee37 = t314;
    *(uint8_t*)0x7fff001fee36 = t315;
    *(uint8_t*)0x7fff001fee35 = t316;
    *(uint8_t*)0x7fff001fee34 = t317;
    *(uint8_t*)0x7fff001fee33 = t318;
    *(uint8_t*)0x7fff001fee32 = t319;
    *(uint8_t*)0x7fff001fee31 = t320;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429af9c5: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1429af9d4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x58;
    *(uint8_t*)0x7fff001fedfe = 0xc2;
    *(uint8_t*)0x7fff001fedfd = 0x8b;
    *(uint8_t*)0x7fff001fedfc = 0x51;
    *(uint8_t*)0x7fff001fedfb = 0xdd;
    *(uint8_t*)0x7fff001fedfa = 0xf6;
    *(uint8_t*)0x7fff001fedf9 = 0x93;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1429af9ef: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd6124c7de9ade9ef;

    // 0x1429af9f2: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1429afa02: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd6124c7de9ade9f0;

    // 0x1429afa0b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2858;

    // 0x1429afa42: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbbd61d66900fb859;

    // 0x1429afa45: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1429afa55: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xbbd61d66900fb85a;

    // 0x1429afa5c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x1429afa8a: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3006;

    // 0x1429afa98: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2873;

    // 0x1429afaf2: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x1429afb2e: cmp r14d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429afb35: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x1627a36c;

    // 0x1429afb69: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429afb75: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429afb89: cmp edi, r8d
    *(bytes<0>*)<sym> = 0xad04684;

    // 0x1429afbac: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x51;
    *(uint8_t*)0x7fff001fedce = 0x5a;
    *(uint8_t*)0x7fff001fedcd = 0x8;
    *(uint8_t*)0x7fff001fedcc = 0xd0;
    *(uint8_t*)0x7fff001fedcb = 0x96;
    *(uint8_t*)0x7fff001fedca = 0x27;
    *(uint8_t*)0x7fff001fedc9 = 0xa3;
    *(uint64_t*)0x7fff001fedc8 = v3435;

    // 0x1429afc2f: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429afc35: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x1f717f;

    // 0x1429afc7b: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429afc89: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429afc9c: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x19fa8e;

    // 0x1429afcd8: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xde;

    // 0x1429afce8: cmp r14d, edi
    *(bytes<0>*)<sym> = 0xffe072a4;

    // 0x1429afcfc: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429afd08: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429afd4f: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0x35;
    *(uint8_t*)0x7fff001fed5d = 0x73;
    *(uint8_t*)0x7fff001fed5c = 0x3f;
    *(uint8_t*)0x7fff001fed5b = 0x51;
    *(uint8_t*)0x7fff001fed5a = 0xdf;
    *(uint8_t*)0x7fff001fed59 = 0x71;
    *(uint64_t*)0x7fff001fed58 = v4062;

    // 0x1429afdd0: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t342;
    *(uint8_t*)0x7fff001fed56 = t343;
    *(uint8_t*)0x7fff001fed55 = t344;
    *(uint8_t*)0x7fff001fed54 = t345;
    *(uint8_t*)0x7fff001fed53 = t346;
    *(uint8_t*)0x7fff001fed52 = t347;
    *(uint8_t*)0x7fff001fed51 = t348;
    *(uint64_t*)0x7fff001fed50 = v4221;

    // 0x1429afdf9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4272;

    // 0x1429afe41: mov dword ptr [rbp - 0x40], ebx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint8_t*)0x7fff001fedf0 = t349;
    *(uint32_t*)0x7fff001fedf0 = t350;

    // 0x1429afe86: cmp r9, rax
    *(bytes<0>*)<sym> = t351;

    // 0x1429afe8d: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t352;
    *(uint32_t*)0x7fff001fedf4 = t353;

    // 0x1429afecb: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0xe;
    *(uint8_t*)0x7fff001fedbe = 0x12;
    *(uint8_t*)0x7fff001fedbd = 0xcd;
    *(uint8_t*)0x7fff001fedbc = 0x33;
    *(uint8_t*)0x7fff001fedbb = 0xb;
    *(uint8_t*)0x7fff001fedba = 0x40;
    *(uint8_t*)0x7fff001fedb9 = 0xc0;
    *(uint64_t*)0x7fff001fedb8 = v4523;

    // 0x1429afed3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t354;
    *(uint8_t*)0x7fff001fee06 = t355;
    *(uint8_t*)0x7fff001fee05 = t356;
    *(uint8_t*)0x7fff001fee04 = t357;
    *(uint8_t*)0x7fff001fee03 = t358;
    *(uint8_t*)0x7fff001fee02 = t359;
    *(uint8_t*)0x7fff001fee01 = t360;
    *(uint64_t*)0x7fff001fee00 = v4536;

    // 0x1429afee9: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v4553;

    // 0x1429afef4: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t361;
    *(uint8_t*)0x7fff001fedde = t362;
    *(uint8_t*)0x7fff001feddd = t363;
    *(uint8_t*)0x7fff001feddc = t364;
    *(uint8_t*)0x7fff001feddb = t365;
    *(uint8_t*)0x7fff001fedda = t366;
    *(uint8_t*)0x7fff001fedd9 = t367;
    *(uint64_t*)0x7fff001fedd8 = v4566;

    // 0x1429aff06: mov qword ptr [rcx + r11], rdi
    *(uint8_t*)0x7fff001ff00f = 0x51;
    *(uint8_t*)0x7fff001ff00e = 0x5a;
    *(uint8_t*)0x7fff001ff00d = 0x8;
    *(uint8_t*)0x7fff001ff00c = 0xd0;
    *(uint8_t*)0x7fff001ff00b = 0x96;
    *(uint8_t*)0x7fff001ff00a = 0x27;
    *(uint8_t*)0x7fff001ff009 = 0xa3;
    *(uint64_t*)0x7fff001ff008 = v4213;

    // 0x1429aff0a: and r10d, ebx
    *(bytes<0>*)<sym> = t368;

    // 0x1429aff0d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t369;
    *(uint8_t*)0x7fff001fee1e = t370;
    *(uint8_t*)0x7fff001fee1d = t371;
    *(uint8_t*)0x7fff001fee1c = t372;
    *(uint8_t*)0x7fff001fee1b = t373;
    *(uint8_t*)0x7fff001fee1a = t374;
    *(uint8_t*)0x7fff001fee19 = t375;
    *(uint64_t*)0x7fff001fee18 = v4595;

    // 0x1429aff79: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t376;
    *(uint8_t*)0x7fff001fed6e = t377;
    *(uint8_t*)0x7fff001fed6d = t378;
    *(uint8_t*)0x7fff001fed6c = t379;
    *(uint8_t*)0x7fff001fed6b = t380;
    *(uint8_t*)0x7fff001fed6a = t381;
    *(uint8_t*)0x7fff001fed69 = t382;
    *(uint64_t*)0x7fff001fed68 = v4724;

    // 0x1429aff97: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t383;
    *(uint8_t*)0x7fff001fed76 = t384;
    *(uint8_t*)0x7fff001fed75 = t385;
    *(uint8_t*)0x7fff001fed74 = t386;
    *(uint8_t*)0x7fff001fed73 = t387;
    *(uint8_t*)0x7fff001fed72 = t388;
    *(uint8_t*)0x7fff001fed71 = t389;
    *(uint64_t*)0x7fff001fed70 = v4762;

    // 0x1429affaf: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4790;

    // 0x1429b000b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t390;
    *(uint8_t*)0x7fff001fed7e = t391;
    *(uint8_t*)0x7fff001fed7d = t392;
    *(uint8_t*)0x7fff001fed7c = t393;
    *(uint8_t*)0x7fff001fed7b = t394;
    *(uint8_t*)0x7fff001fed7a = t395;
    *(uint8_t*)0x7fff001fed79 = t396;
    *(uint64_t*)0x7fff001fed78 = v4900;

    // 0x1429b0025: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v4924;

    // 0x1429b00da: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t397;
    *(uint8_t*)0x7fff001fed86 = t398;
    *(uint8_t*)0x7fff001fed85 = t399;
    *(uint8_t*)0x7fff001fed84 = t400;
    *(uint8_t*)0x7fff001fed83 = t401;
    *(uint8_t*)0x7fff001fed82 = t402;
    *(uint8_t*)0x7fff001fed81 = t403;
    *(uint64_t*)0x7fff001fed80 = v5149;

    // 0x1429b011d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t404;
    *(uint8_t*)0x7fff001fed8e = t405;
    *(uint8_t*)0x7fff001fed8d = t406;
    *(uint8_t*)0x7fff001fed8c = t407;
    *(uint8_t*)0x7fff001fed8b = t408;
    *(uint8_t*)0x7fff001fed8a = t409;
    *(uint8_t*)0x7fff001fed89 = t410;
    *(uint64_t*)0x7fff001fed88 = v5229;

    // 0x1429b0145: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5276;

    // 0x1429b0197: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t411;
    *(uint8_t*)0x7fff001fed96 = t412;
    *(uint8_t*)0x7fff001fed95 = t413;
    *(uint8_t*)0x7fff001fed94 = t414;
    *(uint8_t*)0x7fff001fed93 = t415;
    *(uint8_t*)0x7fff001fed92 = t416;
    *(uint8_t*)0x7fff001fed91 = t417;
    *(uint64_t*)0x7fff001fed90 = v5378;

    // 0x1429b01cc: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5440;

    // 0x1429b0204: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9ad806432d9b3392;

    // 0x1429b02c2: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t418;
    *(uint8_t*)0x7fff001fedae = t419;
    *(uint8_t*)0x7fff001fedad = t420;
    *(uint8_t*)0x7fff001fedac = t421;
    *(uint8_t*)0x7fff001fedab = t422;
    *(uint8_t*)0x7fff001fedaa = t423;
    *(uint8_t*)0x7fff001feda9 = t424;
    *(uint64_t*)0x7fff001feda8 = v4549;

    // 0x1429b0319: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5832;

    // 0x1429b038d: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5905;

    // 0x1429b039b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t425;
    *(uint8_t*)0x7fff001feda6 = t426;
    *(uint8_t*)0x7fff001feda5 = t427;
    *(uint8_t*)0x7fff001feda4 = t428;
    *(uint8_t*)0x7fff001feda3 = t429;
    *(uint8_t*)0x7fff001feda2 = t430;
    *(uint8_t*)0x7fff001feda1 = t431;
    *(uint64_t*)0x7fff001feda0 = v6015;

    // 0x1429b03db: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0xb3;
    *(uint8_t*)0x7fff001fee06 = 0x80;
    *(uint8_t*)0x7fff001fee05 = 0x91;
    *(uint8_t*)0x7fff001fee04 = 0x70;
    *(uint8_t*)0x7fff001fee03 = 0xc4;
    *(uint8_t*)0x7fff001fee02 = 0x2c;
    *(uint8_t*)0x7fff001fee01 = 0x61;
    *(uint64_t*)0x7fff001fee00 = v6080;

    // 0x1429b0404: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6151;

    // 0x1429b040e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6160;

    // 0x1429b043c: mov eax, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t353;

    // 0x1429b043f: or eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t432;

    // 0x1429b0449: or r14d, eax
    *(bytes<0>*)<sym> = t433;

    // 0x1429b0452: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6036;

    // 0x1429b0459: movzx edx, sil
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x1429b045d: and r14d, edx
    *(bytes<0>*)<sym> = t436;

    // 0x1429b0542: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = t437;
    *(uint8_t*)0x7fff001fee46 = t438;
    *(uint8_t*)0x7fff001fee45 = t439;
    *(uint8_t*)0x7fff001fee44 = t440;
    *(uint8_t*)0x7fff001fee43 = t441;
    *(uint8_t*)0x7fff001fee42 = t442;
    *(uint8_t*)0x7fff001fee41 = t443;
    *(uint64_t*)0x7fff001fee40 = v6516;

    // 0x1429b0545: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t444;
    *(uint8_t*)0x7fff001fee4e = t445;
    *(uint8_t*)0x7fff001fee4d = t446;
    *(uint8_t*)0x7fff001fee4c = t447;
    *(uint8_t*)0x7fff001fee4b = t448;
    *(uint8_t*)0x7fff001fee4a = t449;
    *(uint8_t*)0x7fff001fee49 = t450;
    *(uint64_t*)0x7fff001fee48 = v6204;

    // 0x1429b0549: mov qword ptr [rcx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t451;
    *(uint8_t*)0x7fff001fee76 = t452;
    *(uint8_t*)0x7fff001fee75 = t453;
    *(uint8_t*)0x7fff001fee74 = t454;
    *(uint8_t*)0x7fff001fee73 = t455;
    *(uint8_t*)0x7fff001fee72 = t456;
    *(uint8_t*)0x7fff001fee71 = t457;
    *(uint64_t*)0x7fff001fee70 = v6329;

    // 0x1429b054d: mov qword ptr [rcx + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = t458;
    *(uint8_t*)0x7fff001feeee = t459;
    *(uint8_t*)0x7fff001feeed = t460;
    *(uint8_t*)0x7fff001feeec = t461;
    *(uint8_t*)0x7fff001feeeb = t462;
    *(uint8_t*)0x7fff001feeea = t463;
    *(uint8_t*)0x7fff001feee9 = t464;
    *(uint64_t*)0x7fff001feee8 = v6349;

    // 0x1429b0554: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t465;
    *(uint8_t*)0x7fff001fef36 = t466;
    *(uint8_t*)0x7fff001fef35 = t467;
    *(uint8_t*)0x7fff001fef34 = t468;
    *(uint8_t*)0x7fff001fef33 = t469;
    *(uint8_t*)0x7fff001fef32 = t470;
    *(uint8_t*)0x7fff001fef31 = t471;
    *(uint64_t*)0x7fff001fef30 = v6459;

    // 0x1429b0567: movzx edx, dl
    *(bytes<0>*)<sym> = t472;
    *(bytes<0>*)<sym> = t473;

    // 0x1429b0575: mov qword ptr [rcx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t474;
    *(uint8_t*)0x7fff001fef46 = t475;
    *(uint8_t*)0x7fff001fef45 = t476;
    *(uint8_t*)0x7fff001fef44 = t477;
    *(uint8_t*)0x7fff001fef43 = t478;
    *(uint8_t*)0x7fff001fef42 = t479;
    *(uint8_t*)0x7fff001fef41 = t480;
    *(uint64_t*)0x7fff001fef40 = v6606;

    // 0x1429b05ab: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x66;
    *(uint8_t*)0x7fff001fefde = 0xf9;
    *(uint8_t*)0x7fff001fefdd = 0x16;
    *(uint8_t*)0x7fff001fefdc = 0x3c;
    *(uint8_t*)0x7fff001fefdb = 0xad;
    *(uint8_t*)0x7fff001fefda = 0x56;
    *(uint8_t*)0x7fff001fefd9 = 0x88;
    *(uint64_t*)0x7fff001fefd8 = v6652;

    // 0x1429b0652: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t481;
    *(uint8_t*)0x7fff001fefe6 = t482;
    *(uint8_t*)0x7fff001fefe5 = t483;
    *(uint8_t*)0x7fff001fefe4 = t484;
    *(uint8_t*)0x7fff001fefe3 = t485;
    *(uint8_t*)0x7fff001fefe2 = t486;
    *(uint8_t*)0x7fff001fefe1 = t487;
    *(uint64_t*)0x7fff001fefe0 = v6841;

    // 0x14041d1db: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14041d1e0;

    // 0x14041d1e8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x14041d1ec;

    // 0x515a08d09627a36c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t488;
    *(uint8_t*)0x515a08d09627a36c = t488;

    // 0x515a08d09627a36e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t489;
    *(uint8_t*)0x515a08d09627a36c = t489;

    // 0x515a08d09627a370: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t490;
    *(uint8_t*)0x515a08d09627a36c = t490;

    // 0x515a08d09627a372: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t491;
    *(uint8_t*)0x515a08d09627a36c = t491;

    // 0x515a08d09627a374: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t492;
    *(uint8_t*)0x515a08d09627a36c = t492;

    // 0x515a08d09627a376: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t493;
    *(uint8_t*)0x515a08d09627a36c = t493;

    // 0x515a08d09627a378: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t494;
    *(uint8_t*)0x515a08d09627a36c = t494;

    // 0x515a08d09627a37a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t495;
    *(uint8_t*)0x515a08d09627a36c = t495;

    // 0x515a08d09627a37c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t496;
    *(uint8_t*)0x515a08d09627a36c = t496;

    // 0x515a08d09627a37e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t497;
    *(uint8_t*)0x515a08d09627a36c = t497;

    // 0x515a08d09627a380: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t498;
    *(uint8_t*)0x515a08d09627a36c = t498;

    // 0x515a08d09627a382: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t499;
    *(uint8_t*)0x515a08d09627a36c = t499;

    // 0x515a08d09627a384: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t500;
    *(uint8_t*)0x515a08d09627a36c = t500;

    // 0x515a08d09627a386: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t501;
    *(uint8_t*)0x515a08d09627a36c = t501;

    // 0x515a08d09627a388: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t502;
    *(uint8_t*)0x515a08d09627a36c = t502;

    // 0x515a08d09627a38a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t503;
    *(uint8_t*)0x515a08d09627a36c = t503;

    // 0x515a08d09627a38c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t504;
    *(uint8_t*)0x515a08d09627a36c = t504;

    // 0x515a08d09627a38e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t505;
    *(uint8_t*)0x515a08d09627a36c = t505;

    // 0x515a08d09627a390: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t506;
    *(uint8_t*)0x515a08d09627a36c = t506;

    // 0x515a08d09627a392: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t507;
    *(uint8_t*)0x515a08d09627a36c = t507;

    // 0x515a08d09627a394: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t508;
    *(uint8_t*)0x515a08d09627a36c = t508;

    // 0x515a08d09627a396: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t509;
    *(uint8_t*)0x515a08d09627a36c = t509;

    // 0x515a08d09627a398: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t510;
    *(uint8_t*)0x515a08d09627a36c = t510;

    // 0x515a08d09627a39a: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t511;
    *(uint8_t*)0x515a08d09627a36c = t511;

    // 0x515a08d09627a39c: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t512;
    *(uint8_t*)0x515a08d09627a36c = t512;

    // 0x515a08d09627a39e: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t513;
    *(uint8_t*)0x515a08d09627a36c = t513;

    // 0x515a08d09627a3a0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t514;
    *(uint8_t*)0x515a08d09627a36c = t514;

    // 0x515a08d09627a3a2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t515;
    *(uint8_t*)0x515a08d09627a36c = t515;

    // 0x515a08d09627a3a4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t516;
    *(uint8_t*)0x515a08d09627a36c = t516;

    // 0x515a08d09627a3a6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t517;
    *(uint8_t*)0x515a08d09627a36c = t517;

    // 0x515a08d09627a3a8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t518;
    *(uint8_t*)0x515a08d09627a36c = t518;

    // 0x515a08d09627a3aa: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t519;
    *(uint8_t*)0x515a08d09627a36c = t519;

    // 0x515a08d09627a3ac: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t520;
    *(uint8_t*)0x515a08d09627a36c = t520;

    // 0x515a08d09627a3ae: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t521;
    *(uint8_t*)0x515a08d09627a36c = t521;

    // 0x515a08d09627a3b0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t522;
    *(uint8_t*)0x515a08d09627a36c = t522;

    // 0x515a08d09627a3b2: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t523;
    *(uint8_t*)0x515a08d09627a36c = t523;

    // 0x515a08d09627a3b4: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t524;
    *(uint8_t*)0x515a08d09627a36c = t524;

    // 0x515a08d09627a3b6: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t525;
    *(uint8_t*)0x515a08d09627a36c = t525;

    // 0x515a08d09627a3b8: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t526;
    *(uint8_t*)0x515a08d09627a36c = t526;

    // 0x515a08d09627a3ba: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t527;
    *(uint8_t*)0x515a08d09627a36c = t527;

    // 0x515a08d09627a3bc: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t528;
    *(uint8_t*)0x515a08d09627a36c = t528;

    // 0x515a08d09627a3be: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t529;
    *(uint8_t*)0x515a08d09627a36c = t529;

    // 0x515a08d09627a3c0: add byte ptr [rax], al
    *(uint8_t*)0x515a08d09627a36c = t530;
    *(uint8_t*)0x515a08d09627a36c = t530;
```
