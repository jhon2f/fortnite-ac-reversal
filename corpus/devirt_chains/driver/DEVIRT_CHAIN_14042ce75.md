# Devirtualized pseudocode — chain driver_14042ce75

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042ce75` |
| seed | `0x15f5c33149fc07b6` |
| insns_emulated | `3492` |
| expected_insns | `836` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df85c3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 799 |
| raw mem_writes | 6176 |
| stmts after lifting | 1871 |
| constant-only writes before fold | 966 |
| constant-only writes after fold  | 966 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 438 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x140334558
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df85c5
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
   t86 = concat(0x0, (0x1 & ((v4827 == 1) ? 0x1 : 0x0)))
   t87 = (v4878 ^ v4671)
   t88 = (v4898 ^ v4891)
   t89 = concat(0x0, ((v4905 == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4923)
   t91 = zext<?>(v4926)
   t92 = (v4479 ^ v4947)
   t93 = (v4949 * v4947)
   t94 = (v4960 >> 0x3c)
   t95 = (v4969 >> 0x20)
   t96 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t97 = (v4978 ^ v4956)
   t98 = (v4985 * v4947)
   t99 = (v4992 ^ v4671)
  t100 = (v4818 + v4780)
  t101 = (v4996 - v5003)
  t102 = (v5019 + v5011)
  t103 = (v5021 * v4934)
  t104 = (v5035 ^ v5033)
  t105 = (v5037 * v5033)
  t106 = (v5048 >> 0x3c)
  t107 = (v5057 >> 0x20)
  t108 = (v5059 >> (zext<64>(extract<7:0>(v5050)) & 0x3f))
  t109 = (v5029 + v5003)
  t110 = (v5066 ^ v5044)
  t111 = (v5081 * v5033)
  t112 = (v5094 ^ v5092)
  t113 = (v5096 * v5092)
  t114 = (v5107 >> 0x3c)
  t115 = (v5116 >> 0x20)
  t116 = (v5118 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
  t117 = (v5125 ^ v5103)
  t118 = (v5132 * v5092)
  t119 = (v5088 ^ v5139)
  t120 = (v5150 ^ v5143)
  t121 = (v5174 ^ v5172)
  t122 = (v5176 * v5172)
  t123 = (v5187 >> 0x3c)
  t124 = (v5196 >> 0x20)
  t125 = (v5198 >> (zext<64>(extract<7:0>(v5189)) & 0x3f))
  t126 = (v5205 ^ v5183)
  t127 = (v5212 * v5172)
  t128 = (v5219 ^ v5139)
  t129 = (v5230 ^ v5223)
  t130 = (v5261 - v5073)
  t131 = (v5263 + 0x7c5d6)
  t132 = (v5296 | v5232)
  t133 = concat(extract<63:8>(v5011), ((v5303 == 1) ? 0x1 : 0x0))
  t134 = (v5309 ^ v5307)
  t135 = (v5311 * v5307)
  t136 = (v5322 >> 0x3c)
  t137 = (v5331 >> 0x20)
  t138 = (v5333 >> (zext<64>(extract<7:0>(v5324)) & 0x3f))
  t139 = concat(extract<63:8>(v5011), 0x0)
  t140 = (v5340 ^ v5318)
  t141 = (v5354 * v5307)
  t142 = (v5361 ^ v5139)
  t143 = (v5372 ^ v5365)
  t144 = concat(0x0, ((v5386 == 1) ? 0x1 : 0x0))
  t145 = (v4551 ^ v5403)
  t146 = (v5405 * v5403)
  t147 = (v5416 >> 0x3c)
  t148 = (v5425 >> 0x20)
  t149 = (v5427 >> (zext<64>(extract<7:0>(v5418)) & 0x3f))
  t150 = (v5434 ^ v5412)
  t151 = (v5461 * v5403)
  t152 = (v5468 ^ v5139)
  t153 = (v5479 - v5073)
  t154 = (v5497 + v5489)
  t155 = (v5534 ^ v5532)
  t156 = (v5536 * v5532)
  t157 = (v5547 >> 0x3c)
  t158 = (v5556 >> 0x20)
  t159 = (v5558 >> (zext<64>(extract<7:0>(v5549)) & 0x3f))
  t160 = (v5565 ^ v5543)
  t161 = (v5581 ^ v5579)
  t162 = (v5583 * v5579)
  t163 = (v5594 >> 0x3c)
  t164 = (v5603 >> 0x20)
  t165 = (v5605 >> (zext<64>(extract<7:0>(v5596)) & 0x3f))
  t166 = (v5572 * v5532)
  t167 = (v5612 ^ v5590)
  t168 = (v5623 * v5579)
  t169 = (v5619 ^ v5630)
  t170 = (v5643 ^ v5641)
  t171 = (v5645 * v5641)
  t172 = (v5656 >> 0x3c)
  t173 = (v5665 >> 0x20)
  t174 = (v5667 >> (zext<64>(extract<7:0>(v5658)) & 0x3f))
  t175 = (v5681 ^ v5634)
  t176 = (v5674 ^ v5652)
  t177 = (v5690 * v5641)
  t178 = (v5697 ^ v5630)
  t179 = (v5708 ^ v5701)
  t180 = (v5710 | v5683)
  t181 = (v5726 ^ v5724)
  t182 = (v5741 * v5724)
  t183 = (v5752 >> 0x3c)
  t184 = (v5761 >> 0x20)
  t185 = (v5763 >> (zext<64>(extract<7:0>(v5754)) & 0x3f))
  t186 = (v5770 ^ v5748)
  t187 = (v5777 * v5724)
  t188 = (v5784 ^ v5630)
  t189 = (v5795 ^ v5788)
  t190 = (v5825 - v5817)
  t191 = (v5797 | v5717)
  t192 = concat(0x0, ((v5864 == 1) ? 0x1 : 0x0))
  t193 = (v5870 ^ v5868)
  t194 = (v5872 * v5868)
  t195 = (v5883 >> 0x3c)
  t196 = (v5892 >> 0x20)
  t197 = (v5894 >> (zext<64>(extract<7:0>(v5885)) & 0x3f))
  t198 = (v5901 ^ v5879)
  t199 = (v5915 * v5868)
  t200 = (v5922 ^ v5630)
  t201 = (v5933 - v5073)
  t202 = (v5967 + v5959)
  t203 = (v5817 + v4523)
  t204 = (v5993 + v5985)
  t205 = (v6037 | v4790)
  t206 = (v6046 - v6048)
  t207 = (v6058 * v6050)
  t208 = (v6083 - v6048)
  t209 = (v6102 - v6060)
  t210 = (v6050 - v6060)
  t211 = (v6060 + v6048)
  t212 = (v6110 * v6039)
  t213 = (v6126 + v6134)
  t214 = (v6118 - v6134)
  t215 = (v6215 | v5232)
  t216 = concat(extract<63:8>(v6138), 0x80)
  t217 = concat(extract<63:8>(v5879), 0x1)
  t218 = concat(extract<63:8>(v6138), 0x81)
  t219 = (v6217 | v5152)
  t220 = concat(0x0, ((v6240 == 0) ? 0x1 : 0x0))
  t221 = zext<?>(v6244)
  t222 = zext<?>(v6247)
  t223 = zext<?>(v6257)
  t224 = concat(0x0, (((v6240 == 0) ? 0x1 : 0x0) | 0x1))
  t225 = concat(0x0, ((((v6240 == 0) ? 0x1 : 0x0) | 0x1) & 0x81))
  t226 = zext<?>(v6290)
  t227 = zext<?>(v6299)
  t228 = zext<?>(v6302)
  t229 = (v6317 * v6310)
  t230 = (v6323 + v6319)
  t231 = (v6325 * v4549)
  t232 = (v6337 * v6310)
  t233 = (v6343 + v6339)
  t234 = (v6345 * v2792)
  t235 = (v6375 * v4595)
  t236 = (v6365 + v6377)
  t237 = (v6389 - v6381)
  t238 = (v6391 * v6039)
  t239 = (v6377 + v6399)
  t240 = (v6367 - v6403)
  t241 = -(v6381)
  t242 = (v6381 + v6399)
  t243 = (v6419 - v6399)
  t244 = (v6471 - v6073)
  t245 = (v6481 + v6473)
  t246 = (v6491 | v4762)
  t247 = concat(extract<63:8>(v6381), 0x80)
  t248 = (v6493 | v4724)
  t249 = concat(extract<63:8>(v6473), ((v6516 == 0) ? 0x1 : 0x0))
  t250 = concat(extract<63:8>(v6473), (((v6516 == 0) ? 0x1 : 0x0) & 0x80))
  t251 = zext<?>(v6596)
  t252 = (v6599 * v6483)
  t253 = (v6606 + v6083)
  t254 = (v6675 - v6677)
  t255 = (v5472 - v6691)
  t256 = (v6707 + v6699)
  t257 = (v6725 * v6721)
  t258 = (v6727 + v6731)
  t259 = (v6731 - v6691)
  t260 = (v6759 + v6751)
  t261 = (v6741 + v5926)
  t262 = (v6797 + v6789)
  t263 = (v6691 + v4523)
  t264 = (v6835 + v6827)
  t265 = (v6723 * v6864)
  t266 = (v6870 + v6866)
  t267 = (v6872 * v6039)
  t268 = (v6866 - v6880)
  t269 = (v6721 + v6884)
  t270 = (v6912 + v6904)
  t271 = (v6733 + v6880)
  t272 = (v6950 + v6942)
  t273 = (v6952 + v6520)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v2403)
  t338 = extract<55:48>(v2403)
  t339 = extract<47:40>(v2403)
  t340 = extract<39:32>(v2403)
  t341 = extract<31:24>(v2403)
  t342 = extract<23:16>(v2403)
  t343 = extract<15:8>(v2403)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<63:56>(v4221)
  t359 = extract<55:48>(v4221)
  t360 = extract<47:40>(v4221)
  t361 = extract<39:32>(v4221)
  t362 = extract<31:24>(v4221)
  t363 = extract<23:16>(v4221)
  t364 = extract<15:8>(v4221)
  t365 = ((v4357 == 0) ? 0x1 : 0x0)
  t366 = extract<31:0>(v4359)
  t367 = (v4433 - v4440)
  t368 = ((v4462 == 0) ? 0x1 : 0x0)
  t369 = extract<31:0>(v4464)
  t370 = extract<63:56>(v4536)
  t371 = extract<55:48>(v4536)
  t372 = extract<47:40>(v4536)
  t373 = extract<39:32>(v4536)
  t374 = extract<31:24>(v4536)
  t375 = extract<23:16>(v4536)
  t376 = extract<15:8>(v4536)
  t377 = extract<63:56>(v4566)
  t378 = extract<55:48>(v4566)
  t379 = extract<47:40>(v4566)
  t380 = extract<39:32>(v4566)
  t381 = extract<31:24>(v4566)
  t382 = extract<23:16>(v4566)
  t383 = extract<15:8>(v4566)
  t384 = (extract<31:0>(v4475) & extract<31:0>(v4382))
  t385 = extract<63:56>(v4595)
  t386 = extract<55:48>(v4595)
  t387 = extract<47:40>(v4595)
  t388 = extract<39:32>(v4595)
  t389 = extract<31:24>(v4594)
  t390 = extract<23:16>(v4594)
  t391 = extract<15:8>(v4594)
  t392 = extract<63:56>(v4724)
  t393 = extract<55:48>(v4724)
  t394 = extract<47:40>(v4724)
  t395 = extract<39:32>(v4724)
  t396 = extract<31:24>(v4724)
  t397 = extract<23:16>(v4724)
  t398 = extract<15:8>(v4724)
  t399 = extract<63:56>(v4762)
  t400 = extract<55:48>(v4762)
  t401 = extract<47:40>(v4762)
  t402 = extract<39:32>(v4762)
  t403 = extract<31:24>(v4762)
  t404 = extract<23:16>(v4762)
  t405 = extract<15:8>(v4762)
  t406 = extract<63:56>(v4900)
  t407 = extract<55:48>(v4900)
  t408 = extract<47:40>(v4900)
  t409 = extract<39:32>(v4900)
  t410 = extract<31:24>(v4900)
  t411 = extract<23:16>(v4900)
  t412 = extract<15:8>(v4900)
  t413 = (0x1 & ((v4827 == 1) ? 0x1 : 0x0))
  t414 = zext<?>(v4922)
  t415 = (extract<31:0>(v4920) & v4923)
  t416 = extract<63:56>(v4927)
  t417 = extract<55:48>(v4927)
  t418 = extract<47:40>(v4927)
  t419 = extract<39:32>(v4927)
  t420 = extract<31:24>(v4926)
  t421 = extract<23:16>(v4926)
  t422 = extract<15:8>(v4926)
  t423 = extract<63:56>(v5152)
  t424 = extract<55:48>(v5152)
  t425 = extract<47:40>(v5152)
  t426 = extract<39:32>(v5152)
  t427 = extract<31:24>(v5152)
  t428 = extract<23:16>(v5152)
  t429 = extract<15:8>(v5152)
  t430 = extract<63:56>(v5232)
  t431 = extract<55:48>(v5232)
  t432 = extract<47:40>(v5232)
  t433 = extract<39:32>(v5232)
  t434 = extract<31:24>(v5232)
  t435 = extract<23:16>(v5232)
  t436 = extract<15:8>(v5232)
  t437 = extract<63:56>(v5381)
  t438 = extract<55:48>(v5381)
  t439 = extract<47:40>(v5381)
  t440 = extract<39:32>(v5381)
  t441 = extract<31:24>(v5381)
  t442 = extract<23:16>(v5381)
  t443 = extract<15:8>(v5381)
  t444 = extract<63:56>(v4549)
  t445 = extract<55:48>(v4549)
  t446 = extract<47:40>(v4549)
  t447 = extract<39:32>(v4549)
  t448 = extract<31:24>(v4549)
  t449 = extract<23:16>(v4549)
  t450 = extract<15:8>(v4549)
  t451 = extract<63:56>(v6018)
  t452 = extract<55:48>(v6018)
  t453 = extract<47:40>(v6018)
  t454 = extract<39:32>(v6018)
  t455 = extract<31:24>(v6018)
  t456 = extract<23:16>(v6018)
  t457 = extract<15:8>(v6018)
  t458 = (v6244 | extract<31:0>(v4359))
  t459 = (extract<31:0>(v6255) | v6247)
  t460 = extract<63:56>(v6039)
  t461 = extract<55:48>(v6039)
  t462 = extract<47:40>(v6039)
  t463 = extract<39:32>(v6039)
  t464 = extract<31:24>(v6039)
  t465 = extract<23:16>(v6039)
  t466 = extract<15:8>(v6039)
  t467 = (v6257 | extract<31:0>(v6039))
  t468 = ((((v6240 == 0) ? 0x1 : 0x0) | 0x1) & 0x81)
  t469 = zext<?>(v6298)
  t470 = (v6290 & v6299)
  t471 = extract<63:56>(v6520)
  t472 = extract<55:48>(v6520)
  t473 = extract<47:40>(v6520)
  t474 = extract<39:32>(v6520)
  t475 = extract<31:24>(v6520)
  t476 = extract<23:16>(v6520)
  t477 = extract<15:8>(v6520)
  t478 = extract<63:56>(v6207)
  t479 = extract<55:48>(v6207)
  t480 = extract<47:40>(v6207)
  t481 = extract<39:32>(v6207)
  t482 = extract<31:24>(v6207)
  t483 = extract<23:16>(v6207)
  t484 = extract<15:8>(v6207)
  t485 = extract<63:56>(v6333)
  t486 = extract<55:48>(v6333)
  t487 = extract<47:40>(v6333)
  t488 = extract<39:32>(v6333)
  t489 = extract<31:24>(v6333)
  t490 = extract<23:16>(v6333)
  t491 = extract<15:8>(v6333)
  t492 = extract<63:56>(v6353)
  t493 = extract<55:48>(v6353)
  t494 = extract<47:40>(v6353)
  t495 = extract<39:32>(v6353)
  t496 = extract<31:24>(v6353)
  t497 = extract<23:16>(v6353)
  t498 = extract<15:8>(v6353)
  t499 = extract<63:56>(v6463)
  t500 = extract<55:48>(v6463)
  t501 = extract<47:40>(v6463)
  t502 = extract<39:32>(v6463)
  t503 = extract<31:24>(v6463)
  t504 = extract<23:16>(v6463)
  t505 = extract<15:8>(v6463)
  t506 = (((v6516 == 0) ? 0x1 : 0x0) & 0x80)
  t507 = zext<?>(v6595)
  t508 = extract<63:56>(v6610)
  t509 = extract<55:48>(v6610)
  t510 = extract<47:40>(v6610)
  t511 = extract<39:32>(v6610)
  t512 = extract<31:24>(v6610)
  t513 = extract<23:16>(v6610)
  t514 = extract<15:8>(v6610)
  t515 = extract<63:56>(v6845)
  t516 = extract<55:48>(v6845)
  t517 = extract<47:40>(v6845)
  t518 = extract<39:32>(v6845)
  t519 = extract<31:24>(v6845)
  t520 = extract<23:16>(v6845)
  t521 = extract<15:8>(v6845)
  t522 = extract<7:0>(v7026)
  t523 = (0x2 * extract<7:0>(v7026))
  t524 = (0x3 * extract<7:0>(v7026))
  t525 = (0x4 * extract<7:0>(v7026))
  t526 = (0x5 * extract<7:0>(v7026))
  t527 = (0x6 * extract<7:0>(v7026))
  t528 = (0x7 * extract<7:0>(v7026))
  t529 = (0x8 * extract<7:0>(v7026))
  t530 = (0x9 * extract<7:0>(v7026))
  t531 = (0xa * extract<7:0>(v7026))
  t532 = (0xb * extract<7:0>(v7026))
  t533 = (0xc * extract<7:0>(v7026))
  t534 = (0xd * extract<7:0>(v7026))
  t535 = (0xe * extract<7:0>(v7026))
  t536 = (0xf * extract<7:0>(v7026))
  t537 = (0x10 * extract<7:0>(v7026))
  t538 = (0x11 * extract<7:0>(v7026))
  t539 = (0x12 * extract<7:0>(v7026))
  t540 = (0x13 * extract<7:0>(v7026))
  t541 = (0x14 * extract<7:0>(v7026))
  t542 = (0x15 * extract<7:0>(v7026))
  t543 = (0x16 * extract<7:0>(v7026))
  t544 = (0x17 * extract<7:0>(v7026))
  t545 = (0x18 * extract<7:0>(v7026))
  t546 = (0x19 * extract<7:0>(v7026))
  t547 = (0x1a * extract<7:0>(v7026))
  t548 = (0x1b * extract<7:0>(v7026))
  t549 = (0x1c * extract<7:0>(v7026))
  t550 = (0x1d * extract<7:0>(v7026))
  t551 = (0x1e * extract<7:0>(v7026))
  t552 = (0x1f * extract<7:0>(v7026))
  t553 = (0x20 * extract<7:0>(v7026))
  t554 = (0x21 * extract<7:0>(v7026))
  t555 = (0x22 * extract<7:0>(v7026))
  t556 = (0x23 * extract<7:0>(v7026))
  t557 = (0x24 * extract<7:0>(v7026))
  t558 = (0x25 * extract<7:0>(v7026))
  t559 = (0x26 * extract<7:0>(v7026))
  t560 = (0x27 * extract<7:0>(v7026))
  t561 = (0x28 * extract<7:0>(v7026))
  t562 = (0x29 * extract<7:0>(v7026))
  t563 = (0x2a * extract<7:0>(v7026))
  t564 = (0x2b * extract<7:0>(v7026))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14142f3a3: mov rax, qword ptr [r12]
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

    // 0x1429afa34: imul rax, rdi
    rax = v2894;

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

    // 0x1429afdc6: imul rdi, r15
    rdi = v4199;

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

    // 0x1429affc0: imul r9, rbx
    r9 = v4810;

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

    // 0x1429afff9: and cl, bl
    rcx = t86;

    // 0x1429afffb: xor r15, rdi
    r15 = t87;

    // 0x1429b0008: xor r8, r15
    r8 = t88;

    // 0x1429b0018: sete r8b
    r8 = t89;

    // 0x1429b001c: movzx ecx, cl
    rcx = t90;

    // 0x1429b001f: and r8d, ecx
    r8 = t91;

    // 0x1429b0022: mov r11, r8
    r11 = v4927;

    // 0x1429b0033: xor rsi, r8
    rsi = t92;

    // 0x1429b0036: imul rsi, r8
    rsi = t93;

    // 0x1429b003a: mov rcx, rsi
    rcx = v4956;

    // 0x1429b003d: shr rcx, 0x3c
    rcx = t94;

    // 0x1429b0041: mov rbx, rsi
    rbx = v4956;

    // 0x1429b0044: shr rbx, 0x20
    rbx = t95;

    // 0x1429b0048: shr rbx, cl
    rbx = t96;

    // 0x1429b004b: xor rbx, rsi
    rbx = t97;

    // 0x1429b004e: imul rbx, r8
    rbx = t98;

    // 0x1429b0052: xor rbx, rdi
    rbx = t99;

    // 0x1429b0055: add r9, rdx
    r9 = t100;

    // 0x1429b0058: sub rbx, r9
    rbx = t101;

    // 0x1429b0065: add r14, rbx
    r14 = t102;

    // 0x1429b0068: imul r14, r11
    r14 = t103;

    // 0x1429b0076: mov r8, rax
    r8 = v4551;

    // 0x1429b0079: xor r8, rdx
    r8 = t104;

    // 0x1429b007c: imul r8, rdx
    r8 = t105;

    // 0x1429b0080: mov rcx, r8
    rcx = v5044;

    // 0x1429b0083: shr rcx, 0x3c
    rcx = t106;

    // 0x1429b0087: mov rsi, r8
    rsi = v5044;

    // 0x1429b008a: shr rsi, 0x20
    rsi = t107;

    // 0x1429b008e: shr rsi, cl
    rsi = t108;

    // 0x1429b0091: add r14, r9
    r14 = t109;

    // 0x1429b0094: xor rsi, r8
    rsi = t110;

    // 0x1429b0097: imul rsi, rdx
    rsi = t111;

    // 0x1429b00a5: mov r9, rax
    r9 = v4551;

    // 0x1429b00a8: xor r9, r8
    r9 = t112;

    // 0x1429b00ab: imul r9, r8
    r9 = t113;

    // 0x1429b00af: mov rcx, r9
    rcx = v5103;

    // 0x1429b00b2: shr rcx, 0x3c
    rcx = t114;

    // 0x1429b00b6: mov rdx, r9
    rdx = v5103;

    // 0x1429b00b9: shr rdx, 0x20
    rdx = t115;

    // 0x1429b00bd: shr rdx, cl
    rdx = t116;

    // 0x1429b00c0: xor rdx, r9
    rdx = t117;

    // 0x1429b00c3: imul rdx, r8
    rdx = t118;

    // 0x1429b00c7: xor rsi, rdx
    rsi = t119;

    // 0x1429b00d4: xor rcx, rsi
    rcx = t120;

    // 0x1429b00d7: mov r11, rcx
    r11 = v5152;

    // 0x1429b00eb: mov r8, rax
    r8 = v4551;

    // 0x1429b00ee: xor r8, rsi
    r8 = t121;

    // 0x1429b00f1: imul r8, rsi
    r8 = t122;

    // 0x1429b00f5: mov rcx, r8
    rcx = v5183;

    // 0x1429b00f8: shr rcx, 0x3c
    rcx = t123;

    // 0x1429b00fc: mov r9, r8
    r9 = v5183;

    // 0x1429b00ff: shr r9, 0x20
    r9 = t124;

    // 0x1429b0103: shr r9, cl
    r9 = t125;

    // 0x1429b0106: xor r9, r8
    r9 = t126;

    // 0x1429b0109: imul r9, rsi
    r9 = t127;

    // 0x1429b010d: xor r9, rdx
    r9 = t128;

    // 0x1429b011a: xor rsi, r9
    rsi = t129;

    // 0x1429b0127: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2937;

    // 0x1429b0138: sub r15, r14
    r15 = t130;

    // 0x1429b013b: add r15, 0x7c5d6
    r15 = t131;

    // 0x1429b014d: mov rcx, r11
    rcx = v5159;

    // 0x1429b0150: or rcx, rsi
    rcx = t132;

    // 0x1429b0153: sete bl
    rbx = t133;

    // 0x1429b0160: mov r8, rax
    r8 = v4551;

    // 0x1429b0163: xor r8, rsi
    r8 = t134;

    // 0x1429b0166: imul r8, rsi
    r8 = t135;

    // 0x1429b016a: mov rcx, r8
    rcx = v5318;

    // 0x1429b016d: shr rcx, 0x3c
    rcx = t136;

    // 0x1429b0171: mov r9, r8
    r9 = v5318;

    // 0x1429b0174: shr r9, 0x20
    r9 = t137;

    // 0x1429b0178: shr r9, cl
    r9 = t138;

    // 0x1429b017b: and bl, dil
    rbx = t139;

    // 0x1429b017e: xor r9, r8
    r9 = t140;

    // 0x1429b0181: imul r9, rsi
    r9 = t141;

    // 0x1429b0185: xor r9, rdx
    r9 = t142;

    // 0x1429b0194: xor rsi, r9
    rsi = t143;

    // 0x1429b019e: sete cl
    rcx = t144;

    // 0x1429b01a1: mov r8, rcx
    r8 = v5399;

    // 0x1429b01ae: xor rax, rsi
    rax = t145;

    // 0x1429b01b1: imul rax, rsi
    rax = t146;

    // 0x1429b01b5: mov rcx, rax
    rcx = v5412;

    // 0x1429b01b8: shr rcx, 0x3c
    rcx = t147;

    // 0x1429b01bc: mov r11, rax
    r11 = v5412;

    // 0x1429b01bf: shr r11, 0x20
    r11 = t148;

    // 0x1429b01c3: shr r11, cl
    r11 = t149;

    // 0x1429b01d0: xor r11, rax
    r11 = t150;

    // 0x1429b01d3: imul r11, rsi
    r11 = t151;

    // 0x1429b01d7: xor r11, rdx
    r11 = t152;

    // 0x1429b01da: mov rax, r11
    rax = v5472;

    // 0x1429b01dd: sub rax, r14
    rax = t153;

    // 0x1429b01e0: sub rax, r15
    rax = v5481;

    // 0x1429b01ed: add rdi, rax
    rdi = t154;

    // 0x1429b0201: mov rsi, r10
    rsi = v4784;

    // 0x1429b0215: mov r9, r12
    r9 = v4549;

    // 0x1429b0218: xor r9, r8
    r9 = t155;

    // 0x1429b021b: imul r9, r8
    r9 = t156;

    // 0x1429b021f: mov rcx, r9
    rcx = v5543;

    // 0x1429b0222: shr rcx, 0x3c
    rcx = t157;

    // 0x1429b0226: mov rax, r9
    rax = v5543;

    // 0x1429b0229: shr rax, 0x20
    rax = t158;

    // 0x1429b022d: shr rax, cl
    rax = t159;

    // 0x1429b0230: xor rax, r9
    rax = t160;

    // 0x1429b023d: mov r9, r12
    r9 = v4549;

    // 0x1429b0240: xor r9, rbx
    r9 = t161;

    // 0x1429b0243: imul r9, rbx
    r9 = t162;

    // 0x1429b0247: mov rcx, r9
    rcx = v5590;

    // 0x1429b024a: shr rcx, 0x3c
    rcx = t163;

    // 0x1429b024e: mov rdx, r9
    rdx = v5590;

    // 0x1429b0251: shr rdx, 0x20
    rdx = t164;

    // 0x1429b0255: shr rdx, cl
    rdx = t165;

    // 0x1429b0258: imul rax, r8
    rax = t166;

    // 0x1429b025c: xor rdx, r9
    rdx = t167;

    // 0x1429b025f: imul rdx, rbx
    rdx = t168;

    // 0x1429b0263: xor rax, rdx
    rax = t169;

    // 0x1429b0270: mov r9, r12
    r9 = v4549;

    // 0x1429b0273: xor r9, r8
    r9 = t170;

    // 0x1429b0276: imul r9, r8
    r9 = t171;

    // 0x1429b027a: mov rcx, r9
    rcx = v5652;

    // 0x1429b027d: shr rcx, 0x3c
    rcx = t172;

    // 0x1429b0281: mov rbx, r9
    rbx = v5652;

    // 0x1429b0284: shr rbx, 0x20
    rbx = t173;

    // 0x1429b0288: shr rbx, cl
    rbx = t174;

    // 0x1429b0295: xor rcx, rax
    rcx = t175;

    // 0x1429b0298: xor rbx, r9
    rbx = t176;

    // 0x1429b029b: imul rbx, r8
    rbx = t177;

    // 0x1429b029f: xor rbx, rdx
    rbx = t178;

    // 0x1429b02ac: xor r8, rbx
    r8 = t179;

    // 0x1429b02af: or r8, rcx
    r8 = t180;

    // 0x1429b02bc: mov r9, r12
    r9 = v4549;

    // 0x1429b02bf: mov r10, r12
    r10 = v4549;

    // 0x1429b02c9: xor r9, rax
    r9 = t181;

    // 0x1429b02cc: imul r9, rax
    r9 = t182;

    // 0x1429b02d0: mov rcx, r9
    rcx = v5748;

    // 0x1429b02d3: shr rcx, 0x3c
    rcx = t183;

    // 0x1429b02d7: mov rbx, r9
    rbx = v5748;

    // 0x1429b02da: shr rbx, 0x20
    rbx = t184;

    // 0x1429b02de: shr rbx, cl
    rbx = t185;

    // 0x1429b02e1: xor rbx, r9
    rbx = t186;

    // 0x1429b02e4: imul rbx, rax
    rbx = t187;

    // 0x1429b02e8: xor rbx, rdx
    rbx = t188;

    // 0x1429b02f5: xor rcx, rbx
    rcx = t189;

    // 0x1429b02fb: mov r12, rsi
    r12 = v5520;

    // 0x1429b0305: add rbx, r14
    rbx = v5073;

    // 0x1429b0312: sub rax, rbx
    rax = t190;

    // 0x1429b0324: or rcx, r8
    rcx = t191;

    // 0x1429b0327: sete r9b
    r9 = t192;

    // 0x1429b0335: mov r8, r10
    r8 = v5728;

    // 0x1429b0338: xor r8, rsi
    r8 = t193;

    // 0x1429b033b: imul r8, rsi
    r8 = t194;

    // 0x1429b033f: mov rcx, r8
    rcx = v5879;

    // 0x1429b0342: shr rcx, 0x3c
    rcx = t195;

    // 0x1429b0346: mov r10, r8
    r10 = v5879;

    // 0x1429b0349: shr r10, 0x20
    r10 = t196;

    // 0x1429b034d: shr r10, cl
    r10 = t197;

    // 0x1429b0353: xor r10, r8
    r10 = t198;

    // 0x1429b0356: imul r10, rsi
    r10 = t199;

    // 0x1429b035a: xor r10, rdx
    r10 = t200;

    // 0x1429b035d: mov rcx, r10
    rcx = v5926;

    // 0x1429b0360: sub rcx, r14
    rcx = t201;

    // 0x1429b0363: sub rcx, r15
    rcx = v5935;

    // 0x1429b0366: sub rcx, rdi
    rcx = v5943;

    // 0x1429b0369: sub rcx, rax
    rcx = v5951;

    // 0x1429b0376: add rdx, rcx
    rdx = t202;

    // 0x1429b0379: add rbx, qword ptr [rbp - 0x78]
    rbx = t203;

    // 0x1429b037d: add rbx, rax
    rbx = v5977;

    // 0x1429b038a: add rax, rbx
    rax = t204;

    // 0x1429b0398: add rax, rdx
    rax = v5995;

    // 0x1429b03a2: mov r15, qword ptr [rbp - 0x10]
    r15 = v4927;

    // 0x1429b03a6: or r15, qword ptr [rbp - 0x28]
    r15 = t205;

    // 0x1429b03aa: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4536;

    // 0x1429b03ae: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4566;

    // 0x1429b03b2: sub rdi, rbx
    rdi = t206;

    // 0x1429b03b5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4595;

    // 0x1429b03b9: imul rdx, rdi
    rdx = t207;

    // 0x1429b03df: sub rsi, rbx
    rsi = t208;

    // 0x1429b03e2: sub rsi, rdx
    rsi = t209;

    // 0x1429b03e5: sub rdi, rdx
    rdi = t210;

    // 0x1429b03e8: add rdx, rbx
    rdx = t211;

    // 0x1429b03eb: imul rsi, r15
    rsi = t212;

    // 0x1429b03ef: add rdx, rsi
    rdx = t213;

    // 0x1429b03f2: sub rdi, rsi
    rdi = t214;

    // 0x1429b03f5: or r13, qword ptr [rbp - 0x48]
    r13 = v5835;

    // 0x1429b03f9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5279;

    // 0x1429b03fd: or rsi, qword ptr [rbp - 0x20]
    rsi = v5443;

    // 0x1429b0401: mov rbx, r13
    rbx = v6154;

    // 0x1429b0408: or rbx, rsi
    rbx = v6163;

    // 0x1429b040b: mov r9, rsi
    r9 = v6163;

    // 0x1429b0416: add rdi, rdx
    rdi = v6138;

    // 0x1429b0419: mov rax, qword ptr [rbp - 0xa0]
    rax = v5381;

    // 0x1429b0420: or rax, qword ptr [rbp - 0xa8]
    rax = t215;

    // 0x1429b0427: mov dl, byte ptr [rbp - 1]
    rdx = t216;

    // 0x1429b042a: mov r8b, byte ptr [rbp - 2]
    r8 = t217;

    // 0x1429b042e: or dl, r8b
    rdx = t218;

    // 0x1429b0431: or rax, qword ptr [rbp - 0xb0]
    rax = t219;

    // 0x1429b0438: setne sil
    rsi = t220;

    // 0x1429b043c: mov eax, dword ptr [rbp - 0x3c]
    rax = t221;

    // 0x1429b043f: or eax, dword ptr [rbp - 0x40]
    rax = t222;

    // 0x1429b0442: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4272;

    // 0x1429b0449: or r14d, eax
    r14 = t223;

    // 0x1429b044c: or sil, r8b
    rsi = t224;

    // 0x1429b044f: and sil, dl
    rsi = t225;

    // 0x1429b0456: or r14d, r15d
    r14 = t226;

    // 0x1429b0459: movzx edx, sil
    rdx = t227;

    // 0x1429b045d: and r14d, edx
    r14 = t228;

    // 0x1429b0460: or r14, r13
    r14 = v6303;

    // 0x1429b046d: imul rdx, r14
    rdx = t229;

    // 0x1429b047b: add r13, rdx
    r13 = t230;

    // 0x1429b047e: imul r13, qword ptr [rbp - 0x88]
    r13 = t231;

    // 0x1429b0490: imul rdx, r14
    rdx = t232;

    // 0x1429b049e: add r12, rdx
    r12 = t233;

    // 0x1429b04a1: imul r12, qword ptr [rbp - 0xf0]
    r12 = t234;

    // 0x1429b04b3: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2873;

    // 0x1429b04be: mov r14, qword ptr [rbp - 0x68]
    r14 = v3435;

    // 0x1429b04c5: mov rdx, rsi
    rdx = v6367;

    // 0x1429b04c8: imul rdx, qword ptr [rbp - 0x18]
    rdx = t235;

    // 0x1429b04cd: add r14, rdx
    r14 = t236;

    // 0x1429b04d0: mov rax, qword ptr [rbp - 0xd8]
    rax = v4062;

    // 0x1429b04d7: sub rax, r14
    rax = t237;

    // 0x1429b04da: imul rax, r15
    rax = t238;

    // 0x1429b04de: add rdx, rax
    rdx = t239;

    // 0x1429b04e1: sub rsi, rdx
    rsi = t240;

    // 0x1429b04e4: sub r8, r14
    r8 = t241;

    // 0x1429b04e7: lea rdx, [r14 + rax]
    rdx = t242;

    // 0x1429b04eb: sub r8, rax
    r8 = t243;

    // 0x1429b04f2: add rdx, rsi
    rdx = v6427;

    // 0x1429b04f5: sub r8, rsi
    r8 = v6429;

    // 0x1429b04f8: mov r9, qword ptr [rbp - 0x80]
    r9 = v6154;

    // 0x1429b0500: add r8, rdx
    r8 = v6441;

    // 0x1429b0503: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4566;

    // 0x1429b0507: sub rdx, rcx
    rdx = t244;

    // 0x1429b0514: add rax, rdx
    rax = t245;

    // 0x1429b0517: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4900;

    // 0x1429b051e: or rcx, qword ptr [rbp - 0xc0]
    rcx = t246;

    // 0x1429b0529: mov r14b, byte ptr [rbp - 1]
    r14 = t247;

    // 0x1429b052d: or r14b, sil
    r14 = t247;

    // 0x1429b0530: or rcx, qword ptr [rbp - 0xc8]
    rcx = t248;

    // 0x1429b0537: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x1429b053b: mov r15, qword ptr [rbp - 0x90]
    r15 = v6018;

    // 0x1429b055b: mov r12, rcx
    r12 = v6518;

    // 0x1429b055e: setne dl
    rdx = t249;

    // 0x1429b0561: or dl, sil
    rdx = t249;

    // 0x1429b0564: and dl, r14b
    rdx = t250;

    // 0x1429b0567: movzx edx, dl
    rdx = t251;

    // 0x1429b056a: or rdx, rbx
    rdx = v6597;

    // 0x1429b056d: imul rdx, rax
    rdx = t252;

    // 0x1429b0571: add rdx, qword ptr [rbp - 0x30]
    rdx = t253;

    // 0x1429b059b: mov r14, r9
    r14 = v6457;

    // 0x1429b05a8: add rax, rdx
    rax = v6654;

    // 0x1429b05bc: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4221;

    // 0x1429b05c3: sub rax, rcx
    rax = t254;

    // 0x1429b05cb: add rax, rcx
    rax = v6677;

    // 0x1429b05ce: sub r11, rax
    r11 = t255;

    // 0x1429b05db: add rdi, r11
    rdi = t256;

    // 0x1429b05ed: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4595;

    // 0x1429b05f1: mov rsi, rcx
    rsi = v6723;

    // 0x1429b05f4: imul rsi, r9
    rsi = t257;

    // 0x1429b05f8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4553;

    // 0x1429b05fc: add rsi, rdx
    rsi = t258;

    // 0x1429b05ff: sub rdx, rax
    rdx = t259;

    // 0x1429b0602: mov r8, rdx
    r8 = v6741;

    // 0x1429b0605: sub r8, rdi
    r8 = v6749;

    // 0x1429b0612: add r11, r8
    r11 = t260;

    // 0x1429b061a: add rdx, r10
    rdx = t261;

    // 0x1429b061d: sub rdx, rdi
    rdx = v6773;

    // 0x1429b0620: sub rdx, r11
    rdx = v6781;

    // 0x1429b062d: add r8, rdx
    r8 = t262;

    // 0x1429b0638: add rax, qword ptr [rbp - 0x78]
    rax = t263;

    // 0x1429b063c: add rax, rdi
    rax = v6811;

    // 0x1429b063f: add rax, r11
    rax = v6819;

    // 0x1429b064c: add rdx, rax
    rdx = t264;

    // 0x1429b064f: add rdx, r8
    rdx = v6837;

    // 0x1429b0664: imul rcx, rax
    rcx = t265;

    // 0x1429b0672: add rax, rcx
    rax = t266;

    // 0x1429b0675: imul rax, qword ptr [rbp - 0x10]
    rax = t267;

    // 0x1429b067a: sub rcx, rax
    rcx = t268;

    // 0x1429b067d: add r9, rcx
    r9 = t269;

    // 0x1429b0685: sub rcx, r9
    rcx = v6884;

    // 0x1429b0692: add rdx, rcx
    rdx = t270;

    // 0x1429b0699: add rsi, rax
    rsi = t271;

    // 0x1429b069c: add rsi, r9
    rsi = v6926;

    // 0x1429b069f: add rsi, rdx
    rsi = v6934;

    // 0x1429b06ac: add rax, rsi
    rax = t272;

    // 0x1429b06af: add rax, r15
    rax = t273;

    // 0x1429b06b9: pop rbp
    rbp = v2057;

    // 0x1403cbda1: mov rsp, r12
    rsp = v6577;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6207;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6333;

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
    rax = v6463;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6610;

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

    // 0x1403cbdb1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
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
    *(uint8_t*)0x7fff001fee97 = t288;
    *(uint8_t*)0x7fff001fee96 = t289;
    *(uint8_t*)0x7fff001fee95 = t290;
    *(uint8_t*)0x7fff001fee94 = t291;
    *(uint8_t*)0x7fff001fee93 = t292;
    *(uint8_t*)0x7fff001fee92 = t293;
    *(uint8_t*)0x7fff001fee91 = t294;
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
    *(uint8_t*)0x7fff001feecf = t295;
    *(uint8_t*)0x7fff001feece = t296;
    *(uint8_t*)0x7fff001feecd = t297;
    *(uint8_t*)0x7fff001feecc = t298;
    *(uint8_t*)0x7fff001feecb = t299;
    *(uint8_t*)0x7fff001feeca = t300;
    *(uint8_t*)0x7fff001feec9 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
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
    *(uint8_t*)0x7fff001fefb7 = t351;
    *(uint8_t*)0x7fff001fefb6 = t352;
    *(uint8_t*)0x7fff001fefb5 = t353;
    *(uint8_t*)0x7fff001fefb4 = t354;
    *(uint8_t*)0x7fff001fefb3 = t355;
    *(uint8_t*)0x7fff001fefb2 = t356;
    *(uint8_t*)0x7fff001fefb1 = t357;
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

    // 0x14042ce8c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14142f3b4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14142f3c5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429af9b2: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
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
    *(uint8_t*)0x7fff001fedff = 0x8c;
    *(uint8_t*)0x7fff001fedfe = 0x42;
    *(uint8_t*)0x7fff001fedfd = 0x35;
    *(uint8_t*)0x7fff001fedfc = 0xc0;
    *(uint8_t*)0x7fff001fedfb = 0x51;
    *(uint8_t*)0x7fff001fedfa = 0xf1;
    *(uint8_t*)0x7fff001fedf9 = 0xf7;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1429af9ef: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x991f6ec5da94d91;

    // 0x1429af9f2: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1429afa02: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x991f6ec5da94d92;

    // 0x1429afa0b: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2858;

    // 0x1429afa42: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xef55c7d5040b1bfb;

    // 0x1429afa45: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1429afa55: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xef55c7d5040b1bfc;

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
    *(uint8_t*)0x7fff001fee2f = 0x80;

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
    *(uint8_t*)0x7fff001fed57 = t358;
    *(uint8_t*)0x7fff001fed56 = t359;
    *(uint8_t*)0x7fff001fed55 = t360;
    *(uint8_t*)0x7fff001fed54 = t361;
    *(uint8_t*)0x7fff001fed53 = t362;
    *(uint8_t*)0x7fff001fed52 = t363;
    *(uint8_t*)0x7fff001fed51 = t364;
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
    *(uint8_t*)0x7fff001fedf0 = t365;
    *(uint32_t*)0x7fff001fedf0 = t366;

    // 0x1429afe86: cmp r9, rax
    *(bytes<0>*)<sym> = t367;

    // 0x1429afe8d: mov dword ptr [rbp - 0x3c], esi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = t368;
    *(uint32_t*)0x7fff001fedf4 = t369;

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
    *(uint8_t*)0x7fff001fee07 = t370;
    *(uint8_t*)0x7fff001fee06 = t371;
    *(uint8_t*)0x7fff001fee05 = t372;
    *(uint8_t*)0x7fff001fee04 = t373;
    *(uint8_t*)0x7fff001fee03 = t374;
    *(uint8_t*)0x7fff001fee02 = t375;
    *(uint8_t*)0x7fff001fee01 = t376;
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
    *(uint8_t*)0x7fff001feddf = t377;
    *(uint8_t*)0x7fff001fedde = t378;
    *(uint8_t*)0x7fff001feddd = t379;
    *(uint8_t*)0x7fff001feddc = t380;
    *(uint8_t*)0x7fff001feddb = t381;
    *(uint8_t*)0x7fff001fedda = t382;
    *(uint8_t*)0x7fff001fedd9 = t383;
    *(uint64_t*)0x7fff001fedd8 = v4566;

    // 0x1429aff06: mov qword ptr [rcx + r11], rdi
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v4213;

    // 0x1429aff0a: and r10d, ebx
    *(bytes<0>*)<sym> = t384;

    // 0x1429aff0d: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t385;
    *(uint8_t*)0x7fff001fee1e = t386;
    *(uint8_t*)0x7fff001fee1d = t387;
    *(uint8_t*)0x7fff001fee1c = t388;
    *(uint8_t*)0x7fff001fee1b = t389;
    *(uint8_t*)0x7fff001fee1a = t390;
    *(uint8_t*)0x7fff001fee19 = t391;
    *(uint64_t*)0x7fff001fee18 = v4595;

    // 0x1429aff79: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t392;
    *(uint8_t*)0x7fff001fed6e = t393;
    *(uint8_t*)0x7fff001fed6d = t394;
    *(uint8_t*)0x7fff001fed6c = t395;
    *(uint8_t*)0x7fff001fed6b = t396;
    *(uint8_t*)0x7fff001fed6a = t397;
    *(uint8_t*)0x7fff001fed69 = t398;
    *(uint64_t*)0x7fff001fed68 = v4724;

    // 0x1429aff97: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t399;
    *(uint8_t*)0x7fff001fed76 = t400;
    *(uint8_t*)0x7fff001fed75 = t401;
    *(uint8_t*)0x7fff001fed74 = t402;
    *(uint8_t*)0x7fff001fed73 = t403;
    *(uint8_t*)0x7fff001fed72 = t404;
    *(uint8_t*)0x7fff001fed71 = t405;
    *(uint64_t*)0x7fff001fed70 = v4762;

    // 0x1429affaf: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4790;

    // 0x1429b000b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t406;
    *(uint8_t*)0x7fff001fed7e = t407;
    *(uint8_t*)0x7fff001fed7d = t408;
    *(uint8_t*)0x7fff001fed7c = t409;
    *(uint8_t*)0x7fff001fed7b = t410;
    *(uint8_t*)0x7fff001fed7a = t411;
    *(uint8_t*)0x7fff001fed79 = t412;
    *(uint64_t*)0x7fff001fed78 = v4900;

    // 0x1429b001c: movzx ecx, cl
    *(bytes<0>*)<sym> = t413;
    *(bytes<0>*)<sym> = t414;

    // 0x1429b001f: and r8d, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x1429b0025: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v4927;

    // 0x1429b00da: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t423;
    *(uint8_t*)0x7fff001fed86 = t424;
    *(uint8_t*)0x7fff001fed85 = t425;
    *(uint8_t*)0x7fff001fed84 = t426;
    *(uint8_t*)0x7fff001fed83 = t427;
    *(uint8_t*)0x7fff001fed82 = t428;
    *(uint8_t*)0x7fff001fed81 = t429;
    *(uint64_t*)0x7fff001fed80 = v5152;

    // 0x1429b011d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t430;
    *(uint8_t*)0x7fff001fed8e = t431;
    *(uint8_t*)0x7fff001fed8d = t432;
    *(uint8_t*)0x7fff001fed8c = t433;
    *(uint8_t*)0x7fff001fed8b = t434;
    *(uint8_t*)0x7fff001fed8a = t435;
    *(uint8_t*)0x7fff001fed89 = t436;
    *(uint64_t*)0x7fff001fed88 = v5232;

    // 0x1429b0145: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5279;

    // 0x1429b0197: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t437;
    *(uint8_t*)0x7fff001fed96 = t438;
    *(uint8_t*)0x7fff001fed95 = t439;
    *(uint8_t*)0x7fff001fed94 = t440;
    *(uint8_t*)0x7fff001fed93 = t441;
    *(uint8_t*)0x7fff001fed92 = t442;
    *(uint8_t*)0x7fff001fed91 = t443;
    *(uint64_t*)0x7fff001fed90 = v5381;

    // 0x1429b01cc: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5443;

    // 0x1429b0204: cmp r10, rax
    *(bytes<0>*)<sym> = 0xce57b0b1a1969734;

    // 0x1429b02c2: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t444;
    *(uint8_t*)0x7fff001fedae = t445;
    *(uint8_t*)0x7fff001fedad = t446;
    *(uint8_t*)0x7fff001fedac = t447;
    *(uint8_t*)0x7fff001fedab = t448;
    *(uint8_t*)0x7fff001fedaa = t449;
    *(uint8_t*)0x7fff001feda9 = t450;
    *(uint64_t*)0x7fff001feda8 = v4549;

    // 0x1429b0319: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5835;

    // 0x1429b038d: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5908;

    // 0x1429b039b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t451;
    *(uint8_t*)0x7fff001feda6 = t452;
    *(uint8_t*)0x7fff001feda5 = t453;
    *(uint8_t*)0x7fff001feda4 = t454;
    *(uint8_t*)0x7fff001feda3 = t455;
    *(uint8_t*)0x7fff001feda2 = t456;
    *(uint8_t*)0x7fff001feda1 = t457;
    *(uint64_t*)0x7fff001feda0 = v6018;

    // 0x1429b03db: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x33;
    *(uint8_t*)0x7fff001fee01 = 0x45;
    *(uint64_t*)0x7fff001fee00 = v6083;

    // 0x1429b0404: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6154;

    // 0x1429b040e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6163;

    // 0x1429b043c: mov eax, dword ptr [rbp - 0x3c]
    *(bytes<0>*)<sym> = t369;

    // 0x1429b043f: or eax, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t458;

    // 0x1429b0449: or r14d, eax
    *(bytes<0>*)<sym> = t459;

    // 0x1429b0452: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
    *(uint64_t*)0x7fff001fee20 = v6039;

    // 0x1429b0456: or r14d, r15d
    *(bytes<0>*)<sym> = t467;

    // 0x1429b0459: movzx edx, sil
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x1429b045d: and r14d, edx
    *(bytes<0>*)<sym> = t470;

    // 0x1429b0542: mov qword ptr [rcx], r15
    *(uint8_t*)0x7fff001fee47 = t471;
    *(uint8_t*)0x7fff001fee46 = t472;
    *(uint8_t*)0x7fff001fee45 = t473;
    *(uint8_t*)0x7fff001fee44 = t474;
    *(uint8_t*)0x7fff001fee43 = t475;
    *(uint8_t*)0x7fff001fee42 = t476;
    *(uint8_t*)0x7fff001fee41 = t477;
    *(uint64_t*)0x7fff001fee40 = v6520;

    // 0x1429b0545: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t478;
    *(uint8_t*)0x7fff001fee4e = t479;
    *(uint8_t*)0x7fff001fee4d = t480;
    *(uint8_t*)0x7fff001fee4c = t481;
    *(uint8_t*)0x7fff001fee4b = t482;
    *(uint8_t*)0x7fff001fee4a = t483;
    *(uint8_t*)0x7fff001fee49 = t484;
    *(uint64_t*)0x7fff001fee48 = v6207;

    // 0x1429b0549: mov qword ptr [rcx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t485;
    *(uint8_t*)0x7fff001fee76 = t486;
    *(uint8_t*)0x7fff001fee75 = t487;
    *(uint8_t*)0x7fff001fee74 = t488;
    *(uint8_t*)0x7fff001fee73 = t489;
    *(uint8_t*)0x7fff001fee72 = t490;
    *(uint8_t*)0x7fff001fee71 = t491;
    *(uint64_t*)0x7fff001fee70 = v6333;

    // 0x1429b054d: mov qword ptr [rcx + 0xa8], r12
    *(uint8_t*)0x7fff001feeef = t492;
    *(uint8_t*)0x7fff001feeee = t493;
    *(uint8_t*)0x7fff001feeed = t494;
    *(uint8_t*)0x7fff001feeec = t495;
    *(uint8_t*)0x7fff001feeeb = t496;
    *(uint8_t*)0x7fff001feeea = t497;
    *(uint8_t*)0x7fff001feee9 = t498;
    *(uint64_t*)0x7fff001feee8 = v6353;

    // 0x1429b0554: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t499;
    *(uint8_t*)0x7fff001fef36 = t500;
    *(uint8_t*)0x7fff001fef35 = t501;
    *(uint8_t*)0x7fff001fef34 = t502;
    *(uint8_t*)0x7fff001fef33 = t503;
    *(uint8_t*)0x7fff001fef32 = t504;
    *(uint8_t*)0x7fff001fef31 = t505;
    *(uint64_t*)0x7fff001fef30 = v6463;

    // 0x1429b0567: movzx edx, dl
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x1429b0575: mov qword ptr [rcx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t508;
    *(uint8_t*)0x7fff001fef46 = t509;
    *(uint8_t*)0x7fff001fef45 = t510;
    *(uint8_t*)0x7fff001fef44 = t511;
    *(uint8_t*)0x7fff001fef43 = t512;
    *(uint8_t*)0x7fff001fef42 = t513;
    *(uint8_t*)0x7fff001fef41 = t514;
    *(uint64_t*)0x7fff001fef40 = v6610;

    // 0x1429b05ab: mov qword ptr [rcx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x66;
    *(uint8_t*)0x7fff001fefde = 0xf9;
    *(uint8_t*)0x7fff001fefdd = 0x16;
    *(uint8_t*)0x7fff001fefdc = 0x3c;
    *(uint8_t*)0x7fff001fefdb = 0xad;
    *(uint8_t*)0x7fff001fefda = 0x56;
    *(uint8_t*)0x7fff001fefd9 = 0x88;
    *(uint64_t*)0x7fff001fefd8 = v6656;

    // 0x1429b0652: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t515;
    *(uint8_t*)0x7fff001fefe6 = t516;
    *(uint8_t*)0x7fff001fefe5 = t517;
    *(uint8_t*)0x7fff001fefe4 = t518;
    *(uint8_t*)0x7fff001fefe3 = t519;
    *(uint8_t*)0x7fff001fefe2 = t520;
    *(uint8_t*)0x7fff001fefe1 = t521;
    *(uint64_t*)0x7fff001fefe0 = v6845;

    // 0x1403cbda4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xbd;
    *(uint64_t*)0x7fff001fee38 = 0x1403cbda9;

    // 0x1403cbdb1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xbd;
    *(uint64_t*)0x7fff001feff8 = 0x1403cbdb5;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t522;
    *(uint8_t*)0xfe35733f51df717f = t522;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t523;
    *(uint8_t*)0xfe35733f51df717f = t523;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t524;
    *(uint8_t*)0xfe35733f51df717f = t524;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t525;
    *(uint8_t*)0xfe35733f51df717f = t525;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t526;
    *(uint8_t*)0xfe35733f51df717f = t526;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t527;
    *(uint8_t*)0xfe35733f51df717f = t527;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t528;
    *(uint8_t*)0xfe35733f51df717f = t528;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t529;
    *(uint8_t*)0xfe35733f51df717f = t529;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t530;
    *(uint8_t*)0xfe35733f51df717f = t530;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t531;
    *(uint8_t*)0xfe35733f51df717f = t531;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t532;
    *(uint8_t*)0xfe35733f51df717f = t532;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t533;
    *(uint8_t*)0xfe35733f51df717f = t533;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t534;
    *(uint8_t*)0xfe35733f51df717f = t534;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t535;
    *(uint8_t*)0xfe35733f51df717f = t535;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t536;
    *(uint8_t*)0xfe35733f51df717f = t536;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t537;
    *(uint8_t*)0xfe35733f51df717f = t537;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t538;
    *(uint8_t*)0xfe35733f51df717f = t538;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t539;
    *(uint8_t*)0xfe35733f51df717f = t539;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t540;
    *(uint8_t*)0xfe35733f51df717f = t540;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t541;
    *(uint8_t*)0xfe35733f51df717f = t541;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t542;
    *(uint8_t*)0xfe35733f51df717f = t542;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t543;
    *(uint8_t*)0xfe35733f51df717f = t543;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t544;
    *(uint8_t*)0xfe35733f51df717f = t544;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t545;
    *(uint8_t*)0xfe35733f51df717f = t545;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t546;
    *(uint8_t*)0xfe35733f51df717f = t546;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t547;
    *(uint8_t*)0xfe35733f51df717f = t547;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t548;
    *(uint8_t*)0xfe35733f51df717f = t548;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t549;
    *(uint8_t*)0xfe35733f51df717f = t549;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t550;
    *(uint8_t*)0xfe35733f51df717f = t550;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t551;
    *(uint8_t*)0xfe35733f51df717f = t551;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t552;
    *(uint8_t*)0xfe35733f51df717f = t552;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t553;
    *(uint8_t*)0xfe35733f51df717f = t553;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t554;
    *(uint8_t*)0xfe35733f51df717f = t554;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t555;
    *(uint8_t*)0xfe35733f51df717f = t555;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t556;
    *(uint8_t*)0xfe35733f51df717f = t556;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t557;
    *(uint8_t*)0xfe35733f51df717f = t557;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t558;
    *(uint8_t*)0xfe35733f51df717f = t558;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t559;
    *(uint8_t*)0xfe35733f51df717f = t559;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t560;
    *(uint8_t*)0xfe35733f51df717f = t560;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t561;
    *(uint8_t*)0xfe35733f51df717f = t561;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t562;
    *(uint8_t*)0xfe35733f51df717f = t562;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t563;
    *(uint8_t*)0xfe35733f51df717f = t563;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t564;
    *(uint8_t*)0xfe35733f51df717f = t564;
```
