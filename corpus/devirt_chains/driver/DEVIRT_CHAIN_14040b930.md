# Devirtualized pseudocode — chain driver_14040b930

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040b930` |
| seed | `0x9b6e916fb42d82ab` |
| insns_emulated | `3864` |
| expected_insns | `1181` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x224a70f592e6efff` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1134 |
| raw mem_writes | 6458 |
| stmts after lifting | 2496 |
| constant-only writes before fold | 1253 |
| constant-only writes after fold  | 1253 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 677 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0x224a70f592e6dbc3
   rcx = 0xcd4a6f55e36be1f4
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x224a70f592e6f001
```

## CSE common sub-expressions

```
    t1 = (v3121 * v2818)
    t2 = zext<?>(v3127)
    t3 = zext<?>(v3130)
    t4 = zext<?>(v3147)
    t5 = zext<?>(v3152)
    t6 = (v3169 >> 0x15)
    t7 = zext<?>(v3178)
    t8 = zext<?>(v3181)
    t9 = concat(0x0, (((~(v3205) & ~(v3209)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3213)
   t11 = zext<?>(v3222)
   t12 = (v3223 << 0x15)
   t13 = (v3153 | v3227)
   t14 = zext<?>(v3243)
   t15 = (v3260 >> 0x2a)
   t16 = zext<?>(v3269)
   t17 = zext<?>(v3272)
   t18 = concat(0x0, (((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((v3327 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3331)
   t21 = zext<?>(v3334)
   t22 = zext<?>(v3342)
   t23 = zext<?>(v3358)
   t24 = (v3359 << 0x2a)
   t25 = (v3234 & v3370)
   t26 = (v3372 | v3363)
   t27 = zext<?>(v3388)
   t28 = (v3403 >> 0x3f)
   t29 = zext<?>(v3412)
   t30 = concat(extract<63:8>(v3389), (((~(v3422) & ~(v3426)) == 1) ? 0x1 : 0x0))
   t31 = concat(0x0, (((v3327 == 1) ? 0x1 : 0x0) & (((~(v3205) & ~(v3209)) == 1) ? 0x1 : 0x0)))
   t32 = concat(0x0, ((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) | (((v3327 == 1) ? 0x1 : 0x0) & (((~(v3205) & ~(v3209)) == 1) ? 0x1 : 0x0))))
   t33 = concat(extract<63:8>(v3350), ((v3449 == 1) ? 0x1 : 0x0))
   t34 = concat(extract<63:8>(v3350), (((v3449 == 1) ? 0x1 : 0x0) & ((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) | (((v3327 == 1) ? 0x1 : 0x0) & (((~(v3205) & ~(v3209)) == 1) ? 0x1 : 0x0)))))
   t35 = concat(extract<63:8>(v3350), ((((v3449 == 1) ? 0x1 : 0x0) & ((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) | (((v3327 == 1) ? 0x1 : 0x0) & (((~(v3205) & ~(v3209)) == 1) ? 0x1 : 0x0)))) | (((~(v3422) & ~(v3426)) == 1) ? 0x1 : 0x0)))
   t36 = concat(extract<63:8>(v3350), (((((v3449 == 1) ? 0x1 : 0x0) & ((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) | (((v3327 == 1) ? 0x1 : 0x0) & (((~(v3205) & ~(v3209)) == 1) ? 0x1 : 0x0)))) | (((~(v3422) & ~(v3426)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3405)))
   t37 = zext<?>(v3475)
   t38 = (v3476 << 0x3f)
   t39 = ((extract<0:0>((v3379 >> 0x3f)) == 0) ? v3379 : (v3379 & (v3379 - 0x8000000000000000)))
   t40 = (v3486 | v3478)
   t41 = (v3495 - v3488)
   t42 = zext<?>(v3647)
   t43 = zext<?>(v3652)
   t44 = concat(0x0, (((~(v3680) & ~(v3684)) == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v3688)
   t46 = zext<?>(v3697)
   t47 = (v3698 << 0x15)
   t48 = (v3653 | v3708)
   t49 = zext<?>(v3722)
   t50 = concat(0x0, (((~(v3763) & ~(v3767)) == 1) ? 0x1 : 0x0))
   t51 = concat(0x0, ((v3783 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3787)
   t53 = zext<?>(v3790)
   t54 = zext<?>(v3798)
   t55 = zext<?>(v3814)
   t56 = (v3815 << 0x2a)
   t57 = (v3715 & v3832)
   t58 = (v3834 | v3825)
   t59 = zext<?>(v3857)
   t60 = zext<?>(v3865)
   t61 = concat(extract<63:8>(v3866), (((~(v3875) & ~(v3879)) == 1) ? 0x1 : 0x0))
   t62 = concat(0x0, (((v3783 == 1) ? 0x1 : 0x0) & (((~(v3680) & ~(v3684)) == 1) ? 0x1 : 0x0)))
   t63 = concat(0x0, ((((~(v3763) & ~(v3767)) == 1) ? 0x1 : 0x0) | (((v3783 == 1) ? 0x1 : 0x0) & (((~(v3680) & ~(v3684)) == 1) ? 0x1 : 0x0))))
   t64 = concat(0x0, ((v3902 == 1) ? 0x1 : 0x0))
   t65 = concat(0x0, (((v3902 == 1) ? 0x1 : 0x0) & ((((~(v3763) & ~(v3767)) == 1) ? 0x1 : 0x0) | (((v3783 == 1) ? 0x1 : 0x0) & (((~(v3680) & ~(v3684)) == 1) ? 0x1 : 0x0)))))
   t66 = concat(0x0, ((((v3902 == 1) ? 0x1 : 0x0) & ((((~(v3763) & ~(v3767)) == 1) ? 0x1 : 0x0) | (((v3783 == 1) ? 0x1 : 0x0) & (((~(v3680) & ~(v3684)) == 1) ? 0x1 : 0x0)))) | (((~(v3875) & ~(v3879)) == 1) ? 0x1 : 0x0)))
   t67 = concat(0x0, (((((v3902 == 1) ? 0x1 : 0x0) & ((((~(v3763) & ~(v3767)) == 1) ? 0x1 : 0x0) | (((v3783 == 1) ? 0x1 : 0x0) & (((~(v3680) & ~(v3684)) == 1) ? 0x1 : 0x0)))) | (((~(v3875) & ~(v3879)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3405)))
   t68 = zext<?>(v3928)
   t69 = (v3929 << 0x3f)
   t70 = ((extract<0:0>((v3841 >> 0x3f)) == 0) ? v3841 : (v3841 & (v3841 - 0x8000000000000000)))
   t71 = (v3939 | v3931)
   t72 = (v3948 * v3062)
   t73 = zext<?>(v3963)
   t74 = (v3984 - v3941)
   t75 = zext<?>(v4000)
   t76 = zext<?>(v4003)
   t77 = zext<?>(v4011)
   t78 = zext<?>(v4019)
   t79 = zext<?>(v4036)
   t80 = zext<?>(v4050)
   t81 = zext<?>(v4060)
   t82 = zext<?>(v4121)
   t83 = zext<?>(v4145)
   t84 = zext<?>(v4153)
   t85 = zext<?>(v4161)
   t86 = zext<?>(v4176)
   t87 = zext<?>(v4179)
   t88 = concat(extract<63:8>(v4061), 0x0)
   t89 = concat(extract<63:8>(v4122), 0x1)
   t90 = concat(extract<63:8>(v4180), extract<7:0>(v4179))
   t91 = zext<?>(v4317)
   t92 = zext<?>(v4320)
   t93 = zext<?>(v4330)
   t94 = zext<?>(v4338)
   t95 = (v4387 * v2818)
   t96 = (v4395 ^ v4393)
   t97 = (v4397 * v4393)
   t98 = (v4408 >> 0x3c)
   t99 = (v4417 >> 0x20)
  t100 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
  t101 = (v4426 ^ v4404)
  t102 = (v4442 ^ v4440)
  t103 = (v4444 * v4440)
  t104 = (v4455 >> 0x3c)
  t105 = (v4464 >> 0x20)
  t106 = (v4466 >> (zext<64>(extract<7:0>(v4457)) & 0x3f))
  t107 = (v4433 * v4393)
  t108 = (v4473 ^ v4451)
  t109 = (v4484 * v4440)
  t110 = (v4491 ^ v4480)
  t111 = (v4502 ^ v4495)
  t112 = concat(0x0, ((v4516 == 0) ? 0x1 : 0x0))
  t113 = (v4533 ^ v4531)
  t114 = (v4535 * v4531)
  t115 = (v4546 >> 0x3c)
  t116 = (v4555 >> 0x20)
  t117 = (v4557 >> (zext<64>(extract<7:0>(v4548)) & 0x3f))
  t118 = (v4564 ^ v4542)
  t119 = (v4578 * v4531)
  t120 = (v4585 ^ v4480)
  t121 = (v4596 ^ v4589)
  t122 = concat(0x0, ((v4610 == 0) ? 0x1 : 0x0))
  t123 = (v4605 | v4511)
  t124 = concat(0x0, ((v4637 == 1) ? 0x1 : 0x0))
  t125 = (v4643 ^ v4641)
  t126 = (v4645 * v4641)
  t127 = (v4656 >> 0x3c)
  t128 = (v4665 >> 0x20)
  t129 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
  t130 = (v4674 ^ v4652)
  t131 = (v4681 * v4641)
  t132 = (v4688 ^ v4480)
  t133 = concat(0x0, ((v4714 == 0) ? 0x1 : 0x0))
  t134 = concat(0x0, ((v4714 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v4733)
  t136 = (v4775 * v4741)
  t137 = (v4350 - v4802)
  t138 = (v4794 + v4806)
  t139 = (v4824 + v4806)
  t140 = (v4802 + v4841)
  t141 = (v4831 - v4841)
  t142 = (v4861 + v4853)
  t143 = (v4379 * v4741)
  t144 = (v4896 - v4871)
  t145 = (v4845 + v2795)
  t146 = (v4946 + 0xffffffffffffff40)
  t147 = (v4898 - v4845)
  t148 = (v4389 ^ v5111)
  t149 = (v5113 * v5111)
  t150 = (v5124 >> 0x3c)
  t151 = (v5133 >> 0x20)
  t152 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
  t153 = (v5142 ^ v5120)
  t154 = (v5172 * v5111)
  t155 = (v5189 ^ v5185)
  t156 = (v5191 * v5185)
  t157 = (v5202 >> 0x3c)
  t158 = (v5211 >> 0x20)
  t159 = (v5213 >> (zext<64>(extract<7:0>(v5204)) & 0x3f))
  t160 = (v5183 ^ v4480)
  t161 = (v5220 ^ v5198)
  t162 = (v5247 * v5185)
  t163 = (v5260 ^ v5258)
  t164 = (v5262 * v5258)
  t165 = (v5273 >> 0x3c)
  t166 = (v5282 >> 0x20)
  t167 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
  t168 = (v5291 ^ v5269)
  t169 = (v5298 * v5258)
  t170 = (v5254 ^ v5305)
  t171 = (v5316 ^ v5309)
  t172 = (v5340 ^ v5338)
  t173 = (v5342 * v5338)
  t174 = (v5353 >> 0x3c)
  t175 = (v5362 >> 0x20)
  t176 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
  t177 = (v5371 ^ v5349)
  t178 = (v5378 * v5338)
  t179 = (v5385 ^ v5305)
  t180 = (v5398 ^ v5396)
  t181 = (v5400 * v5396)
  t182 = (v5411 >> 0x3c)
  t183 = (v5420 >> 0x20)
  t184 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t185 = (v5436 ^ v5389)
  t186 = (v5429 ^ v5407)
  t187 = (v5458 * v5396)
  t188 = (v5465 ^ v5305)
  t189 = (v5476 ^ v5469)
  t190 = (v5513 + v5234)
  t191 = (v5515 * v5523)
  t192 = (v5549 - v5525)
  t193 = (v5563 | v5325)
  t194 = (v5565 | v5485)
  t195 = concat(0x0, ((v5577 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v5583)
  t197 = (v5606 ^ v5604)
  t198 = (v5608 * v5604)
  t199 = (v5619 >> 0x3c)
  t200 = (v5628 >> 0x20)
  t201 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t202 = (v5637 ^ v5615)
  t203 = (v5644 * v5604)
  t204 = (v5651 ^ v5305)
  t205 = (v5559 + v5525)
  t206 = (v5681 - v5673)
  t207 = (v5691 + v5683)
  t208 = (v5693 * v5591)
  t209 = (v5743 + v5673)
  t210 = (v5924 - v5747)
  t211 = (v6119 - v5747)
  t212 = (v6182 + v6134)
  t213 = (v6364 - v6343)
  t214 = (v6343 + v2805)
  t215 = (v6568 - v5747)
  t216 = (v6607 + v6599)
  t217 = (v6642 - v6649)
  t218 = (v6659 + v6651)
  t219 = (v6661 * v5523)
  t220 = (v6816 + v6814)
  t221 = (v7018 + v6669)
  t222 = (v7030 - v7020)
  t223 = (v7011 + v7032)
  t224 = (v7040 + v7002)
  t225 = (v6669 + v7056)
  t226 = (v7028 - v7060)
  t227 = (v7107 ^ v3049)
  t228 = (v7115 + v7032)
  t229 = (v7122 - v7056)
  t230 = (v7056 + v7020)
  t231 = (v7146 * v5584)
  t232 = (v7130 - v7148)
  t233 = (v7068 - v7148)
  t234 = (v7138 + v7148)
  t235 = (v7196 + v7188)
  t236 = (v5523 * v7249)
  t237 = (v7255 * v7251)
  t238 = (v7263 * v7251)
  t239 = (v7261 + v7249)
  t240 = (v7946 - v2831)
  t241 = (v7948 + v7937)
  t242 = (v7956 + v7972)
  t243 = (v7993 + v7989)
  t244 = (v7944 - v7989)
  t245 = (v8011 | v7987)
  t246 = (v8003 * v8053)
  t247 = (v8060 + v7995)
  t248 = (v8082 | v4716)
  t249 = (v8029 | v8091)
  t250 = (v8107 | v8098)
  t251 = (v8114 * v8074)
  t252 = (v8125 + v8121)
  t253 = (v8135 | v5318)
  t254 = (v8157 + v8155)
  t255 = (v8159 - v8148)
  t256 = concat(extract<63:8>(v8167), 0xe8)
  t257 = (v8137 | v5438)
  t258 = concat(extract<63:8>(v8127), ((v8204 == 0) ? 0x1 : 0x0))
  t259 = concat(0x0, (0xe8 & ((v8204 == 0) ? 0x1 : 0x0)))
  t260 = zext<?>(v8273)
  t261 = (v8276 * v8175)
  t262 = (v8299 - v8283)
  t263 = (v8283 + v8307)
  t264 = (v8356 * v8367)
  t265 = zext<?>(v8426)
  t266 = zext<?>(v8431)
  t267 = zext<?>(v8434)
  t268 = (v8443 * v8435)
  t269 = (v8449 * v8435)
  t270 = (v8424 + v8451)
  t271 = (v8455 * v8463)
  t272 = (v8445 + v8465)
  t273 = (v8451 - v8465)
  t274 = (v8307 + v8477)
  t275 = (v8493 + v8477)
  t276 = (v8477 + v8155)
  t277 = (v8469 + v8513)
  t278 = (v8495 - v8513)
  t279 = (v8503 - v8513)
  t280 = (v8541 * v8033)
  t281 = (v8517 + v8543)
  t282 = (v8533 - v8543)
  t283 = (v8525 - v8543)
  t284 = (v8620 + v5227)
  t285 = (v8628 * v8463)
  t286 = (v8640 + v8618)
  t287 = (v8642 - v8636)
  t288 = (v8658 + v8650)
  t289 = (v8668 + v8636)
  t290 = (v8660 * v8033)
  t291 = (v8670 + v8678)
  t292 = (v8722 * v8463)
  t293 = (v8728 * v8463)
  t294 = (v8734 + v8730)
  t295 = (v8730 - v8744)
  t296 = (v8756 + v8748)
  t297 = (v8758 * v8033)
  t298 = (v8748 - v8766)
  t299 = (v8778 + v8770)
  t300 = (v8800 + v8792)
  t301 = (v8724 + v3010)
  t302 = (v8814 + v8744)
  t303 = (v8822 + v8766)
  t304 = (v8854 + v8846)
  t305 = (v8856 + v6621)
  t306 = (v9040 * v9038)
  t307 = (v9046 >> 0x20)
  t308 = (v9055 >> 0x3c)
  t309 = (v9048 >> (zext<64>(extract<7:0>(v9057)) & 0x3f))
  t310 = (v9064 ^ v9042)
  t311 = (v9071 * v9038)
  t312 = (v9078 ^ v9034)
  t313 = (v9102 * v9082)
  t314 = (v9108 ^ v9034)
  t315 = (v9110 ^ v9104)
  t316 = (v9082 * v9036)
  t317 = (v9128 - v9124)
  t318 = extract<63:56>(v2048)
  t319 = extract<55:48>(v2048)
  t320 = extract<47:40>(v2048)
  t321 = extract<39:32>(v2048)
  t322 = extract<31:24>(v2048)
  t323 = extract<23:16>(v2048)
  t324 = extract<15:8>(v2048)
  t325 = extract<63:56>(v2050)
  t326 = extract<55:48>(v2050)
  t327 = extract<47:40>(v2050)
  t328 = extract<39:32>(v2050)
  t329 = extract<31:24>(v2050)
  t330 = extract<23:16>(v2050)
  t331 = extract<15:8>(v2050)
  t332 = extract<63:56>(v2054)
  t333 = extract<55:48>(v2054)
  t334 = extract<47:40>(v2054)
  t335 = extract<39:32>(v2054)
  t336 = extract<31:24>(v2054)
  t337 = extract<23:16>(v2054)
  t338 = extract<15:8>(v2054)
  t339 = extract<63:56>(v2058)
  t340 = extract<55:48>(v2058)
  t341 = extract<47:40>(v2058)
  t342 = extract<39:32>(v2058)
  t343 = extract<31:24>(v2058)
  t344 = extract<23:16>(v2058)
  t345 = extract<15:8>(v2058)
  t346 = extract<63:56>(v2056)
  t347 = extract<55:48>(v2056)
  t348 = extract<47:40>(v2056)
  t349 = extract<39:32>(v2056)
  t350 = extract<31:24>(v2056)
  t351 = extract<23:16>(v2056)
  t352 = extract<15:8>(v2056)
  t353 = extract<63:56>(v2051)
  t354 = extract<55:48>(v2051)
  t355 = extract<47:40>(v2051)
  t356 = extract<39:32>(v2051)
  t357 = extract<31:24>(v2051)
  t358 = extract<23:16>(v2051)
  t359 = extract<15:8>(v2051)
  t360 = extract<63:56>(v2053)
  t361 = extract<55:48>(v2053)
  t362 = extract<47:40>(v2053)
  t363 = extract<39:32>(v2053)
  t364 = extract<31:24>(v2053)
  t365 = extract<23:16>(v2053)
  t366 = extract<15:8>(v2053)
  t367 = extract<63:56>(v2055)
  t368 = extract<55:48>(v2055)
  t369 = extract<47:40>(v2055)
  t370 = extract<39:32>(v2055)
  t371 = extract<31:24>(v2055)
  t372 = extract<23:16>(v2055)
  t373 = extract<15:8>(v2055)
  t374 = extract<63:56>(v2057)
  t375 = extract<55:48>(v2057)
  t376 = extract<47:40>(v2057)
  t377 = extract<39:32>(v2057)
  t378 = extract<31:24>(v2057)
  t379 = extract<23:16>(v2057)
  t380 = extract<15:8>(v2057)
  t381 = extract<63:56>(v2403)
  t382 = extract<55:48>(v2403)
  t383 = extract<47:40>(v2403)
  t384 = extract<39:32>(v2403)
  t385 = extract<31:24>(v2403)
  t386 = extract<23:16>(v2403)
  t387 = extract<15:8>(v2403)
  t388 = extract<63:56>(v2059)
  t389 = extract<55:48>(v2059)
  t390 = extract<47:40>(v2059)
  t391 = extract<39:32>(v2059)
  t392 = extract<31:24>(v2059)
  t393 = extract<23:16>(v2059)
  t394 = extract<15:8>(v2059)
  t395 = extract<63:56>(v2049)
  t396 = extract<55:48>(v2049)
  t397 = extract<47:40>(v2049)
  t398 = extract<39:32>(v2049)
  t399 = extract<31:24>(v2049)
  t400 = extract<23:16>(v2049)
  t401 = extract<15:8>(v2049)
  t402 = extract<63:56>(v2818)
  t403 = extract<55:48>(v2818)
  t404 = extract<47:40>(v2818)
  t405 = extract<39:32>(v2818)
  t406 = extract<31:24>(v2818)
  t407 = extract<23:16>(v2818)
  t408 = extract<15:8>(v2818)
  t409 = extract<63:56>(v2831)
  t410 = extract<55:48>(v2831)
  t411 = extract<47:40>(v2831)
  t412 = extract<39:32>(v2831)
  t413 = extract<31:24>(v2831)
  t414 = extract<23:16>(v2831)
  t415 = extract<15:8>(v2831)
  t416 = extract<63:56>(v2997)
  t417 = extract<55:48>(v2997)
  t418 = extract<47:40>(v2997)
  t419 = extract<39:32>(v2997)
  t420 = extract<31:24>(v2997)
  t421 = extract<23:16>(v2997)
  t422 = extract<15:8>(v2997)
  t423 = extract<63:56>(v3036)
  t424 = extract<55:48>(v3036)
  t425 = extract<47:40>(v3036)
  t426 = extract<39:32>(v3036)
  t427 = extract<31:24>(v3036)
  t428 = extract<23:16>(v3036)
  t429 = extract<15:8>(v3036)
  t430 = extract<63:56>(v3049)
  t431 = extract<55:48>(v3049)
  t432 = extract<47:40>(v3049)
  t433 = extract<39:32>(v3049)
  t434 = extract<31:24>(v3049)
  t435 = extract<23:16>(v3049)
  t436 = extract<15:8>(v3049)
  t437 = extract<63:56>(v3062)
  t438 = extract<55:48>(v3062)
  t439 = extract<47:40>(v3062)
  t440 = extract<39:32>(v3062)
  t441 = extract<31:24>(v3062)
  t442 = extract<23:16>(v3062)
  t443 = extract<15:8>(v3062)
  t444 = extract<31:0>(v3123)
  t445 = (v3127 & 0x1ffffc)
  t446 = extract<31:24>(v3130)
  t447 = extract<23:16>(v3130)
  t448 = extract<15:8>(v3130)
  t449 = (v3147 & 0x1fffff)
  t450 = extract<31:0>(v3171)
  t451 = (v3178 & 0x1fffff)
  t452 = extract<31:24>(v3181)
  t453 = extract<23:16>(v3181)
  t454 = extract<15:8>(v3181)
  t455 = (v3130 - v3152)
  t456 = extract<31:0>(v3211)
  t457 = extract<31:0>((v3214 + v3171))
  t458 = (v3222 & 0x1fffff)
  t459 = extract<31:0>(v3262)
  t460 = (v3269 & 0x1fffff)
  t461 = extract<31:24>(v3272)
  t462 = extract<23:16>(v3272)
  t463 = extract<15:8>(v3272)
  t464 = (v3181 - v3243)
  t465 = (v3213 & 0x1fffff)
  t466 = extract<31:0>(v3329)
  t467 = (v3331 & extract<31:0>(v3211))
  t468 = (v3334 | extract<31:0>(v3313))
  t469 = extract<31:0>((v3350 + v3262))
  t470 = (v3358 & 0x1fffff)
  t471 = extract<31:0>(v3405)
  t472 = (v3272 - v3388)
  t473 = (v3342 & 0x1fffff)
  t474 = (((((v3449 == 1) ? 0x1 : 0x0) & ((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) | (((v3327 == 1) ? 0x1 : 0x0) & (((~(v3205) & ~(v3209)) == 1) ? 0x1 : 0x0)))) | (((~(v3422) & ~(v3426)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3405))
  t475 = zext<?>(v3474)
  t476 = (v3647 & 0x1fffff)
  t477 = (v3130 - v3652)
  t478 = extract<31:0>(v3686)
  t479 = (extract<31:0>(v3171) + v3688)
  t480 = (v3697 & 0x1fffff)
  t481 = (v3181 - v3722)
  t482 = (v3688 & 0x1fffff)
  t483 = extract<31:0>(v3785)
  t484 = (v3787 & extract<31:0>(v3686))
  t485 = (v3790 | extract<31:0>(v3769))
  t486 = (extract<31:0>(v3262) + v3798)
  t487 = (v3814 & 0x1fffff)
  t488 = (v3272 - v3865)
  t489 = (v3798 & 0x1fffff)
  t490 = (((((v3902 == 1) ? 0x1 : 0x0) & ((((~(v3763) & ~(v3767)) == 1) ? 0x1 : 0x0) | (((v3783 == 1) ? 0x1 : 0x0) & (((~(v3680) & ~(v3684)) == 1) ? 0x1 : 0x0)))) | (((~(v3875) & ~(v3879)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3405))
  t491 = zext<?>(v3927)
  t492 = extract<31:0>(v3950)
  t493 = (v4000 & 0xfff)
  t494 = (v3963 & 0xfff)
  t495 = extract<63:56>(v3950)
  t496 = extract<55:48>(v3950)
  t497 = extract<47:40>(v3950)
  t498 = extract<39:32>(v3950)
  t499 = extract<31:24>(v3950)
  t500 = extract<23:16>(v3950)
  t501 = extract<15:8>(v3950)
  t502 = (v4036 >> 0xc)
  t503 = (v4050 & 0xfff)
  t504 = (0xfff & v4050)
  t505 = (v4050 << 0xc)
  t506 = (v4153 | v4019)
  t507 = (v4176 >> 0x18)
  t508 = extract<7:0>(v4179)
  t509 = zext<?>(v4316)
  t510 = (v4317 << 0x18)
  t511 = (v4161 & 0xffffff)
  t512 = (v4330 | v4320)
  t513 = extract<31:24>(v4338)
  t514 = extract<23:16>(v4338)
  t515 = extract<15:8>(v4338)
  t516 = (v4692 - v4699)
  t517 = (extract<31:0>(v4731) & extract<31:0>(v4639))
  t518 = extract<63:56>(v4734)
  t519 = extract<55:48>(v4734)
  t520 = extract<47:40>(v4734)
  t521 = extract<39:32>(v4734)
  t522 = extract<31:24>(v4733)
  t523 = extract<23:16>(v4733)
  t524 = extract<15:8>(v4733)
  t525 = extract<63:56>(v4871)
  t526 = extract<55:48>(v4871)
  t527 = extract<47:40>(v4871)
  t528 = extract<39:32>(v4871)
  t529 = extract<31:24>(v4871)
  t530 = extract<23:16>(v4871)
  t531 = extract<15:8>(v4871)
  t532 = extract<63:56>(v4908)
  t533 = extract<55:48>(v4908)
  t534 = extract<47:40>(v4908)
  t535 = extract<39:32>(v4908)
  t536 = extract<31:24>(v4908)
  t537 = extract<23:16>(v4908)
  t538 = extract<15:8>(v4908)
  t539 = extract<63:56>(v4956)
  t540 = extract<55:48>(v4956)
  t541 = extract<47:40>(v4956)
  t542 = extract<39:32>(v4956)
  t543 = extract<31:24>(v4956)
  t544 = extract<23:16>(v4956)
  t545 = extract<15:8>(v4956)
  t546 = extract<63:56>(v5227)
  t547 = extract<55:48>(v5227)
  t548 = extract<47:40>(v5227)
  t549 = extract<39:32>(v5227)
  t550 = extract<31:24>(v5227)
  t551 = extract<23:16>(v5227)
  t552 = extract<15:8>(v5227)
  t553 = extract<63:56>(v5318)
  t554 = extract<55:48>(v5318)
  t555 = extract<47:40>(v5318)
  t556 = extract<39:32>(v5318)
  t557 = extract<31:24>(v5318)
  t558 = extract<23:16>(v5318)
  t559 = extract<15:8>(v5318)
  t560 = extract<63:56>(v5438)
  t561 = extract<55:48>(v5438)
  t562 = extract<47:40>(v5438)
  t563 = extract<39:32>(v5438)
  t564 = extract<31:24>(v5438)
  t565 = extract<23:16>(v5438)
  t566 = extract<15:8>(v5438)
  t567 = extract<63:56>(v5478)
  t568 = extract<55:48>(v5478)
  t569 = extract<47:40>(v5478)
  t570 = extract<39:32>(v5478)
  t571 = extract<31:24>(v5478)
  t572 = extract<23:16>(v5478)
  t573 = extract<15:8>(v5478)
  t574 = (extract<31:0>(v5581) & 0x1)
  t575 = extract<63:56>(v5584)
  t576 = extract<55:48>(v5584)
  t577 = extract<47:40>(v5584)
  t578 = extract<39:32>(v5584)
  t579 = extract<31:24>(v5583)
  t580 = extract<23:16>(v5583)
  t581 = extract<15:8>(v5583)
  t582 = extract<63:56>(v5655)
  t583 = extract<55:48>(v5655)
  t584 = extract<47:40>(v5655)
  t585 = extract<39:32>(v5655)
  t586 = extract<31:24>(v5655)
  t587 = extract<23:16>(v5655)
  t588 = extract<15:8>(v5655)
  t589 = extract<63:56>(v6621)
  t590 = extract<55:48>(v6621)
  t591 = extract<47:40>(v6621)
  t592 = extract<39:32>(v6621)
  t593 = extract<31:24>(v6621)
  t594 = extract<23:16>(v6621)
  t595 = extract<15:8>(v6621)
  t596 = extract<63:56>(v7230)
  t597 = extract<55:48>(v7230)
  t598 = extract<47:40>(v7230)
  t599 = extract<39:32>(v7230)
  t600 = extract<31:24>(v7230)
  t601 = extract<23:16>(v7230)
  t602 = extract<15:8>(v7230)
  t603 = extract<63:56>(v7265)
  t604 = extract<55:48>(v7265)
  t605 = extract<47:40>(v7265)
  t606 = extract<39:32>(v7265)
  t607 = extract<31:24>(v7265)
  t608 = extract<23:16>(v7265)
  t609 = extract<15:8>(v7265)
  t610 = extract<63:56>(v7311)
  t611 = extract<55:48>(v7311)
  t612 = extract<47:40>(v7311)
  t613 = extract<39:32>(v7311)
  t614 = extract<31:24>(v7311)
  t615 = extract<23:16>(v7311)
  t616 = extract<15:8>(v7311)
  t617 = extract<63:56>(v8208)
  t618 = extract<55:48>(v8208)
  t619 = extract<47:40>(v8208)
  t620 = extract<39:32>(v8208)
  t621 = extract<31:24>(v8208)
  t622 = extract<23:16>(v8208)
  t623 = extract<15:8>(v8208)
  t624 = extract<63:56>(v8221)
  t625 = extract<55:48>(v8221)
  t626 = extract<47:40>(v8221)
  t627 = extract<39:32>(v8221)
  t628 = extract<31:24>(v8221)
  t629 = extract<23:16>(v8221)
  t630 = extract<15:8>(v8221)
  t631 = extract<63:56>(v8064)
  t632 = extract<55:48>(v8064)
  t633 = extract<47:40>(v8064)
  t634 = extract<39:32>(v8064)
  t635 = extract<31:24>(v8064)
  t636 = extract<23:16>(v8064)
  t637 = extract<15:8>(v8064)
  t638 = extract<63:56>(v8127)
  t639 = extract<55:48>(v8127)
  t640 = extract<47:40>(v8127)
  t641 = extract<39:32>(v8127)
  t642 = extract<31:24>(v8127)
  t643 = extract<23:16>(v8127)
  t644 = extract<15:8>(v8127)
  t645 = (0xe8 & ((v8204 == 0) ? 0x1 : 0x0))
  t646 = zext<?>(v8272)
  t647 = extract<63:56>(v8337)
  t648 = extract<55:48>(v8337)
  t649 = extract<47:40>(v8337)
  t650 = extract<39:32>(v8337)
  t651 = extract<31:24>(v8337)
  t652 = extract<23:16>(v8337)
  t653 = extract<15:8>(v8337)
  t654 = extract<63:56>(v8379)
  t655 = extract<55:48>(v8379)
  t656 = extract<47:40>(v8379)
  t657 = extract<39:32>(v8379)
  t658 = extract<31:24>(v8379)
  t659 = extract<23:16>(v8379)
  t660 = extract<15:8>(v8379)
  t661 = (0xd7212579 * extract<31:0>(v8424))
  t662 = extract<31:0>((v8402 + v8427))
  t663 = (v8431 + 0x53b798db)
  t664 = extract<63:56>(v8597)
  t665 = extract<55:48>(v8597)
  t666 = extract<47:40>(v8597)
  t667 = extract<39:32>(v8597)
  t668 = extract<31:24>(v8597)
  t669 = extract<23:16>(v8597)
  t670 = extract<15:8>(v8597)
  t671 = extract<63:56>(v8682)
  t672 = extract<55:48>(v8682)
  t673 = extract<47:40>(v8682)
  t674 = extract<39:32>(v8682)
  t675 = extract<31:24>(v8682)
  t676 = extract<23:16>(v8682)
  t677 = extract<15:8>(v8682)
  t678 = extract<63:56>(v8910)
  t679 = extract<55:48>(v8910)
  t680 = extract<47:40>(v8910)
  t681 = extract<39:32>(v8910)
  t682 = extract<31:24>(v8910)
  t683 = extract<23:16>(v8910)
  t684 = extract<15:8>(v8910)
  t685 = extract<63:56>(v8918)
  t686 = extract<55:48>(v8918)
  t687 = extract<47:40>(v8918)
  t688 = extract<39:32>(v8918)
  t689 = extract<31:24>(v8918)
  t690 = extract<23:16>(v8918)
  t691 = extract<15:8>(v8918)
  t692 = extract<63:56>(v8950)
  t693 = extract<55:48>(v8950)
  t694 = extract<47:40>(v8950)
  t695 = extract<39:32>(v8950)
  t696 = extract<31:24>(v8950)
  t697 = extract<23:16>(v8950)
  t698 = extract<15:8>(v8950)
  t699 = extract<63:56>(v8948)
  t700 = extract<55:48>(v8948)
  t701 = extract<47:40>(v8948)
  t702 = extract<39:32>(v8948)
  t703 = extract<31:24>(v8948)
  t704 = extract<23:16>(v8948)
  t705 = extract<15:8>(v8948)
  t706 = extract<63:56>(v8904)
  t707 = extract<55:48>(v8904)
  t708 = extract<47:40>(v8904)
  t709 = extract<39:32>(v8904)
  t710 = extract<31:24>(v8904)
  t711 = extract<23:16>(v8904)
  t712 = extract<15:8>(v8904)
  t713 = extract<7:0>(v9130)
  t714 = (0x2 * extract<7:0>(v9130))
  t715 = (0x3 * extract<7:0>(v9130))
  t716 = (0x4 * extract<7:0>(v9130))
  t717 = (0x5 * extract<7:0>(v9130))
  t718 = (0x6 * extract<7:0>(v9130))
  t719 = (0x7 * extract<7:0>(v9130))
  t720 = (0x8 * extract<7:0>(v9130))
  t721 = (0x9 * extract<7:0>(v9130))
  t722 = (0xa * extract<7:0>(v9130))
  t723 = (0xb * extract<7:0>(v9130))
  t724 = (0xc * extract<7:0>(v9130))
  t725 = (0xd * extract<7:0>(v9130))
  t726 = (0xe * extract<7:0>(v9130))
  t727 = (0xf * extract<7:0>(v9130))
  t728 = (0x10 * extract<7:0>(v9130))
  t729 = (0x11 * extract<7:0>(v9130))
  t730 = (0x12 * extract<7:0>(v9130))
  t731 = (0x13 * extract<7:0>(v9130))
  t732 = (0x14 * extract<7:0>(v9130))
  t733 = (0x15 * extract<7:0>(v9130))
  t734 = (0x16 * extract<7:0>(v9130))
  t735 = (0x17 * extract<7:0>(v9130))
  t736 = (0x18 * extract<7:0>(v9130))
  t737 = (0x19 * extract<7:0>(v9130))
  t738 = (0x1a * extract<7:0>(v9130))
  t739 = (0x1b * extract<7:0>(v9130))
  t740 = (0x1c * extract<7:0>(v9130))
  t741 = (0x1d * extract<7:0>(v9130))
  t742 = (0x1e * extract<7:0>(v9130))
  t743 = (0x1f * extract<7:0>(v9130))
  t744 = (0x20 * extract<7:0>(v9130))
  t745 = (0x21 * extract<7:0>(v9130))
  t746 = (0x22 * extract<7:0>(v9130))
  t747 = (0x23 * extract<7:0>(v9130))
  t748 = (0x24 * extract<7:0>(v9130))
  t749 = (0x25 * extract<7:0>(v9130))
  t750 = (0x26 * extract<7:0>(v9130))
  t751 = (0x27 * extract<7:0>(v9130))
  t752 = (0x28 * extract<7:0>(v9130))
  t753 = (0x29 * extract<7:0>(v9130))
  t754 = (0x2a * extract<7:0>(v9130))
  t755 = (0x2b * extract<7:0>(v9130))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a61e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404f9b16: mov rbp, rsp
    rbp = v2783;

    // 0x1404f9b20: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1404f9b2b: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1404f9b34: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1404f9b40: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1404f9b48: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x1404f9b98: mov rcx, rdx
    rcx = v2914;

    // 0x1404f9bb4: imul rdx, r8
    rdx = v2945;

    // 0x1404f9bc5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1404f9bce: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1404f9bdd: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1404f9be9: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1404f9bf8: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1404f9c07: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1404f9c16: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x1404f9c54: imul r11, rdi
    r11 = t1;

    // 0x1404f9c58: mov eax, r11d
    rax = t2;

    // 0x1404f9c5b: and eax, 0x1ffffc
    rax = t3;

    // 0x1404f9c60: mov edi, eax
    rdi = t3;

    // 0x1404f9c65: lea ecx, [r8 + r11]
    rcx = t4;

    // 0x1404f9c6e: and ecx, eax
    rcx = t5;

    // 0x1404f9c70: mov rsi, r8
    rsi = v3079;

    // 0x1404f9c77: mov r14, r11
    r14 = v3123;

    // 0x1404f9c7a: shr r14, 0x15
    r14 = t6;

    // 0x1404f9c7e: mov ebx, r14d
    rbx = t7;

    // 0x1404f9c81: and ebx, eax
    rbx = t8;

    // 0x1404f9c8b: seta r13b
    r13 = t9;

    // 0x1404f9c8f: add esi, r13d
    rsi = t10;

    // 0x1404f9c92: lea eax, [rsi + r14]
    rax = t11;

    // 0x1404f9c96: mov edx, eax
    rdx = t11;

    // 0x1404f9c98: shl rax, 0x15
    rax = t12;

    // 0x1404f9c9c: or rcx, rax
    rcx = t13;

    // 0x1404f9ca4: and edx, eax
    rdx = t14;

    // 0x1404f9ca6: mov rdi, r8
    rdi = v3079;

    // 0x1404f9cad: mov r10, r11
    r10 = v3123;

    // 0x1404f9cb0: shr r10, 0x2a
    r10 = t15;

    // 0x1404f9cb4: mov r15d, r10d
    r15 = t16;

    // 0x1404f9cb7: and r15d, eax
    r15 = t17;

    // 0x1404f9cca: seta r12b
    r12 = t18;

    // 0x1404f9cd6: sete dl
    rdx = t19;

    // 0x1404f9cd9: mov eax, edx
    rax = t20;

    // 0x1404f9cdb: and eax, r13d
    rax = t21;

    // 0x1404f9cde: or eax, r12d
    rax = t22;

    // 0x1404f9ce1: add eax, edi
    rax = t22;

    // 0x1404f9ce3: lea esi, [rax + r10]
    rsi = t23;

    // 0x1404f9ce7: mov edi, esi
    rdi = t23;

    // 0x1404f9ce9: shl rsi, 0x2a
    rsi = t24;

    // 0x1404f9cf7: and rcx, r9
    rcx = t25;

    // 0x1404f9cfa: or rcx, rsi
    rcx = t26;

    // 0x1404f9d02: and edi, esi
    rdi = t27;

    // 0x1404f9d08: mov rsi, r11
    rsi = v3123;

    // 0x1404f9d0b: shr rsi, 0x3f
    rsi = t28;

    // 0x1404f9d0f: xor r8d, esi
    r8 = t29;

    // 0x1404f9d15: seta dil
    rdi = t30;

    // 0x1404f9d19: and dl, r13b
    rdx = t31;

    // 0x1404f9d1c: or r12b, dl
    r12 = t32;

    // 0x1404f9d24: sete al
    rax = t33;

    // 0x1404f9d27: and al, r12b
    rax = t34;

    // 0x1404f9d2a: or al, dil
    rax = t35;

    // 0x1404f9d2d: xor al, r8b
    rax = t36;

    // 0x1404f9d30: movzx eax, al
    rax = t37;

    // 0x1404f9d33: shl rax, 0x3f
    rax = t38;

    // 0x1404f9d37: btr rcx, 0x3f
    rcx = t39;

    // 0x1404f9d3c: or rcx, rax
    rcx = t40;

    // 0x1404f9d46: sub rax, rcx
    rax = t41;

    // 0x1404f9d49: mov r13, qword ptr [rbp - 0x20]
    r13 = v2899;

    // 0x1404f9d4d: imul rax, r13
    rax = v3497;

    // 0x1404f9d5e: mov r12, qword ptr [rbp - 0x58]
    r12 = v2846;

    // 0x1404f9d82: imul r8, r13
    r8 = v3543;

    // 0x1404f9d9c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2914;

    // 0x1404f9da6: mov r9, rcx
    r9 = v3595;

    // 0x1404f9dc4: add rax, rcx
    rax = v3623;

    // 0x1404f9dd5: lea r9d, [rax + r11]
    r9 = t42;

    // 0x1404f9dde: and r9d, edx
    r9 = t43;

    // 0x1404f9de1: mov r8, rax
    r8 = v3645;

    // 0x1404f9de4: mov rbx, rax
    rbx = v3645;

    // 0x1404f9df1: seta al
    rax = t44;

    // 0x1404f9df4: add r8d, eax
    r8 = t45;

    // 0x1404f9df7: add r14d, r8d
    r14 = t46;

    // 0x1404f9dfa: mov ecx, r14d
    rcx = t46;

    // 0x1404f9dfd: shl r14, 0x15
    r14 = t47;

    // 0x1404f9e01: or r9, r14
    r9 = t48;

    // 0x1404f9e04: and ecx, edx
    rcx = t49;

    // 0x1404f9e0c: mov r11, rbx
    r11 = v3662;

    // 0x1404f9e0f: mov r12, rbx
    r12 = v3662;

    // 0x1404f9e20: seta r14b
    r14 = t50;

    // 0x1404f9e2d: sete cl
    rcx = t51;

    // 0x1404f9e30: mov r8d, ecx
    r8 = t52;

    // 0x1404f9e33: and r8d, eax
    r8 = t53;

    // 0x1404f9e36: or r8d, r14d
    r8 = t54;

    // 0x1404f9e39: add r8d, r11d
    r8 = t54;

    // 0x1404f9e3c: add r10d, r8d
    r10 = t55;

    // 0x1404f9e3f: mov ebx, r10d
    rbx = t55;

    // 0x1404f9e42: shl r10, 0x2a
    r10 = t56;

    // 0x1404f9e50: and r9, rdx
    r9 = t57;

    // 0x1404f9e53: or r9, r10
    r9 = t58;

    // 0x1404f9e56: mov r10, r12
    r10 = v3734;

    // 0x1404f9e5d: xor r10d, esi
    r10 = t59;

    // 0x1404f9e60: and ebx, r15d
    rbx = t60;

    // 0x1404f9e66: seta bl
    rbx = t61;

    // 0x1404f9e69: and cl, al
    rcx = t62;

    // 0x1404f9e6b: or r14b, cl
    r14 = t63;

    // 0x1404f9e75: sete al
    rax = t64;

    // 0x1404f9e78: and al, r14b
    rax = t65;

    // 0x1404f9e7b: or al, bl
    rax = t66;

    // 0x1404f9e7d: xor al, r10b
    rax = t67;

    // 0x1404f9e80: movzx eax, al
    rax = t68;

    // 0x1404f9e83: shl rax, 0x3f
    rax = t69;

    // 0x1404f9e87: btr r9, 0x3f
    r9 = t70;

    // 0x1404f9e8c: or r9, rax
    r9 = t71;

    // 0x1404f9e99: imul rdx, qword ptr [rbp - 0xa8]
    rdx = t72;

    // 0x1404f9ea5: lea r12d, [rdi + rdx]
    r12 = t73;

    // 0x1404f9ea9: mov r8d, r12d
    r8 = t73;

    // 0x1404f9eac: sub r12d, esi
    r12 = t73;

    // 0x1404f9eaf: sub r12d, esi
    r12 = t73;

    // 0x1404f9eb9: sub rbx, r9
    rbx = t74;

    // 0x1404f9ebc: imul rbx, r13
    rbx = v3986;

    // 0x1404f9ec6: mov r14d, edx
    r14 = t75;

    // 0x1404f9ec9: and r14d, r10d
    r14 = t76;

    // 0x1404f9ecc: and r8d, r10d
    r8 = t77;

    // 0x1404f9ecf: and r12d, r10d
    r12 = t78;

    // 0x1404f9ed9: mov ecx, edx
    rcx = t79;

    // 0x1404f9ee2: shr ecx, 0xc
    rcx = t80;

    // 0x1404f9ee5: lea eax, [rcx + r13]
    rax = t80;

    // 0x1404f9ee9: and ecx, r10d
    rcx = t81;

    // 0x1404f9f09: add eax, r11d
    rax = t80;

    // 0x1404f9f0c: mov r8d, eax
    r8 = t80;

    // 0x1404f9f0f: and r8d, r10d
    r8 = t82;

    // 0x1404f9f12: sub eax, r15d
    rax = t80;

    // 0x1404f9f15: sub eax, r14d
    rax = t80;

    // 0x1404f9f18: and r10d, eax
    r10 = t83;

    // 0x1404f9f1b: shl eax, 0xc
    rax = t84;

    // 0x1404f9f1e: or eax, r12d
    rax = t85;

    // 0x1404f9f24: mov r12d, edx
    r12 = t86;

    // 0x1404f9f27: shr r12d, 0x18
    r12 = t87;

    // 0x1404f9f32: seta cl
    rcx = t88;

    // 0x1404f9f4d: seta cl
    rcx = t88;

    // 0x1404f9f5d: sete r8b
    r8 = t89;

    // 0x1404f9f6a: add r12b, dil
    r12 = t90;

    // 0x1404f9f6d: add r12b, r11b
    r12 = t90;

    // 0x1404f9f70: sub r12b, r14b
    r12 = t90;

    // 0x1404f9f73: movzx ecx, r12b
    rcx = t91;

    // 0x1404f9f77: shl ecx, 0x18
    rcx = t92;

    // 0x1404f9f7f: and eax, edx
    rax = t93;

    // 0x1404f9f81: or eax, ecx
    rax = t94;

    // 0x1404f9f8a: mov r14, qword ptr [rbp - 0x88]
    r14 = v2844;

    // 0x1404f9f9e: mov r13, qword ptr [rbp - 0x58]
    r13 = v2846;

    // 0x1404f9fbf: imul r11, qword ptr [rbp - 0x50]
    r11 = t95;

    // 0x1404f9fce: mov rsi, r11
    rsi = v4389;

    // 0x1404f9fd1: xor rsi, rdx
    rsi = t96;

    // 0x1404f9fd4: imul rsi, rdx
    rsi = t97;

    // 0x1404f9fd8: mov rcx, rsi
    rcx = v4404;

    // 0x1404f9fdb: shr rcx, 0x3c
    rcx = t98;

    // 0x1404f9fdf: mov r10, rsi
    r10 = v4404;

    // 0x1404f9fe2: shr r10, 0x20
    r10 = t99;

    // 0x1404f9fe6: shr r10, cl
    r10 = t100;

    // 0x1404f9fe9: xor r10, rsi
    r10 = t101;

    // 0x1404f9ff6: mov r8, r11
    r8 = v4389;

    // 0x1404f9ff9: xor r8, rsi
    r8 = t102;

    // 0x1404f9ffc: imul r8, rsi
    r8 = t103;

    // 0x1404fa000: mov rcx, r8
    rcx = v4451;

    // 0x1404fa003: shr rcx, 0x3c
    rcx = t104;

    // 0x1404fa007: mov r15, r8
    r15 = v4451;

    // 0x1404fa00a: shr r15, 0x20
    r15 = t105;

    // 0x1404fa00e: shr r15, cl
    r15 = t106;

    // 0x1404fa011: imul r10, rdx
    r10 = t107;

    // 0x1404fa015: xor r15, r8
    r15 = t108;

    // 0x1404fa018: imul r15, rsi
    r15 = t109;

    // 0x1404fa01c: xor r15, r10
    r15 = t110;

    // 0x1404fa02b: xor rdx, r15
    rdx = t111;

    // 0x1404fa02e: setne cl
    rcx = t112;

    // 0x1404fa042: mov r8, r11
    r8 = v4389;

    // 0x1404fa045: xor r8, rsi
    r8 = t113;

    // 0x1404fa048: imul r8, rsi
    r8 = t114;

    // 0x1404fa04c: mov rcx, r8
    rcx = v4542;

    // 0x1404fa04f: shr rcx, 0x3c
    rcx = t115;

    // 0x1404fa053: mov r15, r8
    r15 = v4542;

    // 0x1404fa056: shr r15, 0x20
    r15 = t116;

    // 0x1404fa05a: shr r15, cl
    r15 = t117;

    // 0x1404fa061: xor r15, r8
    r15 = t118;

    // 0x1404fa064: imul r15, rsi
    r15 = t119;

    // 0x1404fa068: xor r15, r10
    r15 = t120;

    // 0x1404fa077: xor rcx, r15
    rcx = t121;

    // 0x1404fa07a: setne al
    rax = t122;

    // 0x1404fa086: or rcx, rdx
    rcx = t123;

    // 0x1404fa089: sete al
    rax = t124;

    // 0x1404fa096: mov rsi, r11
    rsi = v4389;

    // 0x1404fa099: xor rsi, rdx
    rsi = t125;

    // 0x1404fa09c: imul rsi, rdx
    rsi = t126;

    // 0x1404fa0a0: mov rcx, rsi
    rcx = v4652;

    // 0x1404fa0a3: shr rcx, 0x3c
    rcx = t127;

    // 0x1404fa0a7: mov r8, rsi
    r8 = v4652;

    // 0x1404fa0aa: shr r8, 0x20
    r8 = t128;

    // 0x1404fa0ae: shr r8, cl
    r8 = t129;

    // 0x1404fa0b1: xor r8, rsi
    r8 = t130;

    // 0x1404fa0b4: imul r8, rdx
    r8 = t131;

    // 0x1404fa0b8: xor r8, r10
    r8 = t132;

    // 0x1404fa0ca: setne dl
    rdx = t133;

    // 0x1404fa0d9: sete cl
    rcx = t134;

    // 0x1404fa0dc: and ecx, eax
    rcx = t135;

    // 0x1404fa0de: mov rsi, rcx
    rsi = v4734;

    // 0x1404fa0ef: mov r9, r13
    r9 = v4360;

    // 0x1404fa11f: imul rax, rsi
    rax = t136;

    // 0x1404fa123: sub r14, rax
    r14 = t137;

    // 0x1404fa126: add rdx, r14
    rdx = t138;

    // 0x1404fa136: add rcx, r14
    rcx = t139;

    // 0x1404fa139: mov r15, qword ptr [rbp - 0x20]
    r15 = v2899;

    // 0x1404fa13d: imul rdx, r15
    rdx = v4814;

    // 0x1404fa141: add rax, rdx
    rax = t140;

    // 0x1404fa144: sub rcx, rdx
    rcx = t141;

    // 0x1404fa151: add rdx, rcx
    rdx = t142;

    // 0x1404fa154: imul r12, rsi
    r12 = t143;

    // 0x1404fa166: mov rdi, rcx
    rdi = v4888;

    // 0x1404fa169: mov rsi, rcx
    rsi = v4888;

    // 0x1404fa16c: sub rdi, r12
    rdi = t144;

    // 0x1404fa16f: imul rdi, r15
    rdi = v4900;

    // 0x1404fa18a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3572;

    // 0x1404fa192: lea rcx, [rax + rbp]
    rcx = t145;

    // 0x1404fa196: add rcx, -0xc0
    rcx = t146;

    // 0x1404fa19d: add rcx, rdx
    rcx = v4948;

    // 0x1404fa1bf: sub rsi, rax
    rsi = t147;

    // 0x1404fa1c2: sub rsi, rdx
    rsi = v5005;

    // 0x1404fa1c5: mov r13, rsi
    r13 = v5013;

    // 0x1404fa1d5: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3010;

    // 0x1404fa1dc: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2953;

    // 0x1404fa203: imul rdx, r15
    rdx = v5054;

    // 0x1404fa20a: mov r8, rsi
    r8 = v5083;

    // 0x1404fa227: xor r11, rax
    r11 = t148;

    // 0x1404fa22a: imul r11, rax
    r11 = t149;

    // 0x1404fa22e: mov rcx, r11
    rcx = v5120;

    // 0x1404fa231: shr rcx, 0x3c
    rcx = t150;

    // 0x1404fa235: mov rdx, r11
    rdx = v5120;

    // 0x1404fa238: shr rdx, 0x20
    rdx = t151;

    // 0x1404fa23c: shr rdx, cl
    rdx = t152;

    // 0x1404fa243: add rsi, r8
    rsi = v5091;

    // 0x1404fa24d: xor rdx, r11
    rdx = t153;

    // 0x1404fa250: imul rdx, rax
    rdx = t154;

    // 0x1404fa254: mov r8, rdx
    r8 = v5179;

    // 0x1404fa261: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2997;

    // 0x1404fa265: mov rsi, rdi
    rsi = v5187;

    // 0x1404fa268: xor rsi, rax
    rsi = t155;

    // 0x1404fa26b: imul rsi, rax
    rsi = t156;

    // 0x1404fa26f: mov rcx, rsi
    rcx = v5198;

    // 0x1404fa272: shr rcx, 0x3c
    rcx = t157;

    // 0x1404fa276: mov rdx, rsi
    rdx = v5198;

    // 0x1404fa279: shr rdx, 0x20
    rdx = t158;

    // 0x1404fa27d: shr rdx, cl
    rdx = t159;

    // 0x1404fa280: xor r8, r10
    r8 = t160;

    // 0x1404fa283: mov r11, r8
    r11 = v5227;

    // 0x1404fa28d: xor rdx, rsi
    rdx = t161;

    // 0x1404fa290: imul rdx, rax
    rdx = t162;

    // 0x1404fa29e: mov r8, rdi
    r8 = v5187;

    // 0x1404fa2a1: xor r8, rsi
    r8 = t163;

    // 0x1404fa2a4: imul r8, rsi
    r8 = t164;

    // 0x1404fa2a8: mov rcx, r8
    rcx = v5269;

    // 0x1404fa2ab: shr rcx, 0x3c
    rcx = t165;

    // 0x1404fa2af: mov rax, r8
    rax = v5269;

    // 0x1404fa2b2: shr rax, 0x20
    rax = t166;

    // 0x1404fa2b6: shr rax, cl
    rax = t167;

    // 0x1404fa2b9: xor rax, r8
    rax = t168;

    // 0x1404fa2bc: imul rax, rsi
    rax = t169;

    // 0x1404fa2c0: xor rdx, rax
    rdx = t170;

    // 0x1404fa2cd: xor rcx, rdx
    rcx = t171;

    // 0x1404fa2d0: mov rbx, rcx
    rbx = v5318;

    // 0x1404fa2e4: mov r8, rdi
    r8 = v5187;

    // 0x1404fa2e7: xor r8, rsi
    r8 = t172;

    // 0x1404fa2ea: imul r8, rsi
    r8 = t173;

    // 0x1404fa2ee: mov rcx, r8
    rcx = v5349;

    // 0x1404fa2f1: shr rcx, 0x3c
    rcx = t174;

    // 0x1404fa2f5: mov rdx, r8
    rdx = v5349;

    // 0x1404fa2f8: shr rdx, 0x20
    rdx = t175;

    // 0x1404fa2fc: shr rdx, cl
    rdx = t176;

    // 0x1404fa2ff: xor rdx, r8
    rdx = t177;

    // 0x1404fa302: imul rdx, rsi
    rdx = t178;

    // 0x1404fa306: xor rdx, rax
    rdx = t179;

    // 0x1404fa313: mov r8, rdi
    r8 = v5187;

    // 0x1404fa316: xor r8, rsi
    r8 = t180;

    // 0x1404fa319: imul r8, rsi
    r8 = t181;

    // 0x1404fa31d: mov rcx, r8
    rcx = v5407;

    // 0x1404fa320: shr rcx, 0x3c
    rcx = t182;

    // 0x1404fa324: mov r10, r8
    r10 = v5407;

    // 0x1404fa327: shr r10, 0x20
    r10 = t183;

    // 0x1404fa32b: shr r10, cl
    r10 = t184;

    // 0x1404fa338: xor rcx, rdx
    rcx = t185;

    // 0x1404fa33b: mov r14, rcx
    r14 = v5438;

    // 0x1404fa345: xor r10, r8
    r10 = t186;

    // 0x1404fa348: imul r10, rsi
    r10 = t187;

    // 0x1404fa34c: xor r10, rax
    r10 = t188;

    // 0x1404fa359: xor rcx, r10
    rcx = t189;

    // 0x1404fa35c: mov r8, rcx
    r8 = v5478;

    // 0x1404fa37b: add rdx, r11
    rdx = t190;

    // 0x1404fa37e: mov r13, qword ptr [rbp - 0x30]
    r13 = v4734;

    // 0x1404fa382: imul rdx, r13
    rdx = t191;

    // 0x1404fa39a: sub rsi, rdx
    rsi = t192;

    // 0x1404fa39d: imul rsi, rcx
    rsi = v5551;

    // 0x1404fa3a1: mov rcx, r14
    rcx = v5445;

    // 0x1404fa3a4: or rcx, rbx
    rcx = t193;

    // 0x1404fa3a7: or rcx, r8
    rcx = t194;

    // 0x1404fa3af: sete cl
    rcx = t195;

    // 0x1404fa3b2: and ecx, r15d
    rcx = t196;

    // 0x1404fa3b5: mov r11, rcx
    r11 = v5584;

    // 0x1404fa3c6: mov r10, rdi
    r10 = v5187;

    // 0x1404fa3c9: xor r10, r8
    r10 = t197;

    // 0x1404fa3cc: imul r10, r8
    r10 = t198;

    // 0x1404fa3d0: mov rcx, r10
    rcx = v5615;

    // 0x1404fa3d3: shr rcx, 0x3c
    rcx = t199;

    // 0x1404fa3d7: mov rdi, r10
    rdi = v5615;

    // 0x1404fa3da: shr rdi, 0x20
    rdi = t200;

    // 0x1404fa3de: shr rdi, cl
    rdi = t201;

    // 0x1404fa3e1: xor rdi, r10
    rdi = t202;

    // 0x1404fa3e4: imul rdi, r8
    rdi = t203;

    // 0x1404fa3e8: xor rdi, rax
    rdi = t204;

    // 0x1404fa3f2: add rsi, rdx
    rsi = t205;

    // 0x1404fa3f5: mov rcx, rdi
    rcx = v5655;

    // 0x1404fa3f8: sub rcx, rsi
    rcx = t206;

    // 0x1404fa405: add rax, rcx
    rax = t207;

    // 0x1404fa412: mov r12, qword ptr [rbp - 0x60]
    r12 = v3023;

    // 0x1404fa416: mov r10, r12
    r10 = v5703;

    // 0x1404fa419: xor r10, r8
    r10 = v5701;

    // 0x1404fa420: mov rcx, r10
    rcx = v5714;

    // 0x1404fa427: mov rdx, r10
    rdx = v5714;

    // 0x1404fa431: imul rax, r11
    rax = t208;

    // 0x1404fa435: add rax, rsi
    rax = t209;

    // 0x1404fa449: mov r10, r12
    r10 = v5703;

    // 0x1404fa44c: xor r10, r8
    r10 = v5766;

    // 0x1404fa453: mov rcx, r10
    rcx = v5777;

    // 0x1404fa45a: mov rsi, r10
    rsi = v5777;

    // 0x1404fa478: mov r10, r12
    r10 = v5703;

    // 0x1404fa47b: xor r10, r8
    r10 = v5824;

    // 0x1404fa482: mov rcx, r10
    rcx = v5835;

    // 0x1404fa489: mov r11, r10
    r11 = v5835;

    // 0x1404fa4c3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3572;

    // 0x1404fa4d4: sub r10, rax
    r10 = t210;

    // 0x1404fa4f3: mov r8, r12
    r8 = v5703;

    // 0x1404fa4f6: xor r8, rsi
    r8 = v5960;

    // 0x1404fa4fd: mov rcx, r8
    rcx = v5971;

    // 0x1404fa504: mov r11, r8
    r11 = v5971;

    // 0x1404fa52e: mov r11, rsi
    r11 = v6042;

    // 0x1404fa53b: mov r8, r12
    r8 = v5703;

    // 0x1404fa53e: xor r8, rdi
    r8 = v6046;

    // 0x1404fa545: mov rcx, r8
    rcx = v6057;

    // 0x1404fa54c: mov rsi, r8
    rsi = v6057;

    // 0x1404fa55c: mov r14, r11
    r14 = v6088;

    // 0x1404fa56d: sub rsi, rax
    rsi = t211;

    // 0x1404fa570: sub rsi, r10
    rsi = v6126;

    // 0x1404fa57d: mov r8, r12
    r8 = v5703;

    // 0x1404fa580: xor r8, rdi
    r8 = v6142;

    // 0x1404fa587: mov rcx, r8
    rcx = v6153;

    // 0x1404fa58e: mov r11, r8
    r11 = v6153;

    // 0x1404fa5a2: add rdx, rsi
    rdx = t212;

    // 0x1404fa5b6: mov rdi, r12
    rdi = v5703;

    // 0x1404fa5b9: xor rdi, rsi
    rdi = v6203;

    // 0x1404fa5c0: mov rcx, rdi
    rcx = v6214;

    // 0x1404fa5c7: mov rbx, rdi
    rbx = v6214;

    // 0x1404fa5f2: mov rdi, r12
    rdi = v5703;

    // 0x1404fa5f5: xor rdi, rsi
    rdi = v6270;

    // 0x1404fa5fc: mov rcx, rdi
    rcx = v6281;

    // 0x1404fa603: mov rbx, rdi
    rbx = v6281;

    // 0x1404fa62c: add rsi, rax
    rsi = v5747;

    // 0x1404fa62f: mov r15, r9
    r15 = v4756;

    // 0x1404fa635: mov r14, qword ptr [rbp - 0x10]
    r14 = v4992;

    // 0x1404fa646: sub rdi, rsi
    rdi = t213;

    // 0x1404fa649: add rsi, qword ptr [rbp - 0xb0]
    rsi = t214;

    // 0x1404fa65c: add rsi, rdi
    rsi = v6374;

    // 0x1404fa672: mov r9, r12
    r9 = v5703;

    // 0x1404fa675: xor r9, r8
    r9 = v6423;

    // 0x1404fa67c: mov rcx, r9
    rcx = v6434;

    // 0x1404fa683: mov r14, r9
    r14 = v6434;

    // 0x1404fa6b4: mov r14, r8
    r14 = v6497;

    // 0x1404fa6c5: mov r9, r12
    r9 = v5703;

    // 0x1404fa6c8: xor r9, r8
    r9 = v6517;

    // 0x1404fa6cf: mov rcx, r9
    rcx = v6528;

    // 0x1404fa6d6: mov rbx, r9
    rbx = v6528;

    // 0x1404fa6ea: sub rbx, rax
    rbx = t215;

    // 0x1404fa6ed: sub rbx, r10
    rbx = v6575;

    // 0x1404fa6f0: sub rbx, rdx
    rbx = v6583;

    // 0x1404fa6f3: sub rbx, rdi
    rbx = v6591;

    // 0x1404fa700: add rax, rbx
    rax = t216;

    // 0x1404fa707: add rax, rsi
    rax = v6399;

    // 0x1404fa71b: mov r15, qword ptr [rbp - 0x50]
    r15 = v2818;

    // 0x1404fa71f: sub rax, r15
    rax = t217;

    // 0x1404fa72c: add rcx, rax
    rcx = t218;

    // 0x1404fa72f: imul rcx, r13
    rcx = t219;

    // 0x1404fa733: mov r10, qword ptr [rbp - 0x48]
    r10 = v3662;

    // 0x1404fa761: mov rdx, r10
    rdx = v6673;

    // 0x1404fa772: mov r8, r10
    r8 = v6673;

    // 0x1404fa775: mov r12, r10
    r12 = v6673;

    // 0x1404fa795: mov r9, qword ptr [rbp - 0x70]
    r9 = v4871;

    // 0x1404fa799: lea r9, [r9 + rdi]
    r9 = t220;

    // 0x1404fa7b7: mov r11, r12
    r11 = v6773;

    // 0x1404fa7ba: mov rdi, r12
    rdi = v6773;

    // 0x1404fa7d9: mov r10, qword ptr [rbp - 0x80]
    r10 = v4908;

    // 0x1404fa7dd: mov r12, qword ptr [rbp - 0x78]
    r12 = v4925;

    // 0x1404fa818: mov r8, r15
    r8 = v6649;

    // 0x1404fa81b: add r8, rcx
    r8 = t221;

    // 0x1404fa828: mov rsi, rdx
    rsi = v7028;

    // 0x1404fa82b: sub rsi, r8
    rsi = t222;

    // 0x1404fa82e: add rax, rsi
    rax = t223;

    // 0x1404fa831: add rax, rdi
    rax = t224;

    // 0x1404fa834: imul rax, qword ptr [rbp - 0x28]
    rax = v7048;

    // 0x1404fa839: add rcx, rax
    rcx = t225;

    // 0x1404fa83c: sub rdx, rcx
    rdx = t226;

    // 0x1404fa83f: mov r9, qword ptr [rbp - 0x18]
    r9 = v6088;

    // 0x1404fa843: or r9, qword ptr [rbp - 0x68]
    r9 = v5934;

    // 0x1404fa866: xor rcx, qword ptr [rbp - 0xa0]
    rcx = t227;

    // 0x1404fa86d: add rcx, rsi
    rcx = t228;

    // 0x1404fa870: sub rcx, rax
    rcx = t229;

    // 0x1404fa873: add rax, r8
    rax = t230;

    // 0x1404fa876: mov rsi, rdx
    rsi = v7068;

    // 0x1404fa879: imul rsi, qword ptr [rbp - 0x20]
    rsi = t231;

    // 0x1404fa87e: sub rcx, rsi
    rcx = t232;

    // 0x1404fa881: sub rdx, rsi
    rdx = t233;

    // 0x1404fa884: add rax, rsi
    rax = t234;

    // 0x1404fa88b: sub rdx, rcx
    rdx = v7160;

    // 0x1404fa88e: add rax, rcx
    rax = v7168;

    // 0x1404fa89b: add rcx, rax
    rcx = t235;

    // 0x1404fa89e: mov rax, qword ptr [rbp - 0x38]
    rax = v6497;

    // 0x1404fa8a2: or rax, qword ptr [rbp - 0x40]
    rax = v6382;

    // 0x1404fa8ae: add rcx, rdx
    rcx = v7198;

    // 0x1404fa8b5: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2831;

    // 0x1404fa8bc: imul r13, rdx
    r13 = t236;

    // 0x1404fa8ca: imul rcx, r13
    rcx = t237;

    // 0x1404fa8ce: mov rsi, rcx
    rsi = v7257;

    // 0x1404fa8db: imul rcx, r13
    rcx = t238;

    // 0x1404fa8e8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3023;

    // 0x1404fa8ec: mov r8, rcx
    r8 = v7282;

    // 0x1404fa8f2: mov rdi, rcx
    rdi = v7282;

    // 0x1404fa8f5: mov rbx, rcx
    rbx = v7282;

    // 0x1404fa8ff: add rsi, rdx
    rsi = t239;

    // 0x1404fa90d: mov r9, r10
    r9 = v7330;

    // 0x1404fa91b: add r9, r15
    r9 = v7343;

    // 0x1404fa925: mov rcx, rax
    rcx = v7355;

    // 0x1404fa92c: add rcx, r9
    rcx = v7347;

    // 0x1404fa985: mov rdx, r13
    rdx = v7385;

    // 0x1404fa990: mov rcx, rbx
    rcx = v7295;

    // 0x1404fa9b3: mov r15, qword ptr [rbp - 0xe0]
    r15 = v4956;

    // 0x1404fa9ba: mov r13, qword ptr [rbp - 0xd8]
    r13 = v5153;

    // 0x1404fa9c1: mov r12, qword ptr [rbp - 0xd0]
    r12 = v5498;

    // 0x1404fa9ec: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v7385;

    // 0x1404faa1c: mov r9, rsi
    r9 = v7707;

    // 0x1404faa98: mov r8, qword ptr [rbp - 0x78]
    r8 = v7265;

    // 0x1404faa9c: mov rax, r8
    rax = v7944;

    // 0x1404faa9f: sub rax, qword ptr [rbp - 0x98]
    rax = t240;

    // 0x1404faaa6: add rax, r11
    rax = t241;

    // 0x1404faab3: add rax, rsi
    rax = t242;

    // 0x1404faab6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5531;

    // 0x1404faaba: imul rax, rcx
    rax = v7979;

    // 0x1404faabe: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7311;

    // 0x1404faac2: add rsi, rax
    rsi = t243;

    // 0x1404faac5: sub r8, rax
    r8 = t244;

    // 0x1404faac8: mov rax, qword ptr [rbp - 0x120]
    rax = v4518;

    // 0x1404faacf: or rax, rcx
    rax = t245;

    // 0x1404faad2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6382;

    // 0x1404faad6: or rax, rcx
    rax = v8013;

    // 0x1404faad9: mov rdx, rax
    rdx = v8022;

    // 0x1404faadc: mov rax, rcx
    rax = v8020;

    // 0x1404faadf: mov r11, qword ptr [rbp - 0x20]
    r11 = v5584;

    // 0x1404faae3: or rax, r11
    rax = v8033;

    // 0x1404faae6: mov r14, qword ptr [rbp - 0x18]
    r14 = v7078;

    // 0x1404faaea: or rax, r14
    rax = v8035;

    // 0x1404faaed: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6497;

    // 0x1404faaf1: or rax, rdi
    rax = v8044;

    // 0x1404faaf4: imul r8, rax
    r8 = t246;

    // 0x1404faaf8: add r8, rsi
    r8 = t247;

    // 0x1404fab05: add rcx, qword ptr [rbp - 0x60]
    rcx = v8072;

    // 0x1404fab09: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4612;

    // 0x1404fab10: or rsi, qword ptr [rbp - 0x110]
    rsi = t248;

    // 0x1404fab17: or rsi, r14
    rsi = v8084;

    // 0x1404fab1a: or rdx, rsi
    rdx = t249;

    // 0x1404fab1d: mov rsi, rdi
    rsi = v8051;

    // 0x1404fab20: or rsi, r11
    rsi = v8033;

    // 0x1404fab23: or rsi, rdx
    rsi = t250;

    // 0x1404fab26: imul rsi, rcx
    rsi = t251;

    // 0x1404fab34: add rcx, rsi
    rcx = t252;

    // 0x1404fab37: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5478;

    // 0x1404fab3e: or r15, qword ptr [rbp - 0xf0]
    r15 = t253;

    // 0x1404fab4f: mov r13, qword ptr [rbp - 0x58]
    r13 = v2846;

    // 0x1404fab56: mov r10, qword ptr [rbp - 0x140]
    r10 = v3036;

    // 0x1404fab5d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3083;

    // 0x1404fab64: add rdx, r10
    rdx = t254;

    // 0x1404fab67: sub rdx, rsi
    rdx = t255;

    // 0x1404fab6a: mov r9, rdx
    r9 = v8167;

    // 0x1404fab70: mov dl, byte ptr [rbp - 1]
    rdx = t256;

    // 0x1404fab73: or dl, bl
    rdx = t256;

    // 0x1404fab7d: or r15, qword ptr [rbp - 0xf8]
    r15 = t257;

    // 0x1404fab84: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x1404fab8b: mov r15, qword ptr [rbp - 0x10]
    r15 = v6621;

    // 0x1404fab93: mov r15, qword ptr [rbp - 0x80]
    r15 = v7230;

    // 0x1404faba9: setne cl
    rcx = t258;

    // 0x1404fabac: or cl, bl
    rcx = t258;

    // 0x1404fabae: and dil, cl
    rdi = t259;

    // 0x1404fabb1: movzx edi, dil
    rdi = t260;

    // 0x1404fabb5: or rdi, r14
    rdi = v8274;

    // 0x1404fabb8: imul rdi, r9
    rdi = t261;

    // 0x1404fabcd: mov r9, qword ptr [rbp - 0x148]
    r9 = v3102;

    // 0x1404fabda: sub r9, rdi
    r9 = t262;

    // 0x1404fabdd: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7208;

    // 0x1404fabe5: add rdi, rcx
    rdi = t263;

    // 0x1404fabe8: add rdi, r9
    rdi = v8329;

    // 0x1404fabf3: or rdx, rax
    rdx = v8053;

    // 0x1404fabf6: mov rax, qword ptr [rbp - 0xa0]
    rax = v3049;

    // 0x1404fabfd: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3662;

    // 0x1404fac01: sub rax, rsi
    rax = v8363;

    // 0x1404fac04: imul rdx, rax
    rdx = t264;

    // 0x1404fac08: add rdx, rsi
    rdx = v8375;

    // 0x1404fac13: mov rdx, r13
    rdx = v8146;

    // 0x1404fac29: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3950;

    // 0x1404fac30: imul edx, edi
    rdx = t265;

    // 0x1404fac33: lea esi, [rax + rdx]
    rsi = t266;

    // 0x1404fac36: add esi, 0x53b798db
    rsi = t267;

    // 0x1404fac46: imul rax, rsi
    rax = t268;

    // 0x1404fac54: imul rdx, rsi
    rdx = t269;

    // 0x1404fac58: add rdi, rdx
    rdi = t270;

    // 0x1404fac5b: mov r9, qword ptr [rbp - 0x30]
    r9 = v4734;

    // 0x1404fac5f: imul rdi, r9
    rdi = t271;

    // 0x1404fac63: add rax, rdi
    rax = t272;

    // 0x1404fac66: sub rdx, rdi
    rdx = t273;

    // 0x1404fac69: add rcx, rdx
    rcx = t274;

    // 0x1404fac6c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3062;

    // 0x1404fac73: add rsi, rdx
    rsi = t275;

    // 0x1404fac76: add rdx, r10
    rdx = t276;

    // 0x1404fac79: mov r8, qword ptr [rbp - 0x28]
    r8 = v5531;

    // 0x1404fac7d: imul rcx, r8
    rcx = v8485;

    // 0x1404fac81: add rax, rcx
    rax = t277;

    // 0x1404fac84: sub rsi, rcx
    rsi = t278;

    // 0x1404fac87: sub rdx, rcx
    rdx = t279;

    // 0x1404fac8a: mov rcx, rsi
    rcx = v8525;

    // 0x1404fac8d: imul rcx, r11
    rcx = t280;

    // 0x1404fac91: add rax, rcx
    rax = t281;

    // 0x1404fac94: sub rdx, rcx
    rdx = t282;

    // 0x1404fac97: sub rsi, rcx
    rsi = t283;

    // 0x1404fac9e: add rax, rdx
    rax = v8547;

    // 0x1404faca1: mov rcx, rsi
    rcx = v8563;

    // 0x1404faca4: sub rcx, rdx
    rcx = v8583;

    // 0x1404facab: add rcx, rax
    rcx = v8575;

    // 0x1404facc0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2805;

    // 0x1404facca: add rax, qword ptr [rbp - 0x108]
    rax = t284;

    // 0x1404facd1: imul rax, r9
    rax = t285;

    // 0x1404facd5: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5655;

    // 0x1404facdc: add rdx, rsi
    rdx = t286;

    // 0x1404facdf: sub rdx, rax
    rdx = t287;

    // 0x1404facec: add rcx, rdx
    rcx = t288;

    // 0x1404facf9: add rdx, rax
    rdx = t289;

    // 0x1404facfc: imul rcx, r11
    rcx = t290;

    // 0x1404fad00: add rdx, rcx
    rdx = t291;

    // 0x1404fad2a: imul rax, r9
    rax = t292;

    // 0x1404fad38: imul rdx, r9
    rdx = t293;

    // 0x1404fad46: add rcx, rdx
    rcx = t294;

    // 0x1404fad49: imul rcx, r8
    rcx = v8736;

    // 0x1404fad4d: sub rdx, rcx
    rdx = t295;

    // 0x1404fad5a: add rsi, rdx
    rsi = t296;

    // 0x1404fad5d: imul rsi, r11
    rsi = t297;

    // 0x1404fad61: sub rdx, rsi
    rdx = t298;

    // 0x1404fad6e: add rdi, rdx
    rdi = t299;

    // 0x1404fad75: sub rdx, rdi
    rdx = v8770;

    // 0x1404fad82: add r8, rdx
    r8 = t300;

    // 0x1404fad89: add rax, qword ptr [rbp - 0xb8]
    rax = t301;

    // 0x1404fad90: add rax, rcx
    rax = t302;

    // 0x1404fad93: add rax, rsi
    rax = t303;

    // 0x1404fad96: add rax, rdi
    rax = v8830;

    // 0x1404fad99: add rax, r8
    rax = v8838;

    // 0x1404fada6: add rcx, rax
    rcx = t304;

    // 0x1404fada9: add rcx, qword ptr [rbp - 0x10]
    rcx = t305;

    // 0x1404fadb4: pop rbp
    rbp = v2057;

    // 0x1403e94ec: mov rsp, r12
    rsp = v8206;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8221;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8064;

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
    rax = v8127;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8337;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8379;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8597;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8954;

    // 0x14001603c: mov rax, rcx
    rax = v8898;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8898;

    // 0x140016056: imul r10, r9
    r10 = t306;

    // 0x14001605a: mov rbx, r10
    rbx = v9042;

    // 0x14001605d: shr rbx, 0x20
    rbx = t307;

    // 0x140016061: mov rcx, r10
    rcx = v9042;

    // 0x140016064: shr rcx, 0x3c
    rcx = t308;

    // 0x140016068: shr rbx, cl
    rbx = t309;

    // 0x14001606b: xor rbx, r10
    rbx = t310;

    // 0x14001606e: imul rbx, r9
    rbx = t311;

    // 0x140016072: xor rbx, rax
    rbx = t312;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t313;

    // 0x140016099: xor rdi, rax
    rdi = t314;

    // 0x14001609c: xor rdi, rcx
    rdi = t315;

    // 0x14001609f: imul rbx, rdx
    rbx = t316;

    // 0x1400160aa: sub rax, rbx
    rax = t317;

    // 0x1400160ad: mov rcx, rdi
    rcx = v9117;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t318;
    *(uint8_t*)0x7fff001fee4e = t319;
    *(uint8_t*)0x7fff001fee4d = t320;
    *(uint8_t*)0x7fff001fee4c = t321;
    *(uint8_t*)0x7fff001fee4b = t322;
    *(uint8_t*)0x7fff001fee4a = t323;
    *(uint8_t*)0x7fff001fee49 = t324;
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
    *(uint8_t*)0x7fff001fee77 = t325;
    *(uint8_t*)0x7fff001fee76 = t326;
    *(uint8_t*)0x7fff001fee75 = t327;
    *(uint8_t*)0x7fff001fee74 = t328;
    *(uint8_t*)0x7fff001fee73 = t329;
    *(uint8_t*)0x7fff001fee72 = t330;
    *(uint8_t*)0x7fff001fee71 = t331;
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
    *(uint8_t*)0x7fff001fee97 = t332;
    *(uint8_t*)0x7fff001fee96 = t333;
    *(uint8_t*)0x7fff001fee95 = t334;
    *(uint8_t*)0x7fff001fee94 = t335;
    *(uint8_t*)0x7fff001fee93 = t336;
    *(uint8_t*)0x7fff001fee92 = t337;
    *(uint8_t*)0x7fff001fee91 = t338;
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
    *(uint8_t*)0x7fff001feecf = t339;
    *(uint8_t*)0x7fff001feece = t340;
    *(uint8_t*)0x7fff001feecd = t341;
    *(uint8_t*)0x7fff001feecc = t342;
    *(uint8_t*)0x7fff001feecb = t343;
    *(uint8_t*)0x7fff001feeca = t344;
    *(uint8_t*)0x7fff001feec9 = t345;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t346;
    *(uint8_t*)0x7fff001fee26 = t347;
    *(uint8_t*)0x7fff001fee25 = t348;
    *(uint8_t*)0x7fff001fee24 = t349;
    *(uint8_t*)0x7fff001fee23 = t350;
    *(uint8_t*)0x7fff001fee22 = t351;
    *(uint8_t*)0x7fff001fee21 = t352;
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
    *(uint8_t*)0x7fff001fef2f = t353;
    *(uint8_t*)0x7fff001fef2e = t354;
    *(uint8_t*)0x7fff001fef2d = t355;
    *(uint8_t*)0x7fff001fef2c = t356;
    *(uint8_t*)0x7fff001fef2b = t357;
    *(uint8_t*)0x7fff001fef2a = t358;
    *(uint8_t*)0x7fff001fef29 = t359;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t360;
    *(uint8_t*)0x7fff001fef3e = t361;
    *(uint8_t*)0x7fff001fef3d = t362;
    *(uint8_t*)0x7fff001fef3c = t363;
    *(uint8_t*)0x7fff001fef3b = t364;
    *(uint8_t*)0x7fff001fef3a = t365;
    *(uint8_t*)0x7fff001fef39 = t366;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t367;
    *(uint8_t*)0x7fff001fef46 = t368;
    *(uint8_t*)0x7fff001fef45 = t369;
    *(uint8_t*)0x7fff001fef44 = t370;
    *(uint8_t*)0x7fff001fef43 = t371;
    *(uint8_t*)0x7fff001fef42 = t372;
    *(uint8_t*)0x7fff001fef41 = t373;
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
    *(uint8_t*)0x7fff001fef67 = t374;
    *(uint8_t*)0x7fff001fef66 = t375;
    *(uint8_t*)0x7fff001fef65 = t376;
    *(uint8_t*)0x7fff001fef64 = t377;
    *(uint8_t*)0x7fff001fef63 = t378;
    *(uint8_t*)0x7fff001fef62 = t379;
    *(uint8_t*)0x7fff001fef61 = t380;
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
    *(uint8_t*)0x7fff001fef97 = t381;
    *(uint8_t*)0x7fff001fef96 = t382;
    *(uint8_t*)0x7fff001fef95 = t383;
    *(uint8_t*)0x7fff001fef94 = t384;
    *(uint8_t*)0x7fff001fef93 = t385;
    *(uint8_t*)0x7fff001fef92 = t386;
    *(uint8_t*)0x7fff001fef91 = t387;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t388;
    *(uint8_t*)0x7fff001fef9e = t389;
    *(uint8_t*)0x7fff001fef9d = t390;
    *(uint8_t*)0x7fff001fef9c = t391;
    *(uint8_t*)0x7fff001fef9b = t392;
    *(uint8_t*)0x7fff001fef9a = t393;
    *(uint8_t*)0x7fff001fef99 = t394;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t395;
    *(uint8_t*)0x7fff001fefb6 = t396;
    *(uint8_t*)0x7fff001fefb5 = t397;
    *(uint8_t*)0x7fff001fefb4 = t398;
    *(uint8_t*)0x7fff001fefb3 = t399;
    *(uint8_t*)0x7fff001fefb2 = t400;
    *(uint8_t*)0x7fff001fefb1 = t401;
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

    // 0x14040b947: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a61f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a6207: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401a621c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1404f9b15: push rbp
    *(uint8_t*)0x7fff001fee37 = t374;
    *(uint8_t*)0x7fff001fee36 = t375;
    *(uint8_t*)0x7fff001fee35 = t376;
    *(uint8_t*)0x7fff001fee34 = t377;
    *(uint8_t*)0x7fff001fee33 = t378;
    *(uint8_t*)0x7fff001fee32 = t379;
    *(uint8_t*)0x7fff001fee31 = t380;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404f9b24: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xfc;
    *(uint8_t*)0x7fff001fed86 = 0x46;
    *(uint8_t*)0x7fff001fed85 = 0x72;
    *(uint8_t*)0x7fff001fed84 = 0x55;
    *(uint8_t*)0x7fff001fed83 = 0x85;
    *(uint8_t*)0x7fff001fed82 = 0x4;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x1404f9b30: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t402;
    *(uint8_t*)0x7fff001fede6 = t403;
    *(uint8_t*)0x7fff001fede5 = t404;
    *(uint8_t*)0x7fff001fede4 = t405;
    *(uint8_t*)0x7fff001fede3 = t406;
    *(uint8_t*)0x7fff001fede2 = t407;
    *(uint8_t*)0x7fff001fede1 = t408;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1404f9b39: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t409;
    *(uint8_t*)0x7fff001fed9e = t410;
    *(uint8_t*)0x7fff001fed9d = t411;
    *(uint8_t*)0x7fff001fed9c = t412;
    *(uint8_t*)0x7fff001fed9b = t413;
    *(uint8_t*)0x7fff001fed9a = t414;
    *(uint8_t*)0x7fff001fed99 = t415;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1404f9b50: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x4c;
    *(uint8_t*)0x7fff001fedde = 0xe7;
    *(uint8_t*)0x7fff001feddd = 0xd5;
    *(uint8_t*)0x7fff001feddc = 0x5a;
    *(uint8_t*)0x7fff001feddb = 0x26;
    *(uint8_t*)0x7fff001fedda = 0x56;
    *(uint8_t*)0x7fff001fedd9 = 0xdd;
    *(uint64_t*)0x7fff001fedd8 = v2846;

    // 0x1404f9b6b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x132fc399dd72a1ad;

    // 0x1404f9b6e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1404f9b7f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x132fc399dd72a1ae;

    // 0x1404f9b86: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2899;

    // 0x1404f9b94: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2914;

    // 0x1404f9bb0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2953;

    // 0x1404f9bbb: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2844;

    // 0x1404f9bca: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t416;
    *(uint8_t*)0x7fff001fedf6 = t417;
    *(uint8_t*)0x7fff001fedf5 = t418;
    *(uint8_t*)0x7fff001fedf4 = t419;
    *(uint8_t*)0x7fff001fedf3 = t420;
    *(uint8_t*)0x7fff001fedf2 = t421;
    *(uint8_t*)0x7fff001fedf1 = t422;
    *(uint64_t*)0x7fff001fedf0 = v2997;

    // 0x1404f9bd6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3010;

    // 0x1404f9be5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3023;

    // 0x1404f9bf1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t423;
    *(uint8_t*)0x7fff001fecf6 = t424;
    *(uint8_t*)0x7fff001fecf5 = t425;
    *(uint8_t*)0x7fff001fecf4 = t426;
    *(uint8_t*)0x7fff001fecf3 = t427;
    *(uint8_t*)0x7fff001fecf2 = t428;
    *(uint8_t*)0x7fff001fecf1 = t429;
    *(uint64_t*)0x7fff001fecf0 = v3036;

    // 0x1404f9c00: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t430;
    *(uint8_t*)0x7fff001fed96 = t431;
    *(uint8_t*)0x7fff001fed95 = t432;
    *(uint8_t*)0x7fff001fed94 = t433;
    *(uint8_t*)0x7fff001fed93 = t434;
    *(uint8_t*)0x7fff001fed92 = t435;
    *(uint8_t*)0x7fff001fed91 = t436;
    *(uint64_t*)0x7fff001fed90 = v3049;

    // 0x1404f9c0f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t437;
    *(uint8_t*)0x7fff001fed8e = t438;
    *(uint8_t*)0x7fff001fed8d = t439;
    *(uint8_t*)0x7fff001fed8c = t440;
    *(uint8_t*)0x7fff001fed8b = t441;
    *(uint8_t*)0x7fff001fed8a = t442;
    *(uint8_t*)0x7fff001fed89 = t443;
    *(uint64_t*)0x7fff001fed88 = v3062;

    // 0x1404f9c39: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xfc;
    *(uint8_t*)0x7fff001fecfe = 0x56;
    *(uint8_t*)0x7fff001fecfd = 0xd5;
    *(uint8_t*)0x7fff001fecfc = 0xa3;
    *(uint8_t*)0x7fff001fecfb = 0x65;
    *(uint8_t*)0x7fff001fecfa = 0x36;
    *(uint8_t*)0x7fff001fecf9 = 0x4c;
    *(uint64_t*)0x7fff001fecf8 = v3083;

    // 0x1404f9c43: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x3;
    *(uint8_t*)0x7fff001fecee = 0xd2;
    *(uint8_t*)0x7fff001feced = 0x78;
    *(uint8_t*)0x7fff001fecec = 0x58;
    *(uint8_t*)0x7fff001feceb = 0x6;
    *(uint8_t*)0x7fff001fecea = 0xce;
    *(uint8_t*)0x7fff001fece9 = 0xb2;
    *(uint64_t*)0x7fff001fece8 = v3102;

    // 0x1404f9c58: mov eax, r11d
    *(bytes<0>*)<sym> = t444;

    // 0x1404f9c5b: and eax, 0x1ffffc
    *(bytes<0>*)<sym> = t445;

    // 0x1404f9c62: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t446;
    *(uint8_t*)0x7fff001fee22 = t447;
    *(uint8_t*)0x7fff001fee21 = t448;
    *(uint32_t*)0x7fff001fee20 = v3130;

    // 0x1404f9c65: lea ecx, [r8 + r11]
    *(bytes<0>*)<sym> = t444;

    // 0x1404f9c6e: and ecx, eax
    *(bytes<0>*)<sym> = t449;

    // 0x1404f9c7e: mov ebx, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x1404f9c81: and ebx, eax
    *(bytes<0>*)<sym> = t451;

    // 0x1404f9c83: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = t452;
    *(uint8_t*)0x7fff001fedfa = t453;
    *(uint8_t*)0x7fff001fedf9 = t454;
    *(uint32_t*)0x7fff001fedf8 = v3181;

    // 0x1404f9c89: cmp edi, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x1404f9c8f: add esi, r13d
    *(bytes<0>*)<sym> = t456;

    // 0x1404f9c92: lea eax, [rsi + r14]
    *(bytes<0>*)<sym> = t457;

    // 0x1404f9ca4: and edx, eax
    *(bytes<0>*)<sym> = t458;

    // 0x1404f9cb4: mov r15d, r10d
    *(bytes<0>*)<sym> = t459;

    // 0x1404f9cb7: and r15d, eax
    *(bytes<0>*)<sym> = t460;

    // 0x1404f9cba: mov dword ptr [rbp - 0x30], r15d
    *(uint8_t*)0x7fff001fee03 = t461;
    *(uint8_t*)0x7fff001fee02 = t462;
    *(uint8_t*)0x7fff001fee01 = t463;
    *(uint32_t*)0x7fff001fee00 = v3272;

    // 0x1404f9cbe: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1404f9cc8: cmp ebx, edx
    *(bytes<0>*)<sym> = t464;

    // 0x1404f9cd0: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t465;

    // 0x1404f9cd9: mov eax, edx
    *(bytes<0>*)<sym> = t466;

    // 0x1404f9cdb: and eax, r13d
    *(bytes<0>*)<sym> = t467;

    // 0x1404f9cde: or eax, r12d
    *(bytes<0>*)<sym> = t468;

    // 0x1404f9ce3: lea esi, [rax + r10]
    *(bytes<0>*)<sym> = t469;

    // 0x1404f9d02: and edi, esi
    *(bytes<0>*)<sym> = t470;

    // 0x1404f9d0f: xor r8d, esi
    *(bytes<0>*)<sym> = t471;

    // 0x1404f9d12: cmp r15d, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1404f9d1f: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t473;

    // 0x1404f9d30: movzx eax, al
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x1404f9d92: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdde00534f7ec34fa;

    // 0x1404f9d98: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3572;

    // 0x1404f9dd5: lea r9d, [rax + r11]
    *(bytes<0>*)<sym> = t444;

    // 0x1404f9dde: and r9d, edx
    *(bytes<0>*)<sym> = t476;

    // 0x1404f9ded: cmp dword ptr [rbp - 0x10], r9d
    *(bytes<0>*)<sym> = t477;

    // 0x1404f9df4: add r8d, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1404f9df7: add r14d, r8d
    *(bytes<0>*)<sym> = t479;

    // 0x1404f9e04: and ecx, edx
    *(bytes<0>*)<sym> = t480;

    // 0x1404f9e12: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3662;

    // 0x1404f9e1d: cmp dword ptr [rbp - 0x38], ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1404f9e26: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t482;

    // 0x1404f9e30: mov r8d, ecx
    *(bytes<0>*)<sym> = t483;

    // 0x1404f9e33: and r8d, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1404f9e36: or r8d, r14d
    *(bytes<0>*)<sym> = t485;

    // 0x1404f9e3c: add r10d, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x1404f9e5d: xor r10d, esi
    *(bytes<0>*)<sym> = t471;

    // 0x1404f9e60: and ebx, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x1404f9e63: cmp dword ptr [rbp - 0x30], ebx
    *(bytes<0>*)<sym> = t488;

    // 0x1404f9e6e: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t489;

    // 0x1404f9e80: movzx eax, al
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x1404f9ea5: lea r12d, [rdi + rdx]
    *(bytes<0>*)<sym> = t492;

    // 0x1404f9ec6: mov r14d, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1404f9ec9: and r14d, r10d
    *(bytes<0>*)<sym> = t493;

    // 0x1404f9ecc: and r8d, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x1404f9ecf: and r12d, r10d
    *(bytes<0>*)<sym> = t494;

    // 0x1404f9ed9: mov ecx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1404f9edb: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t495;
    *(uint8_t*)0x7fff001fed0e = t496;
    *(uint8_t*)0x7fff001fed0d = t497;
    *(uint8_t*)0x7fff001fed0c = t498;
    *(uint8_t*)0x7fff001fed0b = t499;
    *(uint8_t*)0x7fff001fed0a = t500;
    *(uint8_t*)0x7fff001fed09 = t501;
    *(uint64_t*)0x7fff001fed08 = v3950;

    // 0x1404f9ee2: shr ecx, 0xc
    *(bytes<0>*)<sym> = t502;

    // 0x1404f9ee9: and ecx, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x1404f9ef6: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f01: cmp r12w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f0f: and r8d, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x1404f9f18: and r10d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x1404f9f1b: shl eax, 0xc
    *(bytes<0>*)<sym> = t505;

    // 0x1404f9f1e: or eax, r12d
    *(bytes<0>*)<sym> = t506;

    // 0x1404f9f24: mov r12d, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1404f9f27: shr r12d, 0x18
    *(bytes<0>*)<sym> = t507;

    // 0x1404f9f2e: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f38: test r13d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f49: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f56: test r15d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f73: movzx ecx, r12b
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x1404f9f77: shl ecx, 0x18
    *(bytes<0>*)<sym> = t510;

    // 0x1404f9f7f: and eax, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1404f9f81: or eax, ecx
    *(bytes<0>*)<sym> = t512;

    // 0x1404fa031: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4518;

    // 0x1404fa05d: mov dword ptr [rbx + r9], eax
    *(uint8_t*)0x7fff001feda3 = t513;
    *(uint8_t*)0x7fff001feda2 = t514;
    *(uint8_t*)0x7fff001feda1 = t515;
    *(uint32_t*)0x7fff001feda0 = v4338;

    // 0x1404fa07d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4612;

    // 0x1404fa0c7: cmp r8, rcx
    *(bytes<0>*)<sym> = t516;

    // 0x1404fa0cd: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4716;

    // 0x1404fa0dc: and ecx, eax
    *(bytes<0>*)<sym> = t517;

    // 0x1404fa0e1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t518;
    *(uint8_t*)0x7fff001fee06 = t519;
    *(uint8_t*)0x7fff001fee05 = t520;
    *(uint8_t*)0x7fff001fee04 = t521;
    *(uint8_t*)0x7fff001fee03 = t522;
    *(uint8_t*)0x7fff001fee02 = t523;
    *(uint8_t*)0x7fff001fee01 = t524;
    *(uint64_t*)0x7fff001fee00 = v4734;

    // 0x1404fa158: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t525;
    *(uint8_t*)0x7fff001fedc6 = t526;
    *(uint8_t*)0x7fff001fedc5 = t527;
    *(uint8_t*)0x7fff001fedc4 = t528;
    *(uint8_t*)0x7fff001fedc3 = t529;
    *(uint8_t*)0x7fff001fedc2 = t530;
    *(uint8_t*)0x7fff001fedc1 = t531;
    *(uint64_t*)0x7fff001fedc0 = v4871;

    // 0x1404fa173: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t532;
    *(uint8_t*)0x7fff001fedb6 = t533;
    *(uint8_t*)0x7fff001fedb5 = t534;
    *(uint8_t*)0x7fff001fedb4 = t535;
    *(uint8_t*)0x7fff001fedb3 = t536;
    *(uint8_t*)0x7fff001fedb2 = t537;
    *(uint8_t*)0x7fff001fedb1 = t538;
    *(uint64_t*)0x7fff001fedb0 = v4908;

    // 0x1404fa186: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4925;

    // 0x1404fa1a0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t539;
    *(uint8_t*)0x7fff001fed56 = t540;
    *(uint8_t*)0x7fff001fed55 = t541;
    *(uint8_t*)0x7fff001fed54 = t542;
    *(uint8_t*)0x7fff001fed53 = t543;
    *(uint8_t*)0x7fff001fed52 = t544;
    *(uint8_t*)0x7fff001fed51 = t545;
    *(uint64_t*)0x7fff001fed50 = v4956;

    // 0x1404fa1b4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xad8817cc9893ea80;

    // 0x1404fa1bb: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v4992;

    // 0x1404fa246: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x1;
    *(uint8_t*)0x7fff001fed59 = 0x60;
    *(uint64_t*)0x7fff001fed58 = v5153;

    // 0x1404fa286: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t546;
    *(uint8_t*)0x7fff001fed2e = t547;
    *(uint8_t*)0x7fff001fed2d = t548;
    *(uint8_t*)0x7fff001fed2c = t549;
    *(uint8_t*)0x7fff001fed2b = t550;
    *(uint8_t*)0x7fff001fed2a = t551;
    *(uint8_t*)0x7fff001fed29 = t552;
    *(uint64_t*)0x7fff001fed28 = v5227;

    // 0x1404fa2d3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t553;
    *(uint8_t*)0x7fff001fed46 = t554;
    *(uint8_t*)0x7fff001fed45 = t555;
    *(uint8_t*)0x7fff001fed44 = t556;
    *(uint8_t*)0x7fff001fed43 = t557;
    *(uint8_t*)0x7fff001fed42 = t558;
    *(uint8_t*)0x7fff001fed41 = t559;
    *(uint64_t*)0x7fff001fed40 = v5318;

    // 0x1404fa33e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t560;
    *(uint8_t*)0x7fff001fed3e = t561;
    *(uint8_t*)0x7fff001fed3d = t562;
    *(uint8_t*)0x7fff001fed3c = t563;
    *(uint8_t*)0x7fff001fed3b = t564;
    *(uint8_t*)0x7fff001fed3a = t565;
    *(uint8_t*)0x7fff001fed39 = t566;
    *(uint64_t*)0x7fff001fed38 = v5438;

    // 0x1404fa35f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t567;
    *(uint8_t*)0x7fff001fed4e = t568;
    *(uint8_t*)0x7fff001fed4d = t569;
    *(uint8_t*)0x7fff001fed4c = t570;
    *(uint8_t*)0x7fff001fed4b = t571;
    *(uint8_t*)0x7fff001fed4a = t572;
    *(uint8_t*)0x7fff001fed49 = t573;
    *(uint64_t*)0x7fff001fed48 = v5478;

    // 0x1404fa36a: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5498;

    // 0x1404fa38c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5531;

    // 0x1404fa3b2: and ecx, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x1404fa3b8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t575;
    *(uint8_t*)0x7fff001fee16 = t576;
    *(uint8_t*)0x7fff001fee15 = t577;
    *(uint8_t*)0x7fff001fee14 = t578;
    *(uint8_t*)0x7fff001fee13 = t579;
    *(uint8_t*)0x7fff001fee12 = t580;
    *(uint8_t*)0x7fff001fee11 = t581;
    *(uint64_t*)0x7fff001fee10 = v5584;

    // 0x1404fa3eb: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t582;
    *(uint8_t*)0x7fff001fed36 = t583;
    *(uint8_t*)0x7fff001fed35 = t584;
    *(uint8_t*)0x7fff001fed34 = t585;
    *(uint8_t*)0x7fff001fed33 = t586;
    *(uint8_t*)0x7fff001fed32 = t587;
    *(uint8_t*)0x7fff001fed31 = t588;
    *(uint64_t*)0x7fff001fed30 = v5655;

    // 0x1404fa4bd: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe8;

    // 0x1404fa4db: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5934;

    // 0x1404fa527: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x39e891301eafb38f;

    // 0x1404fa55f: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v6088;

    // 0x1404fa654: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6382;

    // 0x1404fa6a1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd1f61c33deb8f1d1;

    // 0x1404fa6b7: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6497;

    // 0x1404fa70a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t589;
    *(uint8_t*)0x7fff001fee26 = t590;
    *(uint8_t*)0x7fff001fee25 = t591;
    *(uint8_t*)0x7fff001fee24 = t592;
    *(uint8_t*)0x7fff001fee23 = t593;
    *(uint8_t*)0x7fff001fee22 = t594;
    *(uint8_t*)0x7fff001fee21 = t595;
    *(uint64_t*)0x7fff001fee20 = v6621;

    // 0x1404fa785: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fa78b: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x64e69c;

    // 0x1404fa7d2: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fa7e1: mov qword ptr [r10 + r9], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6920;

    // 0x1404fa7f8: cmp edx, esi
    *(bytes<0>*)<sym> = 0xc4222;

    // 0x1404fa847: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7078;

    // 0x1404fa8a6: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7208;

    // 0x1404fa8b1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t596;
    *(uint8_t*)0x7fff001fedb6 = t597;
    *(uint8_t*)0x7fff001fedb5 = t598;
    *(uint8_t*)0x7fff001fedb4 = t599;
    *(uint8_t*)0x7fff001fedb3 = t600;
    *(uint8_t*)0x7fff001fedb2 = t601;
    *(uint8_t*)0x7fff001fedb1 = t602;
    *(uint64_t*)0x7fff001fedb0 = v7230;

    // 0x1404fa8df: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t603;
    *(uint8_t*)0x7fff001fedbe = t604;
    *(uint8_t*)0x7fff001fedbd = t605;
    *(uint8_t*)0x7fff001fedbc = t606;
    *(uint8_t*)0x7fff001fedbb = t607;
    *(uint8_t*)0x7fff001fedba = t608;
    *(uint8_t*)0x7fff001fedb9 = t609;
    *(uint64_t*)0x7fff001fedb8 = v7265;

    // 0x1404fa902: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t610;
    *(uint8_t*)0x7fff001fedc6 = t611;
    *(uint8_t*)0x7fff001fedc5 = t612;
    *(uint8_t*)0x7fff001fedc4 = t613;
    *(uint8_t*)0x7fff001fedc3 = t614;
    *(uint8_t*)0x7fff001fedc2 = t615;
    *(uint8_t*)0x7fff001fedc1 = t616;
    *(uint64_t*)0x7fff001fedc0 = v7311;

    // 0x1404fa93f: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7385;

    // 0x1404fa970: cmp ecx, 0xefe44c
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fa97c: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fa982: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1404fa9ad: cmp r15, r9
    *(bytes<0>*)<sym> = v7343;

    // 0x1404fa9c8: mov qword ptr [r12 + r15], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v7574;

    // 0x1404fa9f3: cmp rsi, r9
    *(bytes<0>*)<sym> = v7641;

    // 0x1404faa55: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404faa5d: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404faa6e: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404faa7d: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404fab8f: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t617;
    *(uint8_t*)0x7fff001fee46 = t618;
    *(uint8_t*)0x7fff001fee45 = t619;
    *(uint8_t*)0x7fff001fee44 = t620;
    *(uint8_t*)0x7fff001fee43 = t621;
    *(uint8_t*)0x7fff001fee42 = t622;
    *(uint8_t*)0x7fff001fee41 = t623;
    *(uint64_t*)0x7fff001fee40 = v8208;

    // 0x1404fab97: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t624;
    *(uint8_t*)0x7fff001fee4e = t625;
    *(uint8_t*)0x7fff001fee4d = t626;
    *(uint8_t*)0x7fff001fee4c = t627;
    *(uint8_t*)0x7fff001fee4b = t628;
    *(uint8_t*)0x7fff001fee4a = t629;
    *(uint8_t*)0x7fff001fee49 = t630;
    *(uint64_t*)0x7fff001fee48 = v8221;

    // 0x1404fab9c: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t631;
    *(uint8_t*)0x7fff001fee76 = t632;
    *(uint8_t*)0x7fff001fee75 = t633;
    *(uint8_t*)0x7fff001fee74 = t634;
    *(uint8_t*)0x7fff001fee73 = t635;
    *(uint8_t*)0x7fff001fee72 = t636;
    *(uint8_t*)0x7fff001fee71 = t637;
    *(uint64_t*)0x7fff001fee70 = v8064;

    // 0x1404faba1: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t638;
    *(uint8_t*)0x7fff001fef36 = t639;
    *(uint8_t*)0x7fff001fef35 = t640;
    *(uint8_t*)0x7fff001fef34 = t641;
    *(uint8_t*)0x7fff001fef33 = t642;
    *(uint8_t*)0x7fff001fef32 = t643;
    *(uint8_t*)0x7fff001fef31 = t644;
    *(uint64_t*)0x7fff001fef30 = v8127;

    // 0x1404fabb1: movzx edi, dil
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1404fabeb: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t647;
    *(uint8_t*)0x7fff001fef46 = t648;
    *(uint8_t*)0x7fff001fef45 = t649;
    *(uint8_t*)0x7fff001fef44 = t650;
    *(uint8_t*)0x7fff001fef43 = t651;
    *(uint8_t*)0x7fff001fef42 = t652;
    *(uint8_t*)0x7fff001fef41 = t653;
    *(uint64_t*)0x7fff001fef40 = v8337;

    // 0x1404fac0b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t654;
    *(uint8_t*)0x7fff001fef9e = t655;
    *(uint8_t*)0x7fff001fef9d = t656;
    *(uint8_t*)0x7fff001fef9c = t657;
    *(uint8_t*)0x7fff001fef9b = t658;
    *(uint8_t*)0x7fff001fef9a = t659;
    *(uint8_t*)0x7fff001fef99 = t660;
    *(uint64_t*)0x7fff001fef98 = v8379;

    // 0x1404fac30: imul edx, edi
    *(bytes<0>*)<sym> = t661;

    // 0x1404fac33: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t662;

    // 0x1404fac36: add esi, 0x53b798db
    *(bytes<0>*)<sym> = t663;

    // 0x1404facae: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t664;
    *(uint8_t*)0x7fff001fefb6 = t665;
    *(uint8_t*)0x7fff001fefb5 = t666;
    *(uint8_t*)0x7fff001fefb4 = t667;
    *(uint8_t*)0x7fff001fefb3 = t668;
    *(uint8_t*)0x7fff001fefb2 = t669;
    *(uint8_t*)0x7fff001fefb1 = t670;
    *(uint64_t*)0x7fff001fefb0 = v8597;

    // 0x1404fad03: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t671;
    *(uint8_t*)0x7fff001fefde = t672;
    *(uint8_t*)0x7fff001fefdd = t673;
    *(uint8_t*)0x7fff001fefdc = t674;
    *(uint8_t*)0x7fff001fefdb = t675;
    *(uint8_t*)0x7fff001fefda = t676;
    *(uint8_t*)0x7fff001fefd9 = t677;
    *(uint64_t*)0x7fff001fefd8 = v8682;

    // 0x1404fad18: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8703;

    // 0x1403e94ef: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x94;
    *(uint64_t*)0x7fff001fee38 = 0x1403e94f4;

    // 0x1403e94fc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x95;
    *(uint64_t*)0x7fff001feff8 = 0x1403e9500;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t678;
    *(uint8_t*)0x7fff001feff6 = t679;
    *(uint8_t*)0x7fff001feff5 = t680;
    *(uint8_t*)0x7fff001feff4 = t681;
    *(uint8_t*)0x7fff001feff3 = t682;
    *(uint8_t*)0x7fff001feff2 = t683;
    *(uint8_t*)0x7fff001feff1 = t684;
    *(uint64_t*)0x7fff001feff0 = v8910;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t685;
    *(uint8_t*)0x7fff001fefee = t686;
    *(uint8_t*)0x7fff001fefed = t687;
    *(uint8_t*)0x7fff001fefec = t688;
    *(uint8_t*)0x7fff001fefeb = t689;
    *(uint8_t*)0x7fff001fefea = t690;
    *(uint8_t*)0x7fff001fefe9 = t691;
    *(uint64_t*)0x7fff001fefe8 = v8918;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t692;
    *(uint8_t*)0x7fff001fefe6 = t693;
    *(uint8_t*)0x7fff001fefe5 = t694;
    *(uint8_t*)0x7fff001fefe4 = t695;
    *(uint8_t*)0x7fff001fefe3 = t696;
    *(uint8_t*)0x7fff001fefe2 = t697;
    *(uint8_t*)0x7fff001fefe1 = t698;
    *(uint64_t*)0x7fff001fefe0 = v8950;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t699;
    *(uint8_t*)0x7fff001fefde = t700;
    *(uint8_t*)0x7fff001fefdd = t701;
    *(uint8_t*)0x7fff001fefdc = t702;
    *(uint8_t*)0x7fff001fefdb = t703;
    *(uint8_t*)0x7fff001fefda = t704;
    *(uint8_t*)0x7fff001fefd9 = t705;
    *(uint64_t*)0x7fff001fefd8 = v8948;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff087 = t706;
    *(uint8_t*)0x7fff001ff086 = t707;
    *(uint8_t*)0x7fff001ff085 = t708;
    *(uint8_t*)0x7fff001ff084 = t709;
    *(uint8_t*)0x7fff001ff083 = t710;
    *(uint8_t*)0x7fff001ff082 = t711;
    *(uint8_t*)0x7fff001ff081 = t712;
    *(uint64_t*)0x7fff001ff080 = v8904;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x224a70f592e6dbc3: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t713;
    *(uint8_t*)0x224a70f592e6dbc3 = t713;

    // 0x224a70f592e6dbc5: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t714;
    *(uint8_t*)0x224a70f592e6dbc3 = t714;

    // 0x224a70f592e6dbc7: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t715;
    *(uint8_t*)0x224a70f592e6dbc3 = t715;

    // 0x224a70f592e6dbc9: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t716;
    *(uint8_t*)0x224a70f592e6dbc3 = t716;

    // 0x224a70f592e6dbcb: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t717;
    *(uint8_t*)0x224a70f592e6dbc3 = t717;

    // 0x224a70f592e6dbcd: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t718;
    *(uint8_t*)0x224a70f592e6dbc3 = t718;

    // 0x224a70f592e6dbcf: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t719;
    *(uint8_t*)0x224a70f592e6dbc3 = t719;

    // 0x224a70f592e6dbd1: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t720;
    *(uint8_t*)0x224a70f592e6dbc3 = t720;

    // 0x224a70f592e6dbd3: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t721;
    *(uint8_t*)0x224a70f592e6dbc3 = t721;

    // 0x224a70f592e6dbd5: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t722;
    *(uint8_t*)0x224a70f592e6dbc3 = t722;

    // 0x224a70f592e6dbd7: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t723;
    *(uint8_t*)0x224a70f592e6dbc3 = t723;

    // 0x224a70f592e6dbd9: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t724;
    *(uint8_t*)0x224a70f592e6dbc3 = t724;

    // 0x224a70f592e6dbdb: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t725;
    *(uint8_t*)0x224a70f592e6dbc3 = t725;

    // 0x224a70f592e6dbdd: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t726;
    *(uint8_t*)0x224a70f592e6dbc3 = t726;

    // 0x224a70f592e6dbdf: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t727;
    *(uint8_t*)0x224a70f592e6dbc3 = t727;

    // 0x224a70f592e6dbe1: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t728;
    *(uint8_t*)0x224a70f592e6dbc3 = t728;

    // 0x224a70f592e6dbe3: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t729;
    *(uint8_t*)0x224a70f592e6dbc3 = t729;

    // 0x224a70f592e6dbe5: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t730;
    *(uint8_t*)0x224a70f592e6dbc3 = t730;

    // 0x224a70f592e6dbe7: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t731;
    *(uint8_t*)0x224a70f592e6dbc3 = t731;

    // 0x224a70f592e6dbe9: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t732;
    *(uint8_t*)0x224a70f592e6dbc3 = t732;

    // 0x224a70f592e6dbeb: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t733;
    *(uint8_t*)0x224a70f592e6dbc3 = t733;

    // 0x224a70f592e6dbed: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t734;
    *(uint8_t*)0x224a70f592e6dbc3 = t734;

    // 0x224a70f592e6dbef: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t735;
    *(uint8_t*)0x224a70f592e6dbc3 = t735;

    // 0x224a70f592e6dbf1: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t736;
    *(uint8_t*)0x224a70f592e6dbc3 = t736;

    // 0x224a70f592e6dbf3: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t737;
    *(uint8_t*)0x224a70f592e6dbc3 = t737;

    // 0x224a70f592e6dbf5: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t738;
    *(uint8_t*)0x224a70f592e6dbc3 = t738;

    // 0x224a70f592e6dbf7: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t739;
    *(uint8_t*)0x224a70f592e6dbc3 = t739;

    // 0x224a70f592e6dbf9: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t740;
    *(uint8_t*)0x224a70f592e6dbc3 = t740;

    // 0x224a70f592e6dbfb: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t741;
    *(uint8_t*)0x224a70f592e6dbc3 = t741;

    // 0x224a70f592e6dbfd: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t742;
    *(uint8_t*)0x224a70f592e6dbc3 = t742;

    // 0x224a70f592e6dbff: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t743;
    *(uint8_t*)0x224a70f592e6dbc3 = t743;

    // 0x224a70f592e6dc01: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t744;
    *(uint8_t*)0x224a70f592e6dbc3 = t744;

    // 0x224a70f592e6dc03: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t745;
    *(uint8_t*)0x224a70f592e6dbc3 = t745;

    // 0x224a70f592e6dc05: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t746;
    *(uint8_t*)0x224a70f592e6dbc3 = t746;

    // 0x224a70f592e6dc07: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t747;
    *(uint8_t*)0x224a70f592e6dbc3 = t747;

    // 0x224a70f592e6dc09: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t748;
    *(uint8_t*)0x224a70f592e6dbc3 = t748;

    // 0x224a70f592e6dc0b: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t749;
    *(uint8_t*)0x224a70f592e6dbc3 = t749;

    // 0x224a70f592e6dc0d: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t750;
    *(uint8_t*)0x224a70f592e6dbc3 = t750;

    // 0x224a70f592e6dc0f: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t751;
    *(uint8_t*)0x224a70f592e6dbc3 = t751;

    // 0x224a70f592e6dc11: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t752;
    *(uint8_t*)0x224a70f592e6dbc3 = t752;

    // 0x224a70f592e6dc13: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t753;
    *(uint8_t*)0x224a70f592e6dbc3 = t753;

    // 0x224a70f592e6dc15: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t754;
    *(uint8_t*)0x224a70f592e6dbc3 = t754;

    // 0x224a70f592e6dc17: add byte ptr [rax], al
    *(uint8_t*)0x224a70f592e6dbc3 = t755;
    *(uint8_t*)0x224a70f592e6dbc3 = t755;
```
