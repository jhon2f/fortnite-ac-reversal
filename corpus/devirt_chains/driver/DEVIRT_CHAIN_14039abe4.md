# Devirtualized pseudocode — chain driver_14039abe4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039abe4` |
| seed | `0xee62d55ddd59f6bd` |
| insns_emulated | `3180` |
| expected_insns | `805` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb4b40642f3271e9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 770 |
| raw mem_writes | 5638 |
| stmts after lifting | 1866 |
| constant-only writes before fold | 1001 |
| constant-only writes after fold  | 1001 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 481 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.65 |

## Final register state (meta.final_regs)

```
   rax = 0xeb4b40642f325fd7
   rcx = 0xeb4b40642f325fd7
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xeb4b40642f3271eb
```

## CSE common sub-expressions

```
    t1 = (v3091 + v3316)
    t2 = (v4281 ^ v4277)
    t3 = (v4283 * v4277)
    t4 = (v4294 >> 0x3c)
    t5 = (v4303 >> 0x20)
    t6 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
    t7 = (v4312 ^ v4290)
    t8 = (v4328 ^ v4326)
    t9 = (v4332 * v4326)
   t10 = (v4343 >> 0x3c)
   t11 = (v4352 >> 0x20)
   t12 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t13 = (v4319 * v4277)
   t14 = (v4361 ^ v4339)
   t15 = (v4372 * v4326)
   t16 = (v4379 ^ v4368)
   t17 = (v4392 ^ v4390)
   t18 = (v4396 * v4390)
   t19 = (v4407 >> 0x3c)
   t20 = (v4416 >> 0x20)
   t21 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
   t22 = (v4432 + v4383)
   t23 = (v4425 ^ v4403)
   t24 = (v4442 * v4390)
   t25 = (v4449 ^ v4368)
   t26 = (v4460 ^ v4453)
   t27 = (v4471 ^ v4469)
   t28 = (v4473 * v4469)
   t29 = (v4484 >> 0x3c)
   t30 = (v4493 >> 0x20)
   t31 = (v4495 >> (zext<64>(extract<7:0>(v4486)) & 0x3f))
   t32 = (v4502 ^ v4480)
   t33 = (v4509 * v4469)
   t34 = (v4516 ^ v4368)
   t35 = (v4527 ^ v4520)
   t36 = (v4529 | v4462)
   t37 = concat(0x0, ((v4548 == 1) ? 0x1 : 0x0))
   t38 = (v4554 ^ v4552)
   t39 = (v4556 * v4552)
   t40 = (v4567 >> 0x3c)
   t41 = (v4576 >> 0x20)
   t42 = (v4578 >> (zext<64>(extract<7:0>(v4569)) & 0x3f))
   t43 = (v4585 ^ v4563)
   t44 = (v4592 * v4552)
   t45 = (v4599 ^ v4368)
   t46 = concat(0x0, ((v4625 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4629)
   t48 = (v4630 * v4434)
   t49 = (v4645 ^ v4641)
   t50 = (v4647 * v4641)
   t51 = (v4658 >> 0x3c)
   t52 = (v4667 >> 0x20)
   t53 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t54 = (v4685 ^ v4683)
   t55 = (v4687 * v4683)
   t56 = (v4698 >> 0x3c)
   t57 = (v4707 >> 0x20)
   t58 = (v4709 >> (zext<64>(extract<7:0>(v4700)) & 0x3f))
   t59 = (v4676 ^ v4654)
   t60 = (v4723 * v4641)
   t61 = (v4716 ^ v4694)
   t62 = (v4734 * v4683)
   t63 = (v4741 ^ v4730)
   t64 = (v4752 ^ v4745)
   t65 = (v4763 ^ v4761)
   t66 = (v4765 * v4761)
   t67 = (v4776 >> 0x3c)
   t68 = (v4785 >> 0x20)
   t69 = (v4787 >> (zext<64>(extract<7:0>(v4778)) & 0x3f))
   t70 = (v4794 ^ v4772)
   t71 = (v4801 * v4761)
   t72 = (v4808 ^ v4730)
   t73 = (v4819 ^ v4812)
   t74 = (v4830 ^ v4828)
   t75 = (v4832 * v4828)
   t76 = (v4843 >> 0x3c)
   t77 = (v4852 >> 0x20)
   t78 = (v4854 >> (zext<64>(extract<7:0>(v4845)) & 0x3f))
   t79 = (v4821 | v4754)
   t80 = (v4861 ^ v4839)
   t81 = (v4875 * v4828)
   t82 = (v4882 ^ v4730)
   t83 = (v4893 ^ v4886)
   t84 = (v4913 - v4637)
   t85 = (v4915 + 0xe727b)
   t86 = (v4895 | v4868)
   t87 = concat(0x0, ((v4949 == 1) ? 0x1 : 0x0))
   t88 = (v4957 ^ v4955)
   t89 = (v4959 * v4955)
   t90 = (v4970 >> 0x3c)
   t91 = (v4979 >> 0x20)
   t92 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
   t93 = zext<?>(v5008)
   t94 = (v4988 ^ v4966)
   t95 = (v5029 * v4955)
   t96 = (v5036 ^ v4730)
   t97 = (v5058 + v4637)
   t98 = (v4637 + v4933)
   t99 = (v5087 - v5079)
  t100 = (v5097 + v5089)
  t101 = (v5111 ^ v5107)
  t102 = (v5113 * v5107)
  t103 = (v5124 >> 0x3c)
  t104 = (v5133 >> 0x20)
  t105 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
  t106 = (v5142 ^ v5120)
  t107 = (v5158 ^ v5156)
  t108 = (v5160 * v5156)
  t109 = (v5171 >> 0x3c)
  t110 = (v5180 >> 0x20)
  t111 = (v5182 >> (zext<64>(extract<7:0>(v5173)) & 0x3f))
  t112 = (v5149 * v5107)
  t113 = (v5189 ^ v5167)
  t114 = (v5200 * v5156)
  t115 = (v5207 ^ v5196)
  t116 = (v5220 ^ v5218)
  t117 = (v5222 * v5218)
  t118 = (v5233 >> 0x3c)
  t119 = (v5242 >> 0x20)
  t120 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
  t121 = (v5258 ^ v5211)
  t122 = (v5251 ^ v5229)
  t123 = (v5280 * v5218)
  t124 = (v5287 ^ v5196)
  t125 = (v5298 ^ v5291)
  t126 = (v5099 * v5016)
  t127 = (v5079 + v5320)
  t128 = (v5345 - v5337)
  t129 = (v5372 | v5307)
  t130 = concat(extract<63:8>(v5291), ((v5379 == 1) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v5291), 0x0)
  t132 = (v5392 ^ v5390)
  t133 = (v5394 * v5390)
  t134 = (v5405 >> 0x3c)
  t135 = (v5414 >> 0x20)
  t136 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
  t137 = (v5423 ^ v5401)
  t138 = (v5430 * v5390)
  t139 = (v5437 ^ v5196)
  t140 = (v5448 ^ v5441)
  t141 = concat(0x0, ((v5455 == 1) ? 0x1 : 0x0))
  t142 = (v5109 ^ v5470)
  t143 = (v5472 * v5470)
  t144 = (v5483 >> 0x3c)
  t145 = (v5492 >> 0x20)
  t146 = (v5494 >> (zext<64>(extract<7:0>(v5485)) & 0x3f))
  t147 = (v5501 ^ v5479)
  t148 = (v5508 * v5470)
  t149 = (v5515 ^ v5196)
  t150 = (v5519 - v5337)
  t151 = (v5542 + v5534)
  t152 = (v5601 - v5593)
  t153 = (v5636 - v5628)
  t154 = (v4933 + v5060)
  t155 = (v5646 + v5320)
  t156 = (v5686 + v5678)
  t157 = (v5725 - v5732)
  t158 = (v5742 + v5734)
  t159 = (v5752 | v4931)
  t160 = (v5754 * v5744)
  t161 = (v5732 + v5761)
  t162 = (v5775 - v5765)
  t163 = (v5790 + v5782)
  t164 = (v5834 - v5765)
  t165 = -(v5851)
  t166 = (v5909 - v5911)
  t167 = (v5944 - v5937)
  t168 = (v5954 + v5946)
  t169 = (v5450 | v5260)
  t170 = concat(extract<63:8>(v5320), 0x1)
  t171 = (v5964 | v5300)
  t172 = concat(extract<63:8>(v5933), ((v5989 == 0) ? 0x1 : 0x0))
  t173 = concat(extract<63:8>(v5933), (((v5989 == 0) ? 0x1 : 0x0) | 0x1))
  t174 = concat(extract<63:8>(v5933), ((((v5989 == 0) ? 0x1 : 0x0) | 0x1) & 0xb3))
  t175 = concat(0x0, ((((v5989 == 0) ? 0x1 : 0x0) | 0x1) & 0xb3))
  t176 = zext<?>(v6054)
  t177 = (v6059 * v5956)
  t178 = (v6072 + v6066)
  t179 = (v6090 | v6092)
  t180 = (v6088 + v6092)
  t181 = (v6101 - v6094)
  t182 = (v6103 & v6115)
  t183 = (v6092 >> 0x21)
  t184 = zext<?>(v6147)
  t185 = zext<?>(v6163)
  t186 = (v6105 & v6115)
  t187 = zext<?>(v6187)
  t188 = (v6188 << 0x21)
  t189 = (v6172 - v6216)
  t190 = (v6218 + v6214)
  t191 = (v6281 * v6289)
  t192 = (v6275 + v6291)
  t193 = -(v6301)
  t194 = (v6279 + v6291)
  t195 = (v6359 - v6291)
  t196 = (v6351 - v6291)
  t197 = (v6454 * v6055)
  t198 = (v6460 - v6456)
  t199 = (v6456 + v3296)
  t200 = (v6480 + v6478)
  t201 = (v6534 + v5040)
  t202 = (v6542 * v6289)
  t203 = (v6524 - v6550)
  t204 = (v6564 + v6562)
  t205 = (v6550 + v6515)
  t206 = (v6582 + v6574)
  t207 = (v6619 + v5060)
  t208 = (v6660 * v6289)
  t209 = (v6654 - v6668)
  t210 = (v6680 + v6672)
  t211 = (v6702 + v6694)
  t212 = (v6724 + v6716)
  t213 = (v6746 + v6738)
  t214 = (v6760 + v6668)
  t215 = (v6808 + v6800)
  t216 = (v6810 + v5702)
  t217 = extract<63:56>(v2048)
  t218 = extract<55:48>(v2048)
  t219 = extract<47:40>(v2048)
  t220 = extract<39:32>(v2048)
  t221 = extract<31:24>(v2048)
  t222 = extract<23:16>(v2048)
  t223 = extract<15:8>(v2048)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2054)
  t232 = extract<55:48>(v2054)
  t233 = extract<47:40>(v2054)
  t234 = extract<39:32>(v2054)
  t235 = extract<31:24>(v2054)
  t236 = extract<23:16>(v2054)
  t237 = extract<15:8>(v2054)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2056)
  t246 = extract<55:48>(v2056)
  t247 = extract<47:40>(v2056)
  t248 = extract<39:32>(v2056)
  t249 = extract<31:24>(v2056)
  t250 = extract<23:16>(v2056)
  t251 = extract<15:8>(v2056)
  t252 = extract<63:56>(v2051)
  t253 = extract<55:48>(v2051)
  t254 = extract<47:40>(v2051)
  t255 = extract<39:32>(v2051)
  t256 = extract<31:24>(v2051)
  t257 = extract<23:16>(v2051)
  t258 = extract<15:8>(v2051)
  t259 = extract<63:56>(v2053)
  t260 = extract<55:48>(v2053)
  t261 = extract<47:40>(v2053)
  t262 = extract<39:32>(v2053)
  t263 = extract<31:24>(v2053)
  t264 = extract<23:16>(v2053)
  t265 = extract<15:8>(v2053)
  t266 = extract<63:56>(v2055)
  t267 = extract<55:48>(v2055)
  t268 = extract<47:40>(v2055)
  t269 = extract<39:32>(v2055)
  t270 = extract<31:24>(v2055)
  t271 = extract<23:16>(v2055)
  t272 = extract<15:8>(v2055)
  t273 = extract<63:56>(v2057)
  t274 = extract<55:48>(v2057)
  t275 = extract<47:40>(v2057)
  t276 = extract<39:32>(v2057)
  t277 = extract<31:24>(v2057)
  t278 = extract<23:16>(v2057)
  t279 = extract<15:8>(v2057)
  t280 = extract<63:56>(v2403)
  t281 = extract<55:48>(v2403)
  t282 = extract<47:40>(v2403)
  t283 = extract<39:32>(v2403)
  t284 = extract<31:24>(v2403)
  t285 = extract<23:16>(v2403)
  t286 = extract<15:8>(v2403)
  t287 = extract<63:56>(v2059)
  t288 = extract<55:48>(v2059)
  t289 = extract<47:40>(v2059)
  t290 = extract<39:32>(v2059)
  t291 = extract<31:24>(v2059)
  t292 = extract<23:16>(v2059)
  t293 = extract<15:8>(v2059)
  t294 = extract<63:56>(v2049)
  t295 = extract<55:48>(v2049)
  t296 = extract<47:40>(v2049)
  t297 = extract<39:32>(v2049)
  t298 = extract<31:24>(v2049)
  t299 = extract<23:16>(v2049)
  t300 = extract<15:8>(v2049)
  t301 = extract<63:56>(v2972)
  t302 = extract<55:48>(v2972)
  t303 = extract<47:40>(v2972)
  t304 = extract<39:32>(v2972)
  t305 = extract<31:24>(v2972)
  t306 = extract<23:16>(v2972)
  t307 = extract<15:8>(v2972)
  t308 = extract<63:56>(v2985)
  t309 = extract<55:48>(v2985)
  t310 = extract<47:40>(v2985)
  t311 = extract<39:32>(v2985)
  t312 = extract<31:24>(v2985)
  t313 = extract<23:16>(v2985)
  t314 = extract<15:8>(v2985)
  t315 = extract<63:56>(v2998)
  t316 = extract<55:48>(v2998)
  t317 = extract<47:40>(v2998)
  t318 = extract<39:32>(v2998)
  t319 = extract<31:24>(v2998)
  t320 = extract<23:16>(v2998)
  t321 = extract<15:8>(v2998)
  t322 = extract<63:56>(v3011)
  t323 = extract<55:48>(v3011)
  t324 = extract<47:40>(v3011)
  t325 = extract<39:32>(v3011)
  t326 = extract<31:24>(v3011)
  t327 = extract<23:16>(v3011)
  t328 = extract<15:8>(v3011)
  t329 = extract<63:56>(v3026)
  t330 = extract<55:48>(v3026)
  t331 = extract<47:40>(v3026)
  t332 = extract<39:32>(v3026)
  t333 = extract<31:24>(v3026)
  t334 = extract<23:16>(v3026)
  t335 = extract<15:8>(v3026)
  t336 = extract<63:56>(v3052)
  t337 = extract<55:48>(v3052)
  t338 = extract<47:40>(v3052)
  t339 = extract<39:32>(v3052)
  t340 = extract<31:24>(v3052)
  t341 = extract<23:16>(v3052)
  t342 = extract<15:8>(v3052)
  t343 = extract<63:56>(v3065)
  t344 = extract<55:48>(v3065)
  t345 = extract<47:40>(v3065)
  t346 = extract<39:32>(v3065)
  t347 = extract<31:24>(v3065)
  t348 = extract<23:16>(v3065)
  t349 = extract<15:8>(v3065)
  t350 = extract<63:56>(v3335)
  t351 = extract<55:48>(v3335)
  t352 = extract<47:40>(v3335)
  t353 = extract<39:32>(v3335)
  t354 = extract<31:24>(v3335)
  t355 = extract<23:16>(v3335)
  t356 = extract<15:8>(v3335)
  t357 = (v4603 - v4610)
  t358 = (extract<31:0>(v4627) & extract<31:0>(v4550))
  t359 = (extract<31:0>(v4953) & 0x1)
  t360 = extract<63:56>(v5009)
  t361 = extract<55:48>(v5009)
  t362 = extract<47:40>(v5009)
  t363 = extract<39:32>(v5009)
  t364 = extract<31:24>(v5008)
  t365 = extract<23:16>(v5008)
  t366 = extract<15:8>(v5008)
  t367 = extract<63:56>(v5040)
  t368 = extract<55:48>(v5040)
  t369 = extract<47:40>(v5040)
  t370 = extract<39:32>(v5040)
  t371 = extract<31:24>(v5040)
  t372 = extract<23:16>(v5040)
  t373 = extract<15:8>(v5040)
  t374 = extract<63:56>(v5060)
  t375 = extract<55:48>(v5060)
  t376 = extract<47:40>(v5060)
  t377 = extract<39:32>(v5060)
  t378 = extract<31:24>(v5060)
  t379 = extract<23:16>(v5060)
  t380 = extract<15:8>(v5060)
  t381 = extract<63:56>(v5260)
  t382 = extract<55:48>(v5260)
  t383 = extract<47:40>(v5260)
  t384 = extract<39:32>(v5260)
  t385 = extract<31:24>(v5260)
  t386 = extract<23:16>(v5260)
  t387 = extract<15:8>(v5260)
  t388 = extract<63:56>(v5300)
  t389 = extract<55:48>(v5300)
  t390 = extract<47:40>(v5300)
  t391 = extract<39:32>(v5300)
  t392 = extract<31:24>(v5300)
  t393 = extract<23:16>(v5300)
  t394 = extract<15:8>(v5300)
  t395 = extract<63:56>(v5702)
  t396 = extract<55:48>(v5702)
  t397 = extract<47:40>(v5702)
  t398 = extract<39:32>(v5702)
  t399 = extract<31:24>(v5702)
  t400 = extract<23:16>(v5702)
  t401 = extract<15:8>(v5702)
  t402 = extract<63:56>(v5993)
  t403 = extract<55:48>(v5993)
  t404 = extract<47:40>(v5993)
  t405 = extract<39:32>(v5993)
  t406 = extract<31:24>(v5993)
  t407 = extract<23:16>(v5993)
  t408 = extract<15:8>(v5993)
  t409 = extract<63:56>(v5901)
  t410 = extract<55:48>(v5901)
  t411 = extract<47:40>(v5901)
  t412 = extract<39:32>(v5901)
  t413 = extract<31:24>(v5901)
  t414 = extract<23:16>(v5901)
  t415 = extract<15:8>(v5901)
  t416 = extract<63:56>(v5933)
  t417 = extract<55:48>(v5933)
  t418 = extract<47:40>(v5933)
  t419 = extract<39:32>(v5933)
  t420 = extract<31:24>(v5933)
  t421 = extract<23:16>(v5933)
  t422 = extract<15:8>(v5933)
  t423 = ((((v5989 == 0) ? 0x1 : 0x0) | 0x1) & 0xb3)
  t424 = zext<?>(v6053)
  t425 = (0x4cf2ed28 | extract<31:0>(v6138))
  t426 = (v6124 - v6117)
  t427 = ((0x4cf2ed28 + extract<31:0>(v6138)) + zext<?>(v6157))
  t428 = (v6124 - v6172)
  t429 = (v6163 - (v6147 + zext<?>(v6181)))
  t430 = extract<63:56>(v6080)
  t431 = extract<55:48>(v6080)
  t432 = extract<47:40>(v6080)
  t433 = extract<39:32>(v6080)
  t434 = extract<31:24>(v6080)
  t435 = extract<23:16>(v6080)
  t436 = extract<15:8>(v6080)
  t437 = extract<63:56>(v6238)
  t438 = extract<55:48>(v6238)
  t439 = extract<47:40>(v6238)
  t440 = extract<39:32>(v6238)
  t441 = extract<31:24>(v6238)
  t442 = extract<23:16>(v6238)
  t443 = extract<15:8>(v6238)
  t444 = extract<63:56>(v6435)
  t445 = extract<55:48>(v6435)
  t446 = extract<47:40>(v6435)
  t447 = extract<39:32>(v6435)
  t448 = extract<31:24>(v6435)
  t449 = extract<23:16>(v6435)
  t450 = extract<15:8>(v6435)
  t451 = extract<63:56>(v6494)
  t452 = extract<55:48>(v6494)
  t453 = extract<47:40>(v6494)
  t454 = extract<39:32>(v6494)
  t455 = extract<31:24>(v6494)
  t456 = extract<23:16>(v6494)
  t457 = extract<15:8>(v6494)
  t458 = extract<63:56>(v6596)
  t459 = extract<55:48>(v6596)
  t460 = extract<47:40>(v6596)
  t461 = extract<39:32>(v6596)
  t462 = extract<31:24>(v6596)
  t463 = extract<23:16>(v6596)
  t464 = extract<15:8>(v6596)
  t465 = extract<63:56>(v6627)
  t466 = extract<55:48>(v6627)
  t467 = extract<47:40>(v6627)
  t468 = extract<39:32>(v6627)
  t469 = extract<31:24>(v6627)
  t470 = extract<23:16>(v6627)
  t471 = extract<15:8>(v6627)
  t472 = extract<7:0>(v6884)
  t473 = (0x2 * extract<7:0>(v6884))
  t474 = (0x3 * extract<7:0>(v6884))
  t475 = (0x4 * extract<7:0>(v6884))
  t476 = (0x5 * extract<7:0>(v6884))
  t477 = (0x6 * extract<7:0>(v6884))
  t478 = (0x7 * extract<7:0>(v6884))
  t479 = (0x8 * extract<7:0>(v6884))
  t480 = (0x9 * extract<7:0>(v6884))
  t481 = (0xa * extract<7:0>(v6884))
  t482 = (0xb * extract<7:0>(v6884))
  t483 = (0xc * extract<7:0>(v6884))
  t484 = (0xd * extract<7:0>(v6884))
  t485 = (0xe * extract<7:0>(v6884))
  t486 = (0xf * extract<7:0>(v6884))
  t487 = (0x10 * extract<7:0>(v6884))
  t488 = (0x11 * extract<7:0>(v6884))
  t489 = (0x12 * extract<7:0>(v6884))
  t490 = (0x13 * extract<7:0>(v6884))
  t491 = (0x14 * extract<7:0>(v6884))
  t492 = (0x15 * extract<7:0>(v6884))
  t493 = (0x16 * extract<7:0>(v6884))
  t494 = (0x17 * extract<7:0>(v6884))
  t495 = (0x18 * extract<7:0>(v6884))
  t496 = (0x19 * extract<7:0>(v6884))
  t497 = (0x1a * extract<7:0>(v6884))
  t498 = (0x1b * extract<7:0>(v6884))
  t499 = (0x1c * extract<7:0>(v6884))
  t500 = (0x1d * extract<7:0>(v6884))
  t501 = (0x1e * extract<7:0>(v6884))
  t502 = (0x1f * extract<7:0>(v6884))
  t503 = (0x20 * extract<7:0>(v6884))
  t504 = (0x21 * extract<7:0>(v6884))
  t505 = (0x22 * extract<7:0>(v6884))
  t506 = (0x23 * extract<7:0>(v6884))
  t507 = (0x24 * extract<7:0>(v6884))
  t508 = (0x25 * extract<7:0>(v6884))
  t509 = (0x26 * extract<7:0>(v6884))
  t510 = (0x27 * extract<7:0>(v6884))
  t511 = (0x28 * extract<7:0>(v6884))
  t512 = (0x29 * extract<7:0>(v6884))
  t513 = (0x2a * extract<7:0>(v6884))
  t514 = (0x2b * extract<7:0>(v6884))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b7a3b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d12c4b: mov rbp, rsp
    rbp = v2796;

    // 0x141d12c55: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d12c5d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141d12c69: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v2757;

    // 0x141d12c99: mov r11, rdi
    r11 = v2869;

    // 0x141d12cd0: add rdi, r11
    rdi = v2873;

    // 0x141d12ce6: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141d12cef: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141d12cfb: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141d12d04: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141d12d13: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141d12d1b: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141d12d2a: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141d12d36: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141d12d45: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141d12d51: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141d12d60: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141d12da7: add r8, r11
    r8 = v2873;

    // 0x141d12dd3: add r8, r11
    r8 = v2873;

    // 0x141d12e4c: add rcx, rsi
    rcx = t1;

    // 0x141d12e5a: add r15, r11
    r15 = v2873;

    // 0x141d12e6c: add r8, r11
    r8 = v2873;

    // 0x141d12e77: mov rbx, rax
    rbx = v2863;

    // 0x141d12ea1: mov r8, rdx
    r8 = v3024;

    // 0x141d12eb7: imul rsi, rax
    rsi = v3480;

    // 0x141d12f34: add r12, r11
    r12 = v2873;

    // 0x141d12f42: add rcx, rdi
    rcx = v3639;

    // 0x141d12f49: mov r13, qword ptr [rbp - 0x60]
    r13 = v3039;

    // 0x141d12f4d: mov rcx, r13
    rcx = v3664;

    // 0x141d12f5e: mov rax, rcx
    rax = v3668;

    // 0x141d12f64: mov r8, rax
    r8 = v3679;

    // 0x141d12f67: sub r12, rdi
    r12 = v3631;

    // 0x141d12f76: mov rax, r13
    rax = v3664;

    // 0x141d12f8d: mov rsi, rax
    rsi = v3717;

    // 0x141d12f96: add rsi, r8
    rsi = v3684;

    // 0x141d12fc9: mov rcx, rsi
    rcx = v3736;

    // 0x141d12fd0: mov r13, rsi
    r13 = v3736;

    // 0x141d13016: mov r8, rsi
    r8 = v3736;

    // 0x141d13067: mov rax, qword ptr [rbp - 0x40]
    rax = v3316;

    // 0x141d1306b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3393;

    // 0x141d130b7: mov rax, qword ptr [rbp - 0x68]
    rax = v2831;

    // 0x141d130d2: mov r13, r14
    r13 = v2844;

    // 0x141d130e1: sub rdx, rcx
    rdx = v4227;

    // 0x141d130f1: add rcx, rsi
    rcx = v4150;

    // 0x141d130f9: add rax, rcx
    rax = v4257;

    // 0x141d13106: mov r8, qword ptr [rbp - 0x50]
    r8 = v2972;

    // 0x141d1310a: mov rdi, r8
    rdi = v4279;

    // 0x141d1310d: xor rdi, rsi
    rdi = t2;

    // 0x141d13110: imul rdi, rsi
    rdi = t3;

    // 0x141d13114: mov rcx, rdi
    rcx = v4290;

    // 0x141d13117: shr rcx, 0x3c
    rcx = t4;

    // 0x141d1311b: mov rdx, rdi
    rdx = v4290;

    // 0x141d1311e: shr rdx, 0x20
    rdx = t5;

    // 0x141d13122: shr rdx, cl
    rdx = t6;

    // 0x141d13125: xor rdx, rdi
    rdx = t7;

    // 0x141d13132: mov r9, r8
    r9 = v4279;

    // 0x141d13135: mov r10, r8
    r10 = v4279;

    // 0x141d13138: xor r9, rdi
    r9 = t8;

    // 0x141d1313b: imul r9, rdi
    r9 = t9;

    // 0x141d1313f: mov rcx, r9
    rcx = v4339;

    // 0x141d13142: shr rcx, 0x3c
    rcx = t10;

    // 0x141d13146: mov r8, r9
    r8 = v4339;

    // 0x141d13149: shr r8, 0x20
    r8 = t11;

    // 0x141d1314d: shr r8, cl
    r8 = t12;

    // 0x141d13150: imul rdx, rsi
    rdx = t13;

    // 0x141d13154: xor r8, r9
    r8 = t14;

    // 0x141d13157: imul r8, rdi
    r8 = t15;

    // 0x141d1315b: xor r8, rdx
    r8 = t16;

    // 0x141d13168: mov r9, r10
    r9 = v4330;

    // 0x141d1316b: mov r11, r10
    r11 = v4330;

    // 0x141d1316e: xor r9, rsi
    r9 = t17;

    // 0x141d13171: imul r9, rsi
    r9 = t18;

    // 0x141d13175: mov rcx, r9
    rcx = v4403;

    // 0x141d13178: shr rcx, 0x3c
    rcx = t19;

    // 0x141d1317c: mov r10, r9
    r10 = v4403;

    // 0x141d1317f: shr r10, 0x20
    r10 = t20;

    // 0x141d13183: shr r10, cl
    r10 = t21;

    // 0x141d13190: add rdi, r8
    rdi = t22;

    // 0x141d13193: xor r10, r9
    r10 = t23;

    // 0x141d13196: imul r10, rsi
    r10 = t24;

    // 0x141d1319a: xor r10, rdx
    r10 = t25;

    // 0x141d131a7: xor rsi, r10
    rsi = t26;

    // 0x141d131b4: mov r9, r11
    r9 = v4394;

    // 0x141d131b7: xor r9, r8
    r9 = t27;

    // 0x141d131ba: imul r9, r8
    r9 = t28;

    // 0x141d131be: mov rcx, r9
    rcx = v4480;

    // 0x141d131c1: shr rcx, 0x3c
    rcx = t29;

    // 0x141d131c5: mov r10, r9
    r10 = v4480;

    // 0x141d131c8: shr r10, 0x20
    r10 = t30;

    // 0x141d131cc: shr r10, cl
    r10 = t31;

    // 0x141d131cf: xor r10, r9
    r10 = t32;

    // 0x141d131d2: imul r10, r8
    r10 = t33;

    // 0x141d131d6: xor r10, rdx
    r10 = t34;

    // 0x141d131e3: xor rcx, r10
    rcx = t35;

    // 0x141d131e8: or rcx, rsi
    rcx = t36;

    // 0x141d131eb: sete bl
    rbx = t37;

    // 0x141d131f8: mov r8, r11
    r8 = v4394;

    // 0x141d131fb: xor r8, rsi
    r8 = t38;

    // 0x141d131fe: imul r8, rsi
    r8 = t39;

    // 0x141d13202: mov rcx, r8
    rcx = v4563;

    // 0x141d13205: shr rcx, 0x3c
    rcx = t40;

    // 0x141d13209: mov r9, r8
    r9 = v4563;

    // 0x141d1320c: shr r9, 0x20
    r9 = t41;

    // 0x141d13210: shr r9, cl
    r9 = t42;

    // 0x141d13213: xor r9, r8
    r9 = t43;

    // 0x141d13216: imul r9, rsi
    r9 = t44;

    // 0x141d1321a: xor r9, rdx
    r9 = t45;

    // 0x141d1322d: sete r15b
    r15 = t46;

    // 0x141d13231: and r15d, ebx
    r15 = t47;

    // 0x141d13234: imul r15, rdi
    r15 = t48;

    // 0x141d13242: mov r14, qword ptr [rbp - 0x30]
    r14 = v2998;

    // 0x141d13246: mov rdi, r14
    rdi = v4643;

    // 0x141d13249: xor rdi, rdx
    rdi = t49;

    // 0x141d1324c: imul rdi, rdx
    rdi = t50;

    // 0x141d13250: mov rcx, rdi
    rcx = v4654;

    // 0x141d13253: shr rcx, 0x3c
    rcx = t51;

    // 0x141d13257: mov r11, rdi
    r11 = v4654;

    // 0x141d1325a: shr r11, 0x20
    r11 = t52;

    // 0x141d1325e: shr r11, cl
    r11 = t53;

    // 0x141d1326b: mov r9, r14
    r9 = v4643;

    // 0x141d1326e: xor r9, r8
    r9 = t54;

    // 0x141d13271: imul r9, r8
    r9 = t55;

    // 0x141d13275: mov rcx, r9
    rcx = v4694;

    // 0x141d13278: shr rcx, 0x3c
    rcx = t56;

    // 0x141d1327c: mov r10, r9
    r10 = v4694;

    // 0x141d1327f: shr r10, 0x20
    r10 = t57;

    // 0x141d13283: shr r10, cl
    r10 = t58;

    // 0x141d13286: xor r11, rdi
    r11 = t59;

    // 0x141d13289: imul r11, rdx
    r11 = t60;

    // 0x141d1328d: xor r10, r9
    r10 = t61;

    // 0x141d13290: imul r10, r8
    r10 = t62;

    // 0x141d13294: xor r10, r11
    r10 = t63;

    // 0x141d132a1: xor rdx, r10
    rdx = t64;

    // 0x141d132ae: mov r8, r14
    r8 = v4643;

    // 0x141d132b1: xor r8, rdi
    r8 = t65;

    // 0x141d132b4: imul r8, rdi
    r8 = t66;

    // 0x141d132b8: mov rcx, r8
    rcx = v4772;

    // 0x141d132bb: shr rcx, 0x3c
    rcx = t67;

    // 0x141d132bf: mov r9, r8
    r9 = v4772;

    // 0x141d132c2: shr r9, 0x20
    r9 = t68;

    // 0x141d132c6: shr r9, cl
    r9 = t69;

    // 0x141d132c9: xor r9, r8
    r9 = t70;

    // 0x141d132cc: imul r9, rdi
    r9 = t71;

    // 0x141d132d0: xor r9, r11
    r9 = t72;

    // 0x141d132dd: xor rdi, r9
    rdi = t73;

    // 0x141d132ea: mov r9, r14
    r9 = v4643;

    // 0x141d132ed: xor r9, r8
    r9 = t74;

    // 0x141d132f0: imul r9, r8
    r9 = t75;

    // 0x141d132f4: mov rcx, r9
    rcx = v4839;

    // 0x141d132f7: shr rcx, 0x3c
    rcx = t76;

    // 0x141d132fb: mov r10, r9
    r10 = v4839;

    // 0x141d132fe: shr r10, 0x20
    r10 = t77;

    // 0x141d13302: shr r10, cl
    r10 = t78;

    // 0x141d13305: or rdi, rdx
    rdi = t79;

    // 0x141d13308: xor r10, r9
    r10 = t80;

    // 0x141d1330b: imul r10, r8
    r10 = t81;

    // 0x141d1330f: xor r10, r11
    r10 = t82;

    // 0x141d1331c: xor rcx, r10
    rcx = t83;

    // 0x141d1331f: mov r9, qword ptr [rbp - 0x28]
    r9 = v3438;

    // 0x141d13333: sub rsi, r15
    rsi = t84;

    // 0x141d13336: add rsi, 0xe727b
    rsi = t85;

    // 0x141d13341: imul rsi, r8
    rsi = v4923;

    // 0x141d13347: or rcx, rdi
    rcx = t86;

    // 0x141d1334a: sete dl
    rdx = t87;

    // 0x141d1334d: mov r10, rdx
    r10 = v4951;

    // 0x141d1335a: mov rdx, r14
    rdx = v4643;

    // 0x141d1335d: xor rdx, rdi
    rdx = t88;

    // 0x141d13360: imul rdx, rdi
    rdx = t89;

    // 0x141d13364: mov rcx, rdx
    rcx = v4966;

    // 0x141d13367: shr rcx, 0x3c
    rcx = t90;

    // 0x141d1336b: mov rbx, rdx
    rbx = v4966;

    // 0x141d1336e: shr rbx, 0x20
    rbx = t91;

    // 0x141d13372: shr rbx, cl
    rbx = t92;

    // 0x141d13375: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3645;

    // 0x141d1337d: and r10d, r9d
    r10 = t93;

    // 0x141d13380: mov r12, r10
    r12 = v5009;

    // 0x141d13387: xor rbx, rdx
    rbx = t94;

    // 0x141d1338a: imul rbx, rdi
    rbx = t95;

    // 0x141d1338e: xor rbx, r11
    rbx = t96;

    // 0x141d13398: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x141d1339c: add rax, r15
    rax = t97;

    // 0x141d133a3: add r15, rsi
    r15 = t98;

    // 0x141d133a6: mov rax, rbx
    rax = v5040;

    // 0x141d133a9: sub rax, r15
    rax = t99;

    // 0x141d133b6: add r13, rax
    r13 = t100;

    // 0x141d133c3: mov r10, qword ptr [rbp - 0x58]
    r10 = v3065;

    // 0x141d133c7: mov r9, r10
    r9 = v5109;

    // 0x141d133ca: xor r9, rdi
    r9 = t101;

    // 0x141d133cd: imul r9, rdi
    r9 = t102;

    // 0x141d133d1: mov rcx, r9
    rcx = v5120;

    // 0x141d133d4: shr rcx, 0x3c
    rcx = t103;

    // 0x141d133d8: mov rdx, r9
    rdx = v5120;

    // 0x141d133db: shr rdx, 0x20
    rdx = t104;

    // 0x141d133df: shr rdx, cl
    rdx = t105;

    // 0x141d133e2: xor rdx, r9
    rdx = t106;

    // 0x141d133ef: mov r14, r10
    r14 = v5109;

    // 0x141d133f2: xor r14, r11
    r14 = t107;

    // 0x141d133f5: imul r14, r11
    r14 = t108;

    // 0x141d133f9: mov rcx, r14
    rcx = v5167;

    // 0x141d133fc: shr rcx, 0x3c
    rcx = t109;

    // 0x141d13400: mov r9, r14
    r9 = v5167;

    // 0x141d13403: shr r9, 0x20
    r9 = t110;

    // 0x141d13407: shr r9, cl
    r9 = t111;

    // 0x141d1340a: imul rdx, rdi
    rdx = t112;

    // 0x141d1340e: xor r9, r14
    r9 = t113;

    // 0x141d13411: imul r9, r11
    r9 = t114;

    // 0x141d13415: xor r9, rdx
    r9 = t115;

    // 0x141d13422: mov r11, r10
    r11 = v5109;

    // 0x141d13425: xor r11, rdi
    r11 = t116;

    // 0x141d13428: imul r11, rdi
    r11 = t117;

    // 0x141d1342c: mov rcx, r11
    rcx = v5229;

    // 0x141d1342f: shr rcx, 0x3c
    rcx = t118;

    // 0x141d13433: mov r14, r11
    r14 = v5229;

    // 0x141d13436: shr r14, 0x20
    r14 = t119;

    // 0x141d1343a: shr r14, cl
    r14 = t120;

    // 0x141d13447: xor rax, r9
    rax = t121;

    // 0x141d1344a: mov r9, rax
    r9 = v5260;

    // 0x141d13451: xor r14, r11
    r14 = t122;

    // 0x141d13454: imul r14, rdi
    r14 = t123;

    // 0x141d13458: xor r14, rdx
    r14 = t124;

    // 0x141d13465: xor rax, r14
    rax = t125;

    // 0x141d13468: mov r11, rax
    r11 = v5300;

    // 0x141d13472: imul r13, r12
    r13 = t126;

    // 0x141d13476: mov rax, qword ptr [rbp - 0x10]
    rax = v3523;

    // 0x141d1347c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2844;

    // 0x141d13482: add r15, r13
    r15 = t127;

    // 0x141d1348f: sub rdi, r15
    rdi = t128;

    // 0x141d1349d: mov rcx, r9
    rcx = v5267;

    // 0x141d134a0: or rcx, r11
    rcx = t129;

    // 0x141d134a3: sete r14b
    r14 = t130;

    // 0x141d134a7: and r14b, al
    r14 = t131;

    // 0x141d134b4: mov rax, r10
    rax = v5109;

    // 0x141d134b7: xor rax, r9
    rax = t132;

    // 0x141d134ba: imul rax, r9
    rax = t133;

    // 0x141d134be: mov rcx, rax
    rcx = v5401;

    // 0x141d134c1: shr rcx, 0x3c
    rcx = t134;

    // 0x141d134c5: mov r12, rax
    r12 = v5401;

    // 0x141d134c8: shr r12, 0x20
    r12 = t135;

    // 0x141d134cc: shr r12, cl
    r12 = t136;

    // 0x141d134cf: xor r12, rax
    r12 = t137;

    // 0x141d134d2: imul r12, r9
    r12 = t138;

    // 0x141d134d6: xor r12, rdx
    r12 = t139;

    // 0x141d134e3: xor r9, r12
    r9 = t140;

    // 0x141d134ec: sete r11b
    r11 = t141;

    // 0x141d13501: xor r10, rax
    r10 = t142;

    // 0x141d13504: imul r10, rax
    r10 = t143;

    // 0x141d13508: mov rcx, r10
    rcx = v5479;

    // 0x141d1350b: shr rcx, 0x3c
    rcx = t144;

    // 0x141d1350f: mov r12, r10
    r12 = v5479;

    // 0x141d13512: shr r12, 0x20
    r12 = t145;

    // 0x141d13516: shr r12, cl
    r12 = t146;

    // 0x141d13519: xor r12, r10
    r12 = t147;

    // 0x141d1351c: imul r12, rax
    r12 = t148;

    // 0x141d13520: xor r12, rdx
    r12 = t149;

    // 0x141d13523: sub r12, r15
    r12 = t150;

    // 0x141d13526: sub r12, rdi
    r12 = v5526;

    // 0x141d13533: add rax, r12
    rax = t151;

    // 0x141d13538: mov r14, qword ptr [rbp - 0x18]
    r14 = v2863;

    // 0x141d1354e: add r15, rdi
    r15 = v5337;

    // 0x141d13551: add r15, rax
    r15 = v5585;

    // 0x141d1355e: sub rdx, r15
    rdx = t152;

    // 0x141d1356c: add r15, rdx
    r15 = v5593;

    // 0x141d13579: sub rcx, r15
    rcx = t153;

    // 0x141d1357c: add rsi, qword ptr [rbp - 0x30]
    rsi = t154;

    // 0x141d13580: add rsi, r13
    rsi = t155;

    // 0x141d13583: add rsi, rdi
    rsi = v5654;

    // 0x141d13586: add rsi, rax
    rsi = v5662;

    // 0x141d13589: add rsi, rdx
    rsi = v5670;

    // 0x141d13596: add rax, rsi
    rax = t156;

    // 0x141d135a1: add rax, rcx
    rax = v5688;

    // 0x141d135b2: mov r15, rbx
    r15 = v5328;

    // 0x141d135b8: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2972;

    // 0x141d135bc: sub rax, rsi
    rax = t157;

    // 0x141d135c9: add rcx, rax
    rcx = t158;

    // 0x141d135cc: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5009;

    // 0x141d135d0: or rdx, r8
    rdx = t159;

    // 0x141d135d3: imul rdx, rcx
    rdx = t160;

    // 0x141d135d7: add rsi, rdx
    rsi = t161;

    // 0x141d135e7: sub rax, rsi
    rax = t162;

    // 0x141d135f4: add r10, rax
    r10 = t163;

    // 0x141d135f7: mov rbx, r11
    rbx = v5463;

    // 0x141d135fa: or rbx, qword ptr [rbp - 0x28]
    rbx = v5355;

    // 0x141d1360b: mov r11, qword ptr [rbp - 0xa0]
    r11 = v4051;

    // 0x141d13612: mov rdi, r11
    rdi = v5830;

    // 0x141d13618: sub rdi, rsi
    rdi = t164;

    // 0x141d1361b: lea rcx, [rsi + r10]
    rcx = v5765;

    // 0x141d1361f: add rdx, r10
    rdx = v5761;

    // 0x141d13622: sub rdi, r10
    rdi = v5841;

    // 0x141d13625: neg rdx
    rdx = t165;

    // 0x141d13628: mov rax, qword ptr [rbp - 0x10]
    rax = v5611;

    // 0x141d13630: add rcx, rdx
    rcx = v5849;

    // 0x141d13633: sub rdi, rdx
    rdi = v5859;

    // 0x141d1363a: add rdi, rcx
    rdi = v5881;

    // 0x141d1363d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3052;

    // 0x141d13644: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2985;

    // 0x141d1364b: sub rcx, rdx
    rcx = t166;

    // 0x141d13652: add rcx, rdx
    rcx = v5911;

    // 0x141d13655: mov rsi, rcx
    rsi = v5925;

    // 0x141d13665: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3011;

    // 0x141d1366c: sub rcx, rdx
    rcx = t167;

    // 0x141d13679: add r10, rcx
    r10 = t168;

    // 0x141d1367c: or r9, qword ptr [rbp - 0x80]
    r9 = t169;

    // 0x141d13685: mov r13b, byte ptr [rbp - 1]
    r13 = t170;

    // 0x141d1368c: or r9, qword ptr [rbp - 0x88]
    r9 = t171;

    // 0x141d13693: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x141d1369a: mov r9, qword ptr [rbp - 0x18]
    r9 = v5702;

    // 0x141d136ac: setne sil
    rsi = t172;

    // 0x141d136b0: or sil, r13b
    rsi = t173;

    // 0x141d136b3: and sil, cl
    rsi = t174;

    // 0x141d136b8: or cl, sil
    rcx = t175;

    // 0x141d136bb: movzx ecx, cl
    rcx = t176;

    // 0x141d136be: mov rsi, rcx
    rsi = v6055;

    // 0x141d136c1: or rsi, r14
    rsi = v6057;

    // 0x141d136c4: imul rsi, r10
    rsi = t177;

    // 0x141d136d5: add rdi, rsi
    rdi = t178;

    // 0x141d136d8: mov rsi, r11
    rsi = v5830;

    // 0x141d136db: mov r10, r11
    r10 = v5830;

    // 0x141d136de: mov r11, qword ptr [rbp - 0x58]
    r11 = v3065;

    // 0x141d136e2: or r10, r11
    r10 = t179;

    // 0x141d136e5: lea rdx, [rsi + r11]
    rdx = t180;

    // 0x141d136e9: mov r9, rdx
    r9 = v6101;

    // 0x141d136ec: sub rdx, r10
    rdx = t181;

    // 0x141d136ef: mov rax, rsi
    rax = v6088;

    // 0x141d136ff: and r9, r13
    r9 = t182;

    // 0x141d13706: shr r11, 0x21
    r11 = t183;

    // 0x141d1370d: or r10d, r11d
    r10 = t184;

    // 0x141d13713: adc esi, r11d
    rsi = t185;

    // 0x141d13716: and rdx, r13
    rdx = t186;

    // 0x141d1371c: sbb esi, r10d
    rsi = t187;

    // 0x141d13727: shl rsi, 0x21
    rsi = t188;

    // 0x141d1372b: mov rax, rsi
    rax = v6207;

    // 0x141d1372e: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3026;

    // 0x141d13735: sub rdx, rsi
    rdx = t189;

    // 0x141d13738: add rdx, rax
    rdx = t190;

    // 0x141d1373f: add rdx, rsi
    rdx = v6216;

    // 0x141d13754: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4150;

    // 0x141d1375c: mov r11, qword ptr [rbp - 0x60]
    r11 = v3039;

    // 0x141d13760: sub rsi, r11
    rsi = v6259;

    // 0x141d13763: imul rsi, r8
    rsi = v6267;

    // 0x141d13767: lea r9, [rsi + r11]
    r9 = v6275;

    // 0x141d1376e: mov r13, qword ptr [rbp - 0x20]
    r13 = v5009;

    // 0x141d13772: imul rdx, r13
    rdx = t191;

    // 0x141d13784: add rsi, rdx
    rsi = t192;

    // 0x141d13787: sub rdi, rsi
    rdi = t193;

    // 0x141d1378e: mov r10, qword ptr [rbp - 0xe8]
    r10 = v3078;

    // 0x141d137a0: lea rsi, [r11 + r10]
    rsi = v6321;

    // 0x141d137b5: add r10, r11
    r10 = v6343;

    // 0x141d137bb: lea rsi, [r9 + rdx]
    rsi = t194;

    // 0x141d137bf: sub rax, rdx
    rax = t195;

    // 0x141d137c2: sub r10, rdx
    r10 = t196;

    // 0x141d137c5: add rsi, rdi
    rsi = v6367;

    // 0x141d137c8: sub rax, rdi
    rax = v6369;

    // 0x141d137cb: sub r10, rdi
    r10 = v6377;

    // 0x141d137ce: mov r9, qword ptr [rbp - 0x10]
    r9 = v5611;

    // 0x141d137d6: add rsi, rax
    rsi = v6385;

    // 0x141d137d9: sub r10, rax
    r10 = v6401;

    // 0x141d137e0: add r10, rsi
    r10 = v6415;

    // 0x141d137eb: mov rax, qword ptr [rbp - 0xd0]
    rax = v3335;

    // 0x141d137f2: imul rax, rcx
    rax = t197;

    // 0x141d137f6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4070;

    // 0x141d137fa: sub rdx, rax
    rdx = t198;

    // 0x141d137fd: add rax, qword ptr [rbp - 0xd8]
    rax = t199;

    // 0x141d13804: mov rcx, rax
    rcx = v6470;

    // 0x141d13811: add rax, rcx
    rax = t200;

    // 0x141d13818: add rax, rdx
    rax = v6482;

    // 0x141d13830: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x141d13844: add rcx, qword ptr [rbp - 0x98]
    rcx = t201;

    // 0x141d1384b: imul rcx, r13
    rcx = t202;

    // 0x141d1384f: sub rdx, rcx
    rdx = t203;

    // 0x141d13852: mov rsi, rdx
    rsi = v6554;

    // 0x141d1385f: add rdx, rsi
    rdx = t204;

    // 0x141d13862: add rcx, rax
    rcx = t205;

    // 0x141d1386f: add rax, rcx
    rax = t206;

    // 0x141d13876: add rax, rdx
    rax = v6584;

    // 0x141d1388b: mov r10, qword ptr [rbp - 0x68]
    r10 = v2831;

    // 0x141d13892: add rax, qword ptr [rbp - 0x30]
    rax = t207;

    // 0x141d138a8: imul rax, r8
    rax = v6646;

    // 0x141d138b6: imul r8, rcx
    r8 = v6652;

    // 0x141d138c7: imul rcx, r13
    rcx = t208;

    // 0x141d138cb: sub r8, rcx
    r8 = t209;

    // 0x141d138d8: add rdx, r8
    rdx = t210;

    // 0x141d138e0: sub r8, rdx
    r8 = v6672;

    // 0x141d138ed: add rsi, r8
    rsi = t211;

    // 0x141d138f8: sub r8, rsi
    r8 = v6694;

    // 0x141d13905: add rdi, r8
    rdi = t212;

    // 0x141d1390c: sub r8, rdi
    r8 = v6716;

    // 0x141d13919: add r9, r8
    r9 = t213;

    // 0x141d13923: add rax, rcx
    rax = t214;

    // 0x141d13926: add rax, rdx
    rax = v6768;

    // 0x141d13929: add rax, rsi
    rax = v6776;

    // 0x141d1392c: add rax, rdi
    rax = v6784;

    // 0x141d1392f: add rax, r9
    rax = v6792;

    // 0x141d1393c: add rcx, rax
    rcx = t215;

    // 0x141d1393f: add rcx, qword ptr [rbp - 0x18]
    rcx = t216;

    // 0x141d1394a: pop rbp
    rbp = v2057;

    // 0x140474798: mov rsp, r12
    rsp = v5991;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5901;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5933;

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
    rsi = v6080;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6238;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6435;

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
    rdx = v6494;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404747a8: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t217;
    *(uint8_t*)0x7fff001fee4e = t218;
    *(uint8_t*)0x7fff001fee4d = t219;
    *(uint8_t*)0x7fff001fee4c = t220;
    *(uint8_t*)0x7fff001fee4b = t221;
    *(uint8_t*)0x7fff001fee4a = t222;
    *(uint8_t*)0x7fff001fee49 = t223;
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
    *(uint8_t*)0x7fff001fee77 = t224;
    *(uint8_t*)0x7fff001fee76 = t225;
    *(uint8_t*)0x7fff001fee75 = t226;
    *(uint8_t*)0x7fff001fee74 = t227;
    *(uint8_t*)0x7fff001fee73 = t228;
    *(uint8_t*)0x7fff001fee72 = t229;
    *(uint8_t*)0x7fff001fee71 = t230;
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
    *(uint8_t*)0x7fff001fee97 = t231;
    *(uint8_t*)0x7fff001fee96 = t232;
    *(uint8_t*)0x7fff001fee95 = t233;
    *(uint8_t*)0x7fff001fee94 = t234;
    *(uint8_t*)0x7fff001fee93 = t235;
    *(uint8_t*)0x7fff001fee92 = t236;
    *(uint8_t*)0x7fff001fee91 = t237;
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
    *(uint8_t*)0x7fff001feecf = t238;
    *(uint8_t*)0x7fff001feece = t239;
    *(uint8_t*)0x7fff001feecd = t240;
    *(uint8_t*)0x7fff001feecc = t241;
    *(uint8_t*)0x7fff001feecb = t242;
    *(uint8_t*)0x7fff001feeca = t243;
    *(uint8_t*)0x7fff001feec9 = t244;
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
    *(uint8_t*)0x7fff001fee27 = t245;
    *(uint8_t*)0x7fff001fee26 = t246;
    *(uint8_t*)0x7fff001fee25 = t247;
    *(uint8_t*)0x7fff001fee24 = t248;
    *(uint8_t*)0x7fff001fee23 = t249;
    *(uint8_t*)0x7fff001fee22 = t250;
    *(uint8_t*)0x7fff001fee21 = t251;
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
    *(uint8_t*)0x7fff001fef2f = t252;
    *(uint8_t*)0x7fff001fef2e = t253;
    *(uint8_t*)0x7fff001fef2d = t254;
    *(uint8_t*)0x7fff001fef2c = t255;
    *(uint8_t*)0x7fff001fef2b = t256;
    *(uint8_t*)0x7fff001fef2a = t257;
    *(uint8_t*)0x7fff001fef29 = t258;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t259;
    *(uint8_t*)0x7fff001fef3e = t260;
    *(uint8_t*)0x7fff001fef3d = t261;
    *(uint8_t*)0x7fff001fef3c = t262;
    *(uint8_t*)0x7fff001fef3b = t263;
    *(uint8_t*)0x7fff001fef3a = t264;
    *(uint8_t*)0x7fff001fef39 = t265;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t266;
    *(uint8_t*)0x7fff001fef46 = t267;
    *(uint8_t*)0x7fff001fef45 = t268;
    *(uint8_t*)0x7fff001fef44 = t269;
    *(uint8_t*)0x7fff001fef43 = t270;
    *(uint8_t*)0x7fff001fef42 = t271;
    *(uint8_t*)0x7fff001fef41 = t272;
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
    *(uint8_t*)0x7fff001fef67 = t273;
    *(uint8_t*)0x7fff001fef66 = t274;
    *(uint8_t*)0x7fff001fef65 = t275;
    *(uint8_t*)0x7fff001fef64 = t276;
    *(uint8_t*)0x7fff001fef63 = t277;
    *(uint8_t*)0x7fff001fef62 = t278;
    *(uint8_t*)0x7fff001fef61 = t279;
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
    *(uint8_t*)0x7fff001fef97 = t280;
    *(uint8_t*)0x7fff001fef96 = t281;
    *(uint8_t*)0x7fff001fef95 = t282;
    *(uint8_t*)0x7fff001fef94 = t283;
    *(uint8_t*)0x7fff001fef93 = t284;
    *(uint8_t*)0x7fff001fef92 = t285;
    *(uint8_t*)0x7fff001fef91 = t286;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t287;
    *(uint8_t*)0x7fff001fef9e = t288;
    *(uint8_t*)0x7fff001fef9d = t289;
    *(uint8_t*)0x7fff001fef9c = t290;
    *(uint8_t*)0x7fff001fef9b = t291;
    *(uint8_t*)0x7fff001fef9a = t292;
    *(uint8_t*)0x7fff001fef99 = t293;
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
    *(uint8_t*)0x7fff001fefb7 = t294;
    *(uint8_t*)0x7fff001fefb6 = t295;
    *(uint8_t*)0x7fff001fefb5 = t296;
    *(uint8_t*)0x7fff001fefb4 = t297;
    *(uint8_t*)0x7fff001fefb3 = t298;
    *(uint8_t*)0x7fff001fefb2 = t299;
    *(uint8_t*)0x7fff001fefb1 = t300;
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

    // 0x14039abfb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b7a4c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b7a5a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401b7a6c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1401b7a81: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x56;
    *(uint8_t*)0x7fff001fefee = 0x10;
    *(uint8_t*)0x7fff001fefed = 0xec;
    *(uint8_t*)0x7fff001fefec = 0x82;
    *(uint8_t*)0x7fff001fefeb = 0x5d;
    *(uint8_t*)0x7fff001fefea = 0x73;
    *(uint8_t*)0x7fff001fefe9 = 0x70;
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x141d12c4a: push rbp
    *(uint8_t*)0x7fff001fee37 = t273;
    *(uint8_t*)0x7fff001fee36 = t274;
    *(uint8_t*)0x7fff001fee35 = t275;
    *(uint8_t*)0x7fff001fee34 = t276;
    *(uint8_t*)0x7fff001fee33 = t277;
    *(uint8_t*)0x7fff001fee32 = t278;
    *(uint8_t*)0x7fff001fee31 = t279;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d12c59: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x49;
    *(uint8_t*)0x7fff001fedc6 = 0x13;
    *(uint8_t*)0x7fff001fedc5 = 0x4c;
    *(uint8_t*)0x7fff001fedc4 = 0x6;
    *(uint8_t*)0x7fff001fedc3 = 0xbe;
    *(uint8_t*)0x7fff001fedc2 = 0x96;
    *(uint8_t*)0x7fff001fedc1 = 0x89;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141d12c65: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2831;

    // 0x141d12c7d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd443a537a083ddb0;

    // 0x141d12ca2: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x3;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x5d;
    *(uint8_t*)0x7fff001fedec = 0x34;
    *(uint32_t*)0x7fff001fedec = 0x3005d34;

    // 0x141d12ceb: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t301;
    *(uint8_t*)0x7fff001fede6 = t302;
    *(uint8_t*)0x7fff001fede5 = t303;
    *(uint8_t*)0x7fff001fede4 = t304;
    *(uint8_t*)0x7fff001fede3 = t305;
    *(uint8_t*)0x7fff001fede2 = t306;
    *(uint8_t*)0x7fff001fede1 = t307;
    *(uint64_t*)0x7fff001fede0 = v2972;

    // 0x141d12cf4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t308;
    *(uint8_t*)0x7fff001fed76 = t309;
    *(uint8_t*)0x7fff001fed75 = t310;
    *(uint8_t*)0x7fff001fed74 = t311;
    *(uint8_t*)0x7fff001fed73 = t312;
    *(uint8_t*)0x7fff001fed72 = t313;
    *(uint8_t*)0x7fff001fed71 = t314;
    *(uint64_t*)0x7fff001fed70 = v2985;

    // 0x141d12d00: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t315;
    *(uint8_t*)0x7fff001fee06 = t316;
    *(uint8_t*)0x7fff001fee05 = t317;
    *(uint8_t*)0x7fff001fee04 = t318;
    *(uint8_t*)0x7fff001fee03 = t319;
    *(uint8_t*)0x7fff001fee02 = t320;
    *(uint8_t*)0x7fff001fee01 = t321;
    *(uint64_t*)0x7fff001fee00 = v2998;

    // 0x141d12d0c: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t322;
    *(uint8_t*)0x7fff001fed6e = t323;
    *(uint8_t*)0x7fff001fed6d = t324;
    *(uint8_t*)0x7fff001fed6c = t325;
    *(uint8_t*)0x7fff001fed6b = t326;
    *(uint8_t*)0x7fff001fed6a = t327;
    *(uint8_t*)0x7fff001fed69 = t328;
    *(uint64_t*)0x7fff001fed68 = v3011;

    // 0x141d12d23: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t329;
    *(uint8_t*)0x7fff001fed56 = t330;
    *(uint8_t*)0x7fff001fed55 = t331;
    *(uint8_t*)0x7fff001fed54 = t332;
    *(uint8_t*)0x7fff001fed53 = t333;
    *(uint8_t*)0x7fff001fed52 = t334;
    *(uint8_t*)0x7fff001fed51 = t335;
    *(uint64_t*)0x7fff001fed50 = v3026;

    // 0x141d12d32: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3039;

    // 0x141d12d3e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t336;
    *(uint8_t*)0x7fff001fed7e = t337;
    *(uint8_t*)0x7fff001fed7d = t338;
    *(uint8_t*)0x7fff001fed7c = t339;
    *(uint8_t*)0x7fff001fed7b = t340;
    *(uint8_t*)0x7fff001fed7a = t341;
    *(uint8_t*)0x7fff001fed79 = t342;
    *(uint64_t*)0x7fff001fed78 = v3052;

    // 0x141d12d4d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t343;
    *(uint8_t*)0x7fff001fedde = t344;
    *(uint8_t*)0x7fff001feddd = t345;
    *(uint8_t*)0x7fff001feddc = t346;
    *(uint8_t*)0x7fff001feddb = t347;
    *(uint8_t*)0x7fff001fedda = t348;
    *(uint8_t*)0x7fff001fedd9 = t349;
    *(uint64_t*)0x7fff001fedd8 = v3065;

    // 0x141d12d59: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x2f;
    *(uint8_t*)0x7fff001fed4e = 0xb0;
    *(uint8_t*)0x7fff001fed4d = 0x34;
    *(uint8_t*)0x7fff001fed4c = 0x11;
    *(uint8_t*)0x7fff001fed4b = 0xfb;
    *(uint8_t*)0x7fff001fed4a = 0x7;
    *(uint8_t*)0x7fff001fed49 = 0x57;
    *(uint64_t*)0x7fff001fed48 = v3078;

    // 0x141d12dae: mov qword ptr [r8 + r13], r9
    *(uint8_t*)0x7fff001fed3f = 0x99;
    *(uint8_t*)0x7fff001fed3e = 0xe5;
    *(uint8_t*)0x7fff001fed3d = 0xda;
    *(uint8_t*)0x7fff001fed3c = 0x51;
    *(uint64_t*)0x7fff001fed38 = v3138;

    // 0x141d12de9: mov dword ptr [r8 + r13], edi
    *(uint8_t*)0x7fff001fed3b = 0xa5;
    *(uint8_t*)0x7fff001fed3a = 0x8c;
    *(uint8_t*)0x7fff001fed39 = 0x81;
    *(uint32_t*)0x7fff001fed38 = 0xa58c811a;

    // 0x141d12e34: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x87;
    *(uint8_t*)0x7fff001fed5e = 0x1d;
    *(uint8_t*)0x7fff001fed5d = 0xb1;
    *(uint8_t*)0x7fff001fed5c = 0xc4;
    *(uint8_t*)0x7fff001fed5b = 0x30;
    *(uint8_t*)0x7fff001fed5a = 0xa4;
    *(uint8_t*)0x7fff001fed59 = 0xcb;
    *(uint64_t*)0x7fff001fed58 = v3296;

    // 0x141d12e48: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3316;

    // 0x141d12e4f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t350;
    *(uint8_t*)0x7fff001fed66 = t351;
    *(uint8_t*)0x7fff001fed65 = t352;
    *(uint8_t*)0x7fff001fed64 = t353;
    *(uint8_t*)0x7fff001fed63 = t354;
    *(uint8_t*)0x7fff001fed62 = t355;
    *(uint8_t*)0x7fff001fed61 = t356;
    *(uint64_t*)0x7fff001fed60 = v3335;

    // 0x141d12e65: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2897;

    // 0x141d12e73: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3393;

    // 0x141d12e7a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2863;

    // 0x141d12e8a: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x2251c52a7bf552fa;

    // 0x141d12e90: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3438;

    // 0x141d12ec5: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xf7c9c1106959dadb;

    // 0x141d12ec8: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141d12ed8: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xf7c9c1106959dadc;

    // 0x141d12ede: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3523;

    // 0x141d12f1c: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x141d12f45: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3645;

    // 0x141d12fe1: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d12feb: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d13031: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d13038: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d13048: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d1305d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x99;
    *(uint8_t*)0x7fff001fed96 = 0xe5;
    *(uint8_t*)0x7fff001fed95 = 0xda;
    *(uint8_t*)0x7fff001fed94 = 0x51;
    *(uint8_t*)0x7fff001fed93 = 0xa5;
    *(uint8_t*)0x7fff001fed92 = 0x8c;
    *(uint8_t*)0x7fff001fed91 = 0x81;
    *(uint64_t*)0x7fff001fed90 = v4051;

    // 0x141d13073: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xa1;
    *(uint8_t*)0x7fff001fedf6 = 0x7b;
    *(uint8_t*)0x7fff001fedf5 = 0xb6;
    *(uint8_t*)0x7fff001fedf4 = 0xf5;
    *(uint8_t*)0x7fff001fedf3 = 0x8f;
    *(uint8_t*)0x7fff001fedf2 = 0x15;
    *(uint8_t*)0x7fff001fedf1 = 0x58;
    *(uint64_t*)0x7fff001fedf0 = v4070;

    // 0x141d130be: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xeb;
    *(uint8_t*)0x7fff001fedfe = 0x4b;
    *(uint8_t*)0x7fff001fedfd = 0x40;
    *(uint8_t*)0x7fff001fedfc = 0x64;
    *(uint8_t*)0x7fff001fedfb = 0x2f;
    *(uint8_t*)0x7fff001fedfa = 0x32;
    *(uint8_t*)0x7fff001fedf9 = 0x5f;
    *(uint64_t*)0x7fff001fedf8 = v4150;

    // 0x141d130d5: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x56;
    *(uint8_t*)0x7fff001fedbe = 0x10;
    *(uint8_t*)0x7fff001fedbd = 0xec;
    *(uint8_t*)0x7fff001fedbc = 0x82;
    *(uint8_t*)0x7fff001fedbb = 0x5d;
    *(uint8_t*)0x7fff001fedba = 0x73;
    *(uint8_t*)0x7fff001fedb9 = 0x70;
    *(uint64_t*)0x7fff001fedb8 = v2844;

    // 0x141d1322a: cmp r9, rcx
    *(bytes<0>*)<sym> = t357;

    // 0x141d13231: and r15d, ebx
    *(bytes<0>*)<sym> = t358;

    // 0x141d13379: mov qword ptr [r12 + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0xeb;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0x40;
    *(uint8_t*)0x7fff001ff00c = 0x64;
    *(uint8_t*)0x7fff001ff00b = 0x2f;
    *(uint8_t*)0x7fff001ff00a = 0x32;
    *(uint8_t*)0x7fff001ff009 = 0x5f;
    *(uint64_t*)0x7fff001ff008 = v4269;

    // 0x141d1337d: and r10d, r9d
    *(bytes<0>*)<sym> = t359;

    // 0x141d13383: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t360;
    *(uint8_t*)0x7fff001fee16 = t361;
    *(uint8_t*)0x7fff001fee15 = t362;
    *(uint8_t*)0x7fff001fee14 = t363;
    *(uint8_t*)0x7fff001fee13 = t364;
    *(uint8_t*)0x7fff001fee12 = t365;
    *(uint8_t*)0x7fff001fee11 = t366;
    *(uint64_t*)0x7fff001fee10 = v5009;

    // 0x141d13391: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t367;
    *(uint8_t*)0x7fff001fed9e = t368;
    *(uint8_t*)0x7fff001fed9d = t369;
    *(uint8_t*)0x7fff001fed9c = t370;
    *(uint8_t*)0x7fff001fed9b = t371;
    *(uint8_t*)0x7fff001fed9a = t372;
    *(uint8_t*)0x7fff001fed99 = t373;
    *(uint64_t*)0x7fff001fed98 = v5040;

    // 0x141d1339f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t374;
    *(uint8_t*)0x7fff001fee06 = t375;
    *(uint8_t*)0x7fff001fee05 = t376;
    *(uint8_t*)0x7fff001fee04 = t377;
    *(uint8_t*)0x7fff001fee03 = t378;
    *(uint8_t*)0x7fff001fee02 = t379;
    *(uint8_t*)0x7fff001fee01 = t380;
    *(uint64_t*)0x7fff001fee00 = v5060;

    // 0x141d1344d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t381;
    *(uint8_t*)0x7fff001fedb6 = t382;
    *(uint8_t*)0x7fff001fedb5 = t383;
    *(uint8_t*)0x7fff001fedb4 = t384;
    *(uint8_t*)0x7fff001fedb3 = t385;
    *(uint8_t*)0x7fff001fedb2 = t386;
    *(uint8_t*)0x7fff001fedb1 = t387;
    *(uint64_t*)0x7fff001fedb0 = v5260;

    // 0x141d1346b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t388;
    *(uint8_t*)0x7fff001fedae = t389;
    *(uint8_t*)0x7fff001fedad = t390;
    *(uint8_t*)0x7fff001fedac = t391;
    *(uint8_t*)0x7fff001fedab = t392;
    *(uint8_t*)0x7fff001fedaa = t393;
    *(uint8_t*)0x7fff001feda9 = t394;
    *(uint64_t*)0x7fff001feda8 = v5300;

    // 0x141d13495: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5355;

    // 0x141d13543: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5463;

    // 0x141d13564: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5611;

    // 0x141d135a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t395;
    *(uint8_t*)0x7fff001fee1e = t396;
    *(uint8_t*)0x7fff001fee1d = t397;
    *(uint8_t*)0x7fff001fee1c = t398;
    *(uint8_t*)0x7fff001fee1b = t399;
    *(uint8_t*)0x7fff001fee1a = t400;
    *(uint8_t*)0x7fff001fee19 = t401;
    *(uint64_t*)0x7fff001fee18 = v5702;

    // 0x141d1369e: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t402;
    *(uint8_t*)0x7fff001fee46 = t403;
    *(uint8_t*)0x7fff001fee45 = t404;
    *(uint8_t*)0x7fff001fee44 = t405;
    *(uint8_t*)0x7fff001fee43 = t406;
    *(uint8_t*)0x7fff001fee42 = t407;
    *(uint8_t*)0x7fff001fee41 = t408;
    *(uint64_t*)0x7fff001fee40 = v5993;

    // 0x141d136a2: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
    *(uint64_t*)0x7fff001fee48 = v5901;

    // 0x141d136a7: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t416;
    *(uint8_t*)0x7fff001fee76 = t417;
    *(uint8_t*)0x7fff001fee75 = t418;
    *(uint8_t*)0x7fff001fee74 = t419;
    *(uint8_t*)0x7fff001fee73 = t420;
    *(uint8_t*)0x7fff001fee72 = t421;
    *(uint8_t*)0x7fff001fee71 = t422;
    *(uint64_t*)0x7fff001fee70 = v5933;

    // 0x141d136bb: movzx ecx, cl
    *(bytes<0>*)<sym> = t423;
    *(bytes<0>*)<sym> = t424;

    // 0x141d1370d: or r10d, r11d
    *(bytes<0>*)<sym> = t425;

    // 0x141d13710: cmp r9, rax
    *(bytes<0>*)<sym> = t426;

    // 0x141d13713: adc esi, r11d
    *(bytes<0>*)<sym> = t427;

    // 0x141d13719: cmp r9, rdx
    *(bytes<0>*)<sym> = t428;

    // 0x141d1371c: sbb esi, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x141d1371f: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t430;
    *(uint8_t*)0x7fff001feece = t431;
    *(uint8_t*)0x7fff001feecd = t432;
    *(uint8_t*)0x7fff001feecc = t433;
    *(uint8_t*)0x7fff001feecb = t434;
    *(uint8_t*)0x7fff001feeca = t435;
    *(uint8_t*)0x7fff001feec9 = t436;
    *(uint64_t*)0x7fff001feec8 = v6080;

    // 0x141d13742: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t437;
    *(uint8_t*)0x7fff001fef2e = t438;
    *(uint8_t*)0x7fff001fef2d = t439;
    *(uint8_t*)0x7fff001fef2c = t440;
    *(uint8_t*)0x7fff001fef2b = t441;
    *(uint8_t*)0x7fff001fef2a = t442;
    *(uint8_t*)0x7fff001fef29 = t443;
    *(uint64_t*)0x7fff001fef28 = v6238;

    // 0x141d137e3: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t444;
    *(uint8_t*)0x7fff001fef36 = t445;
    *(uint8_t*)0x7fff001fef35 = t446;
    *(uint8_t*)0x7fff001fef34 = t447;
    *(uint8_t*)0x7fff001fef33 = t448;
    *(uint8_t*)0x7fff001fef32 = t449;
    *(uint8_t*)0x7fff001fef31 = t450;
    *(uint64_t*)0x7fff001fef30 = v6435;

    // 0x141d1381b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t451;
    *(uint8_t*)0x7fff001fefb6 = t452;
    *(uint8_t*)0x7fff001fefb5 = t453;
    *(uint8_t*)0x7fff001fefb4 = t454;
    *(uint8_t*)0x7fff001fefb3 = t455;
    *(uint8_t*)0x7fff001fefb2 = t456;
    *(uint8_t*)0x7fff001fefb1 = t457;
    *(uint64_t*)0x7fff001fefb0 = v6494;

    // 0x141d13879: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t458;
    *(uint8_t*)0x7fff001fefde = t459;
    *(uint8_t*)0x7fff001fefdd = t460;
    *(uint8_t*)0x7fff001fefdc = t461;
    *(uint8_t*)0x7fff001fefdb = t462;
    *(uint8_t*)0x7fff001fefda = t463;
    *(uint8_t*)0x7fff001fefd9 = t464;
    *(uint64_t*)0x7fff001fefd8 = v6596;

    // 0x141d13896: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t465;
    *(uint8_t*)0x7fff001fefe6 = t466;
    *(uint8_t*)0x7fff001fefe5 = t467;
    *(uint8_t*)0x7fff001fefe4 = t468;
    *(uint8_t*)0x7fff001fefe3 = t469;
    *(uint8_t*)0x7fff001fefe2 = t470;
    *(uint8_t*)0x7fff001fefe1 = t471;
    *(uint64_t*)0x7fff001fefe0 = v6627;

    // 0x14047479b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1404747a0;

    // 0x1404747a8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1404747ac;

    // 0xeb4b40642f325fd7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t472;
    *(uint8_t*)0xeb4b40642f325fd7 = t472;

    // 0xeb4b40642f325fd9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t473;
    *(uint8_t*)0xeb4b40642f325fd7 = t473;

    // 0xeb4b40642f325fdb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t474;
    *(uint8_t*)0xeb4b40642f325fd7 = t474;

    // 0xeb4b40642f325fdd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t475;
    *(uint8_t*)0xeb4b40642f325fd7 = t475;

    // 0xeb4b40642f325fdf: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t476;
    *(uint8_t*)0xeb4b40642f325fd7 = t476;

    // 0xeb4b40642f325fe1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t477;
    *(uint8_t*)0xeb4b40642f325fd7 = t477;

    // 0xeb4b40642f325fe3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t478;
    *(uint8_t*)0xeb4b40642f325fd7 = t478;

    // 0xeb4b40642f325fe5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t479;
    *(uint8_t*)0xeb4b40642f325fd7 = t479;

    // 0xeb4b40642f325fe7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t480;
    *(uint8_t*)0xeb4b40642f325fd7 = t480;

    // 0xeb4b40642f325fe9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t481;
    *(uint8_t*)0xeb4b40642f325fd7 = t481;

    // 0xeb4b40642f325feb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t482;
    *(uint8_t*)0xeb4b40642f325fd7 = t482;

    // 0xeb4b40642f325fed: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t483;
    *(uint8_t*)0xeb4b40642f325fd7 = t483;

    // 0xeb4b40642f325fef: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t484;
    *(uint8_t*)0xeb4b40642f325fd7 = t484;

    // 0xeb4b40642f325ff1: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t485;
    *(uint8_t*)0xeb4b40642f325fd7 = t485;

    // 0xeb4b40642f325ff3: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t486;
    *(uint8_t*)0xeb4b40642f325fd7 = t486;

    // 0xeb4b40642f325ff5: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t487;
    *(uint8_t*)0xeb4b40642f325fd7 = t487;

    // 0xeb4b40642f325ff7: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t488;
    *(uint8_t*)0xeb4b40642f325fd7 = t488;

    // 0xeb4b40642f325ff9: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t489;
    *(uint8_t*)0xeb4b40642f325fd7 = t489;

    // 0xeb4b40642f325ffb: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t490;
    *(uint8_t*)0xeb4b40642f325fd7 = t490;

    // 0xeb4b40642f325ffd: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t491;
    *(uint8_t*)0xeb4b40642f325fd7 = t491;

    // 0xeb4b40642f325fff: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t492;
    *(uint8_t*)0xeb4b40642f325fd7 = t492;

    // 0xeb4b40642f326001: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t493;
    *(uint8_t*)0xeb4b40642f325fd7 = t493;

    // 0xeb4b40642f326003: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t494;
    *(uint8_t*)0xeb4b40642f325fd7 = t494;

    // 0xeb4b40642f326005: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t495;
    *(uint8_t*)0xeb4b40642f325fd7 = t495;

    // 0xeb4b40642f326007: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t496;
    *(uint8_t*)0xeb4b40642f325fd7 = t496;

    // 0xeb4b40642f326009: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t497;
    *(uint8_t*)0xeb4b40642f325fd7 = t497;

    // 0xeb4b40642f32600b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t498;
    *(uint8_t*)0xeb4b40642f325fd7 = t498;

    // 0xeb4b40642f32600d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t499;
    *(uint8_t*)0xeb4b40642f325fd7 = t499;

    // 0xeb4b40642f32600f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t500;
    *(uint8_t*)0xeb4b40642f325fd7 = t500;

    // 0xeb4b40642f326011: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t501;
    *(uint8_t*)0xeb4b40642f325fd7 = t501;

    // 0xeb4b40642f326013: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t502;
    *(uint8_t*)0xeb4b40642f325fd7 = t502;

    // 0xeb4b40642f326015: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t503;
    *(uint8_t*)0xeb4b40642f325fd7 = t503;

    // 0xeb4b40642f326017: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t504;
    *(uint8_t*)0xeb4b40642f325fd7 = t504;

    // 0xeb4b40642f326019: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t505;
    *(uint8_t*)0xeb4b40642f325fd7 = t505;

    // 0xeb4b40642f32601b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t506;
    *(uint8_t*)0xeb4b40642f325fd7 = t506;

    // 0xeb4b40642f32601d: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t507;
    *(uint8_t*)0xeb4b40642f325fd7 = t507;

    // 0xeb4b40642f32601f: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t508;
    *(uint8_t*)0xeb4b40642f325fd7 = t508;

    // 0xeb4b40642f326021: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t509;
    *(uint8_t*)0xeb4b40642f325fd7 = t509;

    // 0xeb4b40642f326023: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t510;
    *(uint8_t*)0xeb4b40642f325fd7 = t510;

    // 0xeb4b40642f326025: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t511;
    *(uint8_t*)0xeb4b40642f325fd7 = t511;

    // 0xeb4b40642f326027: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t512;
    *(uint8_t*)0xeb4b40642f325fd7 = t512;

    // 0xeb4b40642f326029: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t513;
    *(uint8_t*)0xeb4b40642f325fd7 = t513;

    // 0xeb4b40642f32602b: add byte ptr [rax], al
    *(uint8_t*)0xeb4b40642f325fd7 = t514;
    *(uint8_t*)0xeb4b40642f325fd7 = t514;
```
