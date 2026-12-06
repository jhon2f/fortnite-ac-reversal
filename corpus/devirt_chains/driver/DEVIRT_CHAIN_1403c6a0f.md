# Devirtualized pseudocode — chain driver_1403c6a0f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c6a0f` |
| seed | `0x82e716e671ff0b48` |
| insns_emulated | `3659` |
| expected_insns | `1181` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc21aa0e2de68c60e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1131 |
| raw mem_writes | 6029 |
| stmts after lifting | 2466 |
| constant-only writes before fold | 1245 |
| constant-only writes after fold  | 1245 |
| byte-stores coalesced | 116 |
| stmts killed by DCE | 662 |
| CSE duplicate RHS avoided | 78 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.75 |

## Final register state (meta.final_regs)

```
   rax = 0x203e7b6b0ec27c
   rcx = 0xd83126716f6442e2
   rdx = 0xc21aa0e2de68b364
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xc21aa0e2de68c610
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
  t147 = (v4948 + v4942)
  t148 = (v4898 - v4845)
  t149 = (v5005 - v4942)
  t150 = (v4389 ^ v5111)
  t151 = (v5113 * v5111)
  t152 = (v5124 >> 0x3c)
  t153 = (v5133 >> 0x20)
  t154 = (v5135 >> (zext<64>(extract<7:0>(v5126)) & 0x3f))
  t155 = (v5142 ^ v5120)
  t156 = (v5172 * v5111)
  t157 = (v5189 ^ v5185)
  t158 = (v5191 * v5185)
  t159 = (v5202 >> 0x3c)
  t160 = (v5211 >> 0x20)
  t161 = (v5213 >> (zext<64>(extract<7:0>(v5204)) & 0x3f))
  t162 = (v5183 ^ v4480)
  t163 = (v5220 ^ v5198)
  t164 = (v5247 * v5185)
  t165 = (v5260 ^ v5258)
  t166 = (v5262 * v5258)
  t167 = (v5273 >> 0x3c)
  t168 = (v5282 >> 0x20)
  t169 = (v5284 >> (zext<64>(extract<7:0>(v5275)) & 0x3f))
  t170 = (v5291 ^ v5269)
  t171 = (v5298 * v5258)
  t172 = (v5254 ^ v5305)
  t173 = (v5316 ^ v5309)
  t174 = (v5340 ^ v5338)
  t175 = (v5342 * v5338)
  t176 = (v5353 >> 0x3c)
  t177 = (v5362 >> 0x20)
  t178 = (v5364 >> (zext<64>(extract<7:0>(v5355)) & 0x3f))
  t179 = (v5371 ^ v5349)
  t180 = (v5378 * v5338)
  t181 = (v5385 ^ v5305)
  t182 = (v5398 ^ v5396)
  t183 = (v5400 * v5396)
  t184 = (v5411 >> 0x3c)
  t185 = (v5420 >> 0x20)
  t186 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
  t187 = (v5436 ^ v5389)
  t188 = (v5429 ^ v5407)
  t189 = (v5458 * v5396)
  t190 = (v5465 ^ v5305)
  t191 = (v5476 ^ v5469)
  t192 = (v5513 + v5234)
  t193 = (v5515 * v5523)
  t194 = (v5549 - v5525)
  t195 = (v5563 | v5325)
  t196 = (v5565 | v5485)
  t197 = concat(0x0, ((v5577 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v5583)
  t199 = (v5606 ^ v5604)
  t200 = (v5608 * v5604)
  t201 = (v5619 >> 0x3c)
  t202 = (v5628 >> 0x20)
  t203 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
  t204 = (v5637 ^ v5615)
  t205 = (v5644 * v5604)
  t206 = (v5651 ^ v5305)
  t207 = (v5559 + v5525)
  t208 = (v5681 - v5673)
  t209 = (v5691 + v5683)
  t210 = (v5693 * v5591)
  t211 = (v5743 + v5673)
  t212 = (v5924 - v5747)
  t213 = (v6119 - v5747)
  t214 = (v6126 - v5947)
  t215 = (v6182 + v6134)
  t216 = (v6341 + v5747)
  t217 = (v6364 - v6343)
  t218 = (v6343 + v2805)
  t219 = (v6568 - v5747)
  t220 = (v6575 - v5947)
  t221 = (v6607 + v6599)
  t222 = (v6642 - v6649)
  t223 = (v6659 + v6651)
  t224 = (v6661 * v5523)
  t225 = (v6816 + v6814)
  t226 = (v7018 + v6669)
  t227 = (v7030 - v7020)
  t228 = (v7011 + v7032)
  t229 = (v7040 + v7002)
  t230 = (v6669 + v7056)
  t231 = (v7028 - v7060)
  t232 = (v7107 ^ v3049)
  t233 = (v7115 + v7032)
  t234 = (v7122 - v7056)
  t235 = (v7056 + v7020)
  t236 = (v7146 * v5584)
  t237 = (v7130 - v7148)
  t238 = (v7068 - v7148)
  t239 = (v7138 + v7148)
  t240 = (v7160 - v7176)
  t241 = (v7168 + v7176)
  t242 = (v7196 + v7188)
  t243 = (v5523 * v7249)
  t244 = (v7255 * v7251)
  t245 = (v7263 * v7251)
  t246 = (v7261 + v7249)
  t247 = (v7946 - v2831)
  t248 = (v7948 + v7937)
  t249 = (v7956 + v7972)
  t250 = (v7993 + v7989)
  t251 = (v7944 - v7989)
  t252 = (v8011 | v7987)
  t253 = (v8035 | v8042)
  t254 = (v8003 * v8053)
  t255 = (v8060 + v7995)
  t256 = (v8082 | v4716)
  t257 = (v8084 | v8042)
  t258 = (v8029 | v8091)
  t259 = (v8107 | v8098)
  t260 = (v8114 * v8074)
  t261 = (v8125 + v8121)
  t262 = (v8135 | v5318)
  t263 = (v8157 + v8155)
  t264 = (v8159 - v8148)
  t265 = concat(extract<63:8>(v8167), 0xfa)
  t266 = (v8137 | v5438)
  t267 = concat(extract<63:8>(v8127), ((v8204 == 0) ? 0x1 : 0x0))
  t268 = concat(0x0, (0xfa & ((v8204 == 0) ? 0x1 : 0x0)))
  t269 = zext<?>(v8273)
  t270 = (v8274 | v8042)
  t271 = (v8276 * v8175)
  t272 = (v8299 - v8283)
  t273 = (v8283 + v8307)
  t274 = (v8356 * v8367)
  t275 = zext<?>(v8426)
  t276 = zext<?>(v8431)
  t277 = zext<?>(v8434)
  t278 = (v8443 * v8435)
  t279 = (v8449 * v8435)
  t280 = (v8424 + v8451)
  t281 = (v8455 * v8463)
  t282 = (v8445 + v8465)
  t283 = (v8451 - v8465)
  t284 = (v8307 + v8477)
  t285 = (v8493 + v8477)
  t286 = (v8477 + v8155)
  t287 = (v8469 + v8513)
  t288 = (v8495 - v8513)
  t289 = (v8503 - v8513)
  t290 = (v8541 * v8033)
  t291 = (v8517 + v8543)
  t292 = (v8533 - v8543)
  t293 = (v8525 - v8543)
  t294 = (v8547 + v8571)
  t295 = (v8583 - v8571)
  t296 = (v8620 + v5227)
  t297 = (v8628 * v8463)
  t298 = (v8640 + v8618)
  t299 = (v8642 - v8636)
  t300 = (v8658 + v8650)
  t301 = (v8668 + v8636)
  t302 = (v8660 * v8033)
  t303 = (v8670 + v8678)
  t304 = (v8722 * v8463)
  t305 = (v8728 * v8463)
  t306 = (v8734 + v8730)
  t307 = (v8730 - v8744)
  t308 = (v8756 + v8748)
  t309 = (v8758 * v8033)
  t310 = (v8748 - v8766)
  t311 = (v8778 + v8770)
  t312 = (v8770 - v8788)
  t313 = (v8800 + v8792)
  t314 = (v8724 + v3010)
  t315 = (v8814 + v8744)
  t316 = (v8822 + v8766)
  t317 = (v8830 + v8788)
  t318 = (v8854 + v8846)
  t319 = (v8856 + v6621)
  t320 = (v9012 * v9010)
  t321 = (v9018 >> 0x20)
  t322 = (v9027 >> 0x3c)
  t323 = (v9020 >> (zext<64>(extract<7:0>(v9029)) & 0x3f))
  t324 = (v9036 ^ v9014)
  t325 = (v9043 * v9010)
  t326 = (v9050 ^ v9008)
  t327 = concat(extract<63:8>(v8948), 0x0)
  t328 = (v9065 * v9054)
  t329 = (v9071 ^ v9008)
  t330 = (v9073 ^ v9067)
  t331 = (v9087 * v9054)
  t332 = (v9093 - v9089)
  t333 = extract<63:56>(v2048)
  t334 = extract<55:48>(v2048)
  t335 = extract<47:40>(v2048)
  t336 = extract<39:32>(v2048)
  t337 = extract<31:24>(v2048)
  t338 = extract<23:16>(v2048)
  t339 = extract<15:8>(v2048)
  t340 = extract<63:56>(v2050)
  t341 = extract<55:48>(v2050)
  t342 = extract<47:40>(v2050)
  t343 = extract<39:32>(v2050)
  t344 = extract<31:24>(v2050)
  t345 = extract<23:16>(v2050)
  t346 = extract<15:8>(v2050)
  t347 = extract<63:56>(v2054)
  t348 = extract<55:48>(v2054)
  t349 = extract<47:40>(v2054)
  t350 = extract<39:32>(v2054)
  t351 = extract<31:24>(v2054)
  t352 = extract<23:16>(v2054)
  t353 = extract<15:8>(v2054)
  t354 = extract<63:56>(v2058)
  t355 = extract<55:48>(v2058)
  t356 = extract<47:40>(v2058)
  t357 = extract<39:32>(v2058)
  t358 = extract<31:24>(v2058)
  t359 = extract<23:16>(v2058)
  t360 = extract<15:8>(v2058)
  t361 = extract<63:56>(v2056)
  t362 = extract<55:48>(v2056)
  t363 = extract<47:40>(v2056)
  t364 = extract<39:32>(v2056)
  t365 = extract<31:24>(v2056)
  t366 = extract<23:16>(v2056)
  t367 = extract<15:8>(v2056)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2053)
  t376 = extract<55:48>(v2053)
  t377 = extract<47:40>(v2053)
  t378 = extract<39:32>(v2053)
  t379 = extract<31:24>(v2053)
  t380 = extract<23:16>(v2053)
  t381 = extract<15:8>(v2053)
  t382 = extract<63:56>(v2055)
  t383 = extract<55:48>(v2055)
  t384 = extract<47:40>(v2055)
  t385 = extract<39:32>(v2055)
  t386 = extract<31:24>(v2055)
  t387 = extract<23:16>(v2055)
  t388 = extract<15:8>(v2055)
  t389 = extract<63:56>(v2057)
  t390 = extract<55:48>(v2057)
  t391 = extract<47:40>(v2057)
  t392 = extract<39:32>(v2057)
  t393 = extract<31:24>(v2057)
  t394 = extract<23:16>(v2057)
  t395 = extract<15:8>(v2057)
  t396 = extract<63:56>(v2403)
  t397 = extract<55:48>(v2403)
  t398 = extract<47:40>(v2403)
  t399 = extract<39:32>(v2403)
  t400 = extract<31:24>(v2403)
  t401 = extract<23:16>(v2403)
  t402 = extract<15:8>(v2403)
  t403 = extract<63:56>(v2059)
  t404 = extract<55:48>(v2059)
  t405 = extract<47:40>(v2059)
  t406 = extract<39:32>(v2059)
  t407 = extract<31:24>(v2059)
  t408 = extract<23:16>(v2059)
  t409 = extract<15:8>(v2059)
  t410 = extract<63:56>(v2049)
  t411 = extract<55:48>(v2049)
  t412 = extract<47:40>(v2049)
  t413 = extract<39:32>(v2049)
  t414 = extract<31:24>(v2049)
  t415 = extract<23:16>(v2049)
  t416 = extract<15:8>(v2049)
  t417 = extract<63:56>(v2818)
  t418 = extract<55:48>(v2818)
  t419 = extract<47:40>(v2818)
  t420 = extract<39:32>(v2818)
  t421 = extract<31:24>(v2818)
  t422 = extract<23:16>(v2818)
  t423 = extract<15:8>(v2818)
  t424 = extract<63:56>(v2831)
  t425 = extract<55:48>(v2831)
  t426 = extract<47:40>(v2831)
  t427 = extract<39:32>(v2831)
  t428 = extract<31:24>(v2831)
  t429 = extract<23:16>(v2831)
  t430 = extract<15:8>(v2831)
  t431 = extract<63:56>(v2997)
  t432 = extract<55:48>(v2997)
  t433 = extract<47:40>(v2997)
  t434 = extract<39:32>(v2997)
  t435 = extract<31:24>(v2997)
  t436 = extract<23:16>(v2997)
  t437 = extract<15:8>(v2997)
  t438 = extract<63:56>(v3036)
  t439 = extract<55:48>(v3036)
  t440 = extract<47:40>(v3036)
  t441 = extract<39:32>(v3036)
  t442 = extract<31:24>(v3036)
  t443 = extract<23:16>(v3036)
  t444 = extract<15:8>(v3036)
  t445 = extract<63:56>(v3049)
  t446 = extract<55:48>(v3049)
  t447 = extract<47:40>(v3049)
  t448 = extract<39:32>(v3049)
  t449 = extract<31:24>(v3049)
  t450 = extract<23:16>(v3049)
  t451 = extract<15:8>(v3049)
  t452 = extract<63:56>(v3062)
  t453 = extract<55:48>(v3062)
  t454 = extract<47:40>(v3062)
  t455 = extract<39:32>(v3062)
  t456 = extract<31:24>(v3062)
  t457 = extract<23:16>(v3062)
  t458 = extract<15:8>(v3062)
  t459 = extract<31:0>(v3123)
  t460 = (v3127 & 0x1ffffc)
  t461 = extract<31:24>(v3130)
  t462 = extract<23:16>(v3130)
  t463 = extract<15:8>(v3130)
  t464 = (v3147 & 0x1fffff)
  t465 = extract<31:0>(v3171)
  t466 = (v3178 & 0x1fffff)
  t467 = extract<31:24>(v3181)
  t468 = extract<23:16>(v3181)
  t469 = extract<15:8>(v3181)
  t470 = (v3130 - v3152)
  t471 = extract<31:0>(v3211)
  t472 = extract<31:0>((v3214 + v3171))
  t473 = (v3222 & 0x1fffff)
  t474 = extract<31:0>(v3262)
  t475 = (v3269 & 0x1fffff)
  t476 = extract<31:24>(v3272)
  t477 = extract<23:16>(v3272)
  t478 = extract<15:8>(v3272)
  t479 = (v3181 - v3243)
  t480 = (v3213 & 0x1fffff)
  t481 = extract<31:0>(v3329)
  t482 = (v3331 & extract<31:0>(v3211))
  t483 = (v3334 | extract<31:0>(v3313))
  t484 = extract<31:0>((v3350 + v3262))
  t485 = (v3358 & 0x1fffff)
  t486 = extract<31:0>(v3405)
  t487 = (v3272 - v3388)
  t488 = (v3342 & 0x1fffff)
  t489 = (((((v3449 == 1) ? 0x1 : 0x0) & ((((~(v3307) & ~(v3311)) == 1) ? 0x1 : 0x0) | (((v3327 == 1) ? 0x1 : 0x0) & (((~(v3205) & ~(v3209)) == 1) ? 0x1 : 0x0)))) | (((~(v3422) & ~(v3426)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3405))
  t490 = zext<?>(v3474)
  t491 = (v3647 & 0x1fffff)
  t492 = (v3130 - v3652)
  t493 = extract<31:0>(v3686)
  t494 = (extract<31:0>(v3171) + v3688)
  t495 = (v3697 & 0x1fffff)
  t496 = (v3181 - v3722)
  t497 = (v3688 & 0x1fffff)
  t498 = extract<31:0>(v3785)
  t499 = (v3787 & extract<31:0>(v3686))
  t500 = (v3790 | extract<31:0>(v3769))
  t501 = (extract<31:0>(v3262) + v3798)
  t502 = (v3814 & 0x1fffff)
  t503 = (v3272 - v3865)
  t504 = (v3798 & 0x1fffff)
  t505 = (((((v3902 == 1) ? 0x1 : 0x0) & ((((~(v3763) & ~(v3767)) == 1) ? 0x1 : 0x0) | (((v3783 == 1) ? 0x1 : 0x0) & (((~(v3680) & ~(v3684)) == 1) ? 0x1 : 0x0)))) | (((~(v3875) & ~(v3879)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3405))
  t506 = zext<?>(v3927)
  t507 = extract<31:0>(v3950)
  t508 = (v4000 & 0xfff)
  t509 = (v3963 & 0xfff)
  t510 = extract<63:56>(v3950)
  t511 = extract<55:48>(v3950)
  t512 = extract<47:40>(v3950)
  t513 = extract<39:32>(v3950)
  t514 = extract<31:24>(v3950)
  t515 = extract<23:16>(v3950)
  t516 = extract<15:8>(v3950)
  t517 = (v4036 >> 0xc)
  t518 = (v4050 & 0xfff)
  t519 = (0xfff & v4050)
  t520 = (v4050 << 0xc)
  t521 = (v4153 | v4019)
  t522 = (v4176 >> 0x18)
  t523 = extract<7:0>(v4179)
  t524 = zext<?>(v4316)
  t525 = (v4317 << 0x18)
  t526 = (v4161 & 0xffffff)
  t527 = (v4330 | v4320)
  t528 = extract<31:24>(v4338)
  t529 = extract<23:16>(v4338)
  t530 = extract<15:8>(v4338)
  t531 = (v4692 - v4699)
  t532 = (extract<31:0>(v4731) & extract<31:0>(v4639))
  t533 = extract<63:56>(v4734)
  t534 = extract<55:48>(v4734)
  t535 = extract<47:40>(v4734)
  t536 = extract<39:32>(v4734)
  t537 = extract<31:24>(v4733)
  t538 = extract<23:16>(v4733)
  t539 = extract<15:8>(v4733)
  t540 = extract<63:56>(v4871)
  t541 = extract<55:48>(v4871)
  t542 = extract<47:40>(v4871)
  t543 = extract<39:32>(v4871)
  t544 = extract<31:24>(v4871)
  t545 = extract<23:16>(v4871)
  t546 = extract<15:8>(v4871)
  t547 = extract<63:56>(v4908)
  t548 = extract<55:48>(v4908)
  t549 = extract<47:40>(v4908)
  t550 = extract<39:32>(v4908)
  t551 = extract<31:24>(v4908)
  t552 = extract<23:16>(v4908)
  t553 = extract<15:8>(v4908)
  t554 = extract<63:56>(v4956)
  t555 = extract<55:48>(v4956)
  t556 = extract<47:40>(v4956)
  t557 = extract<39:32>(v4956)
  t558 = extract<31:24>(v4956)
  t559 = extract<23:16>(v4956)
  t560 = extract<15:8>(v4956)
  t561 = extract<63:56>(v5227)
  t562 = extract<55:48>(v5227)
  t563 = extract<47:40>(v5227)
  t564 = extract<39:32>(v5227)
  t565 = extract<31:24>(v5227)
  t566 = extract<23:16>(v5227)
  t567 = extract<15:8>(v5227)
  t568 = extract<63:56>(v5318)
  t569 = extract<55:48>(v5318)
  t570 = extract<47:40>(v5318)
  t571 = extract<39:32>(v5318)
  t572 = extract<31:24>(v5318)
  t573 = extract<23:16>(v5318)
  t574 = extract<15:8>(v5318)
  t575 = extract<63:56>(v5438)
  t576 = extract<55:48>(v5438)
  t577 = extract<47:40>(v5438)
  t578 = extract<39:32>(v5438)
  t579 = extract<31:24>(v5438)
  t580 = extract<23:16>(v5438)
  t581 = extract<15:8>(v5438)
  t582 = extract<63:56>(v5478)
  t583 = extract<55:48>(v5478)
  t584 = extract<47:40>(v5478)
  t585 = extract<39:32>(v5478)
  t586 = extract<31:24>(v5478)
  t587 = extract<23:16>(v5478)
  t588 = extract<15:8>(v5478)
  t589 = (extract<31:0>(v5581) & 0x1)
  t590 = extract<63:56>(v5584)
  t591 = extract<55:48>(v5584)
  t592 = extract<47:40>(v5584)
  t593 = extract<39:32>(v5584)
  t594 = extract<31:24>(v5583)
  t595 = extract<23:16>(v5583)
  t596 = extract<15:8>(v5583)
  t597 = extract<63:56>(v5655)
  t598 = extract<55:48>(v5655)
  t599 = extract<47:40>(v5655)
  t600 = extract<39:32>(v5655)
  t601 = extract<31:24>(v5655)
  t602 = extract<23:16>(v5655)
  t603 = extract<15:8>(v5655)
  t604 = extract<63:56>(v6621)
  t605 = extract<55:48>(v6621)
  t606 = extract<47:40>(v6621)
  t607 = extract<39:32>(v6621)
  t608 = extract<31:24>(v6621)
  t609 = extract<23:16>(v6621)
  t610 = extract<15:8>(v6621)
  t611 = extract<63:56>(v7230)
  t612 = extract<55:48>(v7230)
  t613 = extract<47:40>(v7230)
  t614 = extract<39:32>(v7230)
  t615 = extract<31:24>(v7230)
  t616 = extract<23:16>(v7230)
  t617 = extract<15:8>(v7230)
  t618 = extract<63:56>(v7265)
  t619 = extract<55:48>(v7265)
  t620 = extract<47:40>(v7265)
  t621 = extract<39:32>(v7265)
  t622 = extract<31:24>(v7265)
  t623 = extract<23:16>(v7265)
  t624 = extract<15:8>(v7265)
  t625 = extract<63:56>(v7311)
  t626 = extract<55:48>(v7311)
  t627 = extract<47:40>(v7311)
  t628 = extract<39:32>(v7311)
  t629 = extract<31:24>(v7311)
  t630 = extract<23:16>(v7311)
  t631 = extract<15:8>(v7311)
  t632 = extract<63:56>(v8208)
  t633 = extract<55:48>(v8208)
  t634 = extract<47:40>(v8208)
  t635 = extract<39:32>(v8208)
  t636 = extract<31:24>(v8208)
  t637 = extract<23:16>(v8208)
  t638 = extract<15:8>(v8208)
  t639 = extract<63:56>(v8221)
  t640 = extract<55:48>(v8221)
  t641 = extract<47:40>(v8221)
  t642 = extract<39:32>(v8221)
  t643 = extract<31:24>(v8221)
  t644 = extract<23:16>(v8221)
  t645 = extract<15:8>(v8221)
  t646 = extract<63:56>(v8064)
  t647 = extract<55:48>(v8064)
  t648 = extract<47:40>(v8064)
  t649 = extract<39:32>(v8064)
  t650 = extract<31:24>(v8064)
  t651 = extract<23:16>(v8064)
  t652 = extract<15:8>(v8064)
  t653 = extract<63:56>(v8127)
  t654 = extract<55:48>(v8127)
  t655 = extract<47:40>(v8127)
  t656 = extract<39:32>(v8127)
  t657 = extract<31:24>(v8127)
  t658 = extract<23:16>(v8127)
  t659 = extract<15:8>(v8127)
  t660 = (0xfa & ((v8204 == 0) ? 0x1 : 0x0))
  t661 = zext<?>(v8272)
  t662 = extract<63:56>(v8337)
  t663 = extract<55:48>(v8337)
  t664 = extract<47:40>(v8337)
  t665 = extract<39:32>(v8337)
  t666 = extract<31:24>(v8337)
  t667 = extract<23:16>(v8337)
  t668 = extract<15:8>(v8337)
  t669 = extract<63:56>(v8379)
  t670 = extract<55:48>(v8379)
  t671 = extract<47:40>(v8379)
  t672 = extract<39:32>(v8379)
  t673 = extract<31:24>(v8379)
  t674 = extract<23:16>(v8379)
  t675 = extract<15:8>(v8379)
  t676 = (0xe0574187 * extract<31:0>(v8424))
  t677 = extract<31:0>((v8402 + v8427))
  t678 = (v8431 + 0x53b798db)
  t679 = extract<63:56>(v8597)
  t680 = extract<55:48>(v8597)
  t681 = extract<47:40>(v8597)
  t682 = extract<39:32>(v8597)
  t683 = extract<31:24>(v8597)
  t684 = extract<23:16>(v8597)
  t685 = extract<15:8>(v8597)
  t686 = extract<63:56>(v8682)
  t687 = extract<55:48>(v8682)
  t688 = extract<47:40>(v8682)
  t689 = extract<39:32>(v8682)
  t690 = extract<31:24>(v8682)
  t691 = extract<23:16>(v8682)
  t692 = extract<15:8>(v8682)
  t693 = extract<63:56>(v8918)
  t694 = extract<55:48>(v8918)
  t695 = extract<47:40>(v8918)
  t696 = extract<39:32>(v8918)
  t697 = extract<31:24>(v8918)
  t698 = extract<23:16>(v8918)
  t699 = extract<15:8>(v8918)
  t700 = extract<63:56>(v8948)
  t701 = extract<55:48>(v8948)
  t702 = extract<47:40>(v8948)
  t703 = extract<39:32>(v8948)
  t704 = extract<31:24>(v8948)
  t705 = extract<23:16>(v8948)
  t706 = extract<15:8>(v8948)
  t707 = extract<7:0>(v9089)
  t708 = (0x2 * extract<7:0>(v9089))
  t709 = (0x3 * extract<7:0>(v9089))
  t710 = (0x4 * extract<7:0>(v9089))
  t711 = (0x5 * extract<7:0>(v9089))
  t712 = (0x6 * extract<7:0>(v9089))
  t713 = (0x7 * extract<7:0>(v9089))
  t714 = (0x8 * extract<7:0>(v9089))
  t715 = (0x9 * extract<7:0>(v9089))
  t716 = (0xa * extract<7:0>(v9089))
  t717 = (0xb * extract<7:0>(v9089))
  t718 = (0xc * extract<7:0>(v9089))
  t719 = (0xd * extract<7:0>(v9089))
  t720 = (0xe * extract<7:0>(v9089))
  t721 = (0xf * extract<7:0>(v9089))
  t722 = (0x10 * extract<7:0>(v9089))
  t723 = (0x11 * extract<7:0>(v9089))
  t724 = (0x12 * extract<7:0>(v9089))
  t725 = (0x13 * extract<7:0>(v9089))
  t726 = (0x14 * extract<7:0>(v9089))
  t727 = (0x15 * extract<7:0>(v9089))
  t728 = (0x16 * extract<7:0>(v9089))
  t729 = (0x17 * extract<7:0>(v9089))
  t730 = (0x18 * extract<7:0>(v9089))
  t731 = (0x19 * extract<7:0>(v9089))
  t732 = (0x1a * extract<7:0>(v9089))
  t733 = (0x1b * extract<7:0>(v9089))
  t734 = (0x1c * extract<7:0>(v9089))
  t735 = (0x1d * extract<7:0>(v9089))
  t736 = (0x1e * extract<7:0>(v9089))
  t737 = (0x1f * extract<7:0>(v9089))
  t738 = (0x20 * extract<7:0>(v9089))
  t739 = (0x21 * extract<7:0>(v9089))
  t740 = (0x22 * extract<7:0>(v9089))
  t741 = (0x23 * extract<7:0>(v9089))
  t742 = (0x24 * extract<7:0>(v9089))
  t743 = (0x25 * extract<7:0>(v9089))
  t744 = (0x26 * extract<7:0>(v9089))
  t745 = (0x27 * extract<7:0>(v9089))
  t746 = (0x28 * extract<7:0>(v9089))
  t747 = (0x29 * extract<7:0>(v9089))
  t748 = (0x2a * extract<7:0>(v9089))
  t749 = (0x2b * extract<7:0>(v9089))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1413f331a: mov rax, qword ptr [r12]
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

    // 0x1404f9dc0: imul rcx, rdx
    rcx = v3607;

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

    // 0x1404fa18e: imul rdx, rdi
    rdx = v4863;

    // 0x1404fa192: lea rcx, [rax + rbp]
    rcx = t145;

    // 0x1404fa196: add rcx, -0xc0
    rcx = t146;

    // 0x1404fa19d: add rcx, rdx
    rcx = t147;

    // 0x1404fa1bf: sub rsi, rax
    rsi = t148;

    // 0x1404fa1c2: sub rsi, rdx
    rsi = t149;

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
    r11 = t150;

    // 0x1404fa22a: imul r11, rax
    r11 = t151;

    // 0x1404fa22e: mov rcx, r11
    rcx = v5120;

    // 0x1404fa231: shr rcx, 0x3c
    rcx = t152;

    // 0x1404fa235: mov rdx, r11
    rdx = v5120;

    // 0x1404fa238: shr rdx, 0x20
    rdx = t153;

    // 0x1404fa23c: shr rdx, cl
    rdx = t154;

    // 0x1404fa23f: imul rsi, rdi
    rsi = v5103;

    // 0x1404fa24d: xor rdx, r11
    rdx = t155;

    // 0x1404fa250: imul rdx, rax
    rdx = t156;

    // 0x1404fa254: mov r8, rdx
    r8 = v5179;

    // 0x1404fa261: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2997;

    // 0x1404fa265: mov rsi, rdi
    rsi = v5187;

    // 0x1404fa268: xor rsi, rax
    rsi = t157;

    // 0x1404fa26b: imul rsi, rax
    rsi = t158;

    // 0x1404fa26f: mov rcx, rsi
    rcx = v5198;

    // 0x1404fa272: shr rcx, 0x3c
    rcx = t159;

    // 0x1404fa276: mov rdx, rsi
    rdx = v5198;

    // 0x1404fa279: shr rdx, 0x20
    rdx = t160;

    // 0x1404fa27d: shr rdx, cl
    rdx = t161;

    // 0x1404fa280: xor r8, r10
    r8 = t162;

    // 0x1404fa283: mov r11, r8
    r11 = v5227;

    // 0x1404fa28d: xor rdx, rsi
    rdx = t163;

    // 0x1404fa290: imul rdx, rax
    rdx = t164;

    // 0x1404fa29e: mov r8, rdi
    r8 = v5187;

    // 0x1404fa2a1: xor r8, rsi
    r8 = t165;

    // 0x1404fa2a4: imul r8, rsi
    r8 = t166;

    // 0x1404fa2a8: mov rcx, r8
    rcx = v5269;

    // 0x1404fa2ab: shr rcx, 0x3c
    rcx = t167;

    // 0x1404fa2af: mov rax, r8
    rax = v5269;

    // 0x1404fa2b2: shr rax, 0x20
    rax = t168;

    // 0x1404fa2b6: shr rax, cl
    rax = t169;

    // 0x1404fa2b9: xor rax, r8
    rax = t170;

    // 0x1404fa2bc: imul rax, rsi
    rax = t171;

    // 0x1404fa2c0: xor rdx, rax
    rdx = t172;

    // 0x1404fa2cd: xor rcx, rdx
    rcx = t173;

    // 0x1404fa2d0: mov rbx, rcx
    rbx = v5318;

    // 0x1404fa2e4: mov r8, rdi
    r8 = v5187;

    // 0x1404fa2e7: xor r8, rsi
    r8 = t174;

    // 0x1404fa2ea: imul r8, rsi
    r8 = t175;

    // 0x1404fa2ee: mov rcx, r8
    rcx = v5349;

    // 0x1404fa2f1: shr rcx, 0x3c
    rcx = t176;

    // 0x1404fa2f5: mov rdx, r8
    rdx = v5349;

    // 0x1404fa2f8: shr rdx, 0x20
    rdx = t177;

    // 0x1404fa2fc: shr rdx, cl
    rdx = t178;

    // 0x1404fa2ff: xor rdx, r8
    rdx = t179;

    // 0x1404fa302: imul rdx, rsi
    rdx = t180;

    // 0x1404fa306: xor rdx, rax
    rdx = t181;

    // 0x1404fa313: mov r8, rdi
    r8 = v5187;

    // 0x1404fa316: xor r8, rsi
    r8 = t182;

    // 0x1404fa319: imul r8, rsi
    r8 = t183;

    // 0x1404fa31d: mov rcx, r8
    rcx = v5407;

    // 0x1404fa320: shr rcx, 0x3c
    rcx = t184;

    // 0x1404fa324: mov r10, r8
    r10 = v5407;

    // 0x1404fa327: shr r10, 0x20
    r10 = t185;

    // 0x1404fa32b: shr r10, cl
    r10 = t186;

    // 0x1404fa338: xor rcx, rdx
    rcx = t187;

    // 0x1404fa33b: mov r14, rcx
    r14 = v5438;

    // 0x1404fa345: xor r10, r8
    r10 = t188;

    // 0x1404fa348: imul r10, rsi
    r10 = t189;

    // 0x1404fa34c: xor r10, rax
    r10 = t190;

    // 0x1404fa359: xor rcx, r10
    rcx = t191;

    // 0x1404fa35c: mov r8, rcx
    r8 = v5478;

    // 0x1404fa37b: add rdx, r11
    rdx = t192;

    // 0x1404fa37e: mov r13, qword ptr [rbp - 0x30]
    r13 = v4734;

    // 0x1404fa382: imul rdx, r13
    rdx = t193;

    // 0x1404fa39a: sub rsi, rdx
    rsi = t194;

    // 0x1404fa39d: imul rsi, rcx
    rsi = v5551;

    // 0x1404fa3a1: mov rcx, r14
    rcx = v5445;

    // 0x1404fa3a4: or rcx, rbx
    rcx = t195;

    // 0x1404fa3a7: or rcx, r8
    rcx = t196;

    // 0x1404fa3af: sete cl
    rcx = t197;

    // 0x1404fa3b2: and ecx, r15d
    rcx = t198;

    // 0x1404fa3b5: mov r11, rcx
    r11 = v5584;

    // 0x1404fa3c6: mov r10, rdi
    r10 = v5187;

    // 0x1404fa3c9: xor r10, r8
    r10 = t199;

    // 0x1404fa3cc: imul r10, r8
    r10 = t200;

    // 0x1404fa3d0: mov rcx, r10
    rcx = v5615;

    // 0x1404fa3d3: shr rcx, 0x3c
    rcx = t201;

    // 0x1404fa3d7: mov rdi, r10
    rdi = v5615;

    // 0x1404fa3da: shr rdi, 0x20
    rdi = t202;

    // 0x1404fa3de: shr rdi, cl
    rdi = t203;

    // 0x1404fa3e1: xor rdi, r10
    rdi = t204;

    // 0x1404fa3e4: imul rdi, r8
    rdi = t205;

    // 0x1404fa3e8: xor rdi, rax
    rdi = t206;

    // 0x1404fa3f2: add rsi, rdx
    rsi = t207;

    // 0x1404fa3f5: mov rcx, rdi
    rcx = v5655;

    // 0x1404fa3f8: sub rcx, rsi
    rcx = t208;

    // 0x1404fa405: add rax, rcx
    rax = t209;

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
    rax = t210;

    // 0x1404fa435: add rax, rsi
    rax = t211;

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
    r10 = t212;

    // 0x1404fa4df: imul r10, r8
    r10 = v5926;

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
    rsi = t213;

    // 0x1404fa570: sub rsi, r10
    rsi = t214;

    // 0x1404fa57d: mov r8, r12
    r8 = v5703;

    // 0x1404fa580: xor r8, rdi
    r8 = v6142;

    // 0x1404fa587: mov rcx, r8
    rcx = v6153;

    // 0x1404fa58e: mov r11, r8
    r11 = v6153;

    // 0x1404fa5a2: add rdx, rsi
    rdx = t215;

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

    // 0x1404fa628: lea rsi, [r10 + rdx]
    rsi = v5947;

    // 0x1404fa62c: add rsi, rax
    rsi = t216;

    // 0x1404fa62f: mov r15, r9
    r15 = v4756;

    // 0x1404fa635: mov r14, qword ptr [rbp - 0x10]
    r14 = v4992;

    // 0x1404fa646: sub rdi, rsi
    rdi = t217;

    // 0x1404fa649: add rsi, qword ptr [rbp - 0xb0]
    rsi = t218;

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
    rbx = t219;

    // 0x1404fa6ed: sub rbx, r10
    rbx = t220;

    // 0x1404fa6f0: sub rbx, rdx
    rbx = v6583;

    // 0x1404fa6f3: sub rbx, rdi
    rbx = v6591;

    // 0x1404fa700: add rax, rbx
    rax = t221;

    // 0x1404fa707: add rax, rsi
    rax = v6399;

    // 0x1404fa71b: mov r15, qword ptr [rbp - 0x50]
    r15 = v2818;

    // 0x1404fa71f: sub rax, r15
    rax = t222;

    // 0x1404fa72c: add rcx, rax
    rcx = t223;

    // 0x1404fa72f: imul rcx, r13
    rcx = t224;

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
    r9 = t225;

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
    r8 = t226;

    // 0x1404fa828: mov rsi, rdx
    rsi = v7028;

    // 0x1404fa82b: sub rsi, r8
    rsi = t227;

    // 0x1404fa82e: add rax, rsi
    rax = t228;

    // 0x1404fa831: add rax, rdi
    rax = t229;

    // 0x1404fa834: imul rax, qword ptr [rbp - 0x28]
    rax = v7048;

    // 0x1404fa839: add rcx, rax
    rcx = t230;

    // 0x1404fa83c: sub rdx, rcx
    rdx = t231;

    // 0x1404fa83f: mov r9, qword ptr [rbp - 0x18]
    r9 = v6088;

    // 0x1404fa843: or r9, qword ptr [rbp - 0x68]
    r9 = v5934;

    // 0x1404fa866: xor rcx, qword ptr [rbp - 0xa0]
    rcx = t232;

    // 0x1404fa86d: add rcx, rsi
    rcx = t233;

    // 0x1404fa870: sub rcx, rax
    rcx = t234;

    // 0x1404fa873: add rax, r8
    rax = t235;

    // 0x1404fa876: mov rsi, rdx
    rsi = v7068;

    // 0x1404fa879: imul rsi, qword ptr [rbp - 0x20]
    rsi = t236;

    // 0x1404fa87e: sub rcx, rsi
    rcx = t237;

    // 0x1404fa881: sub rdx, rsi
    rdx = t238;

    // 0x1404fa884: add rax, rsi
    rax = t239;

    // 0x1404fa887: imul rcx, r9
    rcx = v7152;

    // 0x1404fa88b: sub rdx, rcx
    rdx = t240;

    // 0x1404fa88e: add rax, rcx
    rax = t241;

    // 0x1404fa89b: add rcx, rax
    rcx = t242;

    // 0x1404fa89e: mov rax, qword ptr [rbp - 0x38]
    rax = v6497;

    // 0x1404fa8a2: or rax, qword ptr [rbp - 0x40]
    rax = v6382;

    // 0x1404fa8ae: add rcx, rdx
    rcx = v7198;

    // 0x1404fa8b5: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2831;

    // 0x1404fa8bc: imul r13, rdx
    r13 = t243;

    // 0x1404fa8ca: imul rcx, r13
    rcx = t244;

    // 0x1404fa8ce: mov rsi, rcx
    rsi = v7257;

    // 0x1404fa8db: imul rcx, r13
    rcx = t245;

    // 0x1404fa8e8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3023;

    // 0x1404fa8ec: mov r8, rcx
    r8 = v7282;

    // 0x1404fa8f2: mov rdi, rcx
    rdi = v7282;

    // 0x1404fa8f5: mov rbx, rcx
    rbx = v7282;

    // 0x1404fa8ff: add rsi, rdx
    rsi = t246;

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
    rax = t247;

    // 0x1404faaa6: add rax, r11
    rax = t248;

    // 0x1404faab3: add rax, rsi
    rax = t249;

    // 0x1404faab6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5531;

    // 0x1404faaba: imul rax, rcx
    rax = v7979;

    // 0x1404faabe: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7311;

    // 0x1404faac2: add rsi, rax
    rsi = t250;

    // 0x1404faac5: sub r8, rax
    r8 = t251;

    // 0x1404faac8: mov rax, qword ptr [rbp - 0x120]
    rax = v4518;

    // 0x1404faacf: or rax, rcx
    rax = t252;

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
    rax = t253;

    // 0x1404faaed: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6497;

    // 0x1404faaf1: or rax, rdi
    rax = v8044;

    // 0x1404faaf4: imul r8, rax
    r8 = t254;

    // 0x1404faaf8: add r8, rsi
    r8 = t255;

    // 0x1404fab05: add rcx, qword ptr [rbp - 0x60]
    rcx = v8072;

    // 0x1404fab09: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4612;

    // 0x1404fab10: or rsi, qword ptr [rbp - 0x110]
    rsi = t256;

    // 0x1404fab17: or rsi, r14
    rsi = t257;

    // 0x1404fab1a: or rdx, rsi
    rdx = t258;

    // 0x1404fab1d: mov rsi, rdi
    rsi = v8051;

    // 0x1404fab20: or rsi, r11
    rsi = v8033;

    // 0x1404fab23: or rsi, rdx
    rsi = t259;

    // 0x1404fab26: imul rsi, rcx
    rsi = t260;

    // 0x1404fab34: add rcx, rsi
    rcx = t261;

    // 0x1404fab37: mov r15, qword ptr [rbp - 0xe8]
    r15 = v5478;

    // 0x1404fab3e: or r15, qword ptr [rbp - 0xf0]
    r15 = t262;

    // 0x1404fab4f: mov r13, qword ptr [rbp - 0x58]
    r13 = v2846;

    // 0x1404fab56: mov r10, qword ptr [rbp - 0x140]
    r10 = v3036;

    // 0x1404fab5d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3083;

    // 0x1404fab64: add rdx, r10
    rdx = t263;

    // 0x1404fab67: sub rdx, rsi
    rdx = t264;

    // 0x1404fab6a: mov r9, rdx
    r9 = v8167;

    // 0x1404fab70: mov dl, byte ptr [rbp - 1]
    rdx = t265;

    // 0x1404fab73: or dl, bl
    rdx = t265;

    // 0x1404fab7d: or r15, qword ptr [rbp - 0xf8]
    r15 = t266;

    // 0x1404fab84: mov r12, qword ptr [rbp - 0x130]
    r12 = v2673;

    // 0x1404fab8b: mov r15, qword ptr [rbp - 0x10]
    r15 = v6621;

    // 0x1404fab93: mov r15, qword ptr [rbp - 0x80]
    r15 = v7230;

    // 0x1404faba9: setne cl
    rcx = t267;

    // 0x1404fabac: or cl, bl
    rcx = t267;

    // 0x1404fabae: and dil, cl
    rdi = t268;

    // 0x1404fabb1: movzx edi, dil
    rdi = t269;

    // 0x1404fabb5: or rdi, r14
    rdi = t270;

    // 0x1404fabb8: imul rdi, r9
    rdi = t271;

    // 0x1404fabcd: mov r9, qword ptr [rbp - 0x148]
    r9 = v3102;

    // 0x1404fabda: sub r9, rdi
    r9 = t272;

    // 0x1404fabdd: mov rbx, qword ptr [rbp - 0x50]
    rbx = v7208;

    // 0x1404fabe5: add rdi, rcx
    rdi = t273;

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
    rdx = t274;

    // 0x1404fac08: add rdx, rsi
    rdx = v8375;

    // 0x1404fac13: mov rdx, r13
    rdx = v8146;

    // 0x1404fac29: mov rdi, qword ptr [rbp - 0x128]
    rdi = v3950;

    // 0x1404fac30: imul edx, edi
    rdx = t275;

    // 0x1404fac33: lea esi, [rax + rdx]
    rsi = t276;

    // 0x1404fac36: add esi, 0x53b798db
    rsi = t277;

    // 0x1404fac46: imul rax, rsi
    rax = t278;

    // 0x1404fac54: imul rdx, rsi
    rdx = t279;

    // 0x1404fac58: add rdi, rdx
    rdi = t280;

    // 0x1404fac5b: mov r9, qword ptr [rbp - 0x30]
    r9 = v4734;

    // 0x1404fac5f: imul rdi, r9
    rdi = t281;

    // 0x1404fac63: add rax, rdi
    rax = t282;

    // 0x1404fac66: sub rdx, rdi
    rdx = t283;

    // 0x1404fac69: add rcx, rdx
    rcx = t284;

    // 0x1404fac6c: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3062;

    // 0x1404fac73: add rsi, rdx
    rsi = t285;

    // 0x1404fac76: add rdx, r10
    rdx = t286;

    // 0x1404fac79: mov r8, qword ptr [rbp - 0x28]
    r8 = v5531;

    // 0x1404fac7d: imul rcx, r8
    rcx = v8485;

    // 0x1404fac81: add rax, rcx
    rax = t287;

    // 0x1404fac84: sub rsi, rcx
    rsi = t288;

    // 0x1404fac87: sub rdx, rcx
    rdx = t289;

    // 0x1404fac8a: mov rcx, rsi
    rcx = v8525;

    // 0x1404fac8d: imul rcx, r11
    rcx = t290;

    // 0x1404fac91: add rax, rcx
    rax = t291;

    // 0x1404fac94: sub rdx, rcx
    rdx = t292;

    // 0x1404fac97: sub rsi, rcx
    rsi = t293;

    // 0x1404fac9a: imul rdx, r14
    rdx = v8555;

    // 0x1404fac9e: add rax, rdx
    rax = t294;

    // 0x1404faca1: mov rcx, rsi
    rcx = v8563;

    // 0x1404faca4: sub rcx, rdx
    rcx = t295;

    // 0x1404facab: add rcx, rax
    rcx = v8575;

    // 0x1404facc0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2805;

    // 0x1404facca: add rax, qword ptr [rbp - 0x108]
    rax = t296;

    // 0x1404facd1: imul rax, r9
    rax = t297;

    // 0x1404facd5: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5655;

    // 0x1404facdc: add rdx, rsi
    rdx = t298;

    // 0x1404facdf: sub rdx, rax
    rdx = t299;

    // 0x1404facec: add rcx, rdx
    rcx = t300;

    // 0x1404facf9: add rdx, rax
    rdx = t301;

    // 0x1404facfc: imul rcx, r11
    rcx = t302;

    // 0x1404fad00: add rdx, rcx
    rdx = t303;

    // 0x1404fad2a: imul rax, r9
    rax = t304;

    // 0x1404fad38: imul rdx, r9
    rdx = t305;

    // 0x1404fad46: add rcx, rdx
    rcx = t306;

    // 0x1404fad49: imul rcx, r8
    rcx = v8736;

    // 0x1404fad4d: sub rdx, rcx
    rdx = t307;

    // 0x1404fad5a: add rsi, rdx
    rsi = t308;

    // 0x1404fad5d: imul rsi, r11
    rsi = t309;

    // 0x1404fad61: sub rdx, rsi
    rdx = t310;

    // 0x1404fad6e: add rdi, rdx
    rdi = t311;

    // 0x1404fad71: imul rdi, r14
    rdi = v8780;

    // 0x1404fad75: sub rdx, rdi
    rdx = t312;

    // 0x1404fad82: add r8, rdx
    r8 = t313;

    // 0x1404fad89: add rax, qword ptr [rbp - 0xb8]
    rax = t314;

    // 0x1404fad90: add rax, rcx
    rax = t315;

    // 0x1404fad93: add rax, rsi
    rax = t316;

    // 0x1404fad96: add rax, rdi
    rax = t317;

    // 0x1404fad99: add rax, r8
    rax = v8838;

    // 0x1404fada6: add rcx, rax
    rcx = t318;

    // 0x1404fada9: add rcx, qword ptr [rbp - 0x10]
    rcx = t319;

    // 0x1404fadb4: pop rbp
    rbp = v2057;

    // 0x1403a50cc: mov rsp, r12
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

    // 0x140016102: mov rax, rcx
    rax = v8898;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8898;

    // 0x140016112: imul r9, r8
    r9 = t320;

    // 0x140016116: mov r10, r9
    r10 = v9014;

    // 0x140016119: shr r10, 0x20
    r10 = t321;

    // 0x14001611d: mov rcx, r9
    rcx = v9014;

    // 0x140016120: shr rcx, 0x3c
    rcx = t322;

    // 0x140016124: shr r10, cl
    r10 = t323;

    // 0x140016127: xor r10, r9
    r10 = t324;

    // 0x14001612a: imul r10, r8
    r10 = t325;

    // 0x14001612e: xor r10, rax
    r10 = t326;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t327;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t328;

    // 0x140016155: xor rcx, rax
    rcx = t329;

    // 0x140016158: xor rcx, rdx
    rcx = t330;

    // 0x140016165: imul rax, r10
    rax = t331;

    // 0x140016170: sub rdx, rax
    rdx = t332;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t333;
    *(uint8_t*)0x7fff001fee4e = t334;
    *(uint8_t*)0x7fff001fee4d = t335;
    *(uint8_t*)0x7fff001fee4c = t336;
    *(uint8_t*)0x7fff001fee4b = t337;
    *(uint8_t*)0x7fff001fee4a = t338;
    *(uint8_t*)0x7fff001fee49 = t339;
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
    *(uint8_t*)0x7fff001fee77 = t340;
    *(uint8_t*)0x7fff001fee76 = t341;
    *(uint8_t*)0x7fff001fee75 = t342;
    *(uint8_t*)0x7fff001fee74 = t343;
    *(uint8_t*)0x7fff001fee73 = t344;
    *(uint8_t*)0x7fff001fee72 = t345;
    *(uint8_t*)0x7fff001fee71 = t346;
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
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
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
    *(uint8_t*)0x7fff001feecf = t354;
    *(uint8_t*)0x7fff001feece = t355;
    *(uint8_t*)0x7fff001feecd = t356;
    *(uint8_t*)0x7fff001feecc = t357;
    *(uint8_t*)0x7fff001feecb = t358;
    *(uint8_t*)0x7fff001feeca = t359;
    *(uint8_t*)0x7fff001feec9 = t360;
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
    *(uint8_t*)0x7fff001fee27 = t361;
    *(uint8_t*)0x7fff001fee26 = t362;
    *(uint8_t*)0x7fff001fee25 = t363;
    *(uint8_t*)0x7fff001fee24 = t364;
    *(uint8_t*)0x7fff001fee23 = t365;
    *(uint8_t*)0x7fff001fee22 = t366;
    *(uint8_t*)0x7fff001fee21 = t367;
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
    *(uint8_t*)0x7fff001fef2f = t368;
    *(uint8_t*)0x7fff001fef2e = t369;
    *(uint8_t*)0x7fff001fef2d = t370;
    *(uint8_t*)0x7fff001fef2c = t371;
    *(uint8_t*)0x7fff001fef2b = t372;
    *(uint8_t*)0x7fff001fef2a = t373;
    *(uint8_t*)0x7fff001fef29 = t374;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t375;
    *(uint8_t*)0x7fff001fef3e = t376;
    *(uint8_t*)0x7fff001fef3d = t377;
    *(uint8_t*)0x7fff001fef3c = t378;
    *(uint8_t*)0x7fff001fef3b = t379;
    *(uint8_t*)0x7fff001fef3a = t380;
    *(uint8_t*)0x7fff001fef39 = t381;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t382;
    *(uint8_t*)0x7fff001fef46 = t383;
    *(uint8_t*)0x7fff001fef45 = t384;
    *(uint8_t*)0x7fff001fef44 = t385;
    *(uint8_t*)0x7fff001fef43 = t386;
    *(uint8_t*)0x7fff001fef42 = t387;
    *(uint8_t*)0x7fff001fef41 = t388;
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
    *(uint8_t*)0x7fff001fef67 = t389;
    *(uint8_t*)0x7fff001fef66 = t390;
    *(uint8_t*)0x7fff001fef65 = t391;
    *(uint8_t*)0x7fff001fef64 = t392;
    *(uint8_t*)0x7fff001fef63 = t393;
    *(uint8_t*)0x7fff001fef62 = t394;
    *(uint8_t*)0x7fff001fef61 = t395;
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
    *(uint8_t*)0x7fff001fef97 = t396;
    *(uint8_t*)0x7fff001fef96 = t397;
    *(uint8_t*)0x7fff001fef95 = t398;
    *(uint8_t*)0x7fff001fef94 = t399;
    *(uint8_t*)0x7fff001fef93 = t400;
    *(uint8_t*)0x7fff001fef92 = t401;
    *(uint8_t*)0x7fff001fef91 = t402;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t403;
    *(uint8_t*)0x7fff001fef9e = t404;
    *(uint8_t*)0x7fff001fef9d = t405;
    *(uint8_t*)0x7fff001fef9c = t406;
    *(uint8_t*)0x7fff001fef9b = t407;
    *(uint8_t*)0x7fff001fef9a = t408;
    *(uint8_t*)0x7fff001fef99 = t409;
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
    *(uint8_t*)0x7fff001fefb7 = t410;
    *(uint8_t*)0x7fff001fefb6 = t411;
    *(uint8_t*)0x7fff001fefb5 = t412;
    *(uint8_t*)0x7fff001fefb4 = t413;
    *(uint8_t*)0x7fff001fefb3 = t414;
    *(uint8_t*)0x7fff001fefb2 = t415;
    *(uint8_t*)0x7fff001fefb1 = t416;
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

    // 0x1403c6a26: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1413f332b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1413f3339: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1413f334e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1404f9b15: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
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
    *(uint8_t*)0x7fff001fede7 = t417;
    *(uint8_t*)0x7fff001fede6 = t418;
    *(uint8_t*)0x7fff001fede5 = t419;
    *(uint8_t*)0x7fff001fede4 = t420;
    *(uint8_t*)0x7fff001fede3 = t421;
    *(uint8_t*)0x7fff001fede2 = t422;
    *(uint8_t*)0x7fff001fede1 = t423;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1404f9b39: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t424;
    *(uint8_t*)0x7fff001fed9e = t425;
    *(uint8_t*)0x7fff001fed9d = t426;
    *(uint8_t*)0x7fff001fed9c = t427;
    *(uint8_t*)0x7fff001fed9b = t428;
    *(uint8_t*)0x7fff001fed9a = t429;
    *(uint8_t*)0x7fff001fed99 = t430;
    *(uint64_t*)0x7fff001fed98 = v2831;

    // 0x1404f9b50: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x76;
    *(uint8_t*)0x7fff001fedde = 0x97;
    *(uint8_t*)0x7fff001feddd = 0xd0;
    *(uint8_t*)0x7fff001feddc = 0x88;
    *(uint8_t*)0x7fff001feddb = 0x29;
    *(uint8_t*)0x7fff001fedda = 0x6c;
    *(uint8_t*)0x7fff001fedd9 = 0xb9;
    *(uint64_t*)0x7fff001fedd8 = v2846;

    // 0x1404f9b6b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3cdfbec7e0887dbf;

    // 0x1404f9b6e: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1404f9b7f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3cdfbec7e0887dc0;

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
    *(uint8_t*)0x7fff001fedf7 = t431;
    *(uint8_t*)0x7fff001fedf6 = t432;
    *(uint8_t*)0x7fff001fedf5 = t433;
    *(uint8_t*)0x7fff001fedf4 = t434;
    *(uint8_t*)0x7fff001fedf3 = t435;
    *(uint8_t*)0x7fff001fedf2 = t436;
    *(uint8_t*)0x7fff001fedf1 = t437;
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
    *(uint8_t*)0x7fff001fecf7 = t438;
    *(uint8_t*)0x7fff001fecf6 = t439;
    *(uint8_t*)0x7fff001fecf5 = t440;
    *(uint8_t*)0x7fff001fecf4 = t441;
    *(uint8_t*)0x7fff001fecf3 = t442;
    *(uint8_t*)0x7fff001fecf2 = t443;
    *(uint8_t*)0x7fff001fecf1 = t444;
    *(uint64_t*)0x7fff001fecf0 = v3036;

    // 0x1404f9c00: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t445;
    *(uint8_t*)0x7fff001fed96 = t446;
    *(uint8_t*)0x7fff001fed95 = t447;
    *(uint8_t*)0x7fff001fed94 = t448;
    *(uint8_t*)0x7fff001fed93 = t449;
    *(uint8_t*)0x7fff001fed92 = t450;
    *(uint8_t*)0x7fff001fed91 = t451;
    *(uint64_t*)0x7fff001fed90 = v3049;

    // 0x1404f9c0f: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t452;
    *(uint8_t*)0x7fff001fed8e = t453;
    *(uint8_t*)0x7fff001fed8d = t454;
    *(uint8_t*)0x7fff001fed8c = t455;
    *(uint8_t*)0x7fff001fed8b = t456;
    *(uint8_t*)0x7fff001fed8a = t457;
    *(uint8_t*)0x7fff001fed89 = t458;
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
    *(uint8_t*)0x7fff001fecef = 0x48;
    *(uint8_t*)0x7fff001fecee = 0x52;
    *(uint8_t*)0x7fff001feced = 0xa1;
    *(uint8_t*)0x7fff001fecec = 0xee;
    *(uint8_t*)0x7fff001feceb = 0xd7;
    *(uint8_t*)0x7fff001fecea = 0x7d;
    *(uint8_t*)0x7fff001fece9 = 0xba;
    *(uint64_t*)0x7fff001fece8 = v3102;

    // 0x1404f9c58: mov eax, r11d
    *(bytes<0>*)<sym> = t459;

    // 0x1404f9c5b: and eax, 0x1ffffc
    *(bytes<0>*)<sym> = t460;

    // 0x1404f9c62: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
    *(uint32_t*)0x7fff001fee20 = v3130;

    // 0x1404f9c65: lea ecx, [r8 + r11]
    *(bytes<0>*)<sym> = t459;

    // 0x1404f9c6e: and ecx, eax
    *(bytes<0>*)<sym> = t464;

    // 0x1404f9c7e: mov ebx, r14d
    *(bytes<0>*)<sym> = t465;

    // 0x1404f9c81: and ebx, eax
    *(bytes<0>*)<sym> = t466;

    // 0x1404f9c83: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = t467;
    *(uint8_t*)0x7fff001fedfa = t468;
    *(uint8_t*)0x7fff001fedf9 = t469;
    *(uint32_t*)0x7fff001fedf8 = v3181;

    // 0x1404f9c89: cmp edi, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x1404f9c8f: add esi, r13d
    *(bytes<0>*)<sym> = t471;

    // 0x1404f9c92: lea eax, [rsi + r14]
    *(bytes<0>*)<sym> = t472;

    // 0x1404f9ca4: and edx, eax
    *(bytes<0>*)<sym> = t473;

    // 0x1404f9cb4: mov r15d, r10d
    *(bytes<0>*)<sym> = t474;

    // 0x1404f9cb7: and r15d, eax
    *(bytes<0>*)<sym> = t475;

    // 0x1404f9cba: mov dword ptr [rbp - 0x30], r15d
    *(uint8_t*)0x7fff001fee03 = t476;
    *(uint8_t*)0x7fff001fee02 = t477;
    *(uint8_t*)0x7fff001fee01 = t478;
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
    *(bytes<0>*)<sym> = t479;

    // 0x1404f9cd0: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t480;

    // 0x1404f9cd9: mov eax, edx
    *(bytes<0>*)<sym> = t481;

    // 0x1404f9cdb: and eax, r13d
    *(bytes<0>*)<sym> = t482;

    // 0x1404f9cde: or eax, r12d
    *(bytes<0>*)<sym> = t483;

    // 0x1404f9ce3: lea esi, [rax + r10]
    *(bytes<0>*)<sym> = t484;

    // 0x1404f9d02: and edi, esi
    *(bytes<0>*)<sym> = t485;

    // 0x1404f9d0f: xor r8d, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1404f9d12: cmp r15d, edi
    *(bytes<0>*)<sym> = t487;

    // 0x1404f9d1f: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t488;

    // 0x1404f9d30: movzx eax, al
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x1404f9d92: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7900062fb02110c;

    // 0x1404f9d98: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3572;

    // 0x1404f9dd5: lea r9d, [rax + r11]
    *(bytes<0>*)<sym> = t459;

    // 0x1404f9dde: and r9d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x1404f9ded: cmp dword ptr [rbp - 0x10], r9d
    *(bytes<0>*)<sym> = t492;

    // 0x1404f9df4: add r8d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x1404f9df7: add r14d, r8d
    *(bytes<0>*)<sym> = t494;

    // 0x1404f9e04: and ecx, edx
    *(bytes<0>*)<sym> = t495;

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
    *(bytes<0>*)<sym> = t496;

    // 0x1404f9e26: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t497;

    // 0x1404f9e30: mov r8d, ecx
    *(bytes<0>*)<sym> = t498;

    // 0x1404f9e33: and r8d, eax
    *(bytes<0>*)<sym> = t499;

    // 0x1404f9e36: or r8d, r14d
    *(bytes<0>*)<sym> = t500;

    // 0x1404f9e3c: add r10d, r8d
    *(bytes<0>*)<sym> = t501;

    // 0x1404f9e5d: xor r10d, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1404f9e60: and ebx, r15d
    *(bytes<0>*)<sym> = t502;

    // 0x1404f9e63: cmp dword ptr [rbp - 0x30], ebx
    *(bytes<0>*)<sym> = t503;

    // 0x1404f9e6e: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t504;

    // 0x1404f9e80: movzx eax, al
    *(bytes<0>*)<sym> = t505;
    *(bytes<0>*)<sym> = t506;

    // 0x1404f9ea5: lea r12d, [rdi + rdx]
    *(bytes<0>*)<sym> = t507;

    // 0x1404f9ec6: mov r14d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x1404f9ec9: and r14d, r10d
    *(bytes<0>*)<sym> = t508;

    // 0x1404f9ecc: and r8d, r10d
    *(bytes<0>*)<sym> = t509;

    // 0x1404f9ecf: and r12d, r10d
    *(bytes<0>*)<sym> = t509;

    // 0x1404f9ed9: mov ecx, edx
    *(bytes<0>*)<sym> = t507;

    // 0x1404f9edb: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t510;
    *(uint8_t*)0x7fff001fed0e = t511;
    *(uint8_t*)0x7fff001fed0d = t512;
    *(uint8_t*)0x7fff001fed0c = t513;
    *(uint8_t*)0x7fff001fed0b = t514;
    *(uint8_t*)0x7fff001fed0a = t515;
    *(uint8_t*)0x7fff001fed09 = t516;
    *(uint64_t*)0x7fff001fed08 = v3950;

    // 0x1404f9ee2: shr ecx, 0xc
    *(bytes<0>*)<sym> = t517;

    // 0x1404f9ee9: and ecx, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x1404f9ef6: cmp r14w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f01: cmp r12w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f0f: and r8d, r10d
    *(bytes<0>*)<sym> = t518;

    // 0x1404f9f18: and r10d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x1404f9f1b: shl eax, 0xc
    *(bytes<0>*)<sym> = t520;

    // 0x1404f9f1e: or eax, r12d
    *(bytes<0>*)<sym> = t521;

    // 0x1404f9f24: mov r12d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x1404f9f27: shr r12d, 0x18
    *(bytes<0>*)<sym> = t522;

    // 0x1404f9f2e: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f38: test r13d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f49: cmp r10w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f56: test r15d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404f9f73: movzx ecx, r12b
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x1404f9f77: shl ecx, 0x18
    *(bytes<0>*)<sym> = t525;

    // 0x1404f9f7f: and eax, edx
    *(bytes<0>*)<sym> = t526;

    // 0x1404f9f81: or eax, ecx
    *(bytes<0>*)<sym> = t527;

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
    *(uint8_t*)0x7fff001feda3 = t528;
    *(uint8_t*)0x7fff001feda2 = t529;
    *(uint8_t*)0x7fff001feda1 = t530;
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
    *(bytes<0>*)<sym> = t531;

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
    *(bytes<0>*)<sym> = t532;

    // 0x1404fa0e1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t533;
    *(uint8_t*)0x7fff001fee06 = t534;
    *(uint8_t*)0x7fff001fee05 = t535;
    *(uint8_t*)0x7fff001fee04 = t536;
    *(uint8_t*)0x7fff001fee03 = t537;
    *(uint8_t*)0x7fff001fee02 = t538;
    *(uint8_t*)0x7fff001fee01 = t539;
    *(uint64_t*)0x7fff001fee00 = v4734;

    // 0x1404fa158: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t540;
    *(uint8_t*)0x7fff001fedc6 = t541;
    *(uint8_t*)0x7fff001fedc5 = t542;
    *(uint8_t*)0x7fff001fedc4 = t543;
    *(uint8_t*)0x7fff001fedc3 = t544;
    *(uint8_t*)0x7fff001fedc2 = t545;
    *(uint8_t*)0x7fff001fedc1 = t546;
    *(uint64_t*)0x7fff001fedc0 = v4871;

    // 0x1404fa173: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t547;
    *(uint8_t*)0x7fff001fedb6 = t548;
    *(uint8_t*)0x7fff001fedb5 = t549;
    *(uint8_t*)0x7fff001fedb4 = t550;
    *(uint8_t*)0x7fff001fedb3 = t551;
    *(uint8_t*)0x7fff001fedb2 = t552;
    *(uint8_t*)0x7fff001fedb1 = t553;
    *(uint64_t*)0x7fff001fedb0 = v4908;

    // 0x1404fa186: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4925;

    // 0x1404fa1a0: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t554;
    *(uint8_t*)0x7fff001fed56 = t555;
    *(uint8_t*)0x7fff001fed55 = t556;
    *(uint8_t*)0x7fff001fed54 = t557;
    *(uint8_t*)0x7fff001fed53 = t558;
    *(uint8_t*)0x7fff001fed52 = t559;
    *(uint8_t*)0x7fff001fed51 = t560;
    *(uint64_t*)0x7fff001fed50 = v4956;

    // 0x1404fa1b4: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd73812fa9ba9c692;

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
    *(uint8_t*)0x7fff001fed2f = t561;
    *(uint8_t*)0x7fff001fed2e = t562;
    *(uint8_t*)0x7fff001fed2d = t563;
    *(uint8_t*)0x7fff001fed2c = t564;
    *(uint8_t*)0x7fff001fed2b = t565;
    *(uint8_t*)0x7fff001fed2a = t566;
    *(uint8_t*)0x7fff001fed29 = t567;
    *(uint64_t*)0x7fff001fed28 = v5227;

    // 0x1404fa2d3: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t568;
    *(uint8_t*)0x7fff001fed46 = t569;
    *(uint8_t*)0x7fff001fed45 = t570;
    *(uint8_t*)0x7fff001fed44 = t571;
    *(uint8_t*)0x7fff001fed43 = t572;
    *(uint8_t*)0x7fff001fed42 = t573;
    *(uint8_t*)0x7fff001fed41 = t574;
    *(uint64_t*)0x7fff001fed40 = v5318;

    // 0x1404fa33e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t575;
    *(uint8_t*)0x7fff001fed3e = t576;
    *(uint8_t*)0x7fff001fed3d = t577;
    *(uint8_t*)0x7fff001fed3c = t578;
    *(uint8_t*)0x7fff001fed3b = t579;
    *(uint8_t*)0x7fff001fed3a = t580;
    *(uint8_t*)0x7fff001fed39 = t581;
    *(uint64_t*)0x7fff001fed38 = v5438;

    // 0x1404fa35f: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t582;
    *(uint8_t*)0x7fff001fed4e = t583;
    *(uint8_t*)0x7fff001fed4d = t584;
    *(uint8_t*)0x7fff001fed4c = t585;
    *(uint8_t*)0x7fff001fed4b = t586;
    *(uint8_t*)0x7fff001fed4a = t587;
    *(uint8_t*)0x7fff001fed49 = t588;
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
    *(bytes<0>*)<sym> = t589;

    // 0x1404fa3b8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t590;
    *(uint8_t*)0x7fff001fee16 = t591;
    *(uint8_t*)0x7fff001fee15 = t592;
    *(uint8_t*)0x7fff001fee14 = t593;
    *(uint8_t*)0x7fff001fee13 = t594;
    *(uint8_t*)0x7fff001fee12 = t595;
    *(uint8_t*)0x7fff001fee11 = t596;
    *(uint64_t*)0x7fff001fee10 = v5584;

    // 0x1404fa3eb: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t597;
    *(uint8_t*)0x7fff001fed36 = t598;
    *(uint8_t*)0x7fff001fed35 = t599;
    *(uint8_t*)0x7fff001fed34 = t600;
    *(uint8_t*)0x7fff001fed33 = t601;
    *(uint8_t*)0x7fff001fed32 = t602;
    *(uint8_t*)0x7fff001fed31 = t603;
    *(uint64_t*)0x7fff001fed30 = v5655;

    // 0x1404fa4bd: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xfa;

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
    *(uint8_t*)0x7fff001fee27 = t604;
    *(uint8_t*)0x7fff001fee26 = t605;
    *(uint8_t*)0x7fff001fee25 = t606;
    *(uint8_t*)0x7fff001fee24 = t607;
    *(uint8_t*)0x7fff001fee23 = t608;
    *(uint8_t*)0x7fff001fee22 = t609;
    *(uint8_t*)0x7fff001fee21 = t610;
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
    *(uint8_t*)0x7fff001fedb7 = t611;
    *(uint8_t*)0x7fff001fedb6 = t612;
    *(uint8_t*)0x7fff001fedb5 = t613;
    *(uint8_t*)0x7fff001fedb4 = t614;
    *(uint8_t*)0x7fff001fedb3 = t615;
    *(uint8_t*)0x7fff001fedb2 = t616;
    *(uint8_t*)0x7fff001fedb1 = t617;
    *(uint64_t*)0x7fff001fedb0 = v7230;

    // 0x1404fa8df: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t618;
    *(uint8_t*)0x7fff001fedbe = t619;
    *(uint8_t*)0x7fff001fedbd = t620;
    *(uint8_t*)0x7fff001fedbc = t621;
    *(uint8_t*)0x7fff001fedbb = t622;
    *(uint8_t*)0x7fff001fedba = t623;
    *(uint8_t*)0x7fff001fedb9 = t624;
    *(uint64_t*)0x7fff001fedb8 = v7265;

    // 0x1404fa902: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t625;
    *(uint8_t*)0x7fff001fedc6 = t626;
    *(uint8_t*)0x7fff001fedc5 = t627;
    *(uint8_t*)0x7fff001fedc4 = t628;
    *(uint8_t*)0x7fff001fedc3 = t629;
    *(uint8_t*)0x7fff001fedc2 = t630;
    *(uint8_t*)0x7fff001fedc1 = t631;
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
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v8208;

    // 0x1404fab97: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t639;
    *(uint8_t*)0x7fff001fee4e = t640;
    *(uint8_t*)0x7fff001fee4d = t641;
    *(uint8_t*)0x7fff001fee4c = t642;
    *(uint8_t*)0x7fff001fee4b = t643;
    *(uint8_t*)0x7fff001fee4a = t644;
    *(uint8_t*)0x7fff001fee49 = t645;
    *(uint64_t*)0x7fff001fee48 = v8221;

    // 0x1404fab9c: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t646;
    *(uint8_t*)0x7fff001fee76 = t647;
    *(uint8_t*)0x7fff001fee75 = t648;
    *(uint8_t*)0x7fff001fee74 = t649;
    *(uint8_t*)0x7fff001fee73 = t650;
    *(uint8_t*)0x7fff001fee72 = t651;
    *(uint8_t*)0x7fff001fee71 = t652;
    *(uint64_t*)0x7fff001fee70 = v8064;

    // 0x1404faba1: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t653;
    *(uint8_t*)0x7fff001fef36 = t654;
    *(uint8_t*)0x7fff001fef35 = t655;
    *(uint8_t*)0x7fff001fef34 = t656;
    *(uint8_t*)0x7fff001fef33 = t657;
    *(uint8_t*)0x7fff001fef32 = t658;
    *(uint8_t*)0x7fff001fef31 = t659;
    *(uint64_t*)0x7fff001fef30 = v8127;

    // 0x1404fabb1: movzx edi, dil
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x1404fabeb: mov qword ptr [r12 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t662;
    *(uint8_t*)0x7fff001fef46 = t663;
    *(uint8_t*)0x7fff001fef45 = t664;
    *(uint8_t*)0x7fff001fef44 = t665;
    *(uint8_t*)0x7fff001fef43 = t666;
    *(uint8_t*)0x7fff001fef42 = t667;
    *(uint8_t*)0x7fff001fef41 = t668;
    *(uint64_t*)0x7fff001fef40 = v8337;

    // 0x1404fac0b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t669;
    *(uint8_t*)0x7fff001fef9e = t670;
    *(uint8_t*)0x7fff001fef9d = t671;
    *(uint8_t*)0x7fff001fef9c = t672;
    *(uint8_t*)0x7fff001fef9b = t673;
    *(uint8_t*)0x7fff001fef9a = t674;
    *(uint8_t*)0x7fff001fef99 = t675;
    *(uint64_t*)0x7fff001fef98 = v8379;

    // 0x1404fac30: imul edx, edi
    *(bytes<0>*)<sym> = t676;

    // 0x1404fac33: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t677;

    // 0x1404fac36: add esi, 0x53b798db
    *(bytes<0>*)<sym> = t678;

    // 0x1404facae: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t679;
    *(uint8_t*)0x7fff001fefb6 = t680;
    *(uint8_t*)0x7fff001fefb5 = t681;
    *(uint8_t*)0x7fff001fefb4 = t682;
    *(uint8_t*)0x7fff001fefb3 = t683;
    *(uint8_t*)0x7fff001fefb2 = t684;
    *(uint8_t*)0x7fff001fefb1 = t685;
    *(uint64_t*)0x7fff001fefb0 = v8597;

    // 0x1404fad03: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t686;
    *(uint8_t*)0x7fff001fefde = t687;
    *(uint8_t*)0x7fff001fefdd = t688;
    *(uint8_t*)0x7fff001fefdc = t689;
    *(uint8_t*)0x7fff001fefdb = t690;
    *(uint8_t*)0x7fff001fefda = t691;
    *(uint8_t*)0x7fff001fefd9 = t692;
    *(uint64_t*)0x7fff001fefd8 = v8682;

    // 0x1404fad18: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x2a;
    *(uint8_t*)0x7fff001fefe6 = 0x1a;
    *(uint8_t*)0x7fff001fefe5 = 0x8c;
    *(uint8_t*)0x7fff001fefe4 = 0xe;
    *(uint8_t*)0x7fff001fefe3 = 0x49;
    *(uint8_t*)0x7fff001fefe2 = 0xb;
    *(uint8_t*)0x7fff001fefe1 = 0x34;
    *(uint64_t*)0x7fff001fefe0 = v8703;

    // 0x1403a50cf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x1403a50d4;

    // 0x1403a50dc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1403a50e0;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t693;
    *(uint8_t*)0x7fff001feff6 = t694;
    *(uint8_t*)0x7fff001feff5 = t695;
    *(uint8_t*)0x7fff001feff4 = t696;
    *(uint8_t*)0x7fff001feff3 = t697;
    *(uint8_t*)0x7fff001feff2 = t698;
    *(uint8_t*)0x7fff001feff1 = t699;
    *(uint64_t*)0x7fff001feff0 = v8918;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t700;
    *(uint8_t*)0x7fff001fefee = t701;
    *(uint8_t*)0x7fff001fefed = t702;
    *(uint8_t*)0x7fff001fefec = t703;
    *(uint8_t*)0x7fff001fefeb = t704;
    *(uint8_t*)0x7fff001fefea = t705;
    *(uint8_t*)0x7fff001fefe9 = t706;
    *(uint64_t*)0x7fff001fefe8 = v8948;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xc21aa0e2de68b364: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t707;
    *(uint8_t*)0x203e7b6b0ec27c = t707;

    // 0xc21aa0e2de68b366: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t708;
    *(uint8_t*)0x203e7b6b0ec27c = t708;

    // 0xc21aa0e2de68b368: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t709;
    *(uint8_t*)0x203e7b6b0ec27c = t709;

    // 0xc21aa0e2de68b36a: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t710;
    *(uint8_t*)0x203e7b6b0ec27c = t710;

    // 0xc21aa0e2de68b36c: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t711;
    *(uint8_t*)0x203e7b6b0ec27c = t711;

    // 0xc21aa0e2de68b36e: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t712;
    *(uint8_t*)0x203e7b6b0ec27c = t712;

    // 0xc21aa0e2de68b370: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t713;
    *(uint8_t*)0x203e7b6b0ec27c = t713;

    // 0xc21aa0e2de68b372: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t714;
    *(uint8_t*)0x203e7b6b0ec27c = t714;

    // 0xc21aa0e2de68b374: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t715;
    *(uint8_t*)0x203e7b6b0ec27c = t715;

    // 0xc21aa0e2de68b376: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t716;
    *(uint8_t*)0x203e7b6b0ec27c = t716;

    // 0xc21aa0e2de68b378: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t717;
    *(uint8_t*)0x203e7b6b0ec27c = t717;

    // 0xc21aa0e2de68b37a: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t718;
    *(uint8_t*)0x203e7b6b0ec27c = t718;

    // 0xc21aa0e2de68b37c: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t719;
    *(uint8_t*)0x203e7b6b0ec27c = t719;

    // 0xc21aa0e2de68b37e: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t720;
    *(uint8_t*)0x203e7b6b0ec27c = t720;

    // 0xc21aa0e2de68b380: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t721;
    *(uint8_t*)0x203e7b6b0ec27c = t721;

    // 0xc21aa0e2de68b382: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t722;
    *(uint8_t*)0x203e7b6b0ec27c = t722;

    // 0xc21aa0e2de68b384: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t723;
    *(uint8_t*)0x203e7b6b0ec27c = t723;

    // 0xc21aa0e2de68b386: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t724;
    *(uint8_t*)0x203e7b6b0ec27c = t724;

    // 0xc21aa0e2de68b388: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t725;
    *(uint8_t*)0x203e7b6b0ec27c = t725;

    // 0xc21aa0e2de68b38a: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t726;
    *(uint8_t*)0x203e7b6b0ec27c = t726;

    // 0xc21aa0e2de68b38c: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t727;
    *(uint8_t*)0x203e7b6b0ec27c = t727;

    // 0xc21aa0e2de68b38e: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t728;
    *(uint8_t*)0x203e7b6b0ec27c = t728;

    // 0xc21aa0e2de68b390: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t729;
    *(uint8_t*)0x203e7b6b0ec27c = t729;

    // 0xc21aa0e2de68b392: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t730;
    *(uint8_t*)0x203e7b6b0ec27c = t730;

    // 0xc21aa0e2de68b394: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t731;
    *(uint8_t*)0x203e7b6b0ec27c = t731;

    // 0xc21aa0e2de68b396: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t732;
    *(uint8_t*)0x203e7b6b0ec27c = t732;

    // 0xc21aa0e2de68b398: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t733;
    *(uint8_t*)0x203e7b6b0ec27c = t733;

    // 0xc21aa0e2de68b39a: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t734;
    *(uint8_t*)0x203e7b6b0ec27c = t734;

    // 0xc21aa0e2de68b39c: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t735;
    *(uint8_t*)0x203e7b6b0ec27c = t735;

    // 0xc21aa0e2de68b39e: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t736;
    *(uint8_t*)0x203e7b6b0ec27c = t736;

    // 0xc21aa0e2de68b3a0: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t737;
    *(uint8_t*)0x203e7b6b0ec27c = t737;

    // 0xc21aa0e2de68b3a2: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t738;
    *(uint8_t*)0x203e7b6b0ec27c = t738;

    // 0xc21aa0e2de68b3a4: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t739;
    *(uint8_t*)0x203e7b6b0ec27c = t739;

    // 0xc21aa0e2de68b3a6: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t740;
    *(uint8_t*)0x203e7b6b0ec27c = t740;

    // 0xc21aa0e2de68b3a8: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t741;
    *(uint8_t*)0x203e7b6b0ec27c = t741;

    // 0xc21aa0e2de68b3aa: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t742;
    *(uint8_t*)0x203e7b6b0ec27c = t742;

    // 0xc21aa0e2de68b3ac: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t743;
    *(uint8_t*)0x203e7b6b0ec27c = t743;

    // 0xc21aa0e2de68b3ae: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t744;
    *(uint8_t*)0x203e7b6b0ec27c = t744;

    // 0xc21aa0e2de68b3b0: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t745;
    *(uint8_t*)0x203e7b6b0ec27c = t745;

    // 0xc21aa0e2de68b3b2: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t746;
    *(uint8_t*)0x203e7b6b0ec27c = t746;

    // 0xc21aa0e2de68b3b4: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t747;
    *(uint8_t*)0x203e7b6b0ec27c = t747;

    // 0xc21aa0e2de68b3b6: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t748;
    *(uint8_t*)0x203e7b6b0ec27c = t748;

    // 0xc21aa0e2de68b3b8: add byte ptr [rax], al
    *(uint8_t*)0x203e7b6b0ec27c = t749;
    *(uint8_t*)0x203e7b6b0ec27c = t749;
```
