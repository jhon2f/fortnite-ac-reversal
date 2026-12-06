# Devirtualized pseudocode — chain driver_1404305c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404305c3` |
| seed | `0x1878f2a48b01e1af` |
| insns_emulated | `3482` |
| expected_insns | `907` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13a2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 861 |
| raw mem_writes | 6106 |
| stmts after lifting | 2025 |
| constant-only writes before fold | 1060 |
| constant-only writes after fold  | 1060 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 539 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13a4
```

## CSE common sub-expressions

```
    t1 = (v3939 >> 0x20)
    t2 = (v3906 & v3964)
    t3 = (v3980 >> 0x21)
    t4 = zext<?>(v3997)
    t5 = (v3908 & v3964)
    t6 = (v4021 << 0x21)
    t7 = (v4029 | v4006)
    t8 = (v4036 - v3738)
    t9 = (v4054 - v3824)
   t10 = (v4081 + v3824)
   t11 = (v4085 + v3738)
   t12 = (v4103 ^ v4101)
   t13 = (v4105 * v4101)
   t14 = (v4116 >> 0x3c)
   t15 = (v4125 >> 0x20)
   t16 = (v4127 >> (zext<64>(extract<7:0>(v4118)) & 0x3f))
   t17 = (v4143 ^ v4141)
   t18 = (v4145 * v4141)
   t19 = (v4156 >> 0x3c)
   t20 = (v4165 >> 0x20)
   t21 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t22 = (v4134 ^ v4112)
   t23 = (v4181 * v4101)
   t24 = (v4174 ^ v4152)
   t25 = (v4192 * v4141)
   t26 = (v4205 ^ v4203)
   t27 = (v4207 * v4203)
   t28 = (v4218 >> 0x3c)
   t29 = (v4227 >> 0x20)
   t30 = (v4229 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t31 = (v4236 ^ v4214)
   t32 = (v4243 * v4203)
   t33 = (v4250 ^ v4188)
   t34 = (v4263 ^ v4261)
   t35 = (v4276 * v4261)
   t36 = (v4287 >> 0x3c)
   t37 = (v4296 >> 0x20)
   t38 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t39 = (v4312 ^ v4254)
   t40 = (v4305 ^ v4283)
   t41 = (v4321 * v4261)
   t42 = (v4328 ^ v4188)
   t43 = (v4339 ^ v4332)
   t44 = (v4199 ^ v4188)
   t45 = (v4366 + v4348)
   t46 = (v4341 | v4314)
   t47 = concat(0x0, ((v4388 == 1) ? 0x1 : 0x0))
   t48 = (v4394 ^ v4392)
   t49 = (v4396 * v4392)
   t50 = (v4407 >> 0x3c)
   t51 = (v4416 >> 0x20)
   t52 = (v4418 >> (zext<64>(extract<7:0>(v4409)) & 0x3f))
   t53 = (v4425 ^ v4403)
   t54 = (v4432 * v4392)
   t55 = (v4439 ^ v4188)
   t56 = concat(0x0, ((v4458 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4464)
   t58 = (v4368 * v4472)
   t59 = (v4761 - v4744)
   t60 = (v4784 + v4744)
   t61 = (v5017 - v5024)
   t62 = (v5040 + v5032)
   t63 = (v5377 - v5054)
   t64 = (v5531 - v5054)
   t65 = (v5533 - v5400)
   t66 = (v5553 ^ v5549)
   t67 = (v5555 * v5549)
   t68 = (v5566 >> 0x3c)
   t69 = (v5575 >> 0x20)
   t70 = (v5577 >> (zext<64>(extract<7:0>(v5568)) & 0x3f))
   t71 = (v5591 + v5541)
   t72 = (v5584 ^ v5562)
   t73 = (v5601 * v5549)
   t74 = (v5614 ^ v5612)
   t75 = (v5616 * v5612)
   t76 = (v5627 >> 0x3c)
   t77 = (v5636 >> 0x20)
   t78 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
   t79 = (v5645 ^ v5623)
   t80 = (v5652 * v5612)
   t81 = (v5659 ^ v5608)
   t82 = (v5672 ^ v5670)
   t83 = (v5674 * v5670)
   t84 = (v5685 >> 0x3c)
   t85 = (v5694 >> 0x20)
   t86 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t87 = (v5710 ^ v5663)
   t88 = (v5703 ^ v5681)
   t89 = (v5719 * v5670)
   t90 = (v5726 ^ v5608)
   t91 = (v5737 ^ v5730)
   t92 = (v5772 + v5054)
   t93 = (v5782 - v5774)
   t94 = (v5739 | v5712)
   t95 = concat(0x0, ((v5814 == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, (((v5814 == 1) ? 0x1 : 0x0) & 0x1))
   t97 = (v5827 ^ v5825)
   t98 = (v5829 * v5825)
   t99 = (v5840 >> 0x3c)
  t100 = (v5849 >> 0x20)
  t101 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
  t102 = (v5858 ^ v5836)
  t103 = (v5865 * v5825)
  t104 = (v5872 ^ v5608)
  t105 = concat(0x0, ((v5898 == 1) ? 0x1 : 0x0))
  t106 = (v5551 ^ v5904)
  t107 = (v5906 * v5904)
  t108 = (v5917 >> 0x3c)
  t109 = (v5926 >> 0x20)
  t110 = (v5928 >> (zext<64>(extract<7:0>(v5919)) & 0x3f))
  t111 = zext<?>(v5943)
  t112 = zext<?>(v5946)
  t113 = (v5935 ^ v5913)
  t114 = (v5954 * v5904)
  t115 = (v5961 ^ v5608)
  t116 = (v5972 - v5054)
  t117 = (v5974 - v5400)
  t118 = (v5990 - v5805)
  t119 = (v6006 + v5998)
  t120 = (v5774 + v4804)
  t121 = (v6016 + v5805)
  t122 = (v6032 + v6024)
  t123 = (v6008 * v5947)
  t124 = (v6034 + v6042)
  t125 = (v6138 | v4465)
  t126 = (v6140 * v6080)
  t127 = -(v6147)
  t128 = (v6167 + v6147)
  t129 = (v6080 - v6171)
  t130 = (v5947 | v5792)
  t131 = -(v6218)
  t132 = (v6220 * v6211)
  t133 = (v6228 + v6195)
  t134 = (v6260 - v6262)
  t135 = concat(extract<63:8>(v6203), 0x0)
  t136 = (v6312 - v6316)
  t137 = (v6318 * v6211)
  t138 = (v6326 + v6316)
  t139 = -(v6340)
  t140 = (v6342 * v6211)
  t141 = (v6350 + v6340)
  t142 = zext<?>(v6379)
  t143 = zext<?>(v6387)
  t144 = (v6440 * v6422)
  t145 = (v6442 + v6314)
  t146 = zext<?>(v6467)
  t147 = zext<?>(v6470)
  t148 = zext<?>(v6478)
  t149 = (v6502 >> 0x1d)
  t150 = zext<?>(v6511)
  t151 = zext<?>(v6514)
  t152 = zext<?>(v6522)
  t153 = zext<?>(v6525)
  t154 = concat(0x0, (((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6577)
  t156 = zext<?>(v6593)
  t157 = zext<?>(v6602)
  t158 = (v6594 << 0x1d)
  t159 = (v6377 >> 0x3a)
  t160 = concat(0x0, extract<7:0>(v6631))
  t161 = concat(extract<63:8>(v6515), 0x0)
  t162 = concat(extract<63:8>(v6724), (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6761)
  t164 = zext<?>(v6770)
  t165 = concat(extract<63:8>(v6771), ((v6784 == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, ((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)))
  t167 = concat(0x0, (((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)))
  t168 = concat(0x0, ((((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6631)))
  t169 = concat(0x0, (extract<7:0>(v6631) - ((((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6631))))
  t170 = (v6834 & v6617)
  t171 = zext<?>(v6844)
  t172 = (v6845 << 0x3a)
  t173 = (v6836 | v6847)
  t174 = (v6861 - v6854)
  t175 = (v6863 * v6871)
  t176 = (v6873 + v6854)
  t177 = (v6896 * v6898)
  t178 = (v6904 + v6900)
  t179 = (v6900 - v6916)
  t180 = (v6928 + v6920)
  t181 = (v6950 + v6942)
  t182 = (v7006 - v6994)
  t183 = (v7008 * v7016)
  t184 = (v7045 * v6871)
  t185 = (v7085 * v7096)
  t186 = (v7127 - v7129)
  t187 = (v7139 + v7129)
  t188 = (v7151 - v7143)
  t189 = (v7161 + v7153)
  t190 = (v5965 - v7143)
  t191 = (v7191 + v7183)
  t192 = (v7143 + v4804)
  t193 = (v7217 + v7209)
  t194 = (v7193 * v7227)
  t195 = (v7219 + v7229)
  t196 = (v7252 * v6898)
  t197 = (v6942 - v6962)
  t198 = (v7266 + v7258)
  t199 = (v7288 + v7280)
  t200 = (v7280 - v7298)
  t201 = (v7310 + v7302)
  t202 = (v7312 * v7227)
  t203 = (v7254 + v2792)
  t204 = (v7324 + v6916)
  t205 = (v7340 + v6962)
  t206 = (v7356 + v7298)
  t207 = (v7364 + v7320)
  t208 = (v7380 + v7372)
  t209 = (v7382 + v6057)
  t210 = extract<63:56>(v2048)
  t211 = extract<55:48>(v2048)
  t212 = extract<47:40>(v2048)
  t213 = extract<39:32>(v2048)
  t214 = extract<31:24>(v2048)
  t215 = extract<23:16>(v2048)
  t216 = extract<15:8>(v2048)
  t217 = extract<63:56>(v2050)
  t218 = extract<55:48>(v2050)
  t219 = extract<47:40>(v2050)
  t220 = extract<39:32>(v2050)
  t221 = extract<31:24>(v2050)
  t222 = extract<23:16>(v2050)
  t223 = extract<15:8>(v2050)
  t224 = extract<63:56>(v2054)
  t225 = extract<55:48>(v2054)
  t226 = extract<47:40>(v2054)
  t227 = extract<39:32>(v2054)
  t228 = extract<31:24>(v2054)
  t229 = extract<23:16>(v2054)
  t230 = extract<15:8>(v2054)
  t231 = extract<63:56>(v2058)
  t232 = extract<55:48>(v2058)
  t233 = extract<47:40>(v2058)
  t234 = extract<39:32>(v2058)
  t235 = extract<31:24>(v2058)
  t236 = extract<23:16>(v2058)
  t237 = extract<15:8>(v2058)
  t238 = extract<63:56>(v2056)
  t239 = extract<55:48>(v2056)
  t240 = extract<47:40>(v2056)
  t241 = extract<39:32>(v2056)
  t242 = extract<31:24>(v2056)
  t243 = extract<23:16>(v2056)
  t244 = extract<15:8>(v2056)
  t245 = extract<63:56>(v2051)
  t246 = extract<55:48>(v2051)
  t247 = extract<47:40>(v2051)
  t248 = extract<39:32>(v2051)
  t249 = extract<31:24>(v2051)
  t250 = extract<23:16>(v2051)
  t251 = extract<15:8>(v2051)
  t252 = extract<63:56>(v2053)
  t253 = extract<55:48>(v2053)
  t254 = extract<47:40>(v2053)
  t255 = extract<39:32>(v2053)
  t256 = extract<31:24>(v2053)
  t257 = extract<23:16>(v2053)
  t258 = extract<15:8>(v2053)
  t259 = extract<63:56>(v2055)
  t260 = extract<55:48>(v2055)
  t261 = extract<47:40>(v2055)
  t262 = extract<39:32>(v2055)
  t263 = extract<31:24>(v2055)
  t264 = extract<23:16>(v2055)
  t265 = extract<15:8>(v2055)
  t266 = extract<63:56>(v2057)
  t267 = extract<55:48>(v2057)
  t268 = extract<47:40>(v2057)
  t269 = extract<39:32>(v2057)
  t270 = extract<31:24>(v2057)
  t271 = extract<23:16>(v2057)
  t272 = extract<15:8>(v2057)
  t273 = extract<63:56>(v2403)
  t274 = extract<55:48>(v2403)
  t275 = extract<47:40>(v2403)
  t276 = extract<39:32>(v2403)
  t277 = extract<31:24>(v2403)
  t278 = extract<23:16>(v2403)
  t279 = extract<15:8>(v2403)
  t280 = extract<63:56>(v2059)
  t281 = extract<55:48>(v2059)
  t282 = extract<47:40>(v2059)
  t283 = extract<39:32>(v2059)
  t284 = extract<31:24>(v2059)
  t285 = extract<23:16>(v2059)
  t286 = extract<15:8>(v2059)
  t287 = extract<63:56>(v2049)
  t288 = extract<55:48>(v2049)
  t289 = extract<47:40>(v2049)
  t290 = extract<39:32>(v2049)
  t291 = extract<31:24>(v2049)
  t292 = extract<23:16>(v2049)
  t293 = extract<15:8>(v2049)
  t294 = (extract<31:0>(v3982) + zext<?>(v3991))
  t295 = extract<63:56>(v4054)
  t296 = extract<55:48>(v4054)
  t297 = extract<47:40>(v4054)
  t298 = extract<39:32>(v4054)
  t299 = extract<31:24>(v4054)
  t300 = extract<23:16>(v4054)
  t301 = extract<15:8>(v4054)
  t302 = extract<63:56>(v3904)
  t303 = extract<55:48>(v3904)
  t304 = extract<47:40>(v3904)
  t305 = extract<39:32>(v3904)
  t306 = extract<31:24>(v3904)
  t307 = extract<23:16>(v3904)
  t308 = extract<15:8>(v3904)
  t309 = extract<63:56>(v4348)
  t310 = extract<55:48>(v4348)
  t311 = extract<47:40>(v4348)
  t312 = extract<39:32>(v4348)
  t313 = extract<31:24>(v4348)
  t314 = extract<23:16>(v4348)
  t315 = extract<15:8>(v4348)
  t316 = (v4443 - v4450)
  t317 = (extract<31:0>(v4462) & extract<31:0>(v4390))
  t318 = extract<63:56>(v4465)
  t319 = extract<55:48>(v4465)
  t320 = extract<47:40>(v4465)
  t321 = extract<39:32>(v4465)
  t322 = extract<31:24>(v4464)
  t323 = extract<23:16>(v4464)
  t324 = extract<15:8>(v4464)
  t325 = extract<63:56>(v4817)
  t326 = extract<55:48>(v4817)
  t327 = extract<47:40>(v4817)
  t328 = extract<39:32>(v4817)
  t329 = extract<31:24>(v4817)
  t330 = extract<23:16>(v4817)
  t331 = extract<15:8>(v4817)
  t332 = extract<63:56>(v4830)
  t333 = extract<55:48>(v4830)
  t334 = extract<47:40>(v4830)
  t335 = extract<39:32>(v4830)
  t336 = extract<31:24>(v4830)
  t337 = extract<23:16>(v4830)
  t338 = extract<15:8>(v4830)
  t339 = extract<63:56>(v4843)
  t340 = extract<55:48>(v4843)
  t341 = extract<47:40>(v4843)
  t342 = extract<39:32>(v4843)
  t343 = extract<31:24>(v4843)
  t344 = extract<23:16>(v4843)
  t345 = extract<15:8>(v4843)
  t346 = extract<63:56>(v4856)
  t347 = extract<55:48>(v4856)
  t348 = extract<47:40>(v4856)
  t349 = extract<39:32>(v4856)
  t350 = extract<31:24>(v4856)
  t351 = extract<23:16>(v4856)
  t352 = extract<15:8>(v4856)
  t353 = extract<63:56>(v4869)
  t354 = extract<55:48>(v4869)
  t355 = extract<47:40>(v4869)
  t356 = extract<39:32>(v4869)
  t357 = extract<31:24>(v4869)
  t358 = extract<23:16>(v4869)
  t359 = extract<15:8>(v4869)
  t360 = extract<63:56>(v4882)
  t361 = extract<55:48>(v4882)
  t362 = extract<47:40>(v4882)
  t363 = extract<39:32>(v4882)
  t364 = extract<31:24>(v4882)
  t365 = extract<23:16>(v4882)
  t366 = extract<15:8>(v4882)
  t367 = extract<63:56>(v4093)
  t368 = extract<55:48>(v4093)
  t369 = extract<47:40>(v4093)
  t370 = extract<39:32>(v4093)
  t371 = extract<31:24>(v4093)
  t372 = extract<23:16>(v4093)
  t373 = extract<15:8>(v4093)
  t374 = (v5876 - v5883)
  t375 = (((v5814 == 1) ? 0x1 : 0x0) & 0x1)
  t376 = zext<?>(v5942)
  t377 = (extract<31:0>(v5902) & v5943)
  t378 = extract<63:56>(v5947)
  t379 = extract<55:48>(v5947)
  t380 = extract<47:40>(v5947)
  t381 = extract<39:32>(v5947)
  t382 = extract<31:24>(v5946)
  t383 = extract<23:16>(v5946)
  t384 = extract<15:8>(v5946)
  t385 = extract<63:56>(v6057)
  t386 = extract<55:48>(v6057)
  t387 = extract<47:40>(v6057)
  t388 = extract<39:32>(v6057)
  t389 = extract<31:24>(v6057)
  t390 = extract<23:16>(v6057)
  t391 = extract<15:8>(v6057)
  t392 = extract<63:56>(v6232)
  t393 = extract<55:48>(v6232)
  t394 = extract<47:40>(v6232)
  t395 = extract<39:32>(v6232)
  t396 = extract<31:24>(v6232)
  t397 = extract<23:16>(v6232)
  t398 = extract<15:8>(v6232)
  t399 = extract<63:56>(v6211)
  t400 = extract<55:48>(v6211)
  t401 = extract<47:40>(v6211)
  t402 = extract<39:32>(v6211)
  t403 = extract<31:24>(v6211)
  t404 = extract<23:16>(v6211)
  t405 = extract<15:8>(v6211)
  t406 = extract<31:0>(v6377)
  t407 = extract<63:56>(v6422)
  t408 = extract<55:48>(v6422)
  t409 = extract<47:40>(v6422)
  t410 = extract<39:32>(v6422)
  t411 = extract<31:24>(v6422)
  t412 = extract<23:16>(v6422)
  t413 = extract<15:8>(v6422)
  t414 = extract<63:56>(v6446)
  t415 = extract<55:48>(v6446)
  t416 = extract<47:40>(v6446)
  t417 = extract<39:32>(v6446)
  t418 = extract<31:24>(v6446)
  t419 = extract<23:16>(v6446)
  t420 = extract<15:8>(v6446)
  t421 = (v6467 & 0x1fffffff)
  t422 = (v6387 & 0x1fffffff)
  t423 = extract<31:0>(v6504)
  t424 = (v6511 & 0x1fffffff)
  t425 = -(v6478)
  t426 = (v6522 & 0x1fffffff)
  t427 = -(extract<31:0>(v6565))
  t428 = (0x1fffffff & v6593)
  t429 = (v6602 - v6577)
  t430 = extract<63:56>(v6698)
  t431 = extract<55:48>(v6698)
  t432 = extract<47:40>(v6698)
  t433 = extract<39:32>(v6698)
  t434 = extract<31:24>(v6698)
  t435 = extract<23:16>(v6698)
  t436 = extract<15:8>(v6698)
  t437 = extract<63:56>(v6711)
  t438 = extract<55:48>(v6711)
  t439 = extract<47:40>(v6711)
  t440 = extract<39:32>(v6711)
  t441 = extract<31:24>(v6711)
  t442 = extract<23:16>(v6711)
  t443 = extract<15:8>(v6711)
  t444 = extract<63:56>(v6724)
  t445 = extract<55:48>(v6724)
  t446 = extract<47:40>(v6724)
  t447 = extract<39:32>(v6724)
  t448 = extract<31:24>(v6724)
  t449 = extract<23:16>(v6724)
  t450 = extract<15:8>(v6724)
  t451 = extract<63:56>(v6330)
  t452 = extract<55:48>(v6330)
  t453 = extract<47:40>(v6330)
  t454 = extract<39:32>(v6330)
  t455 = extract<31:24>(v6330)
  t456 = extract<23:16>(v6330)
  t457 = extract<15:8>(v6330)
  t458 = extract<63:56>(v6365)
  t459 = extract<55:48>(v6365)
  t460 = extract<47:40>(v6365)
  t461 = extract<39:32>(v6365)
  t462 = extract<31:24>(v6365)
  t463 = extract<23:16>(v6365)
  t464 = extract<15:8>(v6365)
  t465 = (v6525 + extract<31:0>(v6565))
  t466 = -(v6761)
  t467 = (v6770 & 0x1fffffff)
  t468 = (extract<7:0>(v6631) - ((((((~(v6559) & ~(v6563)) == 1) ? 0x1 : 0x0) & ((v6784 == 1) ? 0x1 : 0x0)) | (((~(v6690) & ~(v6694)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v6631)))
  t469 = zext<?>(v6843)
  t470 = extract<63:56>(v6877)
  t471 = extract<55:48>(v6877)
  t472 = extract<47:40>(v6877)
  t473 = extract<39:32>(v6877)
  t474 = extract<31:24>(v6877)
  t475 = extract<23:16>(v6877)
  t476 = extract<15:8>(v6877)
  t477 = extract<63:56>(v7022)
  t478 = extract<55:48>(v7022)
  t479 = extract<47:40>(v7022)
  t480 = extract<39:32>(v7022)
  t481 = extract<31:24>(v7022)
  t482 = extract<23:16>(v7022)
  t483 = extract<15:8>(v7022)
  t484 = extract<63:56>(v7057)
  t485 = extract<55:48>(v7057)
  t486 = extract<47:40>(v7057)
  t487 = extract<39:32>(v7057)
  t488 = extract<31:24>(v7057)
  t489 = extract<23:16>(v7057)
  t490 = extract<15:8>(v7057)
  t491 = extract<63:56>(v7108)
  t492 = extract<55:48>(v7108)
  t493 = extract<47:40>(v7108)
  t494 = extract<39:32>(v7108)
  t495 = extract<31:24>(v7108)
  t496 = extract<23:16>(v7108)
  t497 = extract<15:8>(v7108)
  t498 = extract<63:56>(v7233)
  t499 = extract<55:48>(v7233)
  t500 = extract<47:40>(v7233)
  t501 = extract<39:32>(v7233)
  t502 = extract<31:24>(v7233)
  t503 = extract<23:16>(v7233)
  t504 = extract<15:8>(v7233)
  t505 = extract<7:0>(v7458)
  t506 = (0x2 * extract<7:0>(v7458))
  t507 = (0x3 * extract<7:0>(v7458))
  t508 = (0x4 * extract<7:0>(v7458))
  t509 = (0x5 * extract<7:0>(v7458))
  t510 = (0x6 * extract<7:0>(v7458))
  t511 = (0x7 * extract<7:0>(v7458))
  t512 = (0x8 * extract<7:0>(v7458))
  t513 = (0x9 * extract<7:0>(v7458))
  t514 = (0xa * extract<7:0>(v7458))
  t515 = (0xb * extract<7:0>(v7458))
  t516 = (0xc * extract<7:0>(v7458))
  t517 = (0xd * extract<7:0>(v7458))
  t518 = (0xe * extract<7:0>(v7458))
  t519 = (0xf * extract<7:0>(v7458))
  t520 = (0x10 * extract<7:0>(v7458))
  t521 = (0x11 * extract<7:0>(v7458))
  t522 = (0x12 * extract<7:0>(v7458))
  t523 = (0x13 * extract<7:0>(v7458))
  t524 = (0x14 * extract<7:0>(v7458))
  t525 = (0x15 * extract<7:0>(v7458))
  t526 = (0x16 * extract<7:0>(v7458))
  t527 = (0x17 * extract<7:0>(v7458))
  t528 = (0x18 * extract<7:0>(v7458))
  t529 = (0x19 * extract<7:0>(v7458))
  t530 = (0x1a * extract<7:0>(v7458))
  t531 = (0x1b * extract<7:0>(v7458))
  t532 = (0x1c * extract<7:0>(v7458))
  t533 = (0x1d * extract<7:0>(v7458))
  t534 = (0x1e * extract<7:0>(v7458))
  t535 = (0x1f * extract<7:0>(v7458))
  t536 = (0x20 * extract<7:0>(v7458))
  t537 = (0x21 * extract<7:0>(v7458))
  t538 = (0x22 * extract<7:0>(v7458))
  t539 = (0x23 * extract<7:0>(v7458))
  t540 = (0x24 * extract<7:0>(v7458))
  t541 = (0x25 * extract<7:0>(v7458))
  t542 = (0x26 * extract<7:0>(v7458))
  t543 = (0x27 * extract<7:0>(v7458))
  t544 = (0x28 * extract<7:0>(v7458))
  t545 = (0x29 * extract<7:0>(v7458))
  t546 = (0x2a * extract<7:0>(v7458))
  t547 = (0x2b * extract<7:0>(v7458))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140109058: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141486d39: mov rbp, rsp
    rbp = v2770;

    // 0x141486d43: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141486d4b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141486d67: mov rcx, rax
    rcx = v2805;

    // 0x141486d74: mov rdx, rcx
    rdx = v2809;

    // 0x141486daf: mov r11, r10
    r11 = v2884;

    // 0x141486dc8: mov r10, r8
    r10 = v2865;

    // 0x141486dce: imul rsi, rdx
    rsi = v2840;

    // 0x141486df9: imul rsi, rdx
    rsi = v2965;

    // 0x141486e27: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141486e32: mov rdi, rax
    rdi = v3034;

    // 0x141486e45: imul r15, rsi
    r15 = v3054;

    // 0x141486e71: imul rdi, r11
    rdi = v3104;

    // 0x141486e9f: imul r8, r10
    r8 = v3154;

    // 0x141486ec3: imul r8, rsi
    r8 = v3220;

    // 0x141486ee7: imul rdx, r11
    rdx = v3259;

    // 0x141486ef8: mov rbx, r9
    rbx = v2794;

    // 0x141486f18: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141486f20: imul rdi, r10
    rdi = v3311;

    // 0x141486f30: mov r11, rsi
    r11 = v3335;

    // 0x141486f36: mov r14, rsi
    r14 = v3335;

    // 0x141486f47: mov r9, r8
    r9 = v3387;

    // 0x141486f55: add r9, rdi
    r9 = v3400;

    // 0x141486f5f: mov rax, r10
    rax = v3412;

    // 0x141486f66: add rax, r9
    rax = v3404;

    // 0x141486f87: mov r12, rax
    r12 = v3425;

    // 0x141486f8d: add rax, rdx
    rax = v3449;

    // 0x141486f90: add r12, r12
    r12 = v3464;

    // 0x141486f93: mov rdx, rax
    rdx = v3471;

    // 0x141486f96: sub rdx, r12
    rdx = v3487;

    // 0x141486fa3: mov r13, rax
    r13 = v3471;

    // 0x141486fd6: mov r11, rsi
    r11 = v3335;

    // 0x141486fea: mov r10, rcx
    r10 = v3442;

    // 0x141487034: mov r11, r10
    r11 = v3731;

    // 0x14148705b: mov r9, qword ptr [rbp - 0x60]
    r9 = v2673;

    // 0x141487063: mov rax, r14
    rax = v3777;

    // 0x14148706e: mov rdi, rsi
    rdi = v3335;

    // 0x141487080: add rdi, rax
    rdi = v3788;

    // 0x141487083: imul rcx, qword ptr [rbp - 8]
    rcx = v3767;

    // 0x141487092: mov rdx, r14
    rdx = v3777;

    // 0x14148709e: mov r8, rdi
    r8 = v3816;

    // 0x1414870a9: add rdi, rax
    rdi = v3846;

    // 0x1414870af: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x1414870bc: add r9, r9
    r9 = v3887;

    // 0x1414870bf: lea rax, [rdi + rdx]
    rax = v3883;

    // 0x1414870c3: mov r13, rdx
    r13 = v3883;

    // 0x1414870c6: mov rdx, rax
    rdx = v3902;

    // 0x1414870c9: sub rax, r9
    rax = v3902;

    // 0x1414870d0: mov r12, rdi
    r12 = v3867;

    // 0x1414870da: mov r8, r13
    r8 = v3904;

    // 0x1414870dd: shr r8, 0x20
    r8 = t1;

    // 0x1414870e1: mov r9, rdi
    r9 = v3867;

    // 0x1414870f8: and rdx, r8
    rdx = t2;

    // 0x1414870fb: mov r10, r13
    r10 = v3904;

    // 0x1414870fe: shr r10, 0x21
    r10 = t3;

    // 0x141487105: adc r12d, r10d
    r12 = t4;

    // 0x141487108: and rax, r8
    rax = t5;

    // 0x14148710e: sbb r12d, edi
    r12 = t4;

    // 0x141487111: shl r12, 0x21
    r12 = t6;

    // 0x141487115: or r12, rax
    r12 = t7;

    // 0x14148711f: sub r12, r11
    r12 = t8;

    // 0x141487129: sub r12, rcx
    r12 = t9;

    // 0x14148712c: imul r12, qword ptr [rbp - 0x10]
    r12 = v4073;

    // 0x141487131: add r12, rcx
    r12 = t10;

    // 0x141487134: add r12, r11
    r12 = t11;

    // 0x141487141: mov rdi, r13
    rdi = v3904;

    // 0x141487144: xor rdi, rax
    rdi = t12;

    // 0x141487147: imul rdi, rax
    rdi = t13;

    // 0x14148714b: mov rcx, rdi
    rcx = v4112;

    // 0x14148714e: shr rcx, 0x3c
    rcx = t14;

    // 0x141487152: mov rdx, rdi
    rdx = v4112;

    // 0x141487155: shr rdx, 0x20
    rdx = t15;

    // 0x141487159: shr rdx, cl
    rdx = t16;

    // 0x141487166: mov r9, r13
    r9 = v3904;

    // 0x141487169: xor r9, r8
    r9 = t17;

    // 0x14148716c: imul r9, r8
    r9 = t18;

    // 0x141487170: mov rcx, r9
    rcx = v4152;

    // 0x141487173: shr rcx, 0x3c
    rcx = t19;

    // 0x141487177: mov rsi, r9
    rsi = v4152;

    // 0x14148717a: shr rsi, 0x20
    rsi = t20;

    // 0x14148717e: shr rsi, cl
    rsi = t21;

    // 0x141487181: xor rdx, rdi
    rdx = t22;

    // 0x141487184: imul rdx, rax
    rdx = t23;

    // 0x141487188: xor rsi, r9
    rsi = t24;

    // 0x14148718b: imul rsi, r8
    rsi = t25;

    // 0x141487199: mov r8, r13
    r8 = v3904;

    // 0x14148719c: xor r8, rdi
    r8 = t26;

    // 0x14148719f: imul r8, rdi
    r8 = t27;

    // 0x1414871a3: mov rcx, r8
    rcx = v4214;

    // 0x1414871a6: shr rcx, 0x3c
    rcx = t28;

    // 0x1414871aa: mov rax, r8
    rax = v4214;

    // 0x1414871ad: shr rax, 0x20
    rax = t29;

    // 0x1414871b1: shr rax, cl
    rax = t30;

    // 0x1414871b4: xor rax, r8
    rax = t31;

    // 0x1414871b7: imul rax, rdi
    rax = t32;

    // 0x1414871bb: xor rax, rdx
    rax = t33;

    // 0x1414871c8: mov r8, r13
    r8 = v3904;

    // 0x1414871d2: xor r8, rdi
    r8 = t34;

    // 0x1414871d5: imul r8, rdi
    r8 = t35;

    // 0x1414871d9: mov rcx, r8
    rcx = v4283;

    // 0x1414871dc: shr rcx, 0x3c
    rcx = t36;

    // 0x1414871e0: mov r9, r8
    r9 = v4283;

    // 0x1414871e3: shr r9, 0x20
    r9 = t37;

    // 0x1414871e7: shr r9, cl
    r9 = t38;

    // 0x1414871f4: xor rcx, rax
    rcx = t39;

    // 0x1414871f7: xor r9, r8
    r9 = t40;

    // 0x1414871fa: imul r9, rdi
    r9 = t41;

    // 0x1414871fe: xor r9, rdx
    r9 = t42;

    // 0x14148720b: xor r8, r9
    r8 = t43;

    // 0x14148720e: xor rsi, rdx
    rsi = t44;

    // 0x141487222: add rbx, rsi
    rbx = t45;

    // 0x141487227: or r8, rcx
    r8 = t46;

    // 0x14148722a: sete dil
    rdi = t47;

    // 0x141487238: mov r9, r13
    r9 = v3904;

    // 0x14148723b: xor r9, r8
    r9 = t48;

    // 0x14148723e: imul r9, r8
    r9 = t49;

    // 0x141487242: mov rcx, r9
    rcx = v4403;

    // 0x141487245: shr rcx, 0x3c
    rcx = t50;

    // 0x141487249: mov r10, r9
    r10 = v4403;

    // 0x14148724c: shr r10, 0x20
    r10 = t51;

    // 0x141487250: shr r10, cl
    r10 = t52;

    // 0x141487253: xor r10, r9
    r10 = t53;

    // 0x141487256: imul r10, r8
    r10 = t54;

    // 0x14148725a: xor r10, rdx
    r10 = t55;

    // 0x14148726f: sete cl
    rcx = t56;

    // 0x141487272: and ecx, edi
    rcx = t57;

    // 0x141487274: mov rsi, rcx
    rsi = v4465;

    // 0x141487285: mov r9, r14
    r9 = v3777;

    // 0x14148728f: mov rcx, r9
    rcx = v4496;

    // 0x141487296: mov r8, r9
    r8 = v4496;

    // 0x1414872aa: mov r11, r14
    r11 = v3777;

    // 0x1414872b4: mov rcx, r11
    rcx = v4536;

    // 0x1414872bb: mov rdx, r11
    rdx = v4536;

    // 0x1414872ed: mov r9, r14
    r9 = v3777;

    // 0x1414872f7: mov rcx, r9
    rcx = v4614;

    // 0x1414872fe: mov r10, r9
    r10 = v4614;

    // 0x141487329: mov r10, r14
    r10 = v3777;

    // 0x141487333: mov rcx, r10
    rcx = v4681;

    // 0x14148733a: mov r11, r10
    r11 = v4681;

    // 0x14148735e: imul rbx, rsi
    rbx = t58;

    // 0x141487362: mov rax, qword ptr [rbp - 0x38]
    rax = v3030;

    // 0x141487369: mov r11, qword ptr [rbp - 0x18]
    r11 = v2794;

    // 0x14148737a: sub rdi, rbx
    rdi = t59;

    // 0x141487385: imul rdi, rsi
    rdi = v4763;

    // 0x14148738f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2673;

    // 0x141487393: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x14148739a: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x1414873a2: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x1414873aa: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1414873b8: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x1414873c6: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x1414873d1: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x1414873e9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2927;

    // 0x141487402: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2985;

    // 0x14148741f: mov r9, r14
    r9 = v3777;

    // 0x141487429: mov rcx, r9
    rcx = v4942;

    // 0x141487430: mov r10, r9
    r10 = v4942;

    // 0x14148744c: mov rcx, r13
    rcx = v4929;

    // 0x14148745f: add rdi, rbx
    rdi = t60;

    // 0x141487462: sub r10, rdi
    r10 = t61;

    // 0x14148746f: add rbx, r10
    rbx = t62;

    // 0x141487476: add rbx, rdi
    rbx = v5024;

    // 0x141487483: mov rsi, r14
    rsi = v3777;

    // 0x14148748d: mov rcx, rsi
    rcx = v5073;

    // 0x141487494: mov rax, rsi
    rax = v5073;

    // 0x14148749b: shr rax, cl
    rax = v5088;

    // 0x1414874ab: mov r8, r14
    r8 = v3777;

    // 0x1414874b5: mov rcx, r8
    rcx = v5120;

    // 0x1414874bc: mov rsi, r8
    rsi = v5120;

    // 0x1414874de: mov rdi, r14
    rdi = v3777;

    // 0x1414874e8: mov rcx, rdi
    rcx = v5182;

    // 0x1414874ef: mov r8, rdi
    r8 = v5182;

    // 0x141487506: mov r9, rcx
    r9 = v5213;

    // 0x141487527: mov r15, rcx
    r15 = v5253;

    // 0x14148753b: mov rsi, r14
    rsi = v3777;

    // 0x14148754c: mov rcx, rsi
    rcx = v5295;

    // 0x141487553: mov rdi, rsi
    rdi = v5295;

    // 0x141487574: mov rsi, rcx
    rsi = v5344;

    // 0x14148757e: mov rdi, qword ptr [rbp - 8]
    rdi = v2886;

    // 0x141487587: mov r13, r11
    r13 = v4752;

    // 0x141487594: sub r10, rbx
    r10 = t63;

    // 0x14148759e: imul r10, rcx
    r10 = v5379;

    // 0x1414875a2: mov rcx, r15
    rcx = v5260;

    // 0x1414875b0: mov r15, rdx
    r15 = v5427;

    // 0x1414875c4: mov rcx, r14
    rcx = v5440;

    // 0x1414875cb: mov r9, r14
    r9 = v5440;

    // 0x1414875df: mov r11, qword ptr [rbp - 0x20]
    r11 = v3341;

    // 0x1414875fc: mov rdx, r9
    rdx = v5513;

    // 0x1414875ff: sub rdx, rbx
    rdx = t64;

    // 0x141487602: sub rdx, r10
    rdx = t65;

    // 0x14148760f: mov r8, qword ptr [rbp - 0x48]
    r8 = v4869;

    // 0x141487613: mov r9, r8
    r9 = v5551;

    // 0x141487616: xor r9, rsi
    r9 = t66;

    // 0x141487619: imul r9, rsi
    r9 = t67;

    // 0x14148761d: mov rcx, r9
    rcx = v5562;

    // 0x141487620: shr rcx, 0x3c
    rcx = t68;

    // 0x141487624: mov rax, r9
    rax = v5562;

    // 0x141487627: shr rax, 0x20
    rax = t69;

    // 0x14148762b: shr rax, cl
    rax = t70;

    // 0x141487638: add rdi, rdx
    rdi = t71;

    // 0x14148763b: xor rax, r9
    rax = t72;

    // 0x14148763e: imul rax, rsi
    rax = t73;

    // 0x14148764c: mov r9, r8
    r9 = v5551;

    // 0x14148764f: xor r9, rsi
    r9 = t74;

    // 0x141487652: imul r9, rsi
    r9 = t75;

    // 0x141487656: mov rcx, r9
    rcx = v5623;

    // 0x141487659: shr rcx, 0x3c
    rcx = t76;

    // 0x14148765d: mov rdx, r9
    rdx = v5623;

    // 0x141487660: shr rdx, 0x20
    rdx = t77;

    // 0x141487664: shr rdx, cl
    rdx = t78;

    // 0x141487667: xor rdx, r9
    rdx = t79;

    // 0x14148766a: imul rdx, rsi
    rdx = t80;

    // 0x14148766e: xor rdx, rax
    rdx = t81;

    // 0x14148767b: mov r9, r8
    r9 = v5551;

    // 0x14148767e: xor r9, rsi
    r9 = t82;

    // 0x141487681: imul r9, rsi
    r9 = t83;

    // 0x141487685: mov rcx, r9
    rcx = v5681;

    // 0x141487688: shr rcx, 0x3c
    rcx = t84;

    // 0x14148768c: mov r11, r9
    r11 = v5681;

    // 0x14148768f: shr r11, 0x20
    r11 = t85;

    // 0x141487693: shr r11, cl
    r11 = t86;

    // 0x1414876a0: xor rcx, rdx
    rcx = t87;

    // 0x1414876a3: xor r11, r9
    r11 = t88;

    // 0x1414876a6: imul r11, rsi
    r11 = t89;

    // 0x1414876aa: xor r11, rax
    r11 = t90;

    // 0x1414876b7: xor r9, r11
    r9 = t91;

    // 0x1414876be: mov rdx, r13
    rdx = v5375;

    // 0x1414876cb: mov r14, qword ptr [rbp - 0x10]
    r14 = v2911;

    // 0x1414876d2: lea rdx, [r10 + rdi]
    rdx = v5400;

    // 0x1414876d6: add rdx, rbx
    rdx = t92;

    // 0x1414876e3: sub rsi, rdx
    rsi = t93;

    // 0x1414876ee: imul rsi, r11
    rsi = v5784;

    // 0x1414876f2: or r9, rcx
    r9 = t94;

    // 0x1414876f5: sete r11b
    r11 = t95;

    // 0x1414876f9: and r11b, r14b
    r11 = t96;

    // 0x141487706: mov r14, r8
    r14 = v5551;

    // 0x141487709: xor r14, r9
    r14 = t97;

    // 0x14148770c: imul r14, r9
    r14 = t98;

    // 0x141487710: mov rcx, r14
    rcx = v5836;

    // 0x141487713: shr rcx, 0x3c
    rcx = t99;

    // 0x141487717: mov r15, r14
    r15 = v5836;

    // 0x14148771a: shr r15, 0x20
    r15 = t100;

    // 0x14148771e: shr r15, cl
    r15 = t101;

    // 0x141487721: xor r15, r14
    r15 = t102;

    // 0x141487724: imul r15, r9
    r15 = t103;

    // 0x141487728: xor r15, rax
    r15 = t104;

    // 0x14148773b: sete r9b
    r9 = t105;

    // 0x14148773f: mov r15, r9
    r15 = v5900;

    // 0x14148774c: xor r8, r9
    r8 = t106;

    // 0x14148774f: imul r8, r9
    r8 = t107;

    // 0x141487753: mov rcx, r8
    rcx = v5913;

    // 0x141487756: shr rcx, 0x3c
    rcx = t108;

    // 0x14148775a: mov r13, r8
    r13 = v5913;

    // 0x14148775d: shr r13, 0x20
    r13 = t109;

    // 0x141487761: shr r13, cl
    r13 = t110;

    // 0x141487764: movzx ecx, r11b
    rcx = t111;

    // 0x141487768: and r15d, ecx
    r15 = t112;

    // 0x14148776b: xor r13, r8
    r13 = t113;

    // 0x14148776e: imul r13, r9
    r13 = t114;

    // 0x141487772: xor r13, rax
    r13 = t115;

    // 0x141487775: mov rax, r13
    rax = v5965;

    // 0x141487778: sub rax, rbx
    rax = t116;

    // 0x14148777b: sub rax, r10
    rax = t117;

    // 0x14148777e: sub rax, rdi
    rax = v5982;

    // 0x141487781: sub rax, rsi
    rax = t118;

    // 0x14148778e: add rcx, rax
    rcx = t119;

    // 0x141487791: add rdx, qword ptr [rbp - 0x80]
    rdx = t120;

    // 0x141487795: add rdx, rsi
    rdx = t121;

    // 0x1414877a2: add rax, rdx
    rax = t122;

    // 0x1414877a5: imul rcx, r15
    rcx = t123;

    // 0x1414877b0: add rax, rcx
    rax = t124;

    // 0x1414877b7: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4973;

    // 0x1414877bb: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4817;

    // 0x1414877bf: sub rdi, rdx
    rdi = v6078;

    // 0x1414877c2: mov rax, qword ptr [rbp - 0x30]
    rax = v4988;

    // 0x1414877c6: or rax, qword ptr [rbp - 0x70]
    rax = v4771;

    // 0x1414877ca: mov r8, rax
    r8 = v6090;

    // 0x1414877d4: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x1414877de: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4899;

    // 0x1414877e5: mov rax, rsi
    rax = v6127;

    // 0x1414877eb: mov rcx, r8
    rcx = v6097;

    // 0x1414877ee: or rcx, qword ptr [rbp - 0x78]
    rcx = t125;

    // 0x1414877f2: imul rcx, rdi
    rcx = t126;

    // 0x1414877f6: sub rax, rdx
    rax = v6131;

    // 0x1414877f9: sub rax, rcx
    rax = t127;

    // 0x1414877fc: imul rax, qword ptr [rbp - 0x28]
    rax = v6159;

    // 0x141487801: add rax, rcx
    rax = t128;

    // 0x141487804: sub rdi, rax
    rdi = t129;

    // 0x14148780c: lea rcx, [rax + rdx]
    rcx = v6171;

    // 0x141487810: mov r8, rdx
    r8 = v6076;

    // 0x141487813: add rcx, rdi
    rcx = v6191;

    // 0x141487816: add rdi, rax
    rdi = v6171;

    // 0x141487819: or r15, qword ptr [rbp - 8]
    r15 = t130;

    // 0x14148781d: mov rax, rdi
    rax = v6203;

    // 0x141487820: neg rax
    rax = t131;

    // 0x141487823: imul rax, r15
    rax = t132;

    // 0x141487827: add rax, rcx
    rax = t133;

    // 0x14148782e: mov r9, qword ptr [rbp - 0x90]
    r9 = v5344;

    // 0x14148783c: mov r11, qword ptr [rbp - 0x58]
    r11 = v4830;

    // 0x141487840: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4869;

    // 0x141487844: sub r11, rdx
    r11 = t134;

    // 0x141487847: mov dil, byte ptr [rbp - 0x40]
    rdi = t135;

    // 0x141487865: mov r9, rdx
    r9 = v6262;

    // 0x141487868: mov rbx, rdx
    rbx = v6262;

    // 0x14148786b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3777;

    // 0x141487872: sub r9, rdx
    r9 = t136;

    // 0x141487875: imul r9, r15
    r9 = t137;

    // 0x141487879: add r9, rdx
    r9 = t138;

    // 0x14148787c: mov r10, r8
    r10 = v6193;

    // 0x14148787f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3904;

    // 0x141487886: sub r10, rdx
    r10 = t139;

    // 0x141487889: imul r10, r15
    r10 = t140;

    // 0x141487894: add r10, rdx
    r10 = t141;

    // 0x141487897: mov r12, rsi
    r12 = v6127;

    // 0x14148789d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4856;

    // 0x1414878a4: or edx, r14d
    rdx = t142;

    // 0x1414878a7: add esi, r14d
    rsi = t143;

    // 0x1414878aa: mov r8d, esi
    r8 = t143;

    // 0x1414878b7: or rcx, r15
    rcx = v6211;

    // 0x1414878be: mov rax, r11
    rax = v6264;

    // 0x1414878c1: imul rax, rcx
    rax = t144;

    // 0x1414878c5: add rax, rbx
    rax = t145;

    // 0x1414878d1: mov ebx, r14d
    rbx = t146;

    // 0x1414878d4: and ebx, edx
    rbx = t147;

    // 0x1414878d6: and r8d, edx
    r8 = t148;

    // 0x1414878db: mov r15, r12
    r15 = v6373;

    // 0x1414878e2: mov rcx, r14
    rcx = v6377;

    // 0x1414878e5: shr rcx, 0x1d
    rcx = t149;

    // 0x1414878e9: mov r11d, ecx
    r11 = t150;

    // 0x1414878ec: and r11d, edx
    r11 = t151;

    // 0x1414878ef: lea eax, [r15 + rcx]
    rax = t152;

    // 0x1414878f3: or ecx, r15d
    rcx = t153;

    // 0x141487904: seta bl
    rbx = t154;

    // 0x141487907: add eax, edi
    rax = t152;

    // 0x141487909: mov r8d, eax
    r8 = t152;

    // 0x14148790c: and r8d, edx
    r8 = t155;

    // 0x141487911: sub eax, ebx
    rax = t156;

    // 0x141487913: and edx, eax
    rdx = t157;

    // 0x141487915: shl rax, 0x1d
    rax = t158;

    // 0x141487919: or rsi, rax
    rsi = v6610;

    // 0x141487920: shr r14, 0x3a
    r14 = t159;

    // 0x141487927: or al, r14b
    rax = t160;

    // 0x14148792d: seta r11b
    r11 = t161;

    // 0x141487948: mov r11, qword ptr [rbp - 0x60]
    r11 = v2673;

    // 0x14148794c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6057;

    // 0x141487953: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6232;

    // 0x14148795b: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6446;

    // 0x14148796e: seta dl
    rdx = t162;

    // 0x141487971: add ecx, ebx
    rcx = t163;

    // 0x141487973: neg ecx
    rcx = t164;

    // 0x14148797b: sete cl
    rcx = t165;

    // 0x14148797e: add r12b, r14b
    r12 = t160;

    // 0x141487981: add r12b, dil
    r12 = t160;

    // 0x141487984: and bl, cl
    rbx = t166;

    // 0x141487986: or bl, dl
    rbx = t167;

    // 0x141487988: add bl, al
    rbx = t168;

    // 0x14148798a: sub r12b, bl
    r12 = t169;

    // 0x141487997: and rax, rsi
    rax = t170;

    // 0x14148799a: movzx ecx, r12b
    rcx = t171;

    // 0x14148799e: shl rcx, 0x3a
    rcx = t172;

    // 0x1414879a2: or rax, rcx
    rax = t173;

    // 0x1414879a5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4843;

    // 0x1414879ac: sub rcx, rax
    rcx = t174;

    // 0x1414879af: mov r12, qword ptr [rbp - 0x40]
    r12 = v6422;

    // 0x1414879b3: imul rcx, r12
    rcx = t175;

    // 0x1414879b7: add rcx, rax
    rcx = t176;

    // 0x1414879cb: mov r10, qword ptr [rbp - 0x78]
    r10 = v4465;

    // 0x1414879cf: imul rsi, r10
    rsi = t177;

    // 0x1414879dd: add rdx, rsi
    rdx = t178;

    // 0x1414879e0: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4771;

    // 0x1414879e4: imul rdx, rbx
    rdx = v6906;

    // 0x1414879e8: sub rsi, rdx
    rsi = t179;

    // 0x1414879f5: add rdi, rsi
    rdi = t180;

    // 0x1414879fd: sub rsi, rdi
    rsi = v6920;

    // 0x141487a0a: add r9, rsi
    r9 = t181;

    // 0x141487a0d: mov rax, qword ptr [rbp - 0x28]
    rax = v5387;

    // 0x141487a11: imul r9, rax
    r9 = v6952;

    // 0x141487a15: mov r15, qword ptr [rbp - 0x20]
    r15 = v5484;

    // 0x141487a19: or rax, r15
    rax = v6960;

    // 0x141487a23: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3335;

    // 0x141487a2a: mov r8, qword ptr [rbp - 0x100]
    r8 = v3738;

    // 0x141487a34: imul rcx, rax
    rcx = v6986;

    // 0x141487a3b: mov rax, qword ptr [rbp - 0x108]
    rax = v4054;

    // 0x141487a42: sub rax, rcx
    rax = t182;

    // 0x141487a45: mov r14, qword ptr [rbp - 0x98]
    r14 = v6211;

    // 0x141487a4c: imul rax, r14
    rax = t183;

    // 0x141487a50: add rax, r8
    rax = v7018;

    // 0x141487a5a: mov rax, qword ptr [rbp - 0x48]
    rax = v4869;

    // 0x141487a5e: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4973;

    // 0x141487a62: sub rax, rcx
    rax = v7041;

    // 0x141487a65: imul rax, r12
    rax = t184;

    // 0x141487a69: add rax, rcx
    rax = v7053;

    // 0x141487a73: mov r8, qword ptr [rbp - 0x18]
    r8 = v6285;

    // 0x141487a77: or r8, r15
    r8 = v6966;

    // 0x141487a7a: or r8, r14
    r8 = v7016;

    // 0x141487a7d: mov rax, qword ptr [rbp - 0xf0]
    rax = v4882;

    // 0x141487a84: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4916;

    // 0x141487a8b: sub rax, rcx
    rax = v7092;

    // 0x141487a8e: imul r8, rax
    r8 = t185;

    // 0x141487a92: add r8, rcx
    r8 = v7104;

    // 0x141487aa6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4348;

    // 0x141487aad: sub rax, rcx
    rax = t186;

    // 0x141487ab0: imul rax, rbx
    rax = v7131;

    // 0x141487ab4: add rax, rcx
    rax = t187;

    // 0x141487ab7: mov r8, qword ptr [rbp - 0x38]
    r8 = v5513;

    // 0x141487abb: sub r8, rax
    r8 = t188;

    // 0x141487ac8: add rcx, r8
    rcx = t189;

    // 0x141487acf: sub r13, rax
    r13 = t190;

    // 0x141487ad2: sub r13, rcx
    r13 = v7175;

    // 0x141487adf: add r8, r13
    r8 = t191;

    // 0x141487ae2: add rax, qword ptr [rbp - 0x80]
    rax = t192;

    // 0x141487ae6: add rax, rcx
    rax = v7201;

    // 0x141487af3: add rcx, rax
    rcx = t193;

    // 0x141487af6: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v5947;

    // 0x141487afd: imul r8, rbx
    r8 = t194;

    // 0x141487b01: add rcx, r8
    rcx = t195;

    // 0x141487b15: imul rax, r10
    rax = t196;

    // 0x141487b19: sub rsi, r9
    rsi = t197;

    // 0x141487b26: add rcx, rsi
    rcx = t198;

    // 0x141487b2d: sub rsi, rcx
    rsi = v7258;

    // 0x141487b3a: add r8, rsi
    r8 = t199;

    // 0x141487b3d: imul r8, qword ptr [rbp - 8]
    r8 = v7290;

    // 0x141487b42: sub rsi, r8
    rsi = t200;

    // 0x141487b4f: add r10, rsi
    r10 = t201;

    // 0x141487b52: imul r10, rbx
    r10 = t202;

    // 0x141487b56: add rax, qword ptr [rbp - 0x88]
    rax = t203;

    // 0x141487b5d: add rax, rdx
    rax = t204;

    // 0x141487b60: add rax, rdi
    rax = v7332;

    // 0x141487b63: add rax, r9
    rax = t205;

    // 0x141487b66: add rax, rcx
    rax = v7348;

    // 0x141487b69: add rax, r8
    rax = t206;

    // 0x141487b6c: add rax, r10
    rax = t207;

    // 0x141487b79: add rcx, rax
    rcx = t208;

    // 0x141487b7c: add rcx, qword ptr [rbp - 0x10]
    rcx = t209;

    // 0x141487b80: mov r12, r11
    r12 = v6696;

    // 0x141487b8a: pop rbp
    rbp = v2057;

    // 0x1403f95aa: mov rsp, r12
    rsp = v7398;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6711;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6724;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6330;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6365;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6877;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7022;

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
    rbx = v7057;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7108;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f95ba: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t210;
    *(uint8_t*)0x7fff001fee4e = t211;
    *(uint8_t*)0x7fff001fee4d = t212;
    *(uint8_t*)0x7fff001fee4c = t213;
    *(uint8_t*)0x7fff001fee4b = t214;
    *(uint8_t*)0x7fff001fee4a = t215;
    *(uint8_t*)0x7fff001fee49 = t216;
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
    *(uint8_t*)0x7fff001fee77 = t217;
    *(uint8_t*)0x7fff001fee76 = t218;
    *(uint8_t*)0x7fff001fee75 = t219;
    *(uint8_t*)0x7fff001fee74 = t220;
    *(uint8_t*)0x7fff001fee73 = t221;
    *(uint8_t*)0x7fff001fee72 = t222;
    *(uint8_t*)0x7fff001fee71 = t223;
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
    *(uint8_t*)0x7fff001fee97 = t224;
    *(uint8_t*)0x7fff001fee96 = t225;
    *(uint8_t*)0x7fff001fee95 = t226;
    *(uint8_t*)0x7fff001fee94 = t227;
    *(uint8_t*)0x7fff001fee93 = t228;
    *(uint8_t*)0x7fff001fee92 = t229;
    *(uint8_t*)0x7fff001fee91 = t230;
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
    *(uint8_t*)0x7fff001feecf = t231;
    *(uint8_t*)0x7fff001feece = t232;
    *(uint8_t*)0x7fff001feecd = t233;
    *(uint8_t*)0x7fff001feecc = t234;
    *(uint8_t*)0x7fff001feecb = t235;
    *(uint8_t*)0x7fff001feeca = t236;
    *(uint8_t*)0x7fff001feec9 = t237;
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
    *(uint8_t*)0x7fff001fee27 = t238;
    *(uint8_t*)0x7fff001fee26 = t239;
    *(uint8_t*)0x7fff001fee25 = t240;
    *(uint8_t*)0x7fff001fee24 = t241;
    *(uint8_t*)0x7fff001fee23 = t242;
    *(uint8_t*)0x7fff001fee22 = t243;
    *(uint8_t*)0x7fff001fee21 = t244;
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
    *(uint8_t*)0x7fff001fef2f = t245;
    *(uint8_t*)0x7fff001fef2e = t246;
    *(uint8_t*)0x7fff001fef2d = t247;
    *(uint8_t*)0x7fff001fef2c = t248;
    *(uint8_t*)0x7fff001fef2b = t249;
    *(uint8_t*)0x7fff001fef2a = t250;
    *(uint8_t*)0x7fff001fef29 = t251;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t252;
    *(uint8_t*)0x7fff001fef3e = t253;
    *(uint8_t*)0x7fff001fef3d = t254;
    *(uint8_t*)0x7fff001fef3c = t255;
    *(uint8_t*)0x7fff001fef3b = t256;
    *(uint8_t*)0x7fff001fef3a = t257;
    *(uint8_t*)0x7fff001fef39 = t258;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t259;
    *(uint8_t*)0x7fff001fef46 = t260;
    *(uint8_t*)0x7fff001fef45 = t261;
    *(uint8_t*)0x7fff001fef44 = t262;
    *(uint8_t*)0x7fff001fef43 = t263;
    *(uint8_t*)0x7fff001fef42 = t264;
    *(uint8_t*)0x7fff001fef41 = t265;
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
    *(uint8_t*)0x7fff001fef67 = t266;
    *(uint8_t*)0x7fff001fef66 = t267;
    *(uint8_t*)0x7fff001fef65 = t268;
    *(uint8_t*)0x7fff001fef64 = t269;
    *(uint8_t*)0x7fff001fef63 = t270;
    *(uint8_t*)0x7fff001fef62 = t271;
    *(uint8_t*)0x7fff001fef61 = t272;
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
    *(uint8_t*)0x7fff001fef97 = t273;
    *(uint8_t*)0x7fff001fef96 = t274;
    *(uint8_t*)0x7fff001fef95 = t275;
    *(uint8_t*)0x7fff001fef94 = t276;
    *(uint8_t*)0x7fff001fef93 = t277;
    *(uint8_t*)0x7fff001fef92 = t278;
    *(uint8_t*)0x7fff001fef91 = t279;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t280;
    *(uint8_t*)0x7fff001fef9e = t281;
    *(uint8_t*)0x7fff001fef9d = t282;
    *(uint8_t*)0x7fff001fef9c = t283;
    *(uint8_t*)0x7fff001fef9b = t284;
    *(uint8_t*)0x7fff001fef9a = t285;
    *(uint8_t*)0x7fff001fef99 = t286;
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
    *(uint8_t*)0x7fff001fefb7 = t287;
    *(uint8_t*)0x7fff001fefb6 = t288;
    *(uint8_t*)0x7fff001fefb5 = t289;
    *(uint8_t*)0x7fff001fefb4 = t290;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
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

    // 0x1404305da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140109069: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14010907a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141486d38: push rbp
    *(uint8_t*)0x7fff001fee37 = t266;
    *(uint8_t*)0x7fff001fee36 = t267;
    *(uint8_t*)0x7fff001fee35 = t268;
    *(uint8_t*)0x7fff001fee34 = t269;
    *(uint8_t*)0x7fff001fee33 = t270;
    *(uint8_t*)0x7fff001fee32 = t271;
    *(uint8_t*)0x7fff001fee31 = t272;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141486d6d: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x141486d94: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x103c3f980d9f9732;

    // 0x141486da8: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x6b5833073cf5378c;

    // 0x141486dbc: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x6b5833073cf5378b;

    // 0x141486dd8: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2927;

    // 0x141486e03: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2985;

    // 0x141486e20: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x990b4294a3a408a6;

    // 0x141486e49: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3030;

    // 0x141486e6d: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2886;

    // 0x141486e9b: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x141486efb: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x141486f27: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3341;

    // 0x141486f83: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v2673;

    // 0x141486fb3: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x141486ff4: cmp rdi, r9
    *(bytes<0>*)<sym> = v3400;

    // 0x141486ffb: cmp rcx, r9
    *(bytes<0>*)<sym> = v3442;

    // 0x14148701b: cmp eax, 0x6e1bdd51
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487071: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3335;

    // 0x141487102: cmp rdx, r9
    *(bytes<0>*)<sym> = v3973;

    // 0x141487105: adc r12d, r10d
    *(bytes<0>*)<sym> = t294;

    // 0x14148710b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487118: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xbb;
    *(uint8_t*)0x7fff001fed36 = 0x7b;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0xad;
    *(uint8_t*)0x7fff001fed33 = 0xc3;
    *(uint8_t*)0x7fff001fed32 = 0x7b;
    *(uint8_t*)0x7fff001fed31 = 0xaa;
    *(uint64_t*)0x7fff001fed30 = v3738;

    // 0x141487122: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t295;
    *(uint8_t*)0x7fff001fed2e = t296;
    *(uint8_t*)0x7fff001fed2d = t297;
    *(uint8_t*)0x7fff001fed2c = t298;
    *(uint8_t*)0x7fff001fed2b = t299;
    *(uint8_t*)0x7fff001fed2a = t300;
    *(uint8_t*)0x7fff001fed29 = t301;
    *(uint64_t*)0x7fff001fed28 = v4054;

    // 0x1414871cb: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t302;
    *(uint8_t*)0x7fff001fed56 = t303;
    *(uint8_t*)0x7fff001fed55 = t304;
    *(uint8_t*)0x7fff001fed54 = t305;
    *(uint8_t*)0x7fff001fed53 = t306;
    *(uint8_t*)0x7fff001fed52 = t307;
    *(uint8_t*)0x7fff001fed51 = t308;
    *(uint64_t*)0x7fff001fed50 = v3904;

    // 0x141487211: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t309;
    *(uint8_t*)0x7fff001fed3e = t310;
    *(uint8_t*)0x7fff001fed3d = t311;
    *(uint8_t*)0x7fff001fed3c = t312;
    *(uint8_t*)0x7fff001fed3b = t313;
    *(uint8_t*)0x7fff001fed3a = t314;
    *(uint8_t*)0x7fff001fed39 = t315;
    *(uint64_t*)0x7fff001fed38 = v4348;

    // 0x141487267: cmp r10, rcx
    *(bytes<0>*)<sym> = t316;

    // 0x141487272: and ecx, edi
    *(bytes<0>*)<sym> = t317;

    // 0x141487277: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t318;
    *(uint8_t*)0x7fff001fedbe = t319;
    *(uint8_t*)0x7fff001fedbd = t320;
    *(uint8_t*)0x7fff001fedbc = t321;
    *(uint8_t*)0x7fff001fedbb = t322;
    *(uint8_t*)0x7fff001fedba = t323;
    *(uint8_t*)0x7fff001fedb9 = t324;
    *(uint64_t*)0x7fff001fedb8 = v4465;

    // 0x141487381: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4771;

    // 0x141487396: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x69;
    *(uint8_t*)0x7fff001fedb6 = 0x63;
    *(uint8_t*)0x7fff001fedb5 = 0x2f;
    *(uint8_t*)0x7fff001fedb4 = 0x4b;
    *(uint8_t*)0x7fff001fedb3 = 0xe2;
    *(uint8_t*)0x7fff001fedb2 = 0x90;
    *(uint8_t*)0x7fff001fedb1 = 0xc;
    *(uint64_t*)0x7fff001fedb0 = v4804;

    // 0x14148739e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t325;
    *(uint8_t*)0x7fff001fede6 = t326;
    *(uint8_t*)0x7fff001fede5 = t327;
    *(uint8_t*)0x7fff001fede4 = t328;
    *(uint8_t*)0x7fff001fede3 = t329;
    *(uint8_t*)0x7fff001fede2 = t330;
    *(uint8_t*)0x7fff001fede1 = t331;
    *(uint64_t*)0x7fff001fede0 = v4817;

    // 0x1414873a6: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t332;
    *(uint8_t*)0x7fff001fedde = t333;
    *(uint8_t*)0x7fff001feddd = t334;
    *(uint8_t*)0x7fff001feddc = t335;
    *(uint8_t*)0x7fff001feddb = t336;
    *(uint8_t*)0x7fff001fedda = t337;
    *(uint8_t*)0x7fff001fedd9 = t338;
    *(uint64_t*)0x7fff001fedd8 = v4830;

    // 0x1414873b1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t339;
    *(uint8_t*)0x7fff001fed5e = t340;
    *(uint8_t*)0x7fff001fed5d = t341;
    *(uint8_t*)0x7fff001fed5c = t342;
    *(uint8_t*)0x7fff001fed5b = t343;
    *(uint8_t*)0x7fff001fed5a = t344;
    *(uint8_t*)0x7fff001fed59 = t345;
    *(uint64_t*)0x7fff001fed58 = v4843;

    // 0x1414873bf: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t346;
    *(uint8_t*)0x7fff001fed66 = t347;
    *(uint8_t*)0x7fff001fed65 = t348;
    *(uint8_t*)0x7fff001fed64 = t349;
    *(uint8_t*)0x7fff001fed63 = t350;
    *(uint8_t*)0x7fff001fed62 = t351;
    *(uint8_t*)0x7fff001fed61 = t352;
    *(uint64_t*)0x7fff001fed60 = v4856;

    // 0x1414873cd: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t353;
    *(uint8_t*)0x7fff001fedee = t354;
    *(uint8_t*)0x7fff001feded = t355;
    *(uint8_t*)0x7fff001fedec = t356;
    *(uint8_t*)0x7fff001fedeb = t357;
    *(uint8_t*)0x7fff001fedea = t358;
    *(uint8_t*)0x7fff001fede9 = t359;
    *(uint64_t*)0x7fff001fede8 = v4869;

    // 0x1414873d8: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t360;
    *(uint8_t*)0x7fff001fed46 = t361;
    *(uint8_t*)0x7fff001fed45 = t362;
    *(uint8_t*)0x7fff001fed44 = t363;
    *(uint8_t*)0x7fff001fed43 = t364;
    *(uint8_t*)0x7fff001fed42 = t365;
    *(uint8_t*)0x7fff001fed41 = t366;
    *(uint64_t*)0x7fff001fed40 = v4882;

    // 0x1414873f1: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4899;

    // 0x14148740a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4916;

    // 0x141487448: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4973;

    // 0x141487451: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4988;

    // 0x141487509: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x4d;
    *(uint8_t*)0x7fff001fed96 = 0x29;
    *(uint8_t*)0x7fff001fed95 = 0x23;
    *(uint8_t*)0x7fff001fed94 = 0xea;
    *(uint8_t*)0x7fff001fed93 = 0x6e;
    *(uint8_t*)0x7fff001fed92 = 0x83;
    *(uint8_t*)0x7fff001fed91 = 0x10;
    *(uint64_t*)0x7fff001fed90 = v5213;

    // 0x14148752a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xba;
    *(uint8_t*)0x7fff001fed8e = 0x2e;
    *(uint8_t*)0x7fff001fed8d = 0x23;
    *(uint8_t*)0x7fff001fed8c = 0xcd;
    *(uint8_t*)0x7fff001fed8b = 0xcc;
    *(uint8_t*)0x7fff001fed8a = 0x2d;
    *(uint8_t*)0x7fff001fed89 = 0x94;
    *(uint64_t*)0x7fff001fed88 = v5253;

    // 0x14148753e: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v3777;

    // 0x141487577: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x80;
    *(uint8_t*)0x7fff001feda6 = 0xf7;
    *(uint8_t*)0x7fff001feda5 = 0xfa;
    *(uint8_t*)0x7fff001feda4 = 0x65;
    *(uint8_t*)0x7fff001feda3 = 0x2c;
    *(uint8_t*)0x7fff001feda2 = 0x2;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v5344;

    // 0x14148759a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5387;

    // 0x1414875e3: mov qword ptr [rcx + r11], r12
    *(uint8_t*)0x7fff001ff00f = t367;
    *(uint8_t*)0x7fff001ff00e = t368;
    *(uint8_t*)0x7fff001ff00d = t369;
    *(uint8_t*)0x7fff001ff00c = t370;
    *(uint8_t*)0x7fff001ff00b = t371;
    *(uint8_t*)0x7fff001ff00a = t372;
    *(uint8_t*)0x7fff001ff009 = t373;
    *(uint64_t*)0x7fff001ff008 = v4093;

    // 0x1414875ea: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5484;

    // 0x1414875f8: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xc5;
    *(uint8_t*)0x7fff001fedfe = 0xb4;
    *(uint8_t*)0x7fff001fedfd = 0x10;
    *(uint8_t*)0x7fff001fedfc = 0xd9;
    *(uint8_t*)0x7fff001fedfb = 0x86;
    *(uint8_t*)0x7fff001fedfa = 0xeb;
    *(uint8_t*)0x7fff001fedf9 = 0x5a;
    *(uint64_t*)0x7fff001fedf8 = v5513;

    // 0x1414876ea: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5792;

    // 0x141487738: cmp r15, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x141487764: movzx ecx, r11b
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x141487768: and r15d, ecx
    *(bytes<0>*)<sym> = t377;

    // 0x1414877a9: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t378;
    *(uint8_t*)0x7fff001fed76 = t379;
    *(uint8_t*)0x7fff001fed75 = t380;
    *(uint8_t*)0x7fff001fed74 = t381;
    *(uint8_t*)0x7fff001fed73 = t382;
    *(uint8_t*)0x7fff001fed72 = t383;
    *(uint8_t*)0x7fff001fed71 = t384;
    *(uint64_t*)0x7fff001fed70 = v5947;

    // 0x1414877b3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t385;
    *(uint8_t*)0x7fff001fee26 = t386;
    *(uint8_t*)0x7fff001fee25 = t387;
    *(uint8_t*)0x7fff001fee24 = t388;
    *(uint8_t*)0x7fff001fee23 = t389;
    *(uint8_t*)0x7fff001fee22 = t390;
    *(uint8_t*)0x7fff001fee21 = t391;
    *(uint64_t*)0x7fff001fee20 = v6057;

    // 0x1414877cd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6090;

    // 0x14148782a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t392;
    *(uint8_t*)0x7fff001fede6 = t393;
    *(uint8_t*)0x7fff001fede5 = t394;
    *(uint8_t*)0x7fff001fede4 = t395;
    *(uint8_t*)0x7fff001fede3 = t396;
    *(uint8_t*)0x7fff001fede2 = t397;
    *(uint8_t*)0x7fff001fede1 = t398;
    *(uint64_t*)0x7fff001fede0 = v6232;

    // 0x141487857: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6285;

    // 0x14148788d: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t399;
    *(uint8_t*)0x7fff001fed9e = t400;
    *(uint8_t*)0x7fff001fed9d = t401;
    *(uint8_t*)0x7fff001fed9c = t402;
    *(uint8_t*)0x7fff001fed9b = t403;
    *(uint8_t*)0x7fff001fed9a = t404;
    *(uint8_t*)0x7fff001fed99 = t405;
    *(uint64_t*)0x7fff001fed98 = v6211;

    // 0x1414878a4: or edx, r14d
    *(bytes<0>*)<sym> = t406;

    // 0x1414878a7: add esi, r14d
    *(bytes<0>*)<sym> = t406;

    // 0x1414878ba: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t407;
    *(uint8_t*)0x7fff001fedf6 = t408;
    *(uint8_t*)0x7fff001fedf5 = t409;
    *(uint8_t*)0x7fff001fedf4 = t410;
    *(uint8_t*)0x7fff001fedf3 = t411;
    *(uint8_t*)0x7fff001fedf2 = t412;
    *(uint8_t*)0x7fff001fedf1 = t413;
    *(uint64_t*)0x7fff001fedf0 = v6422;

    // 0x1414878c8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t414;
    *(uint8_t*)0x7fff001fedde = t415;
    *(uint8_t*)0x7fff001feddd = t416;
    *(uint8_t*)0x7fff001feddc = t417;
    *(uint8_t*)0x7fff001feddb = t418;
    *(uint8_t*)0x7fff001fedda = t419;
    *(uint8_t*)0x7fff001fedd9 = t420;
    *(uint64_t*)0x7fff001fedd8 = v6446;

    // 0x1414878d1: mov ebx, r14d
    *(bytes<0>*)<sym> = t406;

    // 0x1414878d4: and ebx, edx
    *(bytes<0>*)<sym> = t421;

    // 0x1414878d6: and r8d, edx
    *(bytes<0>*)<sym> = t422;

    // 0x1414878e9: mov r11d, ecx
    *(bytes<0>*)<sym> = t423;

    // 0x1414878ec: and r11d, edx
    *(bytes<0>*)<sym> = t424;

    // 0x1414878ef: lea eax, [r15 + rcx]
    *(bytes<0>*)<sym> = t423;

    // 0x1414878f3: or ecx, r15d
    *(bytes<0>*)<sym> = t423;

    // 0x1414878f8: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487901: cmp esi, r8d
    *(bytes<0>*)<sym> = t425;

    // 0x14148790c: and r8d, edx
    *(bytes<0>*)<sym> = t426;

    // 0x141487911: sub eax, ebx
    *(bytes<0>*)<sym> = t427;

    // 0x141487913: and edx, eax
    *(bytes<0>*)<sym> = t428;

    // 0x14148792a: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487934: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141487945: cmp edx, r8d
    *(bytes<0>*)<sym> = t429;

    // 0x141487950: mov qword ptr [r11], rdx
    *(uint8_t*)0x7fff001fee47 = t430;
    *(uint8_t*)0x7fff001fee46 = t431;
    *(uint8_t*)0x7fff001fee45 = t432;
    *(uint8_t*)0x7fff001fee44 = t433;
    *(uint8_t*)0x7fff001fee43 = t434;
    *(uint8_t*)0x7fff001fee42 = t435;
    *(uint8_t*)0x7fff001fee41 = t436;
    *(uint64_t*)0x7fff001fee40 = v6698;

    // 0x141487957: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t437;
    *(uint8_t*)0x7fff001fee4e = t438;
    *(uint8_t*)0x7fff001fee4d = t439;
    *(uint8_t*)0x7fff001fee4c = t440;
    *(uint8_t*)0x7fff001fee4b = t441;
    *(uint8_t*)0x7fff001fee4a = t442;
    *(uint8_t*)0x7fff001fee49 = t443;
    *(uint64_t*)0x7fff001fee48 = v6711;

    // 0x14148795f: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t444;
    *(uint8_t*)0x7fff001fee76 = t445;
    *(uint8_t*)0x7fff001fee75 = t446;
    *(uint8_t*)0x7fff001fee74 = t447;
    *(uint8_t*)0x7fff001fee73 = t448;
    *(uint8_t*)0x7fff001fee72 = t449;
    *(uint8_t*)0x7fff001fee71 = t450;
    *(uint64_t*)0x7fff001fee70 = v6724;

    // 0x141487963: mov qword ptr [r11 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t451;
    *(uint8_t*)0x7fff001fee8e = t452;
    *(uint8_t*)0x7fff001fee8d = t453;
    *(uint8_t*)0x7fff001fee8c = t454;
    *(uint8_t*)0x7fff001fee8b = t455;
    *(uint8_t*)0x7fff001fee8a = t456;
    *(uint8_t*)0x7fff001fee89 = t457;
    *(uint64_t*)0x7fff001fee88 = v6330;

    // 0x141487967: mov qword ptr [r11 + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t458;
    *(uint8_t*)0x7fff001feece = t459;
    *(uint8_t*)0x7fff001feecd = t460;
    *(uint8_t*)0x7fff001feecc = t461;
    *(uint8_t*)0x7fff001feecb = t462;
    *(uint8_t*)0x7fff001feeca = t463;
    *(uint8_t*)0x7fff001feec9 = t464;
    *(uint64_t*)0x7fff001feec8 = v6365;

    // 0x141487971: add ecx, ebx
    *(bytes<0>*)<sym> = t465;

    // 0x141487973: neg ecx
    *(bytes<0>*)<sym> = t466;

    // 0x141487975: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t467;

    // 0x14148799a: movzx ecx, r12b
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x1414879ba: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t470;
    *(uint8_t*)0x7fff001fef2e = t471;
    *(uint8_t*)0x7fff001fef2d = t472;
    *(uint8_t*)0x7fff001fef2c = t473;
    *(uint8_t*)0x7fff001fef2b = t474;
    *(uint8_t*)0x7fff001fef2a = t475;
    *(uint8_t*)0x7fff001fef29 = t476;
    *(uint64_t*)0x7fff001fef28 = v6877;

    // 0x141487a53: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t477;
    *(uint8_t*)0x7fff001fef36 = t478;
    *(uint8_t*)0x7fff001fef35 = t479;
    *(uint8_t*)0x7fff001fef34 = t480;
    *(uint8_t*)0x7fff001fef33 = t481;
    *(uint8_t*)0x7fff001fef32 = t482;
    *(uint8_t*)0x7fff001fef31 = t483;
    *(uint64_t*)0x7fff001fef30 = v7022;

    // 0x141487a6c: mov qword ptr [r11 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t484;
    *(uint8_t*)0x7fff001fef96 = t485;
    *(uint8_t*)0x7fff001fef95 = t486;
    *(uint8_t*)0x7fff001fef94 = t487;
    *(uint8_t*)0x7fff001fef93 = t488;
    *(uint8_t*)0x7fff001fef92 = t489;
    *(uint8_t*)0x7fff001fef91 = t490;
    *(uint64_t*)0x7fff001fef90 = v7057;

    // 0x141487a95: mov qword ptr [r11 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t491;
    *(uint8_t*)0x7fff001fefb6 = t492;
    *(uint8_t*)0x7fff001fefb5 = t493;
    *(uint8_t*)0x7fff001fefb4 = t494;
    *(uint8_t*)0x7fff001fefb3 = t495;
    *(uint8_t*)0x7fff001fefb2 = t496;
    *(uint8_t*)0x7fff001fefb1 = t497;
    *(uint64_t*)0x7fff001fefb0 = v7108;

    // 0x141487b04: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t498;
    *(uint8_t*)0x7fff001fefde = t499;
    *(uint8_t*)0x7fff001fefdd = t500;
    *(uint8_t*)0x7fff001fefdc = t501;
    *(uint8_t*)0x7fff001fefdb = t502;
    *(uint8_t*)0x7fff001fefda = t503;
    *(uint8_t*)0x7fff001fefd9 = t504;
    *(uint64_t*)0x7fff001fefd8 = v7233;

    // 0x1403f95ad: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x95;
    *(uint64_t*)0x7fff001fee38 = 0x1403f95b2;

    // 0x1403f95ba: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x1403f95be;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;
```
