# Devirtualized pseudocode — chain driver_1403c1bb9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c1bb9` |
| seed | `0xd27985c4a9f6dbcd` |
| insns_emulated | `3258` |
| expected_insns | `876` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fada` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 843 |
| raw mem_writes | 5630 |
| stmts after lifting | 1917 |
| constant-only writes before fold | 954 |
| constant-only writes after fold  | 954 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 459 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.08 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fadc
```

## CSE common sub-expressions

```
    t1 = (v4241 ^ v4239)
    t2 = (v4243 * v4239)
    t3 = (v4254 >> 0x3c)
    t4 = (v4263 >> 0x20)
    t5 = (v4265 >> (zext<64>(extract<7:0>(v4256)) & 0x3f))
    t6 = (v4272 ^ v4250)
    t7 = (v4288 ^ v4286)
    t8 = (v4292 * v4286)
    t9 = (v4303 >> 0x3c)
   t10 = (v4312 >> 0x20)
   t11 = (v4314 >> (zext<64>(extract<7:0>(v4305)) & 0x3f))
   t12 = (v4279 * v4239)
   t13 = (v4321 ^ v4299)
   t14 = (v4332 * v4286)
   t15 = (v4339 ^ v4328)
   t16 = (v4352 ^ v4350)
   t17 = (v4354 * v4350)
   t18 = (v4365 >> 0x3c)
   t19 = (v4374 >> 0x20)
   t20 = (v4376 >> (zext<64>(extract<7:0>(v4367)) & 0x3f))
   t21 = (v4390 + v4343)
   t22 = (v4383 ^ v4361)
   t23 = (v4400 * v4350)
   t24 = (v4407 ^ v4328)
   t25 = (v4418 ^ v4411)
   t26 = (v4429 ^ v4427)
   t27 = (v4431 * v4427)
   t28 = (v4442 >> 0x3c)
   t29 = (v4451 >> 0x20)
   t30 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
   t31 = (v4460 ^ v4438)
   t32 = (v4467 * v4427)
   t33 = (v4474 ^ v4328)
   t34 = (v4485 ^ v4478)
   t35 = (v4487 | v4420)
   t36 = concat(0x0, ((v4506 == 1) ? 0x1 : 0x0))
   t37 = (v4512 ^ v4510)
   t38 = (v4514 * v4510)
   t39 = (v4525 >> 0x3c)
   t40 = (v4534 >> 0x20)
   t41 = (v4536 >> (zext<64>(extract<7:0>(v4527)) & 0x3f))
   t42 = (v4543 ^ v4521)
   t43 = (v4550 * v4510)
   t44 = (v4557 ^ v4328)
   t45 = concat(0x0, ((v4583 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4587)
   t47 = (v4588 * v4392)
   t48 = (v4603 ^ v4599)
   t49 = (v4605 * v4599)
   t50 = (v4616 >> 0x3c)
   t51 = (v4625 >> 0x20)
   t52 = (v4627 >> (zext<64>(extract<7:0>(v4618)) & 0x3f))
   t53 = (v4643 ^ v4641)
   t54 = (v4645 * v4641)
   t55 = (v4656 >> 0x3c)
   t56 = (v4665 >> 0x20)
   t57 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t58 = (v4634 ^ v4612)
   t59 = (v4681 * v4599)
   t60 = (v4674 ^ v4652)
   t61 = (v4692 * v4641)
   t62 = (v4688 ^ v4699)
   t63 = (v4710 ^ v4703)
   t64 = (v4721 ^ v4719)
   t65 = (v4723 * v4719)
   t66 = (v4734 >> 0x3c)
   t67 = (v4743 >> 0x20)
   t68 = (v4745 >> (zext<64>(extract<7:0>(v4736)) & 0x3f))
   t69 = (v4752 ^ v4730)
   t70 = (v4759 * v4719)
   t71 = (v4766 ^ v4699)
   t72 = (v4777 ^ v4770)
   t73 = (v4788 ^ v4786)
   t74 = (v4790 * v4786)
   t75 = (v4801 >> 0x3c)
   t76 = (v4810 >> 0x20)
   t77 = (v4812 >> (zext<64>(extract<7:0>(v4803)) & 0x3f))
   t78 = (v4779 | v4712)
   t79 = (v4819 ^ v4797)
   t80 = (v4833 * v4786)
   t81 = (v4840 ^ v4699)
   t82 = (v4851 ^ v4844)
   t83 = (v4884 - v4595)
   t84 = (v4853 | v4826)
   t85 = concat(0x0, ((v4910 == 1) ? 0x1 : 0x0))
   t86 = (v4916 ^ v4914)
   t87 = (v4918 * v4914)
   t88 = (v4929 >> 0x3c)
   t89 = (v4938 >> 0x20)
   t90 = (v4940 >> (zext<64>(extract<7:0>(v4931)) & 0x3f))
   t91 = (v4947 ^ v4925)
   t92 = (v4954 * v4914)
   t93 = (v4961 ^ v4699)
   t94 = (v4894 + v4595)
   t95 = (v4965 - v4972)
   t96 = (v4988 + v4980)
   t97 = zext<?>(v5002)
   t98 = (v4990 * v5003)
   t99 = (v5099 + v4972)
  t100 = (v5111 - v5103)
  t101 = (v5123 ^ v5121)
  t102 = (v5125 * v5121)
  t103 = (v5136 >> 0x3c)
  t104 = (v5145 >> 0x20)
  t105 = (v5147 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
  t106 = (v5161 + v5113)
  t107 = (v5154 ^ v5132)
  t108 = (v5171 * v5121)
  t109 = (v5184 ^ v5182)
  t110 = (v5186 * v5182)
  t111 = (v5197 >> 0x3c)
  t112 = (v5206 >> 0x20)
  t113 = (v5208 >> (zext<64>(extract<7:0>(v5199)) & 0x3f))
  t114 = (v5215 ^ v5193)
  t115 = (v5222 * v5182)
  t116 = (v5229 ^ v5178)
  t117 = (v5240 ^ v5233)
  t118 = (v5251 ^ v5249)
  t119 = (v5253 * v5249)
  t120 = (v5264 >> 0x3c)
  t121 = (v5273 >> 0x20)
  t122 = (v5275 >> (zext<64>(extract<7:0>(v5266)) & 0x3f))
  t123 = (v5282 ^ v5260)
  t124 = (v5289 * v5249)
  t125 = (v5296 ^ v5178)
  t126 = (v5307 ^ v5300)
  t127 = (v5103 + v5316)
  t128 = (v5333 - v5331)
  t129 = (v5309 | v5242)
  t130 = concat(0x0, ((v5365 == 1) ? 0x1 : 0x0))
  t131 = concat(0x0, (((v5365 == 1) ? 0x1 : 0x0) & 0x1))
  t132 = (v5378 ^ v5376)
  t133 = (v5380 * v5376)
  t134 = (v5391 >> 0x3c)
  t135 = (v5400 >> 0x20)
  t136 = (v5402 >> (zext<64>(extract<7:0>(v5393)) & 0x3f))
  t137 = (v5409 ^ v5387)
  t138 = (v5416 * v5376)
  t139 = (v5423 ^ v5178)
  t140 = concat(0x0, ((v5449 == 1) ? 0x1 : 0x0))
  t141 = (v5455 ^ v5453)
  t142 = (v5457 * v5453)
  t143 = (v5468 >> 0x3c)
  t144 = (v5477 >> 0x20)
  t145 = (v5479 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
  t146 = zext<?>(v5494)
  t147 = zext<?>(v5497)
  t148 = (v5486 ^ v5464)
  t149 = (v5505 * v5453)
  t150 = (v5512 ^ v5178)
  t151 = (v5534 - v5103)
  t152 = (v5536 - v5316)
  t153 = (v5544 - v5356)
  t154 = (v5560 + v5552)
  t155 = (v5331 + v3933)
  t156 = (v5570 + v5356)
  t157 = (v5586 + v5578)
  t158 = (v5562 * v5498)
  t159 = (v5588 + v5596)
  t160 = (v5673 * v5690)
  t161 = (v5711 * v5709)
  t162 = (v5713 - v5701)
  t163 = (v5742 - v5701)
  t164 = (v5709 * v4290)
  t165 = (v5752 - v5701)
  t166 = (v5701 + v5725)
  t167 = (v5744 - v5725)
  t168 = (v5756 - v5725)
  t169 = (v5764 + v5790)
  t170 = (v5780 - v5790)
  t171 = (v5802 * v5600)
  t172 = (v5810 + v5794)
  t173 = zext<?>(v5826)
  t174 = zext<?>(v5829)
  t175 = zext<?>(v5837)
  t176 = zext<?>(v5840)
  t177 = zext<?>(v5848)
  t178 = zext<?>(v5857)
  t179 = zext<?>(v5860)
  t180 = zext<?>(v5868)
  t181 = zext<?>(v5877)
  t182 = zext<?>(v5880)
  t183 = zext<?>(v5889)
  t184 = (v5897 >> 0x17)
  t185 = zext<?>(v5906)
  t186 = zext<?>(v5909)
  t187 = (v5917 >> 0x16)
  t188 = zext<?>(v5926)
  t189 = concat(0x0, (((~(v5943) & ~(v5947)) == 1) ? 0x1 : 0x0))
  t190 = zext<?>(v5959)
  t191 = zext<?>(v5970)
  t192 = zext<?>(v5979)
  t193 = (v5980 << 0x17)
  t194 = (v5890 | v5990)
  t195 = zext<?>(v6004)
  t196 = zext<?>(v6012)
  t197 = (v6020 >> 0x2e)
  t198 = (v6029 >> 0x2d)
  t199 = zext<?>(v6038)
  t200 = concat(0x0, (((~(v6055) & ~(v6059)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v6063)
  t202 = zext<?>(v6072)
  t203 = concat(0x0, ((v6093 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v6097)
  t205 = zext<?>(v6105)
  t206 = zext<?>(v6113)
  t207 = zext<?>(v6145)
  t208 = zext<?>(v6167)
  t209 = zext<?>(v6176)
  t210 = (v6177 << 0x2e)
  t211 = (v5997 & v6192)
  t212 = (v6194 | v6185)
  t213 = (v6208 | v6212)
  t214 = (v6214 | v5690)
  t215 = (v6221 | v5729)
  t216 = (v6248 - v6201)
  t217 = (v6250 * v6230)
  t218 = (v6258 + v6201)
  t219 = (v6201 - v6283)
  t220 = (v5824 - v6283)
  t221 = (v6283 + v6295)
  t222 = (v6299 - v6295)
  t223 = (v6339 * v6341)
  t224 = (v6341 | v6210)
  t225 = (v6347 | v6212)
  t226 = (v6354 | v6228)
  t227 = (v6315 * v6361)
  t228 = (v6368 + v6307)
  t229 = (v6458 * v6460)
  t230 = (v6474 * v5690)
  t231 = (v6480 - v6476)
  t232 = (v6466 - v6476)
  t233 = (v6488 + v6514)
  t234 = (v6504 - v6514)
  t235 = (v6496 - v6514)
  t236 = (v6518 + v6542)
  t237 = (v6534 - v6542)
  t238 = (v6554 * v6212)
  t239 = (v6562 + v6546)
  t240 = (v6724 * v5690)
  t241 = (v6732 + v6587)
  t242 = (v6746 - v6736)
  t243 = (v6758 + v6750)
  t244 = (v6768 + v6736)
  t245 = (v6722 - v6772)
  t246 = (v6780 + v6788)
  t247 = (v6792 + v6780)
  t248 = (v6796 - v6806)
  t249 = (v6806 + v6772)
  t250 = (v6826 + v6818)
  t251 = (v6810 * v6212)
  t252 = (v6828 + v6836)
  t253 = (v6865 * v6230)
  t254 = (v6896 * v6898)
  t255 = (v5690 * v6906)
  t256 = (v6918 - v6914)
  t257 = (v6906 - v6914)
  t258 = (v6333 - v6343)
  t259 = (v6944 + v6952)
  t260 = (v6926 + v6962)
  t261 = (v6936 - v6962)
  t262 = (v6928 - v6962)
  t263 = (v6966 + v6990)
  t264 = (v6982 - v6990)
  t265 = (v7002 * v6212)
  t266 = (v7010 + v6994)
  t267 = (v7035 - v7033)
  t268 = (v7045 + v7037)
  t269 = (v7047 * v6212)
  t270 = (v7067 + v7075)
  t271 = (v6944 - v6958)
  t272 = (v6337 + v7104)
  t273 = (v7104 - v7120)
  t274 = (v7124 + v6952)
  t275 = (v7132 * v6212)
  t276 = (v7144 + v6343)
  t277 = (v7152 + v6958)
  t278 = (v7160 + v7120)
  t279 = (v7168 + v7140)
  t280 = (v7184 + v7176)
  t281 = (v7186 + v5613)
  t282 = extract<63:56>(v2048)
  t283 = extract<55:48>(v2048)
  t284 = extract<47:40>(v2048)
  t285 = extract<39:32>(v2048)
  t286 = extract<31:24>(v2048)
  t287 = extract<23:16>(v2048)
  t288 = extract<15:8>(v2048)
  t289 = extract<63:56>(v2050)
  t290 = extract<55:48>(v2050)
  t291 = extract<47:40>(v2050)
  t292 = extract<39:32>(v2050)
  t293 = extract<31:24>(v2050)
  t294 = extract<23:16>(v2050)
  t295 = extract<15:8>(v2050)
  t296 = extract<63:56>(v2054)
  t297 = extract<55:48>(v2054)
  t298 = extract<47:40>(v2054)
  t299 = extract<39:32>(v2054)
  t300 = extract<31:24>(v2054)
  t301 = extract<23:16>(v2054)
  t302 = extract<15:8>(v2054)
  t303 = extract<63:56>(v2058)
  t304 = extract<55:48>(v2058)
  t305 = extract<47:40>(v2058)
  t306 = extract<39:32>(v2058)
  t307 = extract<31:24>(v2058)
  t308 = extract<23:16>(v2058)
  t309 = extract<15:8>(v2058)
  t310 = extract<63:56>(v2056)
  t311 = extract<55:48>(v2056)
  t312 = extract<47:40>(v2056)
  t313 = extract<39:32>(v2056)
  t314 = extract<31:24>(v2056)
  t315 = extract<23:16>(v2056)
  t316 = extract<15:8>(v2056)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2053)
  t325 = extract<55:48>(v2053)
  t326 = extract<47:40>(v2053)
  t327 = extract<39:32>(v2053)
  t328 = extract<31:24>(v2053)
  t329 = extract<23:16>(v2053)
  t330 = extract<15:8>(v2053)
  t331 = extract<63:56>(v2055)
  t332 = extract<55:48>(v2055)
  t333 = extract<47:40>(v2055)
  t334 = extract<39:32>(v2055)
  t335 = extract<31:24>(v2055)
  t336 = extract<23:16>(v2055)
  t337 = extract<15:8>(v2055)
  t338 = extract<63:56>(v2057)
  t339 = extract<55:48>(v2057)
  t340 = extract<47:40>(v2057)
  t341 = extract<39:32>(v2057)
  t342 = extract<31:24>(v2057)
  t343 = extract<23:16>(v2057)
  t344 = extract<15:8>(v2057)
  t345 = extract<63:56>(v2403)
  t346 = extract<55:48>(v2403)
  t347 = extract<47:40>(v2403)
  t348 = extract<39:32>(v2403)
  t349 = extract<31:24>(v2403)
  t350 = extract<23:16>(v2403)
  t351 = extract<15:8>(v2403)
  t352 = extract<63:56>(v2059)
  t353 = extract<55:48>(v2059)
  t354 = extract<47:40>(v2059)
  t355 = extract<39:32>(v2059)
  t356 = extract<31:24>(v2059)
  t357 = extract<23:16>(v2059)
  t358 = extract<15:8>(v2059)
  t359 = extract<63:56>(v2049)
  t360 = extract<55:48>(v2049)
  t361 = extract<47:40>(v2049)
  t362 = extract<39:32>(v2049)
  t363 = extract<31:24>(v2049)
  t364 = extract<23:16>(v2049)
  t365 = extract<15:8>(v2049)
  t366 = extract<63:56>(v3946)
  t367 = extract<55:48>(v3946)
  t368 = extract<47:40>(v3946)
  t369 = extract<39:32>(v3946)
  t370 = extract<31:24>(v3946)
  t371 = extract<23:16>(v3946)
  t372 = extract<15:8>(v3946)
  t373 = extract<63:56>(v3959)
  t374 = extract<55:48>(v3959)
  t375 = extract<47:40>(v3959)
  t376 = extract<39:32>(v3959)
  t377 = extract<31:24>(v3959)
  t378 = extract<23:16>(v3959)
  t379 = extract<15:8>(v3959)
  t380 = extract<63:56>(v3972)
  t381 = extract<55:48>(v3972)
  t382 = extract<47:40>(v3972)
  t383 = extract<39:32>(v3972)
  t384 = extract<31:24>(v3972)
  t385 = extract<23:16>(v3972)
  t386 = extract<15:8>(v3972)
  t387 = extract<63:56>(v3985)
  t388 = extract<55:48>(v3985)
  t389 = extract<47:40>(v3985)
  t390 = extract<39:32>(v3985)
  t391 = extract<31:24>(v3985)
  t392 = extract<23:16>(v3985)
  t393 = extract<15:8>(v3985)
  t394 = extract<63:56>(v4000)
  t395 = extract<55:48>(v4000)
  t396 = extract<47:40>(v4000)
  t397 = extract<39:32>(v4000)
  t398 = extract<31:24>(v4000)
  t399 = extract<23:16>(v4000)
  t400 = extract<15:8>(v4000)
  t401 = (v4561 - v4568)
  t402 = (extract<31:0>(v4585) & extract<31:0>(v4508))
  t403 = (extract<31:0>(v4998) & 0x1)
  t404 = extract<63:56>(v5003)
  t405 = extract<55:48>(v5003)
  t406 = extract<47:40>(v5003)
  t407 = extract<39:32>(v5003)
  t408 = extract<31:24>(v5002)
  t409 = extract<23:16>(v5002)
  t410 = extract<15:8>(v5002)
  t411 = (v5427 - v5434)
  t412 = (((v5365 == 1) ? 0x1 : 0x0) & 0x1)
  t413 = zext<?>(v5493)
  t414 = (extract<31:0>(v5451) & v5494)
  t415 = extract<63:56>(v5516)
  t416 = extract<55:48>(v5516)
  t417 = extract<47:40>(v5516)
  t418 = extract<39:32>(v5516)
  t419 = extract<31:24>(v5516)
  t420 = extract<23:16>(v5516)
  t421 = extract<15:8>(v5516)
  t422 = extract<63:56>(v5498)
  t423 = extract<55:48>(v5498)
  t424 = extract<47:40>(v5498)
  t425 = extract<39:32>(v5498)
  t426 = extract<31:24>(v5497)
  t427 = extract<23:16>(v5497)
  t428 = extract<15:8>(v5497)
  t429 = extract<63:56>(v5613)
  t430 = extract<55:48>(v5613)
  t431 = extract<47:40>(v5613)
  t432 = extract<39:32>(v5613)
  t433 = extract<31:24>(v5613)
  t434 = extract<23:16>(v5613)
  t435 = extract<15:8>(v5613)
  t436 = extract<63:56>(v4290)
  t437 = extract<55:48>(v4290)
  t438 = extract<47:40>(v4290)
  t439 = extract<39:32>(v4290)
  t440 = extract<31:24>(v4290)
  t441 = extract<23:16>(v4290)
  t442 = extract<15:8>(v4290)
  t443 = extract<31:0>(v5824)
  t444 = (v5826 & 0x7fffff)
  t445 = (v5837 & 0x230344)
  t446 = (v5840 + v5840)
  t447 = extract<31:0>((0x630344 + v5824))
  t448 = (v5857 & 0x7fffff)
  t449 = -(v5848)
  t450 = extract<31:0>((v5824 + v5869))
  t451 = (v5877 + 0x630344)
  t452 = (v5880 & 0x7fffff)
  t453 = extract<31:0>(v5899)
  t454 = (v5906 & 0x7fffff)
  t455 = (extract<31:0>(v5919) & 0x6ac4a9)
  t456 = (v5889 - v5860)
  t457 = (v5860 - v5829)
  t458 = ((extract<31:0>(v5899) + 0x756254) + zext<?>(v5953))
  t459 = (v5959 - v5926)
  t460 = (v5970 - extract<31:0>(v5949))
  t461 = (v5979 & 0x7fffff)
  t462 = (v5959 & 0x7fffff)
  t463 = (extract<31:0>(v6031) & 0x5fa1)
  t464 = (v6004 - v6012)
  t465 = (v5926 + extract<31:0>(v5949))
  t466 = -(v6063)
  t467 = (v6072 & 0x7fffff)
  t468 = (extract<31:0>(v6095) & extract<31:0>(v5949))
  t469 = (v6097 | extract<31:0>(v6061))
  t470 = (v6105 + v6038)
  t471 = (v6012 - v5909)
  t472 = extract<63:56>(v6132)
  t473 = extract<55:48>(v6132)
  t474 = extract<47:40>(v6132)
  t475 = extract<39:32>(v6132)
  t476 = extract<31:24>(v6132)
  t477 = extract<23:16>(v6132)
  t478 = extract<15:8>(v6132)
  t479 = (extract<31:0>(v6022) + zext<?>(v6124))
  t480 = extract<63:56>(v5814)
  t481 = extract<55:48>(v5814)
  t482 = extract<47:40>(v5814)
  t483 = extract<39:32>(v5814)
  t484 = extract<31:24>(v5814)
  t485 = extract<23:16>(v5814)
  t486 = extract<15:8>(v5814)
  t487 = (v6145 - v6113)
  t488 = (v6167 + 0x22fd0)
  t489 = extract<63:56>(v6230)
  t490 = extract<55:48>(v6230)
  t491 = extract<47:40>(v6230)
  t492 = extract<39:32>(v6230)
  t493 = extract<31:24>(v6230)
  t494 = extract<23:16>(v6230)
  t495 = extract<15:8>(v6230)
  t496 = extract<63:56>(v6262)
  t497 = extract<55:48>(v6262)
  t498 = extract<47:40>(v6262)
  t499 = extract<39:32>(v6262)
  t500 = extract<31:24>(v6262)
  t501 = extract<23:16>(v6262)
  t502 = extract<15:8>(v6262)
  t503 = extract<63:56>(v6372)
  t504 = extract<55:48>(v6372)
  t505 = extract<47:40>(v6372)
  t506 = extract<39:32>(v6372)
  t507 = extract<31:24>(v6372)
  t508 = extract<23:16>(v6372)
  t509 = extract<15:8>(v6372)
  t510 = extract<63:56>(v6566)
  t511 = extract<55:48>(v6566)
  t512 = extract<47:40>(v6566)
  t513 = extract<39:32>(v6566)
  t514 = extract<31:24>(v6566)
  t515 = extract<23:16>(v6566)
  t516 = extract<15:8>(v6566)
  t517 = extract<63:56>(v6840)
  t518 = extract<55:48>(v6840)
  t519 = extract<47:40>(v6840)
  t520 = extract<39:32>(v6840)
  t521 = extract<31:24>(v6840)
  t522 = extract<23:16>(v6840)
  t523 = extract<15:8>(v6840)
  t524 = extract<63:56>(v6877)
  t525 = extract<55:48>(v6877)
  t526 = extract<47:40>(v6877)
  t527 = extract<39:32>(v6877)
  t528 = extract<31:24>(v6877)
  t529 = extract<23:16>(v6877)
  t530 = extract<15:8>(v6877)
  t531 = extract<63:56>(v7014)
  t532 = extract<55:48>(v7014)
  t533 = extract<47:40>(v7014)
  t534 = extract<39:32>(v7014)
  t535 = extract<31:24>(v7014)
  t536 = extract<23:16>(v7014)
  t537 = extract<15:8>(v7014)
  t538 = extract<63:56>(v7079)
  t539 = extract<55:48>(v7079)
  t540 = extract<47:40>(v7079)
  t541 = extract<39:32>(v7079)
  t542 = extract<31:24>(v7079)
  t543 = extract<23:16>(v7079)
  t544 = extract<15:8>(v7079)
  t545 = extract<7:0>(v7260)
  t546 = (0x2 * extract<7:0>(v7260))
  t547 = (0x3 * extract<7:0>(v7260))
  t548 = (0x4 * extract<7:0>(v7260))
  t549 = (0x5 * extract<7:0>(v7260))
  t550 = (0x6 * extract<7:0>(v7260))
  t551 = (0x7 * extract<7:0>(v7260))
  t552 = (0x8 * extract<7:0>(v7260))
  t553 = (0x9 * extract<7:0>(v7260))
  t554 = (0xa * extract<7:0>(v7260))
  t555 = (0xb * extract<7:0>(v7260))
  t556 = (0xc * extract<7:0>(v7260))
  t557 = (0xd * extract<7:0>(v7260))
  t558 = (0xe * extract<7:0>(v7260))
  t559 = (0xf * extract<7:0>(v7260))
  t560 = (0x10 * extract<7:0>(v7260))
  t561 = (0x11 * extract<7:0>(v7260))
  t562 = (0x12 * extract<7:0>(v7260))
  t563 = (0x13 * extract<7:0>(v7260))
  t564 = (0x14 * extract<7:0>(v7260))
  t565 = (0x15 * extract<7:0>(v7260))
  t566 = (0x16 * extract<7:0>(v7260))
  t567 = (0x17 * extract<7:0>(v7260))
  t568 = (0x18 * extract<7:0>(v7260))
  t569 = (0x19 * extract<7:0>(v7260))
  t570 = (0x1a * extract<7:0>(v7260))
  t571 = (0x1b * extract<7:0>(v7260))
  t572 = (0x1c * extract<7:0>(v7260))
  t573 = (0x1d * extract<7:0>(v7260))
  t574 = (0x1e * extract<7:0>(v7260))
  t575 = (0x1f * extract<7:0>(v7260))
  t576 = (0x20 * extract<7:0>(v7260))
  t577 = (0x21 * extract<7:0>(v7260))
  t578 = (0x22 * extract<7:0>(v7260))
  t579 = (0x23 * extract<7:0>(v7260))
  t580 = (0x24 * extract<7:0>(v7260))
  t581 = (0x25 * extract<7:0>(v7260))
  t582 = (0x26 * extract<7:0>(v7260))
  t583 = (0x27 * extract<7:0>(v7260))
  t584 = (0x28 * extract<7:0>(v7260))
  t585 = (0x29 * extract<7:0>(v7260))
  t586 = (0x2a * extract<7:0>(v7260))
  t587 = (0x2b * extract<7:0>(v7260))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140085e6a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14296a9f4: mov rbp, rsp
    rbp = v2783;

    // 0x14296a9fe: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14296aa06: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14296aa12: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x14296aa38: mov rdx, rcx
    rdx = v2842;

    // 0x14296aa3b: mov rsi, rcx
    rsi = v2842;

    // 0x14296aa3e: xor rdx, rax
    rdx = v2844;

    // 0x14296aa45: mov rcx, rdx
    rcx = v2857;

    // 0x14296aa4c: mov r8, rdx
    r8 = v2857;

    // 0x14296aa64: mov r11, r8
    r11 = v2895;

    // 0x14296aa71: mov rdx, rsi
    rdx = v2848;

    // 0x14296aa74: mov r10, rsi
    r10 = v2848;

    // 0x14296aa77: xor rdx, rax
    rdx = v2901;

    // 0x14296aa7e: mov rcx, rdx
    rcx = v2914;

    // 0x14296aa85: mov r8, rdx
    r8 = v2914;

    // 0x14296aa99: mov r15, r11
    r15 = v2899;

    // 0x14296aab3: mov rax, r10
    rax = v2905;

    // 0x14296aab6: mov r11, r10
    r11 = v2905;

    // 0x14296aabd: xor rax, rdx
    rax = v2972;

    // 0x14296aac4: mov rcx, rax
    rcx = v2996;

    // 0x14296aacb: mov r8, rax
    r8 = v2996;

    // 0x14296aad5: mov r10, r9
    r10 = v2886;

    // 0x14296ab05: or rcx, rsi
    rcx = v2965;

    // 0x14296ab15: mov r8, r11
    r8 = v2976;

    // 0x14296ab18: xor r8, rsi
    r8 = v3099;

    // 0x14296ab1f: mov rcx, r8
    rcx = v3110;

    // 0x14296ab26: mov r11, r8
    r11 = v3110;

    // 0x14296ab56: imul rcx, rsi
    rcx = v3167;

    // 0x14296abbb: imul rax, rcx
    rax = v3278;

    // 0x14296abd3: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x14296abd7: mov r15, qword ptr [rax + 0xc0]
    r15 = v2390;

    // 0x14296abf2: imul rdx, rsi
    rdx = v3367;

    // 0x14296ac09: imul rax, rcx
    rax = v3389;

    // 0x14296ac34: imul r9, rsi
    r9 = v3455;

    // 0x14296ac3b: imul rax, rcx
    rax = v3486;

    // 0x14296ac7f: imul rcx, rsi
    rcx = v3541;

    // 0x14296ac93: mov rsi, r13
    rsi = v2820;

    // 0x14296ac9d: imul rdx, r14
    rdx = v3581;

    // 0x14296acbd: mov r9, qword ptr [rbp - 0x68]
    r9 = v2807;

    // 0x14296acc1: mov r15, r9
    r15 = v3662;

    // 0x14296acc7: mov rcx, r9
    rcx = v3662;

    // 0x14296acd8: mov rdi, rdx
    rdi = v3689;

    // 0x14296ace6: mov r14, r8
    r14 = v3702;

    // 0x14296acf8: add r14, rax
    r14 = v3715;

    // 0x14296acfb: mov r10, r14
    r10 = v3730;

    // 0x14296acfe: add r14, rdi
    r14 = v3695;

    // 0x14296ad0e: add rax, rax
    rax = v3750;

    // 0x14296ad1b: lea r13, [r14 + rdi]
    r13 = v3765;

    // 0x14296ad1f: mov rdi, r13
    rdi = v3767;

    // 0x14296ad22: sub r13, rax
    r13 = v3767;

    // 0x14296ad50: mov r15, qword ptr [rbp - 0x30]
    r15 = v3201;

    // 0x14296ad54: imul r11, r15
    r11 = v3652;

    // 0x14296ad82: mov rsi, rdx
    rsi = v3881;

    // 0x14296ad95: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2673;

    // 0x14296ad99: mov r9, qword ptr [rdx]
    r9 = v2710;

    // 0x14296ada0: mov r9, qword ptr [rdx + 8]
    r9 = v2048;

    // 0x14296adab: mov r9, qword ptr [rdx + 0x30]
    r9 = v2050;

    // 0x14296adb6: mov r9, qword ptr [rdx + 0x88]
    r9 = v2058;

    // 0x14296adc1: mov r9, qword ptr [rdx + 0xe8]
    r9 = v2051;

    // 0x14296adcf: mov r10, qword ptr [rdx + 0x158]
    r10 = v2059;

    // 0x14296add6: mov r9, qword ptr [rdx + 0x170]
    r9 = v2049;

    // 0x14296ade4: mov r9, qword ptr [rdx + 0x198]
    r9 = v2729;

    // 0x14296adfc: mov r9, qword ptr [rbp - 0x18]
    r9 = v3317;

    // 0x14296ae9a: imul rdx, r15
    rdx = v4196;

    // 0x14296aea1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3623;

    // 0x14296aeb3: mov rsi, r10
    rsi = v3998;

    // 0x14296aeb6: xor rsi, rdx
    rsi = t1;

    // 0x14296aeb9: imul rsi, rdx
    rsi = t2;

    // 0x14296aebd: mov rcx, rsi
    rcx = v4250;

    // 0x14296aec0: shr rcx, 0x3c
    rcx = t3;

    // 0x14296aec4: mov rax, rsi
    rax = v4250;

    // 0x14296aec7: shr rax, 0x20
    rax = t4;

    // 0x14296aecb: shr rax, cl
    rax = t5;

    // 0x14296aece: xor rax, rsi
    rax = t6;

    // 0x14296aedb: mov r8, r10
    r8 = v3998;

    // 0x14296aede: mov r14, r10
    r14 = v3998;

    // 0x14296aee1: xor r8, rdi
    r8 = t7;

    // 0x14296aee4: imul r8, rdi
    r8 = t8;

    // 0x14296aee8: mov rcx, r8
    rcx = v4299;

    // 0x14296aeeb: shr rcx, 0x3c
    rcx = t9;

    // 0x14296aeef: mov rsi, r8
    rsi = v4299;

    // 0x14296aef2: shr rsi, 0x20
    rsi = t10;

    // 0x14296aef6: shr rsi, cl
    rsi = t11;

    // 0x14296aef9: imul rax, rdx
    rax = t12;

    // 0x14296aefd: xor rsi, r8
    rsi = t13;

    // 0x14296af00: imul rsi, rdi
    rsi = t14;

    // 0x14296af04: xor rsi, rax
    rsi = t15;

    // 0x14296af11: mov r8, r10
    r8 = v3998;

    // 0x14296af14: xor r8, rdi
    r8 = t16;

    // 0x14296af17: imul r8, rdi
    r8 = t17;

    // 0x14296af1b: mov rcx, r8
    rcx = v4361;

    // 0x14296af1e: shr rcx, 0x3c
    rcx = t18;

    // 0x14296af22: mov r9, r8
    r9 = v4361;

    // 0x14296af25: shr r9, 0x20
    r9 = t19;

    // 0x14296af29: shr r9, cl
    r9 = t20;

    // 0x14296af36: add rdx, rsi
    rdx = t21;

    // 0x14296af39: xor r9, r8
    r9 = t22;

    // 0x14296af3c: imul r9, rdi
    r9 = t23;

    // 0x14296af40: xor r9, rax
    r9 = t24;

    // 0x14296af4d: xor rdi, r9
    rdi = t25;

    // 0x14296af5a: mov r8, r10
    r8 = v3998;

    // 0x14296af5d: xor r8, rsi
    r8 = t26;

    // 0x14296af60: imul r8, rsi
    r8 = t27;

    // 0x14296af64: mov rcx, r8
    rcx = v4438;

    // 0x14296af67: shr rcx, 0x3c
    rcx = t28;

    // 0x14296af6b: mov r9, r8
    r9 = v4438;

    // 0x14296af6e: shr r9, 0x20
    r9 = t29;

    // 0x14296af72: shr r9, cl
    r9 = t30;

    // 0x14296af75: xor r9, r8
    r9 = t31;

    // 0x14296af78: imul r9, rsi
    r9 = t32;

    // 0x14296af7c: xor r9, rax
    r9 = t33;

    // 0x14296af89: xor rcx, r9
    rcx = t34;

    // 0x14296af8e: or rcx, rdi
    rcx = t35;

    // 0x14296af91: sete sil
    rsi = t36;

    // 0x14296af9f: mov r8, r10
    r8 = v3998;

    // 0x14296afa2: xor r8, rdi
    r8 = t37;

    // 0x14296afa5: imul r8, rdi
    r8 = t38;

    // 0x14296afa9: mov rcx, r8
    rcx = v4521;

    // 0x14296afac: shr rcx, 0x3c
    rcx = t39;

    // 0x14296afb0: mov r9, r8
    r9 = v4521;

    // 0x14296afb3: shr r9, 0x20
    r9 = t40;

    // 0x14296afb7: shr r9, cl
    r9 = t41;

    // 0x14296afba: xor r9, r8
    r9 = t42;

    // 0x14296afbd: imul r9, rdi
    r9 = t43;

    // 0x14296afc1: xor r9, rax
    r9 = t44;

    // 0x14296afd3: sete al
    rax = t45;

    // 0x14296afd6: and eax, esi
    rax = t46;

    // 0x14296afd8: imul rax, rdx
    rax = t47;

    // 0x14296afe6: mov r10, qword ptr [rbp - 0x50]
    r10 = v3972;

    // 0x14296afea: mov r8, r10
    r8 = v4601;

    // 0x14296afed: xor r8, rdx
    r8 = t48;

    // 0x14296aff0: imul r8, rdx
    r8 = t49;

    // 0x14296aff4: mov rcx, r8
    rcx = v4612;

    // 0x14296aff7: shr rcx, 0x3c
    rcx = t50;

    // 0x14296affb: mov rdi, r8
    rdi = v4612;

    // 0x14296affe: shr rdi, 0x20
    rdi = t51;

    // 0x14296b002: shr rdi, cl
    rdi = t52;

    // 0x14296b00f: mov r11, r10
    r11 = v4601;

    // 0x14296b012: xor r11, r9
    r11 = t53;

    // 0x14296b015: imul r11, r9
    r11 = t54;

    // 0x14296b019: mov rcx, r11
    rcx = v4652;

    // 0x14296b01c: shr rcx, 0x3c
    rcx = t55;

    // 0x14296b020: mov rsi, r11
    rsi = v4652;

    // 0x14296b023: shr rsi, 0x20
    rsi = t56;

    // 0x14296b027: shr rsi, cl
    rsi = t57;

    // 0x14296b02a: xor rdi, r8
    rdi = t58;

    // 0x14296b02d: imul rdi, rdx
    rdi = t59;

    // 0x14296b031: xor rsi, r11
    rsi = t60;

    // 0x14296b034: imul rsi, r9
    rsi = t61;

    // 0x14296b038: xor rdi, rsi
    rdi = t62;

    // 0x14296b045: xor rdx, rdi
    rdx = t63;

    // 0x14296b052: mov r8, r10
    r8 = v4601;

    // 0x14296b055: xor r8, rdi
    r8 = t64;

    // 0x14296b058: imul r8, rdi
    r8 = t65;

    // 0x14296b05c: mov rcx, r8
    rcx = v4730;

    // 0x14296b05f: shr rcx, 0x3c
    rcx = t66;

    // 0x14296b063: mov r9, r8
    r9 = v4730;

    // 0x14296b066: shr r9, 0x20
    r9 = t67;

    // 0x14296b06a: shr r9, cl
    r9 = t68;

    // 0x14296b06d: xor r9, r8
    r9 = t69;

    // 0x14296b070: imul r9, rdi
    r9 = t70;

    // 0x14296b074: xor r9, rsi
    r9 = t71;

    // 0x14296b081: xor rdi, r9
    rdi = t72;

    // 0x14296b08e: mov r9, r10
    r9 = v4601;

    // 0x14296b091: xor r9, r8
    r9 = t73;

    // 0x14296b094: imul r9, r8
    r9 = t74;

    // 0x14296b098: mov rcx, r9
    rcx = v4797;

    // 0x14296b09b: shr rcx, 0x3c
    rcx = t75;

    // 0x14296b09f: mov r11, r9
    r11 = v4797;

    // 0x14296b0a2: shr r11, 0x20
    r11 = t76;

    // 0x14296b0a6: shr r11, cl
    r11 = t77;

    // 0x14296b0a9: or rdi, rdx
    rdi = t78;

    // 0x14296b0ac: xor r11, r9
    r11 = t79;

    // 0x14296b0af: imul r11, r8
    r11 = t80;

    // 0x14296b0b3: xor r11, rsi
    r11 = t81;

    // 0x14296b0c0: xor rcx, r11
    rcx = t82;

    // 0x14296b0c3: mov r12, qword ptr [rbp - 0x60]
    r12 = v2820;

    // 0x14296b0ca: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3231;

    // 0x14296b0df: sub rdx, rax
    rdx = t83;

    // 0x14296b0e2: imul rdx, r8
    rdx = v4886;

    // 0x14296b0e9: or rcx, rdi
    rcx = t84;

    // 0x14296b0ec: sete r8b
    r8 = t85;

    // 0x14296b0fa: mov r9, r10
    r9 = v4601;

    // 0x14296b0fd: xor r9, rdi
    r9 = t86;

    // 0x14296b100: imul r9, rdi
    r9 = t87;

    // 0x14296b104: mov rcx, r9
    rcx = v4925;

    // 0x14296b107: shr rcx, 0x3c
    rcx = t88;

    // 0x14296b10b: mov r11, r9
    r11 = v4925;

    // 0x14296b10e: shr r11, 0x20
    r11 = t89;

    // 0x14296b112: shr r11, cl
    r11 = t90;

    // 0x14296b115: xor r11, r9
    r11 = t91;

    // 0x14296b118: imul r11, rdi
    r11 = t92;

    // 0x14296b11c: xor r11, rsi
    r11 = t93;

    // 0x14296b11f: add rdx, rax
    rdx = t94;

    // 0x14296b122: sub r11, rdx
    r11 = t95;

    // 0x14296b12f: add rax, r11
    rax = t96;

    // 0x14296b132: mov r11, r8
    r11 = v4912;

    // 0x14296b135: mov rcx, rbx
    rcx = v4864;

    // 0x14296b138: and r11d, ecx
    r11 = t97;

    // 0x14296b13f: mov r10, qword ptr [rbp - 0x40]
    r10 = v3173;

    // 0x14296b150: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2905;

    // 0x14296b154: xor rdi, rsi
    rdi = v5030;

    // 0x14296b15b: mov rcx, rdi
    rcx = v5041;

    // 0x14296b162: mov r9, rdi
    r9 = v5041;

    // 0x14296b169: shr r9, cl
    r9 = v5056;

    // 0x14296b17b: imul rax, r11
    rax = t98;

    // 0x14296b17f: add rax, rdx
    rax = t99;

    // 0x14296b182: mov rdi, r9
    rdi = v5081;

    // 0x14296b185: sub rdi, rax
    rdi = t100;

    // 0x14296b192: mov r11, r14
    r11 = v4290;

    // 0x14296b195: xor r11, r9
    r11 = t101;

    // 0x14296b198: imul r11, r9
    r11 = t102;

    // 0x14296b19c: mov rcx, r11
    rcx = v5132;

    // 0x14296b19f: shr rcx, 0x3c
    rcx = t103;

    // 0x14296b1a3: mov rdx, r11
    rdx = v5132;

    // 0x14296b1a6: shr rdx, 0x20
    rdx = t104;

    // 0x14296b1aa: shr rdx, cl
    rdx = t105;

    // 0x14296b1b7: add rsi, rdi
    rsi = t106;

    // 0x14296b1ba: xor rdx, r11
    rdx = t107;

    // 0x14296b1bd: imul rdx, r9
    rdx = t108;

    // 0x14296b1cb: mov r9, r14
    r9 = v4290;

    // 0x14296b1ce: xor r9, rdi
    r9 = t109;

    // 0x14296b1d1: imul r9, rdi
    r9 = t110;

    // 0x14296b1d5: mov rcx, r9
    rcx = v5193;

    // 0x14296b1d8: shr rcx, 0x3c
    rcx = t111;

    // 0x14296b1dc: mov r11, r9
    r11 = v5193;

    // 0x14296b1df: shr r11, 0x20
    r11 = t112;

    // 0x14296b1e3: shr r11, cl
    r11 = t113;

    // 0x14296b1e6: xor r11, r9
    r11 = t114;

    // 0x14296b1e9: imul r11, rdi
    r11 = t115;

    // 0x14296b1ed: xor r11, rdx
    r11 = t116;

    // 0x14296b1fa: xor rdi, r11
    rdi = t117;

    // 0x14296b207: mov r11, r14
    r11 = v4290;

    // 0x14296b20a: xor r11, r9
    r11 = t118;

    // 0x14296b20d: imul r11, r9
    r11 = t119;

    // 0x14296b211: mov rcx, r11
    rcx = v5260;

    // 0x14296b214: shr rcx, 0x3c
    rcx = t120;

    // 0x14296b218: mov rbx, r11
    rbx = v5260;

    // 0x14296b21b: shr rbx, 0x20
    rbx = t121;

    // 0x14296b21f: shr rbx, cl
    rbx = t122;

    // 0x14296b222: xor rbx, r11
    rbx = t123;

    // 0x14296b225: imul rbx, r9
    rbx = t124;

    // 0x14296b229: xor rbx, rdx
    rbx = t125;

    // 0x14296b236: xor rcx, rbx
    rcx = t126;

    // 0x14296b239: imul rsi, r10
    rsi = v5163;

    // 0x14296b243: mov r11, r12
    r11 = v4860;

    // 0x14296b246: lea r12, [rax + rsi]
    r12 = t127;

    // 0x14296b254: sub r13, r12
    r13 = t128;

    // 0x14296b25f: imul r13, r9
    r13 = v5335;

    // 0x14296b263: or rcx, rdi
    rcx = t129;

    // 0x14296b266: sete bl
    rbx = t130;

    // 0x14296b269: and bl, r15b
    rbx = t131;

    // 0x14296b276: mov r9, r14
    r9 = v4290;

    // 0x14296b279: xor r9, rdi
    r9 = t132;

    // 0x14296b27c: imul r9, rdi
    r9 = t133;

    // 0x14296b280: mov rcx, r9
    rcx = v5387;

    // 0x14296b283: shr rcx, 0x3c
    rcx = t134;

    // 0x14296b287: mov r15, r9
    r15 = v5387;

    // 0x14296b28a: shr r15, 0x20
    r15 = t135;

    // 0x14296b28e: shr r15, cl
    r15 = t136;

    // 0x14296b291: xor r15, r9
    r15 = t137;

    // 0x14296b294: imul r15, rdi
    r15 = t138;

    // 0x14296b298: xor r15, rdx
    r15 = t139;

    // 0x14296b2aa: sete dil
    rdi = t140;

    // 0x14296b2b8: mov r15, r14
    r15 = v4290;

    // 0x14296b2bb: xor r15, r9
    r15 = t141;

    // 0x14296b2be: imul r15, r9
    r15 = t142;

    // 0x14296b2c2: mov rcx, r15
    rcx = v5464;

    // 0x14296b2c5: shr rcx, 0x3c
    rcx = t143;

    // 0x14296b2c9: mov r8, r15
    r8 = v5464;

    // 0x14296b2cc: shr r8, 0x20
    r8 = t144;

    // 0x14296b2d0: shr r8, cl
    r8 = t145;

    // 0x14296b2d3: movzx ecx, bl
    rcx = t146;

    // 0x14296b2d6: and edi, ecx
    rdi = t147;

    // 0x14296b2d8: xor r8, r15
    r8 = t148;

    // 0x14296b2db: imul r8, r9
    r8 = t149;

    // 0x14296b2df: xor r8, rdx
    r8 = t150;

    // 0x14296b2e6: mov rcx, r8
    rcx = v5516;

    // 0x14296b2e9: sub rcx, rax
    rcx = t151;

    // 0x14296b2ec: sub rcx, rsi
    rcx = t152;

    // 0x14296b2ef: sub rcx, r13
    rcx = t153;

    // 0x14296b2fc: add rax, rcx
    rax = t154;

    // 0x14296b2ff: add r12, qword ptr [rbp - 0x20]
    r12 = t155;

    // 0x14296b303: add r12, r13
    r12 = t156;

    // 0x14296b310: add rcx, r12
    rcx = t157;

    // 0x14296b313: imul rax, rdi
    rax = t158;

    // 0x14296b317: mov r9, rdi
    r9 = v5498;

    // 0x14296b31e: add rcx, rax
    rcx = t159;

    // 0x14296b336: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4045;

    // 0x14296b33d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3946;

    // 0x14296b344: mov rcx, rdi
    rcx = v5669;

    // 0x14296b347: sub rcx, rdx
    rcx = v5671;

    // 0x14296b352: or r8, qword ptr [rbp - 0x10]
    r8 = v5003;

    // 0x14296b356: imul rcx, r8
    rcx = t160;

    // 0x14296b35a: add rcx, rdx
    rcx = v5697;

    // 0x14296b367: mov rax, rdi
    rax = v5669;

    // 0x14296b36a: imul rax, rsi
    rax = t161;

    // 0x14296b36e: sub rax, rcx
    rax = t162;

    // 0x14296b371: imul rax, r10
    rax = v5717;

    // 0x14296b375: mov r11, r10
    r11 = v5023;

    // 0x14296b37f: mov rdx, r14
    rdx = v4290;

    // 0x14296b382: sub rdx, rcx
    rdx = t163;

    // 0x14296b385: imul rsi, r14
    rsi = t164;

    // 0x14296b389: sub rsi, rcx
    rsi = t165;

    // 0x14296b38c: add rcx, rax
    rcx = t166;

    // 0x14296b38f: sub rdx, rax
    rdx = t167;

    // 0x14296b392: sub rsi, rax
    rsi = t168;

    // 0x14296b395: mov r14, qword ptr [rbp - 0x80]
    r14 = v5343;

    // 0x14296b399: imul rdx, r14
    rdx = v5772;

    // 0x14296b39d: add rcx, rdx
    rcx = t169;

    // 0x14296b3a0: sub rsi, rdx
    rsi = t170;

    // 0x14296b3a3: imul rsi, r9
    rsi = t171;

    // 0x14296b3a7: add rsi, rcx
    rsi = t172;

    // 0x14296b3b0: mov r10, qword ptr [rbp - 0x50]
    r10 = v3972;

    // 0x14296b3b4: mov r15d, r10d
    r15 = t173;

    // 0x14296b3b7: and r15d, r9d
    r15 = t174;

    // 0x14296b3ba: mov ecx, r10d
    rcx = t175;

    // 0x14296b3bd: and ecx, 0x230344
    rcx = t176;

    // 0x14296b3c3: add ecx, ecx
    rcx = t177;

    // 0x14296b3c5: lea eax, [r10 + 0x630344]
    rax = t178;

    // 0x14296b3cc: and eax, r9d
    rax = t179;

    // 0x14296b3cf: neg ecx
    rcx = t180;

    // 0x14296b3d1: lea edx, [r10 + rcx]
    rdx = t181;

    // 0x14296b3d5: add edx, 0x630344
    rdx = t182;

    // 0x14296b3db: and edx, r9d
    rdx = t183;

    // 0x14296b3de: mov rcx, r10
    rcx = v5824;

    // 0x14296b3e1: shr rcx, 0x17
    rcx = t184;

    // 0x14296b3e5: mov ebx, ecx
    rbx = t185;

    // 0x14296b3e7: and ebx, r9d
    rbx = t186;

    // 0x14296b3ea: mov r12, r10
    r12 = v5824;

    // 0x14296b3ed: shr r12, 0x16
    r12 = t187;

    // 0x14296b3f1: and r12d, 0x6ac4a9
    r12 = t188;

    // 0x14296b3fd: seta r13b
    r13 = t189;

    // 0x14296b404: adc ecx, 0x756254
    rcx = t190;

    // 0x14296b40a: mov eax, ecx
    rax = t190;

    // 0x14296b40c: sub eax, r12d
    rax = t191;

    // 0x14296b40f: sub eax, r13d
    rax = t192;

    // 0x14296b412: mov r15d, eax
    r15 = t192;

    // 0x14296b415: shl rax, 0x17
    rax = t193;

    // 0x14296b419: or rdx, rax
    rdx = t194;

    // 0x14296b41c: and r15d, r9d
    r15 = t195;

    // 0x14296b41f: and ecx, r9d
    rcx = t196;

    // 0x14296b422: mov r9, r10
    r9 = v5824;

    // 0x14296b425: shr r9, 0x2e
    r9 = t197;

    // 0x14296b429: mov rax, r10
    rax = v5824;

    // 0x14296b42c: shr rax, 0x2d
    rax = t198;

    // 0x14296b430: and eax, 0x5fa1
    rax = t199;

    // 0x14296b43a: seta dil
    rdi = t200;

    // 0x14296b43e: add r12d, r13d
    r12 = t201;

    // 0x14296b441: neg r12d
    r12 = t202;

    // 0x14296b44e: sete r15b
    r15 = t203;

    // 0x14296b452: and r15d, r13d
    r15 = t204;

    // 0x14296b455: or r15d, edi
    r15 = t205;

    // 0x14296b458: add r15d, eax
    r15 = t206;

    // 0x14296b45d: mov rax, qword ptr [rbp - 0x28]
    rax = v2673;

    // 0x14296b461: mov rcx, qword ptr [rbp - 8]
    rcx = v5613;

    // 0x14296b468: adc r9d, 0
    r9 = t207;

    // 0x14296b470: mov rcx, rax
    rcx = v6130;

    // 0x14296b473: sub r9d, r15d
    r9 = t208;

    // 0x14296b476: add r9d, 0x22fd0
    r9 = t209;

    // 0x14296b47d: shl r9, 0x2e
    r9 = t210;

    // 0x14296b48b: and rdx, r15
    rdx = t211;

    // 0x14296b48e: or rdx, r9
    rdx = t212;

    // 0x14296b491: mov rsi, r14
    rsi = v5788;

    // 0x14296b494: mov r9, r14
    r9 = v5788;

    // 0x14296b497: mov r14, qword ptr [rbp - 0x30]
    r14 = v5498;

    // 0x14296b49b: or rsi, r14
    rsi = t213;

    // 0x14296b49e: or rsi, r8
    rsi = t214;

    // 0x14296b4a1: mov r13, r11
    r13 = v5729;

    // 0x14296b4a4: or rsi, r11
    rsi = t215;

    // 0x14296b4ab: mov rax, qword ptr [rbp - 0x98]
    rax = v3959;

    // 0x14296b4b2: sub rax, rdx
    rax = t216;

    // 0x14296b4b5: imul rax, rsi
    rax = t217;

    // 0x14296b4b9: add rax, rdx
    rax = t218;

    // 0x14296b4c0: mov rdi, rcx
    rdi = v6165;

    // 0x14296b4c3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4013;

    // 0x14296b4ca: sub rdx, rcx
    rdx = t219;

    // 0x14296b4cd: mov rax, qword ptr [rbp - 0x58]
    rax = v4866;

    // 0x14296b4d1: imul rdx, rax
    rdx = v6285;

    // 0x14296b4d5: sub r10, rcx
    r10 = t220;

    // 0x14296b4d8: add rcx, rdx
    rcx = t221;

    // 0x14296b4db: sub r10, rdx
    r10 = t222;

    // 0x14296b4ef: imul rdx, rax
    rdx = v6325;

    // 0x14296b501: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5003;

    // 0x14296b505: imul r11, rsi
    r11 = t223;

    // 0x14296b509: or rsi, r9
    rsi = t224;

    // 0x14296b50c: or rsi, r14
    rsi = t225;

    // 0x14296b50f: or rsi, r13
    rsi = t226;

    // 0x14296b512: imul r10, rsi
    r10 = t227;

    // 0x14296b516: add r10, rcx
    r10 = t228;

    // 0x14296b519: mov rbx, rdi
    rbx = v6281;

    // 0x14296b523: mov r10, qword ptr [rbp - 0x18]
    r10 = v4045;

    // 0x14296b527: mov rcx, r10
    rcx = v6393;

    // 0x14296b541: or r10, rcx
    r10 = v6444;

    // 0x14296b54e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3985;

    // 0x14296b555: imul rcx, rsi
    rcx = t229;

    // 0x14296b559: sub rsi, r10
    rsi = v6460;

    // 0x14296b55c: mov rdi, rsi
    rdi = v6466;

    // 0x14296b55f: imul rdi, r8
    rdi = t230;

    // 0x14296b563: sub rcx, r10
    rcx = v6462;

    // 0x14296b566: add r10, rdi
    r10 = v6476;

    // 0x14296b569: sub rcx, rdi
    rcx = t231;

    // 0x14296b56c: sub rsi, rdi
    rsi = t232;

    // 0x14296b56f: mov rdi, rcx
    rdi = v6496;

    // 0x14296b572: imul rdi, r13
    rdi = v6512;

    // 0x14296b576: add r10, rdi
    r10 = t233;

    // 0x14296b579: sub rsi, rdi
    rsi = t234;

    // 0x14296b57c: sub rcx, rdi
    rcx = t235;

    // 0x14296b57f: imul rsi, r9
    rsi = v6526;

    // 0x14296b583: add r10, rsi
    r10 = t236;

    // 0x14296b586: sub rcx, rsi
    rcx = t237;

    // 0x14296b589: imul rcx, r14
    rcx = t238;

    // 0x14296b58d: add rcx, r10
    rcx = t239;

    // 0x14296b5af: mov r12, qword ptr [rbp - 0x78]
    r12 = v2905;

    // 0x14296b5b3: mov rdi, r12
    rdi = v6596;

    // 0x14296b5b6: xor rdi, rsi
    rdi = v6594;

    // 0x14296b5bd: mov rcx, rdi
    rcx = v6607;

    // 0x14296b5c4: mov rbx, rdi
    rbx = v6607;

    // 0x14296b5cb: shr rbx, cl
    rbx = v6622;

    // 0x14296b5db: xor r12, rdi
    r12 = v6643;

    // 0x14296b5e2: mov rcx, r12
    rcx = v6652;

    // 0x14296b5e9: mov r15, r12
    r15 = v6652;

    // 0x14296b60e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2807;

    // 0x14296b622: imul rbx, r8
    rbx = t240;

    // 0x14296b626: add rbx, r10
    rbx = t241;

    // 0x14296b637: sub rcx, rbx
    rcx = t242;

    // 0x14296b644: add r10, rcx
    r10 = t243;

    // 0x14296b647: imul r10, r13
    r10 = v6760;

    // 0x14296b64b: add r10, rbx
    r10 = t244;

    // 0x14296b64e: sub rsi, r10
    rsi = t245;

    // 0x14296b651: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4160;

    // 0x14296b658: lea rcx, [rsi + rbx]
    rcx = t246;

    // 0x14296b660: add rbx, rsi
    rbx = t247;

    // 0x14296b663: mov r15, r9
    r15 = v6210;

    // 0x14296b666: imul rcx, r9
    rcx = v6790;

    // 0x14296b66a: sub rbx, rcx
    rbx = t248;

    // 0x14296b66d: add rcx, r10
    rcx = t249;

    // 0x14296b67a: add rsi, rcx
    rsi = t250;

    // 0x14296b67d: imul rbx, r14
    rbx = t251;

    // 0x14296b681: add rsi, rbx
    rsi = t252;

    // 0x14296b684: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x14296b690: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4290;

    // 0x14296b697: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4030;

    // 0x14296b69e: sub rcx, rsi
    rcx = v6861;

    // 0x14296b6a1: imul rcx, qword ptr [rbp - 0x48]
    rcx = t253;

    // 0x14296b6a6: add rcx, rsi
    rcx = v6873;

    // 0x14296b6bb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4000;

    // 0x14296b6c2: imul rdi, r9
    rdi = t254;

    // 0x14296b6c6: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4060;

    // 0x14296b6cd: sub r9, rcx
    r9 = v6898;

    // 0x14296b6d0: imul r8, r9
    r8 = t255;

    // 0x14296b6d4: sub rdi, rcx
    rdi = v6900;

    // 0x14296b6d7: lea r10, [r8 + rcx]
    r10 = v6914;

    // 0x14296b6db: sub rdi, r8
    rdi = t256;

    // 0x14296b6de: sub r9, r8
    r9 = t257;

    // 0x14296b6e1: sub rdx, r11
    rdx = t258;

    // 0x14296b6ee: lea rcx, [rdx + rsi]
    rcx = t259;

    // 0x14296b6f2: mov r8, r13
    r8 = v6228;

    // 0x14296b6f5: imul rcx, r13
    rcx = v6954;

    // 0x14296b6f9: imul r8, rdi
    r8 = v6928;

    // 0x14296b6fd: add r10, r8
    r10 = t260;

    // 0x14296b700: sub r9, r8
    r9 = t261;

    // 0x14296b703: sub rdi, r8
    rdi = t262;

    // 0x14296b706: imul r9, r15
    r9 = v6974;

    // 0x14296b70a: add r10, r9
    r10 = t263;

    // 0x14296b70d: sub rdi, r9
    rdi = t264;

    // 0x14296b710: imul rdi, r14
    rdi = t265;

    // 0x14296b714: add rdi, r10
    rdi = t266;

    // 0x14296b71f: mov r8, qword ptr [rbp - 0x40]
    r8 = v5081;

    // 0x14296b723: mov r9, qword ptr [rbp - 0x38]
    r9 = v5516;

    // 0x14296b727: sub r9, r8
    r9 = t267;

    // 0x14296b734: add rdi, r9
    rdi = t268;

    // 0x14296b73b: mov r9, r8
    r9 = v7055;

    // 0x14296b74b: imul rdi, r14
    rdi = t269;

    // 0x14296b74f: add r8, rdi
    r8 = t270;

    // 0x14296b764: imul rdi, qword ptr [rbp - 0x58]
    rdi = v7098;

    // 0x14296b769: sub rdx, rcx
    rdx = t271;

    // 0x14296b76c: add rax, rdx
    rax = t272;

    // 0x14296b76f: imul rax, r15
    rax = v7112;

    // 0x14296b773: sub rdx, rax
    rdx = t273;

    // 0x14296b776: add rdx, rsi
    rdx = t274;

    // 0x14296b779: imul rdx, r14
    rdx = t275;

    // 0x14296b781: add rdi, r11
    rdi = t276;

    // 0x14296b784: add rdi, rcx
    rdi = t277;

    // 0x14296b787: add rdi, rax
    rdi = t278;

    // 0x14296b78a: add rdi, rdx
    rdi = t279;

    // 0x14296b797: add rax, rdi
    rax = t280;

    // 0x14296b79a: add rax, qword ptr [rbp - 8]
    rax = t281;

    // 0x14296b7a5: pop rbp
    rbp = v2057;

    // 0x1404118b7: mov rsp, r12
    rsp = v6848;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5814;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6262;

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
    rsi = v6372;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6566;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6840;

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
    rdi = v6877;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7014;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404118c7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t282;
    *(uint8_t*)0x7fff001fee4e = t283;
    *(uint8_t*)0x7fff001fee4d = t284;
    *(uint8_t*)0x7fff001fee4c = t285;
    *(uint8_t*)0x7fff001fee4b = t286;
    *(uint8_t*)0x7fff001fee4a = t287;
    *(uint8_t*)0x7fff001fee49 = t288;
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
    *(uint8_t*)0x7fff001fee77 = t289;
    *(uint8_t*)0x7fff001fee76 = t290;
    *(uint8_t*)0x7fff001fee75 = t291;
    *(uint8_t*)0x7fff001fee74 = t292;
    *(uint8_t*)0x7fff001fee73 = t293;
    *(uint8_t*)0x7fff001fee72 = t294;
    *(uint8_t*)0x7fff001fee71 = t295;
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
    *(uint8_t*)0x7fff001fee97 = t296;
    *(uint8_t*)0x7fff001fee96 = t297;
    *(uint8_t*)0x7fff001fee95 = t298;
    *(uint8_t*)0x7fff001fee94 = t299;
    *(uint8_t*)0x7fff001fee93 = t300;
    *(uint8_t*)0x7fff001fee92 = t301;
    *(uint8_t*)0x7fff001fee91 = t302;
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
    *(uint8_t*)0x7fff001feecf = t303;
    *(uint8_t*)0x7fff001feece = t304;
    *(uint8_t*)0x7fff001feecd = t305;
    *(uint8_t*)0x7fff001feecc = t306;
    *(uint8_t*)0x7fff001feecb = t307;
    *(uint8_t*)0x7fff001feeca = t308;
    *(uint8_t*)0x7fff001feec9 = t309;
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
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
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
    *(uint8_t*)0x7fff001fef2f = t317;
    *(uint8_t*)0x7fff001fef2e = t318;
    *(uint8_t*)0x7fff001fef2d = t319;
    *(uint8_t*)0x7fff001fef2c = t320;
    *(uint8_t*)0x7fff001fef2b = t321;
    *(uint8_t*)0x7fff001fef2a = t322;
    *(uint8_t*)0x7fff001fef29 = t323;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t324;
    *(uint8_t*)0x7fff001fef3e = t325;
    *(uint8_t*)0x7fff001fef3d = t326;
    *(uint8_t*)0x7fff001fef3c = t327;
    *(uint8_t*)0x7fff001fef3b = t328;
    *(uint8_t*)0x7fff001fef3a = t329;
    *(uint8_t*)0x7fff001fef39 = t330;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t331;
    *(uint8_t*)0x7fff001fef46 = t332;
    *(uint8_t*)0x7fff001fef45 = t333;
    *(uint8_t*)0x7fff001fef44 = t334;
    *(uint8_t*)0x7fff001fef43 = t335;
    *(uint8_t*)0x7fff001fef42 = t336;
    *(uint8_t*)0x7fff001fef41 = t337;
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
    *(uint8_t*)0x7fff001fef67 = t338;
    *(uint8_t*)0x7fff001fef66 = t339;
    *(uint8_t*)0x7fff001fef65 = t340;
    *(uint8_t*)0x7fff001fef64 = t341;
    *(uint8_t*)0x7fff001fef63 = t342;
    *(uint8_t*)0x7fff001fef62 = t343;
    *(uint8_t*)0x7fff001fef61 = t344;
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
    *(uint8_t*)0x7fff001fef97 = t345;
    *(uint8_t*)0x7fff001fef96 = t346;
    *(uint8_t*)0x7fff001fef95 = t347;
    *(uint8_t*)0x7fff001fef94 = t348;
    *(uint8_t*)0x7fff001fef93 = t349;
    *(uint8_t*)0x7fff001fef92 = t350;
    *(uint8_t*)0x7fff001fef91 = t351;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t352;
    *(uint8_t*)0x7fff001fef9e = t353;
    *(uint8_t*)0x7fff001fef9d = t354;
    *(uint8_t*)0x7fff001fef9c = t355;
    *(uint8_t*)0x7fff001fef9b = t356;
    *(uint8_t*)0x7fff001fef9a = t357;
    *(uint8_t*)0x7fff001fef99 = t358;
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
    *(uint8_t*)0x7fff001fefb7 = t359;
    *(uint8_t*)0x7fff001fefb6 = t360;
    *(uint8_t*)0x7fff001fefb5 = t361;
    *(uint8_t*)0x7fff001fefb4 = t362;
    *(uint8_t*)0x7fff001fefb3 = t363;
    *(uint8_t*)0x7fff001fefb2 = t364;
    *(uint8_t*)0x7fff001fefb1 = t365;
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

    // 0x1403c1bd0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140085e7b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140085e89: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140085e9e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xb2;
    *(uint8_t*)0x7fff001fefe6 = 0xbc;
    *(uint8_t*)0x7fff001fefe5 = 0x96;
    *(uint8_t*)0x7fff001fefe4 = 0x3a;
    *(uint8_t*)0x7fff001fefe3 = 0x8e;
    *(uint8_t*)0x7fff001fefe2 = 0x47;
    *(uint8_t*)0x7fff001fefe1 = 0x2c;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14296a9f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t338;
    *(uint8_t*)0x7fff001fee36 = t339;
    *(uint8_t*)0x7fff001fee35 = t340;
    *(uint8_t*)0x7fff001fee34 = t341;
    *(uint8_t*)0x7fff001fee33 = t342;
    *(uint8_t*)0x7fff001fee32 = t343;
    *(uint8_t*)0x7fff001fee31 = t344;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14296aa0e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2807;

    // 0x14296aa1a: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x14296aab9: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2905;

    // 0x14296aaf2: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2961;

    // 0x14296ab44: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14296ab67: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x55ab93562f6e9c;

    // 0x14296ab6e: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3201;

    // 0x14296ab7f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x452d9b5ab925add4;

    // 0x14296ab86: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3231;

    // 0x14296ab94: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x452d9b5ab925add3;

    // 0x14296abc2: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v3317;

    // 0x14296ac02: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3347;

    // 0x14296ac30: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3173;

    // 0x14296ac96: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0xb2;
    *(uint8_t*)0x7fff001fedd6 = 0xbc;
    *(uint8_t*)0x7fff001fedd5 = 0x96;
    *(uint8_t*)0x7fff001fedd4 = 0x3a;
    *(uint8_t*)0x7fff001fedd3 = 0x8e;
    *(uint8_t*)0x7fff001fedd2 = 0x47;
    *(uint8_t*)0x7fff001fedd1 = 0x2c;
    *(uint64_t*)0x7fff001fedd0 = v2820;

    // 0x14296aca4: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3623;

    // 0x14296acf4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3715;

    // 0x14296ad8b: cmp qword ptr [rbp - 0x20], r10
    *(bytes<0>*)<sym> = v3715;

    // 0x14296ad92: cmp rdx, r10
    *(bytes<0>*)<sym> = v3881;

    // 0x14296ad9c: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0xca;
    *(uint8_t*)0x7fff001fee16 = 0xc4;
    *(uint8_t*)0x7fff001fee15 = 0xa5;
    *(uint8_t*)0x7fff001fee14 = 0xa5;
    *(uint8_t*)0x7fff001fee13 = 0x2b;
    *(uint8_t*)0x7fff001fee12 = 0x2b;
    *(uint8_t*)0x7fff001fee11 = 0x7e;
    *(uint64_t*)0x7fff001fee10 = v3933;

    // 0x14296ada4: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t366;
    *(uint8_t*)0x7fff001feda6 = t367;
    *(uint8_t*)0x7fff001feda5 = t368;
    *(uint8_t*)0x7fff001feda4 = t369;
    *(uint8_t*)0x7fff001feda3 = t370;
    *(uint8_t*)0x7fff001feda2 = t371;
    *(uint8_t*)0x7fff001feda1 = t372;
    *(uint64_t*)0x7fff001feda0 = v3946;

    // 0x14296adaf: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t373;
    *(uint8_t*)0x7fff001fed9e = t374;
    *(uint8_t*)0x7fff001fed9d = t375;
    *(uint8_t*)0x7fff001fed9c = t376;
    *(uint8_t*)0x7fff001fed9b = t377;
    *(uint8_t*)0x7fff001fed9a = t378;
    *(uint8_t*)0x7fff001fed99 = t379;
    *(uint64_t*)0x7fff001fed98 = v3959;

    // 0x14296adbd: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t380;
    *(uint8_t*)0x7fff001fede6 = t381;
    *(uint8_t*)0x7fff001fede5 = t382;
    *(uint8_t*)0x7fff001fede4 = t383;
    *(uint8_t*)0x7fff001fede3 = t384;
    *(uint8_t*)0x7fff001fede2 = t385;
    *(uint8_t*)0x7fff001fede1 = t386;
    *(uint64_t*)0x7fff001fede0 = v3972;

    // 0x14296adc8: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t387;
    *(uint8_t*)0x7fff001fed8e = t388;
    *(uint8_t*)0x7fff001fed8d = t389;
    *(uint8_t*)0x7fff001fed8c = t390;
    *(uint8_t*)0x7fff001fed8b = t391;
    *(uint8_t*)0x7fff001fed8a = t392;
    *(uint8_t*)0x7fff001fed89 = t393;
    *(uint64_t*)0x7fff001fed88 = v3985;

    // 0x14296addd: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t394;
    *(uint8_t*)0x7fff001fed6e = t395;
    *(uint8_t*)0x7fff001fed6d = t396;
    *(uint8_t*)0x7fff001fed6c = t397;
    *(uint8_t*)0x7fff001fed6b = t398;
    *(uint8_t*)0x7fff001fed6a = t399;
    *(uint8_t*)0x7fff001fed69 = t400;
    *(uint64_t*)0x7fff001fed68 = v4000;

    // 0x14296adeb: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xd;
    *(uint8_t*)0x7fff001fed96 = 0x52;
    *(uint8_t*)0x7fff001fed95 = 0x47;
    *(uint8_t*)0x7fff001fed94 = 0x7e;
    *(uint8_t*)0x7fff001fed93 = 0xbc;
    *(uint8_t*)0x7fff001fed92 = 0xcf;
    *(uint8_t*)0x7fff001fed91 = 0x46;
    *(uint64_t*)0x7fff001fed90 = v4013;

    // 0x14296ae04: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4030;

    // 0x14296ae19: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4045;

    // 0x14296ae2b: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4060;

    // 0x14296ae4d: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14296ae5f: cmp rdi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14296ae72: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x1;
    *(uint8_t*)0x7fff001fed86 = 0x52;
    *(uint8_t*)0x7fff001fed85 = 0xab;
    *(uint8_t*)0x7fff001fed84 = 0xe7;
    *(uint8_t*)0x7fff001fed83 = 0x9d;
    *(uint8_t*)0x7fff001fed82 = 0xb8;
    *(uint8_t*)0x7fff001fed81 = 0xe8;
    *(uint64_t*)0x7fff001fed80 = v4160;

    // 0x14296aea5: mov qword ptr [r11 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v4218;

    // 0x14296afd0: cmp r9, rcx
    *(bytes<0>*)<sym> = t401;

    // 0x14296afd6: and eax, esi
    *(bytes<0>*)<sym> = t402;

    // 0x14296b0d1: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4866;

    // 0x14296b138: and r11d, ecx
    *(bytes<0>*)<sym> = t403;

    // 0x14296b13b: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
    *(uint64_t*)0x7fff001fee20 = v5003;

    // 0x14296b177: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x65;
    *(uint8_t*)0x7fff001fedf6 = 0xbb;
    *(uint8_t*)0x7fff001fedf5 = 0x14;
    *(uint8_t*)0x7fff001fedf4 = 0x5b;
    *(uint8_t*)0x7fff001fedf3 = 0xaf;
    *(uint8_t*)0x7fff001fedf2 = 0x91;
    *(uint8_t*)0x7fff001fedf1 = 0x1a;
    *(uint64_t*)0x7fff001fedf0 = v5081;

    // 0x14296b25b: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5343;

    // 0x14296b2a7: cmp r15, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x14296b2d3: movzx ecx, bl
    *(bytes<0>*)<sym> = t412;
    *(bytes<0>*)<sym> = t413;

    // 0x14296b2d6: and edi, ecx
    *(bytes<0>*)<sym> = t414;

    // 0x14296b2e2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t415;
    *(uint8_t*)0x7fff001fedfe = t416;
    *(uint8_t*)0x7fff001fedfd = t417;
    *(uint8_t*)0x7fff001fedfc = t418;
    *(uint8_t*)0x7fff001fedfb = t419;
    *(uint8_t*)0x7fff001fedfa = t420;
    *(uint8_t*)0x7fff001fedf9 = t421;
    *(uint64_t*)0x7fff001fedf8 = v5516;

    // 0x14296b31a: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t422;
    *(uint8_t*)0x7fff001fee06 = t423;
    *(uint8_t*)0x7fff001fee05 = t424;
    *(uint8_t*)0x7fff001fee04 = t425;
    *(uint8_t*)0x7fff001fee03 = t426;
    *(uint8_t*)0x7fff001fee02 = t427;
    *(uint8_t*)0x7fff001fee01 = t428;
    *(uint64_t*)0x7fff001fee00 = v5498;

    // 0x14296b321: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t429;
    *(uint8_t*)0x7fff001fee2e = t430;
    *(uint8_t*)0x7fff001fee2d = t431;
    *(uint8_t*)0x7fff001fee2c = t432;
    *(uint8_t*)0x7fff001fee2b = t433;
    *(uint8_t*)0x7fff001fee2a = t434;
    *(uint8_t*)0x7fff001fee29 = t435;
    *(uint64_t*)0x7fff001fee28 = v5613;

    // 0x14296b378: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t436;
    *(uint8_t*)0x7fff001fedae = t437;
    *(uint8_t*)0x7fff001fedad = t438;
    *(uint8_t*)0x7fff001fedac = t439;
    *(uint8_t*)0x7fff001fedab = t440;
    *(uint8_t*)0x7fff001fedaa = t441;
    *(uint8_t*)0x7fff001feda9 = t442;
    *(uint64_t*)0x7fff001feda8 = v4290;

    // 0x14296b3b4: mov r15d, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x14296b3b7: and r15d, r9d
    *(bytes<0>*)<sym> = t444;

    // 0x14296b3ba: mov ecx, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x14296b3bd: and ecx, 0x230344
    *(bytes<0>*)<sym> = t445;

    // 0x14296b3c3: add ecx, ecx
    *(bytes<0>*)<sym> = t446;

    // 0x14296b3c5: lea eax, [r10 + 0x630344]
    *(bytes<0>*)<sym> = t447;

    // 0x14296b3cc: and eax, r9d
    *(bytes<0>*)<sym> = t448;

    // 0x14296b3cf: neg ecx
    *(bytes<0>*)<sym> = t449;

    // 0x14296b3d1: lea edx, [r10 + rcx]
    *(bytes<0>*)<sym> = t450;

    // 0x14296b3d5: add edx, 0x630344
    *(bytes<0>*)<sym> = t451;

    // 0x14296b3db: and edx, r9d
    *(bytes<0>*)<sym> = t452;

    // 0x14296b3e5: mov ebx, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x14296b3e7: and ebx, r9d
    *(bytes<0>*)<sym> = t454;

    // 0x14296b3f1: and r12d, 0x6ac4a9
    *(bytes<0>*)<sym> = t455;

    // 0x14296b3fb: cmp edx, eax
    *(bytes<0>*)<sym> = t456;

    // 0x14296b401: cmp eax, r15d
    *(bytes<0>*)<sym> = t457;

    // 0x14296b404: adc ecx, 0x756254
    *(bytes<0>*)<sym> = t458;

    // 0x14296b40c: sub eax, r12d
    *(bytes<0>*)<sym> = t459;

    // 0x14296b40f: sub eax, r13d
    *(bytes<0>*)<sym> = t460;

    // 0x14296b41c: and r15d, r9d
    *(bytes<0>*)<sym> = t461;

    // 0x14296b41f: and ecx, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x14296b430: and eax, 0x5fa1
    *(bytes<0>*)<sym> = t463;

    // 0x14296b437: cmp r15d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x14296b43e: add r12d, r13d
    *(bytes<0>*)<sym> = t465;

    // 0x14296b441: neg r12d
    *(bytes<0>*)<sym> = t466;

    // 0x14296b447: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = t467;

    // 0x14296b452: and r15d, r13d
    *(bytes<0>*)<sym> = t468;

    // 0x14296b455: or r15d, edi
    *(bytes<0>*)<sym> = t469;

    // 0x14296b458: add r15d, eax
    *(bytes<0>*)<sym> = t470;

    // 0x14296b45b: cmp ecx, ebx
    *(bytes<0>*)<sym> = t471;

    // 0x14296b465: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t472;
    *(uint8_t*)0x7fff001fee46 = t473;
    *(uint8_t*)0x7fff001fee45 = t474;
    *(uint8_t*)0x7fff001fee44 = t475;
    *(uint8_t*)0x7fff001fee43 = t476;
    *(uint8_t*)0x7fff001fee42 = t477;
    *(uint8_t*)0x7fff001fee41 = t478;
    *(uint64_t*)0x7fff001fee40 = v6132;

    // 0x14296b468: adc r9d, 0
    *(bytes<0>*)<sym> = t479;

    // 0x14296b46c: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t480;
    *(uint8_t*)0x7fff001fee4e = t481;
    *(uint8_t*)0x7fff001fee4d = t482;
    *(uint8_t*)0x7fff001fee4c = t483;
    *(uint8_t*)0x7fff001fee4b = t484;
    *(uint8_t*)0x7fff001fee4a = t485;
    *(uint8_t*)0x7fff001fee49 = t486;
    *(uint64_t*)0x7fff001fee48 = v5814;

    // 0x14296b473: sub r9d, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x14296b476: add r9d, 0x22fd0
    *(bytes<0>*)<sym> = t488;

    // 0x14296b4a7: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t489;
    *(uint8_t*)0x7fff001fedee = t490;
    *(uint8_t*)0x7fff001feded = t491;
    *(uint8_t*)0x7fff001fedec = t492;
    *(uint8_t*)0x7fff001fedeb = t493;
    *(uint8_t*)0x7fff001fedea = t494;
    *(uint8_t*)0x7fff001fede9 = t495;
    *(uint64_t*)0x7fff001fede8 = v6230;

    // 0x14296b4bc: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t496;
    *(uint8_t*)0x7fff001fee76 = t497;
    *(uint8_t*)0x7fff001fee75 = t498;
    *(uint8_t*)0x7fff001fee74 = t499;
    *(uint8_t*)0x7fff001fee73 = t500;
    *(uint8_t*)0x7fff001fee72 = t501;
    *(uint8_t*)0x7fff001fee71 = t502;
    *(uint64_t*)0x7fff001fee70 = v6262;

    // 0x14296b51c: mov qword ptr [rdi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t503;
    *(uint8_t*)0x7fff001feece = t504;
    *(uint8_t*)0x7fff001feecd = t505;
    *(uint8_t*)0x7fff001feecc = t506;
    *(uint8_t*)0x7fff001feecb = t507;
    *(uint8_t*)0x7fff001feeca = t508;
    *(uint8_t*)0x7fff001feec9 = t509;
    *(uint64_t*)0x7fff001feec8 = v6372;

    // 0x14296b590: mov qword ptr [rbx + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t510;
    *(uint8_t*)0x7fff001fef2e = t511;
    *(uint8_t*)0x7fff001fef2d = t512;
    *(uint8_t*)0x7fff001fef2c = t513;
    *(uint8_t*)0x7fff001fef2b = t514;
    *(uint8_t*)0x7fff001fef2a = t515;
    *(uint8_t*)0x7fff001fef29 = t516;
    *(uint64_t*)0x7fff001fef28 = v6566;

    // 0x14296b688: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t517;
    *(uint8_t*)0x7fff001fef36 = t518;
    *(uint8_t*)0x7fff001fef35 = t519;
    *(uint8_t*)0x7fff001fef34 = t520;
    *(uint8_t*)0x7fff001fef33 = t521;
    *(uint8_t*)0x7fff001fef32 = t522;
    *(uint8_t*)0x7fff001fef31 = t523;
    *(uint64_t*)0x7fff001fef30 = v6840;

    // 0x14296b6a9: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t524;
    *(uint8_t*)0x7fff001fef9e = t525;
    *(uint8_t*)0x7fff001fef9d = t526;
    *(uint8_t*)0x7fff001fef9c = t527;
    *(uint8_t*)0x7fff001fef9b = t528;
    *(uint8_t*)0x7fff001fef9a = t529;
    *(uint8_t*)0x7fff001fef99 = t530;
    *(uint64_t*)0x7fff001fef98 = v6877;

    // 0x14296b717: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t531;
    *(uint8_t*)0x7fff001fefb6 = t532;
    *(uint8_t*)0x7fff001fefb5 = t533;
    *(uint8_t*)0x7fff001fefb4 = t534;
    *(uint8_t*)0x7fff001fefb3 = t535;
    *(uint8_t*)0x7fff001fefb2 = t536;
    *(uint8_t*)0x7fff001fefb1 = t537;
    *(uint64_t*)0x7fff001fefb0 = v7014;

    // 0x14296b752: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v7079;

    // 0x1404118ba: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1404118bf;

    // 0x1404118c7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1404118cb;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t545;
    *(uint8_t*)0x152abe79db8e8ba = t545;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t546;
    *(uint8_t*)0x152abe79db8e8ba = t546;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t547;
    *(uint8_t*)0x152abe79db8e8ba = t547;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t548;
    *(uint8_t*)0x152abe79db8e8ba = t548;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t549;
    *(uint8_t*)0x152abe79db8e8ba = t549;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t550;
    *(uint8_t*)0x152abe79db8e8ba = t550;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t551;
    *(uint8_t*)0x152abe79db8e8ba = t551;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t552;
    *(uint8_t*)0x152abe79db8e8ba = t552;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t553;
    *(uint8_t*)0x152abe79db8e8ba = t553;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t554;
    *(uint8_t*)0x152abe79db8e8ba = t554;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t555;
    *(uint8_t*)0x152abe79db8e8ba = t555;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t556;
    *(uint8_t*)0x152abe79db8e8ba = t556;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t557;
    *(uint8_t*)0x152abe79db8e8ba = t557;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t558;
    *(uint8_t*)0x152abe79db8e8ba = t558;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t559;
    *(uint8_t*)0x152abe79db8e8ba = t559;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t560;
    *(uint8_t*)0x152abe79db8e8ba = t560;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t561;
    *(uint8_t*)0x152abe79db8e8ba = t561;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t562;
    *(uint8_t*)0x152abe79db8e8ba = t562;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t563;
    *(uint8_t*)0x152abe79db8e8ba = t563;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t564;
    *(uint8_t*)0x152abe79db8e8ba = t564;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t565;
    *(uint8_t*)0x152abe79db8e8ba = t565;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t566;
    *(uint8_t*)0x152abe79db8e8ba = t566;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t567;
    *(uint8_t*)0x152abe79db8e8ba = t567;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t568;
    *(uint8_t*)0x152abe79db8e8ba = t568;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t569;
    *(uint8_t*)0x152abe79db8e8ba = t569;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t570;
    *(uint8_t*)0x152abe79db8e8ba = t570;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t571;
    *(uint8_t*)0x152abe79db8e8ba = t571;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t572;
    *(uint8_t*)0x152abe79db8e8ba = t572;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t573;
    *(uint8_t*)0x152abe79db8e8ba = t573;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t574;
    *(uint8_t*)0x152abe79db8e8ba = t574;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t575;
    *(uint8_t*)0x152abe79db8e8ba = t575;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t576;
    *(uint8_t*)0x152abe79db8e8ba = t576;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t577;
    *(uint8_t*)0x152abe79db8e8ba = t577;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t578;
    *(uint8_t*)0x152abe79db8e8ba = t578;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t579;
    *(uint8_t*)0x152abe79db8e8ba = t579;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t580;
    *(uint8_t*)0x152abe79db8e8ba = t580;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t581;
    *(uint8_t*)0x152abe79db8e8ba = t581;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t582;
    *(uint8_t*)0x152abe79db8e8ba = t582;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t583;
    *(uint8_t*)0x152abe79db8e8ba = t583;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t584;
    *(uint8_t*)0x152abe79db8e8ba = t584;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t585;
    *(uint8_t*)0x152abe79db8e8ba = t585;

    // 0x152abe79db8e90c: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t586;
    *(uint8_t*)0x152abe79db8e8ba = t586;

    // 0x152abe79db8e90e: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t587;
    *(uint8_t*)0x152abe79db8e8ba = t587;
```
