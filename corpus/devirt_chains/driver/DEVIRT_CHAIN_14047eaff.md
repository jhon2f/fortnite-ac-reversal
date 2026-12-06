# Devirtualized pseudocode — chain driver_14047eaff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047eaff` |
| seed | `0xbecd84f01e4bd3c0` |
| insns_emulated | `3686` |
| expected_insns | `1004` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1478` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 942 |
| raw mem_writes | 6422 |
| stmts after lifting | 2208 |
| constant-only writes before fold | 999 |
| constant-only writes after fold  | 999 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 450 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff078
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x147a
```

## CSE common sub-expressions

```
    t1 = (v2990 - v2889)
    t2 = (v3544 ^ v3542)
    t3 = (v3546 * v3542)
    t4 = (v3557 >> 0x3c)
    t5 = (v3583 >> 0x32)
    t6 = zext<?>(v3594)
    t7 = (v3587 >> (zext<64>(extract<7:0>(v3559)) & 0x3f))
    t8 = (v3597 ^ v3553)
    t9 = (v3640 * v3542)
   t10 = (v3653 ^ v3651)
   t11 = (v3655 * v3651)
   t12 = (v3666 >> 0x3c)
   t13 = (v3675 >> 0x32)
   t14 = zext<?>(v3686)
   t15 = (v3679 >> (zext<64>(extract<7:0>(v3668)) & 0x3f))
   t16 = (v3689 ^ v3662)
   t17 = (v3696 * v3651)
   t18 = (v3703 ^ v3647)
   t19 = (v3714 + v3707)
   t20 = (v3726 ^ v3724)
   t21 = (v3730 * v3724)
   t22 = (v3741 >> 0x3c)
   t23 = (v3750 >> 0x32)
   t24 = zext<?>(v3761)
   t25 = (v3754 >> (zext<64>(extract<7:0>(v3743)) & 0x3f))
   t26 = (v3764 ^ v3737)
   t27 = (v3771 * v3724)
   t28 = (v3778 ^ v3647)
   t29 = (v3789 ^ v3782)
   t30 = (v3800 ^ v3798)
   t31 = (v3815 * v3798)
   t32 = (v3826 >> 0x3c)
   t33 = (v3835 >> 0x32)
   t34 = zext<?>(v3846)
   t35 = (v3839 >> (zext<64>(extract<7:0>(v3828)) & 0x3f))
   t36 = (v3849 ^ v3822)
   t37 = (v3856 * v3798)
   t38 = (v3863 ^ v3647)
   t39 = (v3874 ^ v3867)
   t40 = (v3876 | v3791)
   t41 = concat(0x0, ((v3910 == 1) ? 0x1 : 0x0))
   t42 = (v3916 ^ v3914)
   t43 = (v3918 * v3914)
   t44 = (v3929 >> 0x3c)
   t45 = (v3938 >> 0x32)
   t46 = zext<?>(v3949)
   t47 = (v3942 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
   t48 = (v3952 ^ v3925)
   t49 = (v3959 * v3914)
   t50 = (v3966 ^ v3647)
   t51 = concat(0x0, ((v3992 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3996)
   t53 = (v3997 * v3716)
   t54 = (v4045 ^ v4041)
   t55 = (v4047 * v4041)
   t56 = (v4058 >> 0x3c)
   t57 = (v4084 >> 0x30)
   t58 = zext<?>(v4095)
   t59 = (v4088 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t60 = (v4098 ^ v4054)
   t61 = (v4105 * v4041)
   t62 = (v4118 ^ v4116)
   t63 = (v4122 * v4116)
   t64 = (v4133 >> 0x3c)
   t65 = (v4142 >> 0x30)
   t66 = zext<?>(v4153)
   t67 = (v4146 >> (zext<64>(extract<7:0>(v4135)) & 0x3f))
   t68 = (v4156 ^ v4129)
   t69 = (v4163 * v4116)
   t70 = (v4170 ^ v4112)
   t71 = (v4181 ^ v4174)
   t72 = (v4205 ^ v4203)
   t73 = (v4207 * v4203)
   t74 = (v4218 >> 0x3c)
   t75 = (v4227 >> 0x30)
   t76 = zext<?>(v4238)
   t77 = (v4231 >> (zext<64>(extract<7:0>(v4220)) & 0x3f))
   t78 = (v4241 ^ v4214)
   t79 = (v4248 * v4203)
   t80 = (v4255 ^ v4112)
   t81 = (v4266 ^ v4259)
   t82 = (v4323 - v4004)
   t83 = (v4325 + 0xb73b)
   t84 = (v4345 | v4275)
   t85 = concat(extract<63:8>(v4214), ((v4352 == 1) ? 0x1 : 0x0))
   t86 = (v4358 ^ v4356)
   t87 = (v4360 * v4356)
   t88 = (v4371 >> 0x3c)
   t89 = (v4380 >> 0x30)
   t90 = zext<?>(v4391)
   t91 = (v4384 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t92 = (v4394 ^ v4367)
   t93 = (v4401 * v4356)
   t94 = concat(0x0, (0x1 & ((v4352 == 1) ? 0x1 : 0x0)))
   t95 = (v4408 ^ v4112)
   t96 = (v4426 ^ v4419)
   t97 = concat(0x0, ((v4433 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4451)
   t99 = zext<?>(v4454)
  t100 = (v4477 ^ v4475)
  t101 = (v4479 * v4475)
  t102 = (v4490 >> 0x3c)
  t103 = (v4499 >> 0x30)
  t104 = zext<?>(v4510)
  t105 = (v4503 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
  t106 = (v4513 ^ v4486)
  t107 = (v4520 * v4475)
  t108 = (v4527 ^ v4112)
  t109 = (v4549 + v4004)
  t110 = (v4004 + v4341)
  t111 = (v4578 - v4570)
  t112 = (v4590 ^ v4588)
  t113 = (v4592 * v4588)
  t114 = (v4603 >> 0x3c)
  t115 = (v4640 >> 0x1a)
  t116 = zext<?>(v4651)
  t117 = (v4644 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
  t118 = (v4661 + v4580)
  t119 = (v4654 ^ v4599)
  t120 = (v4671 * v4588)
  t121 = (v4684 ^ v4682)
  t122 = (v4686 * v4682)
  t123 = (v4697 >> 0x3c)
  t124 = (v4706 >> 0x1a)
  t125 = zext<?>(v4717)
  t126 = (v4710 >> (zext<64>(extract<7:0>(v4699)) & 0x3f))
  t127 = (v4720 ^ v4693)
  t128 = (v4727 * v4682)
  t129 = (v4734 ^ v4678)
  t130 = (v4745 ^ v4738)
  t131 = (v4769 ^ v4767)
  t132 = (v4771 * v4767)
  t133 = (v4782 >> 0x3c)
  t134 = (v4791 >> 0x1a)
  t135 = zext<?>(v4802)
  t136 = (v4795 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
  t137 = (v4805 ^ v4778)
  t138 = (v4812 * v4767)
  t139 = (v4819 ^ v4678)
  t140 = (v4830 ^ v4823)
  t141 = (v4663 * v4462)
  t142 = (v4570 + v4852)
  t143 = (v4886 - v4878)
  t144 = (v4915 | v4839)
  t145 = concat(extract<63:8>(v4778), ((v4922 == 1) ? 0x1 : 0x0))
  t146 = concat(extract<63:8>(v4778), (((v4922 == 1) ? 0x1 : 0x0) & 0x1))
  t147 = (v4935 ^ v4933)
  t148 = (v4937 * v4933)
  t149 = (v4948 >> 0x3c)
  t150 = (v4957 >> 0x1a)
  t151 = zext<?>(v4968)
  t152 = (v4961 >> (zext<64>(extract<7:0>(v4950)) & 0x3f))
  t153 = (v4971 ^ v4944)
  t154 = (v4978 * v4933)
  t155 = (v4985 ^ v4678)
  t156 = (v4996 ^ v4989)
  t157 = concat(0x0, ((v5003 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v5021)
  t159 = zext<?>(v5024)
  t160 = (v5047 ^ v5045)
  t161 = (v5049 * v5045)
  t162 = (v5060 >> 0x3c)
  t163 = (v5069 >> 0x1a)
  t164 = zext<?>(v5080)
  t165 = (v5073 >> (zext<64>(extract<7:0>(v5062)) & 0x3f))
  t166 = (v5083 ^ v5056)
  t167 = (v5090 * v5045)
  t168 = (v5097 ^ v4678)
  t169 = (v5101 - v4878)
  t170 = (v5108 - v4913)
  t171 = (v5135 + v5127)
  t172 = (v5149 ^ v5145)
  t173 = (v5151 * v5145)
  t174 = (v5162 >> 0x3c)
  t175 = (v5190 >> 0x20)
  t176 = zext<?>(v5201)
  t177 = (v5194 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
  t178 = (v5137 * v5032)
  t179 = (v4913 + v5211)
  t180 = (v5215 + v4878)
  t181 = (v5236 - v5228)
  t182 = (v5248 ^ v5246)
  t183 = (v5250 * v5246)
  t184 = (v5261 >> 0x3c)
  t185 = (v5270 >> 0x20)
  t186 = zext<?>(v5281)
  t187 = (v5274 >> (zext<64>(extract<7:0>(v5263)) & 0x3f))
  t188 = (v5204 ^ v5158)
  t189 = (v5291 * v5298)
  t190 = (v5284 ^ v5257)
  t191 = (v5304 * v5246)
  t192 = (v5311 ^ v5300)
  t193 = (v5326 ^ v5322)
  t194 = (v5328 * v5322)
  t195 = (v5339 >> 0x3c)
  t196 = (v5348 >> 0x20)
  t197 = zext<?>(v5359)
  t198 = (v5352 >> (zext<64>(extract<7:0>(v5341)) & 0x3f))
  t199 = (v5369 ^ v5315)
  t200 = (v5362 ^ v5335)
  t201 = (v5378 * v5322)
  t202 = (v5385 ^ v5300)
  t203 = (v5396 ^ v5389)
  t204 = (v5398 | v5371)
  t205 = concat(extract<63:8>(v5389), ((v5438 == 1) ? 0x1 : 0x0))
  t206 = (v5444 ^ v5442)
  t207 = (v5448 * v5442)
  t208 = (v5459 >> 0x3c)
  t209 = (v5468 >> 0x20)
  t210 = zext<?>(v5479)
  t211 = (v5472 >> (zext<64>(extract<7:0>(v5461)) & 0x3f))
  t212 = concat(extract<63:8>(v5389), (((v5438 == 1) ? 0x1 : 0x0) & 0x1))
  t213 = (v5482 ^ v5455)
  t214 = (v5496 * v5442)
  t215 = (v5503 ^ v5300)
  t216 = concat(0x0, ((v5529 == 1) ? 0x1 : 0x0))
  t217 = (v5446 ^ v5535)
  t218 = (v5537 * v5535)
  t219 = (v5548 >> 0x3c)
  t220 = (v5557 >> 0x20)
  t221 = zext<?>(v5568)
  t222 = (v5561 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
  t223 = zext<?>(v5579)
  t224 = zext<?>(v5582)
  t225 = (v5571 ^ v5544)
  t226 = (v5601 * v5535)
  t227 = (v5608 ^ v5300)
  t228 = (v5612 - v4878)
  t229 = (v5619 - v4913)
  t230 = (v5627 - v5211)
  t231 = (v5635 - v5429)
  t232 = (v5651 + v5643)
  t233 = (v4341 + v4551)
  t234 = (v5661 + v4852)
  t235 = (v5669 + v5215)
  t236 = (v5677 + v5429)
  t237 = (v5693 + v5685)
  t238 = (v5653 * v5583)
  t239 = (v5695 + v5703)
  t240 = (v5726 | v4896)
  t241 = zext<?>(v5750)
  t242 = zext<?>(v5753)
  t243 = zext<?>(v5763)
  t244 = zext<?>(v5766)
  t245 = zext<?>(v5774)
  t246 = zext<?>(v5783)
  t247 = zext<?>(v5792)
  t248 = zext<?>(v5800)
  t249 = zext<?>(v5809)
  t250 = zext<?>(v5812)
  t251 = zext<?>(v5821)
  t252 = (v5829 >> 0x15)
  t253 = zext<?>(v5838)
  t254 = zext<?>(v5841)
  t255 = (v5849 >> 0x14)
  t256 = zext<?>(v5858)
  t257 = concat(0x0, (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v5891)
  t259 = zext<?>(v5902)
  t260 = zext<?>(v5911)
  t261 = (v5912 << 0x15)
  t262 = (v5822 | v5922)
  t263 = zext<?>(v5936)
  t264 = (v5944 >> 0x2a)
  t265 = zext<?>(v5953)
  t266 = zext<?>(v5956)
  t267 = (v5964 >> 0x29)
  t268 = zext<?>(v5973)
  t269 = zext<?>(v5981)
  t270 = zext<?>(v5989)
  t271 = zext<?>(v5997)
  t272 = concat(0x0, ((v6018 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v6022)
  t274 = zext<?>(v6025)
  t275 = concat(0x0, (((~(v6042) & ~(v6046)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v6050)
  t277 = zext<?>(v6066)
  t278 = zext<?>(v6077)
  t279 = zext<?>(v6086)
  t280 = (v6087 << 0x2a)
  t281 = (v5929 & v6104)
  t282 = (v6106 | v6097)
  t283 = zext<?>(v6120)
  t284 = (v5748 >> 0x3f)
  t285 = zext<?>(v6135)
  t286 = concat(extract<63:8>(v6097), (((~(v6145) & ~(v6149)) == 1) ? 0x1 : 0x0))
  t287 = concat(extract<63:8>(v6097), ((((~(v6145) & ~(v6149)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6128)))
  t288 = concat(extract<63:8>(v6121), (((~(v6162) & ~(v6166)) == 1) ? 0x1 : 0x0))
  t289 = concat(0x0, (((v6018 == 1) ? 0x1 : 0x0) & (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)))
  t290 = concat(0x0, ((((~(v6042) & ~(v6046)) == 1) ? 0x1 : 0x0) | (((v6018 == 1) ? 0x1 : 0x0) & (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0))))
  t291 = zext<?>(v6184)
  t292 = zext<?>(v6192)
  t293 = concat(0x0, ((v6206 == 1) ? 0x1 : 0x0))
  t294 = concat(0x0, (((v6206 == 1) ? 0x1 : 0x0) & ((((~(v6042) & ~(v6046)) == 1) ? 0x1 : 0x0) | (((v6018 == 1) ? 0x1 : 0x0) & (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)))))
  t295 = concat(0x0, ((((v6206 == 1) ? 0x1 : 0x0) & ((((~(v6042) & ~(v6046)) == 1) ? 0x1 : 0x0) | (((v6018 == 1) ? 0x1 : 0x0) & (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)))) | (((~(v6162) & ~(v6166)) == 1) ? 0x1 : 0x0)))
  t296 = concat(0x0, (((((v6206 == 1) ? 0x1 : 0x0) & ((((~(v6042) & ~(v6046)) == 1) ? 0x1 : 0x0) | (((v6018 == 1) ? 0x1 : 0x0) & (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)))) | (((~(v6162) & ~(v6166)) == 1) ? 0x1 : 0x0)) ^ ((((~(v6145) & ~(v6149)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6128))))
  t297 = zext<?>(v6232)
  t298 = (v6233 << 0x3f)
  t299 = ((extract<0:0>((v6113 >> 0x3f)) == 0) ? v6113 : (v6113 & (v6113 - 0x8000000000000000)))
  t300 = (v6243 - v6245)
  t301 = (v6247 + v6235)
  t302 = (v6255 * v5728)
  t303 = (v6267 - v6245)
  t304 = (v6263 + v6245)
  t305 = (v6269 - v6263)
  t306 = (v6287 | v5416)
  t307 = (v6279 * v6289)
  t308 = (v6307 + v6277)
  t309 = (v7052 - v7054)
  t310 = (v7064 * v7072)
  t311 = -(v7054)
  t312 = (v7082 - v7074)
  t313 = (v7090 * v7098)
  t314 = (v7100 + v7074)
  t315 = (v7104 + v7054)
  t316 = (v7137 - v7129)
  t317 = (v7147 + v7139)
  t318 = (v7157 | v4747)
  t319 = (v7159 | v4832)
  t320 = concat(0x0, ((v7184 == 0) ? 0x1 : 0x0))
  t321 = concat(0x0, (((v7184 == 0) ? 0x1 : 0x0) & 0xd4))
  t322 = zext<?>(v7203)
  t323 = (v7204 | v7098)
  t324 = (v7208 * v7149)
  t325 = -(v7231)
  t326 = (v7233 * v7098)
  t327 = (v7241 + v7231)
  t328 = (v7257 * v7206)
  t329 = (v7281 | v4268)
  t330 = (v7215 + v7221)
  t331 = (v7300 * v7302)
  t332 = (v7283 | v4183)
  t333 = concat(extract<63:8>(v7112), ((v7322 == 0) ? 0x1 : 0x0))
  t334 = concat(extract<63:8>(v7112), (((v7322 == 0) ? 0x1 : 0x0) & 0xd4))
  t335 = zext<?>(v7413)
  t336 = (v7414 | v7072)
  t337 = (v7416 * v7302)
  t338 = (v7429 * v7423)
  t339 = (v7431 + v7304)
  t340 = (v7302 * v7427)
  t341 = (v7423 * v7298)
  t342 = (v7453 + v7447)
  t343 = (v7461 * v7269)
  t344 = (v7469 + v7435)
  t345 = (v7221 - v7492)
  t346 = (v7494 * v7072)
  t347 = -(v7492)
  t348 = (v7492 + v7502)
  t349 = (v7506 - v7502)
  t350 = (v7522 * v7269)
  t351 = (v7530 + v7514)
  t352 = (v7600 + v4531)
  t353 = (v7608 * v7634)
  t354 = (v7626 + v7636)
  t355 = (v7663 + v4551)
  t356 = (v7634 | v7582)
  t357 = (v7697 * v7690)
  t358 = (v7690 * v7703)
  t359 = (v7709 + v7705)
  t360 = (v7705 - v7719)
  t361 = (v7723 + v7731)
  t362 = (v7733 * v5025)
  t363 = (v7723 - v7735)
  t364 = (v7747 + v7739)
  t365 = (v7739 - v7757)
  t366 = (v7761 + v7731)
  t367 = (v7769 * v5583)
  t368 = (v7699 + v7661)
  t369 = (v7781 + v7719)
  t370 = (v7789 + v7735)
  t371 = (v7797 + v7757)
  t372 = (v7805 + v7777)
  t373 = (v7821 + v7813)
  t374 = (v7823 + v5707)
  t375 = extract<63:56>(v2048)
  t376 = extract<55:48>(v2048)
  t377 = extract<47:40>(v2048)
  t378 = extract<39:32>(v2048)
  t379 = extract<31:24>(v2048)
  t380 = extract<23:16>(v2048)
  t381 = extract<15:8>(v2048)
  t382 = extract<63:56>(v2050)
  t383 = extract<55:48>(v2050)
  t384 = extract<47:40>(v2050)
  t385 = extract<39:32>(v2050)
  t386 = extract<31:24>(v2050)
  t387 = extract<23:16>(v2050)
  t388 = extract<15:8>(v2050)
  t389 = extract<63:56>(v2054)
  t390 = extract<55:48>(v2054)
  t391 = extract<47:40>(v2054)
  t392 = extract<39:32>(v2054)
  t393 = extract<31:24>(v2054)
  t394 = extract<23:16>(v2054)
  t395 = extract<15:8>(v2054)
  t396 = extract<63:56>(v2058)
  t397 = extract<55:48>(v2058)
  t398 = extract<47:40>(v2058)
  t399 = extract<39:32>(v2058)
  t400 = extract<31:24>(v2058)
  t401 = extract<23:16>(v2058)
  t402 = extract<15:8>(v2058)
  t403 = extract<63:56>(v2056)
  t404 = extract<55:48>(v2056)
  t405 = extract<47:40>(v2056)
  t406 = extract<39:32>(v2056)
  t407 = extract<31:24>(v2056)
  t408 = extract<23:16>(v2056)
  t409 = extract<15:8>(v2056)
  t410 = extract<63:56>(v2051)
  t411 = extract<55:48>(v2051)
  t412 = extract<47:40>(v2051)
  t413 = extract<39:32>(v2051)
  t414 = extract<31:24>(v2051)
  t415 = extract<23:16>(v2051)
  t416 = extract<15:8>(v2051)
  t417 = extract<63:56>(v2053)
  t418 = extract<55:48>(v2053)
  t419 = extract<47:40>(v2053)
  t420 = extract<39:32>(v2053)
  t421 = extract<31:24>(v2053)
  t422 = extract<23:16>(v2053)
  t423 = extract<15:8>(v2053)
  t424 = extract<63:56>(v2055)
  t425 = extract<55:48>(v2055)
  t426 = extract<47:40>(v2055)
  t427 = extract<39:32>(v2055)
  t428 = extract<31:24>(v2055)
  t429 = extract<23:16>(v2055)
  t430 = extract<15:8>(v2055)
  t431 = extract<63:56>(v2057)
  t432 = extract<55:48>(v2057)
  t433 = extract<47:40>(v2057)
  t434 = extract<39:32>(v2057)
  t435 = extract<31:24>(v2057)
  t436 = extract<23:16>(v2057)
  t437 = extract<15:8>(v2057)
  t438 = extract<63:56>(v2403)
  t439 = extract<55:48>(v2403)
  t440 = extract<47:40>(v2403)
  t441 = extract<39:32>(v2403)
  t442 = extract<31:24>(v2403)
  t443 = extract<23:16>(v2403)
  t444 = extract<15:8>(v2403)
  t445 = extract<63:56>(v2059)
  t446 = extract<55:48>(v2059)
  t447 = extract<47:40>(v2059)
  t448 = extract<39:32>(v2059)
  t449 = extract<31:24>(v2059)
  t450 = extract<23:16>(v2059)
  t451 = extract<15:8>(v2059)
  t452 = extract<63:56>(v2049)
  t453 = extract<55:48>(v2049)
  t454 = extract<47:40>(v2049)
  t455 = extract<39:32>(v2049)
  t456 = extract<31:24>(v2049)
  t457 = extract<23:16>(v2049)
  t458 = extract<15:8>(v2049)
  t459 = extract<63:56>(v2816)
  t460 = extract<55:48>(v2816)
  t461 = extract<47:40>(v2816)
  t462 = extract<39:32>(v2816)
  t463 = extract<31:24>(v2816)
  t464 = extract<23:16>(v2816)
  t465 = extract<15:8>(v2816)
  t466 = extract<63:56>(v2829)
  t467 = extract<55:48>(v2829)
  t468 = extract<47:40>(v2829)
  t469 = extract<39:32>(v2829)
  t470 = extract<31:24>(v2829)
  t471 = extract<23:16>(v2829)
  t472 = extract<15:8>(v2829)
  t473 = extract<63:56>(v2844)
  t474 = extract<55:48>(v2844)
  t475 = extract<47:40>(v2844)
  t476 = extract<39:32>(v2844)
  t477 = extract<31:24>(v2844)
  t478 = extract<23:16>(v2844)
  t479 = extract<15:8>(v2844)
  t480 = extract<63:56>(v2932)
  t481 = extract<55:48>(v2932)
  t482 = extract<47:40>(v2932)
  t483 = extract<39:32>(v2932)
  t484 = extract<31:24>(v2932)
  t485 = extract<23:16>(v2932)
  t486 = extract<15:8>(v2932)
  t487 = extract<63:56>(v2977)
  t488 = extract<55:48>(v2977)
  t489 = extract<47:40>(v2977)
  t490 = extract<39:32>(v2977)
  t491 = extract<31:24>(v2977)
  t492 = extract<23:16>(v2977)
  t493 = extract<15:8>(v2977)
  t494 = extract<63:56>(v2992)
  t495 = extract<55:48>(v2992)
  t496 = extract<47:40>(v2992)
  t497 = extract<39:32>(v2992)
  t498 = extract<31:24>(v2992)
  t499 = extract<23:16>(v2992)
  t500 = extract<15:8>(v2992)
  t501 = extract<63:56>(v3005)
  t502 = extract<55:48>(v3005)
  t503 = extract<47:40>(v3005)
  t504 = extract<39:32>(v3005)
  t505 = extract<31:24>(v3005)
  t506 = extract<23:16>(v3005)
  t507 = extract<15:8>(v3005)
  t508 = extract<31:0>(v3559)
  t509 = extract<31:0>(v3668)
  t510 = extract<31:0>(v3743)
  t511 = extract<63:56>(v3728)
  t512 = extract<55:48>(v3728)
  t513 = extract<47:40>(v3728)
  t514 = extract<39:32>(v3728)
  t515 = extract<31:24>(v3728)
  t516 = extract<23:16>(v3728)
  t517 = extract<15:8>(v3728)
  t518 = extract<31:0>(v3828)
  t519 = extract<31:0>(v3931)
  t520 = (v3970 - v3977)
  t521 = (extract<31:0>(v3994) & extract<31:0>(v3912))
  t522 = extract<31:0>(v4060)
  t523 = extract<31:0>(v4135)
  t524 = extract<63:56>(v4183)
  t525 = extract<55:48>(v4183)
  t526 = extract<47:40>(v4183)
  t527 = extract<39:32>(v4183)
  t528 = extract<31:24>(v4183)
  t529 = extract<23:16>(v4183)
  t530 = extract<15:8>(v4183)
  t531 = extract<31:0>(v4220)
  t532 = extract<63:56>(v4268)
  t533 = extract<55:48>(v4268)
  t534 = extract<47:40>(v4268)
  t535 = extract<39:32>(v4268)
  t536 = extract<31:24>(v4268)
  t537 = extract<23:16>(v4268)
  t538 = extract<15:8>(v4268)
  t539 = extract<31:0>(v4373)
  t540 = extract<63:56>(v4428)
  t541 = extract<55:48>(v4428)
  t542 = extract<47:40>(v4428)
  t543 = extract<39:32>(v4428)
  t544 = extract<31:24>(v4428)
  t545 = extract<23:16>(v4428)
  t546 = extract<15:8>(v4428)
  t547 = (0x1 & ((v4352 == 1) ? 0x1 : 0x0))
  t548 = zext<?>(v4450)
  t549 = (extract<31:0>(v4448) & v4451)
  t550 = extract<63:56>(v4455)
  t551 = extract<55:48>(v4455)
  t552 = extract<47:40>(v4455)
  t553 = extract<39:32>(v4455)
  t554 = extract<31:24>(v4454)
  t555 = extract<23:16>(v4454)
  t556 = extract<15:8>(v4454)
  t557 = extract<31:0>(v4492)
  t558 = extract<63:56>(v4531)
  t559 = extract<55:48>(v4531)
  t560 = extract<47:40>(v4531)
  t561 = extract<39:32>(v4531)
  t562 = extract<31:24>(v4531)
  t563 = extract<23:16>(v4531)
  t564 = extract<15:8>(v4531)
  t565 = extract<63:56>(v4551)
  t566 = extract<55:48>(v4551)
  t567 = extract<47:40>(v4551)
  t568 = extract<39:32>(v4551)
  t569 = extract<31:24>(v4551)
  t570 = extract<23:16>(v4551)
  t571 = extract<15:8>(v4551)
  t572 = extract<31:0>(v4605)
  t573 = extract<31:0>(v4699)
  t574 = extract<63:56>(v4747)
  t575 = extract<55:48>(v4747)
  t576 = extract<47:40>(v4747)
  t577 = extract<39:32>(v4747)
  t578 = extract<31:24>(v4747)
  t579 = extract<23:16>(v4747)
  t580 = extract<15:8>(v4747)
  t581 = extract<31:0>(v4784)
  t582 = extract<63:56>(v4832)
  t583 = extract<55:48>(v4832)
  t584 = extract<47:40>(v4832)
  t585 = extract<39:32>(v4832)
  t586 = extract<31:24>(v4832)
  t587 = extract<23:16>(v4832)
  t588 = extract<15:8>(v4832)
  t589 = extract<63:56>(v4852)
  t590 = extract<55:48>(v4852)
  t591 = extract<47:40>(v4852)
  t592 = extract<39:32>(v4852)
  t593 = extract<31:24>(v4852)
  t594 = extract<23:16>(v4852)
  t595 = extract<15:8>(v4852)
  t596 = extract<31:0>(v4950)
  t597 = extract<63:56>(v4998)
  t598 = extract<55:48>(v4998)
  t599 = extract<47:40>(v4998)
  t600 = extract<39:32>(v4998)
  t601 = extract<31:24>(v4998)
  t602 = extract<23:16>(v4998)
  t603 = extract<15:8>(v4998)
  t604 = (((v4922 == 1) ? 0x1 : 0x0) & 0x1)
  t605 = zext<?>(v5020)
  t606 = (extract<31:0>(v5018) & v5021)
  t607 = extract<63:56>(v5025)
  t608 = extract<55:48>(v5025)
  t609 = extract<47:40>(v5025)
  t610 = extract<39:32>(v5025)
  t611 = extract<31:24>(v5024)
  t612 = extract<23:16>(v5024)
  t613 = extract<15:8>(v5024)
  t614 = extract<31:0>(v5062)
  t615 = extract<63:56>(v4913)
  t616 = extract<55:48>(v4913)
  t617 = extract<47:40>(v4913)
  t618 = extract<39:32>(v4913)
  t619 = extract<31:24>(v4913)
  t620 = extract<23:16>(v4913)
  t621 = extract<15:8>(v4913)
  t622 = extract<31:0>(v5164)
  t623 = extract<63:56>(v5215)
  t624 = extract<55:48>(v5215)
  t625 = extract<47:40>(v5215)
  t626 = extract<39:32>(v5215)
  t627 = extract<31:24>(v5215)
  t628 = extract<23:16>(v5215)
  t629 = extract<15:8>(v5215)
  t630 = extract<31:0>(v5263)
  t631 = extract<31:0>(v5341)
  t632 = extract<31:0>(v5461)
  t633 = (v5507 - v5514)
  t634 = extract<31:0>(v5550)
  t635 = (((v5438 == 1) ? 0x1 : 0x0) & 0x1)
  t636 = zext<?>(v5578)
  t637 = (extract<31:0>(v5533) & v5579)
  t638 = extract<63:56>(v5583)
  t639 = extract<55:48>(v5583)
  t640 = extract<47:40>(v5583)
  t641 = extract<39:32>(v5583)
  t642 = extract<31:24>(v5582)
  t643 = extract<23:16>(v5582)
  t644 = extract<15:8>(v5582)
  t645 = extract<63:56>(v5707)
  t646 = extract<55:48>(v5707)
  t647 = extract<47:40>(v5707)
  t648 = extract<39:32>(v5707)
  t649 = extract<31:24>(v5707)
  t650 = extract<23:16>(v5707)
  t651 = extract<15:8>(v5707)
  t652 = extract<63:56>(v5728)
  t653 = extract<55:48>(v5728)
  t654 = extract<47:40>(v5728)
  t655 = extract<39:32>(v5728)
  t656 = extract<31:24>(v5728)
  t657 = extract<23:16>(v5728)
  t658 = extract<15:8>(v5728)
  t659 = extract<31:0>(v5748)
  t660 = (v5750 & 0x1fffff)
  t661 = (v5763 & 0x40986)
  t662 = (v5766 + v5766)
  t663 = (0x40986 + extract<31:0>(v5748))
  t664 = (v5783 & 0x1fffff)
  t665 = -(v5774)
  t666 = extract<31:0>((v5748 + v5801))
  t667 = (v5809 + 0x40986)
  t668 = (v5812 & 0x1fffff)
  t669 = extract<31:0>(v5831)
  t670 = (v5838 & 0x1fffff)
  t671 = (extract<31:0>(v5851) & 0x11f876)
  t672 = (v5821 - v5792)
  t673 = (v5792 - v5753)
  t674 = ((extract<31:0>(v5831) + 0x8fc3b) + zext<?>(v5885))
  t675 = (v5891 - v5858)
  t676 = (v5902 - extract<31:0>(v5881))
  t677 = (v5911 & 0x1fffff)
  t678 = extract<31:0>(v5946)
  t679 = (v5953 & 0x1fffff)
  t680 = (extract<31:0>(v5966) & 0x1d3dc0)
  t681 = (v5891 & 0x1fffff)
  t682 = (v5858 | extract<31:0>(v5881))
  t683 = -(v5989)
  t684 = (v5997 & 0x1fffff)
  t685 = extract<31:0>(v6020)
  t686 = (v6022 & extract<31:0>(v5881))
  t687 = (v5936 - v5981)
  t688 = (v6025 | extract<31:0>(v6048))
  t689 = (v5981 - v5841)
  t690 = ((extract<31:0>(v5946) + 0xe9ee0) + zext<?>(v6060))
  t691 = (v6066 - v5973)
  t692 = (v6077 - v6050)
  t693 = (v6086 & 0x1fffff)
  t694 = (v6066 & 0x1fffff)
  t695 = (v5956 - v6135)
  t696 = (v6120 - v6135)
  t697 = (v6050 | v5973)
  t698 = -(v6184)
  t699 = (v6192 & 0x1fffff)
  t700 = (((((v6206 == 1) ? 0x1 : 0x0) & ((((~(v6042) & ~(v6046)) == 1) ? 0x1 : 0x0) | (((v6018 == 1) ? 0x1 : 0x0) & (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)))) | (((~(v6162) & ~(v6166)) == 1) ? 0x1 : 0x0)) ^ ((((~(v6145) & ~(v6149)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v6128)))
  t701 = zext<?>(v6231)
  t702 = extract<63:56>(v6289)
  t703 = extract<55:48>(v6289)
  t704 = extract<47:40>(v6289)
  t705 = extract<39:32>(v6289)
  t706 = extract<31:24>(v6289)
  t707 = extract<23:16>(v6289)
  t708 = extract<15:8>(v6289)
  t709 = extract<63:56>(v6311)
  t710 = extract<55:48>(v6311)
  t711 = extract<47:40>(v6311)
  t712 = extract<39:32>(v6311)
  t713 = extract<31:24>(v6311)
  t714 = extract<23:16>(v6311)
  t715 = extract<15:8>(v6311)
  t716 = (((v7184 == 0) ? 0x1 : 0x0) & 0xd4)
  t717 = zext<?>(v7202)
  t718 = extract<63:56>(v7326)
  t719 = extract<55:48>(v7326)
  t720 = extract<47:40>(v7326)
  t721 = extract<39:32>(v7326)
  t722 = extract<31:24>(v7326)
  t723 = extract<23:16>(v7326)
  t724 = extract<15:8>(v7326)
  t725 = extract<63:56>(v7339)
  t726 = extract<55:48>(v7339)
  t727 = extract<47:40>(v7339)
  t728 = extract<39:32>(v7339)
  t729 = extract<31:24>(v7339)
  t730 = extract<23:16>(v7339)
  t731 = extract<15:8>(v7339)
  t732 = extract<63:56>(v7112)
  t733 = extract<55:48>(v7112)
  t734 = extract<47:40>(v7112)
  t735 = extract<39:32>(v7112)
  t736 = extract<31:24>(v7112)
  t737 = extract<23:16>(v7112)
  t738 = extract<15:8>(v7112)
  t739 = extract<63:56>(v7290)
  t740 = extract<55:48>(v7290)
  t741 = extract<47:40>(v7290)
  t742 = extract<39:32>(v7290)
  t743 = extract<31:24>(v7290)
  t744 = extract<23:16>(v7290)
  t745 = extract<15:8>(v7290)
  t746 = extract<63:56>(v7245)
  t747 = extract<55:48>(v7245)
  t748 = extract<47:40>(v7245)
  t749 = extract<39:32>(v7245)
  t750 = extract<31:24>(v7245)
  t751 = extract<23:16>(v7245)
  t752 = extract<15:8>(v7245)
  t753 = extract<63:56>(v7279)
  t754 = extract<55:48>(v7279)
  t755 = extract<47:40>(v7279)
  t756 = extract<39:32>(v7279)
  t757 = extract<31:24>(v7279)
  t758 = extract<23:16>(v7279)
  t759 = extract<15:8>(v7279)
  t760 = (((v7322 == 0) ? 0x1 : 0x0) & 0xd4)
  t761 = zext<?>(v7412)
  t762 = extract<63:56>(v7473)
  t763 = extract<55:48>(v7473)
  t764 = extract<47:40>(v7473)
  t765 = extract<39:32>(v7473)
  t766 = extract<31:24>(v7473)
  t767 = extract<23:16>(v7473)
  t768 = extract<15:8>(v7473)
  t769 = extract<63:56>(v7534)
  t770 = extract<55:48>(v7534)
  t771 = extract<47:40>(v7534)
  t772 = extract<39:32>(v7534)
  t773 = extract<31:24>(v7534)
  t774 = extract<23:16>(v7534)
  t775 = extract<15:8>(v7534)
  t776 = extract<63:56>(v7640)
  t777 = extract<55:48>(v7640)
  t778 = extract<47:40>(v7640)
  t779 = extract<39:32>(v7640)
  t780 = extract<31:24>(v7640)
  t781 = extract<23:16>(v7640)
  t782 = extract<15:8>(v7640)
  t783 = extract<63:56>(v7671)
  t784 = extract<55:48>(v7671)
  t785 = extract<47:40>(v7671)
  t786 = extract<39:32>(v7671)
  t787 = extract<31:24>(v7671)
  t788 = extract<23:16>(v7671)
  t789 = extract<15:8>(v7671)
  t790 = extract<7:0>(v7897)
  t791 = (0x2 * extract<7:0>(v7897))
  t792 = (0x3 * extract<7:0>(v7897))
  t793 = (0x4 * extract<7:0>(v7897))
  t794 = (0x5 * extract<7:0>(v7897))
  t795 = (0x6 * extract<7:0>(v7897))
  t796 = (0x7 * extract<7:0>(v7897))
  t797 = (0x8 * extract<7:0>(v7897))
  t798 = (0x9 * extract<7:0>(v7897))
  t799 = (0xa * extract<7:0>(v7897))
  t800 = (0xb * extract<7:0>(v7897))
  t801 = (0xc * extract<7:0>(v7897))
  t802 = (0xd * extract<7:0>(v7897))
  t803 = (0xe * extract<7:0>(v7897))
  t804 = (0xf * extract<7:0>(v7897))
  t805 = (0x10 * extract<7:0>(v7897))
  t806 = (0x11 * extract<7:0>(v7897))
  t807 = (0x12 * extract<7:0>(v7897))
  t808 = (0x13 * extract<7:0>(v7897))
  t809 = (0x14 * extract<7:0>(v7897))
  t810 = (0x15 * extract<7:0>(v7897))
  t811 = (0x16 * extract<7:0>(v7897))
  t812 = (0x17 * extract<7:0>(v7897))
  t813 = (0x18 * extract<7:0>(v7897))
  t814 = (0x19 * extract<7:0>(v7897))
  t815 = (0x1a * extract<7:0>(v7897))
  t816 = (0x1b * extract<7:0>(v7897))
  t817 = (0x1c * extract<7:0>(v7897))
  t818 = (0x1d * extract<7:0>(v7897))
  t819 = (0x1e * extract<7:0>(v7897))
  t820 = (0x1f * extract<7:0>(v7897))
  t821 = (0x20 * extract<7:0>(v7897))
  t822 = (0x21 * extract<7:0>(v7897))
  t823 = (0x22 * extract<7:0>(v7897))
  t824 = (0x23 * extract<7:0>(v7897))
  t825 = (0x24 * extract<7:0>(v7897))
  t826 = (0x25 * extract<7:0>(v7897))
  t827 = (0x26 * extract<7:0>(v7897))
  t828 = (0x27 * extract<7:0>(v7897))
  t829 = (0x28 * extract<7:0>(v7897))
  t830 = (0x29 * extract<7:0>(v7897))
  t831 = (0x2a * extract<7:0>(v7897))
  t832 = (0x2b * extract<7:0>(v7897))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a8837f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d777e4: mov rbp, rsp
    rbp = v2770;

    // 0x141d777f5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d777fd: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d77806: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d77817: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141d77823: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141d7782b: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141d7785b: mov rax, rsi
    rax = v2857;

    // 0x141d7785e: mov r9, rsi
    r9 = v2857;

    // 0x141d7787b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141d77887: imul rsi, r14
    rsi = v2924;

    // 0x141d7788b: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141d7789a: mov r10, qword ptr [r12 + 0xe8]
    r10 = v2051;

    // 0x141d778a2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141d778ae: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141d778ba: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141d778c2: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141d778ce: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141d77922: imul rsi, r14
    rsi = v3048;

    // 0x141d77947: imul rsi, r14
    rsi = v3128;

    // 0x141d7797a: imul rsi, r14
    rsi = v3183;

    // 0x141d779cb: imul rsi, r14
    rsi = v3238;

    // 0x141d779f0: imul rsi, r14
    rsi = v3310;

    // 0x141d77a06: sub rcx, r11
    rcx = t1;

    // 0x141d77a09: imul rcx, r14
    rcx = v3346;

    // 0x141d77a0d: mov r15, r14
    r15 = v2878;

    // 0x141d77a34: mov r8, rsi
    r8 = v3391;

    // 0x141d77a6c: imul rsi, r8
    rsi = v3425;

    // 0x141d77a8a: mov r14, rcx
    r14 = v3485;

    // 0x141d77aba: mov r11, rax
    r11 = v3532;

    // 0x141d77ac7: mov r9, r10
    r9 = v2962;

    // 0x141d77aca: xor r9, r8
    r9 = t2;

    // 0x141d77acd: imul r9, r8
    r9 = t3;

    // 0x141d77ad1: mov rdx, r9
    rdx = v3553;

    // 0x141d77ad4: shr rdx, 0x3c
    rdx = t4;

    // 0x141d77ade: mov rsi, r9
    rsi = v3553;

    // 0x141d77ae3: shr rsi, cl
    rsi = t5;

    // 0x141d77ae6: mov ecx, edx
    rcx = t6;

    // 0x141d77ae8: shr rsi, cl
    rsi = t7;

    // 0x141d77aeb: imul rdi, r15
    rdi = v3522;

    // 0x141d77aef: mov r13, r15
    r13 = v3358;

    // 0x141d77b00: xor rsi, r9
    rsi = t8;

    // 0x141d77b03: imul rsi, r8
    rsi = t9;

    // 0x141d77b11: mov r8, r10
    r8 = v2962;

    // 0x141d77b14: xor r8, rdi
    r8 = t10;

    // 0x141d77b17: imul r8, rdi
    r8 = t11;

    // 0x141d77b1b: mov rdx, r8
    rdx = v3662;

    // 0x141d77b1e: shr rdx, 0x3c
    rdx = t12;

    // 0x141d77b22: mov r9, r8
    r9 = v3662;

    // 0x141d77b27: shr r9, cl
    r9 = t13;

    // 0x141d77b2a: mov ecx, edx
    rcx = t14;

    // 0x141d77b2c: shr r9, cl
    r9 = t15;

    // 0x141d77b2f: xor r9, r8
    r9 = t16;

    // 0x141d77b32: imul r9, rdi
    r9 = t17;

    // 0x141d77b36: xor r9, rsi
    r9 = t18;

    // 0x141d77b43: add rdi, r9
    rdi = t19;

    // 0x141d77b50: mov r9, r10
    r9 = v2962;

    // 0x141d77b53: mov r11, r10
    r11 = v2962;

    // 0x141d77b56: xor r9, r8
    r9 = t20;

    // 0x141d77b59: imul r9, r8
    r9 = t21;

    // 0x141d77b5d: mov rdx, r9
    rdx = v3737;

    // 0x141d77b60: shr rdx, 0x3c
    rdx = t22;

    // 0x141d77b64: mov r10, r9
    r10 = v3737;

    // 0x141d77b69: shr r10, cl
    r10 = t23;

    // 0x141d77b6c: mov ecx, edx
    rcx = t24;

    // 0x141d77b6e: shr r10, cl
    r10 = t25;

    // 0x141d77b71: xor r10, r9
    r10 = t26;

    // 0x141d77b74: imul r10, r8
    r10 = t27;

    // 0x141d77b78: xor r10, rsi
    r10 = t28;

    // 0x141d77b85: xor r9, r10
    r9 = t29;

    // 0x141d77b92: mov r10, r11
    r10 = v3728;

    // 0x141d77b95: mov r15, r11
    r15 = v3728;

    // 0x141d77b9f: xor r10, r8
    r10 = t30;

    // 0x141d77ba2: imul r10, r8
    r10 = t31;

    // 0x141d77ba6: mov rdx, r10
    rdx = v3822;

    // 0x141d77ba9: shr rdx, 0x3c
    rdx = t32;

    // 0x141d77bad: mov r11, r10
    r11 = v3822;

    // 0x141d77bb2: shr r11, cl
    r11 = t33;

    // 0x141d77bb5: mov ecx, edx
    rcx = t34;

    // 0x141d77bb7: shr r11, cl
    r11 = t35;

    // 0x141d77bba: xor r11, r10
    r11 = t36;

    // 0x141d77bbd: imul r11, r8
    r11 = t37;

    // 0x141d77bc1: xor r11, rsi
    r11 = t38;

    // 0x141d77bce: xor rcx, r11
    rcx = t39;

    // 0x141d77bd1: imul r14, r13
    r14 = v3493;

    // 0x141d77bdf: or rcx, r9
    rcx = t40;

    // 0x141d77be2: sete r8b
    r8 = t41;

    // 0x141d77bf0: mov r10, r15
    r10 = v3802;

    // 0x141d77bf3: xor r10, r9
    r10 = t42;

    // 0x141d77bf6: imul r10, r9
    r10 = t43;

    // 0x141d77bfa: mov rdx, r10
    rdx = v3925;

    // 0x141d77bfd: shr rdx, 0x3c
    rdx = t44;

    // 0x141d77c01: mov r11, r10
    r11 = v3925;

    // 0x141d77c06: shr r11, cl
    r11 = t45;

    // 0x141d77c09: mov ecx, edx
    rcx = t46;

    // 0x141d77c0b: shr r11, cl
    r11 = t47;

    // 0x141d77c0e: xor r11, r10
    r11 = t48;

    // 0x141d77c11: imul r11, r9
    r11 = t49;

    // 0x141d77c15: xor r11, rsi
    r11 = t50;

    // 0x141d77c28: sete r13b
    r13 = t51;

    // 0x141d77c2c: and r13d, r8d
    r13 = t52;

    // 0x141d77c2f: imul r13, rdi
    r13 = t53;

    // 0x141d77c61: mov r9, qword ptr [rbp - 0x10]
    r9 = v2932;

    // 0x141d77c65: mov r8, r9
    r8 = v4043;

    // 0x141d77c68: xor r8, rsi
    r8 = t54;

    // 0x141d77c6b: imul r8, rsi
    r8 = t55;

    // 0x141d77c6f: mov rdx, r8
    rdx = v4054;

    // 0x141d77c72: shr rdx, 0x3c
    rdx = t56;

    // 0x141d77c7c: mov r10, r8
    r10 = v4054;

    // 0x141d77c81: shr r10, cl
    r10 = t57;

    // 0x141d77c84: mov ecx, edx
    rcx = t58;

    // 0x141d77c86: shr r10, cl
    r10 = t59;

    // 0x141d77c89: xor r10, r8
    r10 = t60;

    // 0x141d77c8c: imul r10, rsi
    r10 = t61;

    // 0x141d77c9a: mov r8, r9
    r8 = v4043;

    // 0x141d77c9d: mov r14, r9
    r14 = v4043;

    // 0x141d77ca0: xor r8, rsi
    r8 = t62;

    // 0x141d77ca3: imul r8, rsi
    r8 = t63;

    // 0x141d77ca7: mov rdx, r8
    rdx = v4129;

    // 0x141d77caa: shr rdx, 0x3c
    rdx = t64;

    // 0x141d77cae: mov r9, r8
    r9 = v4129;

    // 0x141d77cb3: shr r9, cl
    r9 = t65;

    // 0x141d77cb6: mov ecx, edx
    rcx = t66;

    // 0x141d77cb8: shr r9, cl
    r9 = t67;

    // 0x141d77cbb: xor r9, r8
    r9 = t68;

    // 0x141d77cbe: imul r9, rsi
    r9 = t69;

    // 0x141d77cc2: xor r9, r10
    r9 = t70;

    // 0x141d77ccf: xor rcx, r9
    rcx = t71;

    // 0x141d77cd2: mov r11, rcx
    r11 = v4183;

    // 0x141d77ce6: mov r8, r14
    r8 = v4120;

    // 0x141d77ce9: xor r8, rsi
    r8 = t72;

    // 0x141d77cec: imul r8, rsi
    r8 = t73;

    // 0x141d77cf0: mov rdx, r8
    rdx = v4214;

    // 0x141d77cf3: shr rdx, 0x3c
    rdx = t74;

    // 0x141d77cf7: mov r9, r8
    r9 = v4214;

    // 0x141d77cfc: shr r9, cl
    r9 = t75;

    // 0x141d77cff: mov ecx, edx
    rcx = t76;

    // 0x141d77d01: shr r9, cl
    r9 = t77;

    // 0x141d77d04: xor r9, r8
    r9 = t78;

    // 0x141d77d07: imul r9, rsi
    r9 = t79;

    // 0x141d77d0b: xor r9, r10
    r9 = t80;

    // 0x141d77d18: xor rcx, r9
    rcx = t81;

    // 0x141d77d1b: mov rdx, rcx
    rdx = v4268;

    // 0x141d77d2f: mov rsi, rbx
    rsi = v2859;

    // 0x141d77d45: sub rbx, r13
    rbx = t82;

    // 0x141d77d48: add rbx, 0xb73b
    rbx = t83;

    // 0x141d77d4f: imul rbx, rcx
    rbx = v4333;

    // 0x141d77d53: mov rcx, r11
    rcx = v4190;

    // 0x141d77d56: or rcx, rdx
    rcx = t84;

    // 0x141d77d59: sete r8b
    r8 = t85;

    // 0x141d77d67: mov r11, r14
    r11 = v4120;

    // 0x141d77d6a: xor r11, r9
    r11 = t86;

    // 0x141d77d6d: imul r11, r9
    r11 = t87;

    // 0x141d77d71: mov rdx, r11
    rdx = v4367;

    // 0x141d77d74: shr rdx, 0x3c
    rdx = t88;

    // 0x141d77d78: mov r15, r11
    r15 = v4367;

    // 0x141d77d7d: shr r15, cl
    r15 = t89;

    // 0x141d77d80: mov ecx, edx
    rcx = t90;

    // 0x141d77d82: shr r15, cl
    r15 = t91;

    // 0x141d77d85: xor r15, r11
    r15 = t92;

    // 0x141d77d88: imul r15, r9
    r15 = t93;

    // 0x141d77d8c: and dil, r8b
    rdi = t94;

    // 0x141d77d8f: xor r15, r10
    r15 = t95;

    // 0x141d77d9c: xor rcx, r15
    rcx = t96;

    // 0x141d77dab: sete dl
    rdx = t97;

    // 0x141d77dae: movzx ecx, dil
    rcx = t98;

    // 0x141d77db2: and edx, ecx
    rdx = t99;

    // 0x141d77db4: mov r11, rdx
    r11 = v4455;

    // 0x141d77dc8: mov r8, r14
    r8 = v4120;

    // 0x141d77dcb: xor r8, rdi
    r8 = t100;

    // 0x141d77dce: imul r8, rdi
    r8 = t101;

    // 0x141d77dd2: mov rdx, r8
    rdx = v4486;

    // 0x141d77dd5: shr rdx, 0x3c
    rdx = t102;

    // 0x141d77dd9: mov r9, r8
    r9 = v4486;

    // 0x141d77dde: shr r9, cl
    r9 = t103;

    // 0x141d77de1: mov ecx, edx
    rcx = t104;

    // 0x141d77de3: shr r9, cl
    r9 = t105;

    // 0x141d77de6: xor r9, r8
    r9 = t106;

    // 0x141d77de9: imul r9, rdi
    r9 = t107;

    // 0x141d77ded: xor r9, r10
    r9 = t108;

    // 0x141d77df7: mov rax, qword ptr [rbp - 0x70]
    rax = v2803;

    // 0x141d77dfb: add rax, r13
    rax = t109;

    // 0x141d77e02: add r13, rbx
    r13 = t110;

    // 0x141d77e05: mov rdi, r9
    rdi = v4531;

    // 0x141d77e08: sub rdi, r13
    rdi = t111;

    // 0x141d77e15: mov r9, r14
    r9 = v4120;

    // 0x141d77e18: xor r9, r8
    r9 = t112;

    // 0x141d77e1b: imul r9, r8
    r9 = t113;

    // 0x141d77e1f: mov rdx, r9
    rdx = v4599;

    // 0x141d77e22: shr rdx, 0x3c
    rdx = t114;

    // 0x141d77e30: mov r10, r9
    r10 = v4599;

    // 0x141d77e35: shr r10, cl
    r10 = t115;

    // 0x141d77e38: mov ecx, edx
    rcx = t116;

    // 0x141d77e3a: shr r10, cl
    r10 = t117;

    // 0x141d77e47: add r12, rdi
    r12 = t118;

    // 0x141d77e4a: xor r10, r9
    r10 = t119;

    // 0x141d77e4d: imul r10, r8
    r10 = t120;

    // 0x141d77e5b: mov r8, r14
    r8 = v4120;

    // 0x141d77e5e: xor r8, rdi
    r8 = t121;

    // 0x141d77e61: imul r8, rdi
    r8 = t122;

    // 0x141d77e65: mov rdx, r8
    rdx = v4693;

    // 0x141d77e68: shr rdx, 0x3c
    rdx = t123;

    // 0x141d77e6c: mov r9, r8
    r9 = v4693;

    // 0x141d77e71: shr r9, cl
    r9 = t124;

    // 0x141d77e74: mov ecx, edx
    rcx = t125;

    // 0x141d77e76: shr r9, cl
    r9 = t126;

    // 0x141d77e79: xor r9, r8
    r9 = t127;

    // 0x141d77e7c: imul r9, rdi
    r9 = t128;

    // 0x141d77e80: xor r9, r10
    r9 = t129;

    // 0x141d77e8d: xor rcx, r9
    rcx = t130;

    // 0x141d77e90: mov r15, rcx
    r15 = v4747;

    // 0x141d77ea4: mov r8, r14
    r8 = v4120;

    // 0x141d77ea7: xor r8, rdi
    r8 = t131;

    // 0x141d77eaa: imul r8, rdi
    r8 = t132;

    // 0x141d77eae: mov rdx, r8
    rdx = v4778;

    // 0x141d77eb1: shr rdx, 0x3c
    rdx = t133;

    // 0x141d77eb5: mov r9, r8
    r9 = v4778;

    // 0x141d77eba: shr r9, cl
    r9 = t134;

    // 0x141d77ebd: mov ecx, edx
    rcx = t135;

    // 0x141d77ebf: shr r9, cl
    r9 = t136;

    // 0x141d77ec2: xor r9, r8
    r9 = t137;

    // 0x141d77ec5: imul r9, rdi
    r9 = t138;

    // 0x141d77ec9: xor r9, r10
    r9 = t139;

    // 0x141d77ed6: xor rcx, r9
    rcx = t140;

    // 0x141d77ed9: mov rdx, rcx
    rdx = v4832;

    // 0x141d77ee3: imul r12, r11
    r12 = t141;

    // 0x141d77eed: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3391;

    // 0x141d77ef4: add r13, r12
    r13 = t142;

    // 0x141d77f01: sub rdi, r13
    rdi = t143;

    // 0x141d77f0b: imul rdi, rcx
    rdi = v4888;

    // 0x141d77f0f: mov r12, rdi
    r12 = v4909;

    // 0x141d77f12: mov rcx, r15
    rcx = v4754;

    // 0x141d77f15: or rcx, rdx
    rcx = t144;

    // 0x141d77f18: sete r8b
    r8 = t145;

    // 0x141d77f1c: and r8b, sil
    r8 = t146;

    // 0x141d77f29: mov r11, r14
    r11 = v4120;

    // 0x141d77f2c: xor r11, r9
    r11 = t147;

    // 0x141d77f2f: imul r11, r9
    r11 = t148;

    // 0x141d77f33: mov rdx, r11
    rdx = v4944;

    // 0x141d77f36: shr rdx, 0x3c
    rdx = t149;

    // 0x141d77f3a: mov r15, r11
    r15 = v4944;

    // 0x141d77f3f: shr r15, cl
    r15 = t150;

    // 0x141d77f42: mov ecx, edx
    rcx = t151;

    // 0x141d77f44: shr r15, cl
    r15 = t152;

    // 0x141d77f47: xor r15, r11
    r15 = t153;

    // 0x141d77f4a: imul r15, r9
    r15 = t154;

    // 0x141d77f4e: xor r15, r10
    r15 = t155;

    // 0x141d77f5b: xor rcx, r15
    rcx = t156;

    // 0x141d77f6a: sete dl
    rdx = t157;

    // 0x141d77f6d: movzx ecx, r8b
    rcx = t158;

    // 0x141d77f71: and edx, ecx
    rdx = t159;

    // 0x141d77f73: mov rdi, rdx
    rdi = v5025;

    // 0x141d77f84: mov r9, r14
    r9 = v4120;

    // 0x141d77f87: xor r9, r8
    r9 = t160;

    // 0x141d77f8a: imul r9, r8
    r9 = t161;

    // 0x141d77f8e: mov rdx, r9
    rdx = v5056;

    // 0x141d77f91: shr rdx, 0x3c
    rdx = t162;

    // 0x141d77f95: mov r11, r9
    r11 = v5056;

    // 0x141d77f9a: shr r11, cl
    r11 = t163;

    // 0x141d77f9d: mov ecx, edx
    rcx = t164;

    // 0x141d77f9f: shr r11, cl
    r11 = t165;

    // 0x141d77fa2: xor r11, r9
    r11 = t166;

    // 0x141d77fa5: imul r11, r8
    r11 = t167;

    // 0x141d77fa9: xor r11, r10
    r11 = t168;

    // 0x141d77fac: sub r11, r13
    r11 = t169;

    // 0x141d77fb6: sub r11, r12
    r11 = t170;

    // 0x141d77fc3: add r14, r11
    r14 = t171;

    // 0x141d77fd0: mov r8, qword ptr [rbp - 0x58]
    r8 = v2992;

    // 0x141d77fd4: mov r9, r8
    r9 = v5147;

    // 0x141d77fd7: xor r9, rax
    r9 = t172;

    // 0x141d77fda: imul r9, rax
    r9 = t173;

    // 0x141d77fde: mov rdx, r9
    rdx = v5158;

    // 0x141d77fe1: shr rdx, 0x3c
    rdx = t174;

    // 0x141d77fe5: mov r10, qword ptr [rbp - 0x38]
    r10 = v4303;

    // 0x141d77ff0: mov r11, r9
    r11 = v5158;

    // 0x141d77ff5: shr r11, cl
    r11 = t175;

    // 0x141d77ff8: mov ecx, edx
    rcx = t176;

    // 0x141d77ffa: shr r11, cl
    r11 = t177;

    // 0x141d77ffd: imul r14, rdi
    r14 = t178;

    // 0x141d78001: lea rcx, [r12 + r14]
    rcx = t179;

    // 0x141d7800c: add rcx, r13
    rcx = t180;

    // 0x141d78019: sub r15, rcx
    r15 = t181;

    // 0x141d78026: mov rdx, r8
    rdx = v5147;

    // 0x141d78029: xor rdx, rdi
    rdx = t182;

    // 0x141d7802c: imul rdx, rdi
    rdx = t183;

    // 0x141d78030: mov rsi, rdx
    rsi = v5257;

    // 0x141d78033: shr rsi, 0x3c
    rsi = t184;

    // 0x141d78037: mov r12, rdx
    r12 = v5257;

    // 0x141d7803c: shr r12, cl
    r12 = t185;

    // 0x141d7803f: mov ecx, esi
    rcx = t186;

    // 0x141d78041: shr r12, cl
    r12 = t187;

    // 0x141d78044: xor r11, r9
    r11 = t188;

    // 0x141d78051: imul r11, rcx
    r11 = t189;

    // 0x141d78055: xor r12, rdx
    r12 = t190;

    // 0x141d78058: imul r12, rdi
    r12 = t191;

    // 0x141d7805c: xor r12, r11
    r12 = t192;

    // 0x141d78069: mov r9, r8
    r9 = v5147;

    // 0x141d7806c: mov rdi, r8
    rdi = v5147;

    // 0x141d7806f: xor rdi, rsi
    rdi = t193;

    // 0x141d78072: imul rdi, rsi
    rdi = t194;

    // 0x141d78076: mov rdx, rdi
    rdx = v5335;

    // 0x141d78079: shr rdx, 0x3c
    rdx = t195;

    // 0x141d7807d: mov r8, rdi
    r8 = v5335;

    // 0x141d78082: shr r8, cl
    r8 = t196;

    // 0x141d78085: mov ecx, edx
    rcx = t197;

    // 0x141d78087: shr r8, cl
    r8 = t198;

    // 0x141d78094: xor rcx, r12
    rcx = t199;

    // 0x141d78097: xor r8, rdi
    r8 = t200;

    // 0x141d7809a: imul r8, rsi
    r8 = t201;

    // 0x141d7809e: xor r8, r11
    r8 = t202;

    // 0x141d780ab: xor rdx, r8
    rdx = t203;

    // 0x141d780ae: mov r12, qword ptr [rbp - 0x18]
    r12 = v3358;

    // 0x141d780c0: imul r15, rsi
    r15 = v5238;

    // 0x141d780c4: or rdx, rcx
    rdx = t204;

    // 0x141d780c7: sete r8b
    r8 = t205;

    // 0x141d780d5: mov rdi, r9
    rdi = v5324;

    // 0x141d780d8: mov r10, r9
    r10 = v5324;

    // 0x141d780db: xor rdi, rsi
    rdi = t206;

    // 0x141d780de: imul rdi, rsi
    rdi = t207;

    // 0x141d780e2: mov rdx, rdi
    rdx = v5455;

    // 0x141d780e5: shr rdx, 0x3c
    rdx = t208;

    // 0x141d780e9: mov r9, rdi
    r9 = v5455;

    // 0x141d780ee: shr r9, cl
    r9 = t209;

    // 0x141d780f1: mov ecx, edx
    rcx = t210;

    // 0x141d780f3: shr r9, cl
    r9 = t211;

    // 0x141d780f6: and r8b, r12b
    r8 = t212;

    // 0x141d780f9: xor r9, rdi
    r9 = t213;

    // 0x141d780fc: imul r9, rsi
    r9 = t214;

    // 0x141d78100: xor r9, r11
    r9 = t215;

    // 0x141d78112: sete dl
    rdx = t216;

    // 0x141d78115: mov r12, rdx
    r12 = v5531;

    // 0x141d78122: xor r10, rsi
    r10 = t217;

    // 0x141d78125: imul r10, rsi
    r10 = t218;

    // 0x141d78129: mov rdx, r10
    rdx = v5544;

    // 0x141d7812c: shr rdx, 0x3c
    rdx = t219;

    // 0x141d78130: mov r9, r10
    r9 = v5544;

    // 0x141d78135: shr r9, cl
    r9 = t220;

    // 0x141d78138: mov ecx, edx
    rcx = t221;

    // 0x141d7813a: shr r9, cl
    r9 = t222;

    // 0x141d7813d: movzx eax, r8b
    rax = t223;

    // 0x141d78141: and r12d, eax
    r12 = t224;

    // 0x141d78148: xor r9, r10
    r9 = t225;

    // 0x141d7814b: imul r9, rsi
    r9 = t226;

    // 0x141d7814f: xor r9, r11
    r9 = t227;

    // 0x141d78152: sub r9, r13
    r9 = t228;

    // 0x141d78155: sub r9, qword ptr [rbp - 0x88]
    r9 = t229;

    // 0x141d7815c: sub r9, r14
    r9 = t230;

    // 0x141d7815f: sub r9, r15
    r9 = t231;

    // 0x141d7816c: add rax, r9
    rax = t232;

    // 0x141d7816f: add rbx, qword ptr [rbp - 0x78]
    rbx = t233;

    // 0x141d78173: add rbx, qword ptr [rbp - 0x28]
    rbx = t234;

    // 0x141d78177: add rbx, qword ptr [rbp - 0x90]
    rbx = t235;

    // 0x141d7817e: add rbx, r15
    rbx = t236;

    // 0x141d7818b: add rcx, rbx
    rcx = t237;

    // 0x141d7818e: imul rax, r12
    rax = t238;

    // 0x141d78192: add rcx, rax
    rcx = t239;

    // 0x141d78199: mov r13, qword ptr [rbp - 0x20]
    r13 = v5025;

    // 0x141d7819d: or r13, qword ptr [rbp - 0x68]
    r13 = t240;

    // 0x141d781aa: mov r14, qword ptr [rbp - 0x10]
    r14 = v2932;

    // 0x141d781ae: mov ecx, r14d
    rcx = t241;

    // 0x141d781b1: and ecx, esi
    rcx = t242;

    // 0x141d781b9: mov eax, r14d
    rax = t243;

    // 0x141d781bc: and eax, r8d
    rax = t244;

    // 0x141d781bf: add eax, eax
    rax = t245;

    // 0x141d781c1: add r8d, r14d
    r8 = t246;

    // 0x141d781c4: and r8d, esi
    r8 = t247;

    // 0x141d781c7: neg eax
    rax = t248;

    // 0x141d781c9: lea edx, [r14 + rax]
    rdx = t249;

    // 0x141d781cd: add edx, 0x40986
    rdx = t250;

    // 0x141d781d3: and edx, esi
    rdx = t251;

    // 0x141d781d5: mov rdi, r14
    rdi = v5748;

    // 0x141d781d8: shr rdi, 0x15
    rdi = t252;

    // 0x141d781dc: mov ebx, edi
    rbx = t253;

    // 0x141d781de: and ebx, esi
    rbx = t254;

    // 0x141d781e0: mov r10, r14
    r10 = v5748;

    // 0x141d781e3: shr r10, 0x14
    r10 = t255;

    // 0x141d781e7: and r10d, 0x11f876
    r10 = t256;

    // 0x141d781f3: seta al
    rax = t257;

    // 0x141d781f9: adc edi, 0x8fc3b
    rdi = t258;

    // 0x141d781ff: mov ecx, edi
    rcx = t258;

    // 0x141d78201: sub ecx, r10d
    rcx = t259;

    // 0x141d78204: sub ecx, eax
    rcx = t260;

    // 0x141d78206: mov r12d, ecx
    r12 = t260;

    // 0x141d78209: shl rcx, 0x15
    rcx = t261;

    // 0x141d7820d: or rdx, rcx
    rdx = t262;

    // 0x141d78210: and r12d, esi
    r12 = t263;

    // 0x141d78213: mov r8, r14
    r8 = v5748;

    // 0x141d78216: shr r8, 0x2a
    r8 = t264;

    // 0x141d7821a: mov r9d, r8d
    r9 = t265;

    // 0x141d7821d: and r9d, esi
    r9 = t266;

    // 0x141d78220: mov rcx, r14
    rcx = v5748;

    // 0x141d78223: shr rcx, 0x29
    rcx = t267;

    // 0x141d78227: and ecx, 0x1d3dc0
    rcx = t268;

    // 0x141d7822d: and edi, esi
    rdi = t269;

    // 0x141d7822f: or r10d, eax
    r10 = t270;

    // 0x141d78232: neg r10d
    r10 = t271;

    // 0x141d7823f: sete r11b
    r11 = t272;

    // 0x141d78243: mov r15d, r11d
    r15 = t273;

    // 0x141d78246: and r15d, eax
    r15 = t274;

    // 0x141d7824f: seta r10b
    r10 = t275;

    // 0x141d78253: or r15d, r10d
    r15 = t276;

    // 0x141d78258: adc r8d, 0xe9ee0
    r8 = t277;

    // 0x141d7825f: mov edi, r8d
    rdi = t277;

    // 0x141d78262: sub edi, ecx
    rdi = t278;

    // 0x141d78264: sub edi, r15d
    rdi = t279;

    // 0x141d78267: mov ebx, edi
    rbx = t279;

    // 0x141d78269: shl rdi, 0x2a
    rdi = t280;

    // 0x141d78277: and rdx, r12
    rdx = t281;

    // 0x141d7827a: or rdx, rdi
    rdx = t282;

    // 0x141d7827d: and ebx, esi
    rbx = t283;

    // 0x141d7827f: shr r14, 0x3f
    r14 = t284;

    // 0x141d78283: and r8d, esi
    r8 = t285;

    // 0x141d78289: seta dil
    rdi = t286;

    // 0x141d7828d: xor dil, r14b
    rdi = t287;

    // 0x141d78293: seta bl
    rbx = t288;

    // 0x141d78296: and r11b, al
    r11 = t289;

    // 0x141d78299: or r10b, r11b
    r10 = t290;

    // 0x141d7829c: or r15d, ecx
    r15 = t291;

    // 0x141d7829f: neg r15d
    r15 = t292;

    // 0x141d782a9: sete al
    rax = t293;

    // 0x141d782ac: and al, r10b
    rax = t294;

    // 0x141d782af: or al, bl
    rax = t295;

    // 0x141d782b1: xor al, dil
    rax = t296;

    // 0x141d782b4: movzx eax, al
    rax = t297;

    // 0x141d782b7: shl rax, 0x3f
    rax = t298;

    // 0x141d782bb: btr rdx, 0x3f
    rdx = t299;

    // 0x141d782c0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2816;

    // 0x141d782c4: sub rdx, rdi
    rdx = t300;

    // 0x141d782c7: add rdx, rax
    rdx = t301;

    // 0x141d782ca: imul rdx, r13
    rdx = t302;

    // 0x141d782ce: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2977;

    // 0x141d782d2: sub rcx, rdi
    rcx = t303;

    // 0x141d782d5: lea rax, [rdx + rdi]
    rax = t304;

    // 0x141d782d9: sub rcx, rdx
    rcx = t305;

    // 0x141d782dc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5583;

    // 0x141d782e0: or rdx, qword ptr [rbp - 0x60]
    rdx = t306;

    // 0x141d782e8: imul rcx, rdx
    rcx = t307;

    // 0x141d782ec: add rcx, rax
    rcx = t308;

    // 0x141d782f8: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2964;

    // 0x141d782fc: mov rdx, rcx
    rdx = v6332;

    // 0x141d78310: mov r8, r15
    r8 = v6357;

    // 0x141d78322: add r8, rax
    r8 = v6370;

    // 0x141d7832c: mov r14, rdi
    r14 = v6393;

    // 0x141d78333: add r14, r8
    r14 = v6385;

    // 0x141d7836f: mov r13, rbx
    r13 = v6423;

    // 0x141d783c0: mov rax, qword ptr [rbp - 0x48]
    rax = v2964;

    // 0x141d783df: mov rcx, rbx
    rcx = v6423;

    // 0x141d78479: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3456;

    // 0x141d78480: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3621;

    // 0x141d78487: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3883;

    // 0x141d784b6: btr r10, 0x3f
    r10 = v6909;

    // 0x141d784bb: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2829;

    // 0x141d784c2: sub r10, rdx
    r10 = t309;

    // 0x141d784c5: add r10, rax
    r10 = v7056;

    // 0x141d784c8: mov r13, qword ptr [rbp - 0x28]
    r13 = v5728;

    // 0x141d784cc: imul r10, r13
    r10 = t310;

    // 0x141d784d0: mov r11, qword ptr [rbp - 0x80]
    r11 = v3257;

    // 0x141d784d4: mov rcx, r11
    rcx = v7078;

    // 0x141d784d7: sub rcx, rdx
    rcx = t311;

    // 0x141d784da: sub rcx, r10
    rcx = t312;

    // 0x141d784dd: mov r9, qword ptr [rbp - 0x10]
    r9 = v6289;

    // 0x141d784e1: imul rcx, r9
    rcx = t313;

    // 0x141d784e5: add rcx, r10
    rcx = t314;

    // 0x141d784e8: add rcx, rdx
    rcx = t315;

    // 0x141d78500: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2844;

    // 0x141d78507: sub rdx, rsi
    rdx = t316;

    // 0x141d78514: add rax, rdx
    rax = t317;

    // 0x141d78517: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4998;

    // 0x141d7851e: or r8, qword ptr [rbp - 0xa8]
    r8 = t318;

    // 0x141d78532: or r8, qword ptr [rbp - 0xb0]
    r8 = t319;

    // 0x141d78539: setne bl
    rbx = t320;

    // 0x141d7853c: or bl, dil
    rbx = t320;

    // 0x141d7853f: and bl, dl
    rbx = t321;

    // 0x141d78541: movzx edx, bl
    rdx = t322;

    // 0x141d78544: mov r8, r9
    r8 = v7098;

    // 0x141d78547: or rdx, r9
    rdx = t323;

    // 0x141d7854a: imul rdx, rax
    rdx = t324;

    // 0x141d7855b: mov rsi, r11
    rsi = v7078;

    // 0x141d7855e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3728;

    // 0x141d78565: sub rsi, rdi
    rsi = t325;

    // 0x141d78568: imul rsi, r9
    rsi = t326;

    // 0x141d7856c: add rsi, rdi
    rsi = t327;

    // 0x141d7856f: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3075;

    // 0x141d78576: mov r9, qword ptr [rbp - 0x48]
    r9 = v2964;

    // 0x141d7857a: sub rdi, r9
    rdi = v7253;

    // 0x141d7857d: imul rdi, r8
    rdi = t328;

    // 0x141d78581: mov r11, r8
    r11 = v7206;

    // 0x141d78584: add rdi, r9
    rdi = v7265;

    // 0x141d78587: mov r10, rdi
    r10 = v7271;

    // 0x141d7858a: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4428;

    // 0x141d78591: or r15, qword ptr [rbp - 0xc8]
    r15 = t329;

    // 0x141d78598: add rdx, rax
    rdx = t330;

    // 0x141d785a9: mov r9, qword ptr [rbp - 0x58]
    r9 = v2992;

    // 0x141d785ad: imul r8, r9
    r8 = t331;

    // 0x141d785b7: or r15, qword ptr [rbp - 0xd0]
    r15 = t332;

    // 0x141d785be: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x141d785c5: mov r15, qword ptr [rbp - 0x18]
    r15 = v5707;

    // 0x141d785cd: mov r15, qword ptr [rbp - 0x40]
    r15 = v6311;

    // 0x141d785f0: setne cl
    rcx = t333;

    // 0x141d785f3: or cl, bl
    rcx = t333;

    // 0x141d785f5: and cl, r14b
    rcx = t334;

    // 0x141d785f8: movzx ecx, cl
    rcx = t335;

    // 0x141d785fb: or rcx, r13
    rcx = t336;

    // 0x141d785fe: imul rcx, r9
    rcx = t337;

    // 0x141d78610: imul rsi, rcx
    rsi = t338;

    // 0x141d78614: add rsi, r8
    rsi = t339;

    // 0x141d78617: imul r9, rdx
    r9 = t340;

    // 0x141d7861b: imul rcx, rdi
    rcx = t341;

    // 0x141d7861f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3257;

    // 0x141d78623: add r9, rdx
    r9 = v7443;

    // 0x141d78626: add r9, rcx
    r9 = t342;

    // 0x141d78629: imul r9, r11
    r9 = t343;

    // 0x141d7862d: add r9, rsi
    r9 = t344;

    // 0x141d78638: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3005;

    // 0x141d7863f: sub rax, rcx
    rax = t345;

    // 0x141d78642: imul rax, r13
    rax = t346;

    // 0x141d78646: sub rdx, rcx
    rdx = t347;

    // 0x141d78649: add rcx, rax
    rcx = t348;

    // 0x141d7864c: sub rdx, rax
    rdx = t349;

    // 0x141d7864f: imul rdx, r11
    rdx = t350;

    // 0x141d78653: add rdx, rcx
    rdx = t351;

    // 0x141d7866c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2803;

    // 0x141d78680: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4305;

    // 0x141d78687: imul rcx, rdi
    rcx = v7574;

    // 0x141d7868e: mov rsi, rdx
    rsi = v7588;

    // 0x141d7869e: add rdx, qword ptr [rbp - 0xd8]
    rdx = t352;

    // 0x141d786b5: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4455;

    // 0x141d786bc: imul rdx, r9
    rdx = t353;

    // 0x141d786c0: add rax, rdx
    rax = t354;

    // 0x141d786d5: mov r8, qword ptr [rbp - 0x110]
    r8 = v2949;

    // 0x141d786df: add rax, qword ptr [rbp - 0x78]
    rax = t355;

    // 0x141d786eb: or r9, rdi
    r9 = t356;

    // 0x141d786f8: imul rax, r9
    rax = t357;

    // 0x141d78706: imul r9, rcx
    r9 = t358;

    // 0x141d78714: add rcx, r9
    rcx = t359;

    // 0x141d78717: imul rcx, qword ptr [rbp - 0x68]
    rcx = v7711;

    // 0x141d7871c: sub r9, rcx
    r9 = t360;

    // 0x141d78729: lea rsi, [r9 + rdx]
    rsi = t361;

    // 0x141d7872d: imul rsi, qword ptr [rbp - 0x20]
    rsi = t362;

    // 0x141d78732: sub r9, rsi
    r9 = t363;

    // 0x141d7873f: add rdi, r9
    rdi = t364;

    // 0x141d78742: imul rdi, qword ptr [rbp - 0x60]
    rdi = v7749;

    // 0x141d78747: sub r9, rdi
    r9 = t365;

    // 0x141d7874a: add r9, rdx
    r9 = t366;

    // 0x141d7874d: imul r9, qword ptr [rbp - 0x50]
    r9 = t367;

    // 0x141d78752: add rax, r8
    rax = t368;

    // 0x141d78755: add rax, rcx
    rax = t369;

    // 0x141d78758: add rax, rsi
    rax = t370;

    // 0x141d7875b: add rax, rdi
    rax = t371;

    // 0x141d7875e: add rax, r9
    rax = t372;

    // 0x141d7876b: add rcx, rax
    rcx = t373;

    // 0x141d7876e: add rcx, qword ptr [rbp - 0x18]
    rcx = t374;

    // 0x141d78779: pop rbp
    rbp = v2057;

    // 0x1404916e6: mov rsp, r12
    rsp = v7324;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7339;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7112;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7290;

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
    r9 = v7245;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7279;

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
    rdi = v7473;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7534;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404916f6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t375;
    *(uint8_t*)0x7fff001fee4e = t376;
    *(uint8_t*)0x7fff001fee4d = t377;
    *(uint8_t*)0x7fff001fee4c = t378;
    *(uint8_t*)0x7fff001fee4b = t379;
    *(uint8_t*)0x7fff001fee4a = t380;
    *(uint8_t*)0x7fff001fee49 = t381;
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
    *(uint8_t*)0x7fff001fee77 = t382;
    *(uint8_t*)0x7fff001fee76 = t383;
    *(uint8_t*)0x7fff001fee75 = t384;
    *(uint8_t*)0x7fff001fee74 = t385;
    *(uint8_t*)0x7fff001fee73 = t386;
    *(uint8_t*)0x7fff001fee72 = t387;
    *(uint8_t*)0x7fff001fee71 = t388;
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
    *(uint8_t*)0x7fff001fee97 = t389;
    *(uint8_t*)0x7fff001fee96 = t390;
    *(uint8_t*)0x7fff001fee95 = t391;
    *(uint8_t*)0x7fff001fee94 = t392;
    *(uint8_t*)0x7fff001fee93 = t393;
    *(uint8_t*)0x7fff001fee92 = t394;
    *(uint8_t*)0x7fff001fee91 = t395;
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
    *(uint8_t*)0x7fff001feecf = t396;
    *(uint8_t*)0x7fff001feece = t397;
    *(uint8_t*)0x7fff001feecd = t398;
    *(uint8_t*)0x7fff001feecc = t399;
    *(uint8_t*)0x7fff001feecb = t400;
    *(uint8_t*)0x7fff001feeca = t401;
    *(uint8_t*)0x7fff001feec9 = t402;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t403;
    *(uint8_t*)0x7fff001fee26 = t404;
    *(uint8_t*)0x7fff001fee25 = t405;
    *(uint8_t*)0x7fff001fee24 = t406;
    *(uint8_t*)0x7fff001fee23 = t407;
    *(uint8_t*)0x7fff001fee22 = t408;
    *(uint8_t*)0x7fff001fee21 = t409;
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
    *(uint8_t*)0x7fff001fef2f = t410;
    *(uint8_t*)0x7fff001fef2e = t411;
    *(uint8_t*)0x7fff001fef2d = t412;
    *(uint8_t*)0x7fff001fef2c = t413;
    *(uint8_t*)0x7fff001fef2b = t414;
    *(uint8_t*)0x7fff001fef2a = t415;
    *(uint8_t*)0x7fff001fef29 = t416;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t417;
    *(uint8_t*)0x7fff001fef3e = t418;
    *(uint8_t*)0x7fff001fef3d = t419;
    *(uint8_t*)0x7fff001fef3c = t420;
    *(uint8_t*)0x7fff001fef3b = t421;
    *(uint8_t*)0x7fff001fef3a = t422;
    *(uint8_t*)0x7fff001fef39 = t423;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t424;
    *(uint8_t*)0x7fff001fef46 = t425;
    *(uint8_t*)0x7fff001fef45 = t426;
    *(uint8_t*)0x7fff001fef44 = t427;
    *(uint8_t*)0x7fff001fef43 = t428;
    *(uint8_t*)0x7fff001fef42 = t429;
    *(uint8_t*)0x7fff001fef41 = t430;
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
    *(uint8_t*)0x7fff001fef67 = t431;
    *(uint8_t*)0x7fff001fef66 = t432;
    *(uint8_t*)0x7fff001fef65 = t433;
    *(uint8_t*)0x7fff001fef64 = t434;
    *(uint8_t*)0x7fff001fef63 = t435;
    *(uint8_t*)0x7fff001fef62 = t436;
    *(uint8_t*)0x7fff001fef61 = t437;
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
    *(uint8_t*)0x7fff001fef97 = t438;
    *(uint8_t*)0x7fff001fef96 = t439;
    *(uint8_t*)0x7fff001fef95 = t440;
    *(uint8_t*)0x7fff001fef94 = t441;
    *(uint8_t*)0x7fff001fef93 = t442;
    *(uint8_t*)0x7fff001fef92 = t443;
    *(uint8_t*)0x7fff001fef91 = t444;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t445;
    *(uint8_t*)0x7fff001fef9e = t446;
    *(uint8_t*)0x7fff001fef9d = t447;
    *(uint8_t*)0x7fff001fef9c = t448;
    *(uint8_t*)0x7fff001fef9b = t449;
    *(uint8_t*)0x7fff001fef9a = t450;
    *(uint8_t*)0x7fff001fef99 = t451;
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
    *(uint8_t*)0x7fff001fefb7 = t452;
    *(uint8_t*)0x7fff001fefb6 = t453;
    *(uint8_t*)0x7fff001fefb5 = t454;
    *(uint8_t*)0x7fff001fefb4 = t455;
    *(uint8_t*)0x7fff001fefb3 = t456;
    *(uint8_t*)0x7fff001fefb2 = t457;
    *(uint8_t*)0x7fff001fefb1 = t458;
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

    // 0x14047eb16: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a88390: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a883a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d777e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t431;
    *(uint8_t*)0x7fff001fee36 = t432;
    *(uint8_t*)0x7fff001fee35 = t433;
    *(uint8_t*)0x7fff001fee34 = t434;
    *(uint8_t*)0x7fff001fee33 = t435;
    *(uint8_t*)0x7fff001fee32 = t436;
    *(uint8_t*)0x7fff001fee31 = t437;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d777ee: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x141d777f9: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x6e;
    *(uint8_t*)0x7fff001fedc6 = 0xbe;
    *(uint8_t*)0x7fff001fedc5 = 0x71;
    *(uint8_t*)0x7fff001fedc4 = 0x21;
    *(uint8_t*)0x7fff001fedc3 = 0x9a;
    *(uint8_t*)0x7fff001fedc2 = 0xe6;
    *(uint8_t*)0x7fff001fedc1 = 0x49;
    *(uint64_t*)0x7fff001fedc0 = v2803;

    // 0x141d77802: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t459;
    *(uint8_t*)0x7fff001fee06 = t460;
    *(uint8_t*)0x7fff001fee05 = t461;
    *(uint8_t*)0x7fff001fee04 = t462;
    *(uint8_t*)0x7fff001fee03 = t463;
    *(uint8_t*)0x7fff001fee02 = t464;
    *(uint8_t*)0x7fff001fee01 = t465;
    *(uint64_t*)0x7fff001fee00 = v2816;

    // 0x141d7780b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t466;
    *(uint8_t*)0x7fff001fed16 = t467;
    *(uint8_t*)0x7fff001fed15 = t468;
    *(uint8_t*)0x7fff001fed14 = t469;
    *(uint8_t*)0x7fff001fed13 = t470;
    *(uint8_t*)0x7fff001fed12 = t471;
    *(uint8_t*)0x7fff001fed11 = t472;
    *(uint64_t*)0x7fff001fed10 = v2829;

    // 0x141d7781c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t473;
    *(uint8_t*)0x7fff001fed0e = t474;
    *(uint8_t*)0x7fff001fed0d = t475;
    *(uint8_t*)0x7fff001fed0c = t476;
    *(uint8_t*)0x7fff001fed0b = t477;
    *(uint8_t*)0x7fff001fed0a = t478;
    *(uint8_t*)0x7fff001fed09 = t479;
    *(uint64_t*)0x7fff001fed08 = v2844;

    // 0x141d77840: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x200e861c5085b73a;

    // 0x141d77861: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v2857;

    // 0x141d77883: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v2932;

    // 0x141d77893: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v2949;

    // 0x141d778aa: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2964;

    // 0x141d778b6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t487;
    *(uint8_t*)0x7fff001fedf6 = t488;
    *(uint8_t*)0x7fff001fedf5 = t489;
    *(uint8_t*)0x7fff001fedf4 = t490;
    *(uint8_t*)0x7fff001fedf3 = t491;
    *(uint8_t*)0x7fff001fedf2 = t492;
    *(uint8_t*)0x7fff001fedf1 = t493;
    *(uint64_t*)0x7fff001fedf0 = v2977;

    // 0x141d778ca: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t494;
    *(uint8_t*)0x7fff001fedde = t495;
    *(uint8_t*)0x7fff001feddd = t496;
    *(uint8_t*)0x7fff001feddc = t497;
    *(uint8_t*)0x7fff001feddb = t498;
    *(uint8_t*)0x7fff001fedda = t499;
    *(uint8_t*)0x7fff001fedd9 = t500;
    *(uint64_t*)0x7fff001fedd8 = v2992;

    // 0x141d778d6: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t501;
    *(uint8_t*)0x7fff001fed06 = t502;
    *(uint8_t*)0x7fff001fed05 = t503;
    *(uint8_t*)0x7fff001fed04 = t504;
    *(uint8_t*)0x7fff001fed03 = t505;
    *(uint8_t*)0x7fff001fed02 = t506;
    *(uint8_t*)0x7fff001fed01 = t507;
    *(uint64_t*)0x7fff001fed00 = v3005;

    // 0x141d778dd: mov qword ptr [rsi + r11], rdx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x60;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x4;
    *(uint64_t*)0x7fff001ff040 = v2842;

    // 0x141d7791b: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v3075;

    // 0x141d77926: mov qword ptr [rsi + r11], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v3075;

    // 0x141d77959: mov dword ptr [rsi + r11], edx
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x1;
    *(uint8_t*)0x7fff001ff048 = 0x24;
    *(uint32_t*)0x7fff001ff048 = 0x124;

    // 0x141d7798c: mov dword ptr [rsi + r11], edx
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint8_t*)0x7fff001ff038 = 0x0;
    *(uint32_t*)0x7fff001ff038 = 0x0;

    // 0x141d779c7: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3257;

    // 0x141d779cf: mov qword ptr [rsi + r11], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3257;

    // 0x141d77a02: mov dword ptr [rsi + r11], edx
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x41;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x410000;

    // 0x141d77a1a: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x8a78c028be7458bb;

    // 0x141d77a1d: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x141d77a2d: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x8a78c028be7458bc;

    // 0x141d77a37: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3391;

    // 0x141d77a73: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0xe5;
    *(uint8_t*)0x7fff001fed36 = 0xa4;
    *(uint8_t*)0x7fff001fed35 = 0xbd;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0xce;
    *(uint8_t*)0x7fff001fed32 = 0x2e;
    *(uint8_t*)0x7fff001fed31 = 0x9c;
    *(uint64_t*)0x7fff001fed30 = v3456;

    // 0x141d77ae6: mov ecx, edx
    *(bytes<0>*)<sym> = t508;

    // 0x141d77af2: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3358;

    // 0x141d77af9: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3621;

    // 0x141d77b2a: mov ecx, edx
    *(bytes<0>*)<sym> = t509;

    // 0x141d77b6c: mov ecx, edx
    *(bytes<0>*)<sym> = t510;

    // 0x141d77b98: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t511;
    *(uint8_t*)0x7fff001fed46 = t512;
    *(uint8_t*)0x7fff001fed45 = t513;
    *(uint8_t*)0x7fff001fed44 = t514;
    *(uint8_t*)0x7fff001fed43 = t515;
    *(uint8_t*)0x7fff001fed42 = t516;
    *(uint8_t*)0x7fff001fed41 = t517;
    *(uint64_t*)0x7fff001fed40 = v3728;

    // 0x141d77bb5: mov ecx, edx
    *(bytes<0>*)<sym> = t518;

    // 0x141d77bd5: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x1a;
    *(uint8_t*)0x7fff001fed56 = 0x5b;
    *(uint8_t*)0x7fff001fed55 = 0xc2;
    *(uint8_t*)0x7fff001fed54 = 0xfd;
    *(uint8_t*)0x7fff001fed53 = 0x31;
    *(uint8_t*)0x7fff001fed52 = 0xf1;
    *(uint8_t*)0x7fff001fed51 = 0x53;
    *(uint64_t*)0x7fff001fed50 = v3883;

    // 0x141d77c09: mov ecx, edx
    *(bytes<0>*)<sym> = t519;

    // 0x141d77c25: cmp r11, rax
    *(bytes<0>*)<sym> = t520;

    // 0x141d77c2c: and r13d, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x141d77c3d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xce230ac6df8b4091;

    // 0x141d77c40: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x141d77c50: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xce230ac6df8b4092;

    // 0x141d77c84: mov ecx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x141d77cb6: mov ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x141d77cd5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t524;
    *(uint8_t*)0x7fff001fed66 = t525;
    *(uint8_t*)0x7fff001fed65 = t526;
    *(uint8_t*)0x7fff001fed64 = t527;
    *(uint8_t*)0x7fff001fed63 = t528;
    *(uint8_t*)0x7fff001fed62 = t529;
    *(uint8_t*)0x7fff001fed61 = t530;
    *(uint64_t*)0x7fff001fed60 = v4183;

    // 0x141d77cff: mov ecx, edx
    *(bytes<0>*)<sym> = t531;

    // 0x141d77d1e: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t532;
    *(uint8_t*)0x7fff001fed6e = t533;
    *(uint8_t*)0x7fff001fed6d = t534;
    *(uint8_t*)0x7fff001fed6c = t535;
    *(uint8_t*)0x7fff001fed6b = t536;
    *(uint8_t*)0x7fff001fed6a = t537;
    *(uint8_t*)0x7fff001fed69 = t538;
    *(uint64_t*)0x7fff001fed68 = v4268;

    // 0x141d77d2a: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xd4;

    // 0x141d77d34: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4305;

    // 0x141d77d80: mov ecx, edx
    *(bytes<0>*)<sym> = t539;

    // 0x141d77d9f: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t540;
    *(uint8_t*)0x7fff001fed76 = t541;
    *(uint8_t*)0x7fff001fed75 = t542;
    *(uint8_t*)0x7fff001fed74 = t543;
    *(uint8_t*)0x7fff001fed73 = t544;
    *(uint8_t*)0x7fff001fed72 = t545;
    *(uint8_t*)0x7fff001fed71 = t546;
    *(uint64_t*)0x7fff001fed70 = v4428;

    // 0x141d77dae: movzx ecx, dil
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x141d77db2: and edx, ecx
    *(bytes<0>*)<sym> = t549;

    // 0x141d77db7: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t550;
    *(uint8_t*)0x7fff001fed7e = t551;
    *(uint8_t*)0x7fff001fed7d = t552;
    *(uint8_t*)0x7fff001fed7c = t553;
    *(uint8_t*)0x7fff001fed7b = t554;
    *(uint8_t*)0x7fff001fed7a = t555;
    *(uint8_t*)0x7fff001fed79 = t556;
    *(uint64_t*)0x7fff001fed78 = v4455;

    // 0x141d77de1: mov ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x141d77df0: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t558;
    *(uint8_t*)0x7fff001fed5e = t559;
    *(uint8_t*)0x7fff001fed5d = t560;
    *(uint8_t*)0x7fff001fed5c = t561;
    *(uint8_t*)0x7fff001fed5b = t562;
    *(uint8_t*)0x7fff001fed5a = t563;
    *(uint8_t*)0x7fff001fed59 = t564;
    *(uint64_t*)0x7fff001fed58 = v4531;

    // 0x141d77dfe: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t565;
    *(uint8_t*)0x7fff001fedbe = t566;
    *(uint8_t*)0x7fff001fedbd = t567;
    *(uint8_t*)0x7fff001fedbc = t568;
    *(uint8_t*)0x7fff001fedbb = t569;
    *(uint8_t*)0x7fff001fedba = t570;
    *(uint8_t*)0x7fff001fedb9 = t571;
    *(uint64_t*)0x7fff001fedb8 = v4551;

    // 0x141d77e26: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xf9;
    *(uint8_t*)0x7fff001fedfe = 0xf;
    *(uint8_t*)0x7fff001fedfd = 0x9b;
    *(uint8_t*)0x7fff001fedfc = 0xdd;
    *(uint8_t*)0x7fff001fedfb = 0xcf;
    *(uint8_t*)0x7fff001fedfa = 0xc6;
    *(uint8_t*)0x7fff001fedf9 = 0x4c;
    *(uint64_t*)0x7fff001fedf8 = v4303;

    // 0x141d77e38: mov ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x141d77e74: mov ecx, edx
    *(bytes<0>*)<sym> = t573;

    // 0x141d77e93: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t574;
    *(uint8_t*)0x7fff001fed8e = t575;
    *(uint8_t*)0x7fff001fed8d = t576;
    *(uint8_t*)0x7fff001fed8c = t577;
    *(uint8_t*)0x7fff001fed8b = t578;
    *(uint8_t*)0x7fff001fed8a = t579;
    *(uint8_t*)0x7fff001fed89 = t580;
    *(uint64_t*)0x7fff001fed88 = v4747;

    // 0x141d77ebd: mov ecx, edx
    *(bytes<0>*)<sym> = t581;

    // 0x141d77edc: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t582;
    *(uint8_t*)0x7fff001fed86 = t583;
    *(uint8_t*)0x7fff001fed85 = t584;
    *(uint8_t*)0x7fff001fed84 = t585;
    *(uint8_t*)0x7fff001fed83 = t586;
    *(uint8_t*)0x7fff001fed82 = t587;
    *(uint8_t*)0x7fff001fed81 = t588;
    *(uint64_t*)0x7fff001fed80 = v4832;

    // 0x141d77ee7: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t589;
    *(uint8_t*)0x7fff001fee0e = t590;
    *(uint8_t*)0x7fff001fee0d = t591;
    *(uint8_t*)0x7fff001fee0c = t592;
    *(uint8_t*)0x7fff001fee0b = t593;
    *(uint8_t*)0x7fff001fee0a = t594;
    *(uint8_t*)0x7fff001fee09 = t595;
    *(uint64_t*)0x7fff001fee08 = v4852;

    // 0x141d77f07: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4896;

    // 0x141d77f42: mov ecx, edx
    *(bytes<0>*)<sym> = t596;

    // 0x141d77f5e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t597;
    *(uint8_t*)0x7fff001fed96 = t598;
    *(uint8_t*)0x7fff001fed95 = t599;
    *(uint8_t*)0x7fff001fed94 = t600;
    *(uint8_t*)0x7fff001fed93 = t601;
    *(uint8_t*)0x7fff001fed92 = t602;
    *(uint8_t*)0x7fff001fed91 = t603;
    *(uint64_t*)0x7fff001fed90 = v4998;

    // 0x141d77f6d: movzx ecx, r8b
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x141d77f71: and edx, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x141d77f76: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t607;
    *(uint8_t*)0x7fff001fee16 = t608;
    *(uint8_t*)0x7fff001fee15 = t609;
    *(uint8_t*)0x7fff001fee14 = t610;
    *(uint8_t*)0x7fff001fee13 = t611;
    *(uint8_t*)0x7fff001fee12 = t612;
    *(uint8_t*)0x7fff001fee11 = t613;
    *(uint64_t*)0x7fff001fee10 = v5025;

    // 0x141d77f9d: mov ecx, edx
    *(bytes<0>*)<sym> = t614;

    // 0x141d77faf: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t615;
    *(uint8_t*)0x7fff001fedae = t616;
    *(uint8_t*)0x7fff001fedad = t617;
    *(uint8_t*)0x7fff001fedac = t618;
    *(uint8_t*)0x7fff001fedab = t619;
    *(uint8_t*)0x7fff001fedaa = t620;
    *(uint8_t*)0x7fff001feda9 = t621;
    *(uint64_t*)0x7fff001feda8 = v4913;

    // 0x141d77ff8: mov ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x141d78005: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t623;
    *(uint8_t*)0x7fff001feda6 = t624;
    *(uint8_t*)0x7fff001feda5 = t625;
    *(uint8_t*)0x7fff001feda4 = t626;
    *(uint8_t*)0x7fff001feda3 = t627;
    *(uint8_t*)0x7fff001feda2 = t628;
    *(uint8_t*)0x7fff001feda1 = t629;
    *(uint64_t*)0x7fff001feda0 = v5215;

    // 0x141d7803f: mov ecx, esi
    *(bytes<0>*)<sym> = t630;

    // 0x141d78085: mov ecx, edx
    *(bytes<0>*)<sym> = t631;

    // 0x141d780bc: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5416;

    // 0x141d780f1: mov ecx, edx
    *(bytes<0>*)<sym> = t632;

    // 0x141d7810f: cmp r9, rcx
    *(bytes<0>*)<sym> = t633;

    // 0x141d78138: mov ecx, edx
    *(bytes<0>*)<sym> = t634;

    // 0x141d7813d: movzx eax, r8b
    *(bytes<0>*)<sym> = t635;
    *(bytes<0>*)<sym> = t636;

    // 0x141d78141: and r12d, eax
    *(bytes<0>*)<sym> = t637;

    // 0x141d78144: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = t638;
    *(uint8_t*)0x7fff001fede6 = t639;
    *(uint8_t*)0x7fff001fede5 = t640;
    *(uint8_t*)0x7fff001fede4 = t641;
    *(uint8_t*)0x7fff001fede3 = t642;
    *(uint8_t*)0x7fff001fede2 = t643;
    *(uint8_t*)0x7fff001fede1 = t644;
    *(uint64_t*)0x7fff001fede0 = v5583;

    // 0x141d78195: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t645;
    *(uint8_t*)0x7fff001fee1e = t646;
    *(uint8_t*)0x7fff001fee1d = t647;
    *(uint8_t*)0x7fff001fee1c = t648;
    *(uint8_t*)0x7fff001fee1b = t649;
    *(uint8_t*)0x7fff001fee1a = t650;
    *(uint8_t*)0x7fff001fee19 = t651;
    *(uint64_t*)0x7fff001fee18 = v5707;

    // 0x141d781a1: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t652;
    *(uint8_t*)0x7fff001fee0e = t653;
    *(uint8_t*)0x7fff001fee0d = t654;
    *(uint8_t*)0x7fff001fee0c = t655;
    *(uint8_t*)0x7fff001fee0b = t656;
    *(uint8_t*)0x7fff001fee0a = t657;
    *(uint8_t*)0x7fff001fee09 = t658;
    *(uint64_t*)0x7fff001fee08 = v5728;

    // 0x141d781ae: mov ecx, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x141d781b1: and ecx, esi
    *(bytes<0>*)<sym> = t660;

    // 0x141d781b9: mov eax, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x141d781bc: and eax, r8d
    *(bytes<0>*)<sym> = t661;

    // 0x141d781bf: add eax, eax
    *(bytes<0>*)<sym> = t662;

    // 0x141d781c1: add r8d, r14d
    *(bytes<0>*)<sym> = t663;

    // 0x141d781c4: and r8d, esi
    *(bytes<0>*)<sym> = t664;

    // 0x141d781c7: neg eax
    *(bytes<0>*)<sym> = t665;

    // 0x141d781c9: lea edx, [r14 + rax]
    *(bytes<0>*)<sym> = t666;

    // 0x141d781cd: add edx, 0x40986
    *(bytes<0>*)<sym> = t667;

    // 0x141d781d3: and edx, esi
    *(bytes<0>*)<sym> = t668;

    // 0x141d781dc: mov ebx, edi
    *(bytes<0>*)<sym> = t669;

    // 0x141d781de: and ebx, esi
    *(bytes<0>*)<sym> = t670;

    // 0x141d781e7: and r10d, 0x11f876
    *(bytes<0>*)<sym> = t671;

    // 0x141d781f0: cmp edx, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x141d781f6: cmp r8d, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x141d781f9: adc edi, 0x8fc3b
    *(bytes<0>*)<sym> = t674;

    // 0x141d78201: sub ecx, r10d
    *(bytes<0>*)<sym> = t675;

    // 0x141d78204: sub ecx, eax
    *(bytes<0>*)<sym> = t676;

    // 0x141d78210: and r12d, esi
    *(bytes<0>*)<sym> = t677;

    // 0x141d7821a: mov r9d, r8d
    *(bytes<0>*)<sym> = t678;

    // 0x141d7821d: and r9d, esi
    *(bytes<0>*)<sym> = t679;

    // 0x141d78227: and ecx, 0x1d3dc0
    *(bytes<0>*)<sym> = t680;

    // 0x141d7822d: and edi, esi
    *(bytes<0>*)<sym> = t681;

    // 0x141d7822f: or r10d, eax
    *(bytes<0>*)<sym> = t682;

    // 0x141d78232: neg r10d
    *(bytes<0>*)<sym> = t683;

    // 0x141d78238: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = t684;

    // 0x141d78243: mov r15d, r11d
    *(bytes<0>*)<sym> = t685;

    // 0x141d78246: and r15d, eax
    *(bytes<0>*)<sym> = t686;

    // 0x141d7824c: cmp r12d, edi
    *(bytes<0>*)<sym> = t687;

    // 0x141d78253: or r15d, r10d
    *(bytes<0>*)<sym> = t688;

    // 0x141d78256: cmp edi, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x141d78258: adc r8d, 0xe9ee0
    *(bytes<0>*)<sym> = t690;

    // 0x141d78262: sub edi, ecx
    *(bytes<0>*)<sym> = t691;

    // 0x141d78264: sub edi, r15d
    *(bytes<0>*)<sym> = t692;

    // 0x141d7827d: and ebx, esi
    *(bytes<0>*)<sym> = t693;

    // 0x141d78283: and r8d, esi
    *(bytes<0>*)<sym> = t694;

    // 0x141d78286: cmp r9d, r8d
    *(bytes<0>*)<sym> = t695;

    // 0x141d78290: cmp ebx, r8d
    *(bytes<0>*)<sym> = t696;

    // 0x141d7829c: or r15d, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x141d7829f: neg r15d
    *(bytes<0>*)<sym> = t698;

    // 0x141d782a2: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = t699;

    // 0x141d782b4: movzx eax, al
    *(bytes<0>*)<sym> = t700;
    *(bytes<0>*)<sym> = t701;

    // 0x141d782e4: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t702;
    *(uint8_t*)0x7fff001fee26 = t703;
    *(uint8_t*)0x7fff001fee25 = t704;
    *(uint8_t*)0x7fff001fee24 = t705;
    *(uint8_t*)0x7fff001fee23 = t706;
    *(uint8_t*)0x7fff001fee22 = t707;
    *(uint8_t*)0x7fff001fee21 = t708;
    *(uint64_t*)0x7fff001fee20 = v6289;

    // 0x141d782ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t709;
    *(uint8_t*)0x7fff001fedf6 = t710;
    *(uint8_t*)0x7fff001fedf5 = t711;
    *(uint8_t*)0x7fff001fedf4 = t712;
    *(uint8_t*)0x7fff001fedf3 = t713;
    *(uint8_t*)0x7fff001fedf2 = t714;
    *(uint8_t*)0x7fff001fedf1 = t715;
    *(uint64_t*)0x7fff001fedf0 = v6311;

    // 0x141d7831e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6370;

    // 0x141d7838a: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d78391: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfe44c;

    // 0x141d783e8: cmp qword ptr [rbp - 0x30], r8
    *(bytes<0>*)<sym> = v6370;

    // 0x141d783ef: cmp rbx, r8
    *(bytes<0>*)<sym> = v6423;

    // 0x141d78400: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x5af97;

    // 0x141d78423: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d78436: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7846b: cmp edx, r9d
    *(bytes<0>*)<sym> = 0xffe3a7af;

    // 0x141d78473: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d7848e: mov qword ptr [r9 + rdx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6968;

    // 0x141d7849e: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d78541: movzx edx, bl
    *(bytes<0>*)<sym> = t716;
    *(bytes<0>*)<sym> = t717;

    // 0x141d785c9: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t718;
    *(uint8_t*)0x7fff001fee46 = t719;
    *(uint8_t*)0x7fff001fee45 = t720;
    *(uint8_t*)0x7fff001fee44 = t721;
    *(uint8_t*)0x7fff001fee43 = t722;
    *(uint8_t*)0x7fff001fee42 = t723;
    *(uint8_t*)0x7fff001fee41 = t724;
    *(uint64_t*)0x7fff001fee40 = v7326;

    // 0x141d785d1: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t725;
    *(uint8_t*)0x7fff001fee4e = t726;
    *(uint8_t*)0x7fff001fee4d = t727;
    *(uint8_t*)0x7fff001fee4c = t728;
    *(uint8_t*)0x7fff001fee4b = t729;
    *(uint8_t*)0x7fff001fee4a = t730;
    *(uint8_t*)0x7fff001fee49 = t731;
    *(uint64_t*)0x7fff001fee48 = v7339;

    // 0x141d785d6: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t732;
    *(uint8_t*)0x7fff001fee76 = t733;
    *(uint8_t*)0x7fff001fee75 = t734;
    *(uint8_t*)0x7fff001fee74 = t735;
    *(uint8_t*)0x7fff001fee73 = t736;
    *(uint8_t*)0x7fff001fee72 = t737;
    *(uint8_t*)0x7fff001fee71 = t738;
    *(uint64_t*)0x7fff001fee70 = v7112;

    // 0x141d785db: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t739;
    *(uint8_t*)0x7fff001fee96 = t740;
    *(uint8_t*)0x7fff001fee95 = t741;
    *(uint8_t*)0x7fff001fee94 = t742;
    *(uint8_t*)0x7fff001fee93 = t743;
    *(uint8_t*)0x7fff001fee92 = t744;
    *(uint8_t*)0x7fff001fee91 = t745;
    *(uint64_t*)0x7fff001fee90 = v7290;

    // 0x141d785e0: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t746;
    *(uint8_t*)0x7fff001fef2e = t747;
    *(uint8_t*)0x7fff001fef2d = t748;
    *(uint8_t*)0x7fff001fef2c = t749;
    *(uint8_t*)0x7fff001fef2b = t750;
    *(uint8_t*)0x7fff001fef2a = t751;
    *(uint8_t*)0x7fff001fef29 = t752;
    *(uint64_t*)0x7fff001fef28 = v7245;

    // 0x141d785e8: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t753;
    *(uint8_t*)0x7fff001fef36 = t754;
    *(uint8_t*)0x7fff001fef35 = t755;
    *(uint8_t*)0x7fff001fef34 = t756;
    *(uint8_t*)0x7fff001fef33 = t757;
    *(uint8_t*)0x7fff001fef32 = t758;
    *(uint8_t*)0x7fff001fef31 = t759;
    *(uint64_t*)0x7fff001fef30 = v7279;

    // 0x141d785f8: movzx ecx, cl
    *(bytes<0>*)<sym> = t760;
    *(bytes<0>*)<sym> = t761;

    // 0x141d78630: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t762;
    *(uint8_t*)0x7fff001fef9e = t763;
    *(uint8_t*)0x7fff001fef9d = t764;
    *(uint8_t*)0x7fff001fef9c = t765;
    *(uint8_t*)0x7fff001fef9b = t766;
    *(uint8_t*)0x7fff001fef9a = t767;
    *(uint8_t*)0x7fff001fef99 = t768;
    *(uint64_t*)0x7fff001fef98 = v7473;

    // 0x141d78656: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t769;
    *(uint8_t*)0x7fff001fefb6 = t770;
    *(uint8_t*)0x7fff001fefb5 = t771;
    *(uint8_t*)0x7fff001fefb4 = t772;
    *(uint8_t*)0x7fff001fefb3 = t773;
    *(uint8_t*)0x7fff001fefb2 = t774;
    *(uint8_t*)0x7fff001fefb1 = t775;
    *(uint64_t*)0x7fff001fefb0 = v7534;

    // 0x141d786c3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t776;
    *(uint8_t*)0x7fff001fefde = t777;
    *(uint8_t*)0x7fff001fefdd = t778;
    *(uint8_t*)0x7fff001fefdc = t779;
    *(uint8_t*)0x7fff001fefdb = t780;
    *(uint8_t*)0x7fff001fefda = t781;
    *(uint8_t*)0x7fff001fefd9 = t782;
    *(uint64_t*)0x7fff001fefd8 = v7640;

    // 0x141d786e3: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t783;
    *(uint8_t*)0x7fff001fefe6 = t784;
    *(uint8_t*)0x7fff001fefe5 = t785;
    *(uint8_t*)0x7fff001fefe4 = t786;
    *(uint8_t*)0x7fff001fefe3 = t787;
    *(uint8_t*)0x7fff001fefe2 = t788;
    *(uint8_t*)0x7fff001fefe1 = t789;
    *(uint64_t*)0x7fff001fefe0 = v7671;

    // 0x1404916e9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1404916ee;

    // 0x1404916f6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1404916fa;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t790;
    *(uint8_t*)0x7fff001ff078 = t790;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t791;
    *(uint8_t*)0x7fff001ff078 = t791;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t792;
    *(uint8_t*)0x7fff001ff078 = t792;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t793;
    *(uint8_t*)0x7fff001ff078 = t793;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t794;
    *(uint8_t*)0x7fff001ff078 = t794;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t795;
    *(uint8_t*)0x7fff001ff078 = t795;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t796;
    *(uint8_t*)0x7fff001ff078 = t796;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t797;
    *(uint8_t*)0x7fff001ff078 = t797;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t798;
    *(uint8_t*)0x7fff001ff078 = t798;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t799;
    *(uint8_t*)0x7fff001ff078 = t799;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t800;
    *(uint8_t*)0x7fff001ff078 = t800;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t801;
    *(uint8_t*)0x7fff001ff078 = t801;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t802;
    *(uint8_t*)0x7fff001ff078 = t802;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t803;
    *(uint8_t*)0x7fff001ff078 = t803;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t804;
    *(uint8_t*)0x7fff001ff078 = t804;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t805;
    *(uint8_t*)0x7fff001ff078 = t805;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t806;
    *(uint8_t*)0x7fff001ff078 = t806;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t807;
    *(uint8_t*)0x7fff001ff078 = t807;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t808;
    *(uint8_t*)0x7fff001ff078 = t808;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t809;
    *(uint8_t*)0x7fff001ff078 = t809;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t810;
    *(uint8_t*)0x7fff001ff078 = t810;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t811;
    *(uint8_t*)0x7fff001ff078 = t811;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t812;
    *(uint8_t*)0x7fff001ff078 = t812;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t813;
    *(uint8_t*)0x7fff001ff078 = t813;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t814;
    *(uint8_t*)0x7fff001ff078 = t814;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t815;
    *(uint8_t*)0x7fff001ff078 = t815;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t816;
    *(uint8_t*)0x7fff001ff078 = t816;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t817;
    *(uint8_t*)0x7fff001ff078 = t817;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t818;
    *(uint8_t*)0x7fff001ff078 = t818;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t819;
    *(uint8_t*)0x7fff001ff078 = t819;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t820;
    *(uint8_t*)0x7fff001ff078 = t820;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t821;
    *(uint8_t*)0x7fff001ff078 = t821;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t822;
    *(uint8_t*)0x7fff001ff078 = t822;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t823;
    *(uint8_t*)0x7fff001ff078 = t823;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t824;
    *(uint8_t*)0x7fff001ff078 = t824;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t825;
    *(uint8_t*)0x7fff001ff078 = t825;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t826;
    *(uint8_t*)0x7fff001ff078 = t826;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t827;
    *(uint8_t*)0x7fff001ff078 = t827;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t828;
    *(uint8_t*)0x7fff001ff078 = t828;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t829;
    *(uint8_t*)0x7fff001ff078 = t829;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t830;
    *(uint8_t*)0x7fff001ff078 = t830;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t831;
    *(uint8_t*)0x7fff001ff078 = t831;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x7fff001ff078 = t832;
    *(uint8_t*)0x7fff001ff078 = t832;
```
