# Devirtualized pseudocode — chain driver_14044c583

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044c583` |
| seed | `0x6b85acaba4d4f88d` |
| insns_emulated | `3436` |
| expected_insns | `781` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x71c6b5879f112e9f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 755 |
| raw mem_writes | 6132 |
| stmts after lifting | 1785 |
| constant-only writes before fold | 897 |
| constant-only writes after fold  | 897 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 399 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x71c6b5879f111a5d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x71c6b5879f112ea1
```

## CSE common sub-expressions

```
    t1 = (v4075 ^ v4071)
    t2 = (v4077 * v4071)
    t3 = (v4088 >> 0x3c)
    t4 = (v4097 >> 0x20)
    t5 = (v4099 >> (zext<64>(extract<7:0>(v4090)) & 0x3f))
    t6 = (v4115 ^ v4113)
    t7 = (v4117 * v4113)
    t8 = (v4128 >> 0x3c)
    t9 = (v4137 >> 0x20)
   t10 = (v4139 >> (zext<64>(extract<7:0>(v4130)) & 0x3f))
   t11 = (v4106 ^ v4084)
   t12 = (v4153 * v4071)
   t13 = (v4146 ^ v4124)
   t14 = (v4164 * v4113)
   t15 = (v4160 ^ v4171)
   t16 = (v4182 + v4175)
   t17 = (v4194 ^ v4192)
   t18 = (v4196 * v4192)
   t19 = (v4207 >> 0x3c)
   t20 = (v4216 >> 0x20)
   t21 = (v4218 >> (zext<64>(extract<7:0>(v4209)) & 0x3f))
   t22 = (v4225 ^ v4203)
   t23 = (v4232 * v4192)
   t24 = (v4239 ^ v4171)
   t25 = (v4250 ^ v4243)
   t26 = (v4261 ^ v4259)
   t27 = (v4263 * v4259)
   t28 = (v4274 >> 0x3c)
   t29 = (v4283 >> 0x20)
   t30 = (v4285 >> (zext<64>(extract<7:0>(v4276)) & 0x3f))
   t31 = (v4292 ^ v4270)
   t32 = (v4299 * v4259)
   t33 = (v4306 ^ v4171)
   t34 = (v4317 ^ v4310)
   t35 = (v4319 | v4252)
   t36 = concat(0x0, ((v4338 == 1) ? 0x1 : 0x0))
   t37 = (v4344 ^ v4342)
   t38 = (v4346 * v4342)
   t39 = (v4357 >> 0x3c)
   t40 = (v4366 >> 0x20)
   t41 = (v4368 >> (zext<64>(extract<7:0>(v4359)) & 0x3f))
   t42 = (v4375 ^ v4353)
   t43 = (v4382 * v4342)
   t44 = (v4389 ^ v4171)
   t45 = concat(0x0, ((v4415 == 1) ? 0x1 : 0x0))
   t46 = (v4425 ^ v4421)
   t47 = (v4427 * v4421)
   t48 = (v4438 >> 0x3c)
   t49 = (v4447 >> 0x20)
   t50 = (v4449 >> (zext<64>(extract<7:0>(v4440)) & 0x3f))
   t51 = zext<?>(v4463)
   t52 = (v4456 ^ v4434)
   t53 = (v4482 * v4421)
   t54 = (v4495 ^ v4493)
   t55 = (v4497 * v4493)
   t56 = (v4508 >> 0x3c)
   t57 = (v4517 >> 0x20)
   t58 = (v4519 >> (zext<64>(extract<7:0>(v4510)) & 0x3f))
   t59 = (v4526 ^ v4504)
   t60 = (v4533 * v4493)
   t61 = (v4540 ^ v4489)
   t62 = (v4553 ^ v4551)
   t63 = (v4555 * v4551)
   t64 = (v4566 >> 0x3c)
   t65 = (v4575 >> 0x20)
   t66 = (v4577 >> (zext<64>(extract<7:0>(v4568)) & 0x3f))
   t67 = (v4591 ^ v4544)
   t68 = (v4584 ^ v4562)
   t69 = (v4600 * v4551)
   t70 = (v4607 ^ v4489)
   t71 = (v4618 ^ v4611)
   t72 = (v4184 * v4464)
   t73 = (v4653 - v4627)
   t74 = (v4620 | v4593)
   t75 = concat(extract<63:8>(v4680), ((v4685 == 1) ? 0x1 : 0x0))
   t76 = (v4691 ^ v4689)
   t77 = (v4695 * v4689)
   t78 = (v4706 >> 0x3c)
   t79 = (v4715 >> 0x20)
   t80 = (v4717 >> (zext<64>(extract<7:0>(v4708)) & 0x3f))
   t81 = concat(extract<63:8>(v4680), (((v4685 == 1) ? 0x1 : 0x0) & 0x1))
   t82 = (v4724 ^ v4702)
   t83 = (v4738 * v4689)
   t84 = (v4745 ^ v4489)
   t85 = concat(0x0, ((v4771 == 1) ? 0x1 : 0x0))
   t86 = (v4777 ^ v4775)
   t87 = (v4779 * v4775)
   t88 = (v4790 >> 0x3c)
   t89 = (v4799 >> 0x20)
   t90 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
   t91 = zext<?>(v4816)
   t92 = zext<?>(v4819)
   t93 = (v4808 ^ v4786)
   t94 = (v4838 * v4775)
   t95 = (v4845 ^ v4489)
   t96 = (v4676 + v4627)
   t97 = (v4875 - v4867)
   t98 = (v4885 + v4877)
   t99 = (v4887 * v4820)
  t100 = (v4895 + v4867)
  t101 = (v4909 ^ v4907)
  t102 = (v4911 * v4907)
  t103 = (v4922 >> 0x3c)
  t104 = (v4931 >> 0x20)
  t105 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
  t106 = (v4949 ^ v4947)
  t107 = (v4951 * v4947)
  t108 = (v4962 >> 0x3c)
  t109 = (v4971 >> 0x20)
  t110 = (v4973 >> (zext<64>(extract<7:0>(v4964)) & 0x3f))
  t111 = (v4940 ^ v4918)
  t112 = (v4987 * v4907)
  t113 = (v4980 ^ v4958)
  t114 = (v4998 * v4947)
  t115 = (v4994 ^ v5005)
  t116 = (v5016 ^ v5009)
  t117 = (v5027 ^ v5025)
  t118 = (v5029 * v5025)
  t119 = (v5040 >> 0x3c)
  t120 = (v5049 >> 0x20)
  t121 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
  t122 = (v5058 ^ v5036)
  t123 = (v5065 * v5025)
  t124 = (v5072 ^ v5005)
  t125 = (v5083 ^ v5076)
  t126 = (v5094 ^ v5092)
  t127 = (v5096 * v5092)
  t128 = (v5107 >> 0x3c)
  t129 = (v5116 >> 0x20)
  t130 = (v5118 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
  t131 = (v5085 | v5018)
  t132 = (v5125 ^ v5103)
  t133 = (v5139 * v5092)
  t134 = (v5146 ^ v5005)
  t135 = (v5157 ^ v5150)
  t136 = (v5179 - v4899)
  t137 = (v5159 | v5132)
  t138 = concat(0x0, ((v5218 == 1) ? 0x1 : 0x0))
  t139 = (v5224 ^ v5222)
  t140 = (v5226 * v5222)
  t141 = (v5237 >> 0x3c)
  t142 = (v5246 >> 0x20)
  t143 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
  t144 = zext<?>(v5277)
  t145 = (v5255 ^ v5233)
  t146 = (v5298 * v5222)
  t147 = (v5305 ^ v5005)
  t148 = (v5309 - v4899)
  t149 = (v5316 - v5202)
  t150 = (v5334 ^ v5332)
  t151 = (v5336 * v5332)
  t152 = (v5347 >> 0x3c)
  t153 = (v5356 >> 0x20)
  t154 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
  t155 = (v5372 + v5324)
  t156 = (v5365 ^ v5343)
  t157 = (v5382 * v5332)
  t158 = (v5395 ^ v5393)
  t159 = (v5397 * v5393)
  t160 = (v5408 >> 0x3c)
  t161 = (v5417 >> 0x20)
  t162 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
  t163 = (v5426 ^ v5404)
  t164 = (v5433 * v5393)
  t165 = (v5440 ^ v5389)
  t166 = (v5451 ^ v5444)
  t167 = (v5462 ^ v5460)
  t168 = (v5464 * v5460)
  t169 = (v5475 >> 0x3c)
  t170 = (v5484 >> 0x20)
  t171 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
  t172 = (v5493 ^ v5471)
  t173 = (v5500 * v5460)
  t174 = (v5507 ^ v5389)
  t175 = (v5520 ^ v5518)
  t176 = (v5522 * v5518)
  t177 = (v5533 >> 0x3c)
  t178 = (v5542 >> 0x20)
  t179 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
  t180 = (v5558 ^ v5511)
  t181 = (v5560 | v5453)
  t182 = (v5551 ^ v5529)
  t183 = (v5574 * v5518)
  t184 = (v5581 ^ v5389)
  t185 = (v5592 ^ v5585)
  t186 = (v5374 * v5285)
  t187 = (v5202 + v5601)
  t188 = (v5618 + v4899)
  t189 = (v5628 - v5620)
  t190 = (v5594 | v5567)
  t191 = concat(0x0, ((v5667 == 1) ? 0x1 : 0x0))
  t192 = (v5691 - v4073)
  t193 = (v5703 ^ v5701)
  t194 = (v5705 * v5701)
  t195 = (v5716 >> 0x3c)
  t196 = (v5725 >> 0x20)
  t197 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
  t198 = (v5757 + v5689)
  t199 = (v5734 ^ v5712)
  t200 = (v5769 * v5701)
  t201 = (v5776 ^ v5389)
  t202 = (v5780 - v4899)
  t203 = (v5787 - v5202)
  t204 = (v5795 - v5601)
  t205 = (v5819 + v5811)
  t206 = (v5620 + v2792)
  t207 = (v5845 + v5837)
  t208 = (v5867 - v5869)
  t209 = (v5879 | v4820)
  t210 = (v5899 | v5881)
  t211 = (v5919 * v5871)
  t212 = (v5869 + v5921)
  t213 = (v5933 | v5189)
  t214 = -(v5972)
  t215 = (v5976 * v5935)
  t216 = (v5972 + v5984)
  t217 = (v5988 - v5984)
  t218 = (v5984 + v5921)
  t219 = (v6020 - v6012)
  t220 = (v6108 * v6110)
  t221 = (v6152 & v6162)
  t222 = (v6141 >> 0x2a)
  t223 = zext<?>(v6196)
  t224 = zext<?>(v6212)
  t225 = zext<?>(v6236)
  t226 = (v6237 << 0x2a)
  t227 = (v6259 - v6252)
  t228 = (v6269 + v6252)
  t229 = (v6304 * v6296)
  t230 = (v6310 - v6306)
  t231 = (v6312 * v5935)
  t232 = (v6294 + v6306)
  t233 = (v6296 - v6306)
  t234 = (v6324 + v6320)
  t235 = (v6332 - v6320)
  t236 = (v6444 + v4849)
  t237 = (v6446 * v4820)
  t238 = (v6472 + v6454)
  t239 = (v6499 * v6501)
  t240 = (v6509 * v6501)
  t241 = (v6521 + v6517)
  t242 = (v6517 - v6531)
  t243 = (v6543 + v6535)
  t244 = (v6545 * v5278)
  t245 = (v6535 - v6553)
  t246 = (v6565 + v6557)
  t247 = (v6589 + v6587)
  t248 = (v6503 + v6458)
  t249 = (v6603 + v6531)
  t250 = (v6611 + v6553)
  t251 = (v6643 + v6635)
  t252 = (v6645 + v5859)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2050)
  t261 = extract<55:48>(v2050)
  t262 = extract<47:40>(v2050)
  t263 = extract<39:32>(v2050)
  t264 = extract<31:24>(v2050)
  t265 = extract<23:16>(v2050)
  t266 = extract<15:8>(v2050)
  t267 = extract<63:56>(v2054)
  t268 = extract<55:48>(v2054)
  t269 = extract<47:40>(v2054)
  t270 = extract<39:32>(v2054)
  t271 = extract<31:24>(v2054)
  t272 = extract<23:16>(v2054)
  t273 = extract<15:8>(v2054)
  t274 = extract<63:56>(v2058)
  t275 = extract<55:48>(v2058)
  t276 = extract<47:40>(v2058)
  t277 = extract<39:32>(v2058)
  t278 = extract<31:24>(v2058)
  t279 = extract<23:16>(v2058)
  t280 = extract<15:8>(v2058)
  t281 = extract<63:56>(v2056)
  t282 = extract<55:48>(v2056)
  t283 = extract<47:40>(v2056)
  t284 = extract<39:32>(v2056)
  t285 = extract<31:24>(v2056)
  t286 = extract<23:16>(v2056)
  t287 = extract<15:8>(v2056)
  t288 = extract<63:56>(v2051)
  t289 = extract<55:48>(v2051)
  t290 = extract<47:40>(v2051)
  t291 = extract<39:32>(v2051)
  t292 = extract<31:24>(v2051)
  t293 = extract<23:16>(v2051)
  t294 = extract<15:8>(v2051)
  t295 = extract<63:56>(v2053)
  t296 = extract<55:48>(v2053)
  t297 = extract<47:40>(v2053)
  t298 = extract<39:32>(v2053)
  t299 = extract<31:24>(v2053)
  t300 = extract<23:16>(v2053)
  t301 = extract<15:8>(v2053)
  t302 = extract<63:56>(v2055)
  t303 = extract<55:48>(v2055)
  t304 = extract<47:40>(v2055)
  t305 = extract<39:32>(v2055)
  t306 = extract<31:24>(v2055)
  t307 = extract<23:16>(v2055)
  t308 = extract<15:8>(v2055)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v2403)
  t317 = extract<55:48>(v2403)
  t318 = extract<47:40>(v2403)
  t319 = extract<39:32>(v2403)
  t320 = extract<31:24>(v2403)
  t321 = extract<23:16>(v2403)
  t322 = extract<15:8>(v2403)
  t323 = extract<63:56>(v2059)
  t324 = extract<55:48>(v2059)
  t325 = extract<47:40>(v2059)
  t326 = extract<39:32>(v2059)
  t327 = extract<31:24>(v2059)
  t328 = extract<23:16>(v2059)
  t329 = extract<15:8>(v2059)
  t330 = extract<63:56>(v2049)
  t331 = extract<55:48>(v2049)
  t332 = extract<47:40>(v2049)
  t333 = extract<39:32>(v2049)
  t334 = extract<31:24>(v2049)
  t335 = extract<23:16>(v2049)
  t336 = extract<15:8>(v2049)
  t337 = extract<63:56>(v2805)
  t338 = extract<55:48>(v2805)
  t339 = extract<47:40>(v2805)
  t340 = extract<39:32>(v2805)
  t341 = extract<31:24>(v2805)
  t342 = extract<23:16>(v2805)
  t343 = extract<15:8>(v2805)
  t344 = extract<63:56>(v2972)
  t345 = extract<55:48>(v2972)
  t346 = extract<47:40>(v2972)
  t347 = extract<39:32>(v2972)
  t348 = extract<31:24>(v2972)
  t349 = extract<23:16>(v2972)
  t350 = extract<15:8>(v2972)
  t351 = extract<63:56>(v2985)
  t352 = extract<55:48>(v2985)
  t353 = extract<47:40>(v2985)
  t354 = extract<39:32>(v2985)
  t355 = extract<31:24>(v2985)
  t356 = extract<23:16>(v2985)
  t357 = extract<15:8>(v2985)
  t358 = extract<63:56>(v2998)
  t359 = extract<55:48>(v2998)
  t360 = extract<47:40>(v2998)
  t361 = extract<39:32>(v2998)
  t362 = extract<31:24>(v2998)
  t363 = extract<23:16>(v2998)
  t364 = extract<15:8>(v2998)
  t365 = extract<63:56>(v3013)
  t366 = extract<55:48>(v3013)
  t367 = extract<47:40>(v3013)
  t368 = extract<39:32>(v3013)
  t369 = extract<31:24>(v3013)
  t370 = extract<23:16>(v3013)
  t371 = extract<15:8>(v3013)
  t372 = extract<63:56>(v3028)
  t373 = extract<55:48>(v3028)
  t374 = extract<47:40>(v3028)
  t375 = extract<39:32>(v3028)
  t376 = extract<31:24>(v3028)
  t377 = extract<23:16>(v3028)
  t378 = extract<15:8>(v3028)
  t379 = extract<63:56>(v3041)
  t380 = extract<55:48>(v3041)
  t381 = extract<47:40>(v3041)
  t382 = extract<39:32>(v3041)
  t383 = extract<31:24>(v3041)
  t384 = extract<23:16>(v3041)
  t385 = extract<15:8>(v3041)
  t386 = extract<63:56>(v3054)
  t387 = extract<55:48>(v3054)
  t388 = extract<47:40>(v3054)
  t389 = extract<39:32>(v3054)
  t390 = extract<31:24>(v3054)
  t391 = extract<23:16>(v3054)
  t392 = extract<15:8>(v3054)
  t393 = (v4393 - v4400)
  t394 = (extract<31:0>(v4419) & extract<31:0>(v4340))
  t395 = extract<63:56>(v4464)
  t396 = extract<55:48>(v4464)
  t397 = extract<47:40>(v4464)
  t398 = extract<39:32>(v4464)
  t399 = extract<31:24>(v4463)
  t400 = extract<23:16>(v4463)
  t401 = extract<15:8>(v4463)
  t402 = (v4749 - v4756)
  t403 = (((v4685 == 1) ? 0x1 : 0x0) & 0x1)
  t404 = zext<?>(v4815)
  t405 = (extract<31:0>(v4773) & v4816)
  t406 = extract<63:56>(v4820)
  t407 = extract<55:48>(v4820)
  t408 = extract<47:40>(v4820)
  t409 = extract<39:32>(v4820)
  t410 = extract<31:24>(v4819)
  t411 = extract<23:16>(v4819)
  t412 = extract<15:8>(v4819)
  t413 = extract<63:56>(v4849)
  t414 = extract<55:48>(v4849)
  t415 = extract<47:40>(v4849)
  t416 = extract<39:32>(v4849)
  t417 = extract<31:24>(v4849)
  t418 = extract<23:16>(v4849)
  t419 = extract<15:8>(v4849)
  t420 = (extract<31:0>(v5220) & 0x1)
  t421 = extract<63:56>(v5278)
  t422 = extract<55:48>(v5278)
  t423 = extract<47:40>(v5278)
  t424 = extract<39:32>(v5278)
  t425 = extract<31:24>(v5277)
  t426 = extract<23:16>(v5277)
  t427 = extract<15:8>(v5277)
  t428 = extract<63:56>(v5881)
  t429 = extract<55:48>(v5881)
  t430 = extract<47:40>(v5881)
  t431 = extract<39:32>(v5881)
  t432 = extract<31:24>(v5881)
  t433 = extract<23:16>(v5881)
  t434 = extract<15:8>(v5881)
  t435 = extract<63:56>(v5901)
  t436 = extract<55:48>(v5901)
  t437 = extract<47:40>(v5901)
  t438 = extract<39:32>(v5901)
  t439 = extract<31:24>(v5901)
  t440 = extract<23:16>(v5901)
  t441 = extract<15:8>(v5901)
  t442 = extract<63:56>(v5859)
  t443 = extract<55:48>(v5859)
  t444 = extract<47:40>(v5859)
  t445 = extract<39:32>(v5859)
  t446 = extract<31:24>(v5859)
  t447 = extract<23:16>(v5859)
  t448 = extract<15:8>(v5859)
  t449 = extract<63:56>(v6056)
  t450 = extract<55:48>(v6056)
  t451 = extract<47:40>(v6056)
  t452 = extract<39:32>(v6056)
  t453 = extract<31:24>(v6056)
  t454 = extract<23:16>(v6056)
  t455 = extract<15:8>(v6056)
  t456 = extract<63:56>(v5761)
  t457 = extract<55:48>(v5761)
  t458 = extract<47:40>(v5761)
  t459 = extract<39:32>(v5761)
  t460 = extract<31:24>(v5761)
  t461 = extract<23:16>(v5761)
  t462 = extract<15:8>(v5761)
  t463 = extract<63:56>(v6120)
  t464 = extract<55:48>(v6120)
  t465 = extract<47:40>(v6120)
  t466 = extract<39:32>(v6120)
  t467 = extract<31:24>(v6120)
  t468 = extract<23:16>(v6120)
  t469 = extract<15:8>(v6120)
  t470 = extract<31:0>(v6180)
  t471 = (extract<31:0>(v6180) + zext<?>(v6206))
  t472 = (v6212 - (v6196 + zext<?>(v6230)))
  t473 = extract<63:56>(v6273)
  t474 = extract<55:48>(v6273)
  t475 = extract<47:40>(v6273)
  t476 = extract<39:32>(v6273)
  t477 = extract<31:24>(v6273)
  t478 = extract<23:16>(v6273)
  t479 = extract<15:8>(v6273)
  t480 = extract<63:56>(v6360)
  t481 = extract<55:48>(v6360)
  t482 = extract<47:40>(v6360)
  t483 = extract<39:32>(v6360)
  t484 = extract<31:24>(v6360)
  t485 = extract<23:16>(v6360)
  t486 = extract<15:8>(v6360)
  t487 = extract<63:56>(v6395)
  t488 = extract<55:48>(v6395)
  t489 = extract<47:40>(v6395)
  t490 = extract<39:32>(v6395)
  t491 = extract<31:24>(v6395)
  t492 = extract<23:16>(v6395)
  t493 = extract<15:8>(v6395)
  t494 = extract<63:56>(v6480)
  t495 = extract<55:48>(v6480)
  t496 = extract<47:40>(v6480)
  t497 = extract<39:32>(v6480)
  t498 = extract<31:24>(v6480)
  t499 = extract<23:16>(v6480)
  t500 = extract<15:8>(v6480)
  t501 = extract<7:0>(v6719)
  t502 = (0x2 * extract<7:0>(v6719))
  t503 = (0x3 * extract<7:0>(v6719))
  t504 = (0x4 * extract<7:0>(v6719))
  t505 = (0x5 * extract<7:0>(v6719))
  t506 = (0x6 * extract<7:0>(v6719))
  t507 = (0x7 * extract<7:0>(v6719))
  t508 = (0x8 * extract<7:0>(v6719))
  t509 = (0x9 * extract<7:0>(v6719))
  t510 = (0xa * extract<7:0>(v6719))
  t511 = (0xb * extract<7:0>(v6719))
  t512 = (0xc * extract<7:0>(v6719))
  t513 = (0xd * extract<7:0>(v6719))
  t514 = (0xe * extract<7:0>(v6719))
  t515 = (0xf * extract<7:0>(v6719))
  t516 = (0x10 * extract<7:0>(v6719))
  t517 = (0x11 * extract<7:0>(v6719))
  t518 = (0x12 * extract<7:0>(v6719))
  t519 = (0x13 * extract<7:0>(v6719))
  t520 = (0x14 * extract<7:0>(v6719))
  t521 = (0x15 * extract<7:0>(v6719))
  t522 = (0x16 * extract<7:0>(v6719))
  t523 = (0x17 * extract<7:0>(v6719))
  t524 = (0x18 * extract<7:0>(v6719))
  t525 = (0x19 * extract<7:0>(v6719))
  t526 = (0x1a * extract<7:0>(v6719))
  t527 = (0x1b * extract<7:0>(v6719))
  t528 = (0x1c * extract<7:0>(v6719))
  t529 = (0x1d * extract<7:0>(v6719))
  t530 = (0x1e * extract<7:0>(v6719))
  t531 = (0x1f * extract<7:0>(v6719))
  t532 = (0x20 * extract<7:0>(v6719))
  t533 = (0x21 * extract<7:0>(v6719))
  t534 = (0x22 * extract<7:0>(v6719))
  t535 = (0x23 * extract<7:0>(v6719))
  t536 = (0x24 * extract<7:0>(v6719))
  t537 = (0x25 * extract<7:0>(v6719))
  t538 = (0x26 * extract<7:0>(v6719))
  t539 = (0x27 * extract<7:0>(v6719))
  t540 = (0x28 * extract<7:0>(v6719))
  t541 = (0x29 * extract<7:0>(v6719))
  t542 = (0x2a * extract<7:0>(v6719))
  t543 = (0x2b * extract<7:0>(v6719))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140115e6e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14082bd7b: mov rbp, rsp
    rbp = v2770;

    // 0x14082bd85: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14082bd8d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14082bd99: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x14082bdc4: mov r9, rdx
    r9 = v2851;

    // 0x14082bdc7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14082be1f: mov r10, r9
    r10 = v2853;

    // 0x14082be40: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14082be4c: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14082be55: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14082be64: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14082be6c: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x14082be78: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x14082be80: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x14082be8f: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x14082be9e: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x14082bee3: imul rdi, rsi
    rdi = v3126;

    // 0x14082bf1e: imul rdx, rsi
    rdx = v3195;

    // 0x14082bf22: mov r13, rsi
    r13 = v3166;

    // 0x14082bf53: add rdi, rsi
    rdi = v3263;

    // 0x14082bf56: mov rcx, r11
    rcx = v3026;

    // 0x14082bf67: mov rax, rcx
    rax = v3285;

    // 0x14082bf6d: mov rsi, rax
    rsi = v3296;

    // 0x14082bf93: add rax, rsi
    rax = v3301;

    // 0x14082bfc6: mov rcx, rax
    rcx = v3331;

    // 0x14082bfd1: mov r10, rax
    r10 = v3331;

    // 0x14082c008: mov r9, rax
    r9 = v3331;

    // 0x14082c05d: mov r9, rax
    r9 = v3672;

    // 0x14082c060: mov rsi, r11
    rsi = v3026;

    // 0x14082c071: mov rax, rsi
    rax = v3683;

    // 0x14082c077: mov rcx, rax
    rcx = v3694;

    // 0x14082c090: mov rax, r11
    rax = v3026;

    // 0x14082c0ae: mov r10, rax
    r10 = v3754;

    // 0x14082c0b1: add r10, rcx
    r10 = v3699;

    // 0x14082c0c0: lea rax, [r10 + rsi]
    rax = v3785;

    // 0x14082c0c7: add rsi, rsi
    rsi = v3789;

    // 0x14082c0ca: mov rcx, rax
    rcx = v3787;

    // 0x14082c0cd: sub rax, rsi
    rax = v3787;

    // 0x14082c0d3: mov rsi, r10
    rsi = v3769;

    // 0x14082c0dc: mov rdx, r10
    rdx = v3769;

    // 0x14082c0ef: mov r8, r10
    r8 = v3769;

    // 0x14082c11d: mov rdx, r9
    rdx = v3679;

    // 0x14082c12e: mov rax, rsi
    rax = v3970;

    // 0x14082c131: imul rax, r13
    rax = v3989;

    // 0x14082c13f: mov r9, qword ptr [rbp - 0x38]
    r9 = v2818;

    // 0x14082c165: add rsi, rax
    rsi = v4040;

    // 0x14082c176: mov r11, qword ptr [rbp - 0x68]
    r11 = v2985;

    // 0x14082c17a: mov r10, r11
    r10 = v4073;

    // 0x14082c17d: xor r10, r8
    r10 = t1;

    // 0x14082c180: imul r10, r8
    r10 = t2;

    // 0x14082c184: mov rcx, r10
    rcx = v4084;

    // 0x14082c187: shr rcx, 0x3c
    rcx = t3;

    // 0x14082c18b: mov rdx, r10
    rdx = v4084;

    // 0x14082c18e: shr rdx, 0x20
    rdx = t4;

    // 0x14082c192: shr rdx, cl
    rdx = t5;

    // 0x14082c19f: mov r14, r11
    r14 = v4073;

    // 0x14082c1a2: xor r14, rbx
    r14 = t6;

    // 0x14082c1a5: imul r14, rbx
    r14 = t7;

    // 0x14082c1a9: mov rcx, r14
    rcx = v4124;

    // 0x14082c1ac: shr rcx, 0x3c
    rcx = t8;

    // 0x14082c1b0: mov rax, r14
    rax = v4124;

    // 0x14082c1b3: shr rax, 0x20
    rax = t9;

    // 0x14082c1b7: shr rax, cl
    rax = t10;

    // 0x14082c1ba: xor rdx, r10
    rdx = t11;

    // 0x14082c1bd: imul rdx, r8
    rdx = t12;

    // 0x14082c1c1: xor rax, r14
    rax = t13;

    // 0x14082c1c4: imul rax, rbx
    rax = t14;

    // 0x14082c1c8: xor rdx, rax
    rdx = t15;

    // 0x14082c1d5: add r10, rdx
    r10 = t16;

    // 0x14082c1e2: mov r8, r11
    r8 = v4073;

    // 0x14082c1e5: xor r8, rdx
    r8 = t17;

    // 0x14082c1e8: imul r8, rdx
    r8 = t18;

    // 0x14082c1ec: mov rcx, r8
    rcx = v4203;

    // 0x14082c1ef: shr rcx, 0x3c
    rcx = t19;

    // 0x14082c1f3: mov rbx, r8
    rbx = v4203;

    // 0x14082c1f6: shr rbx, 0x20
    rbx = t20;

    // 0x14082c1fa: shr rbx, cl
    rbx = t21;

    // 0x14082c1fd: xor rbx, r8
    rbx = t22;

    // 0x14082c200: imul rbx, rdx
    rbx = t23;

    // 0x14082c204: xor rbx, rax
    rbx = t24;

    // 0x14082c211: xor rdx, rbx
    rdx = t25;

    // 0x14082c21e: mov rbx, r11
    rbx = v4073;

    // 0x14082c221: xor rbx, r8
    rbx = t26;

    // 0x14082c224: imul rbx, r8
    rbx = t27;

    // 0x14082c228: mov rcx, rbx
    rcx = v4270;

    // 0x14082c22b: shr rcx, 0x3c
    rcx = t28;

    // 0x14082c22f: mov r14, rbx
    r14 = v4270;

    // 0x14082c232: shr r14, 0x20
    r14 = t29;

    // 0x14082c236: shr r14, cl
    r14 = t30;

    // 0x14082c239: xor r14, rbx
    r14 = t31;

    // 0x14082c23c: imul r14, r8
    r14 = t32;

    // 0x14082c240: xor r14, rax
    r14 = t33;

    // 0x14082c24d: xor rcx, r14
    rcx = t34;

    // 0x14082c252: or rcx, rdx
    rcx = t35;

    // 0x14082c255: sete bl
    rbx = t36;

    // 0x14082c262: mov r8, r11
    r8 = v4073;

    // 0x14082c265: xor r8, rdx
    r8 = t37;

    // 0x14082c268: imul r8, rdx
    r8 = t38;

    // 0x14082c26c: mov rcx, r8
    rcx = v4353;

    // 0x14082c26f: shr rcx, 0x3c
    rcx = t39;

    // 0x14082c273: mov r14, r8
    r14 = v4353;

    // 0x14082c276: shr r14, 0x20
    r14 = t40;

    // 0x14082c27a: shr r14, cl
    r14 = t41;

    // 0x14082c27d: xor r14, r8
    r14 = t42;

    // 0x14082c280: imul r14, rdx
    r14 = t43;

    // 0x14082c284: xor r14, rax
    r14 = t44;

    // 0x14082c296: sete cl
    rcx = t45;

    // 0x14082c299: mov rsi, rcx
    rsi = v4417;

    // 0x14082c2a6: mov r13, qword ptr [rbp - 0x48]
    r13 = v3013;

    // 0x14082c2aa: mov r14, r13
    r14 = v4423;

    // 0x14082c2ad: xor r14, r8
    r14 = t46;

    // 0x14082c2b0: imul r14, r8
    r14 = t47;

    // 0x14082c2b4: mov rcx, r14
    rcx = v4434;

    // 0x14082c2b7: shr rcx, 0x3c
    rcx = t48;

    // 0x14082c2bb: mov rax, r14
    rax = v4434;

    // 0x14082c2be: shr rax, 0x20
    rax = t49;

    // 0x14082c2c2: shr rax, cl
    rax = t50;

    // 0x14082c2c5: and esi, ebx
    rsi = t51;

    // 0x14082c2cb: xor rax, r14
    rax = t52;

    // 0x14082c2ce: imul rax, r8
    rax = t53;

    // 0x14082c2dc: mov r14, r13
    r14 = v4423;

    // 0x14082c2df: xor r14, rbx
    r14 = t54;

    // 0x14082c2e2: imul r14, rbx
    r14 = t55;

    // 0x14082c2e6: mov rcx, r14
    rcx = v4504;

    // 0x14082c2e9: shr rcx, 0x3c
    rcx = t56;

    // 0x14082c2ed: mov r8, r14
    r8 = v4504;

    // 0x14082c2f0: shr r8, 0x20
    r8 = t57;

    // 0x14082c2f4: shr r8, cl
    r8 = t58;

    // 0x14082c2f7: xor r8, r14
    r8 = t59;

    // 0x14082c2fa: imul r8, rbx
    r8 = t60;

    // 0x14082c2fe: xor r8, rax
    r8 = t61;

    // 0x14082c30b: mov r14, r13
    r14 = v4423;

    // 0x14082c30e: xor r14, rbx
    r14 = t62;

    // 0x14082c311: imul r14, rbx
    r14 = t63;

    // 0x14082c315: mov rcx, r14
    rcx = v4562;

    // 0x14082c318: shr rcx, 0x3c
    rcx = t64;

    // 0x14082c31c: mov r15, r14
    r15 = v4562;

    // 0x14082c31f: shr r15, 0x20
    r15 = t65;

    // 0x14082c323: shr r15, cl
    r15 = t66;

    // 0x14082c330: xor rcx, r8
    rcx = t67;

    // 0x14082c333: xor r15, r14
    r15 = t68;

    // 0x14082c336: imul r15, rbx
    r15 = t69;

    // 0x14082c33a: xor r15, rax
    r15 = t70;

    // 0x14082c347: xor rbx, r15
    rbx = t71;

    // 0x14082c34a: imul r10, rsi
    r10 = t72;

    // 0x14082c34e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3095;

    // 0x14082c366: sub r8, r10
    r8 = t73;

    // 0x14082c371: imul r8, rsi
    r8 = v4655;

    // 0x14082c375: or rbx, rcx
    rbx = t74;

    // 0x14082c378: sete bl
    rbx = t75;

    // 0x14082c385: mov r15, r13
    r15 = v4423;

    // 0x14082c388: mov rsi, r13
    rsi = v4423;

    // 0x14082c38b: xor r15, r14
    r15 = t76;

    // 0x14082c38e: imul r15, r14
    r15 = t77;

    // 0x14082c392: mov rcx, r15
    rcx = v4702;

    // 0x14082c395: shr rcx, 0x3c
    rcx = t78;

    // 0x14082c399: mov r13, r15
    r13 = v4702;

    // 0x14082c39c: shr r13, 0x20
    r13 = t79;

    // 0x14082c3a0: shr r13, cl
    r13 = t80;

    // 0x14082c3a3: and bl, dl
    rbx = t81;

    // 0x14082c3a5: xor r13, r15
    r13 = t82;

    // 0x14082c3a8: imul r13, r14
    r13 = t83;

    // 0x14082c3ac: xor r13, rax
    r13 = t84;

    // 0x14082c3be: sete dl
    rdx = t85;

    // 0x14082c3cb: mov r15, rsi
    r15 = v4693;

    // 0x14082c3ce: xor r15, r14
    r15 = t86;

    // 0x14082c3d1: imul r15, r14
    r15 = t87;

    // 0x14082c3d5: mov rcx, r15
    rcx = v4786;

    // 0x14082c3d8: shr rcx, 0x3c
    rcx = t88;

    // 0x14082c3dc: mov rsi, r15
    rsi = v4786;

    // 0x14082c3df: shr rsi, 0x20
    rsi = t89;

    // 0x14082c3e3: shr rsi, cl
    rsi = t90;

    // 0x14082c3e6: movzx ecx, bl
    rcx = t91;

    // 0x14082c3e9: and edx, ecx
    rdx = t92;

    // 0x14082c3ef: xor rsi, r15
    rsi = t93;

    // 0x14082c3f2: imul rsi, r14
    rsi = t94;

    // 0x14082c3f6: xor rsi, rax
    rsi = t95;

    // 0x14082c3fd: add r8, r10
    r8 = t96;

    // 0x14082c400: mov rax, rsi
    rax = v4849;

    // 0x14082c403: sub rax, r8
    rax = t97;

    // 0x14082c410: add r12, rax
    r12 = t98;

    // 0x14082c413: imul r12, rdx
    r12 = t99;

    // 0x14082c417: add r12, r8
    r12 = t100;

    // 0x14082c424: mov rbx, r11
    rbx = v4073;

    // 0x14082c427: xor rbx, r8
    rbx = t101;

    // 0x14082c42a: imul rbx, r8
    rbx = t102;

    // 0x14082c42e: mov rcx, rbx
    rcx = v4918;

    // 0x14082c431: shr rcx, 0x3c
    rcx = t103;

    // 0x14082c435: mov r10, rbx
    r10 = v4918;

    // 0x14082c438: shr r10, 0x20
    r10 = t104;

    // 0x14082c43c: shr r10, cl
    r10 = t105;

    // 0x14082c449: mov r13, r11
    r13 = v4073;

    // 0x14082c44c: xor r13, r14
    r13 = t106;

    // 0x14082c44f: imul r13, r14
    r13 = t107;

    // 0x14082c453: mov rcx, r13
    rcx = v4958;

    // 0x14082c456: shr rcx, 0x3c
    rcx = t108;

    // 0x14082c45a: mov rax, r13
    rax = v4958;

    // 0x14082c45d: shr rax, 0x20
    rax = t109;

    // 0x14082c461: shr rax, cl
    rax = t110;

    // 0x14082c464: xor r10, rbx
    r10 = t111;

    // 0x14082c467: imul r10, r8
    r10 = t112;

    // 0x14082c46b: xor rax, r13
    rax = t113;

    // 0x14082c46e: imul rax, r14
    rax = t114;

    // 0x14082c472: xor r10, rax
    r10 = t115;

    // 0x14082c47f: xor r8, r10
    r8 = t116;

    // 0x14082c48c: mov rbx, r11
    rbx = v4073;

    // 0x14082c48f: xor rbx, r10
    rbx = t117;

    // 0x14082c492: imul rbx, r10
    rbx = t118;

    // 0x14082c496: mov rcx, rbx
    rcx = v5036;

    // 0x14082c499: shr rcx, 0x3c
    rcx = t119;

    // 0x14082c49d: mov r14, rbx
    r14 = v5036;

    // 0x14082c4a0: shr r14, 0x20
    r14 = t120;

    // 0x14082c4a4: shr r14, cl
    r14 = t121;

    // 0x14082c4a7: xor r14, rbx
    r14 = t122;

    // 0x14082c4aa: imul r14, r10
    r14 = t123;

    // 0x14082c4ae: xor r14, rax
    r14 = t124;

    // 0x14082c4bb: xor rbx, r14
    rbx = t125;

    // 0x14082c4c8: mov r14, r11
    r14 = v4073;

    // 0x14082c4cb: xor r14, r10
    r14 = t126;

    // 0x14082c4ce: imul r14, r10
    r14 = t127;

    // 0x14082c4d2: mov rcx, r14
    rcx = v5103;

    // 0x14082c4d5: shr rcx, 0x3c
    rcx = t128;

    // 0x14082c4d9: mov r13, r14
    r13 = v5103;

    // 0x14082c4dc: shr r13, 0x20
    r13 = t129;

    // 0x14082c4e0: shr r13, cl
    r13 = t130;

    // 0x14082c4e3: or rbx, r8
    rbx = t131;

    // 0x14082c4e6: xor r13, r14
    r13 = t132;

    // 0x14082c4e9: imul r13, r10
    r13 = t133;

    // 0x14082c4ed: xor r13, rax
    r13 = t134;

    // 0x14082c4fa: xor rcx, r13
    rcx = t135;

    // 0x14082c4fd: mov r15, qword ptr [rbp - 0x10]
    r15 = v3166;

    // 0x14082c507: mov r10, r9
    r10 = v3997;

    // 0x14082c514: sub r14, r12
    r14 = t136;

    // 0x14082c51f: imul r14, rdx
    r14 = v5181;

    // 0x14082c525: or rcx, rbx
    rcx = t137;

    // 0x14082c528: sete dl
    rdx = t138;

    // 0x14082c535: mov r13, r11
    r13 = v4073;

    // 0x14082c538: xor r13, rbx
    r13 = t139;

    // 0x14082c53b: imul r13, rbx
    r13 = t140;

    // 0x14082c53f: mov rcx, r13
    rcx = v5233;

    // 0x14082c542: shr rcx, 0x3c
    rcx = t141;

    // 0x14082c546: mov r8, r13
    r8 = v5233;

    // 0x14082c549: shr r8, 0x20
    r8 = t142;

    // 0x14082c54d: shr r8, cl
    r8 = t143;

    // 0x14082c55a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4052;

    // 0x14082c562: and edx, r15d
    rdx = t144;

    // 0x14082c565: mov rsi, rdx
    rsi = v5278;

    // 0x14082c56c: xor r8, r13
    r8 = t145;

    // 0x14082c56f: imul r8, rbx
    r8 = t146;

    // 0x14082c573: xor r8, rax
    r8 = t147;

    // 0x14082c576: sub r8, r12
    r8 = t148;

    // 0x14082c579: sub r8, r14
    r8 = t149;

    // 0x14082c586: mov rdi, r11
    rdi = v4073;

    // 0x14082c589: xor rdi, rax
    rdi = t150;

    // 0x14082c58c: imul rdi, rax
    rdi = t151;

    // 0x14082c590: mov rcx, rdi
    rcx = v5343;

    // 0x14082c593: shr rcx, 0x3c
    rcx = t152;

    // 0x14082c597: mov r13, rdi
    r13 = v5343;

    // 0x14082c59a: shr r13, 0x20
    r13 = t153;

    // 0x14082c59e: shr r13, cl
    r13 = t154;

    // 0x14082c5ab: add rbx, r8
    rbx = t155;

    // 0x14082c5ae: xor r13, rdi
    r13 = t156;

    // 0x14082c5b1: imul r13, rax
    r13 = t157;

    // 0x14082c5bf: mov rdi, r11
    rdi = v4073;

    // 0x14082c5c2: xor rdi, rax
    rdi = t158;

    // 0x14082c5c5: imul rdi, rax
    rdi = t159;

    // 0x14082c5c9: mov rcx, rdi
    rcx = v5404;

    // 0x14082c5cc: shr rcx, 0x3c
    rcx = t160;

    // 0x14082c5d0: mov r8, rdi
    r8 = v5404;

    // 0x14082c5d3: shr r8, 0x20
    r8 = t161;

    // 0x14082c5d7: shr r8, cl
    r8 = t162;

    // 0x14082c5da: xor r8, rdi
    r8 = t163;

    // 0x14082c5dd: imul r8, rax
    r8 = t164;

    // 0x14082c5e1: xor r8, r13
    r8 = t165;

    // 0x14082c5ee: xor rdx, r8
    rdx = t166;

    // 0x14082c5fb: mov r9, r11
    r9 = v4073;

    // 0x14082c5fe: xor r9, r8
    r9 = t167;

    // 0x14082c601: imul r9, r8
    r9 = t168;

    // 0x14082c605: mov rcx, r9
    rcx = v5471;

    // 0x14082c608: shr rcx, 0x3c
    rcx = t169;

    // 0x14082c60c: mov rdi, r9
    rdi = v5471;

    // 0x14082c60f: shr rdi, 0x20
    rdi = t170;

    // 0x14082c613: shr rdi, cl
    rdi = t171;

    // 0x14082c616: xor rdi, r9
    rdi = t172;

    // 0x14082c619: imul rdi, r8
    rdi = t173;

    // 0x14082c61d: xor rdi, r13
    rdi = t174;

    // 0x14082c62a: mov rax, r11
    rax = v4073;

    // 0x14082c62d: xor rax, r8
    rax = t175;

    // 0x14082c630: imul rax, r8
    rax = t176;

    // 0x14082c634: mov rcx, rax
    rcx = v5529;

    // 0x14082c637: shr rcx, 0x3c
    rcx = t177;

    // 0x14082c63b: mov r9, rax
    r9 = v5529;

    // 0x14082c63e: shr r9, 0x20
    r9 = t178;

    // 0x14082c642: shr r9, cl
    r9 = t179;

    // 0x14082c64f: xor rcx, rdi
    rcx = t180;

    // 0x14082c652: or rcx, rdx
    rcx = t181;

    // 0x14082c655: xor r9, rax
    r9 = t182;

    // 0x14082c658: imul r9, r8
    r9 = t183;

    // 0x14082c65c: xor r9, r13
    r9 = t184;

    // 0x14082c669: xor rax, r9
    rax = t185;

    // 0x14082c66c: imul rbx, rsi
    rbx = t186;

    // 0x14082c670: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2853;

    // 0x14082c676: mov rdi, r10
    rdi = v5177;

    // 0x14082c67c: lea r9, [r14 + rbx]
    r9 = t187;

    // 0x14082c680: add r9, r12
    r9 = t188;

    // 0x14082c68d: sub r8, r9
    r8 = t189;

    // 0x14082c69e: or rax, rcx
    rax = t190;

    // 0x14082c6a1: sete r15b
    r15 = t191;

    // 0x14082c6b1: mov rdi, r11
    rdi = v4073;

    // 0x14082c6b4: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2972;

    // 0x14082c6bb: sub r10, r11
    r10 = t192;

    // 0x14082c6c8: mov rdx, rdi
    rdx = v5689;

    // 0x14082c6cb: xor rdx, r11
    rdx = t193;

    // 0x14082c6ce: imul rdx, r11
    rdx = t194;

    // 0x14082c6d2: mov rcx, rdx
    rcx = v5712;

    // 0x14082c6d5: shr rcx, 0x3c
    rcx = t195;

    // 0x14082c6d9: mov rax, rdx
    rax = v5712;

    // 0x14082c6dc: shr rax, 0x20
    rax = t196;

    // 0x14082c6e0: shr rax, cl
    rax = t197;

    // 0x14082c6ea: or rsi, r15
    rsi = v5743;

    // 0x14082c6ed: imul r10, rsi
    r10 = v5693;

    // 0x14082c6f1: add r10, rdi
    r10 = t198;

    // 0x14082c6f4: xor rax, rdx
    rax = t199;

    // 0x14082c6f7: imul rax, r11
    rax = t200;

    // 0x14082c6fb: xor rax, r13
    rax = t201;

    // 0x14082c6fe: sub rax, r12
    rax = t202;

    // 0x14082c701: sub rax, r14
    rax = t203;

    // 0x14082c704: sub rax, rbx
    rax = t204;

    // 0x14082c707: sub rax, r8
    rax = v5803;

    // 0x14082c714: add rcx, rax
    rcx = t205;

    // 0x14082c717: add r9, qword ptr [rbp - 0x58]
    r9 = t206;

    // 0x14082c71b: add r9, r8
    r9 = v5829;

    // 0x14082c728: add rbx, r9
    rbx = t207;

    // 0x14082c72f: add rbx, rcx
    rbx = v5847;

    // 0x14082c732: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2805;

    // 0x14082c739: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3028;

    // 0x14082c740: sub rdi, r9
    rdi = t208;

    // 0x14082c743: mov rax, qword ptr [rbp - 0x28]
    rax = v4663;

    // 0x14082c747: or rax, qword ptr [rbp - 0x20]
    rax = t209;

    // 0x14082c74f: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4464;

    // 0x14082c753: or rcx, rax
    rcx = t210;

    // 0x14082c75a: mov rax, rcx
    rax = v5901;

    // 0x14082c75d: imul rax, rdi
    rax = t211;

    // 0x14082c761: add r9, rax
    r9 = t212;

    // 0x14082c764: mov r8, qword ptr [rbp - 0x18]
    r8 = v5278;

    // 0x14082c768: or r8, qword ptr [rbp - 0x40]
    r8 = t213;

    // 0x14082c76c: mov r11, qword ptr [rbp - 0x38]
    r11 = v2818;

    // 0x14082c779: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3067;

    // 0x14082c780: mov rdx, r13
    rdx = v5961;

    // 0x14082c786: mov rcx, r9
    rcx = v5925;

    // 0x14082c789: mov r9, qword ptr [rbp - 0x88]
    r9 = v3769;

    // 0x14082c790: sub r9, rcx
    r9 = t214;

    // 0x14082c793: imul r9, r8
    r9 = t215;

    // 0x14082c797: sub rdx, rcx
    rdx = t214;

    // 0x14082c79a: add rcx, r9
    rcx = t216;

    // 0x14082c79d: sub rdx, r9
    rdx = t217;

    // 0x14082c7a0: add r9, rax
    r9 = t218;

    // 0x14082c7a3: mov rax, rdi
    rax = v5871;

    // 0x14082c7a6: sub rax, r9
    rax = t219;

    // 0x14082c7a9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5638;

    // 0x14082c7b1: add rcx, rdx
    rcx = v5996;

    // 0x14082c7b4: sub rax, rdx
    rax = v6022;

    // 0x14082c7bb: add rax, rcx
    rax = v6036;

    // 0x14082c7be: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x14082c7d0: mov r10, r15
    r10 = v5671;

    // 0x14082c7d3: or r10, rdi
    r10 = v6030;

    // 0x14082c7e0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2998;

    // 0x14082c7e7: imul rax, rcx
    rax = t220;

    // 0x14082c7ef: add rax, rcx
    rax = v6110;

    // 0x14082c7fa: mov rax, r13
    rax = v5961;

    // 0x14082c7fd: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3041;

    // 0x14082c804: or rax, rdi
    rax = v6141;

    // 0x14082c807: lea rdx, [rdi + r13]
    rdx = v6141;

    // 0x14082c80b: mov rcx, rdx
    rcx = v6150;

    // 0x14082c81b: mov r9, r13
    r9 = v5961;

    // 0x14082c821: and rcx, rax
    rcx = t221;

    // 0x14082c824: shr rdi, 0x2a
    rdi = t222;

    // 0x14082c82f: or r14d, edi
    r14 = t223;

    // 0x14082c835: adc r13d, edi
    r13 = t224;

    // 0x14082c83e: sbb r13d, r14d
    r13 = t225;

    // 0x14082c841: shl r13, 0x2a
    r13 = t226;

    // 0x14082c845: or r13, rdx
    r13 = v6245;

    // 0x14082c848: mov rax, qword ptr [rbp - 0x48]
    rax = v3013;

    // 0x14082c84c: sub rax, r13
    rax = t227;

    // 0x14082c84f: imul rax, rsi
    rax = v6261;

    // 0x14082c853: add rax, r13
    rax = t228;

    // 0x14082c85e: mov rax, qword ptr [rbp - 0x98]
    rax = v3026;

    // 0x14082c865: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3679;

    // 0x14082c86f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5901;

    // 0x14082c873: imul rdx, rax
    rdx = t229;

    // 0x14082c877: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3970;

    // 0x14082c87b: sub rdi, rdx
    rdi = t230;

    // 0x14082c87e: imul rdi, r8
    rdi = t231;

    // 0x14082c882: add rcx, rdx
    rcx = t232;

    // 0x14082c885: sub rax, rdx
    rax = t233;

    // 0x14082c888: add rcx, rdi
    rcx = t234;

    // 0x14082c88b: sub rax, rdi
    rax = t235;

    // 0x14082c892: add rax, rcx
    rax = v6340;

    // 0x14082c89d: mov rax, qword ptr [rbp - 0xd8]
    rax = v3054;

    // 0x14082c8a4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3080;

    // 0x14082c8ab: sub rax, rcx
    rax = v6379;

    // 0x14082c8ae: imul rax, rsi
    rax = v6383;

    // 0x14082c8b2: add rax, rcx
    rax = v6391;

    // 0x14082c8e9: add rax, qword ptr [rbp - 0x78]
    rax = t236;

    // 0x14082c8ed: imul rax, qword ptr [rbp - 0x20]
    rax = t237;

    // 0x14082c8f2: mov r8, qword ptr [rbp - 0x60]
    r8 = v2855;

    // 0x14082c8f6: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2792;

    // 0x14082c90a: add rcx, rax
    rcx = t238;

    // 0x14082c91f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5881;

    // 0x14082c923: imul rax, rcx
    rax = t239;

    // 0x14082c938: imul rdi, rcx
    rdi = t240;

    // 0x14082c946: add rcx, rdi
    rcx = t241;

    // 0x14082c949: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6523;

    // 0x14082c94e: sub rdi, rcx
    rdi = t242;

    // 0x14082c95b: add rdx, rdi
    rdx = t243;

    // 0x14082c95e: imul rdx, qword ptr [rbp - 0x18]
    rdx = t244;

    // 0x14082c963: sub rdi, rdx
    rdi = t245;

    // 0x14082c970: add rsi, rdi
    rsi = t246;

    // 0x14082c978: sub rdi, rsi
    rdi = v6557;

    // 0x14082c97b: mov r9, rdi
    r9 = v6579;

    // 0x14082c988: add rdi, r9
    rdi = t247;

    // 0x14082c98f: add rax, r8
    rax = t248;

    // 0x14082c992: add rax, rcx
    rax = t249;

    // 0x14082c995: add rax, rdx
    rax = t250;

    // 0x14082c998: add rax, rsi
    rax = v6619;

    // 0x14082c99b: add rax, rdi
    rax = v6627;

    // 0x14082c9a8: add rcx, rax
    rcx = t251;

    // 0x14082c9ab: add rcx, rbx
    rcx = t252;

    // 0x14082c9b5: pop rbp
    rbp = v2057;

    // 0x14045b960: mov rsp, r12
    rsp = v6064;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6056;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5761;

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
    rsi = v6120;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6273;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6360;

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
    rdx = v6395;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14045b970: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t253;
    *(uint8_t*)0x7fff001fee4e = t254;
    *(uint8_t*)0x7fff001fee4d = t255;
    *(uint8_t*)0x7fff001fee4c = t256;
    *(uint8_t*)0x7fff001fee4b = t257;
    *(uint8_t*)0x7fff001fee4a = t258;
    *(uint8_t*)0x7fff001fee49 = t259;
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
    *(uint8_t*)0x7fff001fee77 = t260;
    *(uint8_t*)0x7fff001fee76 = t261;
    *(uint8_t*)0x7fff001fee75 = t262;
    *(uint8_t*)0x7fff001fee74 = t263;
    *(uint8_t*)0x7fff001fee73 = t264;
    *(uint8_t*)0x7fff001fee72 = t265;
    *(uint8_t*)0x7fff001fee71 = t266;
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
    *(uint8_t*)0x7fff001fee97 = t267;
    *(uint8_t*)0x7fff001fee96 = t268;
    *(uint8_t*)0x7fff001fee95 = t269;
    *(uint8_t*)0x7fff001fee94 = t270;
    *(uint8_t*)0x7fff001fee93 = t271;
    *(uint8_t*)0x7fff001fee92 = t272;
    *(uint8_t*)0x7fff001fee91 = t273;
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
    *(uint8_t*)0x7fff001feecf = t274;
    *(uint8_t*)0x7fff001feece = t275;
    *(uint8_t*)0x7fff001feecd = t276;
    *(uint8_t*)0x7fff001feecc = t277;
    *(uint8_t*)0x7fff001feecb = t278;
    *(uint8_t*)0x7fff001feeca = t279;
    *(uint8_t*)0x7fff001feec9 = t280;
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
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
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
    *(uint8_t*)0x7fff001fef2f = t288;
    *(uint8_t*)0x7fff001fef2e = t289;
    *(uint8_t*)0x7fff001fef2d = t290;
    *(uint8_t*)0x7fff001fef2c = t291;
    *(uint8_t*)0x7fff001fef2b = t292;
    *(uint8_t*)0x7fff001fef2a = t293;
    *(uint8_t*)0x7fff001fef29 = t294;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t295;
    *(uint8_t*)0x7fff001fef3e = t296;
    *(uint8_t*)0x7fff001fef3d = t297;
    *(uint8_t*)0x7fff001fef3c = t298;
    *(uint8_t*)0x7fff001fef3b = t299;
    *(uint8_t*)0x7fff001fef3a = t300;
    *(uint8_t*)0x7fff001fef39 = t301;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t302;
    *(uint8_t*)0x7fff001fef46 = t303;
    *(uint8_t*)0x7fff001fef45 = t304;
    *(uint8_t*)0x7fff001fef44 = t305;
    *(uint8_t*)0x7fff001fef43 = t306;
    *(uint8_t*)0x7fff001fef42 = t307;
    *(uint8_t*)0x7fff001fef41 = t308;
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
    *(uint8_t*)0x7fff001fef67 = t309;
    *(uint8_t*)0x7fff001fef66 = t310;
    *(uint8_t*)0x7fff001fef65 = t311;
    *(uint8_t*)0x7fff001fef64 = t312;
    *(uint8_t*)0x7fff001fef63 = t313;
    *(uint8_t*)0x7fff001fef62 = t314;
    *(uint8_t*)0x7fff001fef61 = t315;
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
    *(uint8_t*)0x7fff001fef97 = t316;
    *(uint8_t*)0x7fff001fef96 = t317;
    *(uint8_t*)0x7fff001fef95 = t318;
    *(uint8_t*)0x7fff001fef94 = t319;
    *(uint8_t*)0x7fff001fef93 = t320;
    *(uint8_t*)0x7fff001fef92 = t321;
    *(uint8_t*)0x7fff001fef91 = t322;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t323;
    *(uint8_t*)0x7fff001fef9e = t324;
    *(uint8_t*)0x7fff001fef9d = t325;
    *(uint8_t*)0x7fff001fef9c = t326;
    *(uint8_t*)0x7fff001fef9b = t327;
    *(uint8_t*)0x7fff001fef9a = t328;
    *(uint8_t*)0x7fff001fef99 = t329;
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
    *(uint8_t*)0x7fff001fefb7 = t330;
    *(uint8_t*)0x7fff001fefb6 = t331;
    *(uint8_t*)0x7fff001fefb5 = t332;
    *(uint8_t*)0x7fff001fefb4 = t333;
    *(uint8_t*)0x7fff001fefb3 = t334;
    *(uint8_t*)0x7fff001fefb2 = t335;
    *(uint8_t*)0x7fff001fefb1 = t336;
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

    // 0x14044c59a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140115e7f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140115e90: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14082bd7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14082bd89: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x29;
    *(uint8_t*)0x7fff001fedde = 0xf5;
    *(uint8_t*)0x7fff001feddd = 0xec;
    *(uint8_t*)0x7fff001feddc = 0x34;
    *(uint8_t*)0x7fff001feddb = 0xd2;
    *(uint8_t*)0x7fff001fedda = 0xaf;
    *(uint8_t*)0x7fff001fedd9 = 0xad;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x14082bd92: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t337;
    *(uint8_t*)0x7fff001fed6e = t338;
    *(uint8_t*)0x7fff001fed6d = t339;
    *(uint8_t*)0x7fff001fed6c = t340;
    *(uint8_t*)0x7fff001fed6b = t341;
    *(uint8_t*)0x7fff001fed6a = t342;
    *(uint8_t*)0x7fff001fed69 = t343;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14082bdab: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdec399c1c0995823;

    // 0x14082bdae: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14082bdbe: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdec399c1c0995824;

    // 0x14082bdcf: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2855;

    // 0x14082be22: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2853;

    // 0x14082be3d: cmp r8, rax
    *(bytes<0>*)<sym> = 0xa5e97ebf3745fdf0;

    // 0x14082be45: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t344;
    *(uint8_t*)0x7fff001fed96 = t345;
    *(uint8_t*)0x7fff001fed95 = t346;
    *(uint8_t*)0x7fff001fed94 = t347;
    *(uint8_t*)0x7fff001fed93 = t348;
    *(uint8_t*)0x7fff001fed92 = t349;
    *(uint8_t*)0x7fff001fed91 = t350;
    *(uint64_t*)0x7fff001fed90 = v2972;

    // 0x14082be51: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t351;
    *(uint8_t*)0x7fff001fedce = t352;
    *(uint8_t*)0x7fff001fedcd = t353;
    *(uint8_t*)0x7fff001fedcc = t354;
    *(uint8_t*)0x7fff001fedcb = t355;
    *(uint8_t*)0x7fff001fedca = t356;
    *(uint8_t*)0x7fff001fedc9 = t357;
    *(uint64_t*)0x7fff001fedc8 = v2985;

    // 0x14082be5d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t358;
    *(uint8_t*)0x7fff001fed7e = t359;
    *(uint8_t*)0x7fff001fed7d = t360;
    *(uint8_t*)0x7fff001fed7c = t361;
    *(uint8_t*)0x7fff001fed7b = t362;
    *(uint8_t*)0x7fff001fed7a = t363;
    *(uint8_t*)0x7fff001fed79 = t364;
    *(uint64_t*)0x7fff001fed78 = v2998;

    // 0x14082be74: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t365;
    *(uint8_t*)0x7fff001fedee = t366;
    *(uint8_t*)0x7fff001feded = t367;
    *(uint8_t*)0x7fff001fedec = t368;
    *(uint8_t*)0x7fff001fedeb = t369;
    *(uint8_t*)0x7fff001fedea = t370;
    *(uint8_t*)0x7fff001fede9 = t371;
    *(uint64_t*)0x7fff001fede8 = v3013;

    // 0x14082be88: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t372;
    *(uint8_t*)0x7fff001fed8e = t373;
    *(uint8_t*)0x7fff001fed8d = t374;
    *(uint8_t*)0x7fff001fed8c = t375;
    *(uint8_t*)0x7fff001fed8b = t376;
    *(uint8_t*)0x7fff001fed8a = t377;
    *(uint8_t*)0x7fff001fed89 = t378;
    *(uint64_t*)0x7fff001fed88 = v3028;

    // 0x14082be97: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t379;
    *(uint8_t*)0x7fff001fed76 = t380;
    *(uint8_t*)0x7fff001fed75 = t381;
    *(uint8_t*)0x7fff001fed74 = t382;
    *(uint8_t*)0x7fff001fed73 = t383;
    *(uint8_t*)0x7fff001fed72 = t384;
    *(uint8_t*)0x7fff001fed71 = t385;
    *(uint64_t*)0x7fff001fed70 = v3041;

    // 0x14082bea6: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t386;
    *(uint8_t*)0x7fff001fed5e = t387;
    *(uint8_t*)0x7fff001fed5d = t388;
    *(uint8_t*)0x7fff001fed5c = t389;
    *(uint8_t*)0x7fff001fed5b = t390;
    *(uint8_t*)0x7fff001fed5a = t391;
    *(uint8_t*)0x7fff001fed59 = t392;
    *(uint64_t*)0x7fff001fed58 = v3054;

    // 0x14082beb1: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3067;

    // 0x14082bebc: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3080;

    // 0x14082becc: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3095;

    // 0x14082bef3: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xc1;
    *(uint8_t*)0x7fff001fedfe = 0xea;
    *(uint8_t*)0x7fff001fedfd = 0x4f;
    *(uint8_t*)0x7fff001fedfc = 0xad;
    *(uint8_t*)0x7fff001fedfb = 0x4e;
    *(uint8_t*)0x7fff001fedfa = 0x4;
    *(uint8_t*)0x7fff001fedf9 = 0xb8;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x14082bef7: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x436aaa109abcf1da;

    // 0x14082bf25: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3166;

    // 0x14082bfe2: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082bfe9: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xee8cb8;

    // 0x14082c02d: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082c038: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x12411ab;

    // 0x14082c089: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3026;

    // 0x14082c0df: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3769;

    // 0x14082c0ff: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14082c108: cmp rcx, rdx
    *(bytes<0>*)<sym> = v3857;

    // 0x14082c120: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x3;
    *(uint8_t*)0x7fff001feda6 = 0xf6;
    *(uint8_t*)0x7fff001feda5 = 0x48;
    *(uint8_t*)0x7fff001feda4 = 0x23;
    *(uint8_t*)0x7fff001feda3 = 0x56;
    *(uint8_t*)0x7fff001feda2 = 0xee;
    *(uint8_t*)0x7fff001feda1 = 0x8c;
    *(uint64_t*)0x7fff001feda0 = v3679;

    // 0x14082c12a: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x6d;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x6d;
    *(uint8_t*)0x7fff001fedb4 = 0x64;
    *(uint8_t*)0x7fff001fedb3 = 0x48;
    *(uint8_t*)0x7fff001fedb2 = 0x22;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v3970;

    // 0x14082c168: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4052;

    // 0x14082c293: cmp r14, rax
    *(bytes<0>*)<sym> = t393;

    // 0x14082c2c5: and esi, ebx
    *(bytes<0>*)<sym> = t394;

    // 0x14082c2c7: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t395;
    *(uint8_t*)0x7fff001fee06 = t396;
    *(uint8_t*)0x7fff001fee05 = t397;
    *(uint8_t*)0x7fff001fee04 = t398;
    *(uint8_t*)0x7fff001fee03 = t399;
    *(uint8_t*)0x7fff001fee02 = t400;
    *(uint8_t*)0x7fff001fee01 = t401;
    *(uint64_t*)0x7fff001fee00 = v4464;

    // 0x14082c358: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x14082c36d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4663;

    // 0x14082c3bb: cmp r13, rcx
    *(bytes<0>*)<sym> = t402;

    // 0x14082c3e6: movzx ecx, bl
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x14082c3e9: and edx, ecx
    *(bytes<0>*)<sym> = t405;

    // 0x14082c3eb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t406;
    *(uint8_t*)0x7fff001fee16 = t407;
    *(uint8_t*)0x7fff001fee15 = t408;
    *(uint8_t*)0x7fff001fee14 = t409;
    *(uint8_t*)0x7fff001fee13 = t410;
    *(uint8_t*)0x7fff001fee12 = t411;
    *(uint8_t*)0x7fff001fee11 = t412;
    *(uint64_t*)0x7fff001fee10 = v4820;

    // 0x14082c3f9: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t413;
    *(uint8_t*)0x7fff001fedbe = t414;
    *(uint8_t*)0x7fff001fedbd = t415;
    *(uint8_t*)0x7fff001fedbc = t416;
    *(uint8_t*)0x7fff001fedbb = t417;
    *(uint8_t*)0x7fff001fedba = t418;
    *(uint8_t*)0x7fff001fedb9 = t419;
    *(uint64_t*)0x7fff001fedb8 = v4849;

    // 0x14082c51b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5189;

    // 0x14082c55e: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff00f = 0x71;
    *(uint8_t*)0x7fff001ff00e = 0xc6;
    *(uint8_t*)0x7fff001ff00d = 0xb5;
    *(uint8_t*)0x7fff001ff00c = 0x87;
    *(uint8_t*)0x7fff001ff00b = 0x9f;
    *(uint8_t*)0x7fff001ff00a = 0x11;
    *(uint8_t*)0x7fff001ff009 = 0x1a;
    *(uint64_t*)0x7fff001ff008 = v5264;

    // 0x14082c562: and edx, r15d
    *(bytes<0>*)<sym> = t420;

    // 0x14082c568: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t421;
    *(uint8_t*)0x7fff001fee1e = t422;
    *(uint8_t*)0x7fff001fee1d = t423;
    *(uint8_t*)0x7fff001fee1c = t424;
    *(uint8_t*)0x7fff001fee1b = t425;
    *(uint8_t*)0x7fff001fee1a = t426;
    *(uint8_t*)0x7fff001fee19 = t427;
    *(uint64_t*)0x7fff001fee18 = v5278;

    // 0x14082c693: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5638;

    // 0x14082c74b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t428;
    *(uint8_t*)0x7fff001fee0e = t429;
    *(uint8_t*)0x7fff001fee0d = t430;
    *(uint8_t*)0x7fff001fee0c = t431;
    *(uint8_t*)0x7fff001fee0b = t432;
    *(uint8_t*)0x7fff001fee0a = t433;
    *(uint8_t*)0x7fff001fee09 = t434;
    *(uint64_t*)0x7fff001fee08 = v5881;

    // 0x14082c756: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t435;
    *(uint8_t*)0x7fff001fee06 = t436;
    *(uint8_t*)0x7fff001fee05 = t437;
    *(uint8_t*)0x7fff001fee04 = t438;
    *(uint8_t*)0x7fff001fee03 = t439;
    *(uint8_t*)0x7fff001fee02 = t440;
    *(uint8_t*)0x7fff001fee01 = t441;
    *(uint64_t*)0x7fff001fee00 = v5901;

    // 0x14082c7c2: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v5859;

    // 0x14082c7c6: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v6056;

    // 0x14082c7cb: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v5761;

    // 0x14082c7f2: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
    *(uint64_t*)0x7fff001feec8 = v6120;

    // 0x14082c82f: or r14d, edi
    *(bytes<0>*)<sym> = t470;

    // 0x14082c832: cmp rcx, r9
    *(bytes<0>*)<sym> = v6173;

    // 0x14082c835: adc r13d, edi
    *(bytes<0>*)<sym> = t471;

    // 0x14082c83b: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6173;

    // 0x14082c83e: sbb r13d, r14d
    *(bytes<0>*)<sym> = t472;

    // 0x14082c856: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t473;
    *(uint8_t*)0x7fff001fef2e = t474;
    *(uint8_t*)0x7fff001fef2d = t475;
    *(uint8_t*)0x7fff001fef2c = t476;
    *(uint8_t*)0x7fff001fef2b = t477;
    *(uint8_t*)0x7fff001fef2a = t478;
    *(uint8_t*)0x7fff001fef29 = t479;
    *(uint64_t*)0x7fff001fef28 = v6273;

    // 0x14082c895: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t480;
    *(uint8_t*)0x7fff001fef36 = t481;
    *(uint8_t*)0x7fff001fef35 = t482;
    *(uint8_t*)0x7fff001fef34 = t483;
    *(uint8_t*)0x7fff001fef33 = t484;
    *(uint8_t*)0x7fff001fef32 = t485;
    *(uint8_t*)0x7fff001fef31 = t486;
    *(uint64_t*)0x7fff001fef30 = v6360;

    // 0x14082c8b5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t487;
    *(uint8_t*)0x7fff001fefb6 = t488;
    *(uint8_t*)0x7fff001fefb5 = t489;
    *(uint8_t*)0x7fff001fefb4 = t490;
    *(uint8_t*)0x7fff001fefb3 = t491;
    *(uint8_t*)0x7fff001fefb2 = t492;
    *(uint8_t*)0x7fff001fefb1 = t493;
    *(uint64_t*)0x7fff001fefb0 = v6395;

    // 0x14082c8d7: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x8a;
    *(uint8_t*)0x7fff001fefde = 0xc0;
    *(uint8_t*)0x7fff001fefdd = 0x2c;
    *(uint8_t*)0x7fff001fefdc = 0x7b;
    *(uint8_t*)0x7fff001fefdb = 0xc1;
    *(uint8_t*)0x7fff001fefda = 0x47;
    *(uint8_t*)0x7fff001fefd9 = 0x1f;
    *(uint64_t*)0x7fff001fefd8 = v6425;

    // 0x14082c90d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t494;
    *(uint8_t*)0x7fff001fefe6 = t495;
    *(uint8_t*)0x7fff001fefe5 = t496;
    *(uint8_t*)0x7fff001fefe4 = t497;
    *(uint8_t*)0x7fff001fefe3 = t498;
    *(uint8_t*)0x7fff001fefe2 = t499;
    *(uint8_t*)0x7fff001fefe1 = t500;
    *(uint64_t*)0x7fff001fefe0 = v6480;

    // 0x14045b963: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x14045b968;

    // 0x14045b970: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x14045b974;

    // 0x71c6b5879f111a5d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t501;
    *(uint8_t*)0x71c6b5879f111a5d = t501;

    // 0x71c6b5879f111a5f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t502;
    *(uint8_t*)0x71c6b5879f111a5d = t502;

    // 0x71c6b5879f111a61: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t503;
    *(uint8_t*)0x71c6b5879f111a5d = t503;

    // 0x71c6b5879f111a63: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t504;
    *(uint8_t*)0x71c6b5879f111a5d = t504;

    // 0x71c6b5879f111a65: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t505;
    *(uint8_t*)0x71c6b5879f111a5d = t505;

    // 0x71c6b5879f111a67: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t506;
    *(uint8_t*)0x71c6b5879f111a5d = t506;

    // 0x71c6b5879f111a69: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t507;
    *(uint8_t*)0x71c6b5879f111a5d = t507;

    // 0x71c6b5879f111a6b: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t508;
    *(uint8_t*)0x71c6b5879f111a5d = t508;

    // 0x71c6b5879f111a6d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t509;
    *(uint8_t*)0x71c6b5879f111a5d = t509;

    // 0x71c6b5879f111a6f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t510;
    *(uint8_t*)0x71c6b5879f111a5d = t510;

    // 0x71c6b5879f111a71: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t511;
    *(uint8_t*)0x71c6b5879f111a5d = t511;

    // 0x71c6b5879f111a73: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t512;
    *(uint8_t*)0x71c6b5879f111a5d = t512;

    // 0x71c6b5879f111a75: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t513;
    *(uint8_t*)0x71c6b5879f111a5d = t513;

    // 0x71c6b5879f111a77: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t514;
    *(uint8_t*)0x71c6b5879f111a5d = t514;

    // 0x71c6b5879f111a79: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t515;
    *(uint8_t*)0x71c6b5879f111a5d = t515;

    // 0x71c6b5879f111a7b: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t516;
    *(uint8_t*)0x71c6b5879f111a5d = t516;

    // 0x71c6b5879f111a7d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t517;
    *(uint8_t*)0x71c6b5879f111a5d = t517;

    // 0x71c6b5879f111a7f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t518;
    *(uint8_t*)0x71c6b5879f111a5d = t518;

    // 0x71c6b5879f111a81: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t519;
    *(uint8_t*)0x71c6b5879f111a5d = t519;

    // 0x71c6b5879f111a83: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t520;
    *(uint8_t*)0x71c6b5879f111a5d = t520;

    // 0x71c6b5879f111a85: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t521;
    *(uint8_t*)0x71c6b5879f111a5d = t521;

    // 0x71c6b5879f111a87: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t522;
    *(uint8_t*)0x71c6b5879f111a5d = t522;

    // 0x71c6b5879f111a89: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t523;
    *(uint8_t*)0x71c6b5879f111a5d = t523;

    // 0x71c6b5879f111a8b: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t524;
    *(uint8_t*)0x71c6b5879f111a5d = t524;

    // 0x71c6b5879f111a8d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t525;
    *(uint8_t*)0x71c6b5879f111a5d = t525;

    // 0x71c6b5879f111a8f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t526;
    *(uint8_t*)0x71c6b5879f111a5d = t526;

    // 0x71c6b5879f111a91: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t527;
    *(uint8_t*)0x71c6b5879f111a5d = t527;

    // 0x71c6b5879f111a93: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t528;
    *(uint8_t*)0x71c6b5879f111a5d = t528;

    // 0x71c6b5879f111a95: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t529;
    *(uint8_t*)0x71c6b5879f111a5d = t529;

    // 0x71c6b5879f111a97: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t530;
    *(uint8_t*)0x71c6b5879f111a5d = t530;

    // 0x71c6b5879f111a99: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t531;
    *(uint8_t*)0x71c6b5879f111a5d = t531;

    // 0x71c6b5879f111a9b: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t532;
    *(uint8_t*)0x71c6b5879f111a5d = t532;

    // 0x71c6b5879f111a9d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t533;
    *(uint8_t*)0x71c6b5879f111a5d = t533;

    // 0x71c6b5879f111a9f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t534;
    *(uint8_t*)0x71c6b5879f111a5d = t534;

    // 0x71c6b5879f111aa1: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t535;
    *(uint8_t*)0x71c6b5879f111a5d = t535;

    // 0x71c6b5879f111aa3: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t536;
    *(uint8_t*)0x71c6b5879f111a5d = t536;

    // 0x71c6b5879f111aa5: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t537;
    *(uint8_t*)0x71c6b5879f111a5d = t537;

    // 0x71c6b5879f111aa7: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t538;
    *(uint8_t*)0x71c6b5879f111a5d = t538;

    // 0x71c6b5879f111aa9: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t539;
    *(uint8_t*)0x71c6b5879f111a5d = t539;

    // 0x71c6b5879f111aab: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t540;
    *(uint8_t*)0x71c6b5879f111a5d = t540;

    // 0x71c6b5879f111aad: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t541;
    *(uint8_t*)0x71c6b5879f111a5d = t541;

    // 0x71c6b5879f111aaf: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t542;
    *(uint8_t*)0x71c6b5879f111a5d = t542;

    // 0x71c6b5879f111ab1: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t543;
    *(uint8_t*)0x71c6b5879f111a5d = t543;
```
