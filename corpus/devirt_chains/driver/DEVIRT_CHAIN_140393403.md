# Devirtualized pseudocode — chain driver_140393403

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140393403` |
| seed | `0x8418706778b975df` |
| insns_emulated | `1275` |
| expected_insns | `1144` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1139 |
| raw mem_writes | 1362 |
| stmts after lifting | 2501 |
| constant-only writes before fold | 1120 |
| constant-only writes after fold  | 1120 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 552 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2899 - v2835)
    t2 = (v2911 + v2901)
    t3 = (v2959 - v2841)
    t4 = (v2975 + v2967)
    t5 = (v3057 - v2835)
    t6 = (v3067 - v2841)
    t7 = (v3069 - v3032)
    t8 = (v3085 + v3077)
    t9 = (v2841 + v2835)
   t10 = (v3095 + v3032)
   t11 = (v3304 * v3185)
   t12 = (v3310 & v3306)
   t13 = (v3319 & v3321)
   t14 = (v3337 >> 0x21)
   t15 = zext<?>(v3354)
   t16 = (v3355 << 0x21)
   t17 = (v3363 | v3323)
   t18 = (v3377 - v3370)
   t19 = (v3408 + v2901)
   t20 = (v3444 - v3454)
   t21 = (v3469 + v3461)
   t22 = (v3059 - v3454)
   t23 = (v3495 - v3491)
   t24 = (v3511 + v3503)
   t25 = (v3454 + v2835)
   t26 = (v3521 + v3491)
   t27 = (v3584 & v3321)
   t28 = zext<?>(v3614)
   t29 = (v3615 << 0x21)
   t30 = (v3623 | v3592)
   t31 = (v3650 * v3263)
   t32 = (v3656 >> 0x2)
   t33 = zext<?>(v3665)
   t34 = zext<?>(v3668)
   t35 = zext<?>(v3676)
   t36 = zext<?>(v3684)
   t37 = zext<?>(v3687)
   t38 = zext<?>(v3695)
   t39 = zext<?>(v3703)
   t40 = zext<?>(v3706)
   t41 = zext<?>(v3714)
   t42 = zext<?>(v3722)
   t43 = (v3730 >> 0x11)
   t44 = zext<?>(v3741)
   t45 = zext<?>(v3744)
   t46 = zext<?>(v3752)
   t47 = zext<?>(v3755)
   t48 = zext<?>(v3763)
   t49 = zext<?>(v3773)
   t50 = (v3781 >> 0x4)
   t51 = zext<?>(v3790)
   t52 = zext<?>(v3798)
   t53 = zext<?>(v3806)
   t54 = zext<?>(v3814)
   t55 = zext<?>(v3822)
   t56 = zext<?>(v3830)
   t57 = zext<?>(v3838)
   t58 = zext<?>(v3846)
   t59 = zext<?>(v3889)
   t60 = zext<?>(v3892)
   t61 = zext<?>(v3900)
   t62 = zext<?>(v3903)
   t63 = zext<?>(v3911)
   t64 = zext<?>(v3919)
   t65 = zext<?>(v3922)
   t66 = zext<?>(v3925)
   t67 = concat(extract<63:8>(v3920), (extract<7:0>(v3783) ^ extract<7:0>(v3925)))
   t68 = zext<?>(v3940)
   t69 = zext<?>(v3943)
   t70 = zext<?>(v3951)
   t71 = zext<?>(v3954)
   t72 = zext<?>(v3962)
   t73 = zext<?>(v3970)
   t74 = zext<?>(v3973)
   t75 = zext<?>(v3981)
   t76 = zext<?>(v3995)
   t77 = zext<?>(v4003)
   t78 = zext<?>(v4011)
   t79 = zext<?>(v4021)
   t80 = zext<?>(v4029)
   t81 = zext<?>(v4037)
   t82 = concat(extract<63:8>(v4038), (extract<7:0>(v3732) ^ extract<7:0>(v3892)))
   t83 = zext<?>(v4047)
   t84 = zext<?>(v4050)
   t85 = zext<?>(v4058)
   t86 = zext<?>(v4066)
   t87 = zext<?>(v4075)
   t88 = zext<?>(v4078)
   t89 = zext<?>(v4086)
   t90 = zext<?>(v4112)
   t91 = zext<?>(v4120)
   t92 = zext<?>(v4128)
   t93 = (v4138 - v3637)
   t94 = zext<?>(v4173)
   t95 = zext<?>(v4176)
   t96 = zext<?>(v4184)
   t97 = concat(extract<63:16>(v4208), (extract<15:0>(v4176) + extract<15:0>(v4184)))
   t98 = zext<?>(v4232)
   t99 = zext<?>(v4241)
  t100 = zext<?>(v4249)
  t101 = (v4421 * v3185)
  t102 = (v4429 ^ v4427)
  t103 = (v4433 * v4427)
  t104 = (v4444 >> 0x3c)
  t105 = (v4453 >> 0x20)
  t106 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
  t107 = (v4462 ^ v4440)
  t108 = (v4480 ^ v4478)
  t109 = (v4482 * v4478)
  t110 = (v4493 >> 0x3c)
  t111 = (v4502 >> 0x20)
  t112 = (v4504 >> (zext<64>(extract<7:0>(v4495)) & 0x3f))
  t113 = (v4476 * v4427)
  t114 = (v4511 ^ v4489)
  t115 = (v4522 * v4478)
  t116 = (v4535 ^ v4533)
  t117 = (v4537 * v4533)
  t118 = (v4548 >> 0x3c)
  t119 = (v4557 >> 0x20)
  t120 = (v4559 >> (zext<64>(extract<7:0>(v4550)) & 0x3f))
  t121 = (v4566 ^ v4544)
  t122 = (v4573 * v4533)
  t123 = (v4518 ^ v4529)
  t124 = (v4602 + v4584)
  t125 = (v4580 ^ v4529)
  t126 = concat(extract<63:8>(v4544), ((v4627 == 1) ? 0x1 : 0x0))
  t127 = (v4431 ^ v4631)
  t128 = (v4646 * v4631)
  t129 = (v4657 >> 0x3c)
  t130 = (v4666 >> 0x20)
  t131 = (v4668 >> (zext<64>(extract<7:0>(v4659)) & 0x3f))
  t132 = (v4675 ^ v4653)
  t133 = (v4682 * v4631)
  t134 = (v4689 ^ v4529)
  t135 = concat(0xb962cc6d7688d1, ((v4708 == 1) ? 0x1 : 0x0))
  t136 = (v4714 ^ v4712)
  t137 = (v4716 * v4712)
  t138 = (v4727 >> 0x3c)
  t139 = (v4736 >> 0x20)
  t140 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
  t141 = (v4745 ^ v4723)
  t142 = (v4752 * v4712)
  t143 = (v4759 ^ v4529)
  t144 = concat(0xb962cc6d7688d1, (((v4708 == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, ((v4785 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v4799)
  t147 = zext<?>(v4809)
  t148 = (v4604 * v4810)
  t149 = (v4852 - v4828)
  t150 = (v4862 + v4828)
  t151 = (v4880 ^ v4876)
  t152 = (v4882 * v4876)
  t153 = (v4893 >> 0x3c)
  t154 = (v4902 >> 0x20)
  t155 = (v4904 >> (zext<64>(extract<7:0>(v4895)) & 0x3f))
  t156 = (v4911 ^ v4889)
  t157 = (v4927 ^ v4925)
  t158 = (v4929 * v4925)
  t159 = (v4940 >> 0x3c)
  t160 = (v4949 >> 0x20)
  t161 = (v4951 >> (zext<64>(extract<7:0>(v4942)) & 0x3f))
  t162 = (v4918 * v4876)
  t163 = (v4958 ^ v4936)
  t164 = (v4969 * v4925)
  t165 = (v4965 ^ v4976)
  t166 = (v4987 ^ v4980)
  t167 = concat(extract<63:8>(v4633), ((v4994 == 1) ? 0x1 : 0x0))
  t168 = (v5015 ^ v5013)
  t169 = (v5017 * v5013)
  t170 = (v5028 >> 0x3c)
  t171 = (v5037 >> 0x20)
  t172 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
  t173 = (v5046 ^ v5024)
  t174 = (v5053 * v5013)
  t175 = (v5060 ^ v4976)
  t176 = (v5071 ^ v5064)
  t177 = concat(extract<63:8>(v4185), ((v5078 == 1) ? 0x1 : 0x0))
  t178 = (v5099 ^ v5097)
  t179 = (v5101 * v5097)
  t180 = (v5112 >> 0x3c)
  t181 = (v5121 >> 0x20)
  t182 = (v5123 >> (zext<64>(extract<7:0>(v5114)) & 0x3f))
  t183 = (v5130 ^ v5108)
  t184 = (v5137 * v5097)
  t185 = (v5144 ^ v4976)
  t186 = concat(extract<63:8>(v4185), (((v5078 == 1) ? 0x1 : 0x0) & ((v4994 == 1) ? 0x1 : 0x0)))
  t187 = (v5162 ^ v5148)
  t188 = concat(extract<63:8>(v4723), ((v5169 == 1) ? 0x1 : 0x0))
  t189 = (v5192 ^ v5188)
  t190 = (v5194 * v5188)
  t191 = (v5205 >> 0x3c)
  t192 = (v5214 >> 0x20)
  t193 = (v5216 >> (zext<64>(extract<7:0>(v5207)) & 0x3f))
  t194 = (v5223 ^ v5201)
  t195 = (v5230 * v5188)
  t196 = (v5243 ^ v5241)
  t197 = (v5245 * v5241)
  t198 = (v5256 >> 0x3c)
  t199 = (v5265 >> 0x20)
  t200 = (v5267 >> (zext<64>(extract<7:0>(v5258)) & 0x3f))
  t201 = (v5274 ^ v5252)
  t202 = (v5281 * v5241)
  t203 = (v5237 ^ v5288)
  t204 = (v5299 ^ v5292)
  t205 = (v5310 ^ v5308)
  t206 = (v5312 * v5308)
  t207 = (v5323 >> 0x3c)
  t208 = (v5332 >> 0x20)
  t209 = (v5334 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
  t210 = (v5341 ^ v5319)
  t211 = (v5348 * v5308)
  t212 = (v5355 ^ v5288)
  t213 = (v5366 ^ v5359)
  t214 = concat(extract<63:8>(v4185), ((((v5078 == 1) ? 0x1 : 0x0) & ((v4994 == 1) ? 0x1 : 0x0)) & ((v5169 == 1) ? 0x1 : 0x0)))
  t215 = zext<?>(v5383)
  t216 = zext<?>(v5393)
  t217 = (v5412 - v4874)
  t218 = (v5414 * v5394)
  t219 = (v5426 + v4874)
  t220 = (v5428 + v5422)
  t221 = (v4874 + v5422)
  t222 = (v5481 - v5468)
  t223 = -(v5468)
  t224 = (v5368 | v5301)
  t225 = concat(extract<63:8>(v5301), ((v5521 == 1) ? 0x1 : 0x0))
  t226 = (v5527 ^ v5525)
  t227 = (v5529 * v5525)
  t228 = (v5540 >> 0x3c)
  t229 = (v5549 >> 0x20)
  t230 = (v5551 >> (zext<64>(extract<7:0>(v5542)) & 0x3f))
  t231 = (v5558 ^ v5536)
  t232 = (v5565 * v5525)
  t233 = concat(extract<63:8>(v5301), 0x0)
  t234 = (v5572 ^ v5288)
  t235 = concat(0x0, ((v5598 == 1) ? 0x1 : 0x0))
  t236 = (v5190 ^ v5626)
  t237 = (v5628 * v5626)
  t238 = (v5639 >> 0x3c)
  t239 = (v5648 >> 0x20)
  t240 = (v5650 >> (zext<64>(extract<7:0>(v5641)) & 0x3f))
  t241 = (v5657 ^ v5635)
  t242 = (v5664 * v5626)
  t243 = (v5671 ^ v5288)
  t244 = (v5675 - v4874)
  t245 = (v5682 - v5422)
  t246 = (v5717 + v5709)
  t247 = (v5814 + v5764)
  t248 = (v6256 - v4874)
  t249 = (v6258 - v5422)
  t250 = (v6298 + v6290)
  t251 = (v6355 ^ v6351)
  t252 = (v6357 * v6351)
  t253 = (v6368 >> 0x3c)
  t254 = (v6377 >> 0x20)
  t255 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
  t256 = (v6386 ^ v6364)
  t257 = (v6353 ^ v6400)
  t258 = (v6402 * v6400)
  t259 = (v6413 >> 0x3c)
  t260 = (v6422 >> 0x20)
  t261 = (v6424 >> (zext<64>(extract<7:0>(v6415)) & 0x3f))
  t262 = (v6393 * v6351)
  t263 = (v6431 ^ v6409)
  t264 = (v6442 * v6400)
  t265 = (v6449 ^ v6438)
  t266 = (v6460 ^ v6453)
  t267 = (v6462 + v2835)
  t268 = (v6477 * v6469)
  t269 = (v6479 - v6483)
  t270 = (v6493 + v6485)
  t271 = (v6495 * v4810)
  t272 = (v6537 - v6533)
  t273 = (v6547 - v6483)
  t274 = (v6533 + v6483)
  t275 = (v6539 - v6573)
  t276 = (v6565 + v6573)
  t277 = (v6593 + v6585)
  t278 = (v6577 * v6630)
  t279 = (v6595 + v6648)
  t280 = (v6671 - v6664)
  t281 = (v6681 + v6673)
  t282 = (v6683 * v6725)
  t283 = (v6734 + v6742)
  t284 = (v6985 * v6725)
  t285 = (v7007 | v4989)
  t286 = (v7009 | v5073)
  t287 = concat(0x0, ((v7039 == 0) ? 0x1 : 0x0))
  t288 = zext<?>(v7093)
  t289 = (v7115 * v7108)
  t290 = (v7121 + v7117)
  t291 = zext<?>(v7173)
  t292 = zext<?>(v7176)
  t293 = zext<?>(v7184)
  t294 = zext<?>(v7213)
  t295 = (v7108 * v3153)
  t296 = zext<?>(v7233)
  t297 = zext<?>(v7260)
  t298 = zext<?>(v7268)
  t299 = zext<?>(v7295)
  t300 = zext<?>(v7314)
  t301 = zext<?>(v7322)
  t302 = (v7330 * v7323)
  t303 = (v7336 * v7323)
  t304 = (v7342 + v7338)
  t305 = (v7344 * v7352)
  t306 = (v7332 + v7354)
  t307 = (v7338 - v7354)
  t308 = (v7366 + v3263)
  t309 = (v7358 + v7392)
  t310 = (v7384 - v7392)
  t311 = (v7404 * v6630)
  t312 = (v7412 + v7396)
  t313 = zext<?>(v7435)
  t314 = concat(extract<63:8>(v7436), (((v4785 == 1) ? 0x1 : 0x0) & v4806))
  t315 = concat(0x0, ((v5078 == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, (((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)))
  t317 = concat(0x0, ((((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)) & ((v4994 == 1) ? 0x1 : 0x0)))
  t318 = (v7468 + v2835)
  t319 = (v7470 + v7480)
  t320 = concat(0x0, (0x1 & ((((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)) & ((v4994 == 1) ? 0x1 : 0x0))))
  t321 = zext<?>(v7507)
  t322 = zext<?>(v7533)
  t323 = zext<?>(v7538)
  t324 = zext<?>(v7547)
  t325 = zext<?>(v7550)
  t326 = concat(extract<63:16>(v7551), (zext<16>(extract<7:0>((v7548 + v7525))) * zext<16>((0x1 & ((((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)) & ((v4994 == 1) ? 0x1 : 0x0))))))
  t327 = zext<?>(v7557)
  t328 = zext<?>(v7570)
  t329 = concat(extract<63:8>(v7571), (extract<7:0>((v7562 + v7548)) - extract<7:0>((zext<16>(extract<7:0>((v7548 + v7525))) * zext<16>((0x1 & ((((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)) & ((v4994 == 1) ? 0x1 : 0x0))))))))
  t330 = zext<?>(v7581)
  t331 = concat(extract<63:8>(v7582), (extract<7:0>(v7581) - extract<7:0>((zext<16>(extract<7:0>((v7548 + v7525))) * zext<16>((0x1 & ((((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)) & ((v4994 == 1) ? 0x1 : 0x0))))))))
  t332 = concat(extract<63:8>(v7539), (extract<7:0>(v7538) - extract<7:0>((zext<16>(extract<7:0>((v7548 + v7525))) * zext<16>((0x1 & ((((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)) & ((v4994 == 1) ? 0x1 : 0x0))))))))
  t333 = concat(extract<63:8>(v7558), (extract<7:0>((zext<16>(extract<7:0>((v7548 + v7525))) * zext<16>((0x1 & ((((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)) & ((v4994 == 1) ? 0x1 : 0x0)))))) + extract<7:0>((v7508 + (v7508 * 0x2)))))
  t334 = (v7621 * v7352)
  t335 = (v7629 + v7625)
  t336 = (v7614 + v7631)
  t337 = (v7639 * v5394)
  t338 = (v7669 + v7631)
  t339 = (v7676 - v7647)
  t340 = (v7489 >> 0x8)
  t341 = (v7716 + v7631)
  t342 = (v7723 - v7647)
  t343 = (v7625 - v7647)
  t344 = (v7804 + v7796)
  t345 = (v7814 * v7623)
  t346 = (v7647 + v7816)
  t347 = (v7846 + v7838)
  t348 = zext<?>(v7868)
  t349 = concat(extract<63:16>(v7869), 0x0)
  t350 = zext<?>(v7875)
  t351 = zext<?>(v7894)
  t352 = concat(extract<63:16>(v7895), 0x0)
  t353 = zext<?>(v7903)
  t354 = concat(extract<63:8>(v7539), ((extract<7:0>(v7538) - extract<7:0>((zext<16>(extract<7:0>((v7548 + v7525))) * zext<16>((0x1 & ((((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)) & ((v4994 == 1) ? 0x1 : 0x0))))))) + 0x5f))
  t355 = zext<?>(v7922)
  t356 = concat(extract<63:16>(v7923), 0x0)
  t357 = concat(extract<63:8>(v7558), ((extract<7:0>((zext<16>(extract<7:0>((v7548 + v7525))) * zext<16>((0x1 & ((((v5078 == 1) ? 0x1 : 0x0) & ((v5169 == 1) ? 0x1 : 0x0)) & ((v4994 == 1) ? 0x1 : 0x0)))))) + extract<7:0>((v7508 + (v7508 * 0x2)))) + 0x87))
  t358 = (v7965 >> 0x30)
  t359 = (v7860 >> 0x20)
  t360 = zext<?>(v7999)
  t361 = zext<?>(v8002)
  t362 = concat(0xa2eae27fb2773c, (0x74 + extract<7:0>((v8000 + (v8000 * 0x4)))))
  t363 = concat(0xa2eae27fb2773c, ((0x74 + extract<7:0>((v8000 + (v8000 * 0x4)))) + 0x94))
  t364 = concat(extract<63:8>(v8003), extract<7:0>((v8000 + (v8000 * 0x4))))
  t365 = concat(extract<63:8>(v8003), (extract<7:0>((v8000 + (v8000 * 0x4))) + 0x8b))
  t366 = zext<?>(v8060)
  t367 = concat(extract<63:8>(v8061), extract<7:0>(v8060))
  t368 = concat(extract<63:8>(v8061), (extract<7:0>(v8060) + 0x48))
  t369 = (v8123 * v7820)
  t370 = (v8115 + v8127)
  t371 = (v8131 + 0x2b703)
  t372 = (v8147 + v8139)
  t373 = (v8169 + v8161)
  t374 = (v8179 * v7820)
  t375 = (v8193 + v8185)
  t376 = (v8215 >> 0x30)
  t377 = (v8207 >> 0x20)
  t378 = (v8251 + v4584)
  t379 = zext<?>(v8285)
  t380 = concat(extract<63:16>(v8288), (zext<?>(v7506) * zext<16>(extract<7:0>((0xffffffffffffffd5 + v8259)))))
  t381 = zext<?>(v8294)
  t382 = concat(extract<63:8>(v8286), 0xd5)
  t383 = concat(extract<63:8>(v8286), (0xd5 - extract<7:0>((zext<?>(v7506) * zext<16>(extract<7:0>((0xffffffffffffffd5 + v8259)))))))
  t384 = concat(0x0, (0xd5 - extract<7:0>((zext<?>(v7506) * zext<16>(extract<7:0>((0xffffffffffffffd5 + v8259)))))))
  t385 = zext<?>(v8322)
  t386 = concat(extract<63:16>(v8323), 0x0)
  t387 = zext<?>(v8329)
  t388 = concat(extract<63:8>(v8286), ((0xd5 - extract<7:0>((zext<?>(v7506) * zext<16>(extract<7:0>((0xffffffffffffffd5 + v8259)))))) + 0xec))
  t389 = zext<?>(v8348)
  t390 = concat(extract<63:16>(v8349), 0x0)
  t391 = (v8259 >> 0x8)
  t392 = (v8365 - v8357)
  t393 = (v8372 * v8125)
  t394 = (v8380 + v8357)
  t395 = (v8392 - v8384)
  t396 = concat(extract<63:8>(v8295), extract<7:0>((zext<?>(v7506) * zext<16>(extract<7:0>((0xffffffffffffffd5 + v8259))))))
  t397 = concat(extract<63:8>(v8295), (extract<7:0>((zext<?>(v7506) * zext<16>(extract<7:0>((0xffffffffffffffd5 + v8259))))) + 0x2b))
  t398 = (v8447 >> 0x30)
  t399 = (v8411 >> 0x20)
  t400 = (v8490 * v8125)
  t401 = (v8496 * v8125)
  t402 = (v8502 + v8498)
  t403 = (v8498 - v8512)
  t404 = (v8524 + v8516)
  t405 = (v8526 * v5394)
  t406 = (v8516 - v8534)
  t407 = (v8546 + v8538)
  t408 = (v8568 + v8560)
  t409 = (v8590 + v8582)
  t410 = (v8612 + v8604)
  t411 = (v8492 + v8097)
  t412 = (v8626 + v8512)
  t413 = (v8634 + v8534)
  t414 = (v8674 + v8103)
  t415 = (v8682 + v6332)
  t416 = (v8864 * v8862)
  t417 = (v8870 >> 0x20)
  t418 = (v8879 >> 0x3c)
  t419 = (v8872 >> (zext<64>(extract<7:0>(v8881)) & 0x3f))
  t420 = (v8888 ^ v8866)
  t421 = (v8897 * v8862)
  t422 = (v8904 ^ v8858)
  t423 = (v8860 << 0x30)
  t424 = (v8915 | v8754)
  t425 = (v8929 * v8908)
  t426 = -(v8931)
  t427 = (v8947 * v8908)
  t428 = (v8953 ^ v8858)
  t429 = (v8955 ^ v8949)
  t430 = (v8969 * v8908)
  t431 = (v8975 - v8971)
  t432 = (v9041 * v9039)
  t433 = (v9047 >> 0x20)
  t434 = (v9056 >> 0x3c)
  t435 = (v9049 >> (zext<64>(extract<7:0>(v9058)) & 0x3f))
  t436 = (v9065 ^ v9043)
  t437 = (v9072 * v9039)
  t438 = (v9079 ^ v9037)
  t439 = (v9090 * v9083)
  t440 = (v9096 ^ v9092)
  t441 = (v9105 * v9083)
  t442 = (v9111 ^ v9107)
  t443 = (v9120 * v9083)
  t444 = (v9126 ^ v9122)
  t445 = (v9145 * v9035)
  t446 = extract<127:64>((zext<?>(v9145) * zext<?>(v9035)))
  t447 = extract<63:0>(bvudiv(concat(v9148, v9147), 0x0))
  t448 = extract<63:0>(bvurem(concat(v9148, v9147), 0x0))
  t449 = extract<63:56>(v2048)
  t450 = extract<55:48>(v2048)
  t451 = extract<47:40>(v2048)
  t452 = extract<39:32>(v2048)
  t453 = extract<31:24>(v2048)
  t454 = extract<23:16>(v2048)
  t455 = extract<15:8>(v2048)
  t456 = extract<63:56>(v2050)
  t457 = extract<55:48>(v2050)
  t458 = extract<47:40>(v2050)
  t459 = extract<39:32>(v2050)
  t460 = extract<31:24>(v2050)
  t461 = extract<23:16>(v2050)
  t462 = extract<15:8>(v2050)
  t463 = extract<63:56>(v2054)
  t464 = extract<55:48>(v2054)
  t465 = extract<47:40>(v2054)
  t466 = extract<39:32>(v2054)
  t467 = extract<31:24>(v2054)
  t468 = extract<23:16>(v2054)
  t469 = extract<15:8>(v2054)
  t470 = extract<63:56>(v2058)
  t471 = extract<55:48>(v2058)
  t472 = extract<47:40>(v2058)
  t473 = extract<39:32>(v2058)
  t474 = extract<31:24>(v2058)
  t475 = extract<23:16>(v2058)
  t476 = extract<15:8>(v2058)
  t477 = extract<63:56>(v2056)
  t478 = extract<55:48>(v2056)
  t479 = extract<47:40>(v2056)
  t480 = extract<39:32>(v2056)
  t481 = extract<31:24>(v2056)
  t482 = extract<23:16>(v2056)
  t483 = extract<15:8>(v2056)
  t484 = extract<63:56>(v2051)
  t485 = extract<55:48>(v2051)
  t486 = extract<47:40>(v2051)
  t487 = extract<39:32>(v2051)
  t488 = extract<31:24>(v2051)
  t489 = extract<23:16>(v2051)
  t490 = extract<15:8>(v2051)
  t491 = extract<63:56>(v2053)
  t492 = extract<55:48>(v2053)
  t493 = extract<47:40>(v2053)
  t494 = extract<39:32>(v2053)
  t495 = extract<31:24>(v2053)
  t496 = extract<23:16>(v2053)
  t497 = extract<15:8>(v2053)
  t498 = extract<63:56>(v2055)
  t499 = extract<55:48>(v2055)
  t500 = extract<47:40>(v2055)
  t501 = extract<39:32>(v2055)
  t502 = extract<31:24>(v2055)
  t503 = extract<23:16>(v2055)
  t504 = extract<15:8>(v2055)
  t505 = extract<63:56>(v2057)
  t506 = extract<55:48>(v2057)
  t507 = extract<47:40>(v2057)
  t508 = extract<39:32>(v2057)
  t509 = extract<31:24>(v2057)
  t510 = extract<23:16>(v2057)
  t511 = extract<15:8>(v2057)
  t512 = extract<63:56>(v2403)
  t513 = extract<55:48>(v2403)
  t514 = extract<47:40>(v2403)
  t515 = extract<39:32>(v2403)
  t516 = extract<31:24>(v2403)
  t517 = extract<23:16>(v2403)
  t518 = extract<15:8>(v2403)
  t519 = extract<63:56>(v2059)
  t520 = extract<55:48>(v2059)
  t521 = extract<47:40>(v2059)
  t522 = extract<39:32>(v2059)
  t523 = extract<31:24>(v2059)
  t524 = extract<23:16>(v2059)
  t525 = extract<15:8>(v2059)
  t526 = extract<63:56>(v2049)
  t527 = extract<55:48>(v2049)
  t528 = extract<47:40>(v2049)
  t529 = extract<39:32>(v2049)
  t530 = extract<31:24>(v2049)
  t531 = extract<23:16>(v2049)
  t532 = extract<15:8>(v2049)
  t533 = extract<63:56>(v2835)
  t534 = extract<55:48>(v2835)
  t535 = extract<47:40>(v2835)
  t536 = extract<39:32>(v2835)
  t537 = extract<31:24>(v2835)
  t538 = extract<23:16>(v2835)
  t539 = extract<15:8>(v2835)
  t540 = extract<63:56>(v3153)
  t541 = extract<55:48>(v3153)
  t542 = extract<47:40>(v3153)
  t543 = extract<39:32>(v3153)
  t544 = extract<31:24>(v3153)
  t545 = extract<23:16>(v3153)
  t546 = extract<15:8>(v3153)
  t547 = extract<63:56>(v3185)
  t548 = extract<55:48>(v3185)
  t549 = extract<47:40>(v3185)
  t550 = extract<39:32>(v3185)
  t551 = extract<31:24>(v3185)
  t552 = extract<23:16>(v3185)
  t553 = extract<15:8>(v3185)
  t554 = extract<63:56>(v3198)
  t555 = extract<55:48>(v3198)
  t556 = extract<47:40>(v3198)
  t557 = extract<39:32>(v3198)
  t558 = extract<31:24>(v3198)
  t559 = extract<23:16>(v3198)
  t560 = extract<15:8>(v3198)
  t561 = extract<63:56>(v3211)
  t562 = extract<55:48>(v3211)
  t563 = extract<47:40>(v3211)
  t564 = extract<39:32>(v3211)
  t565 = extract<31:24>(v3211)
  t566 = extract<23:16>(v3211)
  t567 = extract<15:8>(v3211)
  t568 = extract<63:56>(v3237)
  t569 = extract<55:48>(v3237)
  t570 = extract<47:40>(v3237)
  t571 = extract<39:32>(v3237)
  t572 = extract<31:24>(v3237)
  t573 = extract<23:16>(v3237)
  t574 = extract<15:8>(v3237)
  t575 = extract<63:56>(v3250)
  t576 = extract<55:48>(v3250)
  t577 = extract<47:40>(v3250)
  t578 = extract<39:32>(v3250)
  t579 = extract<31:24>(v3250)
  t580 = extract<23:16>(v3250)
  t581 = extract<15:8>(v3250)
  t582 = extract<63:56>(v3263)
  t583 = extract<55:48>(v3263)
  t584 = extract<47:40>(v3263)
  t585 = extract<39:32>(v3263)
  t586 = extract<31:24>(v3263)
  t587 = extract<23:16>(v3263)
  t588 = extract<15:8>(v3263)
  t589 = (v3323 - v3312)
  t590 = (extract<31:0>(v3339) + zext<?>(v3348))
  t591 = (extract<31:0>(v3339) + zext<?>(v3608))
  t592 = extract<63:56>(v3630)
  t593 = extract<55:48>(v3630)
  t594 = extract<47:40>(v3630)
  t595 = extract<39:32>(v3630)
  t596 = extract<31:24>(v3630)
  t597 = extract<23:16>(v3630)
  t598 = extract<15:8>(v3630)
  t599 = extract<31:0>(v3652)
  t600 = (v3665 << 0xb)
  t601 = (v3668 ^ extract<31:0>(v3658))
  t602 = (v3684 >> 0x13)
  t603 = (v3676 ^ v3687)
  t604 = (v3703 >> 0x6)
  t605 = (v3706 & 0x1fff)
  t606 = (v3714 ^ v3695)
  t607 = extract<31:0>(v3732)
  t608 = (v3741 & 0x7fff)
  t609 = (v3752 << 0xd)
  t610 = (v3755 ^ extract<31:0>(v3652))
  t611 = (v3744 ^ v3763)
  t612 = (0x7fff & extract<31:0>(v3783))
  t613 = (v3773 ^ v3790)
  t614 = (v3790 ^ v3763)
  t615 = (v3806 ^ v3744)
  t616 = (v3798 << 0x3)
  t617 = (v3822 ^ v3722)
  t618 = (v3814 << 0x3)
  t619 = (v3838 ^ v3722)
  t620 = (v3889 ^ extract<31:0>(v3783))
  t621 = (v3900 >> 0x9)
  t622 = (v3903 ^ extract<31:0>(v3783))
  t623 = extract<31:0>(v3783)
  t624 = (v3922 ^ extract<31:0>(v3652))
  t625 = (v3940 >> 0x17)
  t626 = (v3951 >> 0xa)
  t627 = (v3954 ^ v3943)
  t628 = (v3970 >> 0x12)
  t629 = extract<63:56>(v3652)
  t630 = extract<55:48>(v3652)
  t631 = extract<47:40>(v3652)
  t632 = extract<39:32>(v3652)
  t633 = extract<31:24>(v3652)
  t634 = extract<23:16>(v3652)
  t635 = extract<15:8>(v3652)
  t636 = (v3981 >> 0x5)
  t637 = (v3995 ^ v3973)
  t638 = (v4003 ^ v3962)
  t639 = (v3911 & 0x3ff)
  t640 = (0x3ff & extract<31:0>(v3732))
  t641 = (v4047 >> 0x16)
  t642 = (v4029 ^ v4050)
  t643 = (v4058 ^ v4021)
  t644 = (extract<7:0>(v3732) ^ extract<7:0>(v3892))
  t645 = zext<?>(v4074)
  t646 = (v4075 << 0xa)
  t647 = (v4066 | v4078)
  t648 = (v3830 & 0x1fffff)
  t649 = extract<63:56>(v4150)
  t650 = extract<55:48>(v4150)
  t651 = extract<47:40>(v4150)
  t652 = extract<39:32>(v4150)
  t653 = extract<31:24>(v4150)
  t654 = extract<23:16>(v4150)
  t655 = extract<15:8>(v4150)
  t656 = (extract<7:0>(v3783) ^ extract<7:0>(v3925))
  t657 = zext<?>(v4172)
  t658 = (v4173 << 0x9)
  t659 = (v4011 & 0x1ff)
  t660 = extract<31:0>(v4224)
  t661 = (v4232 << 0x15)
  t662 = (v4241 | v4128)
  t663 = extract<31:24>(v4249)
  t664 = extract<23:16>(v4249)
  t665 = extract<15:8>(v4249)
  t666 = extract<63:56>(v4584)
  t667 = extract<55:48>(v4584)
  t668 = extract<47:40>(v4584)
  t669 = extract<39:32>(v4584)
  t670 = extract<31:24>(v4584)
  t671 = extract<23:16>(v4584)
  t672 = extract<15:8>(v4584)
  t673 = (v4612 - v4619)
  t674 = extract<63:56>(v4431)
  t675 = extract<55:48>(v4431)
  t676 = extract<47:40>(v4431)
  t677 = extract<39:32>(v4431)
  t678 = extract<31:24>(v4431)
  t679 = extract<23:16>(v4431)
  t680 = extract<15:8>(v4431)
  t681 = (v4693 - v4700)
  t682 = (v4763 - v4777)
  t683 = ((v4785 == 1) ? 0x1 : 0x0)
  t684 = extract<31:0>(v4789)
  t685 = (((v4708 == 1) ? 0x1 : 0x0) & ((v4627 == 1) ? 0x1 : 0x0))
  t686 = zext<?>(v4798)
  t687 = extract<31:24>(v4799)
  t688 = extract<23:16>(v4799)
  t689 = extract<15:8>(v4799)
  t690 = (v4799 & extract<31:0>(v4789))
  t691 = extract<63:56>(v4810)
  t692 = extract<55:48>(v4810)
  t693 = extract<47:40>(v4810)
  t694 = extract<39:32>(v4810)
  t695 = extract<31:24>(v4809)
  t696 = extract<23:16>(v4809)
  t697 = extract<15:8>(v4809)
  t698 = extract<63:56>(v4989)
  t699 = extract<55:48>(v4989)
  t700 = extract<47:40>(v4989)
  t701 = extract<39:32>(v4989)
  t702 = extract<31:24>(v4989)
  t703 = extract<23:16>(v4989)
  t704 = extract<15:8>(v4989)
  t705 = ((v4994 == 1) ? 0x1 : 0x0)
  t706 = extract<63:56>(v5073)
  t707 = extract<55:48>(v5073)
  t708 = extract<47:40>(v5073)
  t709 = extract<39:32>(v5073)
  t710 = extract<31:24>(v5073)
  t711 = extract<23:16>(v5073)
  t712 = extract<15:8>(v5073)
  t713 = ((v5078 == 1) ? 0x1 : 0x0)
  t714 = extract<63:56>(v5164)
  t715 = extract<55:48>(v5164)
  t716 = extract<47:40>(v5164)
  t717 = extract<39:32>(v5164)
  t718 = extract<31:24>(v5164)
  t719 = extract<23:16>(v5164)
  t720 = extract<15:8>(v5164)
  t721 = ((v5169 == 1) ? 0x1 : 0x0)
  t722 = ((((v5078 == 1) ? 0x1 : 0x0) & ((v4994 == 1) ? 0x1 : 0x0)) & ((v5169 == 1) ? 0x1 : 0x0))
  t723 = zext<?>(v5382)
  t724 = (v5383 & 0x1)
  t725 = extract<63:56>(v5394)
  t726 = extract<55:48>(v5394)
  t727 = extract<47:40>(v5394)
  t728 = extract<39:32>(v5394)
  t729 = extract<31:24>(v5393)
  t730 = extract<23:16>(v5393)
  t731 = extract<15:8>(v5393)
  t732 = extract<63:56>(v5436)
  t733 = extract<55:48>(v5436)
  t734 = extract<47:40>(v5436)
  t735 = extract<39:32>(v5436)
  t736 = extract<31:24>(v5436)
  t737 = extract<23:16>(v5436)
  t738 = extract<15:8>(v5436)
  t739 = extract<63:56>(v4874)
  t740 = extract<55:48>(v4874)
  t741 = extract<47:40>(v4874)
  t742 = extract<39:32>(v4874)
  t743 = extract<31:24>(v4874)
  t744 = extract<23:16>(v4874)
  t745 = extract<15:8>(v4874)
  t746 = (v5583 - v5590)
  t747 = extract<63:56>(v5923)
  t748 = extract<55:48>(v5923)
  t749 = extract<47:40>(v5923)
  t750 = extract<39:32>(v5923)
  t751 = extract<31:24>(v5923)
  t752 = extract<23:16>(v5923)
  t753 = extract<15:8>(v5923)
  t754 = extract<7:0>(v4249)
  t755 = extract<63:56>(v6332)
  t756 = extract<55:48>(v6332)
  t757 = extract<47:40>(v6332)
  t758 = extract<39:32>(v6332)
  t759 = extract<31:24>(v6332)
  t760 = extract<23:16>(v6332)
  t761 = extract<15:8>(v6332)
  t762 = extract<63:56>(v6630)
  t763 = extract<55:48>(v6630)
  t764 = extract<47:40>(v6630)
  t765 = extract<39:32>(v6630)
  t766 = extract<63:56>(v7043)
  t767 = extract<55:48>(v7043)
  t768 = extract<47:40>(v7043)
  t769 = extract<39:32>(v7043)
  t770 = extract<31:24>(v7043)
  t771 = extract<23:16>(v7043)
  t772 = extract<15:8>(v7043)
  t773 = extract<63:56>(v6652)
  t774 = extract<55:48>(v6652)
  t775 = extract<47:40>(v6652)
  t776 = extract<39:32>(v6652)
  t777 = extract<31:24>(v6652)
  t778 = extract<23:16>(v6652)
  t779 = extract<15:8>(v6652)
  t780 = extract<63:56>(v6746)
  t781 = extract<55:48>(v6746)
  t782 = extract<47:40>(v6746)
  t783 = extract<39:32>(v6746)
  t784 = extract<31:24>(v6746)
  t785 = extract<23:16>(v6746)
  t786 = extract<15:8>(v6746)
  t787 = extract<63:56>(v7005)
  t788 = extract<55:48>(v7005)
  t789 = extract<47:40>(v7005)
  t790 = extract<39:32>(v7005)
  t791 = extract<31:24>(v7005)
  t792 = extract<23:16>(v7005)
  t793 = extract<15:8>(v7005)
  t794 = (0x1 & extract<31:0>(v7089))
  t795 = extract<31:0>(v7171)
  t796 = (v7173 << 0x17)
  t797 = (v7176 ^ extract<31:0>(v7171))
  t798 = (v7184 >> 0x1b)
  t799 = (v7213 ^ v7184)
  t800 = (v7233 << 0xb)
  t801 = (v7260 ^ v7233)
  t802 = (v7268 >> 0x18)
  t803 = extract<63:56>(v7225)
  t804 = extract<55:48>(v7225)
  t805 = extract<47:40>(v7225)
  t806 = extract<39:32>(v7225)
  t807 = extract<31:24>(v7225)
  t808 = extract<23:16>(v7225)
  t809 = extract<15:8>(v7225)
  t810 = (v7268 << 0x1e)
  t811 = (v7295 | v7314)
  t812 = extract<63:56>(v7416)
  t813 = extract<55:48>(v7416)
  t814 = extract<47:40>(v7416)
  t815 = extract<39:32>(v7416)
  t816 = extract<31:24>(v7416)
  t817 = extract<23:16>(v7416)
  t818 = extract<15:8>(v7416)
  t819 = (((v4785 == 1) ? 0x1 : 0x0) & v4806)
  t820 = zext<?>(v7506)
  t821 = extract<63:56>(v7508)
  t822 = extract<55:48>(v7508)
  t823 = extract<47:40>(v7508)
  t824 = extract<39:32>(v7508)
  t825 = extract<31:24>(v7507)
  t826 = extract<23:16>(v7507)
  t827 = extract<15:8>(v7507)
  t828 = extract<31:0>((v7508 + (v7508 * 0x2)))
  t829 = -(v7533)
  t830 = extract<31:0>((0x79 + v7539))
  t831 = extract<31:0>((v7548 + v7525))
  t832 = extract<31:0>(v7553)
  t833 = extract<31:0>((v7562 + v7548))
  t834 = (v7547 + extract<31:0>(v7489))
  t835 = extract<31:0>(v7573)
  t836 = extract<31:0>(v7871)
  t837 = extract<31:0>(v7878)
  t838 = extract<31:0>(v7899)
  t839 = extract<31:0>(v7914)
  t840 = extract<7:0>(v7967)
  t841 = extract<31:24>(v7860)
  t842 = extract<23:16>(v7860)
  t843 = extract<15:8>(v7860)
  t844 = extract<31:0>(v7860)
  t845 = extract<15:8>(v7985)
  t846 = extract<7:0>(v7985)
  t847 = extract<15:0>(v7985)
  t848 = extract<31:0>((v7997 * 0x8))
  t849 = extract<31:0>((v8000 + (v8000 * 0x4)))
  t850 = -(v8002)
  t851 = extract<7:0>(v8217)
  t852 = extract<31:24>(v8207)
  t853 = extract<23:16>(v8207)
  t854 = extract<15:8>(v8207)
  t855 = extract<31:0>(v8207)
  t856 = extract<15:8>(v8235)
  t857 = extract<7:0>(v8235)
  t858 = extract<15:0>(v8235)
  t859 = extract<31:0>((0xffffffffffffffd5 + v8259))
  t860 = extract<31:0>(v8290)
  t861 = extract<31:0>(v8314)
  t862 = extract<31:0>(v8325)
  t863 = extract<31:0>(v8340)
  t864 = extract<7:0>(v8449)
  t865 = extract<31:24>(v8411)
  t866 = extract<23:16>(v8411)
  t867 = extract<15:8>(v8411)
  t868 = extract<31:0>(v8411)
  t869 = extract<15:8>(v8467)
  t870 = extract<7:0>(v8467)
  t871 = extract<15:0>(v8467)
  t872 = extract<63:56>(v8736)
  t873 = extract<55:48>(v8736)
  t874 = extract<47:40>(v8736)
  t875 = extract<39:32>(v8736)
  t876 = extract<31:24>(v8736)
  t877 = extract<23:16>(v8736)
  t878 = extract<15:8>(v8736)
  t879 = extract<63:56>(v8744)
  t880 = extract<55:48>(v8744)
  t881 = extract<47:40>(v8744)
  t882 = extract<39:32>(v8744)
  t883 = extract<31:24>(v8744)
  t884 = extract<23:16>(v8744)
  t885 = extract<63:56>(v8776)
  t886 = extract<55:48>(v8776)
  t887 = extract<47:40>(v8776)
  t888 = extract<39:32>(v8776)
  t889 = extract<31:24>(v8776)
  t890 = extract<23:16>(v8776)
  t891 = extract<63:56>(v8774)
  t892 = extract<55:48>(v8774)
  t893 = extract<47:40>(v8774)
  t894 = extract<39:32>(v8774)
  t895 = extract<31:24>(v8774)
  t896 = extract<23:16>(v8774)
  t897 = extract<63:56>(v8858)
  t898 = extract<55:48>(v8858)
  t899 = extract<47:40>(v8858)
  t900 = extract<39:32>(v8858)
  t901 = extract<31:24>(v8858)
  t902 = extract<23:16>(v8858)
  t903 = extract<15:8>(v8858)
  t904 = extract<63:56>(v8895)
  t905 = extract<55:48>(v8895)
  t906 = extract<47:40>(v8895)
  t907 = extract<39:32>(v8895)
  t908 = extract<31:24>(v8895)
  t909 = extract<23:16>(v8895)
  t910 = extract<15:8>(v8895)
  t911 = extract<63:56>(v8908)
  t912 = extract<55:48>(v8908)
  t913 = extract<47:40>(v8908)
  t914 = extract<39:32>(v8908)
  t915 = extract<31:24>(v8908)
  t916 = extract<23:16>(v8908)
  t917 = extract<15:8>(v8908)
  t918 = (v9113 & v9098)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008b3f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fe5e78: mov rbp, rsp
    rbp = v2800;

    // 0x140fe5e82: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140fe5e91: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x140fe5e99: mov r14, qword ptr [r12 + 0x1a9]
    r14 = v2761;

    // 0x140fe5edb: mov r13, rsi
    r13 = v2895;

    // 0x140fe5ede: mov rsi, rcx
    rsi = v2822;

    // 0x140fe5ee1: sub rsi, r11
    rsi = t1;

    // 0x140fe5eff: mov rdx, r9
    rdx = v2931;

    // 0x140fe5f12: add rax, rsi
    rax = t2;

    // 0x140fe5f15: sub rax, rdi
    rax = t3;

    // 0x140fe5f22: add r8, rax
    r8 = t4;

    // 0x140fe5f25: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140fe5f2f: mov rbx, rcx
    rbx = v2985;

    // 0x140fe5f44: add r8, r10
    r8 = v2977;

    // 0x140fe5f47: imul r8, r13
    r8 = v3024;

    // 0x140fe5f5d: mov r14, rcx
    r14 = v3053;

    // 0x140fe5f67: sub rdx, r11
    rdx = t5;

    // 0x140fe5f6a: mov rax, rdx
    rax = v3059;

    // 0x140fe5f6d: sub rax, rdi
    rax = t6;

    // 0x140fe5f70: sub rax, r8
    rax = t7;

    // 0x140fe5f7d: add r10, rax
    r10 = t8;

    // 0x140fe5f80: add rdi, r11
    rdi = t9;

    // 0x140fe5f8a: add rdi, r8
    rdi = t10;

    // 0x140fe5f91: add rdi, r10
    rdi = v3114;

    // 0x140fe5fab: add rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140fe5fba: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140fe5fc2: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140fe5fcb: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140fe5fd7: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140fe5fe3: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140fe5fef: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140fe5ffe: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140fe600a: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x140fe6019: mov rax, qword ptr [r12 + 0x1a1]
    rax = v2746;

    // 0x140fe6044: imul r10, r8
    r10 = t11;

    // 0x140fe6052: and rax, r10
    rax = t12;

    // 0x140fe6055: lea rdi, [r15 + r10]
    rdi = v3306;

    // 0x140fe6063: and rdi, r8
    rdi = t13;

    // 0x140fe606a: mov rbx, r10
    rbx = v3306;

    // 0x140fe606d: shr rbx, 0x21
    rbx = t14;

    // 0x140fe6074: adc r15d, ebx
    r15 = t15;

    // 0x140fe6077: shl r15, 0x21
    r15 = t16;

    // 0x140fe607b: or r15, rdi
    r15 = t17;

    // 0x140fe6085: sub rax, r15
    rax = t18;

    // 0x140fe608c: imul rax, r13
    rax = v3379;

    // 0x140fe609e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2837;

    // 0x140fe60bc: add r15, rsi
    r15 = t19;

    // 0x140fe60cc: sub r15, rax
    r15 = t20;

    // 0x140fe60d9: add rsi, r15
    rsi = t21;

    // 0x140fe60e1: add rsi, r12
    rsi = v3471;

    // 0x140fe60e4: imul rsi, r13
    rsi = v3483;

    // 0x140fe60e8: sub rdx, rax
    rdx = t22;

    // 0x140fe60eb: sub rdx, rsi
    rdx = t23;

    // 0x140fe60f8: add r9, rdx
    r9 = t24;

    // 0x140fe60fb: add rax, r11
    rax = t25;

    // 0x140fe60fe: add rax, rsi
    rax = t26;

    // 0x140fe610c: add rax, r9
    rax = v3529;

    // 0x140fe6124: mov rax, rdx
    rax = v3562;

    // 0x140fe612a: add r10, rdx
    r10 = v3306;

    // 0x140fe612d: and r10, r8
    r10 = t27;

    // 0x140fe6137: adc edx, ebx
    rdx = t28;

    // 0x140fe6139: shl rdx, 0x21
    rdx = t29;

    // 0x140fe613d: or rdx, r10
    rdx = t30;

    // 0x140fe6140: mov rbx, rdx
    rbx = v3630;

    // 0x140fe6151: imul r8, qword ptr [rbp - 0xa8]
    r8 = t31;

    // 0x140fe6159: mov rax, r8
    rax = v3652;

    // 0x140fe615c: shr rax, 2
    rax = t32;

    // 0x140fe6160: mov esi, r8d
    rsi = t33;

    // 0x140fe6163: shl esi, 0xb
    rsi = t34;

    // 0x140fe6166: xor esi, eax
    rsi = t35;

    // 0x140fe6168: mov eax, r8d
    rax = t36;

    // 0x140fe616b: shr eax, 0x13
    rax = t37;

    // 0x140fe616e: xor esi, eax
    rsi = t38;

    // 0x140fe6170: mov edx, r8d
    rdx = t39;

    // 0x140fe6173: shr edx, 6
    rdx = t40;

    // 0x140fe6176: and edx, 0x1fff
    rdx = t41;

    // 0x140fe617c: xor edx, esi
    rdx = t42;

    // 0x140fe617e: mov r11, r8
    r11 = v3652;

    // 0x140fe6181: shr r11, 0x11
    r11 = t43;

    // 0x140fe618b: mov eax, r11d
    rax = t44;

    // 0x140fe618e: and eax, r15d
    rax = t45;

    // 0x140fe6191: mov r9d, r8d
    r9 = t46;

    // 0x140fe6194: shl r9d, 0xd
    r9 = t47;

    // 0x140fe6198: xor r9d, r8d
    r9 = t48;

    // 0x140fe619b: mov esi, eax
    rsi = t45;

    // 0x140fe619d: xor esi, r9d
    rsi = t49;

    // 0x140fe61a0: mov r10, r8
    r10 = v3652;

    // 0x140fe61a3: shr r10, 4
    r10 = t50;

    // 0x140fe61a7: and r15d, r10d
    r15 = t51;

    // 0x140fe61aa: xor esi, r15d
    rsi = t52;

    // 0x140fe61ad: xor r15d, r9d
    r15 = t53;

    // 0x140fe61b0: xor r15d, eax
    r15 = t54;

    // 0x140fe61b3: shl esi, 3
    rsi = t55;

    // 0x140fe61b6: xor esi, edx
    rsi = t56;

    // 0x140fe61b8: shl r15d, 3
    r15 = t57;

    // 0x140fe61bc: xor r15d, edx
    r15 = t58;

    // 0x140fe61bf: mov r9d, esi
    r9 = t56;

    // 0x140fe61c2: add esi, edi
    rsi = t56;

    // 0x140fe61ca: mov edx, esi
    rdx = t56;

    // 0x140fe61cc: sub esi, r15d
    rsi = t56;

    // 0x140fe61cf: mov r13d, r8d
    r13 = t59;

    // 0x140fe61d2: xor r13d, r10d
    r13 = t60;

    // 0x140fe61d5: mov eax, r8d
    rax = t61;

    // 0x140fe61d8: shr eax, 9
    rax = t62;

    // 0x140fe61db: xor eax, r10d
    rax = t63;

    // 0x140fe61de: mov r15d, r10d
    r15 = t64;

    // 0x140fe61e1: mov r10d, r11d
    r10 = t65;

    // 0x140fe61e4: xor r10d, r8d
    r10 = t66;

    // 0x140fe61e7: xor r15b, r10b
    r15 = t67;

    // 0x140fe61ea: mov r10d, r8d
    r10 = t68;

    // 0x140fe61ed: shr r10d, 0x17
    r10 = t69;

    // 0x140fe61f1: mov r12d, r8d
    r12 = t70;

    // 0x140fe61f4: shr r12d, 0xa
    r12 = t71;

    // 0x140fe61f8: xor r12d, r10d
    r12 = t72;

    // 0x140fe61fb: mov ecx, r8d
    rcx = t73;

    // 0x140fe61fe: shr ecx, 0x12
    rcx = t74;

    // 0x140fe6201: mov r10d, r8d
    r10 = t75;

    // 0x140fe620b: shr r10d, 5
    r10 = t76;

    // 0x140fe620f: xor r10d, ecx
    r10 = t77;

    // 0x140fe6212: xor r10d, r12d
    r10 = t78;

    // 0x140fe621b: and eax, r12d
    rax = t79;

    // 0x140fe621e: and r12d, r11d
    r12 = t80;

    // 0x140fe6221: mov ecx, r11d
    rcx = t81;

    // 0x140fe6224: xor cl, r13b
    rcx = t82;

    // 0x140fe6227: mov r11d, r8d
    r11 = t83;

    // 0x140fe622a: shr r11d, 0x16
    r11 = t84;

    // 0x140fe622e: xor r12d, r11d
    r12 = t85;

    // 0x140fe6231: xor r12d, eax
    r12 = t86;

    // 0x140fe6234: movzx eax, cl
    rax = t87;

    // 0x140fe6237: shl eax, 0xa
    rax = t88;

    // 0x140fe623a: or r12d, eax
    r12 = t89;

    // 0x140fe624a: and r9d, ecx
    r9 = t90;

    // 0x140fe624d: and edx, ecx
    rdx = t91;

    // 0x140fe624f: and esi, ecx
    rsi = t92;

    // 0x140fe6258: mov rcx, r8
    rcx = v4136;

    // 0x140fe625b: sub rcx, rbx
    rcx = t93;

    // 0x140fe625e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2897;

    // 0x140fe6262: imul rcx, rbx
    rcx = v4140;

    // 0x140fe626d: movzx ecx, r15b
    rcx = t94;

    // 0x140fe6271: shl ecx, 9
    rcx = t95;

    // 0x140fe6274: and r10d, 0x1ff
    r10 = t96;

    // 0x140fe6282: add ecx, eax
    rcx = t95;

    // 0x140fe6287: adc cx, r10w
    rcx = t97;

    // 0x140fe628b: sub ecx, r12d
    rcx = t98;

    // 0x140fe628e: shl ecx, 0x15
    rcx = t99;

    // 0x140fe6291: or ecx, esi
    rcx = t100;

    // 0x140fe62a0: mov r9, qword ptr [rbp - 0x30]
    r9 = v3224;

    // 0x140fe62be: mov r13, qword ptr [rbp - 0x38]
    r13 = v2837;

    // 0x140fe62c8: mov r12, qword ptr [rbp - 0x18]
    r12 = v3002;

    // 0x140fe62d0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2865;

    // 0x140fe62d7: or rcx, r14
    rcx = v3055;

    // 0x140fe62dd: sub rax, rdi
    rax = v4328;

    // 0x140fe62e7: add rsi, rdi
    rsi = v4348;

    // 0x140fe62ea: add rsi, rax
    rsi = v4356;

    // 0x140fe6326: imul rcx, qword ptr [rbp - 0x40]
    rcx = t101;

    // 0x140fe6335: mov rax, rcx
    rax = v4423;

    // 0x140fe6338: mov r9, rcx
    r9 = v4423;

    // 0x140fe633b: xor rax, rdx
    rax = t102;

    // 0x140fe633e: imul rax, rdx
    rax = t103;

    // 0x140fe6342: mov rcx, rax
    rcx = v4440;

    // 0x140fe6345: shr rcx, 0x3c
    rcx = t104;

    // 0x140fe6349: mov rsi, rax
    rsi = v4440;

    // 0x140fe634c: shr rsi, 0x20
    rsi = t105;

    // 0x140fe6350: shr rsi, cl
    rsi = t106;

    // 0x140fe6353: xor rsi, rax
    rsi = t107;

    // 0x140fe6356: mov r8, rsi
    r8 = v4469;

    // 0x140fe6363: mov rdi, r9
    rdi = v4431;

    // 0x140fe6366: xor rdi, rsi
    rdi = t108;

    // 0x140fe6369: imul rdi, rsi
    rdi = t109;

    // 0x140fe636d: mov rcx, rdi
    rcx = v4489;

    // 0x140fe6370: shr rcx, 0x3c
    rcx = t110;

    // 0x140fe6374: mov rax, rdi
    rax = v4489;

    // 0x140fe6377: shr rax, 0x20
    rax = t111;

    // 0x140fe637b: shr rax, cl
    rax = t112;

    // 0x140fe637e: imul r8, rdx
    r8 = t113;

    // 0x140fe6382: xor rax, rdi
    rax = t114;

    // 0x140fe6385: imul rax, rsi
    rax = t115;

    // 0x140fe6393: mov rsi, r9
    rsi = v4431;

    // 0x140fe6396: xor rsi, rdx
    rsi = t116;

    // 0x140fe6399: imul rsi, rdx
    rsi = t117;

    // 0x140fe639d: mov rcx, rsi
    rcx = v4544;

    // 0x140fe63a0: shr rcx, 0x3c
    rcx = t118;

    // 0x140fe63a4: mov rdi, rsi
    rdi = v4544;

    // 0x140fe63a7: shr rdi, 0x20
    rdi = t119;

    // 0x140fe63ab: shr rdi, cl
    rdi = t120;

    // 0x140fe63ae: xor rdi, rsi
    rdi = t121;

    // 0x140fe63b1: imul rdi, rdx
    rdi = t122;

    // 0x140fe63b5: xor r8, rax
    r8 = t123;

    // 0x140fe63c9: add rdx, r8
    rdx = t124;

    // 0x140fe63cc: xor rdi, rax
    rdi = t125;

    // 0x140fe63dc: sete sil
    rsi = t126;

    // 0x140fe63ea: mov r8, r9
    r8 = v4431;

    // 0x140fe63f4: xor r9, rdi
    r9 = t127;

    // 0x140fe63f7: imul r9, rdi
    r9 = t128;

    // 0x140fe63fb: mov rcx, r9
    rcx = v4653;

    // 0x140fe63fe: shr rcx, 0x3c
    rcx = t129;

    // 0x140fe6402: mov r14, r9
    r14 = v4653;

    // 0x140fe6405: shr r14, 0x20
    r14 = t130;

    // 0x140fe6409: shr r14, cl
    r14 = t131;

    // 0x140fe640c: xor r14, r9
    r14 = t132;

    // 0x140fe640f: imul r14, rdi
    r14 = t133;

    // 0x140fe6413: xor r14, rax
    r14 = t134;

    // 0x140fe6423: sete dil
    rdi = t135;

    // 0x140fe6431: mov r14, r8
    r14 = v4633;

    // 0x140fe6434: xor r14, r9
    r14 = t136;

    // 0x140fe6437: imul r14, r9
    r14 = t137;

    // 0x140fe643b: mov rcx, r14
    rcx = v4723;

    // 0x140fe643e: shr rcx, 0x3c
    rcx = t138;

    // 0x140fe6442: mov r15, r14
    r15 = v4723;

    // 0x140fe6445: shr r15, 0x20
    r15 = t139;

    // 0x140fe6449: shr r15, cl
    r15 = t140;

    // 0x140fe644c: xor r15, r14
    r15 = t141;

    // 0x140fe644f: imul r15, r9
    r15 = t142;

    // 0x140fe6453: xor r15, rax
    r15 = t143;

    // 0x140fe6456: and dil, sil
    rdi = t144;

    // 0x140fe646b: sete cl
    rcx = t145;

    // 0x140fe6471: movzx eax, dil
    rax = t146;

    // 0x140fe6478: and eax, ecx
    rax = t147;

    // 0x140fe6481: imul rdx, rax
    rdx = t148;

    // 0x140fe6498: sub rcx, rdx
    rcx = t149;

    // 0x140fe649b: imul rcx, rax
    rcx = v4854;

    // 0x140fe649f: add rcx, rdx
    rcx = t150;

    // 0x140fe64a2: mov r15, rcx
    r15 = v4866;

    // 0x140fe64af: mov r11, qword ptr [rbp - 0x28]
    r11 = v3211;

    // 0x140fe64b3: mov rax, r11
    rax = v4878;

    // 0x140fe64b6: xor rax, rsi
    rax = t151;

    // 0x140fe64b9: imul rax, rsi
    rax = t152;

    // 0x140fe64bd: mov rcx, rax
    rcx = v4889;

    // 0x140fe64c0: shr rcx, 0x3c
    rcx = t153;

    // 0x140fe64c4: mov rdx, rax
    rdx = v4889;

    // 0x140fe64c7: shr rdx, 0x20
    rdx = t154;

    // 0x140fe64cb: shr rdx, cl
    rdx = t155;

    // 0x140fe64ce: xor rdx, rax
    rdx = t156;

    // 0x140fe64db: mov r9, r11
    r9 = v4878;

    // 0x140fe64de: xor r9, rdi
    r9 = t157;

    // 0x140fe64e1: imul r9, rdi
    r9 = t158;

    // 0x140fe64e5: mov rcx, r9
    rcx = v4936;

    // 0x140fe64e8: shr rcx, 0x3c
    rcx = t159;

    // 0x140fe64ec: mov rax, r9
    rax = v4936;

    // 0x140fe64ef: shr rax, 0x20
    rax = t160;

    // 0x140fe64f3: shr rax, cl
    rax = t161;

    // 0x140fe64f6: imul rdx, rsi
    rdx = t162;

    // 0x140fe64fa: xor rax, r9
    rax = t163;

    // 0x140fe64fd: imul rax, rdi
    rax = t164;

    // 0x140fe6501: xor rdx, rax
    rdx = t165;

    // 0x140fe650e: xor rcx, rdx
    rcx = t166;

    // 0x140fe6518: sete r8b
    r8 = t167;

    // 0x140fe652a: mov rsi, r11
    rsi = v4878;

    // 0x140fe652d: xor rsi, rdx
    rsi = t168;

    // 0x140fe6530: imul rsi, rdx
    rsi = t169;

    // 0x140fe6534: mov rcx, rsi
    rcx = v5024;

    // 0x140fe6537: shr rcx, 0x3c
    rcx = t170;

    // 0x140fe653b: mov rdi, rsi
    rdi = v5024;

    // 0x140fe653e: shr rdi, 0x20
    rdi = t171;

    // 0x140fe6542: shr rdi, cl
    rdi = t172;

    // 0x140fe6545: xor rdi, rsi
    rdi = t173;

    // 0x140fe6548: imul rdi, rdx
    rdi = t174;

    // 0x140fe654c: xor rdi, rax
    rdi = t175;

    // 0x140fe6559: xor rcx, rdi
    rcx = t176;

    // 0x140fe6563: sete r10b
    r10 = t177;

    // 0x140fe6575: mov rdi, r11
    rdi = v4878;

    // 0x140fe6578: xor rdi, rdx
    rdi = t178;

    // 0x140fe657b: imul rdi, rdx
    rdi = t179;

    // 0x140fe657f: mov rcx, rdi
    rcx = v5108;

    // 0x140fe6582: shr rcx, 0x3c
    rcx = t180;

    // 0x140fe6586: mov rsi, rdi
    rsi = v5108;

    // 0x140fe6589: shr rsi, 0x20
    rsi = t181;

    // 0x140fe658d: shr rsi, cl
    rsi = t182;

    // 0x140fe6590: xor rsi, rdi
    rsi = t183;

    // 0x140fe6593: imul rsi, rdx
    rsi = t184;

    // 0x140fe6597: xor rsi, rax
    rsi = t185;

    // 0x140fe659a: and r10b, r8b
    r10 = t186;

    // 0x140fe65a7: xor rax, rsi
    rax = t187;

    // 0x140fe65b1: sete r14b
    r14 = t188;

    // 0x140fe65c3: mov r11, qword ptr [rbp - 0x20]
    r11 = v3250;

    // 0x140fe65c7: mov rsi, r11
    rsi = v5190;

    // 0x140fe65ca: xor rsi, rax
    rsi = t189;

    // 0x140fe65cd: imul rsi, rax
    rsi = t190;

    // 0x140fe65d1: mov rcx, rsi
    rcx = v5201;

    // 0x140fe65d4: shr rcx, 0x3c
    rcx = t191;

    // 0x140fe65d8: mov rdi, rsi
    rdi = v5201;

    // 0x140fe65db: shr rdi, 0x20
    rdi = t192;

    // 0x140fe65df: shr rdi, cl
    rdi = t193;

    // 0x140fe65e2: xor rdi, rsi
    rdi = t194;

    // 0x140fe65e5: imul rdi, rax
    rdi = t195;

    // 0x140fe65f3: mov r8, r11
    r8 = v5190;

    // 0x140fe65f6: xor r8, rsi
    r8 = t196;

    // 0x140fe65f9: imul r8, rsi
    r8 = t197;

    // 0x140fe65fd: mov rcx, r8
    rcx = v5252;

    // 0x140fe6600: shr rcx, 0x3c
    rcx = t198;

    // 0x140fe6604: mov rdx, r8
    rdx = v5252;

    // 0x140fe6607: shr rdx, 0x20
    rdx = t199;

    // 0x140fe660b: shr rdx, cl
    rdx = t200;

    // 0x140fe660e: xor rdx, r8
    rdx = t201;

    // 0x140fe6611: imul rdx, rsi
    rdx = t202;

    // 0x140fe6615: xor rdi, rdx
    rdi = t203;

    // 0x140fe6622: xor rsi, rdi
    rsi = t204;

    // 0x140fe662f: mov r8, r11
    r8 = v5190;

    // 0x140fe6632: xor r8, rdi
    r8 = t205;

    // 0x140fe6635: imul r8, rdi
    r8 = t206;

    // 0x140fe6639: mov rcx, r8
    rcx = v5319;

    // 0x140fe663c: shr rcx, 0x3c
    rcx = t207;

    // 0x140fe6640: mov r9, r8
    r9 = v5319;

    // 0x140fe6643: shr r9, 0x20
    r9 = t208;

    // 0x140fe6647: shr r9, cl
    r9 = t209;

    // 0x140fe664a: xor r9, r8
    r9 = t210;

    // 0x140fe664d: imul r9, rdi
    r9 = t211;

    // 0x140fe6651: xor r9, rdx
    r9 = t212;

    // 0x140fe665e: xor rcx, r9
    rcx = t213;

    // 0x140fe6661: and r10b, r14b
    r10 = t214;

    // 0x140fe6664: movzx eax, r10b
    rax = t215;

    // 0x140fe6668: or eax, r12d
    rax = t215;

    // 0x140fe666b: and eax, ebx
    rax = t216;

    // 0x140fe667b: sub r10, r15
    r10 = t217;

    // 0x140fe667e: imul r10, rax
    r10 = t218;

    // 0x140fe6682: mov rax, qword ptr [rbp - 0x68]
    rax = v3172;

    // 0x140fe6686: add rax, r15
    rax = t219;

    // 0x140fe6689: add rax, r10
    rax = t220;

    // 0x140fe6690: mov r9, r13
    r9 = v4296;

    // 0x140fe6696: mov r8, qword ptr [rbp - 0x88]
    r8 = v3055;

    // 0x140fe66a0: lea rdi, [r15 + r10]
    rdi = t221;

    // 0x140fe66b5: sub r12, rdi
    r12 = t222;

    // 0x140fe66b8: neg rdi
    rdi = t223;

    // 0x140fe66c7: or rcx, rsi
    rcx = t224;

    // 0x140fe66ca: sete sil
    rsi = t225;

    // 0x140fe66d8: mov rax, r11
    rax = v5190;

    // 0x140fe66db: xor rax, r14
    rax = t226;

    // 0x140fe66de: imul rax, r14
    rax = t227;

    // 0x140fe66e2: mov rcx, rax
    rcx = v5536;

    // 0x140fe66e5: shr rcx, 0x3c
    rcx = t228;

    // 0x140fe66e9: mov r13, rax
    r13 = v5536;

    // 0x140fe66ec: shr r13, 0x20
    r13 = t229;

    // 0x140fe66f0: shr r13, cl
    r13 = t230;

    // 0x140fe66f3: xor r13, rax
    r13 = t231;

    // 0x140fe66f6: imul r13, r14
    r13 = t232;

    // 0x140fe66fa: and sil, r8b
    rsi = t233;

    // 0x140fe66fd: xor r13, rdx
    r13 = t234;

    // 0x140fe6712: sete cl
    rcx = t235;

    // 0x140fe671b: mov rbx, rcx
    rbx = v5606;

    // 0x140fe672f: xor r11, rax
    r11 = t236;

    // 0x140fe6732: imul r11, rax
    r11 = t237;

    // 0x140fe6736: mov rcx, r11
    rcx = v5635;

    // 0x140fe6739: shr rcx, 0x3c
    rcx = t238;

    // 0x140fe673d: mov rsi, r11
    rsi = v5635;

    // 0x140fe6740: shr rsi, 0x20
    rsi = t239;

    // 0x140fe6744: shr rsi, cl
    rsi = t240;

    // 0x140fe6747: xor rsi, r11
    rsi = t241;

    // 0x140fe674a: imul rsi, rax
    rsi = t242;

    // 0x140fe674e: xor rsi, rdx
    rsi = t243;

    // 0x140fe6751: sub rsi, r15
    rsi = t244;

    // 0x140fe6754: sub rsi, r10
    rsi = t245;

    // 0x140fe675e: sub rsi, r12
    rsi = v5690;

    // 0x140fe676b: add r14, rsi
    r14 = t246;

    // 0x140fe6776: mov r15, qword ptr [rbp - 0x10]
    r15 = v5436;

    // 0x140fe677a: add r15, rax
    r15 = v5733;

    // 0x140fe6789: mov r11, r9
    r11 = v5455;

    // 0x140fe6792: sub rdi, rax
    rdi = v5491;

    // 0x140fe679f: mov r9, qword ptr [rbp - 0x58]
    r9 = v3276;

    // 0x140fe67a3: mov r13, r9
    r13 = v5774;

    // 0x140fe67ad: mov rcx, r13
    rcx = v5785;

    // 0x140fe67b4: mov rax, r13
    rax = v5785;

    // 0x140fe67c8: add rsi, rdi
    rsi = t247;

    // 0x140fe67dc: mov rdi, r9
    rdi = v5774;

    // 0x140fe67e6: mov rcx, rdi
    rcx = v5846;

    // 0x140fe67ed: mov r13, rdi
    r13 = v5846;

    // 0x140fe6812: add r15, rsi
    r15 = v5735;

    // 0x140fe682e: mov r11, rdx
    r11 = v5966;

    // 0x140fe6842: mov rdi, r9
    rdi = v5774;

    // 0x140fe684c: mov rcx, rdi
    rcx = v5992;

    // 0x140fe6853: mov r13, rdi
    r13 = v5992;

    // 0x140fe6882: mov rdi, r9
    rdi = v5774;

    // 0x140fe688c: mov rcx, rdi
    rcx = v6062;

    // 0x140fe6893: mov r13, rdi
    r13 = v6062;

    // 0x140fe689d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3630;

    // 0x140fe68a1: mov r12, qword ptr [rbp - 0x48]
    r12 = v4150;

    // 0x140fe68a5: mov r15d, dword ptr [rbp - 8]
    r15 = t100;

    // 0x140fe68ed: mov rcx, r9
    rcx = v6179;

    // 0x140fe68f4: mov r8, r9
    r8 = v6179;

    // 0x140fe68f7: mov r13, r9
    r13 = v6179;

    // 0x140fe690b: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4364;

    // 0x140fe6912: mov r11, qword ptr [rbp - 0xe0]
    r11 = v4402;

    // 0x140fe692b: mov rax, r8
    rax = v6238;

    // 0x140fe692e: sub rax, qword ptr [rbp - 0xd0]
    rax = t248;

    // 0x140fe6935: sub rax, r10
    rax = t249;

    // 0x140fe6938: sub rax, qword ptr [rbp - 0xc8]
    rax = v6266;

    // 0x140fe693f: sub rax, r14
    rax = v6274;

    // 0x140fe6942: sub rax, rsi
    rax = v6282;

    // 0x140fe694f: add rcx, rax
    rcx = t250;

    // 0x140fe6961: add rcx, qword ptr [rbp - 0x10]
    rcx = v5923;

    // 0x140fe6973: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4431;

    // 0x140fe697a: mov rsi, r9
    rsi = v6353;

    // 0x140fe697d: xor rsi, rax
    rsi = t251;

    // 0x140fe6980: imul rsi, rax
    rsi = t252;

    // 0x140fe6984: mov rcx, rsi
    rcx = v6364;

    // 0x140fe6987: shr rcx, 0x3c
    rcx = t253;

    // 0x140fe698b: mov rdx, rsi
    rdx = v6364;

    // 0x140fe698e: shr rdx, 0x20
    rdx = t254;

    // 0x140fe6992: shr rdx, cl
    rdx = t255;

    // 0x140fe6995: xor rdx, rsi
    rdx = t256;

    // 0x140fe69a2: xor r9, rsi
    r9 = t257;

    // 0x140fe69a5: imul r9, rsi
    r9 = t258;

    // 0x140fe69a9: mov rcx, r9
    rcx = v6409;

    // 0x140fe69ac: shr rcx, 0x3c
    rcx = t259;

    // 0x140fe69b0: mov rdi, r9
    rdi = v6409;

    // 0x140fe69b3: shr rdi, 0x20
    rdi = t260;

    // 0x140fe69b7: shr rdi, cl
    rdi = t261;

    // 0x140fe69ba: imul rdx, rax
    rdx = t262;

    // 0x140fe69be: xor rdi, r9
    rdi = t263;

    // 0x140fe69c1: imul rdi, rsi
    rdi = t264;

    // 0x140fe69c5: xor rdi, rdx
    rdi = t265;

    // 0x140fe69d2: xor rax, rdi
    rax = t266;

    // 0x140fe69d5: add rax, qword ptr [rbp - 0xb0]
    rax = t267;

    // 0x140fe69e6: imul rcx, rax
    rcx = t268;

    // 0x140fe69ea: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3185;

    // 0x140fe69ee: sub rcx, rsi
    rcx = t269;

    // 0x140fe69fb: add rax, rcx
    rax = t270;

    // 0x140fe69fe: mov r10, qword ptr [rbp - 0x38]
    r10 = v2837;

    // 0x140fe6a0b: mov r11, qword ptr [rbp - 0x118]
    r11 = v3291;

    // 0x140fe6a12: mov rdx, r11
    rdx = v6522;

    // 0x140fe6a18: imul rax, qword ptr [rbp - 0x98]
    rax = t271;

    // 0x140fe6a2a: sub rdi, rax
    rdi = t272;

    // 0x140fe6a2d: mov rcx, rdi
    rcx = v6539;

    // 0x140fe6a30: sub rcx, rsi
    rcx = t273;

    // 0x140fe6a33: add rcx, rdx
    rcx = v6549;

    // 0x140fe6a36: add rax, rsi
    rax = t274;

    // 0x140fe6a39: imul rcx, qword ptr [rbp - 0x30]
    rcx = v6557;

    // 0x140fe6a3e: sub rdi, rcx
    rdi = t275;

    // 0x140fe6a41: add rax, rcx
    rax = t276;

    // 0x140fe6a4e: add rsi, rax
    rsi = t277;

    // 0x140fe6a51: or r15, qword ptr [rbp - 0x90]
    r15 = v5606;

    // 0x140fe6a58: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5906;

    // 0x140fe6a5c: or rbx, qword ptr [rbp - 0x28]
    rbx = v5499;

    // 0x140fe6a60: mov rax, r15
    rax = v6603;

    // 0x140fe6a63: or rax, rbx
    rax = v6612;

    // 0x140fe6a66: mov r8, qword ptr [rbp - 0x60]
    r8 = v5394;

    // 0x140fe6a6a: or rax, r8
    rax = v6628;

    // 0x140fe6a71: imul rdi, rax
    rdi = t278;

    // 0x140fe6a75: add rsi, rdi
    rsi = t279;

    // 0x140fe6a82: mov rax, r10
    rax = v6503;

    // 0x140fe6a88: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3198;

    // 0x140fe6a8f: sub rcx, r9
    rcx = t280;

    // 0x140fe6a9c: add r10, rcx
    r10 = t281;

    // 0x140fe6a9f: or rbx, qword ptr [rbp - 0xa0]
    rbx = v2865;

    // 0x140fe6ab2: or rdi, r15
    rdi = v6603;

    // 0x140fe6ab5: or r8, rbx
    r8 = v6628;

    // 0x140fe6ab8: or r8, rdi
    r8 = v6718;

    // 0x140fe6ac8: imul r10, r8
    r10 = t282;

    // 0x140fe6acc: add rdi, r10
    rdi = t283;

    // 0x140fe6acf: mov rax, r11
    rax = v6522;

    // 0x140fe6ad2: mov r10, r11
    r10 = v6522;

    // 0x140fe6afc: or r9, r12
    r9 = v6794;

    // 0x140fe6b61: or rax, rcx
    rax = v6969;

    // 0x140fe6b64: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3237;

    // 0x140fe6b6b: sub rcx, rax
    rcx = v6983;

    // 0x140fe6b6e: imul rcx, r8
    rcx = t284;

    // 0x140fe6b72: add rcx, rax
    rcx = v6993;

    // 0x140fe6b75: mov rdx, rcx
    rdx = v6997;

    // 0x140fe6b78: mov r9, qword ptr [rbp - 0xf8]
    r9 = v5164;

    // 0x140fe6b7f: or r9, qword ptr [rbp - 0x108]
    r9 = t285;

    // 0x140fe6b86: mov r8, qword ptr [rbp - 0x18]
    r8 = v3002;

    // 0x140fe6b91: or r9, qword ptr [rbp - 0x100]
    r9 = t286;

    // 0x140fe6b98: mov r12, qword ptr [rbp - 0x128]
    r12 = v2673;

    // 0x140fe6b9f: mov r9, qword ptr [rbp - 0x10]
    r9 = v6332;

    // 0x140fe6bb9: setne cl
    rcx = t287;

    // 0x140fe6bbf: and esi, ecx
    rsi = t288;

    // 0x140fe6bc1: or rsi, rbx
    rsi = v7094;

    // 0x140fe6bc4: or rsi, r15
    rsi = v7101;

    // 0x140fe6bd1: imul rax, rsi
    rax = t289;

    // 0x140fe6bdf: add rcx, rax
    rcx = t290;

    // 0x140fe6c04: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2837;

    // 0x140fe6c10: mov r9, qword ptr [rbp - 0x110]
    r9 = v3652;

    // 0x140fe6c17: mov edx, r9d
    rdx = t291;

    // 0x140fe6c1a: shl edx, cl
    rdx = t292;

    // 0x140fe6c1c: xor edx, r9d
    rdx = t293;

    // 0x140fe6c21: mov r10, rdi
    r10 = v7152;

    // 0x140fe6c2a: mov edi, edx
    rdi = t293;

    // 0x140fe6c2c: shr edi, cl
    rdi = t294;

    // 0x140fe6c2e: imul rsi, qword ptr [rbp - 0x158]
    rsi = t295;

    // 0x140fe6c36: add rsi, rax
    rsi = v7221;

    // 0x140fe6c39: xor edi, edx
    rdi = t296;

    // 0x140fe6c44: mov eax, edi
    rax = t296;

    // 0x140fe6c46: shl eax, cl
    rax = t297;

    // 0x140fe6c48: xor eax, edi
    rax = t298;

    // 0x140fe6c53: mov edx, eax
    rdx = t298;

    // 0x140fe6c55: shr eax, cl
    rax = t299;

    // 0x140fe6c5f: shl edx, 0x1e
    rdx = t300;

    // 0x140fe6c62: or eax, edx
    rax = t301;

    // 0x140fe6c6e: imul rcx, rax
    rcx = t302;

    // 0x140fe6c7c: imul rdx, rax
    rdx = t303;

    // 0x140fe6c80: mov rax, r9
    rax = v7171;

    // 0x140fe6c83: add rax, rdx
    rax = t304;

    // 0x140fe6c86: mov r14, qword ptr [rbp - 0x98]
    r14 = v4810;

    // 0x140fe6c8d: imul rax, r14
    rax = t305;

    // 0x140fe6c91: add rcx, rax
    rcx = t306;

    // 0x140fe6c94: sub rdx, rax
    rdx = t307;

    // 0x140fe6c97: mov rax, qword ptr [rbp - 0x138]
    rax = v3562;

    // 0x140fe6c9e: add rax, rdx
    rax = v7366;

    // 0x140fe6ca1: add rdx, qword ptr [rbp - 0xa8]
    rdx = t308;

    // 0x140fe6ca8: imul rax, qword ptr [rbp - 0x30]
    rax = v7376;

    // 0x140fe6cad: add rcx, rax
    rcx = t309;

    // 0x140fe6cb0: sub rdx, rax
    rdx = t310;

    // 0x140fe6cb3: imul rdx, qword ptr [rbp - 0x40]
    rdx = t311;

    // 0x140fe6cb8: add rdx, rcx
    rdx = t312;

    // 0x140fe6cc3: mov ecx, dword ptr [rbp - 0x6c]
    rcx = t313;

    // 0x140fe6cc6: and cl, byte ptr [rbp - 0x70]
    rcx = t314;

    // 0x140fe6cc9: mov bl, byte ptr [rbp - 2]
    rbx = t315;

    // 0x140fe6ccc: and bl, byte ptr [rbp - 1]
    rbx = t316;

    // 0x140fe6ccf: and bl, byte ptr [rbp - 3]
    rbx = t317;

    // 0x140fe6cd2: or bl, r8b
    rbx = t317;

    // 0x140fe6cdf: add rdx, qword ptr [rbp - 0xb0]
    rdx = t318;

    // 0x140fe6cf3: mov r13, r10
    r13 = v7194;

    // 0x140fe6cf6: add rdx, rax
    rdx = t319;

    // 0x140fe6cf9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2897;

    // 0x140fe6cfd: and sil, bl
    rsi = t320;

    // 0x140fe6d00: movzx eax, cl
    rax = t321;

    // 0x140fe6d11: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3172;

    // 0x140fe6d18: lea ebx, [rax + rax*2]
    rbx = t322;

    // 0x140fe6d1b: mov edi, ebx
    rdi = t322;

    // 0x140fe6d1d: neg edi
    rdi = t323;

    // 0x140fe6d1f: lea r8d, [rdi + 0x79]
    r8 = t324;

    // 0x140fe6d23: lea eax, [r8 + r9]
    rax = t325;

    // 0x140fe6d27: mul sil
    rax = t326;

    // 0x140fe6d2a: mov esi, eax
    rsi = t327;

    // 0x140fe6d39: lea ecx, [r10 + r8]
    rcx = t328;

    // 0x140fe6d3d: sub cl, al
    rcx = t329;

    // 0x140fe6d3f: add r8d, edx
    r8 = t330;

    // 0x140fe6d42: sub r8b, al
    r8 = t331;

    // 0x140fe6d45: sub dil, al
    rdi = t332;

    // 0x140fe6d48: add sil, bl
    rsi = t333;

    // 0x140fe6d59: mov rax, r14
    rax = v7352;

    // 0x140fe6d5c: imul r11, r14
    r11 = t334;

    // 0x140fe6d6a: add rbx, r11
    rbx = t335;

    // 0x140fe6d6d: add r9, rbx
    r9 = t336;

    // 0x140fe6d70: imul r9, qword ptr [rbp - 0x60]
    r9 = t337;

    // 0x140fe6d7c: mov r13, qword ptr [rbp - 0x88]
    r13 = v3055;

    // 0x140fe6d8a: add r10, rbx
    r10 = t338;

    // 0x140fe6d8d: sub r10, r9
    r10 = t339;

    // 0x140fe6d94: mov r13, qword ptr [rbp - 0x20]
    r13 = v5762;

    // 0x140fe6d9f: shr rdx, 8
    rdx = t340;

    // 0x140fe6da3: add rdx, rbx
    rdx = t341;

    // 0x140fe6db5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v5966;

    // 0x140fe6dc2: sub rdx, r9
    rdx = t342;

    // 0x140fe6dc5: sub rdx, r10
    rdx = v7760;

    // 0x140fe6dcc: sub r11, r9
    r11 = t343;

    // 0x140fe6dcf: sub r11, r10
    r11 = v7780;

    // 0x140fe6dd2: sub r11, rdx
    r11 = v7788;

    // 0x140fe6ddf: add r14, r11
    r14 = t344;

    // 0x140fe6dec: imul r11, rax
    r11 = t345;

    // 0x140fe6df0: mov r13, rax
    r13 = v7623;

    // 0x140fe6df3: add r9, r11
    r9 = t346;

    // 0x140fe6df6: add r9, r10
    r9 = v7822;

    // 0x140fe6df9: add r9, rdx
    r9 = v7830;

    // 0x140fe6e06: add rdx, r9
    rdx = t347;

    // 0x140fe6e0d: add rdx, r14
    rdx = v7848;

    // 0x140fe6e10: mov eax, ecx
    rax = t348;

    // 0x140fe6e12: mul byte ptr [rbp - 0x28]
    rax = t349;

    // 0x140fe6e15: mov r9d, eax
    r9 = t350;

    // 0x140fe6e18: sub r8b, al
    r8 = t331;

    // 0x140fe6e1b: sub dil, al
    rdi = t332;

    // 0x140fe6e1e: mov eax, r8d
    rax = t351;

    // 0x140fe6e21: mov r11, qword ptr [rbp - 0x80]
    r11 = v5906;

    // 0x140fe6e25: mul r11b
    rax = t352;

    // 0x140fe6e28: mov r8d, eax
    r8 = t353;

    // 0x140fe6e2b: sub dil, al
    rdi = t332;

    // 0x140fe6e2e: add dil, 0x5f
    rdi = t354;

    // 0x140fe6e32: mov eax, edi
    rax = t355;

    // 0x140fe6e34: mul bl
    rax = t356;

    // 0x140fe6e36: add sil, r9b
    rsi = t333;

    // 0x140fe6e39: add sil, r8b
    rsi = t333;

    // 0x140fe6e3c: add sil, al
    rsi = t333;

    // 0x140fe6e3f: add sil, 0x87
    rsi = t357;

    // 0x140fe6e4b: mov rax, rdx
    rax = v7860;

    // 0x140fe6e4e: shr rax, 0x30
    rax = t358;

    // 0x140fe6e62: shr rdx, 0x20
    rdx = t359;

    // 0x140fe6e6f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7508;

    // 0x140fe6e73: lea eax, [rcx*8]
    rax = t360;

    // 0x140fe6e7a: lea esi, [rax + rax*4]
    rsi = t361;

    // 0x140fe6e7d: mov rax, qword ptr [rbp - 0x38]
    rax = v2837;

    // 0x140fe6e83: add al, sil
    rax = t362;

    // 0x140fe6e86: add al, 0x94
    rax = t363;

    // 0x140fe6e8d: mov edi, esi
    rdi = t361;

    // 0x140fe6e8f: sub sil, al
    rsi = t364;

    // 0x140fe6e92: add sil, 0x8b
    rsi = t365;

    // 0x140fe6e9b: neg edi
    rdi = t366;

    // 0x140fe6e9d: add dil, dl
    rdi = t367;

    // 0x140fe6ea0: add dil, al
    rdi = t367;

    // 0x140fe6ea3: add dil, 0x48
    rdi = t368;

    // 0x140fe6eaf: mov r14, qword ptr [rbp - 0xb8]
    r14 = v2822;

    // 0x140fe6eb6: mov r9, qword ptr [rbp - 0x68]
    r9 = v3172;

    // 0x140fe6ee0: mov r10, r13
    r10 = v7820;

    // 0x140fe6ee3: imul rsi, r13
    rsi = t369;

    // 0x140fe6ee7: add rax, rsi
    rax = t370;

    // 0x140fe6eea: add rax, 0x2b703
    rax = t371;

    // 0x140fe6efa: add r8, rax
    r8 = t372;

    // 0x140fe6f02: sub rsi, r8
    rsi = v8127;

    // 0x140fe6f0f: add rax, rsi
    rax = t373;

    // 0x140fe6f1c: imul rsi, r13
    rsi = t374;

    // 0x140fe6f20: add r8, rsi
    r8 = v8181;

    // 0x140fe6f2d: add rsi, r8
    rsi = t375;

    // 0x140fe6f34: add rsi, rax
    rsi = v8195;

    // 0x140fe6f37: mov rax, rsi
    rax = v8207;

    // 0x140fe6f3a: shr rax, 0x30
    rax = t376;

    // 0x140fe6f4e: shr rsi, 0x20
    rsi = t377;

    // 0x140fe6f65: mov r13, r9
    r13 = v8099;

    // 0x140fe6f6b: add r8, qword ptr [rbp - 0x140]
    r8 = t378;

    // 0x140fe6f83: lea esi, [r8 - 0x2b]
    rsi = t379;

    // 0x140fe6f87: mov eax, ecx
    rax = t321;

    // 0x140fe6f89: mul sil
    rax = t380;

    // 0x140fe6f8c: mov ecx, eax
    rcx = t381;

    // 0x140fe6f92: mov sil, 0xd5
    rsi = t382;

    // 0x140fe6f95: sub sil, al
    rsi = t383;

    // 0x140fe6f98: add dl, sil
    rdx = t384;

    // 0x140fe6f9b: mov eax, edx
    rax = t385;

    // 0x140fe6f9d: mul r11b
    rax = t386;

    // 0x140fe6fa0: mov edx, eax
    rdx = t387;

    // 0x140fe6fa2: sub sil, al
    rsi = t383;

    // 0x140fe6fa5: add sil, r9b
    rsi = t388;

    // 0x140fe6fa8: mov eax, esi
    rax = t389;

    // 0x140fe6faa: mul bl
    rax = t390;

    // 0x140fe6fb9: shr r8, 8
    r8 = t391;

    // 0x140fe6fbd: sub r8, rsi
    r8 = t392;

    // 0x140fe6fc0: imul r8, r10
    r8 = t393;

    // 0x140fe6fc4: add r8, rsi
    r8 = t394;

    // 0x140fe6fcb: sub r9, r8
    r9 = t395;

    // 0x140fe6fd2: add r9, r8
    r9 = v8384;

    // 0x140fe6fd5: add cl, dl
    rcx = t396;

    // 0x140fe6fd7: add cl, al
    rcx = t396;

    // 0x140fe6fd9: add cl, 0x2b
    rcx = t397;

    // 0x140fe6fe4: mov rax, r9
    rax = v8411;

    // 0x140fe6fe7: shr rax, 0x30
    rax = t398;

    // 0x140fe6ffb: shr r9, 0x20
    r9 = t399;

    // 0x140fe701e: imul rax, r10
    rax = t400;

    // 0x140fe702c: imul rdx, r10
    rdx = t401;

    // 0x140fe703a: add rcx, rdx
    rcx = t402;

    // 0x140fe703d: imul rcx, qword ptr [rbp - 0x30]
    rcx = v8504;

    // 0x140fe7042: sub rdx, rcx
    rdx = t403;

    // 0x140fe704f: add rsi, rdx
    rsi = t404;

    // 0x140fe7052: imul rsi, qword ptr [rbp - 0x60]
    rsi = t405;

    // 0x140fe7057: sub rdx, rsi
    rdx = t406;

    // 0x140fe7064: add r8, rdx
    r8 = t407;

    // 0x140fe706c: sub rdx, r8
    rdx = v8538;

    // 0x140fe7079: add r9, rdx
    r9 = t408;

    // 0x140fe7084: sub rdx, r9
    rdx = v8560;

    // 0x140fe7091: add r10, rdx
    r10 = t409;

    // 0x140fe7098: sub rdx, r10
    rdx = v8582;

    // 0x140fe70a5: add r11, rdx
    r11 = t410;

    // 0x140fe70ad: add rax, r14
    rax = t411;

    // 0x140fe70b0: add rax, rcx
    rax = t412;

    // 0x140fe70b3: add rax, rsi
    rax = t413;

    // 0x140fe70b6: add rax, r8
    rax = v8642;

    // 0x140fe70b9: add rax, r9
    rax = v8650;

    // 0x140fe70bc: add rax, r10
    rax = v8658;

    // 0x140fe70bf: add rax, r11
    rax = v8666;

    // 0x140fe70c2: add rax, rdi
    rax = t414;

    // 0x140fe70c5: add rax, qword ptr [rbp - 0x10]
    rax = t415;

    // 0x140fe70d0: pop rbp
    rbp = v2057;

    // 0x140425200: mov rsp, r12
    rsp = v7041;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6652;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6746;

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
    r9 = v7005;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7131;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7225;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7416;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8730;

    // 0x14014ff7b: mov rax, rcx
    rax = v8724;

    // 0x14014ff88: mov r10, rsi
    r10 = v8858;

    // 0x14014ff8b: imul r10, r8
    r10 = t416;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8866;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t417;

    // 0x14014ff96: mov rcx, r10
    rcx = v8866;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t418;

    // 0x14014ff9d: shr rbx, cl
    rbx = t419;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8780;

    // 0x14014ffa3: xor rbx, r10
    rbx = t420;

    // 0x14014ffa6: imul rbx, r8
    rbx = t421;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t422;

    // 0x14014ffad: shl rax, 0x30
    rax = t423;

    // 0x14014ffb1: or rax, r9
    rax = t424;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t425;

    // 0x14014ffc9: neg rcx
    rcx = t426;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t427;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t428;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t429;

    // 0x14014fff8: imul rdx, rbx
    rdx = t430;

    // 0x140150003: sub r9, rdx
    r9 = t431;

    // 0x140150006: mov rdx, rax
    rdx = v8922;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v8985;

    // 0x140097d94: mov rax, rcx
    rax = v8962;

    // 0x140097da1: mov r10, rcx
    r10 = v8962;

    // 0x140097da4: imul r10, rdx
    r10 = t432;

    // 0x140097da8: mov rsi, r10
    rsi = v9043;

    // 0x140097dab: shr rsi, 0x20
    rsi = t433;

    // 0x140097daf: mov rcx, r10
    rcx = v9043;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t434;

    // 0x140097db6: shr rsi, cl
    rsi = t435;

    // 0x140097db9: xor rsi, r10
    rsi = t436;

    // 0x140097dbc: imul rsi, rdx
    rsi = t437;

    // 0x140097dc0: xor rsi, rax
    rsi = t438;

    // 0x140097dcd: imul rax, rsi
    rax = t439;

    // 0x140097ddb: xor rcx, rax
    rcx = t440;

    // 0x140097de8: imul rax, rsi
    rax = t441;

    // 0x140097df6: xor r11, rax
    r11 = t442;

    // 0x140097e03: imul rax, rsi
    rax = t443;

    // 0x140097e11: xor rsi, rax
    rsi = t444;

    // 0x140097e14: mov r10, rcx
    r10 = v9098;

    // 0x140097e1c: mov rax, r10
    rax = v9135;

    // 0x140097e1f: mul r9
    rax = t445;
    rdx = t446;

    // 0x140097e22: div r8
    rax = t447;
    rdx = t448;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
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
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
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
    *(uint8_t*)0x7fff001fee97 = t463;
    *(uint8_t*)0x7fff001fee96 = t464;
    *(uint8_t*)0x7fff001fee95 = t465;
    *(uint8_t*)0x7fff001fee94 = t466;
    *(uint8_t*)0x7fff001fee93 = t467;
    *(uint8_t*)0x7fff001fee92 = t468;
    *(uint8_t*)0x7fff001fee91 = t469;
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
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t477;
    *(uint8_t*)0x7fff001fee26 = t478;
    *(uint8_t*)0x7fff001fee25 = t479;
    *(uint8_t*)0x7fff001fee24 = t480;
    *(uint8_t*)0x7fff001fee23 = t481;
    *(uint8_t*)0x7fff001fee22 = t482;
    *(uint8_t*)0x7fff001fee21 = t483;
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
    *(uint8_t*)0x7fff001fef2f = t484;
    *(uint8_t*)0x7fff001fef2e = t485;
    *(uint8_t*)0x7fff001fef2d = t486;
    *(uint8_t*)0x7fff001fef2c = t487;
    *(uint8_t*)0x7fff001fef2b = t488;
    *(uint8_t*)0x7fff001fef2a = t489;
    *(uint8_t*)0x7fff001fef29 = t490;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t491;
    *(uint8_t*)0x7fff001fef3e = t492;
    *(uint8_t*)0x7fff001fef3d = t493;
    *(uint8_t*)0x7fff001fef3c = t494;
    *(uint8_t*)0x7fff001fef3b = t495;
    *(uint8_t*)0x7fff001fef3a = t496;
    *(uint8_t*)0x7fff001fef39 = t497;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t498;
    *(uint8_t*)0x7fff001fef46 = t499;
    *(uint8_t*)0x7fff001fef45 = t500;
    *(uint8_t*)0x7fff001fef44 = t501;
    *(uint8_t*)0x7fff001fef43 = t502;
    *(uint8_t*)0x7fff001fef42 = t503;
    *(uint8_t*)0x7fff001fef41 = t504;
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
    *(uint8_t*)0x7fff001fef67 = t505;
    *(uint8_t*)0x7fff001fef66 = t506;
    *(uint8_t*)0x7fff001fef65 = t507;
    *(uint8_t*)0x7fff001fef64 = t508;
    *(uint8_t*)0x7fff001fef63 = t509;
    *(uint8_t*)0x7fff001fef62 = t510;
    *(uint8_t*)0x7fff001fef61 = t511;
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
    *(uint8_t*)0x7fff001fef97 = t512;
    *(uint8_t*)0x7fff001fef96 = t513;
    *(uint8_t*)0x7fff001fef95 = t514;
    *(uint8_t*)0x7fff001fef94 = t515;
    *(uint8_t*)0x7fff001fef93 = t516;
    *(uint8_t*)0x7fff001fef92 = t517;
    *(uint8_t*)0x7fff001fef91 = t518;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t519;
    *(uint8_t*)0x7fff001fef9e = t520;
    *(uint8_t*)0x7fff001fef9d = t521;
    *(uint8_t*)0x7fff001fef9c = t522;
    *(uint8_t*)0x7fff001fef9b = t523;
    *(uint8_t*)0x7fff001fef9a = t524;
    *(uint8_t*)0x7fff001fef99 = t525;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t526;
    *(uint8_t*)0x7fff001fefb6 = t527;
    *(uint8_t*)0x7fff001fefb5 = t528;
    *(uint8_t*)0x7fff001fefb4 = t529;
    *(uint8_t*)0x7fff001fefb3 = t530;
    *(uint8_t*)0x7fff001fefb2 = t531;
    *(uint8_t*)0x7fff001fefb1 = t532;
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

    // 0x14039341a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008b401: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008b418: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2733;

    // 0x14008b42a: mov qword ptr [r12 + 0x1a1], rdx
    *(uint64_t*)0x7fff001fefe1 = v2746;

    // 0x14008b43f: mov qword ptr [r12 + 0x1a9], rdx
    *(uint64_t*)0x7fff001fefe9 = v2761;

    // 0x140fe5e77: push rbp
    *(uint8_t*)0x7fff001fee37 = t505;
    *(uint8_t*)0x7fff001fee36 = t506;
    *(uint8_t*)0x7fff001fee35 = t507;
    *(uint8_t*)0x7fff001fee34 = t508;
    *(uint8_t*)0x7fff001fee33 = t509;
    *(uint8_t*)0x7fff001fee32 = t510;
    *(uint8_t*)0x7fff001fee31 = t511;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fe5e8a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v2822;

    // 0x140fe5eba: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3e4dbdf5a739bb95;

    // 0x140fe5ec1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2865;

    // 0x140fe5ed4: cmp r14, rax
    *(bytes<0>*)<sym> = 0x3e4dbdf5a739bb96;

    // 0x140fe5ef1: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0xa2;
    *(uint8_t*)0x7fff001fedfe = 0xea;
    *(uint8_t*)0x7fff001fedfd = 0xe2;
    *(uint8_t*)0x7fff001fedfc = 0x7f;
    *(uint8_t*)0x7fff001fedfb = 0xb2;
    *(uint8_t*)0x7fff001fedfa = 0x77;
    *(uint8_t*)0x7fff001fedf9 = 0x3c;
    *(uint64_t*)0x7fff001fedf8 = v2837;

    // 0x140fe5f32: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2985;

    // 0x140fe5f3c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3002;

    // 0x140fe5f57: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfbcafe88956f0bc2;

    // 0x140fe5f83: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t533;
    *(uint8_t*)0x7fff001fed86 = t534;
    *(uint8_t*)0x7fff001fed85 = t535;
    *(uint8_t*)0x7fff001fed84 = t536;
    *(uint8_t*)0x7fff001fed83 = t537;
    *(uint8_t*)0x7fff001fed82 = t538;
    *(uint8_t*)0x7fff001fed81 = t539;
    *(uint64_t*)0x7fff001fed80 = v2835;

    // 0x140fe5f96: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3134;

    // 0x140fe5fb3: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t540;
    *(uint8_t*)0x7fff001fecde = t541;
    *(uint8_t*)0x7fff001fecdd = t542;
    *(uint8_t*)0x7fff001fecdc = t543;
    *(uint8_t*)0x7fff001fecdb = t544;
    *(uint8_t*)0x7fff001fecda = t545;
    *(uint8_t*)0x7fff001fecd9 = t546;
    *(uint64_t*)0x7fff001fecd8 = v3153;

    // 0x140fe5fbe: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x5c;
    *(uint8_t*)0x7fff001fedce = 0xa;
    *(uint8_t*)0x7fff001fedcd = 0x86;
    *(uint8_t*)0x7fff001fedcc = 0x33;
    *(uint8_t*)0x7fff001fedcb = 0x7e;
    *(uint8_t*)0x7fff001fedca = 0xd5;
    *(uint8_t*)0x7fff001fedc9 = 0x83;
    *(uint64_t*)0x7fff001fedc8 = v3172;

    // 0x140fe5fc7: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t547;
    *(uint8_t*)0x7fff001fedf6 = t548;
    *(uint8_t*)0x7fff001fedf5 = t549;
    *(uint8_t*)0x7fff001fedf4 = t550;
    *(uint8_t*)0x7fff001fedf3 = t551;
    *(uint8_t*)0x7fff001fedf2 = t552;
    *(uint8_t*)0x7fff001fedf1 = t553;
    *(uint64_t*)0x7fff001fedf0 = v3185;

    // 0x140fe5fd0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t554;
    *(uint8_t*)0x7fff001fed16 = t555;
    *(uint8_t*)0x7fff001fed15 = t556;
    *(uint8_t*)0x7fff001fed14 = t557;
    *(uint8_t*)0x7fff001fed13 = t558;
    *(uint8_t*)0x7fff001fed12 = t559;
    *(uint8_t*)0x7fff001fed11 = t560;
    *(uint64_t*)0x7fff001fed10 = v3198;

    // 0x140fe5fdf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t561;
    *(uint8_t*)0x7fff001fee0e = t562;
    *(uint8_t*)0x7fff001fee0d = t563;
    *(uint8_t*)0x7fff001fee0c = t564;
    *(uint8_t*)0x7fff001fee0b = t565;
    *(uint8_t*)0x7fff001fee0a = t566;
    *(uint8_t*)0x7fff001fee09 = t567;
    *(uint64_t*)0x7fff001fee08 = v3211;

    // 0x140fe5feb: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3224;

    // 0x140fe5ff7: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t568;
    *(uint8_t*)0x7fff001fed06 = t569;
    *(uint8_t*)0x7fff001fed05 = t570;
    *(uint8_t*)0x7fff001fed04 = t571;
    *(uint8_t*)0x7fff001fed03 = t572;
    *(uint8_t*)0x7fff001fed02 = t573;
    *(uint8_t*)0x7fff001fed01 = t574;
    *(uint64_t*)0x7fff001fed00 = v3237;

    // 0x140fe6006: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t575;
    *(uint8_t*)0x7fff001fee16 = t576;
    *(uint8_t*)0x7fff001fee15 = t577;
    *(uint8_t*)0x7fff001fee14 = t578;
    *(uint8_t*)0x7fff001fee13 = t579;
    *(uint8_t*)0x7fff001fee12 = t580;
    *(uint8_t*)0x7fff001fee11 = t581;
    *(uint64_t*)0x7fff001fee10 = v3250;

    // 0x140fe6012: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t582;
    *(uint8_t*)0x7fff001fed8e = t583;
    *(uint8_t*)0x7fff001fed8d = t584;
    *(uint8_t*)0x7fff001fed8c = t585;
    *(uint8_t*)0x7fff001fed8b = t586;
    *(uint8_t*)0x7fff001fed8a = t587;
    *(uint8_t*)0x7fff001fed89 = t588;
    *(uint64_t*)0x7fff001fed88 = v3263;

    // 0x140fe6021: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3276;

    // 0x140fe6033: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3291;

    // 0x140fe6071: cmp rdi, rax
    *(bytes<0>*)<sym> = t589;

    // 0x140fe6074: adc r15d, ebx
    *(bytes<0>*)<sym> = t590;

    // 0x140fe6088: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2897;

    // 0x140fe60a8: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x140fe6105: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3055;

    // 0x140fe611d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3562;

    // 0x140fe6134: cmp r10, rax
    *(bytes<0>*)<sym> = v3592;

    // 0x140fe6137: adc edx, ebx
    *(bytes<0>*)<sym> = t591;

    // 0x140fe6143: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t592;
    *(uint8_t*)0x7fff001fede6 = t593;
    *(uint8_t*)0x7fff001fede5 = t594;
    *(uint8_t*)0x7fff001fede4 = t595;
    *(uint8_t*)0x7fff001fede3 = t596;
    *(uint8_t*)0x7fff001fede2 = t597;
    *(uint8_t*)0x7fff001fede1 = t598;
    *(uint64_t*)0x7fff001fede0 = v3630;

    // 0x140fe6160: mov esi, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe6163: shl esi, 0xb
    *(bytes<0>*)<sym> = t600;

    // 0x140fe6166: xor esi, eax
    *(bytes<0>*)<sym> = t601;

    // 0x140fe6168: mov eax, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe616b: shr eax, 0x13
    *(bytes<0>*)<sym> = t602;

    // 0x140fe616e: xor esi, eax
    *(bytes<0>*)<sym> = t603;

    // 0x140fe6170: mov edx, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe6173: shr edx, 6
    *(bytes<0>*)<sym> = t604;

    // 0x140fe6176: and edx, 0x1fff
    *(bytes<0>*)<sym> = t605;

    // 0x140fe617c: xor edx, esi
    *(bytes<0>*)<sym> = t606;

    // 0x140fe618b: mov eax, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x140fe618e: and eax, r15d
    *(bytes<0>*)<sym> = t608;

    // 0x140fe6191: mov r9d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe6194: shl r9d, 0xd
    *(bytes<0>*)<sym> = t609;

    // 0x140fe6198: xor r9d, r8d
    *(bytes<0>*)<sym> = t610;

    // 0x140fe619d: xor esi, r9d
    *(bytes<0>*)<sym> = t611;

    // 0x140fe61a7: and r15d, r10d
    *(bytes<0>*)<sym> = t612;

    // 0x140fe61aa: xor esi, r15d
    *(bytes<0>*)<sym> = t613;

    // 0x140fe61ad: xor r15d, r9d
    *(bytes<0>*)<sym> = t614;

    // 0x140fe61b0: xor r15d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x140fe61b3: shl esi, 3
    *(bytes<0>*)<sym> = t616;

    // 0x140fe61b6: xor esi, edx
    *(bytes<0>*)<sym> = t617;

    // 0x140fe61b8: shl r15d, 3
    *(bytes<0>*)<sym> = t618;

    // 0x140fe61bc: xor r15d, edx
    *(bytes<0>*)<sym> = t619;

    // 0x140fe61cf: mov r13d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe61d2: xor r13d, r10d
    *(bytes<0>*)<sym> = t620;

    // 0x140fe61d5: mov eax, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe61d8: shr eax, 9
    *(bytes<0>*)<sym> = t621;

    // 0x140fe61db: xor eax, r10d
    *(bytes<0>*)<sym> = t622;

    // 0x140fe61de: mov r15d, r10d
    *(bytes<0>*)<sym> = t623;

    // 0x140fe61e1: mov r10d, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x140fe61e4: xor r10d, r8d
    *(bytes<0>*)<sym> = t624;

    // 0x140fe61ea: mov r10d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe61ed: shr r10d, 0x17
    *(bytes<0>*)<sym> = t625;

    // 0x140fe61f1: mov r12d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe61f4: shr r12d, 0xa
    *(bytes<0>*)<sym> = t626;

    // 0x140fe61f8: xor r12d, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x140fe61fb: mov ecx, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe61fe: shr ecx, 0x12
    *(bytes<0>*)<sym> = t628;

    // 0x140fe6201: mov r10d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe6204: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t629;
    *(uint8_t*)0x7fff001fed26 = t630;
    *(uint8_t*)0x7fff001fed25 = t631;
    *(uint8_t*)0x7fff001fed24 = t632;
    *(uint8_t*)0x7fff001fed23 = t633;
    *(uint8_t*)0x7fff001fed22 = t634;
    *(uint8_t*)0x7fff001fed21 = t635;
    *(uint64_t*)0x7fff001fed20 = v3652;

    // 0x140fe620b: shr r10d, 5
    *(bytes<0>*)<sym> = t636;

    // 0x140fe620f: xor r10d, ecx
    *(bytes<0>*)<sym> = t637;

    // 0x140fe6212: xor r10d, r12d
    *(bytes<0>*)<sym> = t638;

    // 0x140fe621b: and eax, r12d
    *(bytes<0>*)<sym> = t639;

    // 0x140fe621e: and r12d, r11d
    *(bytes<0>*)<sym> = t640;

    // 0x140fe6221: mov ecx, r11d
    *(bytes<0>*)<sym> = t607;

    // 0x140fe6227: mov r11d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140fe622a: shr r11d, 0x16
    *(bytes<0>*)<sym> = t641;

    // 0x140fe622e: xor r12d, r11d
    *(bytes<0>*)<sym> = t642;

    // 0x140fe6231: xor r12d, eax
    *(bytes<0>*)<sym> = t643;

    // 0x140fe6234: movzx eax, cl
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x140fe6237: shl eax, 0xa
    *(bytes<0>*)<sym> = t646;

    // 0x140fe623a: or r12d, eax
    *(bytes<0>*)<sym> = t647;

    // 0x140fe624a: and r9d, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x140fe624d: and edx, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x140fe624f: and esi, ecx
    *(bytes<0>*)<sym> = t648;

    // 0x140fe6266: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t649;
    *(uint8_t*)0x7fff001fedee = t650;
    *(uint8_t*)0x7fff001feded = t651;
    *(uint8_t*)0x7fff001fedec = t652;
    *(uint8_t*)0x7fff001fedeb = t653;
    *(uint8_t*)0x7fff001fedea = t654;
    *(uint8_t*)0x7fff001fede9 = t655;
    *(uint64_t*)0x7fff001fede8 = v4150;

    // 0x140fe626d: movzx ecx, r15b
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x140fe6271: shl ecx, 9
    *(bytes<0>*)<sym> = t658;

    // 0x140fe6274: and r10d, 0x1ff
    *(bytes<0>*)<sym> = t659;

    // 0x140fe627b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe6284: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fe628b: sub ecx, r12d
    *(bytes<0>*)<sym> = t660;

    // 0x140fe628e: shl ecx, 0x15
    *(bytes<0>*)<sym> = t661;

    // 0x140fe6291: or ecx, esi
    *(bytes<0>*)<sym> = t662;

    // 0x140fe6293: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = t663;
    *(uint8_t*)0x7fff001fee2a = t664;
    *(uint8_t*)0x7fff001fee29 = t665;
    *(uint32_t*)0x7fff001fee28 = v4249;

    // 0x140fe62ed: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x85;
    *(uint8_t*)0x7fff001fed4e = 0x10;
    *(uint8_t*)0x7fff001fed4d = 0xb6;
    *(uint8_t*)0x7fff001fed4c = 0xa1;
    *(uint8_t*)0x7fff001fed4b = 0xfd;
    *(uint8_t*)0x7fff001fed4a = 0x50;
    *(uint8_t*)0x7fff001fed49 = 0x8a;
    *(uint64_t*)0x7fff001fed48 = v4364;

    // 0x140fe6315: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v4402;

    // 0x140fe63b8: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t666;
    *(uint8_t*)0x7fff001fecf6 = t667;
    *(uint8_t*)0x7fff001fecf5 = t668;
    *(uint8_t*)0x7fff001fecf4 = t669;
    *(uint8_t*)0x7fff001fecf3 = t670;
    *(uint8_t*)0x7fff001fecf2 = t671;
    *(uint8_t*)0x7fff001fecf1 = t672;
    *(uint64_t*)0x7fff001fecf0 = v4584;

    // 0x140fe63d9: cmp rdi, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x140fe63ed: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t674;
    *(uint8_t*)0x7fff001fed5e = t675;
    *(uint8_t*)0x7fff001fed5d = t676;
    *(uint8_t*)0x7fff001fed5c = t677;
    *(uint8_t*)0x7fff001fed5b = t678;
    *(uint8_t*)0x7fff001fed5a = t679;
    *(uint8_t*)0x7fff001fed59 = t680;
    *(uint64_t*)0x7fff001fed58 = v4431;

    // 0x140fe6420: cmp r14, rcx
    *(bytes<0>*)<sym> = t681;

    // 0x140fe6463: cmp r15, rax
    *(bytes<0>*)<sym> = t682;

    // 0x140fe646e: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t683;
    *(uint32_t*)0x7fff001fedc4 = t684;

    // 0x140fe6471: movzx eax, dil
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x140fe6475: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t687;
    *(uint8_t*)0x7fff001fedc2 = t688;
    *(uint8_t*)0x7fff001fedc1 = t689;
    *(uint8_t*)0x7fff001fedc0 = v4798;
    *(uint32_t*)0x7fff001fedc0 = v4799;

    // 0x140fe6478: and eax, ecx
    *(bytes<0>*)<sym> = t690;

    // 0x140fe647a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t691;
    *(uint8_t*)0x7fff001fed9e = t692;
    *(uint8_t*)0x7fff001fed9d = t693;
    *(uint8_t*)0x7fff001fed9c = t694;
    *(uint8_t*)0x7fff001fed9b = t695;
    *(uint8_t*)0x7fff001fed9a = t696;
    *(uint8_t*)0x7fff001fed99 = t697;
    *(uint64_t*)0x7fff001fed98 = v4810;

    // 0x140fe648a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4834;

    // 0x140fe6511: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t698;
    *(uint8_t*)0x7fff001fed2e = t699;
    *(uint8_t*)0x7fff001fed2d = t700;
    *(uint8_t*)0x7fff001fed2c = t701;
    *(uint8_t*)0x7fff001fed2b = t702;
    *(uint8_t*)0x7fff001fed2a = t703;
    *(uint8_t*)0x7fff001fed29 = t704;
    *(uint64_t*)0x7fff001fed28 = v4989;

    // 0x140fe651c: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t705;
    *(uint8_t*)0x7fff001fee2d = t705;

    // 0x140fe655c: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t706;
    *(uint8_t*)0x7fff001fed36 = t707;
    *(uint8_t*)0x7fff001fed35 = t708;
    *(uint8_t*)0x7fff001fed34 = t709;
    *(uint8_t*)0x7fff001fed33 = t710;
    *(uint8_t*)0x7fff001fed32 = t711;
    *(uint8_t*)0x7fff001fed31 = t712;
    *(uint64_t*)0x7fff001fed30 = v5073;

    // 0x140fe6567: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = t713;
    *(uint8_t*)0x7fff001fee2e = t713;

    // 0x140fe65aa: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t714;
    *(uint8_t*)0x7fff001fed3e = t715;
    *(uint8_t*)0x7fff001fed3d = t716;
    *(uint8_t*)0x7fff001fed3c = t717;
    *(uint8_t*)0x7fff001fed3b = t718;
    *(uint8_t*)0x7fff001fed3a = t719;
    *(uint8_t*)0x7fff001fed39 = t720;
    *(uint64_t*)0x7fff001fed38 = v5164;

    // 0x140fe65b5: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t721;
    *(uint8_t*)0x7fff001fee2f = t721;

    // 0x140fe6664: movzx eax, r10b
    *(bytes<0>*)<sym> = t722;
    *(bytes<0>*)<sym> = t723;

    // 0x140fe666b: and eax, ebx
    *(bytes<0>*)<sym> = t724;

    // 0x140fe666d: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t725;
    *(uint8_t*)0x7fff001fedd6 = t726;
    *(uint8_t*)0x7fff001fedd5 = t727;
    *(uint8_t*)0x7fff001fedd4 = t728;
    *(uint8_t*)0x7fff001fedd3 = t729;
    *(uint8_t*)0x7fff001fedd2 = t730;
    *(uint8_t*)0x7fff001fedd1 = t731;
    *(uint64_t*)0x7fff001fedd0 = v5394;

    // 0x140fe668c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t732;
    *(uint8_t*)0x7fff001fee26 = t733;
    *(uint8_t*)0x7fff001fee25 = t734;
    *(uint8_t*)0x7fff001fee24 = t735;
    *(uint8_t*)0x7fff001fee23 = t736;
    *(uint8_t*)0x7fff001fee22 = t737;
    *(uint8_t*)0x7fff001fee21 = t738;
    *(uint64_t*)0x7fff001fee20 = v5436;

    // 0x140fe66a4: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t739;
    *(uint8_t*)0x7fff001fed66 = t740;
    *(uint8_t*)0x7fff001fed65 = t741;
    *(uint8_t*)0x7fff001fed64 = t742;
    *(uint8_t*)0x7fff001fed63 = t743;
    *(uint8_t*)0x7fff001fed62 = t744;
    *(uint8_t*)0x7fff001fed61 = t745;
    *(uint64_t*)0x7fff001fed60 = v4874;

    // 0x140fe66bf: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5499;

    // 0x140fe670a: cmp r13, rax
    *(bytes<0>*)<sym> = t746;

    // 0x140fe671e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5606;

    // 0x140fe6757: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5512;

    // 0x140fe678c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd6fc96c54d1a91fe;

    // 0x140fe6801: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v5762;

    // 0x140fe680a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5906;

    // 0x140fe6815: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t747;
    *(uint8_t*)0x7fff001fee26 = t748;
    *(uint8_t*)0x7fff001fee25 = t749;
    *(uint8_t*)0x7fff001fee24 = t750;
    *(uint8_t*)0x7fff001fee23 = t751;
    *(uint8_t*)0x7fff001fee22 = t752;
    *(uint8_t*)0x7fff001fee21 = t753;
    *(uint64_t*)0x7fff001fee20 = v5923;

    // 0x140fe6828: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x38a1785273f469a5;

    // 0x140fe6831: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5966;

    // 0x140fe6871: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc54e3bd6a7a856ec;

    // 0x140fe68a9: mov dword ptr [r12 + rcx], r15d
    *(uint8_t*)0x7fff001fed73 = t663;
    *(uint8_t*)0x7fff001fed72 = t664;
    *(uint8_t*)0x7fff001fed71 = t665;
    *(uint8_t*)0x7fff001fed70 = t754;
    *(uint32_t*)0x7fff001fed70 = v4249;

    // 0x140fe68d0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xedcf0b6e67b0430d;

    // 0x140fe68d9: mov dword ptr [rbp - 8], edi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x140fe6919: mov qword ptr [rcx + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6214;

    // 0x140fe6927: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x7d;
    *(uint8_t*)0x7fff001fede6 = 0xf8;
    *(uint8_t*)0x7fff001fede5 = 0x6a;
    *(uint8_t*)0x7fff001fede4 = 0x61;
    *(uint8_t*)0x7fff001fede3 = 0x6d;
    *(uint8_t*)0x7fff001fede2 = 0x4f;
    *(uint8_t*)0x7fff001fede1 = 0x8d;
    *(uint64_t*)0x7fff001fede0 = v6238;

    // 0x140fe695d: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6310;

    // 0x140fe6965: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t755;
    *(uint8_t*)0x7fff001fee26 = t756;
    *(uint8_t*)0x7fff001fee25 = t757;
    *(uint8_t*)0x7fff001fee24 = t758;
    *(uint8_t*)0x7fff001fee23 = t759;
    *(uint8_t*)0x7fff001fee22 = t760;
    *(uint8_t*)0x7fff001fee21 = t761;
    *(uint64_t*)0x7fff001fee20 = v6332;

    // 0x140fe6a6d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t762;
    *(uint8_t*)0x7fff001fedf6 = t763;
    *(uint8_t*)0x7fff001fedf5 = t764;
    *(uint8_t*)0x7fff001fedf4 = t765;
    *(uint8_t*)0x7fff001fedf3 = t729;
    *(uint8_t*)0x7fff001fedf2 = t730;
    *(uint8_t*)0x7fff001fedf1 = t731;
    *(uint64_t*)0x7fff001fedf0 = v6630;

    // 0x140fe6b1b: cmp r12d, r13d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x140fe6b31: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x140fe6b3d: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x140fe6b45: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x140fe6ba3: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t766;
    *(uint8_t*)0x7fff001fee46 = t767;
    *(uint8_t*)0x7fff001fee45 = t768;
    *(uint8_t*)0x7fff001fee44 = t769;
    *(uint8_t*)0x7fff001fee43 = t770;
    *(uint8_t*)0x7fff001fee42 = t771;
    *(uint8_t*)0x7fff001fee41 = t772;
    *(uint64_t*)0x7fff001fee40 = v7043;

    // 0x140fe6ba7: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t773;
    *(uint8_t*)0x7fff001fee4e = t774;
    *(uint8_t*)0x7fff001fee4d = t775;
    *(uint8_t*)0x7fff001fee4c = t776;
    *(uint8_t*)0x7fff001fee4b = t777;
    *(uint8_t*)0x7fff001fee4a = t778;
    *(uint8_t*)0x7fff001fee49 = t779;
    *(uint64_t*)0x7fff001fee48 = v6652;

    // 0x140fe6bac: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t780;
    *(uint8_t*)0x7fff001fee76 = t781;
    *(uint8_t*)0x7fff001fee75 = t782;
    *(uint8_t*)0x7fff001fee74 = t783;
    *(uint8_t*)0x7fff001fee73 = t784;
    *(uint8_t*)0x7fff001fee72 = t785;
    *(uint8_t*)0x7fff001fee71 = t786;
    *(uint64_t*)0x7fff001fee70 = v6746;

    // 0x140fe6bb1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t787;
    *(uint8_t*)0x7fff001fef2e = t788;
    *(uint8_t*)0x7fff001fef2d = t789;
    *(uint8_t*)0x7fff001fef2c = t790;
    *(uint8_t*)0x7fff001fef2b = t791;
    *(uint8_t*)0x7fff001fef2a = t792;
    *(uint8_t*)0x7fff001fef29 = t793;
    *(uint64_t*)0x7fff001fef28 = v7005;

    // 0x140fe6bbf: and esi, ecx
    *(bytes<0>*)<sym> = t794;

    // 0x140fe6bea: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7131;

    // 0x140fe6c17: mov edx, r9d
    *(bytes<0>*)<sym> = t795;

    // 0x140fe6c1a: shl edx, cl
    *(bytes<0>*)<sym> = t796;

    // 0x140fe6c1c: xor edx, r9d
    *(bytes<0>*)<sym> = t797;

    // 0x140fe6c2c: shr edi, cl
    *(bytes<0>*)<sym> = t798;

    // 0x140fe6c39: xor edi, edx
    *(bytes<0>*)<sym> = t799;

    // 0x140fe6c46: shl eax, cl
    *(bytes<0>*)<sym> = t800;

    // 0x140fe6c48: xor eax, edi
    *(bytes<0>*)<sym> = t801;

    // 0x140fe6c55: shr eax, cl
    *(bytes<0>*)<sym> = t802;

    // 0x140fe6c57: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t803;
    *(uint8_t*)0x7fff001fef96 = t804;
    *(uint8_t*)0x7fff001fef95 = t805;
    *(uint8_t*)0x7fff001fef94 = t806;
    *(uint8_t*)0x7fff001fef93 = t807;
    *(uint8_t*)0x7fff001fef92 = t808;
    *(uint8_t*)0x7fff001fef91 = t809;
    *(uint64_t*)0x7fff001fef90 = v7225;

    // 0x140fe6c5f: shl edx, 0x1e
    *(bytes<0>*)<sym> = t810;

    // 0x140fe6c62: or eax, edx
    *(bytes<0>*)<sym> = t811;

    // 0x140fe6cbb: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t812;
    *(uint8_t*)0x7fff001fefb6 = t813;
    *(uint8_t*)0x7fff001fefb5 = t814;
    *(uint8_t*)0x7fff001fefb4 = t815;
    *(uint8_t*)0x7fff001fefb3 = t816;
    *(uint8_t*)0x7fff001fefb2 = t817;
    *(uint8_t*)0x7fff001fefb1 = t818;
    *(uint64_t*)0x7fff001fefb0 = v7416;

    // 0x140fe6cc3: mov ecx, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t684;

    // 0x140fe6d00: movzx eax, cl
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x140fe6d03: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t821;
    *(uint8_t*)0x7fff001fee1e = t822;
    *(uint8_t*)0x7fff001fee1d = t823;
    *(uint8_t*)0x7fff001fee1c = t824;
    *(uint8_t*)0x7fff001fee1b = t825;
    *(uint8_t*)0x7fff001fee1a = t826;
    *(uint8_t*)0x7fff001fee19 = t827;
    *(uint64_t*)0x7fff001fee18 = v7508;

    // 0x140fe6d18: lea ebx, [rax + rax*2]
    *(bytes<0>*)<sym> = t828;

    // 0x140fe6d1d: neg edi
    *(bytes<0>*)<sym> = t829;

    // 0x140fe6d1f: lea r8d, [rdi + 0x79]
    *(bytes<0>*)<sym> = t830;

    // 0x140fe6d23: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t831;

    // 0x140fe6d2a: mov esi, eax
    *(bytes<0>*)<sym> = t832;

    // 0x140fe6d39: lea ecx, [r10 + r8]
    *(bytes<0>*)<sym> = t833;

    // 0x140fe6d3f: add r8d, edx
    *(bytes<0>*)<sym> = t834;

    // 0x140fe6d9b: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7698;

    // 0x140fe6e10: mov eax, ecx
    *(bytes<0>*)<sym> = t835;

    // 0x140fe6e15: mov r9d, eax
    *(bytes<0>*)<sym> = t836;

    // 0x140fe6e1e: mov eax, r8d
    *(bytes<0>*)<sym> = t837;

    // 0x140fe6e28: mov r8d, eax
    *(bytes<0>*)<sym> = t838;

    // 0x140fe6e32: mov eax, edi
    *(bytes<0>*)<sym> = t839;

    // 0x140fe6e52: mov byte ptr [r12 + 0x19f], al
    *(uint8_t*)0x7fff001fefdf = t840;
    *(uint8_t*)0x7fff001fefdf = t840;

    // 0x140fe6e5a: mov dword ptr [r12 + 0x199], edx
    *(uint8_t*)0x7fff001fefdc = t841;
    *(uint8_t*)0x7fff001fefdb = t842;
    *(uint8_t*)0x7fff001fefda = t843;
    *(uint32_t*)0x7fff001fefd9 = t844;

    // 0x140fe6e66: mov word ptr [r12 + 0x19d], dx
    *(uint8_t*)0x7fff001fefde = t845;
    *(uint8_t*)0x7fff001fefdd = t846;
    *(uint16_t*)0x7fff001fefdd = t847;

    // 0x140fe6e73: lea eax, [rcx*8]
    *(bytes<0>*)<sym> = t848;

    // 0x140fe6e7a: lea esi, [rax + rax*4]
    *(bytes<0>*)<sym> = t849;

    // 0x140fe6e9b: neg edi
    *(bytes<0>*)<sym> = t850;

    // 0x140fe6f3e: mov byte ptr [r12 + 0x1a7], al
    *(uint8_t*)0x7fff001fefe7 = t851;
    *(uint8_t*)0x7fff001fefe7 = t851;

    // 0x140fe6f46: mov dword ptr [r12 + 0x1a1], esi
    *(uint8_t*)0x7fff001fefe4 = t852;
    *(uint8_t*)0x7fff001fefe3 = t853;
    *(uint8_t*)0x7fff001fefe2 = t854;
    *(uint32_t*)0x7fff001fefe1 = t855;

    // 0x140fe6f52: mov word ptr [r12 + 0x1a5], si
    *(uint8_t*)0x7fff001fefe6 = t856;
    *(uint8_t*)0x7fff001fefe5 = t857;
    *(uint16_t*)0x7fff001fefe5 = t858;

    // 0x140fe6f83: lea esi, [r8 - 0x2b]
    *(bytes<0>*)<sym> = t859;

    // 0x140fe6f8c: mov ecx, eax
    *(bytes<0>*)<sym> = t860;

    // 0x140fe6f9b: mov eax, edx
    *(bytes<0>*)<sym> = t861;

    // 0x140fe6fa0: mov edx, eax
    *(bytes<0>*)<sym> = t862;

    // 0x140fe6fa8: mov eax, esi
    *(bytes<0>*)<sym> = t863;

    // 0x140fe6feb: mov byte ptr [r12 + 0x1af], al
    *(uint8_t*)0x7fff001fefef = t864;
    *(uint8_t*)0x7fff001fefef = t864;

    // 0x140fe6ff3: mov dword ptr [r12 + 0x1a9], r9d
    *(uint8_t*)0x7fff001fefec = t865;
    *(uint8_t*)0x7fff001fefeb = t866;
    *(uint8_t*)0x7fff001fefea = t867;
    *(uint32_t*)0x7fff001fefe9 = t868;

    // 0x140fe6fff: mov word ptr [r12 + 0x1ad], r9w
    *(uint8_t*)0x7fff001fefee = t869;
    *(uint8_t*)0x7fff001fefed = t870;
    *(uint16_t*)0x7fff001fefed = t871;

    // 0x140425203: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x140425208;

    // 0x140425210: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x140425214;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t872;
    *(uint8_t*)0x7fff001feff6 = t873;
    *(uint8_t*)0x7fff001feff5 = t874;
    *(uint8_t*)0x7fff001feff4 = t875;
    *(uint8_t*)0x7fff001feff3 = t876;
    *(uint8_t*)0x7fff001feff2 = t877;
    *(uint8_t*)0x7fff001feff1 = t878;
    *(uint64_t*)0x7fff001feff0 = v8736;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t879;
    *(uint8_t*)0x7fff001fefee = t880;
    *(uint8_t*)0x7fff001fefed = t881;
    *(uint8_t*)0x7fff001fefec = t882;
    *(uint8_t*)0x7fff001fefeb = t883;
    *(uint8_t*)0x7fff001fefea = t884;
    *(uint64_t*)0x7fff001fefe8 = v8744;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t885;
    *(uint8_t*)0x7fff001fefe6 = t886;
    *(uint8_t*)0x7fff001fefe5 = t887;
    *(uint8_t*)0x7fff001fefe4 = t888;
    *(uint8_t*)0x7fff001fefe3 = t889;
    *(uint8_t*)0x7fff001fefe2 = t890;
    *(uint64_t*)0x7fff001fefe0 = v8776;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t891;
    *(uint8_t*)0x7fff001fefde = t892;
    *(uint8_t*)0x7fff001fefdd = t893;
    *(uint8_t*)0x7fff001fefdc = t894;
    *(uint8_t*)0x7fff001fefdb = t895;
    *(uint8_t*)0x7fff001fefda = t896;
    *(uint64_t*)0x7fff001fefd8 = v8774;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t897;
    *(uint8_t*)0x7fff001fefa6 = t898;
    *(uint8_t*)0x7fff001fefa5 = t899;
    *(uint8_t*)0x7fff001fefa4 = t900;
    *(uint8_t*)0x7fff001fefa3 = t901;
    *(uint8_t*)0x7fff001fefa2 = t902;
    *(uint8_t*)0x7fff001fefa1 = t903;
    *(uint64_t*)0x7fff001fefa0 = v8858;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t904;
    *(uint8_t*)0x7fff001fef9e = t905;
    *(uint8_t*)0x7fff001fef9d = t906;
    *(uint8_t*)0x7fff001fef9c = t907;
    *(uint8_t*)0x7fff001fef9b = t908;
    *(uint8_t*)0x7fff001fef9a = t909;
    *(uint8_t*)0x7fff001fef99 = t910;
    *(uint64_t*)0x7fff001fef98 = v8895;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t911;
    *(uint8_t*)0x7fff001fef96 = t912;
    *(uint8_t*)0x7fff001fef95 = t913;
    *(uint8_t*)0x7fff001fef94 = t914;
    *(uint8_t*)0x7fff001fef93 = t915;
    *(uint8_t*)0x7fff001fef92 = t916;
    *(uint8_t*)0x7fff001fef91 = t917;
    *(uint64_t*)0x7fff001fef90 = v8908;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t918;
```
