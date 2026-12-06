# Devirtualized pseudocode — chain driver_14040f9c9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040f9c9` |
| seed | `0xa535e384b303aee6` |
| insns_emulated | `3651` |
| expected_insns | `1059` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x71c6b5879f112e21` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 990 |
| raw mem_writes | 6323 |
| stmts after lifting | 2337 |
| constant-only writes before fold | 1251 |
| constant-only writes after fold  | 1251 |
| byte-stores coalesced | 123 |
| stmts killed by DCE | 623 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x71c6b5879f111a5d
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x71c6b5879f112e23
```

## CSE common sub-expressions

```
    t1 = (v3155 ^ v3153)
    t2 = (v3159 * v3153)
    t3 = (v3170 >> 0x3c)
    t4 = (v3196 >> 0x20)
    t5 = zext<?>(v3207)
    t6 = (v3200 >> (zext<64>(extract<7:0>(v3172)) & 0x3f))
    t7 = (v3210 ^ v3166)
    t8 = (v3217 * v3153)
    t9 = (v3232 ^ v3230)
   t10 = (v3234 * v3230)
   t11 = (v3245 >> 0x3c)
   t12 = (v3254 >> 0x20)
   t13 = zext<?>(v3265)
   t14 = (v3258 >> (zext<64>(extract<7:0>(v3247)) & 0x3f))
   t15 = (v3268 ^ v3241)
   t16 = (v3275 * v3230)
   t17 = (v3282 ^ v3228)
   t18 = (v3303 ^ v3294)
   t19 = concat(0x0, ((v3317 == 0) ? 0x1 : 0x0))
   t20 = (v3347 ^ v3332)
   t21 = (v3349 * v3332)
   t22 = (v3360 >> 0x3c)
   t23 = (v3369 >> 0x20)
   t24 = zext<?>(v3384)
   t25 = (v3377 >> (zext<64>(extract<7:0>(v3362)) & 0x3f))
   t26 = (v3387 ^ v3356)
   t27 = (v3394 * v3332)
   t28 = (v3401 ^ v3301)
   t29 = (v3423 ^ v3405)
   t30 = concat(0x0, ((v3437 == 0) ? 0x1 : 0x0))
   t31 = (v3432 | v3312)
   t32 = concat(0x0, ((v3464 == 1) ? 0x1 : 0x0))
   t33 = (v3470 ^ v3468)
   t34 = (v3472 * v3468)
   t35 = (v3483 >> 0x3c)
   t36 = (v3492 >> 0x20)
   t37 = zext<?>(v3503)
   t38 = (v3496 >> (zext<64>(extract<7:0>(v3485)) & 0x3f))
   t39 = (v3506 ^ v3479)
   t40 = (v3513 * v3468)
   t41 = (v3520 ^ v3301)
   t42 = concat(0x0, ((v3546 == 0) ? 0x1 : 0x0))
   t43 = concat(0x0, ((v3546 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3565)
   t45 = (v3957 ^ v3955)
   t46 = (v3961 * v3955)
   t47 = (v3972 >> 0x3c)
   t48 = (v3998 >> 0x18)
   t49 = zext<?>(v4009)
   t50 = (v4002 >> (zext<64>(extract<7:0>(v3974)) & 0x3f))
   t51 = (v4012 ^ v3968)
   t52 = (v4019 * v3955)
   t53 = (v4032 ^ v4030)
   t54 = (v4034 * v4030)
   t55 = (v4045 >> 0x3c)
   t56 = (v4054 >> 0x18)
   t57 = zext<?>(v4067)
   t58 = (v4060 >> (zext<64>(extract<7:0>(v4047)) & 0x3f))
   t59 = (v4070 ^ v4041)
   t60 = (v4077 * v4030)
   t61 = (v4026 ^ v4084)
   t62 = (v4097 ^ v4088)
   t63 = (v4108 ^ v4106)
   t64 = (v4121 * v4106)
   t65 = (v4132 >> 0x3c)
   t66 = (v4141 >> 0x18)
   t67 = zext<?>(v4156)
   t68 = (v4149 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t69 = (v4159 ^ v4128)
   t70 = (v4166 * v4106)
   t71 = (v4173 ^ v4095)
   t72 = (v4195 ^ v4188)
   t73 = (v4197 | v4099)
   t74 = concat(0x0, ((v4231 == 1) ? 0x1 : 0x0))
   t75 = (v4237 ^ v4235)
   t76 = (v4239 * v4235)
   t77 = (v4250 >> 0x3c)
   t78 = (v4259 >> 0x18)
   t79 = zext<?>(v4270)
   t80 = (v4263 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t81 = (v4273 ^ v4246)
   t82 = (v4280 * v4235)
   t83 = (v4287 ^ v4095)
   t84 = concat(0x0, ((v4320 == 1) ? 0x1 : 0x0))
   t85 = (v4733 | v3548)
   t86 = (v4740 | v3439)
   t87 = (v4806 * v4799)
   t88 = (v4812 + v4808)
   t89 = (v4953 - v4906)
   t90 = zext<?>(v4970)
   t91 = zext<?>(v5029)
   t92 = (v4971 + v4904)
   t93 = (v5128 & v5130)
   t94 = (v5139 + 0x6)
   t95 = (v5141 & v5130)
   t96 = (v5156 >> 0x22)
   t97 = concat(0x0, (((~(v5178) & ~(v5182)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5207)
   t99 = zext<?>(v5210)
  t100 = (v5211 << 0x22)
  t101 = (v5219 | v5149)
  t102 = (v5233 - v5226)
  t103 = concat(v4941, v4942, v4943, v4944, v5334, v5335, v5336, v5337)
  t104 = (v5408 + v4904)
  t105 = (v5921 ^ v5919)
  t106 = (v5923 * v5919)
  t107 = (v5934 >> 0x3c)
  t108 = concat(extract<63:8>(v5930), 0x20)
  t109 = (v5943 >> 0x20)
  t110 = zext<?>(v5956)
  t111 = (v5949 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
  t112 = (v5959 ^ v5945)
  t113 = (v5982 * v5919)
  t114 = (v5989 ^ v3301)
  t115 = concat(extract<63:8>(v5957), 0xd0)
  t116 = (v6073 + v5993)
  t117 = (v6075 * v3566)
  t118 = (v6087 - v6083)
  t119 = (v6066 - v6101)
  t120 = (v6117 + v6109)
  t121 = (v6133 ^ v6131)
  t122 = (v6135 * v6131)
  t123 = (v6146 >> 0x3c)
  t124 = concat(extract<63:8>(v6142), 0xd8)
  t125 = (v6155 >> 0x18)
  t126 = zext<?>(v6168)
  t127 = (v6161 >> (zext<64>(extract<7:0>(v6148)) & 0x3f))
  t128 = (v6171 ^ v6157)
  t129 = (v6186 * v6131)
  t130 = (v6193 ^ v4095)
  t131 = (v6215 - v6178)
  t132 = (v6229 - v6178)
  t133 = (v6293 + v6239)
  t134 = (v6348 - v6178)
  t135 = (v6374 - v6340)
  t136 = (v6396 + v6388)
  t137 = (v6340 + v4839)
  t138 = (v6422 + v6414)
  t139 = (v6461 + v6463)
  t140 = (v6465 + 0x8)
  t141 = (v6473 & v6481)
  t142 = zext<?>(v6500)
  t143 = (v6501 << 0x22)
  t144 = (v6522 + v6483)
  t145 = (v6539 * v4921)
  t146 = (v6545 | v6547)
  t147 = (v6541 + v6547)
  t148 = (v6556 - v6549)
  t149 = zext<?>(v6570)
  t150 = (v6571 + v6560)
  t151 = zext<?>(v6575)
  t152 = (v6573 - v6576)
  t153 = (v6648 & v6650)
  t154 = (v6558 & v6650)
  t155 = (v6568 & v6650)
  t156 = (v6583 & v6650)
  t157 = (v6680 >> 0x29)
  t158 = (v6541 >> 0x29)
  t159 = zext<?>(v6696)
  t160 = zext<?>(v6699)
  t161 = concat(0x0, (((~(v6716) & ~(v6720)) == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, (((~(v6733) & ~(v6737)) == 1) ? 0x1 : 0x0))
  t163 = (v6585 & v6741)
  t164 = zext<?>(v6758)
  t165 = zext<?>(v6767)
  t166 = zext<?>(v6784)
  t167 = zext<?>(v6793)
  t168 = (v6794 << 0x29)
  t169 = (v6802 + v6743)
  t170 = (v6922 - v6920)
  t171 = (v6984 + v6920)
  t172 = (v6571 - v7009)
  t173 = (v7042 * v7044)
  t174 = (v7050 * v7046)
  t175 = (v7056 * v7046)
  t176 = (v7062 - v7044)
  t177 = (v7072 + v7064)
  t178 = (v7112 + v5875)
  t179 = (v7052 + v7044)
  t180 = (v7275 + v4891)
  t181 = (v7310 + v7269)
  t182 = (v7335 - v7337)
  t183 = (v7347 + v7337)
  t184 = (v7333 - v7383)
  t185 = (v7418 * v7420)
  t186 = (v7426 * v7420)
  t187 = (v7420 * v7432)
  t188 = (v7438 * v7434)
  t189 = (v7444 * v7434)
  t190 = (v7440 + v7432)
  t191 = (v7458 - v7432)
  t192 = (v7460 + v7446)
  t193 = (v7432 * v7498)
  t194 = (v7500 + v7490)
  t195 = (v7698 + v6197)
  t196 = (v7680 + v5993)
  t197 = (v7855 + v7428)
  t198 = (v7877 + v7869)
  t199 = (v7899 + v7891)
  t200 = (v7921 + v7913)
  t201 = (v7943 + v7935)
  t202 = (v7422 + v7573)
  t203 = (v8005 + v7997)
  t204 = (v8007 + v6436)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<31:0>(v3172)
  t290 = extract<31:0>(v3247)
  t291 = extract<63:56>(v3157)
  t292 = extract<55:48>(v3157)
  t293 = extract<47:40>(v3157)
  t294 = extract<39:32>(v3157)
  t295 = extract<31:24>(v3157)
  t296 = extract<23:16>(v3157)
  t297 = extract<15:8>(v3157)
  t298 = extract<31:0>(v3362)
  t299 = extract<63:56>(v3301)
  t300 = extract<55:48>(v3301)
  t301 = extract<47:40>(v3301)
  t302 = extract<39:32>(v3301)
  t303 = extract<31:24>(v3301)
  t304 = extract<23:16>(v3301)
  t305 = extract<15:8>(v3301)
  t306 = extract<31:0>(v3485)
  t307 = (v3524 - v3531)
  t308 = (extract<31:0>(v3563) & extract<31:0>(v3466))
  t309 = extract<63:56>(v3566)
  t310 = extract<55:48>(v3566)
  t311 = extract<47:40>(v3566)
  t312 = extract<39:32>(v3566)
  t313 = extract<31:24>(v3565)
  t314 = extract<23:16>(v3565)
  t315 = extract<15:8>(v3565)
  t316 = extract<31:0>(v3974)
  t317 = extract<31:0>(v4047)
  t318 = extract<63:56>(v3959)
  t319 = extract<55:48>(v3959)
  t320 = extract<47:40>(v3959)
  t321 = extract<39:32>(v3959)
  t322 = extract<31:24>(v3959)
  t323 = extract<23:16>(v3959)
  t324 = extract<15:8>(v3959)
  t325 = extract<31:0>(v4134)
  t326 = extract<63:56>(v4095)
  t327 = extract<55:48>(v4095)
  t328 = extract<47:40>(v4095)
  t329 = extract<39:32>(v4095)
  t330 = extract<31:24>(v4095)
  t331 = extract<23:16>(v4095)
  t332 = extract<15:8>(v4095)
  t333 = extract<31:0>(v4252)
  t334 = (v4298 - v4305)
  t335 = extract<63:56>(v4852)
  t336 = extract<55:48>(v4852)
  t337 = extract<47:40>(v4852)
  t338 = extract<39:32>(v4852)
  t339 = extract<31:24>(v4852)
  t340 = extract<23:16>(v4852)
  t341 = extract<15:8>(v4852)
  t342 = extract<63:56>(v4878)
  t343 = extract<55:48>(v4878)
  t344 = extract<47:40>(v4878)
  t345 = extract<39:32>(v4878)
  t346 = extract<31:24>(v4878)
  t347 = extract<23:16>(v4878)
  t348 = extract<15:8>(v4878)
  t349 = extract<63:56>(v4891)
  t350 = extract<55:48>(v4891)
  t351 = extract<47:40>(v4891)
  t352 = extract<39:32>(v4891)
  t353 = extract<31:24>(v4891)
  t354 = extract<23:16>(v4891)
  t355 = extract<15:8>(v4891)
  t356 = extract<63:56>(v4908)
  t357 = extract<55:48>(v4908)
  t358 = extract<47:40>(v4908)
  t359 = extract<39:32>(v4908)
  t360 = extract<31:24>(v4908)
  t361 = extract<23:16>(v4908)
  t362 = extract<15:8>(v4908)
  t363 = extract<63:56>(v4921)
  t364 = extract<55:48>(v4921)
  t365 = extract<47:40>(v4921)
  t366 = extract<39:32>(v4921)
  t367 = extract<31:24>(v4921)
  t368 = extract<23:16>(v4921)
  t369 = extract<15:8>(v4921)
  t370 = extract<63:56>(v4906)
  t371 = extract<55:48>(v4906)
  t372 = extract<47:40>(v4906)
  t373 = extract<39:32>(v4906)
  t374 = extract<31:24>(v4906)
  t375 = extract<23:16>(v4906)
  t376 = extract<15:8>(v4906)
  t377 = extract<15:0>(v4906)
  t378 = zext<?>(v4969)
  t379 = zext<?>(v5028)
  t380 = extract<63:56>(v5030)
  t381 = extract<55:48>(v5030)
  t382 = extract<47:40>(v5030)
  t383 = extract<39:32>(v5030)
  t384 = extract<31:24>(v5029)
  t385 = extract<23:16>(v5029)
  t386 = extract<63:56>(v5087)
  t387 = extract<55:48>(v5087)
  t388 = extract<47:40>(v5087)
  t389 = extract<39:32>(v5087)
  t390 = extract<31:24>(v5087)
  t391 = extract<23:16>(v5087)
  t392 = extract<15:8>(v5087)
  t393 = extract<63:56>(v4904)
  t394 = extract<55:48>(v4904)
  t395 = extract<47:40>(v4904)
  t396 = extract<39:32>(v4904)
  t397 = extract<31:24>(v4904)
  t398 = extract<23:16>(v4904)
  t399 = extract<15:8>(v4904)
  t400 = extract<63:56>(v4971)
  t401 = extract<55:48>(v4971)
  t402 = extract<47:40>(v4971)
  t403 = extract<39:32>(v4971)
  t404 = extract<31:24>(v4970)
  t405 = extract<23:16>(v4970)
  t406 = extract<63:56>(v5158)
  t407 = extract<55:48>(v5158)
  t408 = extract<47:40>(v5158)
  t409 = extract<39:32>(v5158)
  t410 = extract<31:24>(v5158)
  t411 = extract<23:16>(v5158)
  t412 = extract<15:8>(v5158)
  t413 = (v4971 - v5132)
  t414 = (v5149 - v5132)
  t415 = extract<31:0>(v5186)
  t416 = ((v5207 + extract<31:0>(v5158)) + zext<?>(v5201))
  t417 = extract<31:0>(v5936)
  t418 = extract<63:56>(v5993)
  t419 = extract<55:48>(v5993)
  t420 = extract<47:40>(v5993)
  t421 = extract<39:32>(v5993)
  t422 = extract<31:24>(v5993)
  t423 = extract<23:16>(v5993)
  t424 = extract<15:8>(v5993)
  t425 = extract<31:0>(v6148)
  t426 = extract<63:56>(v6197)
  t427 = extract<55:48>(v6197)
  t428 = extract<47:40>(v6197)
  t429 = extract<39:32>(v6197)
  t430 = extract<31:24>(v6197)
  t431 = extract<23:16>(v6197)
  t432 = extract<15:8>(v6197)
  t433 = extract<63:56>(v6436)
  t434 = extract<55:48>(v6436)
  t435 = extract<47:40>(v6436)
  t436 = extract<39:32>(v6436)
  t437 = extract<31:24>(v6436)
  t438 = extract<23:16>(v6436)
  t439 = extract<15:8>(v6436)
  t440 = (v6483 - 0x8)
  t441 = ((extract<31:0>(v6498) + extract<31:0>(v5158)) + zext<?>(v6492))
  t442 = extract<31:0>((0x1 + v6541))
  t443 = (extract<31:0>(v6560) & v6570)
  t444 = extract<31:0>(v6689)
  t445 = (v6696 | extract<31:0>(v6682))
  t446 = (v6652 - v6659)
  t447 = (v6666 - v6659)
  t448 = (v6673 - v6743)
  t449 = ((extract<31:0>(v6739) + v6699) + zext<?>(v6752))
  t450 = (extract<31:0>(v6689) + extract<31:0>(v6682))
  t451 = (v6673 - v6571)
  t452 = ((v6767 + extract<31:0>(v6722)) + zext<?>(v6778))
  t453 = (v6784 - v6758)
  t454 = extract<63:56>(v6883)
  t455 = extract<55:48>(v6883)
  t456 = extract<47:40>(v6883)
  t457 = extract<39:32>(v6883)
  t458 = extract<31:24>(v6883)
  t459 = extract<23:16>(v6883)
  t460 = extract<15:8>(v6883)
  t461 = extract<63:56>(v6988)
  t462 = extract<55:48>(v6988)
  t463 = extract<47:40>(v6988)
  t464 = extract<39:32>(v6988)
  t465 = extract<31:24>(v6988)
  t466 = extract<23:16>(v6988)
  t467 = extract<15:8>(v6988)
  t468 = extract<63:56>(v7023)
  t469 = extract<55:48>(v7023)
  t470 = extract<47:40>(v7023)
  t471 = extract<39:32>(v7023)
  t472 = extract<31:24>(v7023)
  t473 = extract<23:16>(v7023)
  t474 = extract<15:8>(v7023)
  t475 = extract<63:56>(v7246)
  t476 = extract<55:48>(v7246)
  t477 = extract<47:40>(v7246)
  t478 = extract<39:32>(v7246)
  t479 = extract<31:24>(v7246)
  t480 = extract<23:16>(v7246)
  t481 = extract<15:8>(v7246)
  t482 = extract<63:56>(v7314)
  t483 = extract<55:48>(v7314)
  t484 = extract<47:40>(v7314)
  t485 = extract<39:32>(v7314)
  t486 = extract<31:24>(v7314)
  t487 = extract<23:16>(v7314)
  t488 = extract<15:8>(v7314)
  t489 = extract<63:56>(v7351)
  t490 = extract<55:48>(v7351)
  t491 = extract<47:40>(v7351)
  t492 = extract<39:32>(v7351)
  t493 = extract<31:24>(v7351)
  t494 = extract<23:16>(v7351)
  t495 = extract<15:8>(v7351)
  t496 = extract<63:56>(v7397)
  t497 = extract<55:48>(v7397)
  t498 = extract<47:40>(v7397)
  t499 = extract<39:32>(v7397)
  t500 = extract<31:24>(v7397)
  t501 = extract<23:16>(v7397)
  t502 = extract<15:8>(v7397)
  t503 = extract<63:56>(v7538)
  t504 = extract<55:48>(v7538)
  t505 = extract<47:40>(v7538)
  t506 = extract<39:32>(v7538)
  t507 = extract<31:24>(v7538)
  t508 = extract<23:16>(v7538)
  t509 = extract<15:8>(v7538)
  t510 = extract<63:56>(v7836)
  t511 = extract<55:48>(v7836)
  t512 = extract<47:40>(v7836)
  t513 = extract<39:32>(v7836)
  t514 = extract<31:24>(v7836)
  t515 = extract<23:16>(v7836)
  t516 = extract<15:8>(v7836)
  t517 = extract<7:0>(v8081)
  t518 = (0x2 * extract<7:0>(v8081))
  t519 = (0x3 * extract<7:0>(v8081))
  t520 = (0x4 * extract<7:0>(v8081))
  t521 = (0x5 * extract<7:0>(v8081))
  t522 = (0x6 * extract<7:0>(v8081))
  t523 = (0x7 * extract<7:0>(v8081))
  t524 = (0x8 * extract<7:0>(v8081))
  t525 = (0x9 * extract<7:0>(v8081))
  t526 = (0xa * extract<7:0>(v8081))
  t527 = (0xb * extract<7:0>(v8081))
  t528 = (0xc * extract<7:0>(v8081))
  t529 = (0xd * extract<7:0>(v8081))
  t530 = (0xe * extract<7:0>(v8081))
  t531 = (0xf * extract<7:0>(v8081))
  t532 = (0x10 * extract<7:0>(v8081))
  t533 = (0x11 * extract<7:0>(v8081))
  t534 = (0x12 * extract<7:0>(v8081))
  t535 = (0x13 * extract<7:0>(v8081))
  t536 = (0x14 * extract<7:0>(v8081))
  t537 = (0x15 * extract<7:0>(v8081))
  t538 = (0x16 * extract<7:0>(v8081))
  t539 = (0x17 * extract<7:0>(v8081))
  t540 = (0x18 * extract<7:0>(v8081))
  t541 = (0x19 * extract<7:0>(v8081))
  t542 = (0x1a * extract<7:0>(v8081))
  t543 = (0x1b * extract<7:0>(v8081))
  t544 = (0x1c * extract<7:0>(v8081))
  t545 = (0x1d * extract<7:0>(v8081))
  t546 = (0x1e * extract<7:0>(v8081))
  t547 = (0x1f * extract<7:0>(v8081))
  t548 = (0x20 * extract<7:0>(v8081))
  t549 = (0x21 * extract<7:0>(v8081))
  t550 = (0x22 * extract<7:0>(v8081))
  t551 = (0x23 * extract<7:0>(v8081))
  t552 = (0x24 * extract<7:0>(v8081))
  t553 = (0x25 * extract<7:0>(v8081))
  t554 = (0x26 * extract<7:0>(v8081))
  t555 = (0x27 * extract<7:0>(v8081))
  t556 = (0x28 * extract<7:0>(v8081))
  t557 = (0x29 * extract<7:0>(v8081))
  t558 = (0x2a * extract<7:0>(v8081))
  t559 = (0x2b * extract<7:0>(v8081))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a1be44: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e1d4fa: mov rbp, rsp
    rbp = v2770;

    // 0x140e1d504: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140e1d50c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x140e1d528: mov r9, r12
    r9 = v2673;

    // 0x140e1d536: mov rcx, rdx
    rcx = v2809;

    // 0x140e1d56e: mov r12, rsi
    r12 = v2794;

    // 0x140e1d577: mov r15, rdx
    r15 = v2908;

    // 0x140e1d5ac: or rcx, r15
    rcx = v2954;

    // 0x140e1d5b3: imul rax, rcx
    rax = v2851;

    // 0x140e1d5d0: mov rdi, r9
    rdi = v2807;

    // 0x140e1d5d3: mov rax, qword ptr [r9 + 0xf0]
    rax = v2406;

    // 0x140e1d5e1: mov rcx, rax
    rcx = v3035;

    // 0x140e1d5e4: mov r9, rax
    r9 = v3035;

    // 0x140e1d5f5: mov rax, rcx
    rax = v3054;

    // 0x140e1d5fb: mov rsi, rax
    rsi = v3065;

    // 0x140e1d61d: add rax, rsi
    rax = v3070;

    // 0x140e1d630: mov rcx, qword ptr [rdi + 0x158]
    rcx = v2059;

    // 0x140e1d637: mov r10, rdi
    r10 = v3033;

    // 0x140e1d64b: mov rdx, rcx
    rdx = v3138;

    // 0x140e1d64e: mov r8, rcx
    r8 = v3138;

    // 0x140e1d651: xor rdx, rax
    rdx = t1;

    // 0x140e1d654: imul rdx, rax
    rdx = t2;

    // 0x140e1d658: mov rsi, rdx
    rsi = v3166;

    // 0x140e1d65b: shr rsi, 0x3c
    rsi = t3;

    // 0x140e1d668: mov rdi, rdx
    rdi = v3166;

    // 0x140e1d66d: shr rdi, cl
    rdi = t4;

    // 0x140e1d670: mov ecx, esi
    rcx = t5;

    // 0x140e1d672: shr rdi, cl
    rdi = t6;

    // 0x140e1d675: xor rdi, rdx
    rdi = t7;

    // 0x140e1d678: imul rdi, rax
    rdi = t8;

    // 0x140e1d67c: mov r11, rdi
    r11 = v3224;

    // 0x140e1d689: mov rdx, r8
    rdx = v3157;

    // 0x140e1d68c: xor rdx, rax
    rdx = t9;

    // 0x140e1d68f: imul rdx, rax
    rdx = t10;

    // 0x140e1d693: mov rsi, rdx
    rsi = v3241;

    // 0x140e1d696: shr rsi, 0x3c
    rsi = t11;

    // 0x140e1d69a: mov rdi, rdx
    rdi = v3241;

    // 0x140e1d69f: shr rdi, cl
    rdi = t12;

    // 0x140e1d6a2: mov ecx, esi
    rcx = t13;

    // 0x140e1d6a4: shr rdi, cl
    rdi = t14;

    // 0x140e1d6a7: xor rdi, rdx
    rdi = t15;

    // 0x140e1d6aa: imul rdi, rax
    rdi = t16;

    // 0x140e1d6bc: mov r13, rax
    r13 = v3288;

    // 0x140e1d6bf: xor rdi, r11
    rdi = t17;

    // 0x140e1d6c2: mov r14, r11
    r14 = v3228;

    // 0x140e1d6d1: xor rdx, rdi
    rdx = t18;

    // 0x140e1d6d4: setne al
    rax = t19;

    // 0x140e1d6e5: mov r11, r8
    r11 = v3157;

    // 0x140e1d6ec: mov rdi, r8
    rdi = v3157;

    // 0x140e1d6ef: xor rdi, rax
    rdi = t20;

    // 0x140e1d6f2: imul rdi, rax
    rdi = t21;

    // 0x140e1d6f6: mov rsi, rdi
    rsi = v3356;

    // 0x140e1d6f9: shr rsi, 0x3c
    rsi = t22;

    // 0x140e1d6fd: mov r8, rdi
    r8 = v3356;

    // 0x140e1d705: shr r8, cl
    r8 = t23;

    // 0x140e1d708: mov ecx, esi
    rcx = t24;

    // 0x140e1d70a: shr r8, cl
    r8 = t25;

    // 0x140e1d70d: xor r8, rdi
    r8 = t26;

    // 0x140e1d710: imul r8, rax
    r8 = t27;

    // 0x140e1d714: xor r8, r14
    r8 = t28;

    // 0x140e1d727: xor rcx, r8
    rcx = t29;

    // 0x140e1d72a: setne al
    rax = t30;

    // 0x140e1d733: or rcx, rdx
    rcx = t31;

    // 0x140e1d736: sete al
    rax = t32;

    // 0x140e1d743: mov rdi, r11
    rdi = v3334;

    // 0x140e1d746: xor rdi, rdx
    rdi = t33;

    // 0x140e1d749: imul rdi, rdx
    rdi = t34;

    // 0x140e1d74d: mov rsi, rdi
    rsi = v3479;

    // 0x140e1d750: shr rsi, 0x3c
    rsi = t35;

    // 0x140e1d754: mov r8, rdi
    r8 = v3479;

    // 0x140e1d759: shr r8, cl
    r8 = t36;

    // 0x140e1d75c: mov ecx, esi
    rcx = t37;

    // 0x140e1d75e: shr r8, cl
    r8 = t38;

    // 0x140e1d761: xor r8, rdi
    r8 = t39;

    // 0x140e1d764: imul r8, rdx
    r8 = t40;

    // 0x140e1d768: xor r8, r14
    r8 = t41;

    // 0x140e1d77a: setne dl
    rdx = t42;

    // 0x140e1d786: sete cl
    rcx = t43;

    // 0x140e1d789: and ecx, eax
    rcx = t44;

    // 0x140e1d799: mov rsi, r9
    rsi = v3052;

    // 0x140e1d79c: xor rsi, rdx
    rsi = v3584;

    // 0x140e1d7a3: mov rdi, rsi
    rdi = v3595;

    // 0x140e1d7b3: mov rax, rsi
    rax = v3595;

    // 0x140e1d7d1: mov rsi, r9
    rsi = v3052;

    // 0x140e1d7d4: xor rsi, rdx
    rsi = v3656;

    // 0x140e1d7db: mov rdi, rsi
    rdi = v3667;

    // 0x140e1d7e2: mov r8, rsi
    r8 = v3667;

    // 0x140e1d7f9: mov r11, r8
    r11 = v3707;

    // 0x140e1d813: mov rsi, r9
    rsi = v3052;

    // 0x140e1d81d: xor rsi, rax
    rsi = v3729;

    // 0x140e1d824: mov rdi, rsi
    rdi = v3751;

    // 0x140e1d82b: mov r8, rsi
    r8 = v3751;

    // 0x140e1d859: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2929;

    // 0x140e1d875: mov r8, r9
    r8 = v3052;

    // 0x140e1d878: xor r8, rdx
    r8 = v3850;

    // 0x140e1d87f: mov rdi, r8
    rdi = v3861;

    // 0x140e1d886: mov r9, r8
    r9 = v3861;

    // 0x140e1d8be: mov rax, qword ptr [r10 + 0x88]
    rax = v2058;

    // 0x140e1d8cf: mov rdi, rax
    rdi = v3953;

    // 0x140e1d8d2: mov rsi, rax
    rsi = v3953;

    // 0x140e1d8d5: xor rdi, rdx
    rdi = t45;

    // 0x140e1d8d8: imul rdi, rdx
    rdi = t46;

    // 0x140e1d8dc: mov r8, rdi
    r8 = v3968;

    // 0x140e1d8df: shr r8, 0x3c
    r8 = t47;

    // 0x140e1d8ec: mov rax, rdi
    rax = v3968;

    // 0x140e1d8f1: shr rax, cl
    rax = t48;

    // 0x140e1d8f4: mov ecx, r8d
    rcx = t49;

    // 0x140e1d8f7: shr rax, cl
    rax = t50;

    // 0x140e1d8fa: xor rax, rdi
    rax = t51;

    // 0x140e1d8fd: imul rax, rdx
    rax = t52;

    // 0x140e1d90b: mov r8, rsi
    r8 = v3959;

    // 0x140e1d90e: xor r8, r10
    r8 = t53;

    // 0x140e1d911: imul r8, r10
    r8 = t54;

    // 0x140e1d915: mov rdx, r8
    rdx = v4041;

    // 0x140e1d918: shr rdx, 0x3c
    rdx = t55;

    // 0x140e1d91c: mov r9, r8
    r9 = v4041;

    // 0x140e1d923: shr r9, cl
    r9 = t56;

    // 0x140e1d926: mov ecx, edx
    rcx = t57;

    // 0x140e1d928: shr r9, cl
    r9 = t58;

    // 0x140e1d92b: xor r9, r8
    r9 = t59;

    // 0x140e1d92e: imul r9, r10
    r9 = t60;

    // 0x140e1d932: xor rax, r9
    rax = t61;

    // 0x140e1d935: mov r10, r9
    r10 = v4084;

    // 0x140e1d942: xor r9, rax
    r9 = t62;

    // 0x140e1d94f: mov rdx, rsi
    rdx = v3959;

    // 0x140e1d959: xor rdx, rax
    rdx = t63;

    // 0x140e1d95c: imul rdx, rax
    rdx = t64;

    // 0x140e1d960: mov r8, rdx
    r8 = v4128;

    // 0x140e1d963: shr r8, 0x3c
    r8 = t65;

    // 0x140e1d967: mov rbx, rdx
    rbx = v4128;

    // 0x140e1d970: shr rbx, cl
    rbx = t66;

    // 0x140e1d973: mov ecx, r8d
    rcx = t67;

    // 0x140e1d976: shr rbx, cl
    rbx = t68;

    // 0x140e1d979: xor rbx, rdx
    rbx = t69;

    // 0x140e1d97c: imul rbx, rax
    rbx = t70;

    // 0x140e1d987: xor rbx, r10
    rbx = t71;

    // 0x140e1d994: xor rax, rbx
    rax = t72;

    // 0x140e1d99a: mov rdx, r15
    rdx = v2910;

    // 0x140e1d9a4: or rax, r9
    rax = t73;

    // 0x140e1d9a7: sete r15b
    r15 = t74;

    // 0x140e1d9b5: mov r9, rsi
    r9 = v3959;

    // 0x140e1d9b8: xor r9, rax
    r9 = t75;

    // 0x140e1d9bb: imul r9, rax
    r9 = t76;

    // 0x140e1d9bf: mov r8, r9
    r8 = v4246;

    // 0x140e1d9c2: shr r8, 0x3c
    r8 = t77;

    // 0x140e1d9c6: mov rbx, r9
    rbx = v4246;

    // 0x140e1d9cb: shr rbx, cl
    rbx = t78;

    // 0x140e1d9ce: mov ecx, r8d
    rcx = t79;

    // 0x140e1d9d1: shr rbx, cl
    rbx = t80;

    // 0x140e1d9d4: xor rbx, r9
    rbx = t81;

    // 0x140e1d9d7: imul rbx, rax
    rbx = t82;

    // 0x140e1d9de: xor rbx, r10
    rbx = t83;

    // 0x140e1d9f1: sete r14b
    r14 = t84;

    // 0x140e1d9ff: mov r8, r13
    r8 = v3292;

    // 0x140e1da02: xor r8, rax
    r8 = v4324;

    // 0x140e1da09: mov r9, r8
    r9 = v4335;

    // 0x140e1da1b: mov rbx, r8
    rbx = v4335;

    // 0x140e1da48: mov r8, r13
    r8 = v3292;

    // 0x140e1da4b: xor r8, rax
    r8 = v4416;

    // 0x140e1da52: mov r9, r8
    r9 = v4427;

    // 0x140e1da59: mov r15, r8
    r15 = v4427;

    // 0x140e1da88: mov r9, r13
    r9 = v3292;

    // 0x140e1da8b: mov r10, r13
    r10 = v3292;

    // 0x140e1da95: xor r9, r8
    r9 = v4487;

    // 0x140e1da9c: mov r13, r9
    r13 = v4511;

    // 0x140e1daa3: mov r15, r9
    r15 = v4511;

    // 0x140e1dacf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3037;

    // 0x140e1dae6: mov r9, r10
    r9 = v4491;

    // 0x140e1dae9: xor r9, rdi
    r9 = v4595;

    // 0x140e1daf0: mov r15, r9
    r15 = v4606;

    // 0x140e1daf7: mov r13, r9
    r13 = v4606;

    // 0x140e1db2b: mov rdx, rcx
    rdx = v4680;

    // 0x140e1db48: or rax, rsi
    rax = v4713;

    // 0x140e1db4b: or rax, qword ptr [rbp - 0x20]
    rax = v3319;

    // 0x140e1db4f: or rax, qword ptr [rbp - 0x40]
    rax = t85;

    // 0x140e1db53: or rax, qword ptr [rbp - 0x48]
    rax = t86;

    // 0x140e1db5f: or rdx, rcx
    rdx = v4754;

    // 0x140e1db69: or rax, qword ptr [rbp - 0x28]
    rax = v4747;

    // 0x140e1db6d: or rax, r14
    rax = v4785;

    // 0x140e1db70: or rax, rdx
    rax = v4792;

    // 0x140e1db7d: imul rcx, rax
    rcx = t87;

    // 0x140e1db8b: add rax, rcx
    rax = t88;

    // 0x140e1db8e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3033;

    // 0x140e1dba4: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x140e1dbab: mov rax, qword ptr [rdx + 0x30]
    rax = v2050;

    // 0x140e1dbb6: mov rax, qword ptr [rdx + 0xc0]
    rax = v2390;

    // 0x140e1dbc4: mov rax, qword ptr [rdx + 0xe8]
    rax = v2051;

    // 0x140e1dbd2: mov rax, qword ptr [rdx + 0xf8]
    rax = v2053;

    // 0x140e1dbe0: mov rsi, qword ptr [rdx + 0x100]
    rsi = v2055;

    // 0x140e1dbe7: mov rax, qword ptr [rdx + 0x120]
    rax = v2057;

    // 0x140e1dbee: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x140e1dbfc: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x140e1dc0a: mov r13, qword ptr [rdx + 8]
    r13 = v2048;

    // 0x140e1dc18: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2997;

    // 0x140e1dc27: mov rcx, r11
    rcx = v4951;

    // 0x140e1dc2a: sub rcx, rax
    rcx = t89;

    // 0x140e1dc2d: mov r15, qword ptr [rbp - 0x60]
    r15 = v2967;

    // 0x140e1dc31: imul rcx, r15
    rcx = v4955;

    // 0x140e1dc35: movzx r8d, word ptr [rcx + rax]
    r8 = t90;

    // 0x140e1dc47: mov r10, qword ptr [rbp - 0x70]
    r10 = v2809;

    // 0x140e1dc4b: mov rcx, r10
    rcx = v4982;

    // 0x140e1dc5e: imul rdx, r15
    rdx = v4996;

    // 0x140e1dc62: mov r14, qword ptr [rbp - 0x68]
    r14 = v2792;

    // 0x140e1dc76: movzx r9d, word ptr [rcx + rax]
    r9 = t91;

    // 0x140e1dc82: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3566;

    // 0x140e1dc86: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3100;

    // 0x140e1dca6: sub rax, rdx
    rax = v5064;

    // 0x140e1dcb0: add r13, rax
    r13 = v4934;

    // 0x140e1dcc2: lea rax, [r8 + rsi]
    rax = t92;

    // 0x140e1dcd0: and rax, rdi
    rax = t93;

    // 0x140e1dcd3: lea rcx, [r8 + rsi]
    rcx = t92;

    // 0x140e1dcd7: add rcx, 6
    rcx = t94;

    // 0x140e1dcdb: and rcx, rdi
    rcx = t95;

    // 0x140e1dcde: mov rdi, rsi
    rdi = v4904;

    // 0x140e1dce1: shr rdi, 0x22
    rdi = t96;

    // 0x140e1dcf4: seta dl
    rdx = t97;

    // 0x140e1dd01: mov eax, edx
    rax = t98;

    // 0x140e1dd03: adc eax, edi
    rax = t99;

    // 0x140e1dd05: shl rax, 0x22
    rax = t100;

    // 0x140e1dd09: or rax, rcx
    rax = t101;

    // 0x140e1dd0c: mov rcx, r11
    rcx = v4951;

    // 0x140e1dd0f: sub rcx, rax
    rcx = t102;

    // 0x140e1dd12: imul rcx, r15
    rcx = v5235;

    // 0x140e1dd28: mov rdi, r10
    rdi = v4982;

    // 0x140e1dd2b: mov rcx, r10
    rcx = v4982;

    // 0x140e1dd3e: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2876;

    // 0x140e1dd45: mov r8, qword ptr [rbp - 0x30]
    r8 = v3037;

    // 0x140e1dd49: or rcx, r8
    rcx = v5283;

    // 0x140e1dd4c: imul rdx, rcx
    rdx = v5275;

    // 0x140e1dd72: mov rax, r14
    rax = v5008;

    // 0x140e1dd75: mov rdx, r14
    rdx = v5008;

    // 0x140e1dd88: mov r14, r10
    r14 = v4982;

    // 0x140e1dd91: mov r11, rax
    r11 = v5340;

    // 0x140e1ddd4: imul r13, rcx
    r13 = v5443;

    // 0x140e1de17: mov r14, r12
    r14 = v2898;

    // 0x140e1de24: mov r11, qword ptr [rbp - 0x10]
    r11 = v2929;

    // 0x140e1de2c: sub rcx, r9
    rcx = v5527;

    // 0x140e1de3c: mov r10, qword ptr [rbp - 0x58]
    r10 = v2910;

    // 0x140e1de44: add rdx, r9
    rdx = v5537;

    // 0x140e1de47: lea rcx, [rdx + rbp]
    rcx = v2782;

    // 0x140e1de59: mov rcx, qword ptr [rdx + rcx]
    rcx = t103;

    // 0x140e1de72: sub rdi, rcx
    rdi = v5400;

    // 0x140e1de79: add r15, qword ptr [rbp - 0x20]
    r15 = t104;

    // 0x140e1de7d: sub r15, rcx
    r15 = v5634;

    // 0x140e1de80: add rsi, rcx
    rsi = v5433;

    // 0x140e1de83: sub r15, rdi
    r15 = v5642;

    // 0x140e1de86: add rsi, rdi
    rsi = v5650;

    // 0x140e1de8d: mov r12, r8
    r12 = v5285;

    // 0x140e1de90: add rsi, r15
    rsi = v5666;

    // 0x140e1de9d: mov r10, qword ptr [rbp - 0x98]
    r10 = v3100;

    // 0x140e1dea7: add rcx, rcx
    rcx = v5692;

    // 0x140e1deb4: lea rax, [r10 + rdx]
    rax = v5707;

    // 0x140e1deb8: mov r9, rax
    r9 = v5709;

    // 0x140e1debb: sub rax, rcx
    rax = v5709;

    // 0x140e1dec5: mov rcx, r10
    rcx = v5690;

    // 0x140e1dede: mov rcx, r10
    rcx = v5690;

    // 0x140e1df2e: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3292;

    // 0x140e1df35: mov r14, r11
    r14 = v5871;

    // 0x140e1df3f: mov r8, rdi
    r8 = v5825;

    // 0x140e1df46: sub r14, rax
    r14 = v5875;

    // 0x140e1df57: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3157;

    // 0x140e1df5b: xor rcx, r9
    rcx = t105;

    // 0x140e1df5e: imul rcx, r9
    rcx = t106;

    // 0x140e1df62: mov rdx, rcx
    rdx = v5930;

    // 0x140e1df65: shr rdx, 0x3c
    rdx = t107;

    // 0x140e1df69: mov rdi, rcx
    rdi = v5930;

    // 0x140e1df6c: mov r10, rcx
    r10 = v5930;

    // 0x140e1df6f: mov cl, byte ptr [rbp - 4]
    rcx = t108;

    // 0x140e1df72: shr rdi, cl
    rdi = t109;

    // 0x140e1df75: mov ecx, edx
    rcx = t110;

    // 0x140e1df77: shr rdi, cl
    rdi = t111;

    // 0x140e1df7a: add rax, r8
    rax = v5894;

    // 0x140e1df7d: add r14, rax
    r14 = v5966;

    // 0x140e1df80: xor rdi, r10
    rdi = t112;

    // 0x140e1df83: imul rdi, r9
    rdi = t113;

    // 0x140e1df87: xor rdi, qword ptr [rbp - 0x80]
    rdi = t114;

    // 0x140e1df99: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3052;

    // 0x140e1dfa0: xor r9, rax
    r9 = v6011;

    // 0x140e1dfa7: mov rdx, r9
    rdx = v6022;

    // 0x140e1dfae: mov r12, r9
    r12 = v6022;

    // 0x140e1dfb1: mov cl, byte ptr [rbp - 3]
    rcx = t115;

    // 0x140e1dfd4: add rax, rdi
    rax = t116;

    // 0x140e1dfd7: imul rax, qword ptr [rbp - 0x50]
    rax = t117;

    // 0x140e1dfe6: sub r9, rax
    r9 = t118;

    // 0x140e1dff1: add r9, rax
    r9 = v6083;

    // 0x140e1dff4: sub r12, r9
    r12 = t119;

    // 0x140e1e001: add rax, r12
    rax = t120;

    // 0x140e1e013: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3959;

    // 0x140e1e01a: xor rcx, r10
    rcx = t121;

    // 0x140e1e01d: imul rcx, r10
    rcx = t122;

    // 0x140e1e021: mov rdx, rcx
    rdx = v6142;

    // 0x140e1e024: shr rdx, 0x3c
    rdx = t123;

    // 0x140e1e028: mov r8, rcx
    r8 = v6142;

    // 0x140e1e02b: mov rdi, rcx
    rdi = v6142;

    // 0x140e1e02e: mov cl, byte ptr [rbp - 2]
    rcx = t124;

    // 0x140e1e031: shr r8, cl
    r8 = t125;

    // 0x140e1e034: mov ecx, edx
    rcx = t126;

    // 0x140e1e036: shr r8, cl
    r8 = t127;

    // 0x140e1e039: add rax, r9
    rax = v6101;

    // 0x140e1e03c: xor r8, rdi
    r8 = t128;

    // 0x140e1e03f: imul r8, r10
    r8 = t129;

    // 0x140e1e043: xor r8, qword ptr [rbp - 0x128]
    r8 = t130;

    // 0x140e1e05b: sub r10, rax
    r10 = t131;

    // 0x140e1e063: mov rdi, r8
    rdi = v6197;

    // 0x140e1e066: sub rdi, rax
    rdi = t132;

    // 0x140e1e069: sub rdi, r10
    rdi = v6231;

    // 0x140e1e076: mov rcx, r11
    rcx = v5871;

    // 0x140e1e079: xor rcx, r13
    rcx = v6247;

    // 0x140e1e080: mov rdx, rcx
    rdx = v6258;

    // 0x140e1e087: mov r9, rcx
    r9 = v6258;

    // 0x140e1e08a: mov r8, rcx
    r8 = v6258;

    // 0x140e1e095: shr r9, cl
    r9 = v6277;

    // 0x140e1e0a2: add rcx, rdi
    rcx = t133;

    // 0x140e1e0b3: mov r12, qword ptr [rbp - 0x90]
    r12 = v4387;

    // 0x140e1e0c2: add rdx, rax
    rdx = v6178;

    // 0x140e1e0c5: mov rdi, r9
    rdi = v6314;

    // 0x140e1e0c8: sub rdi, rax
    rdi = t134;

    // 0x140e1e0cb: sub rdi, r10
    rdi = v6350;

    // 0x140e1e0ce: sub rdi, rcx
    rdi = v6358;

    // 0x140e1e0db: sub rax, rdx
    rax = t135;

    // 0x140e1e0e3: sub rdi, rax
    rdi = v6366;

    // 0x140e1e0f0: add rcx, rdi
    rcx = t136;

    // 0x140e1e0f3: add rdx, qword ptr [rbp - 0x40]
    rdx = t137;

    // 0x140e1e0f7: add rdx, rax
    rdx = v6406;

    // 0x140e1e104: add rax, rdx
    rax = t138;

    // 0x140e1e10f: add rax, rcx
    rax = v6424;

    // 0x140e1e128: mov rax, qword ptr [rbp - 0x38]
    rax = v4971;

    // 0x140e1e12c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4904;

    // 0x140e1e130: add rax, rcx
    rax = t139;

    // 0x140e1e133: add rax, 8
    rax = t140;

    // 0x140e1e141: and rax, rcx
    rax = t141;

    // 0x140e1e148: mov rbx, qword ptr [rbp - 0x100]
    rbx = v5186;

    // 0x140e1e14f: adc ebx, dword ptr [rbp - 0xf8]
    rbx = t142;

    // 0x140e1e163: shl rbx, 0x22
    rbx = t143;

    // 0x140e1e167: add rbx, rax
    rbx = t144;

    // 0x140e1e178: imul r14, qword ptr [rbp - 0xc0]
    r14 = t145;

    // 0x140e1e180: mov rax, r14
    rax = v6541;

    // 0x140e1e183: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4852;

    // 0x140e1e18a: or rax, rdx
    rax = t146;

    // 0x140e1e18d: lea rdi, [r14 + rdx]
    rdi = t147;

    // 0x140e1e191: mov r9, rdi
    r9 = v6556;

    // 0x140e1e194: sub rdi, rax
    rdi = t148;

    // 0x140e1e197: mov r11, rdi
    r11 = v6560;

    // 0x140e1e19a: lea r15d, [r14 + 1]
    r15 = t149;

    // 0x140e1e19e: lea rcx, [r15 + rdi]
    rcx = t150;

    // 0x140e1e1a2: and edi, r15d
    rdi = t151;

    // 0x140e1e1a5: mov r8, rcx
    r8 = v6573;

    // 0x140e1e1a8: sub rcx, rdi
    rcx = t152;

    // 0x140e1e1ab: mov rdi, qword ptr [rbp - 0x118]
    rdi = v5068;

    // 0x140e1e1b2: add rbx, rdi
    rbx = v6529;

    // 0x140e1e1bd: mov rax, qword ptr [rbp - 0x28]
    rax = v3935;

    // 0x140e1e1c1: or rax, qword ptr [rbp - 0x18]
    rax = v4713;

    // 0x140e1e1c5: or rax, r12
    rax = v6332;

    // 0x140e1e1cc: mov r12, qword ptr [rbp - 0x120]
    r12 = v5087;

    // 0x140e1e1d3: sub r12, rbx
    r12 = v6634;

    // 0x140e1e1da: mov r13, rdx
    r13 = v6547;

    // 0x140e1e1e7: and r13, rax
    r13 = t153;

    // 0x140e1e1ea: and r9, rax
    r9 = t154;

    // 0x140e1e1ed: and r11, rax
    r11 = t155;

    // 0x140e1e1f0: and r8, rax
    r8 = t156;

    // 0x140e1e1f3: mov rax, rdx
    rax = v6547;

    // 0x140e1e1f6: shr rax, 0x29
    rax = t157;

    // 0x140e1e1fa: shr r14, 0x29
    r14 = t158;

    // 0x140e1e1fe: mov edx, r14d
    rdx = t159;

    // 0x140e1e201: or edx, eax
    rdx = t160;

    // 0x140e1e208: seta sil
    rsi = t161;

    // 0x140e1e212: seta r13b
    r13 = t162;

    // 0x140e1e220: and rcx, r9
    rcx = t163;

    // 0x140e1e226: adc r13d, edx
    r13 = t164;

    // 0x140e1e229: add r14d, eax
    r14 = t165;

    // 0x140e1e22f: adc r14d, esi
    r14 = t166;

    // 0x140e1e232: sub r14d, r13d
    r14 = t167;

    // 0x140e1e235: shl r14, 0x29
    r14 = t168;

    // 0x140e1e239: add r14, rcx
    r14 = t169;

    // 0x140e1e23c: add r14, rdi
    r14 = v6809;

    // 0x140e1e23f: sub r14, rbx
    r14 = v6817;

    // 0x140e1e242: mov rax, qword ptr [rbp - 0x98]
    rax = v3100;

    // 0x140e1e249: add rax, rbx
    rax = v6603;

    // 0x140e1e24c: add r10, rax
    r10 = v6835;

    // 0x140e1e24f: sub r14, r12
    r14 = v6825;

    // 0x140e1e252: add r10, r12
    r10 = v6644;

    // 0x140e1e255: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4767;

    // 0x140e1e260: add r10, r14
    r10 = v6869;

    // 0x140e1e263: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3033;

    // 0x140e1e26a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6436;

    // 0x140e1e27f: mov rax, qword ptr [rbp - 0x110]
    rax = v2898;

    // 0x140e1e28b: mov rdx, qword ptr [rbp - 0x140]
    rdx = v5030;

    // 0x140e1e292: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4852;

    // 0x140e1e299: sub rsi, rdx
    rsi = t170;

    // 0x140e1e2a2: mov rcx, qword ptr [rbp - 0x168]
    rcx = v2954;

    // 0x140e1e2a9: or rcx, rax
    rcx = v6941;

    // 0x140e1e2ac: mov r12, qword ptr [rbp - 0x18]
    r12 = v4713;

    // 0x140e1e2b0: or rcx, r12
    rcx = v6943;

    // 0x140e1e2b3: mov r14, qword ptr [rbp - 0x28]
    r14 = v3935;

    // 0x140e1e2b7: or rcx, r14
    rcx = v6952;

    // 0x140e1e2ba: mov r11, qword ptr [rbp - 0x90]
    r11 = v4387;

    // 0x140e1e2c1: or rcx, r11
    rcx = v6961;

    // 0x140e1e2c4: or rcx, r9
    rcx = v6970;

    // 0x140e1e2c7: imul rcx, rsi
    rcx = v6924;

    // 0x140e1e2cb: add rcx, rdx
    rcx = t171;

    // 0x140e1e2ce: mov r13, rdi
    r13 = v6881;

    // 0x140e1e2d5: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4878;

    // 0x140e1e2dc: sub r15, rcx
    r15 = t172;

    // 0x140e1e2e3: add r15, rcx
    r15 = v7009;

    // 0x140e1e2ed: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3566;

    // 0x140e1e2f1: mov r15, qword ptr [rbp - 0x58]
    r15 = v5825;

    // 0x140e1e2f5: imul rsi, r15
    rsi = t173;

    // 0x140e1e303: imul rcx, rsi
    rcx = t174;

    // 0x140e1e311: imul rdx, rsi
    rdx = t175;

    // 0x140e1e315: mov rsi, rdx
    rsi = v7058;

    // 0x140e1e318: sub rsi, r15
    rsi = t176;

    // 0x140e1e31b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4971;

    // 0x140e1e31f: add rbx, rsi
    rbx = t177;

    // 0x140e1e32c: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3052;

    // 0x140e1e337: add r10, rsi
    r10 = v7064;

    // 0x140e1e33a: add r9, rsi
    r9 = v7064;

    // 0x140e1e33d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4700;

    // 0x140e1e348: sub rdx, rbx
    rdx = v7058;

    // 0x140e1e34b: add rdx, qword ptr [rbp - 0x60]
    rdx = t178;

    // 0x140e1e34f: sub r10, rbx
    r10 = v7090;

    // 0x140e1e352: mov rsi, r10
    rsi = v7128;

    // 0x140e1e359: sub r9, rbx
    r9 = v7098;

    // 0x140e1e35c: sub r9, rsi
    r9 = v7142;

    // 0x140e1e363: mov r14, r12
    r14 = v6950;

    // 0x140e1e366: sub rdx, rsi
    rdx = v7120;

    // 0x140e1e369: add rsi, r9
    rsi = v7158;

    // 0x140e1e36c: sub rdx, r9
    rdx = v7164;

    // 0x140e1e36f: add rcx, r15
    rcx = t179;

    // 0x140e1e372: add rcx, rbx
    rcx = v7188;

    // 0x140e1e375: sub r10, rsi
    r10 = v7128;

    // 0x140e1e378: add rcx, rsi
    rcx = v7196;

    // 0x140e1e37f: sub rdx, r10
    rdx = v7180;

    // 0x140e1e382: add rcx, r10
    rcx = v7212;

    // 0x140e1e385: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v4767;

    // 0x140e1e390: add rcx, rdx
    rcx = v7232;

    // 0x140e1e3a4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5465;

    // 0x140e1e3ba: add rdx, qword ptr [rbp - 0x150]
    rdx = t180;

    // 0x140e1e3c1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2876;

    // 0x140e1e3c8: or rsi, rax
    rsi = v7287;

    // 0x140e1e3cb: or rsi, r11
    rsi = v7289;

    // 0x140e1e3ce: or rsi, rbx
    rsi = v7296;

    // 0x140e1e3d1: imul rdx, rsi
    rdx = v7279;

    // 0x140e1e3d5: add rdx, rcx
    rdx = t181;

    // 0x140e1e3df: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4904;

    // 0x140e1e3e3: mov rax, rcx
    rax = v7333;

    // 0x140e1e3e6: mov r9, qword ptr [rbp - 0x68]
    r9 = v5595;

    // 0x140e1e3ea: sub rax, r9
    rax = t182;

    // 0x140e1e3ed: imul rax, rsi
    rax = v7339;

    // 0x140e1e3f1: add rax, r9
    rax = t183;

    // 0x140e1e3fb: mov rax, qword ptr [rbp - 0x160]
    rax = v4824;

    // 0x140e1e409: mov rax, qword ptr [rbp - 0x158]
    rax = v4908;

    // 0x140e1e410: sub rcx, rax
    rcx = t184;

    // 0x140e1e417: add rcx, rax
    rcx = v7383;

    // 0x140e1e421: mov r12, r13
    r12 = v6996;

    // 0x140e1e42e: mov rax, qword ptr [rbp - 0x50]
    rax = v3566;

    // 0x140e1e432: imul r10, rax
    r10 = t185;

    // 0x140e1e440: imul r11, rax
    r11 = t186;

    // 0x140e1e444: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4921;

    // 0x140e1e44b: imul rax, rsi
    rax = t187;

    // 0x140e1e459: imul rcx, rax
    rcx = t188;

    // 0x140e1e467: imul rdx, rax
    rdx = t189;

    // 0x140e1e46b: add rcx, rsi
    rcx = t190;

    // 0x140e1e46e: mov rax, r9
    rax = v7337;

    // 0x140e1e471: sub rax, rsi
    rax = t191;

    // 0x140e1e474: add rax, rdx
    rax = t192;

    // 0x140e1e47b: mov r9, rdi
    r9 = v7106;

    // 0x140e1e47e: add rcx, rax
    rcx = v7450;

    // 0x140e1e481: sub rdx, rax
    rdx = v7446;

    // 0x140e1e48e: imul rsi, rax
    rsi = t193;

    // 0x140e1e492: mov rax, qword ptr [rbp - 0x78]
    rax = v6616;

    // 0x140e1e49a: add rsi, rdx
    rsi = t194;

    // 0x140e1e49d: add rcx, rax
    rcx = v7482;

    // 0x140e1e4a0: sub rsi, rax
    rsi = v7510;

    // 0x140e1e4a7: add rsi, rcx
    rsi = v7518;

    // 0x140e1e4c9: add rcx, rax
    rcx = v7563;

    // 0x140e1e4cc: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4865;

    // 0x140e1e4d6: add r8, rax
    r8 = v7575;

    // 0x140e1e4d9: mov r13, qword ptr [rbp - 0x90]
    r13 = v4387;

    // 0x140e1e4e4: sub r8, rcx
    r8 = v7583;

    // 0x140e1e502: add rcx, rdx
    rcx = v7617;

    // 0x140e1e50f: add rdx, rcx
    rdx = v7629;

    // 0x140e1e516: add rdx, rax
    rdx = v7631;

    // 0x140e1e52b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4839;

    // 0x140e1e543: sub rdx, rax
    rdx = v7664;

    // 0x140e1e553: add rsi, qword ptr [rbp - 0x88]
    rsi = t195;

    // 0x140e1e561: sub rdx, rsi
    rdx = v7718;

    // 0x140e1e57a: sub rdx, rdi
    rdx = v7748;

    // 0x140e1e592: add rsi, rax
    rsi = v7674;

    // 0x140e1e595: add rsi, rdi
    rsi = v7744;

    // 0x140e1e5a2: add rax, rsi
    rax = v7794;

    // 0x140e1e5a5: add rax, r8
    rax = v7796;

    // 0x140e1e5c2: add rcx, qword ptr [rbp - 0x30]
    rcx = t196;

    // 0x140e1e5d8: add rax, r11
    rax = t197;

    // 0x140e1e5df: sub r11, rax
    r11 = v7428;

    // 0x140e1e5ec: add rcx, r11
    rcx = t198;

    // 0x140e1e5f4: sub r11, rcx
    r11 = v7869;

    // 0x140e1e601: add rdx, r11
    rdx = t199;

    // 0x140e1e608: sub r11, rdx
    r11 = v7891;

    // 0x140e1e615: add rsi, r11
    rsi = t200;

    // 0x140e1e61c: sub r11, rsi
    r11 = v7913;

    // 0x140e1e629: add rdi, r11
    rdi = t201;

    // 0x140e1e630: add r10, r15
    r10 = t202;

    // 0x140e1e633: add r10, rax
    r10 = v7957;

    // 0x140e1e636: add r10, rcx
    r10 = v7965;

    // 0x140e1e639: add r10, rdx
    r10 = v7973;

    // 0x140e1e63c: add r10, rsi
    r10 = v7981;

    // 0x140e1e63f: add r10, rdi
    r10 = v7989;

    // 0x140e1e64c: add rax, r10
    rax = t203;

    // 0x140e1e64f: add rax, qword ptr [rbp - 0x10]
    rax = t204;

    // 0x140e1e65a: pop rbp
    rbp = v2057;

    // 0x1403d6567: mov rsp, r12
    rsp = v7416;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6873;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6988;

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
    r9 = v7023;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7246;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7314;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7351;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7370;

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
    rbx = v7397;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7538;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d6577: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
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
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x14040f9e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a1be55: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a1be66: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140e1d4f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e1d52e: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2809;

    // 0x140e1d532: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140e1d555: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc95cabe5224787a7;

    // 0x140e1d55b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2876;

    // 0x140e1d571: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc95cabe5224787a8;

    // 0x140e1d586: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfb28dbc02a04f212;

    // 0x140e1d58c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2929;

    // 0x140e1d59a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xfb28dbc02a04f211;

    // 0x140e1d5a5: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2954;

    // 0x140e1d5af: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2967;

    // 0x140e1d5bd: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2997;

    // 0x140e1d5cd: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7d147567c2621092;

    // 0x140e1d5dd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3037;

    // 0x140e1d620: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3100;

    // 0x140e1d629: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3119;

    // 0x140e1d63a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v3033;

    // 0x140e1d670: mov ecx, esi
    *(bytes<0>*)<sym> = t289;

    // 0x140e1d6a2: mov ecx, esi
    *(bytes<0>*)<sym> = t290;

    // 0x140e1d6d7: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3319;

    // 0x140e1d6e8: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t291;
    *(uint8_t*)0x7fff001fedbe = t292;
    *(uint8_t*)0x7fff001fedbd = t293;
    *(uint8_t*)0x7fff001fedbc = t294;
    *(uint8_t*)0x7fff001fedbb = t295;
    *(uint8_t*)0x7fff001fedba = t296;
    *(uint8_t*)0x7fff001fedb9 = t297;
    *(uint64_t*)0x7fff001fedb8 = v3157;

    // 0x140e1d700: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x20;

    // 0x140e1d708: mov ecx, esi
    *(bytes<0>*)<sym> = t298;

    // 0x140e1d717: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t299;
    *(uint8_t*)0x7fff001fedb6 = t300;
    *(uint8_t*)0x7fff001fedb5 = t301;
    *(uint8_t*)0x7fff001fedb4 = t302;
    *(uint8_t*)0x7fff001fedb3 = t303;
    *(uint8_t*)0x7fff001fedb2 = t304;
    *(uint8_t*)0x7fff001fedb1 = t305;
    *(uint64_t*)0x7fff001fedb0 = v3301;

    // 0x140e1d72d: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3439;

    // 0x140e1d75c: mov ecx, esi
    *(bytes<0>*)<sym> = t306;

    // 0x140e1d777: cmp r8, rcx
    *(bytes<0>*)<sym> = t307;

    // 0x140e1d77d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3548;

    // 0x140e1d789: and ecx, eax
    *(bytes<0>*)<sym> = t308;

    // 0x140e1d78b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t309;
    *(uint8_t*)0x7fff001fede6 = t310;
    *(uint8_t*)0x7fff001fede5 = t311;
    *(uint8_t*)0x7fff001fede4 = t312;
    *(uint8_t*)0x7fff001fede3 = t313;
    *(uint8_t*)0x7fff001fede2 = t314;
    *(uint8_t*)0x7fff001fede1 = t315;
    *(uint64_t*)0x7fff001fede0 = v3566;

    // 0x140e1d816: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3052;

    // 0x140e1d830: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0xd0;

    // 0x140e1d842: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0xd3;
    *(uint8_t*)0x7fff001fecfe = 0xea;
    *(uint8_t*)0x7fff001fecfd = 0x7a;
    *(uint8_t*)0x7fff001fecfc = 0x57;
    *(uint8_t*)0x7fff001fecfb = 0x10;
    *(uint8_t*)0x7fff001fecfa = 0x1e;
    *(uint8_t*)0x7fff001fecf9 = 0xb0;
    *(uint64_t*)0x7fff001fecf8 = v3718;

    // 0x140e1d8aa: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6e4475c3ffb336f9;

    // 0x140e1d8ba: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3935;

    // 0x140e1d8f4: mov ecx, r8d
    *(bytes<0>*)<sym> = t316;

    // 0x140e1d926: mov ecx, edx
    *(bytes<0>*)<sym> = t317;

    // 0x140e1d952: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t318;
    *(uint8_t*)0x7fff001fed06 = t319;
    *(uint8_t*)0x7fff001fed05 = t320;
    *(uint8_t*)0x7fff001fed04 = t321;
    *(uint8_t*)0x7fff001fed03 = t322;
    *(uint8_t*)0x7fff001fed02 = t323;
    *(uint8_t*)0x7fff001fed01 = t324;
    *(uint64_t*)0x7fff001fed00 = v3959;

    // 0x140e1d96c: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = 0xd8;

    // 0x140e1d973: mov ecx, r8d
    *(bytes<0>*)<sym> = t325;

    // 0x140e1d980: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t326;
    *(uint8_t*)0x7fff001fed0e = t327;
    *(uint8_t*)0x7fff001fed0d = t328;
    *(uint8_t*)0x7fff001fed0c = t329;
    *(uint8_t*)0x7fff001fed0b = t330;
    *(uint8_t*)0x7fff001fed0a = t331;
    *(uint8_t*)0x7fff001fed09 = t332;
    *(uint64_t*)0x7fff001fed08 = v4095;

    // 0x140e1d99d: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2910;

    // 0x140e1d9ce: mov ecx, r8d
    *(bytes<0>*)<sym> = t333;

    // 0x140e1d9ee: cmp rbx, rax
    *(bytes<0>*)<sym> = t334;

    // 0x140e1da30: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4387;

    // 0x140e1da8e: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3292;

    // 0x140e1daa8: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x8e;

    // 0x140e1db1b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7bdb19be52a463fe;

    // 0x140e1db2e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4680;

    // 0x140e1db39: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4700;

    // 0x140e1db44: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4713;

    // 0x140e1db5b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4754;

    // 0x140e1db62: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4767;

    // 0x140e1db9d: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4824;

    // 0x140e1dba7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x41;
    *(uint8_t*)0x7fff001fedf6 = 0xb4;
    *(uint8_t*)0x7fff001fedf5 = 0xbf;
    *(uint8_t*)0x7fff001fedf4 = 0xbb;
    *(uint8_t*)0x7fff001fedf3 = 0xd7;
    *(uint8_t*)0x7fff001fedf2 = 0x7b;
    *(uint8_t*)0x7fff001fedf1 = 0xbb;
    *(uint64_t*)0x7fff001fedf0 = v4839;

    // 0x140e1dbaf: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t335;
    *(uint8_t*)0x7fff001fed8e = t336;
    *(uint8_t*)0x7fff001fed8d = t337;
    *(uint8_t*)0x7fff001fed8c = t338;
    *(uint8_t*)0x7fff001fed8b = t339;
    *(uint8_t*)0x7fff001fed8a = t340;
    *(uint8_t*)0x7fff001fed89 = t341;
    *(uint64_t*)0x7fff001fed88 = v4852;

    // 0x140e1dbbd: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4865;

    // 0x140e1dbcb: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t342;
    *(uint8_t*)0x7fff001fecee = t343;
    *(uint8_t*)0x7fff001feced = t344;
    *(uint8_t*)0x7fff001fecec = t345;
    *(uint8_t*)0x7fff001feceb = t346;
    *(uint8_t*)0x7fff001fecea = t347;
    *(uint8_t*)0x7fff001fece9 = t348;
    *(uint64_t*)0x7fff001fece8 = v4878;

    // 0x140e1dbd9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t349;
    *(uint8_t*)0x7fff001fece6 = t350;
    *(uint8_t*)0x7fff001fece5 = t351;
    *(uint8_t*)0x7fff001fece4 = t352;
    *(uint8_t*)0x7fff001fece3 = t353;
    *(uint8_t*)0x7fff001fece2 = t354;
    *(uint8_t*)0x7fff001fece1 = t355;
    *(uint64_t*)0x7fff001fece0 = v4891;

    // 0x140e1dbf5: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t356;
    *(uint8_t*)0x7fff001fecde = t357;
    *(uint8_t*)0x7fff001fecdd = t358;
    *(uint8_t*)0x7fff001fecdc = t359;
    *(uint8_t*)0x7fff001fecdb = t360;
    *(uint8_t*)0x7fff001fecda = t361;
    *(uint8_t*)0x7fff001fecd9 = t362;
    *(uint64_t*)0x7fff001fecd8 = v4908;

    // 0x140e1dc03: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t363;
    *(uint8_t*)0x7fff001fed76 = t364;
    *(uint8_t*)0x7fff001fed75 = t365;
    *(uint8_t*)0x7fff001fed74 = t366;
    *(uint8_t*)0x7fff001fed73 = t367;
    *(uint8_t*)0x7fff001fed72 = t368;
    *(uint8_t*)0x7fff001fed71 = t369;
    *(uint64_t*)0x7fff001fed70 = v4921;

    // 0x140e1dc1c: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001fed4f = t370;
    *(uint8_t*)0x7fff001fed4e = t371;
    *(uint8_t*)0x7fff001fed4d = t372;
    *(uint8_t*)0x7fff001fed4c = t373;
    *(uint8_t*)0x7fff001fed4b = t374;
    *(uint8_t*)0x7fff001fed4a = t375;
    *(uint8_t*)0x7fff001fed49 = t376;
    *(uint64_t*)0x7fff001fed48 = v4906;

    // 0x140e1dc35: movzx r8d, word ptr [rcx + rax]
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x140e1dc76: movzx r9d, word ptr [rcx + rax]
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t379;

    // 0x140e1dc7b: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t380;
    *(uint8_t*)0x7fff001fecf6 = t381;
    *(uint8_t*)0x7fff001fecf5 = t382;
    *(uint8_t*)0x7fff001fecf4 = t383;
    *(uint8_t*)0x7fff001fecf3 = t384;
    *(uint8_t*)0x7fff001fecf2 = t385;
    *(uint8_t*)0x7fff001fecf1 = t376;
    *(uint64_t*)0x7fff001fecf0 = v5030;

    // 0x140e1dc91: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5047;

    // 0x140e1dca9: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5068;

    // 0x140e1dcb3: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t386;
    *(uint8_t*)0x7fff001fed16 = t387;
    *(uint8_t*)0x7fff001fed15 = t388;
    *(uint8_t*)0x7fff001fed14 = t389;
    *(uint8_t*)0x7fff001fed13 = t390;
    *(uint8_t*)0x7fff001fed12 = t391;
    *(uint8_t*)0x7fff001fed11 = t392;
    *(uint64_t*)0x7fff001fed10 = v5087;

    // 0x140e1dcba: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t393;
    *(uint8_t*)0x7fff001fee16 = t394;
    *(uint8_t*)0x7fff001fee15 = t395;
    *(uint8_t*)0x7fff001fee14 = t396;
    *(uint8_t*)0x7fff001fee13 = t397;
    *(uint8_t*)0x7fff001fee12 = t398;
    *(uint8_t*)0x7fff001fee11 = t399;
    *(uint64_t*)0x7fff001fee10 = v4904;

    // 0x140e1dcbe: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t400;
    *(uint8_t*)0x7fff001fedfe = t401;
    *(uint8_t*)0x7fff001fedfd = t402;
    *(uint8_t*)0x7fff001fedfc = t403;
    *(uint8_t*)0x7fff001fedfb = t404;
    *(uint8_t*)0x7fff001fedfa = t405;
    *(uint8_t*)0x7fff001fedf9 = t376;
    *(uint64_t*)0x7fff001fedf8 = v4971;

    // 0x140e1dce5: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t406;
    *(uint8_t*)0x7fff001fed3e = t407;
    *(uint8_t*)0x7fff001fed3d = t408;
    *(uint8_t*)0x7fff001fed3c = t409;
    *(uint8_t*)0x7fff001fed3b = t410;
    *(uint8_t*)0x7fff001fed3a = t411;
    *(uint8_t*)0x7fff001fed39 = t412;
    *(uint64_t*)0x7fff001fed38 = v5158;

    // 0x140e1dcec: cmp r8, rax
    *(bytes<0>*)<sym> = t413;

    // 0x140e1dcf7: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5186;

    // 0x140e1dcfe: cmp rcx, rax
    *(bytes<0>*)<sym> = t414;

    // 0x140e1dd01: mov eax, edx
    *(bytes<0>*)<sym> = t415;

    // 0x140e1dd03: adc eax, edi
    *(bytes<0>*)<sym> = t416;

    // 0x140e1dd16: mov word ptr [rcx + rax], r9w
    *(uint8_t*)0x7fff001fed49 = t376;
    *(uint16_t*)0x7fff001fed48 = v5028;

    // 0x140e1dd6f: mov dword ptr [rsi + rax], edx
    *(uint8_t*)0x7fff001fed4b = 0xde;
    *(uint8_t*)0x7fff001fed4a = 0x97;
    *(uint8_t*)0x7fff001fed49 = 0x75;
    *(uint32_t*)0x7fff001fed48 = 0xde977548;

    // 0x140e1dde9: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0xde;
    *(uint8_t*)0x7fff001fedc2 = 0x97;
    *(uint8_t*)0x7fff001fedc1 = 0x75;
    *(uint64_t*)0x7fff001fedc0 = v5465;

    // 0x140e1de1a: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = 0x52;
    *(uint8_t*)0x7fff001fed26 = 0x9a;
    *(uint8_t*)0x7fff001fed25 = 0x97;
    *(uint8_t*)0x7fff001fed24 = 0x1e;
    *(uint8_t*)0x7fff001fed23 = 0x36;
    *(uint8_t*)0x7fff001fed22 = 0xcf;
    *(uint8_t*)0x7fff001fed21 = 0xcc;
    *(uint64_t*)0x7fff001fed20 = v2898;

    // 0x140e1de5d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = v4941;
    *(uint8_t*)0x7fff001fedce = v4942;
    *(uint8_t*)0x7fff001fedcd = v4943;
    *(uint8_t*)0x7fff001fedcc = v4944;
    *(uint8_t*)0x7fff001fedcb = v5334;
    *(uint8_t*)0x7fff001fedca = v5335;
    *(uint8_t*)0x7fff001fedc9 = v5336;
    *(uint64_t*)0x7fff001fedc8 = v5595;

    // 0x140e1deeb: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1def4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e1df3b: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x8e;
    *(uint8_t*)0x7fff001fedd6 = 0x39;
    *(uint8_t*)0x7fff001fedd5 = 0x4a;
    *(uint8_t*)0x7fff001fedd4 = 0x78;
    *(uint8_t*)0x7fff001fedd3 = 0x60;
    *(uint8_t*)0x7fff001fedd2 = 0xee;
    *(uint8_t*)0x7fff001fedd1 = 0xe5;
    *(uint64_t*)0x7fff001fedd0 = v5875;

    // 0x140e1df42: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x71;
    *(uint8_t*)0x7fff001fedde = 0xc6;
    *(uint8_t*)0x7fff001feddd = 0xb5;
    *(uint8_t*)0x7fff001feddc = 0x87;
    *(uint8_t*)0x7fff001feddb = 0x9f;
    *(uint8_t*)0x7fff001fedda = 0x11;
    *(uint8_t*)0x7fff001fedd9 = 0x1a;
    *(uint64_t*)0x7fff001fedd8 = v5825;

    // 0x140e1df75: mov ecx, edx
    *(bytes<0>*)<sym> = t417;

    // 0x140e1df8b: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t418;
    *(uint8_t*)0x7fff001fee06 = t419;
    *(uint8_t*)0x7fff001fee05 = t420;
    *(uint8_t*)0x7fff001fee04 = t421;
    *(uint8_t*)0x7fff001fee03 = t422;
    *(uint8_t*)0x7fff001fee02 = t423;
    *(uint8_t*)0x7fff001fee01 = t424;
    *(uint64_t*)0x7fff001fee00 = v5993;

    // 0x140e1e034: mov ecx, edx
    *(bytes<0>*)<sym> = t425;

    // 0x140e1e04a: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t426;
    *(uint8_t*)0x7fff001fedae = t427;
    *(uint8_t*)0x7fff001fedad = t428;
    *(uint8_t*)0x7fff001fedac = t429;
    *(uint8_t*)0x7fff001fedab = t430;
    *(uint8_t*)0x7fff001fedaa = t431;
    *(uint8_t*)0x7fff001feda9 = t432;
    *(uint64_t*)0x7fff001feda8 = v6197;

    // 0x140e1e0af: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0xcd;
    *(uint8_t*)0x7fff001fedb6 = 0x25;
    *(uint8_t*)0x7fff001fedb5 = 0x4c;
    *(uint8_t*)0x7fff001fedb4 = 0xdc;
    *(uint8_t*)0x7fff001fedb3 = 0xfa;
    *(uint8_t*)0x7fff001fedb2 = 0x64;
    *(uint8_t*)0x7fff001fedb1 = 0xe3;
    *(uint64_t*)0x7fff001fedb0 = v6314;

    // 0x140e1e112: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t433;
    *(uint8_t*)0x7fff001fee26 = t434;
    *(uint8_t*)0x7fff001fee25 = t435;
    *(uint8_t*)0x7fff001fee24 = t436;
    *(uint8_t*)0x7fff001fee23 = t437;
    *(uint8_t*)0x7fff001fee22 = t438;
    *(uint8_t*)0x7fff001fee21 = t439;
    *(uint64_t*)0x7fff001fee20 = v6436;

    // 0x140e1e144: cmp rax, 8
    *(bytes<0>*)<sym> = t440;

    // 0x140e1e14f: adc ebx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = t441;

    // 0x140e1e15f: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001ff00f = 0x71;
    *(uint8_t*)0x7fff001ff00e = 0xc6;
    *(uint8_t*)0x7fff001ff00d = 0xb5;
    *(uint8_t*)0x7fff001ff00c = 0x87;
    *(uint8_t*)0x7fff001ff00b = 0x9f;
    *(uint8_t*)0x7fff001ff00a = 0x11;
    *(uint8_t*)0x7fff001ff009 = 0x1a;
    *(uint64_t*)0x7fff001ff008 = v5974;

    // 0x140e1e19a: lea r15d, [r14 + 1]
    *(bytes<0>*)<sym> = t442;

    // 0x140e1e1a2: and edi, r15d
    *(bytes<0>*)<sym> = t443;

    // 0x140e1e1c8: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6616;

    // 0x140e1e1fe: mov edx, r14d
    *(bytes<0>*)<sym> = t444;

    // 0x140e1e201: or edx, eax
    *(bytes<0>*)<sym> = t445;

    // 0x140e1e205: cmp r13, r9
    *(bytes<0>*)<sym> = t446;

    // 0x140e1e20f: cmp r11, r9
    *(bytes<0>*)<sym> = t447;

    // 0x140e1e223: cmp r8, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x140e1e226: adc r13d, edx
    *(bytes<0>*)<sym> = t449;

    // 0x140e1e229: add r14d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x140e1e22c: cmp r8, r15
    *(bytes<0>*)<sym> = t451;

    // 0x140e1e22f: adc r14d, esi
    *(bytes<0>*)<sym> = t452;

    // 0x140e1e232: sub r14d, r13d
    *(bytes<0>*)<sym> = t453;

    // 0x140e1e26e: mov qword ptr [rdi], rcx
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v6883;

    // 0x140e1e271: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6873;

    // 0x140e1e2d1: mov qword ptr [rdi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v6988;

    // 0x140e1e2e6: mov qword ptr [rdi + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t468;
    *(uint8_t*)0x7fff001fef2e = t469;
    *(uint8_t*)0x7fff001fef2d = t470;
    *(uint8_t*)0x7fff001fef2c = t471;
    *(uint8_t*)0x7fff001fef2b = t472;
    *(uint8_t*)0x7fff001fef2a = t473;
    *(uint8_t*)0x7fff001fef29 = t474;
    *(uint64_t*)0x7fff001fef28 = v7023;

    // 0x140e1e393: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t475;
    *(uint8_t*)0x7fff001fef36 = t476;
    *(uint8_t*)0x7fff001fef35 = t477;
    *(uint8_t*)0x7fff001fef34 = t478;
    *(uint8_t*)0x7fff001fef33 = t479;
    *(uint8_t*)0x7fff001fef32 = t480;
    *(uint8_t*)0x7fff001fef31 = t481;
    *(uint64_t*)0x7fff001fef30 = v7246;

    // 0x140e1e3d8: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t482;
    *(uint8_t*)0x7fff001fef3e = t483;
    *(uint8_t*)0x7fff001fef3d = t484;
    *(uint8_t*)0x7fff001fef3c = t485;
    *(uint8_t*)0x7fff001fef3b = t486;
    *(uint8_t*)0x7fff001fef3a = t487;
    *(uint8_t*)0x7fff001fef39 = t488;
    *(uint64_t*)0x7fff001fef38 = v7314;

    // 0x140e1e3f4: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t489;
    *(uint8_t*)0x7fff001fef46 = t490;
    *(uint8_t*)0x7fff001fef45 = t491;
    *(uint8_t*)0x7fff001fef44 = t492;
    *(uint8_t*)0x7fff001fef43 = t493;
    *(uint8_t*)0x7fff001fef42 = t494;
    *(uint8_t*)0x7fff001fef41 = t495;
    *(uint64_t*)0x7fff001fef40 = v7351;

    // 0x140e1e402: mov qword ptr [r13 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7370;

    // 0x140e1e41a: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t496;
    *(uint8_t*)0x7fff001fef96 = t497;
    *(uint8_t*)0x7fff001fef95 = t498;
    *(uint8_t*)0x7fff001fef94 = t499;
    *(uint8_t*)0x7fff001fef93 = t500;
    *(uint8_t*)0x7fff001fef92 = t501;
    *(uint8_t*)0x7fff001fef91 = t502;
    *(uint64_t*)0x7fff001fef90 = v7397;

    // 0x140e1e4aa: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t503;
    *(uint8_t*)0x7fff001fefb6 = t504;
    *(uint8_t*)0x7fff001fefb5 = t505;
    *(uint8_t*)0x7fff001fefb4 = t506;
    *(uint8_t*)0x7fff001fefb3 = t507;
    *(uint8_t*)0x7fff001fefb2 = t508;
    *(uint8_t*)0x7fff001fefb1 = t509;
    *(uint64_t*)0x7fff001fefb0 = v7538;

    // 0x140e1e519: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xe4;
    *(uint8_t*)0x7fff001fefde = 0x62;
    *(uint8_t*)0x7fff001fefdd = 0xcb;
    *(uint8_t*)0x7fff001fefdc = 0xfc;
    *(uint8_t*)0x7fff001fefdb = 0x1;
    *(uint8_t*)0x7fff001fefda = 0xa0;
    *(uint8_t*)0x7fff001fefd9 = 0xd4;
    *(uint64_t*)0x7fff001fefd8 = v7643;

    // 0x140e1e5a8: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x16;
    *(uint8_t*)0x7fff001fefe6 = 0x6;
    *(uint8_t*)0x7fff001fefe5 = 0xc7;
    *(uint8_t*)0x7fff001fefe4 = 0x50;
    *(uint8_t*)0x7fff001fefe3 = 0x55;
    *(uint8_t*)0x7fff001fefe2 = 0xf8;
    *(uint8_t*)0x7fff001fefe1 = 0xb8;
    *(uint64_t*)0x7fff001fefe0 = v7804;

    // 0x140e1e5ba: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xee;
    *(uint8_t*)0x7fff001fefee = 0xca;
    *(uint8_t*)0x7fff001fefed = 0x55;
    *(uint8_t*)0x7fff001fefec = 0xbc;
    *(uint8_t*)0x7fff001fefeb = 0x9e;
    *(uint8_t*)0x7fff001fefea = 0xc2;
    *(uint8_t*)0x7fff001fefe9 = 0x26;
    *(uint64_t*)0x7fff001fefe8 = v7823;

    // 0x140e1e5c6: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t510;
    *(uint8_t*)0x7fff001feff6 = t511;
    *(uint8_t*)0x7fff001feff5 = t512;
    *(uint8_t*)0x7fff001feff4 = t513;
    *(uint8_t*)0x7fff001feff3 = t514;
    *(uint8_t*)0x7fff001feff2 = t515;
    *(uint8_t*)0x7fff001feff1 = t516;
    *(uint64_t*)0x7fff001feff0 = v7836;

    // 0x1403d656a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1403d656f;

    // 0x1403d6577: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1403d657b;

    // 0x71c6b5879f111a5d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t517;
    *(uint8_t*)0x71c6b5879f111a5d = t517;

    // 0x71c6b5879f111a5f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t518;
    *(uint8_t*)0x71c6b5879f111a5d = t518;

    // 0x71c6b5879f111a61: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t519;
    *(uint8_t*)0x71c6b5879f111a5d = t519;

    // 0x71c6b5879f111a63: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t520;
    *(uint8_t*)0x71c6b5879f111a5d = t520;

    // 0x71c6b5879f111a65: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t521;
    *(uint8_t*)0x71c6b5879f111a5d = t521;

    // 0x71c6b5879f111a67: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t522;
    *(uint8_t*)0x71c6b5879f111a5d = t522;

    // 0x71c6b5879f111a69: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t523;
    *(uint8_t*)0x71c6b5879f111a5d = t523;

    // 0x71c6b5879f111a6b: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t524;
    *(uint8_t*)0x71c6b5879f111a5d = t524;

    // 0x71c6b5879f111a6d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t525;
    *(uint8_t*)0x71c6b5879f111a5d = t525;

    // 0x71c6b5879f111a6f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t526;
    *(uint8_t*)0x71c6b5879f111a5d = t526;

    // 0x71c6b5879f111a71: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t527;
    *(uint8_t*)0x71c6b5879f111a5d = t527;

    // 0x71c6b5879f111a73: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t528;
    *(uint8_t*)0x71c6b5879f111a5d = t528;

    // 0x71c6b5879f111a75: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t529;
    *(uint8_t*)0x71c6b5879f111a5d = t529;

    // 0x71c6b5879f111a77: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t530;
    *(uint8_t*)0x71c6b5879f111a5d = t530;

    // 0x71c6b5879f111a79: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t531;
    *(uint8_t*)0x71c6b5879f111a5d = t531;

    // 0x71c6b5879f111a7b: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t532;
    *(uint8_t*)0x71c6b5879f111a5d = t532;

    // 0x71c6b5879f111a7d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t533;
    *(uint8_t*)0x71c6b5879f111a5d = t533;

    // 0x71c6b5879f111a7f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t534;
    *(uint8_t*)0x71c6b5879f111a5d = t534;

    // 0x71c6b5879f111a81: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t535;
    *(uint8_t*)0x71c6b5879f111a5d = t535;

    // 0x71c6b5879f111a83: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t536;
    *(uint8_t*)0x71c6b5879f111a5d = t536;

    // 0x71c6b5879f111a85: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t537;
    *(uint8_t*)0x71c6b5879f111a5d = t537;

    // 0x71c6b5879f111a87: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t538;
    *(uint8_t*)0x71c6b5879f111a5d = t538;

    // 0x71c6b5879f111a89: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t539;
    *(uint8_t*)0x71c6b5879f111a5d = t539;

    // 0x71c6b5879f111a8b: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t540;
    *(uint8_t*)0x71c6b5879f111a5d = t540;

    // 0x71c6b5879f111a8d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t541;
    *(uint8_t*)0x71c6b5879f111a5d = t541;

    // 0x71c6b5879f111a8f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t542;
    *(uint8_t*)0x71c6b5879f111a5d = t542;

    // 0x71c6b5879f111a91: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t543;
    *(uint8_t*)0x71c6b5879f111a5d = t543;

    // 0x71c6b5879f111a93: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t544;
    *(uint8_t*)0x71c6b5879f111a5d = t544;

    // 0x71c6b5879f111a95: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t545;
    *(uint8_t*)0x71c6b5879f111a5d = t545;

    // 0x71c6b5879f111a97: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t546;
    *(uint8_t*)0x71c6b5879f111a5d = t546;

    // 0x71c6b5879f111a99: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t547;
    *(uint8_t*)0x71c6b5879f111a5d = t547;

    // 0x71c6b5879f111a9b: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t548;
    *(uint8_t*)0x71c6b5879f111a5d = t548;

    // 0x71c6b5879f111a9d: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t549;
    *(uint8_t*)0x71c6b5879f111a5d = t549;

    // 0x71c6b5879f111a9f: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t550;
    *(uint8_t*)0x71c6b5879f111a5d = t550;

    // 0x71c6b5879f111aa1: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t551;
    *(uint8_t*)0x71c6b5879f111a5d = t551;

    // 0x71c6b5879f111aa3: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t552;
    *(uint8_t*)0x71c6b5879f111a5d = t552;

    // 0x71c6b5879f111aa5: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t553;
    *(uint8_t*)0x71c6b5879f111a5d = t553;

    // 0x71c6b5879f111aa7: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t554;
    *(uint8_t*)0x71c6b5879f111a5d = t554;

    // 0x71c6b5879f111aa9: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t555;
    *(uint8_t*)0x71c6b5879f111a5d = t555;

    // 0x71c6b5879f111aab: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t556;
    *(uint8_t*)0x71c6b5879f111a5d = t556;

    // 0x71c6b5879f111aad: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t557;
    *(uint8_t*)0x71c6b5879f111a5d = t557;

    // 0x71c6b5879f111aaf: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t558;
    *(uint8_t*)0x71c6b5879f111a5d = t558;

    // 0x71c6b5879f111ab1: add byte ptr [rax], al
    *(uint8_t*)0x71c6b5879f111a5d = t559;
    *(uint8_t*)0x71c6b5879f111a5d = t559;
```
