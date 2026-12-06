# Devirtualized pseudocode — chain bdll_1803c90f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c90f4` |
| seed | `0x6b78e36301d6b0e3` |
| insns_emulated | `4000` |
| expected_insns | `2342` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa375d6adeb357ae9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2220 |
| raw mem_writes | 4938 |
| stmts after lifting | 4118 |
| constant-only writes before fold | 2102 |
| constant-only writes after fold  | 2102 |
| byte-stores coalesced | 189 |
| stmts killed by DCE | 1523 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.13 |

## Final register state (meta.final_regs)

```
   rax = 0xf827bf9e19b2a65f
   rcx = 0xd522506e6f8408f4
   rdx = 0xf955f4bd50f64b99
   r12 = 0x360eafe3aeb92b01
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xa375d6adeb357aeb
```

## CSE common sub-expressions

```
    t1 = (v3405 ^ v3403)
    t2 = (v3407 * v3403)
    t3 = (v3418 >> 0x3c)
    t4 = (v3427 >> 0x20)
    t5 = (v3429 >> (zext<64>(extract<7:0>(v3420)) & 0x3f))
    t6 = (v3436 ^ v3414)
    t7 = (v3452 ^ v3450)
    t8 = (v3454 * v3450)
    t9 = (v3465 >> 0x3c)
   t10 = (v3474 >> 0x20)
   t11 = (v3476 >> (zext<64>(extract<7:0>(v3467)) & 0x3f))
   t12 = (v3443 * v3403)
   t13 = (v3483 ^ v3461)
   t14 = (v3494 * v3450)
   t15 = (v3501 ^ v3490)
   t16 = (v3514 ^ v3512)
   t17 = (v3516 * v3512)
   t18 = (v3527 >> 0x3c)
   t19 = (v3536 >> 0x20)
   t20 = (v3538 >> (zext<64>(extract<7:0>(v3529)) & 0x3f))
   t21 = (v3552 ^ v3505)
   t22 = (v3545 ^ v3523)
   t23 = (v3561 * v3512)
   t24 = (v3568 ^ v3490)
   t25 = (v3597 ^ v3590)
   t26 = (v3599 | v3554)
   t27 = concat(0x0, ((v3618 == 1) ? 0x1 : 0x0))
   t28 = (v3624 ^ v3622)
   t29 = (v3626 * v3622)
   t30 = (v3637 >> 0x3c)
   t31 = (v3646 >> 0x20)
   t32 = (v3648 >> (zext<64>(extract<7:0>(v3639)) & 0x3f))
   t33 = (v3655 ^ v3633)
   t34 = (v3662 * v3622)
   t35 = (v3669 ^ v3490)
   t36 = concat(0x0, ((v3695 == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v3699)
   t38 = (v4010 ^ v4008)
   t39 = (v4012 * v4008)
   t40 = (v4023 >> 0x3c)
   t41 = (v4032 >> 0x20)
   t42 = (v4034 >> (zext<64>(extract<7:0>(v4025)) & 0x3f))
   t43 = (v4050 ^ v4048)
   t44 = (v4052 * v4048)
   t45 = (v4063 >> 0x3c)
   t46 = (v4072 >> 0x20)
   t47 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
   t48 = (v4041 ^ v4019)
   t49 = (v4088 * v4008)
   t50 = (v4081 ^ v4059)
   t51 = (v4099 * v4048)
   t52 = (v4106 ^ v4095)
   t53 = (v4117 ^ v4119)
   t54 = (v4121 * v4119)
   t55 = (v4132 >> 0x3c)
   t56 = (v4141 >> 0x20)
   t57 = (v4143 >> (zext<64>(extract<7:0>(v4134)) & 0x3f))
   t58 = (v4157 ^ v4110)
   t59 = (v4150 ^ v4128)
   t60 = (v4166 * v4119)
   t61 = (v4173 ^ v4095)
   t62 = (v4195 ^ v4177)
   t63 = (v4197 | v4159)
   t64 = concat(extract<63:8>(v4219), ((v4224 == 1) ? 0x1 : 0x0))
   t65 = (v4230 ^ v4228)
   t66 = (v4232 * v4228)
   t67 = (v4243 >> 0x3c)
   t68 = (v4252 >> 0x20)
   t69 = (v4254 >> (zext<64>(extract<7:0>(v4245)) & 0x3f))
   t70 = (v4261 ^ v4239)
   t71 = (v4268 * v4228)
   t72 = concat(extract<63:8>(v4219), (((v4224 == 1) ? 0x1 : 0x0) & 0x1))
   t73 = (v4275 ^ v4095)
   t74 = concat(0x0, ((v4301 == 1) ? 0x1 : 0x0))
   t75 = zext<?>(v4308)
   t76 = zext<?>(v4311)
   t77 = (v4381 | v4312)
   t78 = (v4415 * v4408)
   t79 = (v4421 + v4417)
   t80 = (v3401 ^ v4433)
   t81 = (v4435 * v4433)
   t82 = (v4446 >> 0x3c)
   t83 = (v4455 >> 0x20)
   t84 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t85 = (v4464 ^ v4442)
   t86 = (v4471 * v4433)
   t87 = (v4478 ^ v3490)
   t88 = (v4489 + v4482)
   t89 = (v4431 * v2057)
   t90 = (v4516 * v3700)
   t91 = (v4529 + v2234)
   t92 = (v4491 * v3700)
   t93 = (v4590 ^ v4588)
   t94 = (v4592 * v4588)
   t95 = (v4603 >> 0x3c)
   t96 = (v4612 >> 0x20)
   t97 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
   t98 = (v4630 ^ v4628)
   t99 = (v4632 * v4628)
  t100 = (v4643 >> 0x3c)
  t101 = (v4652 >> 0x20)
  t102 = (v4654 >> (zext<64>(extract<7:0>(v4645)) & 0x3f))
  t103 = (v4621 ^ v4599)
  t104 = (v4668 * v4588)
  t105 = (v4661 ^ v4639)
  t106 = (v4679 * v4628)
  t107 = (v4686 ^ v4675)
  t108 = (v4697 ^ v4690)
  t109 = (v4708 ^ v4706)
  t110 = (v4710 * v4706)
  t111 = (v4721 >> 0x3c)
  t112 = (v4730 >> 0x20)
  t113 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
  t114 = (v4739 ^ v4717)
  t115 = (v4746 * v4706)
  t116 = (v4753 ^ v4675)
  t117 = (v4764 ^ v4757)
  t118 = (v4795 - v4552)
  t119 = (v4766 | v4699)
  t120 = concat(extract<63:8>(v4699), ((v4814 == 1) ? 0x1 : 0x0))
  t121 = (v4820 ^ v4818)
  t122 = (v4822 * v4818)
  t123 = (v4833 >> 0x3c)
  t124 = (v4842 >> 0x20)
  t125 = (v4844 >> (zext<64>(extract<7:0>(v4835)) & 0x3f))
  t126 = (v4851 ^ v4829)
  t127 = (v4903 * v4818)
  t128 = concat(0x0, (0x1 & ((v4814 == 1) ? 0x1 : 0x0)))
  t129 = (v4910 ^ v4675)
  t130 = concat(0x0, ((v4943 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v4948)
  t132 = zext<?>(v4951)
  t133 = (v4961 ^ v4959)
  t134 = (v4963 * v4959)
  t135 = (v4974 >> 0x3c)
  t136 = (v4983 >> 0x20)
  t137 = (v4985 >> (zext<64>(extract<7:0>(v4976)) & 0x3f))
  t138 = (v4992 ^ v4970)
  t139 = (v4999 * v4959)
  t140 = (v5006 ^ v4675)
  t141 = (v4805 + v4552)
  t142 = (v5025 - v5017)
  t143 = (v5035 + v5027)
  t144 = (v5037 * v4952)
  t145 = (v5045 + v5017)
  t146 = (v5068 - v5049)
  t147 = (v5187 - v5049)
  t148 = (v5204 - v5091)
  t149 = (v4006 ^ v5220)
  t150 = (v5222 * v5220)
  t151 = (v5233 >> 0x3c)
  t152 = (v5242 >> 0x20)
  t153 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
  t154 = (v5258 + v5212)
  t155 = (v5251 ^ v5229)
  t156 = (v5268 * v5220)
  t157 = (v5275 ^ v4095)
  t158 = (v5091 + v5286)
  t159 = (v5290 + v5049)
  t160 = (v5300 - v5049)
  t161 = (v5302 - v5091)
  t162 = (v5310 - v5286)
  t163 = (v4793 - v5292)
  t164 = (v5318 - v5336)
  t165 = (v5348 + v5340)
  t166 = (v5292 + v5358)
  t167 = (v5360 + v5336)
  t168 = (v5376 + v5368)
  t169 = (v5350 * v5386)
  t170 = (v5378 + v5388)
  t171 = (v4871 - v5431)
  t172 = (v5424 | v5129)
  t173 = (v5433 * v5441)
  t174 = (v5448 + v5431)
  t175 = (v5484 - v5404)
  t176 = (v5494 + v5486)
  t177 = (v5496 * v5441)
  t178 = (v5510 + v5504)
  t179 = (v5550 + v5010)
  t180 = (v5580 * v4952)
  t181 = (v5552 * v4952)
  t182 = (v5279 - v5592)
  t183 = (v5592 + v5562)
  t184 = (v5612 - v5588)
  t185 = (v5196 + v5620)
  t186 = (v5620 - v5636)
  t187 = (v5648 + v5640)
  t188 = (v5588 + v5574)
  t189 = (v5658 + v5636)
  t190 = (v5666 + v5674)
  t191 = (v5686 - v5678)
  t192 = (v5696 + v5678)
  t193 = (v5688 * v5386)
  t194 = (v5698 + v5706)
  t195 = (v5729 + v5596)
  t196 = (v5739 + v5604)
  t197 = (v5731 * v5386)
  t198 = (v5741 + v5749)
  t199 = (v5772 * v3700)
  t200 = (v5774 + v5778)
  t201 = (v5774 - v5782)
  t202 = (v5794 + v5786)
  t203 = (v5796 * v4952)
  t204 = (v5786 - v5804)
  t205 = (v5816 + v5808)
  t206 = (v5808 - v5826)
  t207 = (v5838 + v5830)
  t208 = (v5830 - v5848)
  t209 = (v5778 + v5852)
  t210 = (v5852 - v5868)
  t211 = (v5880 + v5872)
  t212 = (v5882 * v5386)
  t213 = (v5782 + v4533)
  t214 = (v5894 + v5804)
  t215 = (v5902 + v5826)
  t216 = (v5910 + v5848)
  t217 = (v5918 + v5868)
  t218 = (v5926 + v5890)
  t219 = (v5942 + v5934)
  t220 = (v5944 + v5392)
  t221 = (v6062 ^ v6060)
  t222 = concat(0x0, (((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0))
  t223 = (v6117 ^ v6060)
  t224 = (v6119 - v6064)
  t225 = (v6134 + v6126)
  t226 = (v6136 * v6102)
  t227 = (v6064 + v6034)
  t228 = (v6174 + v6157)
  t229 = zext<?>(v6268)
  t230 = (v6282 ^ v6060)
  t231 = (v6306 + v6295)
  t232 = (v6322 + v6314)
  t233 = (v6332 ^ v6060)
  t234 = (v6144 - v6341)
  t235 = (v6334 + v6343)
  t236 = (v6359 + v6351)
  t237 = (v6324 * v6161)
  t238 = (v7389 ^ v6060)
  t239 = (v7391 + v6343)
  t240 = (v7406 + v7398)
  t241 = (v8692 ^ v8694)
  t242 = (v8711 - v8696)
  t243 = (v8713 + v8721)
  t244 = (v8878 ^ v8694)
  t245 = (v8703 - v8880)
  t246 = (v8908 + v8887)
  t247 = (v9114 - v8696)
  t248 = (v9255 + v9129)
  t249 = (v9276 ^ v8694)
  t250 = (v9285 ^ v8694)
  t251 = (v9287 - v9278)
  t252 = (v9302 + v9294)
  t253 = (v9312 + v9278)
  t254 = (v9304 * v9322)
  t255 = (v9314 + v9324)
  t256 = (v9251 + v9257)
  t257 = (v9604 - v8876)
  t258 = (v9614 * v9322)
  t259 = (v9641 + v9116)
  t260 = (v9612 + v9649)
  t261 = zext<?>(v10447)
  t262 = concat(extract<63:8>(v10448), ((((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0) & v6292))
  t263 = zext<?>(v10483)
  t264 = (v10474 * v10484)
  t265 = (v10808 - v10497)
  t266 = (v10824 + v10816)
  t267 = (v10955 - v10497)
  t268 = (v11021 + v10973)
  t269 = (v11379 - v10497)
  t270 = (v11411 + v11403)
  t271 = (v11423 + v10497)
  t272 = (v11457 + v11455)
  t273 = (v11512 - v11510)
  t274 = concat(extract<63:8>(v11484), ((v6075 == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, (0x1 | ((v6075 == 1) ? 0x1 : 0x0)))
  t276 = concat(0x0, (0x1 | (0x1 | ((v6075 == 1) ? 0x1 : 0x0))))
  t277 = zext<?>(v11559)
  t278 = zext<?>(v11563)
  t279 = zext<?>(v11566)
  t280 = zext<?>(v11669)
  t281 = zext<?>(v11677)
  t282 = (v11685 * v11514)
  t283 = (v11692 + v11510)
  t284 = (v11843 ^ v11845)
  t285 = (v11847 + v11854)
  t286 = -(v11856)
  t287 = (v11860 + v11879)
  t288 = (v11904 - v11856)
  t289 = (v11925 + v11879)
  t290 = (v12145 - v11856)
  t291 = (v12130 + v12147)
  t292 = (v12182 ^ v6060)
  t293 = (v12201 - v11847)
  t294 = (v12237 + v12229)
  t295 = (v11925 + v12137)
  t296 = (v12137 + v11860)
  t297 = (v12239 * v10484)
  t298 = (v12397 - v12391)
  t299 = (v12436 - v12391)
  t300 = (v12634 + v12147)
  t301 = (v12682 - v12391)
  t302 = (v12690 + v12391)
  t303 = (v12748 + v12740)
  t304 = (v12783 - v12785)
  t305 = (v12801 - v12799)
  t306 = (v12466 - v12799)
  t307 = (v12849 + v8880)
  t308 = (v12893 + v12885)
  t309 = zext<?>(v12989)
  t310 = zext<?>(v12997)
  t311 = zext<?>(v13006)
  t312 = zext<?>(v13020)
  t313 = (v13051 >> 0x17)
  t314 = zext<?>(v13060)
  t315 = zext<?>(v13068)
  t316 = zext<?>(v13073)
  t317 = zext<?>(v13081)
  t318 = zext<?>(v13089)
  t319 = (v13097 >> 0x18)
  t320 = zext<?>(v13115)
  t321 = zext<?>(v13118)
  t322 = concat(0x0, (((~(v13135) & ~(v13139)) == 1) ? 0x1 : 0x0))
  t323 = concat(0x0, (((~(v13152) & ~(v13156)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v13160)
  t325 = zext<?>(v13173)
  t326 = zext<?>(v13181)
  t327 = zext<?>(v13190)
  t328 = zext<?>(v13199)
  t329 = (v13191 << 0x18)
  t330 = (v13090 | v13214)
  t331 = (v13230 >> 0x2f)
  t332 = (v13228 >> 0x30)
  t333 = concat(0x0, (((~(v13280) & ~(v13284)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v13305)
  t335 = concat(0x0, ((v13326 == 1) ? 0x1 : 0x0))
  t336 = zext<?>(v13330)
  t337 = zext<?>(v13338)
  t338 = concat(0x0, (((~(v13355) & ~(v13359)) == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v13363)
  t340 = zext<?>(v13372)
  t341 = concat(0x0, ((v13393 == 1) ? 0x1 : 0x0))
  t342 = zext<?>(v13397)
  t343 = zext<?>(v13405)
  t344 = zext<?>(v13421)
  t345 = zext<?>(v13430)
  t346 = zext<?>(v13439)
  t347 = (v13221 & v13448)
  t348 = (v13440 << 0x30)
  t349 = (v13450 - v6216)
  t350 = (v13464 + v13457)
  t351 = (v13519 >> 0x1c)
  t352 = zext<?>(v13528)
  t353 = zext<?>(v13549)
  t354 = zext<?>(v13559)
  t355 = (v13589 >> 0x1d)
  t356 = zext<?>(v13600)
  t357 = concat(0x0, (((~(v13618) & ~(v13622)) == 1) ? 0x1 : 0x0))
  t358 = concat(0x0, (((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0))
  t359 = zext<?>(v13645)
  t360 = zext<?>(v13656)
  t361 = zext<?>(v13664)
  t362 = zext<?>(v13673)
  t363 = zext<?>(v13682)
  t364 = (v13674 << 0x1d)
  t365 = (v13560 | v13690)
  t366 = (v13591 >> 0x39)
  t367 = (v13713 >> 0x3a)
  t368 = concat(extract<63:8>(v13715), (((~(v13745) & ~(v13749)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v13753)
  t370 = concat(extract<63:8>(v13754), ((v13767 == 1) ? 0x1 : 0x0))
  t371 = concat(0x0, ((((~(v13618) & ~(v13622)) == 1) ? 0x1 : 0x0) & ((v13767 == 1) ? 0x1 : 0x0)))
  t372 = concat(0x0, (((((~(v13618) & ~(v13622)) == 1) ? 0x1 : 0x0) & ((v13767 == 1) ? 0x1 : 0x0)) | (((~(v13745) & ~(v13749)) == 1) ? 0x1 : 0x0)))
  t373 = concat(0x7fff001fee, (((~(v13787) & ~(v13791)) == 1) ? 0x1 : 0x0))
  t374 = zext<?>(v13847)
  t375 = zext<?>(v13856)
  t376 = concat(extract<63:8>(v13821), ((v13870 == 1) ? 0x1 : 0x0))
  t377 = concat(0x0, ((((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0) & ((v13870 == 1) ? 0x1 : 0x0)))
  t378 = concat(0x0, (((((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0) & ((v13870 == 1) ? 0x1 : 0x0)) | (((~(v13787) & ~(v13791)) == 1) ? 0x1 : 0x0)))
  t379 = concat(extract<63:8>(v13896), (extract<7:0>(v13896) + (((((~(v13618) & ~(v13622)) == 1) ? 0x1 : 0x0) & ((v13767 == 1) ? 0x1 : 0x0)) | (((~(v13745) & ~(v13749)) == 1) ? 0x1 : 0x0))))
  t380 = concat(extract<63:8>(v13896), ((extract<7:0>(v13896) + (((((~(v13618) & ~(v13622)) == 1) ? 0x1 : 0x0) & ((v13767 == 1) ? 0x1 : 0x0)) | (((~(v13745) & ~(v13749)) == 1) ? 0x1 : 0x0))) - (((((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0) & ((v13870 == 1) ? 0x1 : 0x0)) | (((~(v13787) & ~(v13791)) == 1) ? 0x1 : 0x0))))
  t381 = (v13697 & v13920)
  t382 = zext<?>(v13930)
  t383 = (v13931 << 0x3a)
  t384 = (v13922 | v13933)
  t385 = (v13960 - v6203)
  t386 = (v13962 - v8696)
  t387 = (v13970 + v13978)
  t388 = (v13947 - v14084)
  t389 = (v14086 - v14094)
  t390 = (v14104 * v14106)
  t391 = zext<?>(v14127)
  t392 = (v14239 * v14180)
  t393 = (v14273 | v7269)
  t394 = (v14280 | v8845)
  t395 = (v14094 + v14112)
  t396 = (v14084 + v14301)
  t397 = (v14294 * v13988)
  t398 = (v14321 - v14317)
  t399 = -(v14251)
  t400 = (v14356 + v14348)
  t401 = (v14380 + v14372)
  t402 = -(v14301)
  t403 = (v14096 - v14108)
  t404 = (v14466 - v14464)
  t405 = (v14478 * v14468)
  t406 = (v14485 + v14464)
  t407 = (v14508 - v14317)
  t408 = (v14317 + v9649)
  t409 = (v14648 + v5995)
  t410 = (v14650 + v9869)
  t411 = (v14683 + v14691)
  t412 = (v14721 + v14247)
  t413 = (v14753 + v11484)
  t414 = (v14769 + v14761)
  t415 = (v14975 * v14973)
  t416 = (v14981 >> 0x20)
  t417 = (v14990 >> 0x3c)
  t418 = (v14983 >> (zext<64>(extract<7:0>(v14992)) & 0x3f))
  t419 = (v14999 ^ v14977)
  t420 = (v15006 * v14973)
  t421 = (v15013 ^ v14835)
  t422 = (v15024 * v15017)
  t423 = (v15030 ^ v14835)
  t424 = (v15032 ^ v15026)
  t425 = (v15046 * v15017)
  t426 = (v15052 ^ v15048)
  t427 = (v15061 * v15017)
  t428 = (v15067 - v15063)
  t429 = extract<63:56>(v2059)
  t430 = extract<55:48>(v2059)
  t431 = extract<47:40>(v2059)
  t432 = extract<39:32>(v2059)
  t433 = extract<31:24>(v2059)
  t434 = extract<23:16>(v2059)
  t435 = extract<15:8>(v2059)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2056)
  t444 = extract<55:48>(v2056)
  t445 = extract<47:40>(v2056)
  t446 = extract<39:32>(v2056)
  t447 = extract<31:24>(v2056)
  t448 = extract<23:16>(v2056)
  t449 = extract<15:8>(v2056)
  t450 = extract<63:56>(v2048)
  t451 = extract<55:48>(v2048)
  t452 = extract<47:40>(v2048)
  t453 = extract<39:32>(v2048)
  t454 = extract<31:24>(v2048)
  t455 = extract<23:16>(v2048)
  t456 = extract<15:8>(v2048)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v2055)
  t465 = extract<55:48>(v2055)
  t466 = extract<47:40>(v2055)
  t467 = extract<39:32>(v2055)
  t468 = extract<31:24>(v2055)
  t469 = extract<23:16>(v2055)
  t470 = extract<15:8>(v2055)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2051)
  t479 = extract<55:48>(v2051)
  t480 = extract<47:40>(v2051)
  t481 = extract<39:32>(v2051)
  t482 = extract<31:24>(v2051)
  t483 = extract<23:16>(v2051)
  t484 = extract<15:8>(v2051)
  t485 = extract<63:56>(v2247)
  t486 = extract<55:48>(v2247)
  t487 = extract<47:40>(v2247)
  t488 = extract<39:32>(v2247)
  t489 = extract<31:24>(v2247)
  t490 = extract<23:16>(v2247)
  t491 = extract<15:8>(v2247)
  t492 = extract<63:56>(v2058)
  t493 = extract<55:48>(v2058)
  t494 = extract<47:40>(v2058)
  t495 = extract<39:32>(v2058)
  t496 = extract<31:24>(v2058)
  t497 = extract<23:16>(v2058)
  t498 = extract<15:8>(v2058)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2057)
  t507 = extract<55:48>(v2057)
  t508 = extract<47:40>(v2057)
  t509 = extract<39:32>(v2057)
  t510 = extract<31:24>(v2057)
  t511 = extract<23:16>(v2057)
  t512 = extract<15:8>(v2057)
  t513 = (v3673 - v3680)
  t514 = (extract<31:0>(v3697) & extract<31:0>(v3620))
  t515 = extract<63:56>(v4095)
  t516 = extract<55:48>(v4095)
  t517 = extract<47:40>(v4095)
  t518 = extract<39:32>(v4095)
  t519 = extract<31:24>(v4095)
  t520 = extract<23:16>(v4095)
  t521 = extract<15:8>(v4095)
  t522 = (v4286 - v4293)
  t523 = (((v4224 == 1) ? 0x1 : 0x0) & 0x1)
  t524 = zext<?>(v4307)
  t525 = (extract<31:0>(v4305) & v4308)
  t526 = extract<63:56>(v4312)
  t527 = extract<55:48>(v4312)
  t528 = extract<47:40>(v4312)
  t529 = extract<39:32>(v4312)
  t530 = extract<31:24>(v4311)
  t531 = extract<23:16>(v4311)
  t532 = extract<15:8>(v4311)
  t533 = extract<63:56>(v4383)
  t534 = extract<55:48>(v4383)
  t535 = extract<47:40>(v4383)
  t536 = extract<39:32>(v4383)
  t537 = extract<31:24>(v4383)
  t538 = extract<23:16>(v4383)
  t539 = extract<15:8>(v4383)
  t540 = extract<63:56>(v4501)
  t541 = extract<55:48>(v4501)
  t542 = extract<47:40>(v4501)
  t543 = extract<39:32>(v4501)
  t544 = extract<31:24>(v4501)
  t545 = extract<23:16>(v4501)
  t546 = extract<15:8>(v4501)
  t547 = extract<63:56>(v3700)
  t548 = extract<55:48>(v3700)
  t549 = extract<47:40>(v3700)
  t550 = extract<39:32>(v3700)
  t551 = extract<31:24>(v3699)
  t552 = extract<23:16>(v3699)
  t553 = extract<15:8>(v3699)
  t554 = extract<63:56>(v4533)
  t555 = extract<55:48>(v4533)
  t556 = extract<47:40>(v4533)
  t557 = extract<39:32>(v4533)
  t558 = extract<31:24>(v4533)
  t559 = extract<23:16>(v4533)
  t560 = extract<15:8>(v4533)
  t561 = extract<63:56>(v4873)
  t562 = extract<55:48>(v4873)
  t563 = extract<47:40>(v4873)
  t564 = extract<39:32>(v4873)
  t565 = extract<31:24>(v4873)
  t566 = extract<23:16>(v4873)
  t567 = extract<15:8>(v4873)
  t568 = (v4921 - v4928)
  t569 = (0x1 & ((v4814 == 1) ? 0x1 : 0x0))
  t570 = zext<?>(v4947)
  t571 = (extract<31:0>(v4945) & v4948)
  t572 = extract<63:56>(v5392)
  t573 = extract<55:48>(v5392)
  t574 = extract<47:40>(v5392)
  t575 = extract<39:32>(v5392)
  t576 = extract<31:24>(v5392)
  t577 = extract<23:16>(v5392)
  t578 = extract<15:8>(v5392)
  t579 = extract<63:56>(v5452)
  t580 = extract<55:48>(v5452)
  t581 = extract<47:40>(v5452)
  t582 = extract<39:32>(v5452)
  t583 = extract<31:24>(v5452)
  t584 = extract<23:16>(v5452)
  t585 = extract<15:8>(v5452)
  t586 = extract<63:56>(v5518)
  t587 = extract<55:48>(v5518)
  t588 = extract<47:40>(v5518)
  t589 = extract<39:32>(v5518)
  t590 = extract<31:24>(v5518)
  t591 = extract<23:16>(v5518)
  t592 = extract<15:8>(v5518)
  t593 = extract<63:56>(v5537)
  t594 = extract<55:48>(v5537)
  t595 = extract<47:40>(v5537)
  t596 = extract<39:32>(v5537)
  t597 = extract<31:24>(v5537)
  t598 = extract<23:16>(v5537)
  t599 = extract<15:8>(v5537)
  t600 = extract<63:56>(v5710)
  t601 = extract<55:48>(v5710)
  t602 = extract<47:40>(v5710)
  t603 = extract<39:32>(v5710)
  t604 = extract<31:24>(v5710)
  t605 = extract<23:16>(v5710)
  t606 = extract<15:8>(v5710)
  t607 = extract<63:56>(v5753)
  t608 = extract<55:48>(v5753)
  t609 = extract<47:40>(v5753)
  t610 = extract<39:32>(v5753)
  t611 = extract<31:24>(v5753)
  t612 = extract<23:16>(v5753)
  t613 = extract<15:8>(v5753)
  t614 = extract<63:56>(v5968)
  t615 = extract<55:48>(v5968)
  t616 = extract<47:40>(v5968)
  t617 = extract<39:32>(v5968)
  t618 = extract<31:24>(v5968)
  t619 = extract<23:16>(v5968)
  t620 = extract<15:8>(v5968)
  t621 = extract<63:56>(v5995)
  t622 = extract<55:48>(v5995)
  t623 = extract<47:40>(v5995)
  t624 = extract<39:32>(v5995)
  t625 = extract<31:24>(v5995)
  t626 = extract<23:16>(v5995)
  t627 = extract<15:8>(v5995)
  t628 = extract<63:56>(v6008)
  t629 = extract<55:48>(v6008)
  t630 = extract<47:40>(v6008)
  t631 = extract<39:32>(v6008)
  t632 = extract<31:24>(v6008)
  t633 = extract<23:16>(v6008)
  t634 = extract<15:8>(v6008)
  t635 = extract<63:56>(v6021)
  t636 = extract<55:48>(v6021)
  t637 = extract<47:40>(v6021)
  t638 = extract<39:32>(v6021)
  t639 = extract<31:24>(v6021)
  t640 = extract<23:16>(v6021)
  t641 = extract<15:8>(v6021)
  t642 = extract<63:56>(v6047)
  t643 = extract<55:48>(v6047)
  t644 = extract<47:40>(v6047)
  t645 = extract<39:32>(v6047)
  t646 = extract<31:24>(v6047)
  t647 = extract<23:16>(v6047)
  t648 = extract<15:8>(v6047)
  t649 = (v6060 - v6071)
  t650 = (v6060 - v6085)
  t651 = extract<63:56>(v6104)
  t652 = extract<55:48>(v6104)
  t653 = extract<47:40>(v6104)
  t654 = extract<39:32>(v6104)
  t655 = extract<31:24>(v6104)
  t656 = extract<23:16>(v6104)
  t657 = extract<15:8>(v6104)
  t658 = extract<63:56>(v6144)
  t659 = extract<55:48>(v6144)
  t660 = extract<47:40>(v6144)
  t661 = extract<39:32>(v6144)
  t662 = extract<31:24>(v6144)
  t663 = extract<23:16>(v6144)
  t664 = extract<15:8>(v6144)
  t665 = extract<63:56>(v6190)
  t666 = extract<55:48>(v6190)
  t667 = extract<47:40>(v6190)
  t668 = extract<39:32>(v6190)
  t669 = extract<31:24>(v6190)
  t670 = extract<23:16>(v6190)
  t671 = extract<15:8>(v6190)
  t672 = extract<63:56>(v6216)
  t673 = extract<55:48>(v6216)
  t674 = extract<47:40>(v6216)
  t675 = extract<39:32>(v6216)
  t676 = extract<31:24>(v6216)
  t677 = extract<23:16>(v6216)
  t678 = extract<15:8>(v6216)
  t679 = extract<63:56>(v6242)
  t680 = extract<55:48>(v6242)
  t681 = extract<47:40>(v6242)
  t682 = extract<39:32>(v6242)
  t683 = extract<31:24>(v6242)
  t684 = extract<23:16>(v6242)
  t685 = extract<15:8>(v6242)
  t686 = extract<31:0>(v5537)
  t687 = extract<63:56>(v6060)
  t688 = extract<55:48>(v6060)
  t689 = extract<47:40>(v6060)
  t690 = extract<39:32>(v6060)
  t691 = extract<31:24>(v6060)
  t692 = extract<23:16>(v6060)
  t693 = extract<15:8>(v6060)
  t694 = extract<63:56>(v6361)
  t695 = extract<55:48>(v6361)
  t696 = extract<47:40>(v6361)
  t697 = extract<39:32>(v6361)
  t698 = extract<31:24>(v6361)
  t699 = extract<23:16>(v6361)
  t700 = extract<15:8>(v6361)
  t701 = extract<7:0>(v5537)
  t702 = extract<63:56>(v8880)
  t703 = extract<55:48>(v8880)
  t704 = extract<47:40>(v8880)
  t705 = extract<39:32>(v8880)
  t706 = extract<31:24>(v8880)
  t707 = extract<23:16>(v8880)
  t708 = extract<15:8>(v8880)
  t709 = extract<63:56>(v8696)
  t710 = extract<55:48>(v8696)
  t711 = extract<47:40>(v8696)
  t712 = extract<39:32>(v8696)
  t713 = extract<31:24>(v8696)
  t714 = extract<23:16>(v8696)
  t715 = extract<15:8>(v8696)
  t716 = extract<63:56>(v9257)
  t717 = extract<55:48>(v9257)
  t718 = extract<47:40>(v9257)
  t719 = extract<39:32>(v9257)
  t720 = extract<31:24>(v9257)
  t721 = extract<23:16>(v9257)
  t722 = extract<15:8>(v9257)
  t723 = extract<63:56>(v9328)
  t724 = extract<55:48>(v9328)
  t725 = extract<47:40>(v9328)
  t726 = extract<39:32>(v9328)
  t727 = extract<31:24>(v9328)
  t728 = extract<23:16>(v9328)
  t729 = extract<15:8>(v9328)
  t730 = extract<63:56>(v9622)
  t731 = extract<55:48>(v9622)
  t732 = extract<47:40>(v9622)
  t733 = extract<39:32>(v9622)
  t734 = extract<31:24>(v9622)
  t735 = extract<23:16>(v9622)
  t736 = extract<15:8>(v9622)
  t737 = extract<63:56>(v9649)
  t738 = extract<55:48>(v9649)
  t739 = extract<47:40>(v9649)
  t740 = extract<39:32>(v9649)
  t741 = extract<31:24>(v9649)
  t742 = extract<23:16>(v9649)
  t743 = extract<15:8>(v9649)
  t744 = extract<63:56>(v9668)
  t745 = extract<55:48>(v9668)
  t746 = extract<47:40>(v9668)
  t747 = extract<39:32>(v9668)
  t748 = extract<31:24>(v9668)
  t749 = extract<23:16>(v9668)
  t750 = extract<15:8>(v9668)
  t751 = extract<31:0>(v10445)
  t752 = ((((~(v6096) & ~(v6100)) == 1) ? 0x1 : 0x0) & v6292)
  t753 = zext<?>(v10482)
  t754 = extract<63:56>(v10484)
  t755 = extract<55:48>(v10484)
  t756 = extract<47:40>(v10484)
  t757 = extract<39:32>(v10484)
  t758 = extract<31:24>(v10483)
  t759 = extract<23:16>(v10483)
  t760 = extract<15:8>(v10483)
  t761 = extract<63:56>(v11484)
  t762 = extract<55:48>(v11484)
  t763 = extract<47:40>(v11484)
  t764 = extract<39:32>(v11484)
  t765 = extract<31:24>(v11484)
  t766 = extract<23:16>(v11484)
  t767 = extract<15:8>(v11484)
  t768 = (0x1 | (0x1 | ((v6075 == 1) ? 0x1 : 0x0)))
  t769 = zext<?>(v11558)
  t770 = (0x1 | ((v6075 == 1) ? 0x1 : 0x0))
  t771 = zext<?>(v11562)
  t772 = (v11563 & v11559)
  t773 = extract<63:56>(v11567)
  t774 = extract<55:48>(v11567)
  t775 = extract<47:40>(v11567)
  t776 = extract<39:32>(v11567)
  t777 = extract<31:24>(v11566)
  t778 = extract<23:16>(v11566)
  t779 = extract<15:8>(v11566)
  t780 = extract<63:56>(v11589)
  t781 = extract<55:48>(v11589)
  t782 = extract<47:40>(v11589)
  t783 = extract<39:32>(v11589)
  t784 = (v10483 | 0x1)
  t785 = (v11669 & v11566)
  t786 = extract<63:56>(v11696)
  t787 = extract<55:48>(v11696)
  t788 = extract<47:40>(v11696)
  t789 = extract<39:32>(v11696)
  t790 = extract<31:24>(v11696)
  t791 = extract<23:16>(v11696)
  t792 = extract<15:8>(v11696)
  t793 = extract<63:56>(v11860)
  t794 = extract<55:48>(v11860)
  t795 = extract<47:40>(v11860)
  t796 = extract<39:32>(v11860)
  t797 = extract<31:24>(v11860)
  t798 = extract<23:16>(v11860)
  t799 = extract<15:8>(v11860)
  t800 = extract<63:56>(v11856)
  t801 = extract<55:48>(v11856)
  t802 = extract<47:40>(v11856)
  t803 = extract<39:32>(v11856)
  t804 = extract<31:24>(v11856)
  t805 = extract<23:16>(v11856)
  t806 = extract<15:8>(v11856)
  t807 = extract<63:56>(v12147)
  t808 = extract<55:48>(v12147)
  t809 = extract<47:40>(v12147)
  t810 = extract<39:32>(v12147)
  t811 = extract<31:24>(v12147)
  t812 = extract<23:16>(v12147)
  t813 = extract<15:8>(v12147)
  t814 = extract<63:56>(v12764)
  t815 = extract<55:48>(v12764)
  t816 = extract<47:40>(v12764)
  t817 = extract<39:32>(v12764)
  t818 = extract<31:24>(v12764)
  t819 = extract<23:16>(v12764)
  t820 = extract<15:8>(v12764)
  t821 = (0x400 & extract<31:0>(v12987))
  t822 = (v12989 + v12989)
  t823 = extract<31:0>((v12983 + v12987))
  t824 = extract<31:24>((v12983 + v12987))
  t825 = extract<23:16>((v12983 + v12987))
  t826 = extract<15:8>((v12983 + v12987))
  t827 = (v13006 - v12997)
  t828 = extract<63:56>(v13021)
  t829 = extract<55:48>(v13021)
  t830 = extract<47:40>(v13021)
  t831 = extract<39:32>(v13021)
  t832 = extract<31:24>(v13020)
  t833 = extract<23:16>(v13020)
  t834 = extract<15:8>(v13020)
  t835 = (0xc00000 & extract<31:0>(v13053))
  t836 = extract<31:0>(v12987)
  t837 = (v13068 & 0xffffff)
  t838 = (v13006 & 0xffffff)
  t839 = (v13020 & 0xffffff)
  t840 = extract<31:0>((v13108 + v13099))
  t841 = (extract<31:0>(v13099) & 0xffffff)
  t842 = (v13073 - v13081)
  t843 = (v13089 - v13081)
  t844 = (v13115 + extract<31:0>(v13141))
  t845 = (v13160 & 0xffffff)
  t846 = (v13160 - v13060)
  t847 = (v13181 - extract<31:0>(v13158))
  t848 = (0xffffff & v13190)
  t849 = extract<31:24>(v13199)
  t850 = extract<23:16>(v13199)
  t851 = extract<15:8>(v13199)
  t852 = (v13118 - v13173)
  t853 = extract<63:56>(v13288)
  t854 = extract<55:48>(v13288)
  t855 = extract<47:40>(v13288)
  t856 = extract<39:32>(v13288)
  t857 = extract<31:24>(v13288)
  t858 = extract<23:16>(v13288)
  t859 = extract<15:8>(v13288)
  t860 = (0x600000 + extract<31:0>(v13141))
  t861 = (v13305 & 0xffffff)
  t862 = (extract<31:0>(v13328) & extract<31:0>(v13141))
  t863 = (v13330 | extract<31:0>(v13286))
  t864 = (v13199 - v13173)
  t865 = (v13060 + extract<31:0>(v13158))
  t866 = -(v13363)
  t867 = (v13372 & 0xffffff)
  t868 = (extract<31:0>(v13395) & extract<31:0>(v13158))
  t869 = (v13397 | extract<31:0>(v13361))
  t870 = extract<31:0>(v13255)
  t871 = (v13421 + v13338)
  t872 = (v13430 - v13405)
  t873 = extract<63:56>(v13491)
  t874 = extract<55:48>(v13491)
  t875 = extract<47:40>(v13491)
  t876 = extract<39:32>(v13491)
  t877 = extract<31:24>(v13491)
  t878 = extract<23:16>(v13491)
  t879 = extract<15:8>(v13491)
  t880 = (0x60000 & extract<31:0>(v13521))
  t881 = (v13006 & 0x1fffffff)
  t882 = (v13020 & 0x1fffffff)
  t883 = (0x30000 + extract<31:0>(v13593))
  t884 = (0x400 - v13549)
  t885 = (v13559 - v13549)
  t886 = (v13600 + extract<31:0>(v13626))
  t887 = (v13645 & 0x1fffffff)
  t888 = (v13645 - v13528)
  t889 = (v13664 - extract<31:0>(v13643))
  t890 = (0x1fffffff & v13673)
  t891 = (0x30000 - v13656)
  t892 = (extract<31:0>(v13593) + extract<31:0>(v13626))
  t893 = (v13753 & 0x1fffffff)
  t894 = (v13682 - v13656)
  t895 = extract<63:56>(v13795)
  t896 = extract<55:48>(v13795)
  t897 = extract<47:40>(v13795)
  t898 = extract<39:32>(v13795)
  t899 = extract<31:24>(v13795)
  t900 = extract<23:16>(v13795)
  t901 = extract<15:8>(v13795)
  t902 = extract<63:56>(v13808)
  t903 = extract<55:48>(v13808)
  t904 = extract<47:40>(v13808)
  t905 = extract<39:32>(v13808)
  t906 = extract<31:24>(v13808)
  t907 = extract<23:16>(v13808)
  t908 = extract<15:8>(v13808)
  t909 = extract<63:56>(v13821)
  t910 = extract<55:48>(v13821)
  t911 = extract<47:40>(v13821)
  t912 = extract<39:32>(v13821)
  t913 = extract<31:24>(v13821)
  t914 = extract<23:16>(v13821)
  t915 = extract<15:8>(v13821)
  t916 = extract<63:56>(v12975)
  t917 = extract<55:48>(v12975)
  t918 = extract<47:40>(v12975)
  t919 = extract<39:32>(v12975)
  t920 = extract<31:24>(v12975)
  t921 = extract<23:16>(v12975)
  t922 = extract<15:8>(v12975)
  t923 = (v13528 + extract<31:0>(v13643))
  t924 = -(v13847)
  t925 = (v13856 & 0x1fffffff)
  t926 = ((extract<7:0>(v13896) + (((((~(v13618) & ~(v13622)) == 1) ? 0x1 : 0x0) & ((v13767 == 1) ? 0x1 : 0x0)) | (((~(v13745) & ~(v13749)) == 1) ? 0x1 : 0x0))) - (((((~(v13637) & ~(v13641)) == 1) ? 0x1 : 0x0) & ((v13870 == 1) ? 0x1 : 0x0)) | (((~(v13787) & ~(v13791)) == 1) ? 0x1 : 0x0)))
  t927 = zext<?>(v13929)
  t928 = extract<63:56>(v13940)
  t929 = extract<55:48>(v13940)
  t930 = extract<47:40>(v13940)
  t931 = extract<39:32>(v13940)
  t932 = extract<31:24>(v13940)
  t933 = extract<23:16>(v13940)
  t934 = extract<15:8>(v13940)
  t935 = extract<63:56>(v13980)
  t936 = extract<55:48>(v13980)
  t937 = extract<47:40>(v13980)
  t938 = extract<39:32>(v13980)
  t939 = extract<31:24>(v13980)
  t940 = extract<23:16>(v13980)
  t941 = extract<15:8>(v13980)
  t942 = extract<63:56>(v14108)
  t943 = extract<55:48>(v14108)
  t944 = extract<47:40>(v14108)
  t945 = extract<39:32>(v14108)
  t946 = extract<31:24>(v14108)
  t947 = extract<23:16>(v14108)
  t948 = extract<15:8>(v14108)
  t949 = (v11566 & v10483)
  t950 = extract<63:56>(v14128)
  t951 = extract<55:48>(v14128)
  t952 = extract<47:40>(v14128)
  t953 = extract<39:32>(v14128)
  t954 = extract<31:24>(v14127)
  t955 = extract<23:16>(v14127)
  t956 = extract<15:8>(v14127)
  t957 = extract<63:56>(v14247)
  t958 = extract<55:48>(v14247)
  t959 = extract<47:40>(v14247)
  t960 = extract<39:32>(v14247)
  t961 = extract<31:24>(v14247)
  t962 = extract<23:16>(v14247)
  t963 = extract<15:8>(v14247)
  t964 = extract<63:56>(v14443)
  t965 = extract<55:48>(v14443)
  t966 = extract<47:40>(v14443)
  t967 = extract<39:32>(v14443)
  t968 = extract<31:24>(v14443)
  t969 = extract<23:16>(v14443)
  t970 = extract<15:8>(v14443)
  t971 = extract<63:56>(v14489)
  t972 = extract<55:48>(v14489)
  t973 = extract<47:40>(v14489)
  t974 = extract<39:32>(v14489)
  t975 = extract<31:24>(v14489)
  t976 = extract<23:16>(v14489)
  t977 = extract<15:8>(v14489)
  t978 = extract<63:56>(v14546)
  t979 = extract<55:48>(v14546)
  t980 = extract<47:40>(v14546)
  t981 = extract<39:32>(v14546)
  t982 = extract<31:24>(v14546)
  t983 = extract<23:16>(v14546)
  t984 = extract<15:8>(v14546)
  t985 = extract<63:56>(v14658)
  t986 = extract<55:48>(v14658)
  t987 = extract<47:40>(v14658)
  t988 = extract<39:32>(v14658)
  t989 = extract<31:24>(v14658)
  t990 = extract<23:16>(v14658)
  t991 = extract<15:8>(v14658)
  t992 = extract<63:56>(v14829)
  t993 = extract<55:48>(v14829)
  t994 = extract<47:40>(v14829)
  t995 = extract<39:32>(v14829)
  t996 = extract<31:24>(v14829)
  t997 = extract<23:16>(v14829)
  t998 = extract<15:8>(v14829)
  t999 = extract<63:56>(v14833)
  t1000 = extract<55:48>(v14833)
  t1001 = extract<47:40>(v14833)
  t1002 = extract<39:32>(v14833)
  t1003 = extract<31:24>(v14833)
  t1004 = extract<23:16>(v14833)
  t1005 = extract<15:8>(v14833)
  t1006 = extract<63:56>(v14843)
  t1007 = extract<55:48>(v14843)
  t1008 = extract<47:40>(v14843)
  t1009 = extract<39:32>(v14843)
  t1010 = extract<31:24>(v14843)
  t1011 = extract<23:16>(v14843)
  t1012 = extract<15:8>(v14843)
  t1013 = extract<63:56>(v14849)
  t1014 = extract<55:48>(v14849)
  t1015 = extract<47:40>(v14849)
  t1016 = extract<39:32>(v14849)
  t1017 = extract<31:24>(v14849)
  t1018 = extract<23:16>(v14849)
  t1019 = extract<15:8>(v14849)
  t1020 = extract<63:56>(v14807)
  t1021 = extract<55:48>(v14807)
  t1022 = extract<47:40>(v14807)
  t1023 = extract<39:32>(v14807)
  t1024 = extract<31:24>(v14807)
  t1025 = extract<23:16>(v14807)
  t1026 = extract<15:8>(v14807)
  t1027 = extract<63:56>(v14841)
  t1028 = extract<55:48>(v14841)
  t1029 = extract<47:40>(v14841)
  t1030 = extract<39:32>(v14841)
  t1031 = extract<31:24>(v14841)
  t1032 = extract<23:16>(v14841)
  t1033 = extract<15:8>(v14841)
  t1034 = extract<7:0>(v15063)
  t1035 = (0x2 * extract<7:0>(v15063))
  t1036 = (0x3 * extract<7:0>(v15063))
  t1037 = (0x4 * extract<7:0>(v15063))
  t1038 = (0x5 * extract<7:0>(v15063))
  t1039 = (0x6 * extract<7:0>(v15063))
  t1040 = (0x7 * extract<7:0>(v15063))
  t1041 = (0x8 * extract<7:0>(v15063))
  t1042 = (0x9 * extract<7:0>(v15063))
  t1043 = (0xa * extract<7:0>(v15063))
  t1044 = (0xb * extract<7:0>(v15063))
  t1045 = (0xc * extract<7:0>(v15063))
  t1046 = (0xd * extract<7:0>(v15063))
  t1047 = (0xe * extract<7:0>(v15063))
  t1048 = (0xf * extract<7:0>(v15063))
  t1049 = (0x10 * extract<7:0>(v15063))
  t1050 = (0x11 * extract<7:0>(v15063))
  t1051 = (0x12 * extract<7:0>(v15063))
  t1052 = (0x13 * extract<7:0>(v15063))
  t1053 = (0x14 * extract<7:0>(v15063))
  t1054 = (0x15 * extract<7:0>(v15063))
  t1055 = (0x16 * extract<7:0>(v15063))
  t1056 = (0x17 * extract<7:0>(v15063))
  t1057 = (0x18 * extract<7:0>(v15063))
  t1058 = (0x19 * extract<7:0>(v15063))
  t1059 = (0x1a * extract<7:0>(v15063))
  t1060 = (0x1b * extract<7:0>(v15063))
  t1061 = (0x1c * extract<7:0>(v15063))
  t1062 = (0x1d * extract<7:0>(v15063))
  t1063 = (0x1e * extract<7:0>(v15063))
  t1064 = (0x1f * extract<7:0>(v15063))
  t1065 = (0x20 * extract<7:0>(v15063))
  t1066 = (0x21 * extract<7:0>(v15063))
  t1067 = (0x22 * extract<7:0>(v15063))
  t1068 = (0x23 * extract<7:0>(v15063))
  t1069 = (0x24 * extract<7:0>(v15063))
  t1070 = (0x25 * extract<7:0>(v15063))
  t1071 = (0x26 * extract<7:0>(v15063))
  t1072 = (0x27 * extract<7:0>(v15063))
  t1073 = (0x28 * extract<7:0>(v15063))
  t1074 = (0x29 * extract<7:0>(v15063))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180de3352: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807b8637: mov rbp, rsp
    rbp = v2770;

    // 0x1807b8641: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x1807b864d: mov r15, qword ptr [r12 + 0x170]
    r15 = v2411;

    // 0x1807b8655: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1807b868e: mov rsi, rcx
    rsi = v2838;

    // 0x1807b8691: mov r9, rcx
    r9 = v2838;

    // 0x1807b8694: xor rsi, r10
    rsi = v2840;

    // 0x1807b869b: mov rcx, rsi
    rcx = v2853;

    // 0x1807b86a2: mov r8, rsi
    r8 = v2853;

    // 0x1807b86b6: mov r10, r8
    r10 = v2897;

    // 0x1807b86c3: mov r8, r9
    r8 = v2844;

    // 0x1807b86c6: mov r11, r9
    r11 = v2844;

    // 0x1807b86c9: xor r8, rsi
    r8 = v2903;

    // 0x1807b86d0: mov rcx, r8
    rcx = v2916;

    // 0x1807b86d7: mov r9, r8
    r9 = v2916;

    // 0x1807b86eb: mov r13, r10
    r13 = v2901;

    // 0x1807b8714: mov r8, r11
    r8 = v2907;

    // 0x1807b871e: xor r8, rsi
    r8 = v3004;

    // 0x1807b8725: mov rcx, r8
    rcx = v3026;

    // 0x1807b872c: mov r10, r8
    r10 = v3026;

    // 0x1807b8777: mov r8, r11
    r8 = v2907;

    // 0x1807b877a: xor r8, rsi
    r8 = v3134;

    // 0x1807b8781: mov rcx, r8
    rcx = v3145;

    // 0x1807b8788: mov r10, r8
    r10 = v3145;

    // 0x1807b87c3: imul rcx, rdi
    rcx = v2882;

    // 0x1807b881b: imul rdx, rsi
    rdx = v3329;

    // 0x1807b883a: mov rsi, r14
    rsi = v2807;

    // 0x1807b884a: mov rdx, rcx
    rdx = v3391;

    // 0x1807b884d: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1807b885c: mov rax, r9
    rax = v3401;

    // 0x1807b885f: xor rax, r8
    rax = t1;

    // 0x1807b8862: imul rax, r8
    rax = t2;

    // 0x1807b8866: mov rcx, rax
    rcx = v3414;

    // 0x1807b8869: shr rcx, 0x3c
    rcx = t3;

    // 0x1807b886d: mov rdi, rax
    rdi = v3414;

    // 0x1807b8870: shr rdi, 0x20
    rdi = t4;

    // 0x1807b8874: shr rdi, cl
    rdi = t5;

    // 0x1807b8877: xor rdi, rax
    rdi = t6;

    // 0x1807b8884: mov rbx, r9
    rbx = v3401;

    // 0x1807b8887: xor rbx, rax
    rbx = t7;

    // 0x1807b888a: imul rbx, rax
    rbx = t8;

    // 0x1807b888e: mov rcx, rbx
    rcx = v3461;

    // 0x1807b8891: shr rcx, 0x3c
    rcx = t9;

    // 0x1807b8895: mov r10, rbx
    r10 = v3461;

    // 0x1807b8898: shr r10, 0x20
    r10 = t10;

    // 0x1807b889c: shr r10, cl
    r10 = t11;

    // 0x1807b889f: imul rdi, r8
    rdi = t12;

    // 0x1807b88a3: xor r10, rbx
    r10 = t13;

    // 0x1807b88a6: imul r10, rax
    r10 = t14;

    // 0x1807b88aa: xor r10, rdi
    r10 = t15;

    // 0x1807b88b7: mov r8, r9
    r8 = v3401;

    // 0x1807b88ba: xor r8, rax
    r8 = t16;

    // 0x1807b88bd: imul r8, rax
    r8 = t17;

    // 0x1807b88c1: mov rcx, r8
    rcx = v3523;

    // 0x1807b88c4: shr rcx, 0x3c
    rcx = t18;

    // 0x1807b88c8: mov rbx, r8
    rbx = v3523;

    // 0x1807b88cb: shr rbx, 0x20
    rbx = t19;

    // 0x1807b88cf: shr rbx, cl
    rbx = t20;

    // 0x1807b88dc: xor rcx, r10
    rcx = t21;

    // 0x1807b88df: xor rbx, r8
    rbx = t22;

    // 0x1807b88e2: imul rbx, rax
    rbx = t23;

    // 0x1807b88f2: xor rbx, rdi
    rbx = t24;

    // 0x1807b88ff: xor rax, rbx
    rax = t25;

    // 0x1807b8904: or rax, rcx
    rax = t26;

    // 0x1807b8907: sete bl
    rbx = t27;

    // 0x1807b8914: mov r8, r9
    r8 = v3401;

    // 0x1807b8917: xor r8, rax
    r8 = t28;

    // 0x1807b891a: imul r8, rax
    r8 = t29;

    // 0x1807b891e: mov rcx, r8
    rcx = v3633;

    // 0x1807b8921: shr rcx, 0x3c
    rcx = t30;

    // 0x1807b8925: mov r10, r8
    r10 = v3633;

    // 0x1807b8928: shr r10, 0x20
    r10 = t31;

    // 0x1807b892c: shr r10, cl
    r10 = t32;

    // 0x1807b892f: xor r10, r8
    r10 = t33;

    // 0x1807b8932: imul r10, rax
    r10 = t34;

    // 0x1807b8936: xor r10, rdi
    r10 = t35;

    // 0x1807b8949: sete r11b
    r11 = t36;

    // 0x1807b894d: and r11d, ebx
    r11 = t37;

    // 0x1807b895a: mov rax, r15
    rax = v2805;

    // 0x1807b895d: xor rax, r10
    rax = v3707;

    // 0x1807b8964: mov rcx, rax
    rcx = v3718;

    // 0x1807b896b: mov r8, rax
    r8 = v3718;

    // 0x1807b897f: mov r14, r15
    r14 = v2805;

    // 0x1807b8982: xor r14, rbx
    r14 = v3747;

    // 0x1807b8989: mov rcx, r14
    rcx = v3758;

    // 0x1807b8990: mov r13, r14
    r13 = v3758;

    // 0x1807b89c2: mov rbx, r15
    rbx = v2805;

    // 0x1807b89c5: xor rbx, r10
    rbx = v3825;

    // 0x1807b89cc: mov rcx, rbx
    rcx = v3836;

    // 0x1807b89d3: mov r14, rbx
    r14 = v3836;

    // 0x1807b8a05: xor r15, rax
    r15 = v3910;

    // 0x1807b8a0c: mov rcx, r15
    rcx = v3919;

    // 0x1807b8a13: mov r10, r15
    r10 = v3919;

    // 0x1807b8a43: mov r12, qword ptr [r12 + 0xb8]
    r12 = v2054;

    // 0x1807b8a55: mov r13, r12
    r13 = v4006;

    // 0x1807b8a58: xor r13, r10
    r13 = t38;

    // 0x1807b8a5b: imul r13, r10
    r13 = t39;

    // 0x1807b8a5f: mov rcx, r13
    rcx = v4019;

    // 0x1807b8a62: shr rcx, 0x3c
    rcx = t40;

    // 0x1807b8a66: mov r14, r13
    r14 = v4019;

    // 0x1807b8a69: shr r14, 0x20
    r14 = t41;

    // 0x1807b8a6d: shr r14, cl
    r14 = t42;

    // 0x1807b8a7a: mov r15, r12
    r15 = v4006;

    // 0x1807b8a7d: xor r15, rdx
    r15 = t43;

    // 0x1807b8a80: imul r15, rdx
    r15 = t44;

    // 0x1807b8a84: mov rcx, r15
    rcx = v4059;

    // 0x1807b8a87: shr rcx, 0x3c
    rcx = t45;

    // 0x1807b8a8b: mov rax, r15
    rax = v4059;

    // 0x1807b8a8e: shr rax, 0x20
    rax = t46;

    // 0x1807b8a92: shr rax, cl
    rax = t47;

    // 0x1807b8a95: xor r14, r13
    r14 = t48;

    // 0x1807b8a98: imul r14, r10
    r14 = t49;

    // 0x1807b8a9c: xor rax, r15
    rax = t50;

    // 0x1807b8a9f: imul rax, rdx
    rax = t51;

    // 0x1807b8aa3: xor rax, r14
    rax = t52;

    // 0x1807b8aa6: mov rdx, r12
    rdx = v4006;

    // 0x1807b8ab3: xor rdx, rbx
    rdx = t53;

    // 0x1807b8ab6: imul rdx, rbx
    rdx = t54;

    // 0x1807b8aba: mov rcx, rdx
    rcx = v4128;

    // 0x1807b8abd: shr rcx, 0x3c
    rcx = t55;

    // 0x1807b8ac1: mov r10, rdx
    r10 = v4128;

    // 0x1807b8ac4: shr r10, 0x20
    r10 = t56;

    // 0x1807b8ac8: shr r10, cl
    r10 = t57;

    // 0x1807b8ad5: xor rcx, rax
    rcx = t58;

    // 0x1807b8ad8: xor r10, rdx
    r10 = t59;

    // 0x1807b8adb: imul r10, rbx
    r10 = t60;

    // 0x1807b8adf: xor r10, r14
    r10 = t61;

    // 0x1807b8af3: xor rax, r10
    rax = t62;

    // 0x1807b8af6: mov r13, rsi
    r13 = v3387;

    // 0x1807b8b03: or rax, rcx
    rax = t63;

    // 0x1807b8b06: sete al
    rax = t64;

    // 0x1807b8b13: mov r10, r12
    r10 = v4006;

    // 0x1807b8b16: xor r10, rdx
    r10 = t65;

    // 0x1807b8b19: imul r10, rdx
    r10 = t66;

    // 0x1807b8b1d: mov rcx, r10
    rcx = v4239;

    // 0x1807b8b20: shr rcx, 0x3c
    rcx = t67;

    // 0x1807b8b24: mov r15, r10
    r15 = v4239;

    // 0x1807b8b27: shr r15, 0x20
    r15 = t68;

    // 0x1807b8b2b: shr r15, cl
    r15 = t69;

    // 0x1807b8b2e: xor r15, r10
    r15 = t70;

    // 0x1807b8b31: imul r15, rdx
    r15 = t71;

    // 0x1807b8b35: and al, bl
    rax = t72;

    // 0x1807b8b37: xor r15, r14
    r15 = t73;

    // 0x1807b8b4c: sete cl
    rcx = t74;

    // 0x1807b8b4f: movzx eax, al
    rax = t75;

    // 0x1807b8b52: and ecx, eax
    rcx = t76;

    // 0x1807b8b6b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3101;

    // 0x1807b8b6f: or rsi, r8
    rsi = v4356;

    // 0x1807b8b72: mov rax, qword ptr [rbp - 0x40]
    rax = v2989;

    // 0x1807b8b76: or rax, qword ptr [rbp - 0x30]
    rax = v3209;

    // 0x1807b8b7d: or rdx, rcx
    rdx = t77;

    // 0x1807b8b84: or rsi, rdx
    rsi = v4383;

    // 0x1807b8b87: or rsi, rax
    rsi = v4401;

    // 0x1807b8b94: imul rax, rsi
    rax = t78;

    // 0x1807b8ba2: add rcx, rax
    rcx = t79;

    // 0x1807b8ba5: mov r8, rcx
    r8 = v4423;

    // 0x1807b8bb2: xor r9, rax
    r9 = t80;

    // 0x1807b8bb5: imul r9, rax
    r9 = t81;

    // 0x1807b8bb9: mov rcx, r9
    rcx = v4442;

    // 0x1807b8bbc: shr rcx, 0x3c
    rcx = t82;

    // 0x1807b8bc0: mov rdx, r9
    rdx = v4442;

    // 0x1807b8bc3: shr rdx, 0x20
    rdx = t83;

    // 0x1807b8bc7: shr rdx, cl
    rdx = t84;

    // 0x1807b8bca: xor rdx, r9
    rdx = t85;

    // 0x1807b8bcd: imul rdx, rax
    rdx = t86;

    // 0x1807b8bd1: xor rdx, rdi
    rdx = t87;

    // 0x1807b8bde: add rax, rdx
    rax = t88;

    // 0x1807b8be1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2673;

    // 0x1807b8be5: imul r8, qword ptr [rbx + 0x178]
    r8 = t89;

    // 0x1807b8c02: imul rcx, r11
    rcx = t90;

    // 0x1807b8c06: add rcx, qword ptr [rbx + 0x50]
    rcx = t91;

    // 0x1807b8c0e: imul rax, r11
    rax = t92;

    // 0x1807b8c1e: mov r11, r13
    r11 = v4204;

    // 0x1807b8c35: mov r8, r12
    r8 = v4006;

    // 0x1807b8c38: xor r8, rdi
    r8 = t93;

    // 0x1807b8c3b: imul r8, rdi
    r8 = t94;

    // 0x1807b8c3f: mov rcx, r8
    rcx = v4599;

    // 0x1807b8c42: shr rcx, 0x3c
    rcx = t95;

    // 0x1807b8c46: mov rsi, r8
    rsi = v4599;

    // 0x1807b8c49: shr rsi, 0x20
    rsi = t96;

    // 0x1807b8c4d: shr rsi, cl
    rsi = t97;

    // 0x1807b8c5a: mov r10, r12
    r10 = v4006;

    // 0x1807b8c5d: xor r10, r9
    r10 = t98;

    // 0x1807b8c60: imul r10, r9
    r10 = t99;

    // 0x1807b8c64: mov rcx, r10
    rcx = v4639;

    // 0x1807b8c67: shr rcx, 0x3c
    rcx = t100;

    // 0x1807b8c6b: mov r15, r10
    r15 = v4639;

    // 0x1807b8c6e: shr r15, 0x20
    r15 = t101;

    // 0x1807b8c72: shr r15, cl
    r15 = t102;

    // 0x1807b8c75: xor rsi, r8
    rsi = t103;

    // 0x1807b8c78: imul rsi, rdi
    rsi = t104;

    // 0x1807b8c7c: xor r15, r10
    r15 = t105;

    // 0x1807b8c7f: imul r15, r9
    r15 = t106;

    // 0x1807b8c83: xor r15, rsi
    r15 = t107;

    // 0x1807b8c90: xor rdi, r15
    rdi = t108;

    // 0x1807b8c9d: mov r9, r12
    r9 = v4006;

    // 0x1807b8ca0: xor r9, r8
    r9 = t109;

    // 0x1807b8ca3: imul r9, r8
    r9 = t110;

    // 0x1807b8ca7: mov rcx, r9
    rcx = v4717;

    // 0x1807b8caa: shr rcx, 0x3c
    rcx = t111;

    // 0x1807b8cae: mov r10, r9
    r10 = v4717;

    // 0x1807b8cb1: shr r10, 0x20
    r10 = t112;

    // 0x1807b8cb5: shr r10, cl
    r10 = t113;

    // 0x1807b8cb8: xor r10, r9
    r10 = t114;

    // 0x1807b8cbb: imul r10, r8
    r10 = t115;

    // 0x1807b8cbf: xor r10, rsi
    r10 = t116;

    // 0x1807b8ccc: xor rcx, r10
    rcx = t117;

    // 0x1807b8ce3: mov r9, r10
    r9 = v4793;

    // 0x1807b8ce6: sub r9, rax
    r9 = t118;

    // 0x1807b8ce9: imul r9, r8
    r9 = v4797;

    // 0x1807b8ced: or rcx, rdi
    rcx = t119;

    // 0x1807b8cf0: sete dil
    rdi = t120;

    // 0x1807b8cfe: mov r14, r12
    r14 = v4006;

    // 0x1807b8d01: xor r14, r15
    r14 = t121;

    // 0x1807b8d04: imul r14, r15
    r14 = t122;

    // 0x1807b8d08: mov rcx, r14
    rcx = v4829;

    // 0x1807b8d0b: shr rcx, 0x3c
    rcx = t123;

    // 0x1807b8d0f: mov r13, r14
    r13 = v4829;

    // 0x1807b8d12: shr r13, 0x20
    r13 = t124;

    // 0x1807b8d16: shr r13, cl
    r13 = t125;

    // 0x1807b8d19: mov r8, qword ptr [rbx]
    r8 = v2710;

    // 0x1807b8d20: mov r8, qword ptr [rbx + 0x78]
    r8 = v2048;

    // 0x1807b8d24: mov r11, qword ptr [rbx + 0x80]
    r11 = v2049;

    // 0x1807b8d39: mov r11, qword ptr [rbp - 0x10]
    r11 = v3572;

    // 0x1807b8d3d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3359;

    // 0x1807b8d45: xor r13, r14
    r13 = t126;

    // 0x1807b8d48: imul r13, r15
    r13 = t127;

    // 0x1807b8d4c: and dl, dil
    rdx = t128;

    // 0x1807b8d4f: xor r13, rsi
    r13 = t129;

    // 0x1807b8d62: sete r14b
    r14 = t130;

    // 0x1807b8d66: movzx ecx, dl
    rcx = t131;

    // 0x1807b8d69: and r14d, ecx
    r14 = t132;

    // 0x1807b8d76: mov r11, r12
    r11 = v4006;

    // 0x1807b8d79: xor r11, rdx
    r11 = t133;

    // 0x1807b8d7c: imul r11, rdx
    r11 = t134;

    // 0x1807b8d80: mov rcx, r11
    rcx = v4970;

    // 0x1807b8d83: shr rcx, 0x3c
    rcx = t135;

    // 0x1807b8d87: mov rdi, r11
    rdi = v4970;

    // 0x1807b8d8a: shr rdi, 0x20
    rdi = t136;

    // 0x1807b8d8e: shr rdi, cl
    rdi = t137;

    // 0x1807b8d91: xor rdi, r11
    rdi = t138;

    // 0x1807b8d94: imul rdi, rdx
    rdi = t139;

    // 0x1807b8d98: xor rdi, rsi
    rdi = t140;

    // 0x1807b8d9b: add r9, rax
    r9 = t141;

    // 0x1807b8d9e: mov rax, rdi
    rax = v5010;

    // 0x1807b8da1: sub rax, r9
    rax = t142;

    // 0x1807b8dae: add rdx, rax
    rdx = t143;

    // 0x1807b8db1: imul rdx, r14
    rdx = t144;

    // 0x1807b8db5: add rdx, r9
    rdx = t145;

    // 0x1807b8db8: mov rax, qword ptr [rbp - 0x60]
    rax = v4204;

    // 0x1807b8dcb: sub rsi, rdx
    rsi = t146;

    // 0x1807b8dd5: imul rsi, rax
    rsi = v5070;

    // 0x1807b8ddc: mov rax, qword ptr [rbp - 0x80]
    rax = v3975;

    // 0x1807b8dfd: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2907;

    // 0x1807b8e04: xor r11, rax
    r11 = v5136;

    // 0x1807b8e0b: mov rcx, r11
    rcx = v5147;

    // 0x1807b8e12: mov rbx, r11
    rbx = v5147;

    // 0x1807b8e37: sub rbx, rdx
    rbx = t147;

    // 0x1807b8e3a: sub rbx, rsi
    rbx = t148;

    // 0x1807b8e47: xor r12, r15
    r12 = t149;

    // 0x1807b8e4a: imul r12, r15
    r12 = t150;

    // 0x1807b8e4e: mov rcx, r12
    rcx = v5229;

    // 0x1807b8e51: shr rcx, 0x3c
    rcx = t151;

    // 0x1807b8e55: mov r11, r12
    r11 = v5229;

    // 0x1807b8e58: shr r11, 0x20
    r11 = t152;

    // 0x1807b8e5c: shr r11, cl
    r11 = t153;

    // 0x1807b8e69: add rcx, rbx
    rcx = t154;

    // 0x1807b8e6c: xor r11, r12
    r11 = t155;

    // 0x1807b8e6f: imul r11, r15
    r11 = t156;

    // 0x1807b8e73: xor r11, qword ptr [rbp - 0x88]
    r11 = t157;

    // 0x1807b8e7a: imul rcx, r9
    rcx = v5260;

    // 0x1807b8e7e: lea rbx, [rsi + rcx]
    rbx = t158;

    // 0x1807b8e82: add rbx, rdx
    rbx = t159;

    // 0x1807b8e85: mov r15, r11
    r15 = v5279;

    // 0x1807b8e88: sub r15, rdx
    r15 = t160;

    // 0x1807b8e8b: sub r15, rsi
    r15 = t161;

    // 0x1807b8e8e: sub r15, rcx
    r15 = t162;

    // 0x1807b8e91: sub r10, rbx
    r10 = t163;

    // 0x1807b8e98: imul r10, rcx
    r10 = v5326;

    // 0x1807b8e9c: sub r15, r10
    r15 = t164;

    // 0x1807b8ea9: add rsi, r15
    rsi = t165;

    // 0x1807b8eac: mov r13, qword ptr [rbp - 0x70]
    r13 = v4858;

    // 0x1807b8eb0: add rbx, r13
    rbx = t166;

    // 0x1807b8eb3: add rbx, r10
    rbx = t167;

    // 0x1807b8ec0: add rdx, rbx
    rdx = t168;

    // 0x1807b8ec3: mov r15, qword ptr [rbp - 0x28]
    r15 = v4312;

    // 0x1807b8ec7: imul rsi, r15
    rsi = t169;

    // 0x1807b8ecb: add rdx, rsi
    rdx = t170;

    // 0x1807b8ed8: mov r10, qword ptr [rbp - 0x60]
    r10 = v4204;

    // 0x1807b8eec: or r10, qword ptr [rbp - 0x30]
    r10 = v4383;

    // 0x1807b8ef0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3572;

    // 0x1807b8ef4: sub r8, rbx
    r8 = t171;

    // 0x1807b8ef7: or r10, r9
    r10 = t172;

    // 0x1807b8efa: imul r8, r10
    r8 = t173;

    // 0x1807b8efe: add r8, rbx
    r8 = t174;

    // 0x1807b8f01: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1807b8f0e: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4873;

    // 0x1807b8f12: sub rbx, rsi
    rbx = t175;

    // 0x1807b8f1f: add r8, rbx
    r8 = t176;

    // 0x1807b8f22: imul r8, r10
    r8 = t177;

    // 0x1807b8f33: add r10, r8
    r10 = t178;

    // 0x1807b8f3e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4501;

    // 0x1807b8f54: add rsi, rdi
    rsi = t179;

    // 0x1807b8f61: mov r10, r13
    r10 = v5358;

    // 0x1807b8f67: mov r13, qword ptr [rbp - 0x18]
    r13 = v4775;

    // 0x1807b8f6b: imul r8, r13
    r8 = v5564;

    // 0x1807b8f7c: imul rdi, r14
    rdi = t180;

    // 0x1807b8f80: imul rsi, r14
    rsi = t181;

    // 0x1807b8f84: sub r11, rsi
    r11 = t182;

    // 0x1807b8f87: add rsi, r10
    rsi = t183;

    // 0x1807b8f8d: sub r10, rdi
    r10 = t184;

    // 0x1807b8f90: add rax, r10
    rax = t185;

    // 0x1807b8f93: imul rax, r9
    rax = v5628;

    // 0x1807b8f97: sub r10, rax
    r10 = t186;

    // 0x1807b8fa4: add rbx, r10
    rbx = t187;

    // 0x1807b8fa7: add rdi, r8
    rdi = t188;

    // 0x1807b8faa: add rdi, rax
    rdi = t189;

    // 0x1807b8fad: imul rbx, rcx
    rbx = v5650;

    // 0x1807b8fb1: add rdi, rbx
    rdi = t190;

    // 0x1807b8fbe: sub rax, rdi
    rax = t191;

    // 0x1807b8fcb: add r8, rdi
    r8 = t192;

    // 0x1807b8fce: imul rax, r15
    rax = t193;

    // 0x1807b8fd2: add r8, rax
    r8 = t194;

    // 0x1807b8fe7: add rax, r11
    rax = t195;

    // 0x1807b8ff4: add rdi, rsi
    rdi = t196;

    // 0x1807b8ff7: imul rax, r15
    rax = t197;

    // 0x1807b8ffb: add rdi, rax
    rdi = t198;

    // 0x1807b9010: imul rdi, qword ptr [rbp - 0x90]
    rdi = t199;

    // 0x1807b9022: lea rax, [rdi + rsi]
    rax = t200;

    // 0x1807b9026: imul rax, r13
    rax = v5780;

    // 0x1807b902a: sub rdi, rax
    rdi = t201;

    // 0x1807b9037: add r8, rdi
    r8 = t202;

    // 0x1807b903a: imul r8, r14
    r8 = t203;

    // 0x1807b903e: sub rdi, r8
    rdi = t204;

    // 0x1807b904b: add r10, rdi
    r10 = t205;

    // 0x1807b904e: imul r10, qword ptr [rbp - 0x38]
    r10 = v5818;

    // 0x1807b9053: sub rdi, r10
    rdi = t206;

    // 0x1807b9060: add r11, rdi
    r11 = t207;

    // 0x1807b9063: imul r11, r9
    r11 = v5840;

    // 0x1807b9067: sub rdi, r11
    rdi = t208;

    // 0x1807b906a: add rsi, rdi
    rsi = t209;

    // 0x1807b906d: imul rsi, rcx
    rsi = v5860;

    // 0x1807b9071: sub rdi, rsi
    rdi = t210;

    // 0x1807b907e: add rcx, rdi
    rcx = t211;

    // 0x1807b9081: imul rcx, r15
    rcx = t212;

    // 0x1807b9085: add rax, qword ptr [rbp - 0x40]
    rax = t213;

    // 0x1807b9089: add rax, r8
    rax = t214;

    // 0x1807b908c: add rax, r10
    rax = t215;

    // 0x1807b908f: add rax, r11
    rax = t216;

    // 0x1807b9092: add rax, rsi
    rax = t217;

    // 0x1807b9095: add rax, rcx
    rax = t218;

    // 0x1807b90a2: add rcx, rax
    rcx = t219;

    // 0x1807b90a5: add rcx, rdx
    rcx = t220;

    // 0x1807b90af: pop rbp
    rbp = v2057;

    // 0x180d8228a: mov rbp, rsp
    rbp = v5973;

    // 0x180d82294: mov rax, qword ptr [r12]
    rax = v5392;

    // 0x180d8229f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d822ab: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d822b4: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180d822c0: mov rax, qword ptr [r12 + 0x78]
    rax = v5452;

    // 0x180d822c9: mov r8, qword ptr [r12 + 0x198]
    r8 = v5710;

    // 0x180d822db: xor rax, r8
    rax = t221;

    // 0x180d82301: seta dil
    rdi = t222;

    // 0x180d82305: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5518;

    // 0x180d8231e: xor rcx, r8
    rcx = t223;

    // 0x180d82321: sub rcx, rax
    rcx = t224;

    // 0x180d8232e: add rdx, rcx
    rdx = t225;

    // 0x180d82331: mov r13, qword ptr [r12 + 0xa0]
    r13 = v2055;

    // 0x180d82340: imul rdx, rdi
    rdx = t226;

    // 0x180d82344: mov r15, rdi
    r15 = v6102;

    // 0x180d8234b: add rax, rsi
    rax = t227;

    // 0x180d8234e: add rax, rdx
    rax = t228;

    // 0x180d82351: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180d82360: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180d8236c: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180d8238a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180d82399: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180d823a8: mov ecx, dword ptr [r12 + 0x178]
    rcx = t229;

    // 0x180d823cf: xor rax, r8
    rax = t230;

    // 0x180d823d9: mov rcx, rdx
    rcx = v6203;

    // 0x180d823df: add rcx, rax
    rcx = t231;

    // 0x180d823ec: add r11, rcx
    r11 = t232;

    // 0x180d823f9: xor rax, r8
    rax = t233;

    // 0x180d82403: sub r13, rcx
    r13 = t234;

    // 0x180d82406: add rax, r13
    rax = t235;

    // 0x180d82413: add rcx, rax
    rcx = t236;

    // 0x180d82424: mov r9, rsi
    r9 = v6280;

    // 0x180d82427: mov rax, rsi
    rax = v6280;

    // 0x180d8242a: xor rax, r10
    rax = v6380;

    // 0x180d82431: mov rcx, rax
    rcx = v6393;

    // 0x180d82438: mov r8, rax
    r8 = v6393;

    // 0x180d8244f: mov r14, rsi
    r14 = v6280;

    // 0x180d82452: xor r14, rbx
    r14 = v6429;

    // 0x180d82459: mov rcx, r14
    rcx = v6440;

    // 0x180d82460: mov rax, r14
    rax = v6440;

    // 0x180d82475: imul r11, r15
    r11 = t237;

    // 0x180d82499: mov r10, rsi
    r10 = v6280;

    // 0x180d8249c: xor r10, r8
    r10 = v6511;

    // 0x180d824a3: mov rcx, r10
    rcx = v6522;

    // 0x180d824aa: mov rbx, r10
    rbx = v6522;

    // 0x180d824dd: mov r10, r9
    r10 = v6382;

    // 0x180d824e0: xor r10, r8
    r10 = v6585;

    // 0x180d824e7: mov rcx, r10
    rcx = v6596;

    // 0x180d824ee: mov rbx, r10
    rbx = v6596;

    // 0x180d82526: mov rbx, rcx
    rbx = v6668;

    // 0x180d82529: mov rsi, rcx
    rsi = v6668;

    // 0x180d8252c: xor rbx, r10
    rbx = v6670;

    // 0x180d82533: mov rcx, rbx
    rcx = v6683;

    // 0x180d8253a: mov r8, rbx
    r8 = v6683;

    // 0x180d82551: mov r14, rsi
    r14 = v6674;

    // 0x180d82554: xor r14, rbx
    r14 = v6719;

    // 0x180d8255b: mov rcx, r14
    rcx = v6730;

    // 0x180d82562: mov r15, r14
    r15 = v6730;

    // 0x180d82596: mov r14, rsi
    r14 = v6674;

    // 0x180d82599: xor r14, r10
    r14 = v6800;

    // 0x180d825a0: mov rcx, r14
    rcx = v6811;

    // 0x180d825a7: mov r15, r14
    r15 = v6811;

    // 0x180d825d6: mov r15, rsi
    r15 = v6674;

    // 0x180d825d9: xor r15, r14
    r15 = v6870;

    // 0x180d825e0: mov rcx, r15
    rcx = v6881;

    // 0x180d825ee: mov r12, r15
    r12 = v6881;

    // 0x180d82648: mov r10, rcx
    r10 = v7049;

    // 0x180d8264b: mov rdx, rcx
    rdx = v7049;

    // 0x180d8264e: xor r10, rax
    r10 = v7051;

    // 0x180d82655: mov rcx, r10
    rcx = v7064;

    // 0x180d8265c: mov rbx, r10
    rbx = v7064;

    // 0x180d82673: mov r15, rdx
    r15 = v7055;

    // 0x180d82676: xor r15, r10
    r15 = v7100;

    // 0x180d8267d: mov rcx, r15
    rcx = v7111;

    // 0x180d82684: mov r14, r15
    r14 = v7111;

    // 0x180d826a6: mov r15, rdx
    r15 = v7055;

    // 0x180d826ad: xor r15, rax
    r15 = v7162;

    // 0x180d826b4: mov rcx, r15
    rcx = v7184;

    // 0x180d826bb: mov r12, r15
    r12 = v7184;

    // 0x180d826d2: mov rdi, rcx
    rdi = v7215;

    // 0x180d8270e: mov r15, rdx
    r15 = v7055;

    // 0x180d82711: xor r15, r14
    r15 = v7298;

    // 0x180d82718: mov rcx, r15
    rcx = v7309;

    // 0x180d8271f: mov r12, r15
    r12 = v7309;

    // 0x180d8274a: mov rdi, rcx
    rdi = v7369;

    // 0x180d8275b: xor rax, qword ptr [rbp - 0x18]
    rax = t238;

    // 0x180d8275f: add rax, r13
    rax = t239;

    // 0x180d8276c: add r13, rax
    r13 = t240;

    // 0x180d82779: mov rdx, rsi
    rdx = v6674;

    // 0x180d8277c: mov rax, rsi
    rax = v6674;

    // 0x180d8277f: xor rax, r12
    rax = v7416;

    // 0x180d82786: mov rcx, rax
    rcx = v7429;

    // 0x180d8278d: mov r15, rax
    r15 = v7429;

    // 0x180d827a4: mov rax, rdx
    rax = v7418;

    // 0x180d827a7: mov r14, rdx
    r14 = v7418;

    // 0x180d827aa: xor rax, rsi
    rax = v7465;

    // 0x180d827b1: mov rcx, rax
    rcx = v7478;

    // 0x180d827b8: mov rdx, rax
    rdx = v7478;

    // 0x180d827cd: mov rax, qword ptr [rbp - 0x10]
    rax = v6361;

    // 0x180d827f7: mov rsi, r14
    rsi = v7469;

    // 0x180d827fe: xor rsi, rax
    rsi = v7558;

    // 0x180d82805: mov rcx, rsi
    rcx = v7580;

    // 0x180d8280c: mov r15, rsi
    r15 = v7580;

    // 0x180d8283b: mov rax, r14
    rax = v7469;

    // 0x180d8283e: xor rax, rdi
    rax = v7639;

    // 0x180d82845: mov rcx, rax
    rcx = v7650;

    // 0x180d8284c: mov rsi, rax
    rsi = v7650;

    // 0x180d8287e: mov rsi, r9
    rsi = v6382;

    // 0x180d82881: xor rsi, rdx
    rsi = v7716;

    // 0x180d82888: mov rcx, rsi
    rcx = v7727;

    // 0x180d8288f: mov rax, rsi
    rax = v7727;

    // 0x180d82899: mov ecx, dword ptr [rbp - 0x30]
    rcx = t229;

    // 0x180d828b8: mov rsi, r9
    rsi = v6382;

    // 0x180d828bb: mov r8, r9
    r8 = v6382;

    // 0x180d828be: xor rsi, rdx
    rsi = v7778;

    // 0x180d828c5: mov rcx, rsi
    rcx = v7791;

    // 0x180d828cc: mov rdi, rsi
    rdi = v7791;

    // 0x180d828fe: mov rsi, r8
    rsi = v7782;

    // 0x180d82901: xor rsi, rdx
    rsi = v7847;

    // 0x180d82908: mov rcx, rsi
    rcx = v7869;

    // 0x180d8290f: mov r11, rsi
    r11 = v7869;

    // 0x180d8292d: mov rsi, r8
    rsi = v7782;

    // 0x180d82930: xor rsi, rdx
    rsi = v7916;

    // 0x180d82937: mov rcx, rsi
    rcx = v7927;

    // 0x180d8293e: mov rdi, rsi
    rdi = v7927;

    // 0x180d82955: or rcx, r9
    rcx = v7840;

    // 0x180d82974: or rax, rcx
    rax = v7965;

    // 0x180d829bb: mov r15, rcx
    r15 = v8111;

    // 0x180d829be: mov rdi, rcx
    rdi = v8111;

    // 0x180d829c1: xor r15, rax
    r15 = v8113;

    // 0x180d829c8: mov rcx, r15
    rcx = v8126;

    // 0x180d829cf: mov r9, r15
    r9 = v8126;

    // 0x180d829e3: mov rsi, rdi
    rsi = v8117;

    // 0x180d829e6: xor rsi, rdx
    rsi = v8155;

    // 0x180d829ed: mov rcx, rsi
    rcx = v8166;

    // 0x180d829f4: mov r8, rsi
    r8 = v8166;

    // 0x180d82a0f: mov r11, r8
    r11 = v8213;

    // 0x180d82a29: mov r8, rdi
    r8 = v8117;

    // 0x180d82a33: mov rsi, rdi
    rsi = v8117;

    // 0x180d82a36: xor rsi, rdx
    rsi = v8235;

    // 0x180d82a3d: mov rcx, rsi
    rcx = v8259;

    // 0x180d82a44: mov rdi, rsi
    rdi = v8259;

    // 0x180d82a76: mov rsi, r8
    rsi = v8237;

    // 0x180d82a79: xor rsi, rdx
    rsi = v8326;

    // 0x180d82a80: mov rcx, rsi
    rcx = v8337;

    // 0x180d82a87: mov rdi, rsi
    rdi = v8337;

    // 0x180d82ad2: mov rax, qword ptr [rbp - 0x10]
    rax = v7524;

    // 0x180d82ad6: sub r13, rax
    r13 = v8477;

    // 0x180d82ae0: add rax, r11
    rax = v8491;

    // 0x180d82af8: mov rdx, r8
    rdx = v8505;

    // 0x180d82afb: xor rdx, rax
    rdx = v8507;

    // 0x180d82b02: mov rcx, rdx
    rcx = v8518;

    // 0x180d82b09: mov rdi, rdx
    rdi = v8518;

    // 0x180d82b24: mov rdx, r8
    rdx = v8505;

    // 0x180d82b27: xor rdx, rax
    rdx = v8558;

    // 0x180d82b2e: mov rcx, rdx
    rcx = v8569;

    // 0x180d82b35: mov rsi, rdx
    rsi = v8569;

    // 0x180d82b60: mov rdx, r8
    rdx = v8505;

    // 0x180d82b63: xor rdx, rax
    rdx = v8625;

    // 0x180d82b6a: mov rcx, rdx
    rcx = v8636;

    // 0x180d82b71: mov rsi, rdx
    rsi = v8636;

    // 0x180d82b9c: mov r13, qword ptr [rbp - 0x18]
    r13 = v6060;

    // 0x180d82ba0: xor r14, r13
    r14 = t241;

    // 0x180d82ba7: mov rax, r11
    rax = v8703;

    // 0x180d82baa: sub rax, r14
    rax = t242;

    // 0x180d82bb7: add rax, rdx
    rax = t243;

    // 0x180d82bbd: or rcx, r9
    rcx = v8618;

    // 0x180d82bce: mov rsi, r8
    rsi = v8505;

    // 0x180d82bd1: xor rsi, rdx
    rsi = v8747;

    // 0x180d82bd8: mov rcx, rsi
    rcx = v8758;

    // 0x180d82bdf: mov r9, rsi
    r9 = v8758;

    // 0x180d82c18: or rcx, qword ptr [rbp - 0xd8]
    rcx = v8845;

    // 0x180d82c22: imul rcx, rax
    rcx = v8723;

    // 0x180d82c26: mov r12, rcx
    r12 = v8872;

    // 0x180d82c33: xor rax, r13
    rax = t244;

    // 0x180d82c36: sub r11, rax
    r11 = t245;

    // 0x180d82c39: mov r15, rax
    r15 = v8880;

    // 0x180d82c4d: add rdi, r11
    rdi = t246;

    // 0x180d82c5a: mov rdx, r8
    rdx = v8505;

    // 0x180d82c5d: xor rdx, rax
    rdx = v8918;

    // 0x180d82c64: mov rcx, rdx
    rcx = v8929;

    // 0x180d82c6b: mov rsi, rdx
    rsi = v8929;

    // 0x180d82c82: mov r10, r8
    r10 = v8505;

    // 0x180d82c85: xor r10, rdx
    r10 = v8965;

    // 0x180d82c8c: mov rcx, r10
    rcx = v8976;

    // 0x180d82c93: mov r9, r10
    r9 = v8976;

    // 0x180d82cb5: mov rdx, r8
    rdx = v8505;

    // 0x180d82cbc: xor rdx, rax
    rdx = v9027;

    // 0x180d82cc3: mov rcx, rdx
    rcx = v9049;

    // 0x180d82cca: mov r10, rdx
    r10 = v9049;

    // 0x180d82cf8: mov rax, r15
    rax = v8895;

    // 0x180d82cfb: mov r15, r14
    r15 = v8696;

    // 0x180d82d05: sub rax, r14
    rax = t247;

    // 0x180d82d0b: or rdx, rcx
    rdx = v9080;

    // 0x180d82d1c: xor r8, rdx
    r8 = v9153;

    // 0x180d82d23: mov rcx, r8
    rcx = v9162;

    // 0x180d82d2a: mov r14, r8
    r14 = v9162;

    // 0x180d82d53: mov r10, qword ptr [rbp - 0x40]
    r10 = v8446;

    // 0x180d82d5b: or r10, rdx
    r10 = v9237;

    // 0x180d82d5e: imul r10, rdi
    r10 = v8910;

    // 0x180d82d6c: add r11, rax
    r11 = t248;

    // 0x180d82d80: xor rax, r13
    rax = t249;

    // 0x180d82d8d: xor rcx, r13
    rcx = t250;

    // 0x180d82d90: sub rcx, rax
    rcx = t251;

    // 0x180d82d9d: add rdx, rcx
    rdx = t252;

    // 0x180d82daa: add rcx, rax
    rcx = t253;

    // 0x180d82dad: mov r14, qword ptr [rbp - 0x38]
    r14 = v6102;

    // 0x180d82db1: imul rdx, r14
    rdx = t254;

    // 0x180d82db5: add rcx, rdx
    rcx = t255;

    // 0x180d82dc9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7055;

    // 0x180d82dcd: xor rdx, rax
    rdx = v9347;

    // 0x180d82dd4: mov rcx, rdx
    rcx = v9358;

    // 0x180d82ddb: mov rsi, rdx
    rsi = v9358;

    // 0x180d82de2: shr rsi, cl
    rsi = v9373;

    // 0x180d82df9: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7782;

    // 0x180d82e00: mov rdi, r13
    rdi = v9407;

    // 0x180d82e03: xor rdi, rdx
    rdi = v9405;

    // 0x180d82e0a: mov rcx, rdi
    rcx = v9418;

    // 0x180d82e11: mov r8, rdi
    r8 = v9418;

    // 0x180d82e39: mov rdi, r13
    rdi = v9407;

    // 0x180d82e3c: xor rdi, rdx
    rdi = v9468;

    // 0x180d82e43: mov rcx, rdi
    rcx = v9479;

    // 0x180d82e4a: mov rsi, rdi
    rsi = v9479;

    // 0x180d82e75: mov r8, r13
    r8 = v9407;

    // 0x180d82e78: xor r8, rdx
    r8 = v9535;

    // 0x180d82e7f: mov rcx, r8
    rcx = v9546;

    // 0x180d82e86: mov r9, r8
    r9 = v9546;

    // 0x180d82ea7: mov r9, rcx
    r9 = v9595;

    // 0x180d82eaa: add r10, r11
    r10 = t256;

    // 0x180d82ead: mov rdx, r12
    rdx = v8876;

    // 0x180d82eb0: sub r10, r12
    r10 = t257;

    // 0x180d82eb3: imul r10, r14
    r10 = t258;

    // 0x180d82ebe: mov r12, r14
    r12 = v9322;

    // 0x180d82ecf: add rcx, r15
    rcx = t259;

    // 0x180d82ed9: add rdx, rcx
    rdx = t260;

    // 0x180d82f01: mov rdi, r13
    rdi = v9407;

    // 0x180d82f04: xor rdi, rdx
    rdi = v9718;

    // 0x180d82f0b: mov rcx, rdi
    rcx = v9729;

    // 0x180d82f12: mov r8, rdi
    r8 = v9729;

    // 0x180d82f44: mov r11, rcx
    r11 = v9800;

    // 0x180d82f55: xor r13, rdx
    r13 = v9820;

    // 0x180d82f5c: mov rcx, r13
    rcx = v9829;

    // 0x180d82f63: mov rdi, r13
    rdi = v9829;

    // 0x180d82f7e: mov rcx, rdi
    rcx = v9869;

    // 0x180d82f81: sub rcx, rax
    rcx = v9887;

    // 0x180d82fbc: mov r10, rdx
    r10 = v9951;

    // 0x180d82fbf: xor r10, r9
    r10 = v9958;

    // 0x180d82fc6: mov rcx, r10
    rcx = v9969;

    // 0x180d82fcd: mov r8, r10
    r8 = v9969;

    // 0x180d82fe1: mov r14, rdx
    r14 = v9951;

    // 0x180d82fe4: xor r14, rbx
    r14 = v9998;

    // 0x180d82feb: mov rcx, r14
    rcx = v10009;

    // 0x180d82ff2: mov rsi, r14
    rsi = v10009;

    // 0x180d83024: mov r10, rdx
    r10 = v9951;

    // 0x180d83027: xor r10, r8
    r10 = v10076;

    // 0x180d8302e: mov rcx, r10
    rcx = v10087;

    // 0x180d83035: mov rbx, r10
    rbx = v10087;

    // 0x180d8303c: shr rbx, cl
    rbx = v10102;

    // 0x180d8306c: mov r9, rdx
    r9 = v9951;

    // 0x180d8306f: xor r9, r8
    r9 = v10163;

    // 0x180d83076: mov rcx, r9
    rcx = v10174;

    // 0x180d8307d: mov r10, r9
    r10 = v10174;

    // 0x180d830a8: mov rdi, rcx
    rdi = v10235;

    // 0x180d830b9: xor rdx, r9
    rdx = v10255;

    // 0x180d830c0: mov rcx, rdx
    rcx = v10264;

    // 0x180d830c7: mov r8, rdx
    r8 = v10264;

    // 0x180d830db: add r15, rax
    r15 = v9687;

    // 0x180d830de: sub r8, r15
    r8 = v10304;

    // 0x180d830eb: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v6255;

    // 0x180d830f2: mov rdx, rsi
    rdx = v10329;

    // 0x180d830f5: xor rdx, rax
    rdx = v10327;

    // 0x180d830fc: mov rcx, rdx
    rcx = v10340;

    // 0x180d83103: mov r9, rdx
    r9 = v10340;

    // 0x180d8312b: mov rdx, rsi
    rdx = v10329;

    // 0x180d8312e: xor rdx, rax
    rdx = v10390;

    // 0x180d83135: mov rcx, rdx
    rcx = v10401;

    // 0x180d8313c: mov r10, rdx
    r10 = v10401;

    // 0x180d83143: shr r10, cl
    r10 = v10416;

    // 0x180d83151: mov rax, r12
    rax = v9637;

    // 0x180d83154: mov ecx, eax
    rcx = t261;

    // 0x180d83156: and cl, byte ptr [rbp - 0x18]
    rcx = t262;

    // 0x180d83164: mov r12, r11
    r12 = v10441;

    // 0x180d83171: sub r13, rdx
    r13 = v10472;

    // 0x180d83174: movzx ecx, cl
    rcx = t263;

    // 0x180d8317b: imul r13, rcx
    r13 = t264;

    // 0x180d831a7: mov rbx, rsi
    rbx = v10329;

    // 0x180d831aa: xor rbx, r9
    rbx = v10537;

    // 0x180d831b1: mov rcx, rbx
    rcx = v10548;

    // 0x180d831b8: mov r14, rbx
    r14 = v10548;

    // 0x180d831cc: mov rbx, rax
    rbx = v10445;

    // 0x180d831f7: mov rdx, rsi
    rdx = v10329;

    // 0x180d831fa: xor rdx, r14
    rdx = v10633;

    // 0x180d83201: mov rcx, rdx
    rcx = v10644;

    // 0x180d83208: mov rax, rdx
    rax = v10644;

    // 0x180d83237: mov r11, rax
    r11 = v10711;

    // 0x180d83248: mov rdx, rsi
    rdx = v10329;

    // 0x180d8324b: xor rdx, rax
    rdx = v10731;

    // 0x180d83252: mov rcx, rdx
    rcx = v10742;

    // 0x180d83259: mov r8, rdx
    r8 = v10742;

    // 0x180d83274: sub r8, r15
    r8 = v10782;

    // 0x180d83277: sub r8, r12
    r8 = v10800;

    // 0x180d8327a: sub r8, r13
    r8 = t265;

    // 0x180d83287: add r10, r8
    r10 = t266;

    // 0x180d83294: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8117;

    // 0x180d8329b: xor rdx, rax
    rdx = v10834;

    // 0x180d832a2: mov rcx, rdx
    rcx = v10845;

    // 0x180d832a9: mov r9, rdx
    r9 = v10845;

    // 0x180d832ec: sub r9, r15
    r9 = v10885;

    // 0x180d832ef: sub r9, r12
    r9 = v10947;

    // 0x180d832f2: mov rdi, r12
    rdi = v10470;

    // 0x180d832f5: sub r9, r13
    r9 = t267;

    // 0x180d832f8: sub r9, r10
    r9 = v10965;

    // 0x180d83305: mov rdx, rsi
    rdx = v10936;

    // 0x180d83308: xor rdx, rax
    rdx = v10981;

    // 0x180d8330f: mov rcx, rdx
    rcx = v10992;

    // 0x180d83316: mov r12, rdx
    r12 = v10992;

    // 0x180d8332a: add r11, r9
    r11 = t268;

    // 0x180d8333e: mov rdx, rsi
    rdx = v10936;

    // 0x180d83341: xor rdx, rax
    rdx = v11042;

    // 0x180d83348: mov rcx, rdx
    rcx = v11053;

    // 0x180d8334f: mov r15, rdx
    r15 = v11053;

    // 0x180d83360: mov rax, qword ptr [rbp - 0x30]
    rax = v8459;

    // 0x180d8338f: mov r12, rsi
    r12 = v10936;

    // 0x180d83392: xor r12, rax
    r12 = v11143;

    // 0x180d83399: mov rcx, r12
    rcx = v11154;

    // 0x180d833a0: mov rdx, r12
    rdx = v11154;

    // 0x180d833d5: mov r8, rsi
    r8 = v10936;

    // 0x180d833d8: xor r8, rax
    r8 = v11227;

    // 0x180d833df: mov rcx, r8
    rcx = v11238;

    // 0x180d833e6: mov rdx, r8
    rdx = v11238;

    // 0x180d83415: mov r8, rax
    r8 = v11306;

    // 0x180d83422: xor rsi, rax
    rsi = v11315;

    // 0x180d83429: mov rcx, rsi
    rcx = v11324;

    // 0x180d83430: mov rdx, rsi
    rdx = v11324;

    // 0x180d83444: sub rdx, qword ptr [rbp - 0x120]
    rdx = v11364;

    // 0x180d8344b: sub rdx, rdi
    rdx = v11371;

    // 0x180d8344e: sub rdx, r13
    rdx = t269;

    // 0x180d83451: sub rdx, r10
    rdx = v11387;

    // 0x180d83454: sub rdx, r11
    rdx = v11395;

    // 0x180d83461: add rax, rdx
    rax = t270;

    // 0x180d83464: mov rcx, qword ptr [rbp - 0x130]
    rcx = v10457;

    // 0x180d8346b: add rcx, qword ptr [rbp - 0x118]
    rcx = v5995;

    // 0x180d83472: add rcx, r13
    rcx = t271;

    // 0x180d83475: add rcx, r10
    rcx = v11431;

    // 0x180d83478: add rcx, r11
    rcx = v11439;

    // 0x180d8347b: mov rdx, rcx
    rdx = v11447;

    // 0x180d83488: add rcx, rdx
    rcx = t272;

    // 0x180d8348b: mov r9, r8
    r9 = v11313;

    // 0x180d83499: add rcx, rax
    rcx = v11459;

    // 0x180d834aa: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6021;

    // 0x180d834ae: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v6144;

    // 0x180d834b5: sub rsi, rdx
    rsi = t273;

    // 0x180d834c2: mov cl, byte ptr [rbp - 0xb8]
    rcx = t274;

    // 0x180d834c8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v8408;

    // 0x180d834cc: or dil, cl
    rdi = t275;

    // 0x180d834cf: mov r8, qword ptr [rbp - 0x40]
    r8 = v8446;

    // 0x180d834d3: or r8b, dil
    r8 = t276;

    // 0x180d834d6: or al, cl
    rax = t275;

    // 0x180d834d8: movzx ecx, r8b
    rcx = t277;

    // 0x180d834dc: movzx eax, al
    rax = t278;

    // 0x180d834df: and eax, ecx
    rax = t279;

    // 0x180d834e1: mov rcx, rax
    rcx = v11567;

    // 0x180d834e8: mov rax, qword ptr [rbp - 0x58]
    rax = v10235;

    // 0x180d834ec: or rax, qword ptr [rbp - 0x68]
    rax = v10484;

    // 0x180d834f0: mov r10, rax
    r10 = v11589;

    // 0x180d834fc: mov rax, qword ptr [rbp - 0x148]
    rax = v9778;

    // 0x180d83512: mov rax, qword ptr [rbp - 0xf8]
    rax = v8845;

    // 0x180d8352a: mov eax, r10d
    rax = t263;

    // 0x180d8352d: or eax, r8d
    rax = t280;

    // 0x180d83530: and eax, ecx
    rax = t281;

    // 0x180d83532: or eax, r9d
    rax = t281;

    // 0x180d83535: imul rax, rsi
    rax = t282;

    // 0x180d83539: add rax, rdx
    rax = t283;

    // 0x180d8354d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8505;

    // 0x180d83551: mov rsi, rdi
    rsi = v11717;

    // 0x180d83554: xor rsi, rax
    rsi = v11715;

    // 0x180d8355b: mov rcx, rsi
    rcx = v11728;

    // 0x180d83562: mov rdx, rsi
    rdx = v11728;

    // 0x180d83579: xor rdi, rsi
    rdi = v11764;

    // 0x180d83580: mov rcx, rdi
    rcx = v11773;

    // 0x180d83587: mov r8, rdi
    r8 = v11773;

    // 0x180d835c3: mov r8, qword ptr [rbp - 0x18]
    r8 = v6060;

    // 0x180d835c7: xor rcx, r8
    rcx = t284;

    // 0x180d835ca: mov r13, qword ptr [rbp - 0x50]
    r13 = v6203;

    // 0x180d835ce: lea r8, [rcx + r13]
    r8 = t285;

    // 0x180d835d2: mov rax, qword ptr [rbp - 0x20]
    rax = v7469;

    // 0x180d835d6: sub rax, r8
    rax = t286;

    // 0x180d835e7: add rax, rdi
    rax = t287;

    // 0x180d835f3: mov r12, qword ptr [rbp - 0x28]
    r12 = v6047;

    // 0x180d835f7: sub r12, r8
    r12 = t288;

    // 0x180d83601: sub r12, rax
    r12 = v11906;

    // 0x180d83604: lea r11, [r12 + rdi]
    r11 = t289;

    // 0x180d8361e: mov rax, r13
    rax = v11854;

    // 0x180d83625: mov r15, rdx
    r15 = v11835;

    // 0x180d8364c: mov r15, r13
    r15 = v11854;

    // 0x180d8368d: sub rdi, r11
    rdi = v11879;

    // 0x180d83690: mov rax, rdi
    rax = v12137;

    // 0x180d83693: sub rax, r8
    rax = t290;

    // 0x180d8369d: add rsi, rax
    rsi = t291;

    // 0x180d836a0: add rsi, r10
    rsi = v12166;

    // 0x180d836ad: xor rax, qword ptr [rbp - 0x18]
    rax = t292;

    // 0x180d836b1: mov r8, qword ptr [rbp - 0x80]
    r8 = v11889;

    // 0x180d836b5: add r11, r8
    r11 = v12191;

    // 0x180d836b8: sub rax, r11
    rax = v12184;

    // 0x180d836bb: sub rax, rcx
    rax = t293;

    // 0x180d836be: sub rsi, r8
    rsi = v12174;

    // 0x180d836c6: sub rax, rsi
    rax = v12209;

    // 0x180d836d3: add r9, rax
    r9 = t294;

    // 0x180d836e0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8505;

    // 0x180d836e4: mov r14, rdx
    r14 = v12249;

    // 0x180d836e7: xor r14, r10
    r14 = v12247;

    // 0x180d836ee: mov rcx, r14
    rcx = v12260;

    // 0x180d836f5: mov rax, r14
    rax = v12260;

    // 0x180d836ff: add r12, rdi
    r12 = t295;

    // 0x180d83702: add rdi, qword ptr [rbp - 0x20]
    rdi = t296;

    // 0x180d83717: xor rdx, r10
    rdx = v12316;

    // 0x180d8371e: mov rcx, rdx
    rcx = v12325;

    // 0x180d83725: mov r14, rdx
    r14 = v12325;

    // 0x180d83753: imul r9, qword ptr [rbp - 0x68]
    r9 = t297;

    // 0x180d83758: mov rax, r12
    rax = v12289;

    // 0x180d8375b: sub rax, rsi
    rax = v12395;

    // 0x180d8375e: sub rax, r9
    rax = t298;

    // 0x180d8376a: sub rdi, r8
    rdi = v12297;

    // 0x180d8376d: sub rdi, rsi
    rdi = v12428;

    // 0x180d83770: sub rdi, r9
    rdi = t299;

    // 0x180d83773: sub rdi, rax
    rdi = v12444;

    // 0x180d83780: mov r12, r13
    r12 = v11854;

    // 0x180d8378c: mov rax, r12
    rax = v12466;

    // 0x180d83799: mov r15, rdx
    r15 = v12383;

    // 0x180d837ba: mov rax, r12
    rax = v12466;

    // 0x180d837f1: add rcx, qword ptr [rbp - 0x98]
    rcx = t300;

    // 0x180d83800: add rcx, rax
    rcx = v12641;

    // 0x180d83803: sub rcx, qword ptr [rbp - 0x80]
    rcx = v12658;

    // 0x180d83807: add r11, qword ptr [rbp - 0xa0]
    r11 = v11856;

    // 0x180d8380e: sub rcx, rsi
    rcx = v12666;

    // 0x180d83811: add r11, rsi
    r11 = v12674;

    // 0x180d83814: sub rcx, r9
    rcx = t301;

    // 0x180d83817: add r11, r9
    r11 = t302;

    // 0x180d8381a: mov rax, qword ptr [rbp - 0x28]
    rax = v12413;

    // 0x180d8381e: sub rcx, rax
    rcx = v12698;

    // 0x180d83821: add r11, rax
    r11 = v12706;

    // 0x180d83824: sub rcx, rdi
    rcx = v12716;

    // 0x180d83827: add r11, rdi
    r11 = v12724;

    // 0x180d83834: add rax, r11
    rax = t303;

    // 0x180d83837: mov r9, qword ptr [rbp - 0x88]
    r9 = v11313;

    // 0x180d83842: add rax, rcx
    rax = v12750;

    // 0x180d83849: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9649;

    // 0x180d83850: mov r8, qword ptr [rbp - 0x180]
    r8 = v6190;

    // 0x180d83857: sub rcx, r8
    rcx = t304;

    // 0x180d8385f: lea rdx, [r8 + rcx]
    rdx = v12785;

    // 0x180d83863: mov rdi, qword ptr [rbp - 0x188]
    rdi = v6104;

    // 0x180d8386a: sub rdi, rdx
    rdi = t305;

    // 0x180d8386d: mov r15, qword ptr [rbp - 0x70]
    r15 = v9800;

    // 0x180d8387c: mov r10, qword ptr [rbp - 0xb0]
    r10 = v11589;

    // 0x180d83887: sub rdi, r15
    rdi = v12803;

    // 0x180d8388a: sub rdi, r10
    rdi = v12833;

    // 0x180d8388d: sub r12, rdx
    r12 = t306;

    // 0x180d83890: add r12, qword ptr [rbp - 0x160]
    r12 = t307;

    // 0x180d8389c: sub r12, r15
    r12 = v12857;

    // 0x180d8389f: sub r12, rdi
    r12 = v12869;

    // 0x180d838a2: sub r12, r10
    r12 = v12877;

    // 0x180d838af: add rdx, r12
    rdx = t308;

    // 0x180d838b2: sub rax, r10
    rax = v12819;

    // 0x180d838b5: sub rax, rdi
    rax = v12903;

    // 0x180d838b8: add r15, r8
    r15 = v12785;

    // 0x180d838bb: add r15, rcx
    r15 = v12919;

    // 0x180d838be: add r15, r10
    r15 = v12927;

    // 0x180d838c1: add r15, rdi
    r15 = v12935;

    // 0x180d838c9: sub rax, rdx
    rax = v12911;

    // 0x180d838cc: add r15, rdx
    r15 = v12943;

    // 0x180d838d3: add r15, rax
    r15 = v12963;

    // 0x180d838d6: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6229;

    // 0x180d838df: mov r13, qword ptr [rbp - 0x108]
    r13 = v6008;

    // 0x180d838e6: and eax, r13d
    rax = t309;

    // 0x180d838e9: add eax, eax
    rax = t310;

    // 0x180d838eb: lea edx, [rcx + r13]
    rdx = t311;

    // 0x180d838ef: mov r12, rcx
    r12 = v12983;

    // 0x180d838f2: mov ecx, edx
    rcx = t311;

    // 0x180d838f7: sub ecx, eax
    rcx = t312;

    // 0x180d838f9: mov r8, rcx
    r8 = v13021;

    // 0x180d83900: mov r9, r12
    r9 = v13009;

    // 0x180d83907: mov rax, r13
    rax = v12987;

    // 0x180d8390a: shr rax, 0x17
    rax = t313;

    // 0x180d8390e: and r9d, eax
    r9 = t314;

    // 0x180d83911: mov eax, r13d
    rax = t315;

    // 0x180d83919: and eax, esi
    rax = t316;

    // 0x180d8391b: and edx, esi
    rdx = t317;

    // 0x180d8391d: and r8d, esi
    r8 = t318;

    // 0x180d83920: mov rcx, r13
    rcx = v12987;

    // 0x180d83923: shr rcx, 0x18
    rcx = t319;

    // 0x180d83927: mov r11, r12
    r11 = v13009;

    // 0x180d8392e: lea r10d, [r11 + rcx]
    r10 = t320;

    // 0x180d83932: and ecx, esi
    rcx = t321;

    // 0x180d83938: seta dil
    rdi = t322;

    // 0x180d83942: seta r14b
    r14 = t323;

    // 0x180d83946: add r10d, edi
    r10 = t324;

    // 0x180d83949: mov ebx, r10d
    rbx = t324;

    // 0x180d83951: and ebx, eax
    rbx = t325;

    // 0x180d83953: sub r10d, r9d
    r10 = t326;

    // 0x180d83956: sub r10d, r14d
    r10 = t327;

    // 0x180d83959: and eax, r10d
    rax = t328;

    // 0x180d8395f: shl r10, 0x18
    r10 = t329;

    // 0x180d83963: or r8, r10
    r8 = t330;

    // 0x180d83966: mov r10, r13
    r10 = v12987;

    // 0x180d83969: mov rax, r13
    rax = v12987;

    // 0x180d8396c: shr rax, 0x2f
    rax = t331;

    // 0x180d83970: mov rsi, r12
    rsi = v13009;

    // 0x180d83979: shr r10, 0x30
    r10 = t332;

    // 0x180d8397d: mov rax, r12
    rax = v13009;

    // 0x180d83988: seta dl
    rdx = t333;

    // 0x180d8398b: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9328;

    // 0x180d83992: mov r12, qword ptr [rbp - 0x158]
    r12 = v9622;

    // 0x180d83999: mov r13, qword ptr [rbp - 0x150]
    r13 = v9668;

    // 0x180d839a4: add r11d, edi
    r11 = t334;

    // 0x180d839b0: sete cl
    rcx = t335;

    // 0x180d839b3: and ecx, edi
    rcx = t336;

    // 0x180d839b5: or ecx, edx
    rcx = t337;

    // 0x180d839bc: seta dl
    rdx = t338;

    // 0x180d839bf: add r9d, r14d
    r9 = t339;

    // 0x180d839c2: neg r9d
    r9 = t340;

    // 0x180d839ce: sete dil
    rdi = t341;

    // 0x180d839d2: and edi, r14d
    rdi = t342;

    // 0x180d839d5: or edi, edx
    rdi = t343;

    // 0x180d839d7: add edi, esi
    rdi = t343;

    // 0x180d839d9: add eax, r10d
    rax = t344;

    // 0x180d839dc: add eax, ecx
    rax = t345;

    // 0x180d839de: sub eax, edi
    rax = t346;

    // 0x180d839ea: and r8, rcx
    r8 = t347;

    // 0x180d839ed: shl rax, 0x30
    rax = t348;

    // 0x180d839f1: sub r8, qword ptr [rbp - 0x110]
    r8 = t349;

    // 0x180d839f8: add r8, rax
    r8 = t350;

    // 0x180d839fb: mov r13, qword ptr [rbp - 0x58]
    r13 = v10235;

    // 0x180d839ff: mov rax, qword ptr [rbp - 0x38]
    rax = v11649;

    // 0x180d83a06: imul rax, r8
    rax = v13472;

    // 0x180d83a0e: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6229;

    // 0x180d83a15: mov r8, rcx
    r8 = v13506;

    // 0x180d83a1c: mov r10, qword ptr [rbp - 0x108]
    r10 = v6008;

    // 0x180d83a23: mov rax, r10
    rax = v13517;

    // 0x180d83a26: shr rax, 0x1c
    rax = t351;

    // 0x180d83a2a: and r8d, eax
    r8 = t352;

    // 0x180d83a36: mov r9d, dword ptr [rbp - 0x28]
    r9 = t311;

    // 0x180d83a3a: and r9d, esi
    r9 = t353;

    // 0x180d83a3d: mov r11, qword ptr [rbp - 0x18]
    r11 = v13021;

    // 0x180d83a41: and r11d, esi
    r11 = t354;

    // 0x180d83a44: mov rax, rcx
    rax = v13506;

    // 0x180d83a47: mov rdi, rcx
    rdi = v13506;

    // 0x180d83a5a: mov rsi, r10
    rsi = v13517;

    // 0x180d83a5d: mov rcx, r10
    rcx = v13517;

    // 0x180d83a60: shr rsi, 0x1d
    rsi = t355;

    // 0x180d83a64: add eax, esi
    rax = t356;

    // 0x180d83a6b: mov edx, r9d
    rdx = t353;

    // 0x180d83a6e: seta bl
    rbx = t357;

    // 0x180d83a77: seta r9b
    r9 = t358;

    // 0x180d83a7b: add eax, ebx
    rax = t359;

    // 0x180d83a7d: mov edx, eax
    rdx = t359;

    // 0x180d83a7f: and edx, r12d
    rdx = t360;

    // 0x180d83a82: sub eax, r8d
    rax = t361;

    // 0x180d83a85: sub eax, r9d
    rax = t362;

    // 0x180d83a88: and r12d, eax
    r12 = t363;

    // 0x180d83a8b: shl rax, 0x1d
    rax = t364;

    // 0x180d83a8f: or r11, rax
    r11 = t365;

    // 0x180d83a92: mov r10, rdi
    r10 = v13569;

    // 0x180d83a99: mov rax, rcx
    rax = v13591;

    // 0x180d83a9c: shr rcx, 0x39
    rcx = t366;

    // 0x180d83aa6: shr rax, 0x3a
    rax = t367;

    // 0x180d83aad: seta cl
    rcx = t368;

    // 0x180d83ab0: add esi, ebx
    rsi = t369;

    // 0x180d83ab8: sete sil
    rsi = t370;

    // 0x180d83abc: and bl, sil
    rbx = t371;

    // 0x180d83abf: or bl, cl
    rbx = t372;

    // 0x180d83ac4: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5460;

    // 0x180d83acb: mov rdx, qword ptr [rbp - 0x90]
    rdx = v11484;

    // 0x180d83ad5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11696;

    // 0x180d83ae0: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12764;

    // 0x180d83aef: seta cl
    rcx = t373;

    // 0x180d83af2: add r8d, r9d
    r8 = t374;

    // 0x180d83af5: neg r8d
    r8 = t375;

    // 0x180d83aff: sete dl
    rdx = t376;

    // 0x180d83b02: and r9b, dl
    r9 = t377;

    // 0x180d83b05: or r9b, cl
    r9 = t378;

    // 0x180d83b08: add r9b, dil
    r9 = t378;

    // 0x180d83b0b: add al, r10b
    rax = v13736;

    // 0x180d83b0e: add al, bl
    rax = t379;

    // 0x180d83b10: sub al, r9b
    rax = t380;

    // 0x180d83b1d: and r11, rdx
    r11 = t381;

    // 0x180d83b20: movzx eax, al
    rax = t382;

    // 0x180d83b23: shl rax, 0x3a
    rax = t383;

    // 0x180d83b27: or r11, rax
    r11 = t384;

    // 0x180d83b2a: mov rdi, r11
    rdi = v13940;

    // 0x180d83b31: mov r8, qword ptr [rbp - 0xe0]
    r8 = v6242;

    // 0x180d83b38: sub r8, qword ptr [rbp - 0x50]
    r8 = t385;

    // 0x180d83b3c: sub r8, qword ptr [rbp - 0x170]
    r8 = t386;

    // 0x180d83b4d: add r8, rax
    r8 = t387;

    // 0x180d83b50: mov r11, r8
    r11 = v13980;

    // 0x180d83b65: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6255;

    // 0x180d83b6c: mov rax, rcx
    rax = v14019;

    // 0x180d83b75: sub rax, rcx
    rax = v14023;

    // 0x180d83b7b: add rcx, rax
    rcx = v14030;

    // 0x180d83b7e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11625;

    // 0x180d83b82: or rdx, r13
    rdx = v14048;

    // 0x180d83b89: mov r8, rdx
    r8 = v14057;

    // 0x180d83b90: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8020;

    // 0x180d83b97: add rcx, rax
    rcx = v14030;

    // 0x180d83b9a: mov rbx, qword ptr [rbp - 0x110]
    rbx = v6216;

    // 0x180d83ba1: sub rdi, rbx
    rdi = t388;

    // 0x180d83ba4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13491;

    // 0x180d83ba8: sub rdi, rsi
    rdi = t389;

    // 0x180d83bab: mov rax, rdi
    rax = v14096;

    // 0x180d83bae: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10484;

    // 0x180d83bb2: imul rax, rdx
    rax = t390;

    // 0x180d83bb6: mov r15, rax
    r15 = v14108;

    // 0x180d83bbd: mov rax, qword ptr [rbp - 0x48]
    rax = v11567;

    // 0x180d83bc1: and eax, edx
    rax = t391;

    // 0x180d83bc7: sub rcx, r8
    rcx = v14076;

    // 0x180d83bd9: mov rcx, rdx
    rcx = v14106;

    // 0x180d83bf5: add r9, rdx
    r9 = v14188;

    // 0x180d83bf8: mov r8, qword ptr [rbp - 0x70]
    r8 = v9800;

    // 0x180d83c00: sub rdx, r9
    rdx = v14184;

    // 0x180d83c03: mov rax, rdx
    rax = v14204;

    // 0x180d83c0e: sub rdx, rax
    rdx = v14204;

    // 0x180d83c1b: add rax, rdx
    rax = v14237;

    // 0x180d83c1e: imul rax, rcx
    rax = t392;

    // 0x180d83c22: mov r12, rax
    r12 = v14247;

    // 0x180d83c29: mov r14, qword ptr [rbp - 0x60]
    r14 = v10711;

    // 0x180d83c2d: or rcx, r14
    rcx = v14180;

    // 0x180d83c30: or rcx, r8
    rcx = v14266;

    // 0x180d83c33: or rcx, qword ptr [rbp - 0xd8]
    rcx = t393;

    // 0x180d83c3a: or rcx, qword ptr [rbp - 0xf8]
    rcx = t394;

    // 0x180d83c41: or rcx, r13
    rcx = v14287;

    // 0x180d83c44: add rsi, r15
    rsi = t395;

    // 0x180d83c47: add rbx, rsi
    rbx = t396;

    // 0x180d83c4a: imul rcx, r11
    rcx = t397;

    // 0x180d83c4e: mov r13, qword ptr [rbp - 0x178]
    r13 = v9257;

    // 0x180d83c55: sub r13, rcx
    r13 = t398;

    // 0x180d83c58: mov rax, qword ptr [rbp - 0x30]
    rax = v11095;

    // 0x180d83c60: mov r15, qword ptr [rbp - 0x88]
    r15 = v11313;

    // 0x180d83c67: mov r8, r15
    r8 = v14337;

    // 0x180d83c6a: or r8, rax
    r8 = v14331;

    // 0x180d83c6d: sub rdx, r12
    rdx = t399;

    // 0x180d83c7a: add r10, rdx
    r10 = t400;

    // 0x180d83c81: mov r11, r14
    r11 = v14264;

    // 0x180d83c84: sub rdx, r10
    rdx = v14348;

    // 0x180d83c91: add r12, rdx
    r12 = t401;

    // 0x180d83c98: or rax, r14
    rax = v14264;

    // 0x180d83c9b: neg rsi
    rsi = t402;

    // 0x180d83ca2: sub rdi, qword ptr [rbp - 0x20]
    rdi = t403;

    // 0x180d83ca6: mov rax, rbx
    rax = v14309;

    // 0x180d83ca9: add rax, rsi
    rax = v14421;

    // 0x180d83cac: sub rdi, rsi
    rdi = v14413;

    // 0x180d83cb3: add rdi, rax
    rdi = v14423;

    // 0x180d83cb6: mov r14, qword ptr [rbp - 0x100]
    r14 = v5460;

    // 0x180d83cc4: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6229;

    // 0x180d83ccb: mov rdi, qword ptr [rbp - 0x18]
    rdi = v13940;

    // 0x180d83ccf: sub rdi, rsi
    rdi = t404;

    // 0x180d83cd2: mov rax, qword ptr [rbp - 0x48]
    rax = v14128;

    // 0x180d83cd6: or eax, r15d
    rax = t391;

    // 0x180d83cd9: imul rax, rdi
    rax = t405;

    // 0x180d83cdd: add rax, rsi
    rax = t406;

    // 0x180d83ce7: mov rax, qword ptr [rbp - 0xe0]
    rax = v13980;

    // 0x180d83cee: sub rax, rcx
    rax = t407;

    // 0x180d83cf1: add rcx, qword ptr [rbp - 0xf0]
    rcx = t408;

    // 0x180d83cf8: sub rax, r13
    rax = v14510;

    // 0x180d83cfb: add rcx, r13
    rcx = v14518;

    // 0x180d83d02: add rcx, rax
    rcx = v14534;

    // 0x180d83d0c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v14057;

    // 0x180d83d10: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14165;

    // 0x180d83d14: add rsi, rdi
    rsi = v14567;

    // 0x180d83d17: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v6255;

    // 0x180d83d1e: add rcx, rsi
    rcx = v14569;

    // 0x180d83d28: mov rax, qword ptr [rbp - 0xc8]
    rax = v14146;

    // 0x180d83d2f: sub rax, rdi
    rax = v14599;

    // 0x180d83d32: add rcx, rsi
    rcx = v14595;

    // 0x180d83d35: sub rax, rsi
    rax = v14601;

    // 0x180d83d3c: add rax, rcx
    rax = v14609;

    // 0x180d83d50: add rax, qword ptr [rbp - 0x118]
    rax = t409;

    // 0x180d83d57: add rax, qword ptr [rbp - 0xa8]
    rax = t410;

    // 0x180d83d74: sub rdx, r12
    rdx = v14372;

    // 0x180d83d81: add rdx, rcx
    rdx = t411;

    // 0x180d83d88: add rax, qword ptr [rbp - 0x190]
    rax = v6034;

    // 0x180d83d8f: add rax, r9
    rax = v14705;

    // 0x180d83d92: add rax, qword ptr [rbp - 0x10]
    rax = v14713;

    // 0x180d83d96: add rax, qword ptr [rbp - 0x28]
    rax = t412;

    // 0x180d83d9a: add rax, r10
    rax = v14729;

    // 0x180d83d9d: add rax, r12
    rax = v14737;

    // 0x180d83da0: add rax, rdx
    rax = v14745;

    // 0x180d83da3: add rax, qword ptr [rbp - 0x90]
    rax = t413;

    // 0x180d83db4: add rcx, rax
    rcx = t414;

    // 0x180d83db7: mov r12, r14
    r12 = v14451;

    // 0x180d83dc1: pop rbp
    rbp = v5968;

    // 0x1803d0400: mov rsp, r12
    rsp = v14779;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13808;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13821;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12975;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14443;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v14489;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14546;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14629;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v5537;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800cb36b: mov r14, r9
    r14 = v14835;

    // 0x1800cb36e: mov rbx, r8
    rbx = v14813;

    // 0x1800cb371: mov rdi, rdx
    rdi = v14823;

    // 0x1800cb374: mov rsi, rcx
    rsi = v14821;

    // 0x1800cb381: mov rdx, r9
    rdx = v14835;

    // 0x1800cb384: imul rdx, rax
    rdx = t415;

    // 0x1800cb388: mov r12, rdx
    r12 = v14977;

    // 0x1800cb38b: shr r12, 0x20
    r12 = t416;

    // 0x1800cb38f: mov rcx, rdx
    rcx = v14977;

    // 0x1800cb392: shr rcx, 0x3c
    rcx = t417;

    // 0x1800cb396: shr r12, cl
    r12 = t418;

    // 0x1800cb399: xor r12, rdx
    r12 = t419;

    // 0x1800cb39c: imul r12, rax
    r12 = t420;

    // 0x1800cb3a0: xor r12, r9
    r12 = t421;

    // 0x1800cb3ad: imul rax, r12
    rax = t422;

    // 0x1800cb3bb: xor rcx, r9
    rcx = t423;

    // 0x1800cb3be: xor rcx, rax
    rcx = t424;

    // 0x1800cb3cb: imul rax, r12
    rax = t425;

    // 0x1800cb3d9: xor rdx, rax
    rdx = t426;

    // 0x1800cb3e6: imul rax, r12
    rax = t427;

    // 0x1800cb3f1: sub r8, rax
    r8 = t428;

    // 0x1800cb3f4: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t436;
    *(uint8_t*)0x7fff001fee7e = t437;
    *(uint8_t*)0x7fff001fee7d = t438;
    *(uint8_t*)0x7fff001fee7c = t439;
    *(uint8_t*)0x7fff001fee7b = t440;
    *(uint8_t*)0x7fff001fee7a = t441;
    *(uint8_t*)0x7fff001fee79 = t442;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t443;
    *(uint8_t*)0x7fff001fee26 = t444;
    *(uint8_t*)0x7fff001fee25 = t445;
    *(uint8_t*)0x7fff001fee24 = t446;
    *(uint8_t*)0x7fff001fee23 = t447;
    *(uint8_t*)0x7fff001fee22 = t448;
    *(uint8_t*)0x7fff001fee21 = t449;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t450;
    *(uint8_t*)0x7fff001feebe = t451;
    *(uint8_t*)0x7fff001feebd = t452;
    *(uint8_t*)0x7fff001feebc = t453;
    *(uint8_t*)0x7fff001feebb = t454;
    *(uint8_t*)0x7fff001feeba = t455;
    *(uint8_t*)0x7fff001feeb9 = t456;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t457;
    *(uint8_t*)0x7fff001feec6 = t458;
    *(uint8_t*)0x7fff001feec5 = t459;
    *(uint8_t*)0x7fff001feec4 = t460;
    *(uint8_t*)0x7fff001feec3 = t461;
    *(uint8_t*)0x7fff001feec2 = t462;
    *(uint8_t*)0x7fff001feec1 = t463;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t464;
    *(uint8_t*)0x7fff001feee6 = t465;
    *(uint8_t*)0x7fff001feee5 = t466;
    *(uint8_t*)0x7fff001feee4 = t467;
    *(uint8_t*)0x7fff001feee3 = t468;
    *(uint8_t*)0x7fff001feee2 = t469;
    *(uint8_t*)0x7fff001feee1 = t470;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t471;
    *(uint8_t*)0x7fff001feefe = t472;
    *(uint8_t*)0x7fff001feefd = t473;
    *(uint8_t*)0x7fff001feefc = t474;
    *(uint8_t*)0x7fff001feefb = t475;
    *(uint8_t*)0x7fff001feefa = t476;
    *(uint8_t*)0x7fff001feef9 = t477;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t478;
    *(uint8_t*)0x7fff001fef0e = t479;
    *(uint8_t*)0x7fff001fef0d = t480;
    *(uint8_t*)0x7fff001fef0c = t481;
    *(uint8_t*)0x7fff001fef0b = t482;
    *(uint8_t*)0x7fff001fef0a = t483;
    *(uint8_t*)0x7fff001fef09 = t484;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t485;
    *(uint8_t*)0x7fff001fef36 = t486;
    *(uint8_t*)0x7fff001fef35 = t487;
    *(uint8_t*)0x7fff001fef34 = t488;
    *(uint8_t*)0x7fff001fef33 = t489;
    *(uint8_t*)0x7fff001fef32 = t490;
    *(uint8_t*)0x7fff001fef31 = t491;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t492;
    *(uint8_t*)0x7fff001fef66 = t493;
    *(uint8_t*)0x7fff001fef65 = t494;
    *(uint8_t*)0x7fff001fef64 = t495;
    *(uint8_t*)0x7fff001fef63 = t496;
    *(uint8_t*)0x7fff001fef62 = t497;
    *(uint8_t*)0x7fff001fef61 = t498;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t499;
    *(uint8_t*)0x7fff001fef7e = t500;
    *(uint8_t*)0x7fff001fef7d = t501;
    *(uint8_t*)0x7fff001fef7c = t502;
    *(uint8_t*)0x7fff001fef7b = t503;
    *(uint8_t*)0x7fff001fef7a = t504;
    *(uint8_t*)0x7fff001fef79 = t505;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t506;
    *(uint8_t*)0x7fff001fefbe = t507;
    *(uint8_t*)0x7fff001fefbd = t508;
    *(uint8_t*)0x7fff001fefbc = t509;
    *(uint8_t*)0x7fff001fefbb = t510;
    *(uint8_t*)0x7fff001fefba = t511;
    *(uint8_t*)0x7fff001fefb9 = t512;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c910b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180de3363: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180de3374: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807b8636: push rbp
    *(uint8_t*)0x7fff001fee37 = t506;
    *(uint8_t*)0x7fff001fee36 = t507;
    *(uint8_t*)0x7fff001fee35 = t508;
    *(uint8_t*)0x7fff001fee34 = t509;
    *(uint8_t*)0x7fff001fee33 = t510;
    *(uint8_t*)0x7fff001fee32 = t511;
    *(uint8_t*)0x7fff001fee31 = t512;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807b8649: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1807b86fc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b8703: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2989;

    // 0x1807b8717: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v2907;

    // 0x1807b873d: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v2963;

    // 0x1807b8753: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b875a: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3101;

    // 0x1807b876a: mov dword ptr [rbp - 0x4c], ecx
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x1807b87a8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b87af: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3209;

    // 0x1807b87bc: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x1807b87d1: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x1a56a59333f25002;

    // 0x1807b87e8: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x3a824a8817b53cfe;

    // 0x1807b87ef: mov dword ptr [rbp - 0x44], edi
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x1807b87fc: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x3a824a8817b53cfd;

    // 0x1807b8829: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3359;

    // 0x1807b88ee: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3572;

    // 0x1807b8946: cmp r10, rax
    *(bytes<0>*)<sym> = t513;

    // 0x1807b894d: and r11d, ebx
    *(bytes<0>*)<sym> = t514;

    // 0x1807b89f7: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3892;

    // 0x1807b8a37: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3975;

    // 0x1807b8a3f: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1807b8ae2: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t515;
    *(uint8_t*)0x7fff001fedae = t516;
    *(uint8_t*)0x7fff001fedad = t517;
    *(uint8_t*)0x7fff001fedac = t518;
    *(uint8_t*)0x7fff001fedab = t519;
    *(uint8_t*)0x7fff001fedaa = t520;
    *(uint8_t*)0x7fff001feda9 = t521;
    *(uint64_t*)0x7fff001feda8 = v4095;

    // 0x1807b8b44: cmp r15, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x1807b8b4f: movzx eax, al
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x1807b8b52: and ecx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x1807b8b54: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t526;
    *(uint8_t*)0x7fff001fee0e = t527;
    *(uint8_t*)0x7fff001fee0d = t528;
    *(uint8_t*)0x7fff001fee0c = t529;
    *(uint8_t*)0x7fff001fee0b = t530;
    *(uint8_t*)0x7fff001fee0a = t531;
    *(uint8_t*)0x7fff001fee09 = t532;
    *(uint64_t*)0x7fff001fee08 = v4312;

    // 0x1807b8b60: cmp qword ptr [rbp - 0x68], 0
    *(bytes<0>*)<sym> = v3892;

    // 0x1807b8b80: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t533;
    *(uint8_t*)0x7fff001fee06 = t534;
    *(uint8_t*)0x7fff001fee05 = t535;
    *(uint8_t*)0x7fff001fee04 = t536;
    *(uint8_t*)0x7fff001fee03 = t537;
    *(uint8_t*)0x7fff001fee02 = t538;
    *(uint8_t*)0x7fff001fee01 = t539;
    *(uint64_t*)0x7fff001fee00 = v4383;

    // 0x1807b8bed: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t540;
    *(uint8_t*)0x7fff001fee16 = t541;
    *(uint8_t*)0x7fff001fee15 = t542;
    *(uint8_t*)0x7fff001fee14 = t543;
    *(uint8_t*)0x7fff001fee13 = t544;
    *(uint8_t*)0x7fff001fee12 = t545;
    *(uint8_t*)0x7fff001fee11 = t546;
    *(uint64_t*)0x7fff001fee10 = v4501;

    // 0x1807b8bfb: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t547;
    *(uint8_t*)0x7fff001feda6 = t548;
    *(uint8_t*)0x7fff001feda5 = t549;
    *(uint8_t*)0x7fff001feda4 = t550;
    *(uint8_t*)0x7fff001feda3 = t551;
    *(uint8_t*)0x7fff001feda2 = t552;
    *(uint8_t*)0x7fff001feda1 = t553;
    *(uint64_t*)0x7fff001feda0 = v3700;

    // 0x1807b8c0a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t554;
    *(uint8_t*)0x7fff001fedf6 = t555;
    *(uint8_t*)0x7fff001fedf5 = t556;
    *(uint8_t*)0x7fff001fedf4 = t557;
    *(uint8_t*)0x7fff001fedf3 = t558;
    *(uint8_t*)0x7fff001fedf2 = t559;
    *(uint8_t*)0x7fff001fedf1 = t560;
    *(uint64_t*)0x7fff001fedf0 = v4533;

    // 0x1807b8c21: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v4204;

    // 0x1807b8c25: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x74d85179ecacf78a;

    // 0x1807b8cd5: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4775;

    // 0x1807b8d1c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4858;

    // 0x1807b8d2b: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t561;
    *(uint8_t*)0x7fff001fedbe = t562;
    *(uint8_t*)0x7fff001fedbd = t563;
    *(uint8_t*)0x7fff001fedbc = t564;
    *(uint8_t*)0x7fff001fedbb = t565;
    *(uint8_t*)0x7fff001fedba = t566;
    *(uint8_t*)0x7fff001fedb9 = t567;
    *(uint64_t*)0x7fff001fedb8 = v4873;

    // 0x1807b8d41: mov qword ptr [rcx + rbx], r11
    *(uint64_t*)0x7fff001fed80 = v4888;

    // 0x1807b8d5f: cmp r13, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x1807b8d66: movzx ecx, dl
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

    // 0x1807b8d69: and r14d, ecx
    *(bytes<0>*)<sym> = t571;

    // 0x1807b8dd1: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5078;

    // 0x1807b8f05: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t572;
    *(uint8_t*)0x7fff001fee46 = t573;
    *(uint8_t*)0x7fff001fee45 = t574;
    *(uint8_t*)0x7fff001fee44 = t575;
    *(uint8_t*)0x7fff001fee43 = t576;
    *(uint8_t*)0x7fff001fee42 = t577;
    *(uint8_t*)0x7fff001fee41 = t578;
    *(uint64_t*)0x7fff001fee40 = v5392;

    // 0x1807b8f09: mov qword ptr [r12 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t579;
    *(uint8_t*)0x7fff001feebe = t580;
    *(uint8_t*)0x7fff001feebd = t581;
    *(uint8_t*)0x7fff001feebc = t582;
    *(uint8_t*)0x7fff001feebb = t583;
    *(uint8_t*)0x7fff001feeba = t584;
    *(uint8_t*)0x7fff001feeb9 = t585;
    *(uint64_t*)0x7fff001feeb8 = v5452;

    // 0x1807b8f36: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t586;
    *(uint8_t*)0x7fff001feec6 = t587;
    *(uint8_t*)0x7fff001feec5 = t588;
    *(uint8_t*)0x7fff001feec4 = t589;
    *(uint8_t*)0x7fff001feec3 = t590;
    *(uint8_t*)0x7fff001feec2 = t591;
    *(uint8_t*)0x7fff001feec1 = t592;
    *(uint64_t*)0x7fff001feec0 = v5518;

    // 0x1807b8f42: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t593;
    *(uint8_t*)0x7fff001fefbe = t594;
    *(uint8_t*)0x7fff001fefbd = t595;
    *(uint8_t*)0x7fff001fefbc = t596;
    *(uint8_t*)0x7fff001fefbb = t597;
    *(uint8_t*)0x7fff001fefba = t598;
    *(uint8_t*)0x7fff001fefb9 = t599;
    *(uint64_t*)0x7fff001fefb8 = v5537;

    // 0x1807b8fd5: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = t600;
    *(uint8_t*)0x7fff001fefde = t601;
    *(uint8_t*)0x7fff001fefdd = t602;
    *(uint8_t*)0x7fff001fefdc = t603;
    *(uint8_t*)0x7fff001fefdb = t604;
    *(uint8_t*)0x7fff001fefda = t605;
    *(uint8_t*)0x7fff001fefd9 = t606;
    *(uint64_t*)0x7fff001fefd8 = v5710;

    // 0x1807b8ffe: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t607;
    *(uint8_t*)0x7fff001fefe6 = t608;
    *(uint8_t*)0x7fff001fefe5 = t609;
    *(uint8_t*)0x7fff001fefe4 = t610;
    *(uint8_t*)0x7fff001fefe3 = t611;
    *(uint8_t*)0x7fff001fefe2 = t612;
    *(uint8_t*)0x7fff001fefe1 = t613;
    *(uint64_t*)0x7fff001fefe0 = v5753;

    // 0x180d82289: push rbp
    *(uint8_t*)0x7fff001fee37 = t614;
    *(uint8_t*)0x7fff001fee36 = t615;
    *(uint8_t*)0x7fff001fee35 = t616;
    *(uint8_t*)0x7fff001fee34 = t617;
    *(uint8_t*)0x7fff001fee33 = t618;
    *(uint8_t*)0x7fff001fee32 = t619;
    *(uint8_t*)0x7fff001fee31 = t620;
    *(uint64_t*)0x7fff001fee30 = v5968;

    // 0x180d82298: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t621;
    *(uint8_t*)0x7fff001fed1e = t622;
    *(uint8_t*)0x7fff001fed1d = t623;
    *(uint8_t*)0x7fff001fed1c = t624;
    *(uint8_t*)0x7fff001fed1b = t625;
    *(uint8_t*)0x7fff001fed1a = t626;
    *(uint8_t*)0x7fff001fed19 = t627;
    *(uint64_t*)0x7fff001fed18 = v5995;

    // 0x180d822a4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t628;
    *(uint8_t*)0x7fff001fed2e = t629;
    *(uint8_t*)0x7fff001fed2d = t630;
    *(uint8_t*)0x7fff001fed2c = t631;
    *(uint8_t*)0x7fff001fed2b = t632;
    *(uint8_t*)0x7fff001fed2a = t633;
    *(uint8_t*)0x7fff001fed29 = t634;
    *(uint64_t*)0x7fff001fed28 = v6008;

    // 0x180d822b0: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t635;
    *(uint8_t*)0x7fff001fedb6 = t636;
    *(uint8_t*)0x7fff001fedb5 = t637;
    *(uint8_t*)0x7fff001fedb4 = t638;
    *(uint8_t*)0x7fff001fedb3 = t639;
    *(uint8_t*)0x7fff001fedb2 = t640;
    *(uint8_t*)0x7fff001fedb1 = t641;
    *(uint64_t*)0x7fff001fedb0 = v6021;

    // 0x180d822b9: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v6034;

    // 0x180d822c5: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t642;
    *(uint8_t*)0x7fff001fee0e = t643;
    *(uint8_t*)0x7fff001fee0d = t644;
    *(uint8_t*)0x7fff001fee0c = t645;
    *(uint8_t*)0x7fff001fee0b = t646;
    *(uint8_t*)0x7fff001fee0a = t647;
    *(uint8_t*)0x7fff001fee09 = t648;
    *(uint64_t*)0x7fff001fee08 = v6047;

    // 0x180d822e8: cmp r8, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x180d822fe: cmp r8, rcx
    *(bytes<0>*)<sym> = t650;

    // 0x180d8230d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t651;
    *(uint8_t*)0x7fff001fecae = t652;
    *(uint8_t*)0x7fff001fecad = t653;
    *(uint8_t*)0x7fff001fecac = t654;
    *(uint8_t*)0x7fff001fecab = t655;
    *(uint8_t*)0x7fff001fecaa = t656;
    *(uint8_t*)0x7fff001feca9 = t657;
    *(uint64_t*)0x7fff001feca8 = v6104;

    // 0x180d82339: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t658;
    *(uint8_t*)0x7fff001fed86 = t659;
    *(uint8_t*)0x7fff001fed85 = t660;
    *(uint8_t*)0x7fff001fed84 = t661;
    *(uint8_t*)0x7fff001fed83 = t662;
    *(uint8_t*)0x7fff001fed82 = t663;
    *(uint8_t*)0x7fff001fed81 = t664;
    *(uint64_t*)0x7fff001fed80 = v6144;

    // 0x180d82347: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v6102;

    // 0x180d82359: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t665;
    *(uint8_t*)0x7fff001fecb6 = t666;
    *(uint8_t*)0x7fff001fecb5 = t667;
    *(uint8_t*)0x7fff001fecb4 = t668;
    *(uint8_t*)0x7fff001fecb3 = t669;
    *(uint8_t*)0x7fff001fecb2 = t670;
    *(uint8_t*)0x7fff001fecb1 = t671;
    *(uint64_t*)0x7fff001fecb0 = v6190;

    // 0x180d82368: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6203;

    // 0x180d82374: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t672;
    *(uint8_t*)0x7fff001fed26 = t673;
    *(uint8_t*)0x7fff001fed25 = t674;
    *(uint8_t*)0x7fff001fed24 = t675;
    *(uint8_t*)0x7fff001fed23 = t676;
    *(uint8_t*)0x7fff001fed22 = t677;
    *(uint8_t*)0x7fff001fed21 = t678;
    *(uint64_t*)0x7fff001fed20 = v6216;

    // 0x180d82383: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v6229;

    // 0x180d82392: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t679;
    *(uint8_t*)0x7fff001fed56 = t680;
    *(uint8_t*)0x7fff001fed55 = t681;
    *(uint8_t*)0x7fff001fed54 = t682;
    *(uint8_t*)0x7fff001fed53 = t683;
    *(uint8_t*)0x7fff001fed52 = t684;
    *(uint8_t*)0x7fff001fed51 = t685;
    *(uint64_t*)0x7fff001fed50 = v6242;

    // 0x180d823a1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6255;

    // 0x180d823a8: mov ecx, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t686;

    // 0x180d823b0: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t597;
    *(uint8_t*)0x7fff001fee02 = t598;
    *(uint8_t*)0x7fff001fee01 = t599;
    *(uint32_t*)0x7fff001fee00 = v6268;

    // 0x180d823cb: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t687;
    *(uint8_t*)0x7fff001fee1e = t688;
    *(uint8_t*)0x7fff001fee1d = t689;
    *(uint8_t*)0x7fff001fee1c = t690;
    *(uint8_t*)0x7fff001fee1b = t691;
    *(uint8_t*)0x7fff001fee1a = t692;
    *(uint8_t*)0x7fff001fee19 = t693;
    *(uint64_t*)0x7fff001fee18 = v6060;

    // 0x180d82416: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t694;
    *(uint8_t*)0x7fff001fee26 = t695;
    *(uint8_t*)0x7fff001fee25 = t696;
    *(uint8_t*)0x7fff001fee24 = t697;
    *(uint8_t*)0x7fff001fee23 = t698;
    *(uint8_t*)0x7fff001fee22 = t699;
    *(uint8_t*)0x7fff001fee21 = t700;
    *(uint64_t*)0x7fff001fee20 = v6361;

    // 0x180d82486: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8248c: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180d824c8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d824cf: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x180d82510: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82516: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180d82586: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d825c5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d825e7: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v5460;

    // 0x180d8260f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82625: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8262a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d826a9: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v7055;

    // 0x180d826d5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7215;

    // 0x180d826f5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7269;

    // 0x180d8274d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7369;

    // 0x180d827d5: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7524;

    // 0x180d827e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d827fa: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v7469;

    // 0x180d8282a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8286d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d828a3: mov dword ptr [r11 + rdi], ecx
    *(uint8_t*)0x7fff001ff0a3 = t597;
    *(uint8_t*)0x7fff001ff0a2 = t598;
    *(uint8_t*)0x7fff001ff0a1 = t599;
    *(uint8_t*)0x7fff001ff0a0 = t701;
    *(uint32_t*)0x7fff001ff0a0 = v6268;

    // 0x180d828f7: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v7782;

    // 0x180d8297a: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v8020;

    // 0x180d82994: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8299a: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82a2c: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v8117;

    // 0x180d82a58: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0x67;
    *(uint8_t*)0x7fff001fecfe = 0x6d;
    *(uint8_t*)0x7fff001fecfd = 0x3;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x53;
    *(uint8_t*)0x7fff001fecfa = 0x10;
    *(uint8_t*)0x7fff001fecf9 = 0x6f;
    *(uint64_t*)0x7fff001fecf8 = v8224;

    // 0x180d82aa9: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9b61488a6be3ff90;

    // 0x180d82aaf: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v8408;

    // 0x180d82ac4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8446;

    // 0x180d82aca: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8459;

    // 0x180d82bff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82c11: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8845;

    // 0x180d82c3c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t702;
    *(uint8_t*)0x7fff001fecd6 = t703;
    *(uint8_t*)0x7fff001fecd5 = t704;
    *(uint8_t*)0x7fff001fecd4 = t705;
    *(uint8_t*)0x7fff001fecd3 = t706;
    *(uint8_t*)0x7fff001fecd2 = t707;
    *(uint8_t*)0x7fff001fecd1 = t708;
    *(uint64_t*)0x7fff001fecd0 = v8880;

    // 0x180d82cb8: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8505;

    // 0x180d82cfe: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t709;
    *(uint8_t*)0x7fff001fecc6 = t710;
    *(uint8_t*)0x7fff001fecc5 = t711;
    *(uint8_t*)0x7fff001fecc4 = t712;
    *(uint8_t*)0x7fff001fecc3 = t713;
    *(uint8_t*)0x7fff001fecc2 = t714;
    *(uint8_t*)0x7fff001fecc1 = t715;
    *(uint64_t*)0x7fff001fecc0 = v8696;

    // 0x180d82d4a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d82d6f: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t716;
    *(uint8_t*)0x7fff001fecbe = t717;
    *(uint8_t*)0x7fff001fecbd = t718;
    *(uint8_t*)0x7fff001fecbc = t719;
    *(uint8_t*)0x7fff001fecbb = t720;
    *(uint8_t*)0x7fff001fecba = t721;
    *(uint8_t*)0x7fff001fecb9 = t722;
    *(uint64_t*)0x7fff001fecb8 = v9257;

    // 0x180d82db8: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t723;
    *(uint8_t*)0x7fff001fecce = t724;
    *(uint8_t*)0x7fff001feccd = t725;
    *(uint8_t*)0x7fff001feccc = t726;
    *(uint8_t*)0x7fff001feccb = t727;
    *(uint8_t*)0x7fff001fecca = t728;
    *(uint8_t*)0x7fff001fecc9 = t729;
    *(uint64_t*)0x7fff001fecc8 = v9328;

    // 0x180d82eb7: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = t730;
    *(uint8_t*)0x7fff001fecde = t731;
    *(uint8_t*)0x7fff001fecdd = t732;
    *(uint8_t*)0x7fff001fecdc = t733;
    *(uint8_t*)0x7fff001fecdb = t734;
    *(uint8_t*)0x7fff001fecda = t735;
    *(uint8_t*)0x7fff001fecd9 = t736;
    *(uint64_t*)0x7fff001fecd8 = v9622;

    // 0x180d82ed2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t737;
    *(uint8_t*)0x7fff001fed46 = t738;
    *(uint8_t*)0x7fff001fed45 = t739;
    *(uint8_t*)0x7fff001fed44 = t740;
    *(uint8_t*)0x7fff001fed43 = t741;
    *(uint8_t*)0x7fff001fed42 = t742;
    *(uint8_t*)0x7fff001fed41 = t743;
    *(uint64_t*)0x7fff001fed40 = v9649;

    // 0x180d82edc: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t744;
    *(uint8_t*)0x7fff001fece6 = t745;
    *(uint8_t*)0x7fff001fece5 = t746;
    *(uint8_t*)0x7fff001fece4 = t747;
    *(uint8_t*)0x7fff001fece3 = t748;
    *(uint8_t*)0x7fff001fece2 = t749;
    *(uint8_t*)0x7fff001fece1 = t750;
    *(uint64_t*)0x7fff001fece0 = v9668;

    // 0x180d82eed: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v9698;

    // 0x180d82f33: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x11;
    *(uint8_t*)0x7fff001fecee = 0x33;
    *(uint8_t*)0x7fff001feced = 0x35;
    *(uint8_t*)0x7fff001fecec = 0x11;
    *(uint8_t*)0x7fff001feceb = 0x3f;
    *(uint8_t*)0x7fff001fecea = 0xb5;
    *(uint8_t*)0x7fff001fece9 = 0xc6;
    *(uint64_t*)0x7fff001fece8 = v9778;

    // 0x180d82f47: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9800;

    // 0x180d82f77: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x87;
    *(uint8_t*)0x7fff001fed8e = 0x86;
    *(uint8_t*)0x7fff001fed8d = 0x26;
    *(uint8_t*)0x7fff001fed8c = 0x2b;
    *(uint8_t*)0x7fff001fed8b = 0xb4;
    *(uint8_t*)0x7fff001fed8a = 0x2b;
    *(uint8_t*)0x7fff001fed89 = 0xf9;
    *(uint64_t*)0x7fff001fed88 = v9869;

    // 0x180d8309b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2b0c575b79daa050;

    // 0x180d830ab: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10235;

    // 0x180d83154: mov ecx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x180d8315d: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10457;

    // 0x180d83174: movzx ecx, cl
    *(bytes<0>*)<sym> = t752;
    *(bytes<0>*)<sym> = t753;

    // 0x180d83177: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t754;
    *(uint8_t*)0x7fff001fedce = t755;
    *(uint8_t*)0x7fff001fedcd = t756;
    *(uint8_t*)0x7fff001fedcc = t757;
    *(uint8_t*)0x7fff001fedcb = t758;
    *(uint8_t*)0x7fff001fedca = t759;
    *(uint8_t*)0x7fff001fedc9 = t760;
    *(uint64_t*)0x7fff001fedc8 = v10484;

    // 0x180d83192: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xbf;
    *(uint8_t*)0x7fff001fecf6 = 0x2;
    *(uint8_t*)0x7fff001fecf5 = 0x24;
    *(uint8_t*)0x7fff001fecf4 = 0xb3;
    *(uint8_t*)0x7fff001fecf3 = 0x43;
    *(uint8_t*)0x7fff001fecf2 = 0xaf;
    *(uint8_t*)0x7fff001fecf1 = 0x32;
    *(uint64_t*)0x7fff001fecf0 = v10517;

    // 0x180d831e2: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x34;
    *(uint8_t*)0x7fff001fed0e = 0x5f;
    *(uint8_t*)0x7fff001fed0d = 0x4d;
    *(uint8_t*)0x7fff001fed0c = 0x9a;
    *(uint8_t*)0x7fff001fed0b = 0x4c;
    *(uint8_t*)0x7fff001fed0a = 0x6a;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v10613;

    // 0x180d8323a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10711;

    // 0x180d8326d: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10311;

    // 0x180d83366: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11095;

    // 0x180d8337e: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcf9a1f019759dbea;

    // 0x180d833c4: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x47fc9d8a79ad0d98;

    // 0x180d83404: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xccdf70db7b55f708;

    // 0x180d8348e: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11313;

    // 0x180d8349c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t761;
    *(uint8_t*)0x7fff001feda6 = t762;
    *(uint8_t*)0x7fff001feda5 = t763;
    *(uint8_t*)0x7fff001feda4 = t764;
    *(uint8_t*)0x7fff001feda3 = t765;
    *(uint8_t*)0x7fff001feda2 = t766;
    *(uint8_t*)0x7fff001feda1 = t767;
    *(uint64_t*)0x7fff001feda0 = v11484;

    // 0x180d834d8: movzx ecx, r8b
    *(bytes<0>*)<sym> = t768;
    *(bytes<0>*)<sym> = t769;

    // 0x180d834dc: movzx eax, al
    *(bytes<0>*)<sym> = t770;
    *(bytes<0>*)<sym> = t771;

    // 0x180d834df: and eax, ecx
    *(bytes<0>*)<sym> = t772;

    // 0x180d834e4: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t773;
    *(uint8_t*)0x7fff001fedee = t774;
    *(uint8_t*)0x7fff001feded = t775;
    *(uint8_t*)0x7fff001fedec = t776;
    *(uint8_t*)0x7fff001fedeb = t777;
    *(uint8_t*)0x7fff001fedea = t778;
    *(uint8_t*)0x7fff001fede9 = t779;
    *(uint64_t*)0x7fff001fede8 = v11567;

    // 0x180d834f3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t780;
    *(uint8_t*)0x7fff001fed86 = t781;
    *(uint8_t*)0x7fff001fed85 = t782;
    *(uint8_t*)0x7fff001fed84 = t783;
    *(uint8_t*)0x7fff001fed83 = t758;
    *(uint8_t*)0x7fff001fed82 = t759;
    *(uint8_t*)0x7fff001fed81 = t760;
    *(uint64_t*)0x7fff001fed80 = v11589;

    // 0x180d8350e: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v11625;

    // 0x180d83526: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v11649;

    // 0x180d8352d: or eax, r8d
    *(bytes<0>*)<sym> = t784;

    // 0x180d83530: and eax, ecx
    *(bytes<0>*)<sym> = t785;

    // 0x180d8353c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t786;
    *(uint8_t*)0x7fff001fed7e = t787;
    *(uint8_t*)0x7fff001fed7d = t788;
    *(uint8_t*)0x7fff001fed7c = t789;
    *(uint8_t*)0x7fff001fed7b = t790;
    *(uint8_t*)0x7fff001fed7a = t791;
    *(uint8_t*)0x7fff001fed79 = t792;
    *(uint64_t*)0x7fff001fed78 = v11696;

    // 0x180d835d9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t793;
    *(uint8_t*)0x7fff001fee16 = t794;
    *(uint8_t*)0x7fff001fee15 = t795;
    *(uint8_t*)0x7fff001fee14 = t796;
    *(uint8_t*)0x7fff001fee13 = t797;
    *(uint8_t*)0x7fff001fee12 = t798;
    *(uint8_t*)0x7fff001fee11 = t799;
    *(uint64_t*)0x7fff001fee10 = v11860;

    // 0x180d835ef: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11889;

    // 0x180d835fa: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t800;
    *(uint8_t*)0x7fff001fed96 = t801;
    *(uint8_t*)0x7fff001fed95 = t802;
    *(uint8_t*)0x7fff001fed94 = t803;
    *(uint8_t*)0x7fff001fed93 = t804;
    *(uint8_t*)0x7fff001fed92 = t805;
    *(uint8_t*)0x7fff001fed91 = t806;
    *(uint64_t*)0x7fff001fed90 = v11856;

    // 0x180d83635: cmp r14d, esi
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180d83660: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xff800100;

    // 0x180d8366a: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x7fff00;

    // 0x180d83696: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t807;
    *(uint8_t*)0x7fff001fed9e = t808;
    *(uint8_t*)0x7fff001fed9d = t809;
    *(uint8_t*)0x7fff001fed9c = t810;
    *(uint8_t*)0x7fff001fed9b = t811;
    *(uint8_t*)0x7fff001fed9a = t812;
    *(uint8_t*)0x7fff001fed99 = t813;
    *(uint64_t*)0x7fff001fed98 = v12147;

    // 0x180d83766: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12413;

    // 0x180d837a3: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x180d837ca: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d837d0: test r15d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d83845: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t814;
    *(uint8_t*)0x7fff001fee26 = t815;
    *(uint8_t*)0x7fff001fee25 = t816;
    *(uint8_t*)0x7fff001fee24 = t817;
    *(uint8_t*)0x7fff001fee23 = t818;
    *(uint8_t*)0x7fff001fee22 = t819;
    *(uint8_t*)0x7fff001fee21 = t820;
    *(uint64_t*)0x7fff001fee20 = v12764;

    // 0x180d838e6: and eax, r13d
    *(bytes<0>*)<sym> = t821;

    // 0x180d838e9: add eax, eax
    *(bytes<0>*)<sym> = t822;

    // 0x180d838eb: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t823;

    // 0x180d838f4: mov dword ptr [rbp - 0x28], edx
    *(uint8_t*)0x7fff001fee0b = t824;
    *(uint8_t*)0x7fff001fee0a = t825;
    *(uint8_t*)0x7fff001fee09 = t826;
    *(uint32_t*)0x7fff001fee08 = v13006;

    // 0x180d838f7: sub ecx, eax
    *(bytes<0>*)<sym> = t827;

    // 0x180d838fc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t828;
    *(uint8_t*)0x7fff001fee1e = t829;
    *(uint8_t*)0x7fff001fee1d = t830;
    *(uint8_t*)0x7fff001fee1c = t831;
    *(uint8_t*)0x7fff001fee1b = t832;
    *(uint8_t*)0x7fff001fee1a = t833;
    *(uint8_t*)0x7fff001fee19 = t834;
    *(uint64_t*)0x7fff001fee18 = v13021;

    // 0x180d8390e: and r9d, eax
    *(bytes<0>*)<sym> = t835;

    // 0x180d83911: mov eax, r13d
    *(bytes<0>*)<sym> = t836;

    // 0x180d83919: and eax, esi
    *(bytes<0>*)<sym> = t837;

    // 0x180d8391b: and edx, esi
    *(bytes<0>*)<sym> = t838;

    // 0x180d8391d: and r8d, esi
    *(bytes<0>*)<sym> = t839;

    // 0x180d8392e: lea r10d, [r11 + rcx]
    *(bytes<0>*)<sym> = t840;

    // 0x180d83932: and ecx, esi
    *(bytes<0>*)<sym> = t841;

    // 0x180d83936: cmp eax, edx
    *(bytes<0>*)<sym> = t842;

    // 0x180d8393f: cmp r8d, edx
    *(bytes<0>*)<sym> = t843;

    // 0x180d83946: add r10d, edi
    *(bytes<0>*)<sym> = t844;

    // 0x180d83951: and ebx, eax
    *(bytes<0>*)<sym> = t845;

    // 0x180d83953: sub r10d, r9d
    *(bytes<0>*)<sym> = t846;

    // 0x180d83956: sub r10d, r14d
    *(bytes<0>*)<sym> = t847;

    // 0x180d83959: and eax, r10d
    *(bytes<0>*)<sym> = t848;

    // 0x180d8395c: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = t849;
    *(uint8_t*)0x7fff001fee12 = t850;
    *(uint8_t*)0x7fff001fee11 = t851;
    *(uint32_t*)0x7fff001fee10 = v13199;

    // 0x180d83986: cmp ecx, ebx
    *(bytes<0>*)<sym> = t852;

    // 0x180d839a0: mov qword ptr [r12 + r13], rcx
    *(uint8_t*)0x7fff001fec9f = t853;
    *(uint8_t*)0x7fff001fec9e = t854;
    *(uint8_t*)0x7fff001fec9d = t855;
    *(uint8_t*)0x7fff001fec9c = t856;
    *(uint8_t*)0x7fff001fec9b = t857;
    *(uint8_t*)0x7fff001fec9a = t858;
    *(uint8_t*)0x7fff001fec99 = t859;
    *(uint64_t*)0x7fff001fec98 = v13288;

    // 0x180d839a4: add r11d, edi
    *(bytes<0>*)<sym> = t860;

    // 0x180d839a9: test r11d, 0xffffff
    *(bytes<0>*)<sym> = t861;

    // 0x180d839b3: and ecx, edi
    *(bytes<0>*)<sym> = t862;

    // 0x180d839b5: or ecx, edx
    *(bytes<0>*)<sym> = t863;

    // 0x180d839b9: cmp dword ptr [rbp - 0x20], ebx
    *(bytes<0>*)<sym> = t864;

    // 0x180d839bf: add r9d, r14d
    *(bytes<0>*)<sym> = t865;

    // 0x180d839c2: neg r9d
    *(bytes<0>*)<sym> = t866;

    // 0x180d839c7: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t867;

    // 0x180d839d2: and edi, r14d
    *(bytes<0>*)<sym> = t868;

    // 0x180d839d5: or edi, edx
    *(bytes<0>*)<sym> = t869;

    // 0x180d839d9: add eax, r10d
    *(bytes<0>*)<sym> = t870;

    // 0x180d839dc: add eax, ecx
    *(bytes<0>*)<sym> = t871;

    // 0x180d839de: sub eax, edi
    *(bytes<0>*)<sym> = t872;

    // 0x180d83a0a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t873;
    *(uint8_t*)0x7fff001fedfe = t874;
    *(uint8_t*)0x7fff001fedfd = t875;
    *(uint8_t*)0x7fff001fedfc = t876;
    *(uint8_t*)0x7fff001fedfb = t877;
    *(uint8_t*)0x7fff001fedfa = t878;
    *(uint8_t*)0x7fff001fedf9 = t879;
    *(uint64_t*)0x7fff001fedf8 = v13491;

    // 0x180d83a2a: and r8d, eax
    *(bytes<0>*)<sym> = t880;

    // 0x180d83a3a: and r9d, esi
    *(bytes<0>*)<sym> = t881;

    // 0x180d83a41: and r11d, esi
    *(bytes<0>*)<sym> = t882;

    // 0x180d83a64: add eax, esi
    *(bytes<0>*)<sym> = t883;

    // 0x180d83a68: cmp edx, r9d
    *(bytes<0>*)<sym> = t884;

    // 0x180d83a74: cmp r11d, edx
    *(bytes<0>*)<sym> = t885;

    // 0x180d83a7b: add eax, ebx
    *(bytes<0>*)<sym> = t886;

    // 0x180d83a7f: and edx, r12d
    *(bytes<0>*)<sym> = t887;

    // 0x180d83a82: sub eax, r8d
    *(bytes<0>*)<sym> = t888;

    // 0x180d83a85: sub eax, r9d
    *(bytes<0>*)<sym> = t889;

    // 0x180d83a88: and r12d, eax
    *(bytes<0>*)<sym> = t890;

    // 0x180d83aaa: cmp r14d, edx
    *(bytes<0>*)<sym> = t891;

    // 0x180d83ab0: add esi, ebx
    *(bytes<0>*)<sym> = t892;

    // 0x180d83ab2: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t893;

    // 0x180d83ac1: cmp r12d, edx
    *(bytes<0>*)<sym> = t894;

    // 0x180d83ad2: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t895;
    *(uint8_t*)0x7fff001fee46 = t896;
    *(uint8_t*)0x7fff001fee45 = t897;
    *(uint8_t*)0x7fff001fee44 = t898;
    *(uint8_t*)0x7fff001fee43 = t899;
    *(uint8_t*)0x7fff001fee42 = t900;
    *(uint8_t*)0x7fff001fee41 = t901;
    *(uint64_t*)0x7fff001fee40 = v13795;

    // 0x180d83adc: mov qword ptr [rcx + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t902;
    *(uint8_t*)0x7fff001fee7e = t903;
    *(uint8_t*)0x7fff001fee7d = t904;
    *(uint8_t*)0x7fff001fee7c = t905;
    *(uint8_t*)0x7fff001fee7b = t906;
    *(uint8_t*)0x7fff001fee7a = t907;
    *(uint8_t*)0x7fff001fee79 = t908;
    *(uint64_t*)0x7fff001fee78 = v13808;

    // 0x180d83ae4: mov qword ptr [rcx + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t909;
    *(uint8_t*)0x7fff001feebe = t910;
    *(uint8_t*)0x7fff001feebd = t911;
    *(uint8_t*)0x7fff001feebc = t912;
    *(uint8_t*)0x7fff001feebb = t913;
    *(uint8_t*)0x7fff001feeba = t914;
    *(uint8_t*)0x7fff001feeb9 = t915;
    *(uint64_t*)0x7fff001feeb8 = v13821;

    // 0x180d83ae8: mov qword ptr [rcx + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t916;
    *(uint8_t*)0x7fff001feec6 = t917;
    *(uint8_t*)0x7fff001feec5 = t918;
    *(uint8_t*)0x7fff001feec4 = t919;
    *(uint8_t*)0x7fff001feec3 = t920;
    *(uint8_t*)0x7fff001feec2 = t921;
    *(uint8_t*)0x7fff001feec1 = t922;
    *(uint64_t*)0x7fff001feec0 = v12975;

    // 0x180d83af2: add r8d, r9d
    *(bytes<0>*)<sym> = t923;

    // 0x180d83af5: neg r8d
    *(bytes<0>*)<sym> = t924;

    // 0x180d83af8: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t925;

    // 0x180d83b20: movzx eax, al
    *(bytes<0>*)<sym> = t926;
    *(bytes<0>*)<sym> = t927;

    // 0x180d83b2d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t928;
    *(uint8_t*)0x7fff001fee1e = t929;
    *(uint8_t*)0x7fff001fee1d = t930;
    *(uint8_t*)0x7fff001fee1c = t931;
    *(uint8_t*)0x7fff001fee1b = t932;
    *(uint8_t*)0x7fff001fee1a = t933;
    *(uint8_t*)0x7fff001fee19 = t934;
    *(uint64_t*)0x7fff001fee18 = v13940;

    // 0x180d83b53: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t935;
    *(uint8_t*)0x7fff001fed56 = t936;
    *(uint8_t*)0x7fff001fed55 = t937;
    *(uint8_t*)0x7fff001fed54 = t938;
    *(uint8_t*)0x7fff001fed53 = t939;
    *(uint8_t*)0x7fff001fed52 = t940;
    *(uint8_t*)0x7fff001fed51 = t941;
    *(uint64_t*)0x7fff001fed50 = v13980;

    // 0x180d83b8c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14057;

    // 0x180d83bb9: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t942;
    *(uint8_t*)0x7fff001fee16 = t943;
    *(uint8_t*)0x7fff001fee15 = t944;
    *(uint8_t*)0x7fff001fee14 = t945;
    *(uint8_t*)0x7fff001fee13 = t946;
    *(uint8_t*)0x7fff001fee12 = t947;
    *(uint8_t*)0x7fff001fee11 = t948;
    *(uint64_t*)0x7fff001fee10 = v14108;

    // 0x180d83bc1: and eax, edx
    *(bytes<0>*)<sym> = t949;

    // 0x180d83bc3: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t950;
    *(uint8_t*)0x7fff001fedee = t951;
    *(uint8_t*)0x7fff001feded = t952;
    *(uint8_t*)0x7fff001fedec = t953;
    *(uint8_t*)0x7fff001fedeb = t954;
    *(uint8_t*)0x7fff001fedea = t955;
    *(uint8_t*)0x7fff001fede9 = t956;
    *(uint64_t*)0x7fff001fede8 = v14128;

    // 0x180d83bca: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v14146;

    // 0x180d83bd5: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14165;

    // 0x180d83c0a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14214;

    // 0x180d83c25: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t957;
    *(uint8_t*)0x7fff001fee0e = t958;
    *(uint8_t*)0x7fff001fee0d = t959;
    *(uint8_t*)0x7fff001fee0c = t960;
    *(uint8_t*)0x7fff001fee0b = t961;
    *(uint8_t*)0x7fff001fee0a = t962;
    *(uint8_t*)0x7fff001fee09 = t963;
    *(uint64_t*)0x7fff001fee08 = v14247;

    // 0x180d83cbd: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t964;
    *(uint8_t*)0x7fff001fef0e = t965;
    *(uint8_t*)0x7fff001fef0d = t966;
    *(uint8_t*)0x7fff001fef0c = t967;
    *(uint8_t*)0x7fff001fef0b = t968;
    *(uint8_t*)0x7fff001fef0a = t969;
    *(uint8_t*)0x7fff001fef09 = t970;
    *(uint64_t*)0x7fff001fef08 = v14443;

    // 0x180d83ce0: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t971;
    *(uint8_t*)0x7fff001fef3e = t972;
    *(uint8_t*)0x7fff001fef3d = t973;
    *(uint8_t*)0x7fff001fef3c = t974;
    *(uint8_t*)0x7fff001fef3b = t975;
    *(uint8_t*)0x7fff001fef3a = t976;
    *(uint8_t*)0x7fff001fef39 = t977;
    *(uint64_t*)0x7fff001fef38 = v14489;

    // 0x180d83d05: mov qword ptr [r14 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t978;
    *(uint8_t*)0x7fff001fef66 = t979;
    *(uint8_t*)0x7fff001fef65 = t980;
    *(uint8_t*)0x7fff001fef64 = t981;
    *(uint8_t*)0x7fff001fef63 = t982;
    *(uint8_t*)0x7fff001fef62 = t983;
    *(uint8_t*)0x7fff001fef61 = t984;
    *(uint64_t*)0x7fff001fef60 = v14546;

    // 0x180d83d3f: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14629;

    // 0x180d83d5e: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t985;
    *(uint8_t*)0x7fff001fefde = t986;
    *(uint8_t*)0x7fff001fefdd = t987;
    *(uint8_t*)0x7fff001fefdc = t988;
    *(uint8_t*)0x7fff001fefdb = t989;
    *(uint8_t*)0x7fff001fefda = t990;
    *(uint8_t*)0x7fff001fefd9 = t991;
    *(uint64_t*)0x7fff001fefd8 = v14658;

    // 0x1803d0403: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x1803d0408;

    // 0x1803d0410: call 0x1800cb35e
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x1803d0415;

    // 0x1800cb35e: push r15
    *(uint8_t*)0x7fff001feff7 = t992;
    *(uint8_t*)0x7fff001feff6 = t993;
    *(uint8_t*)0x7fff001feff5 = t994;
    *(uint8_t*)0x7fff001feff4 = t995;
    *(uint8_t*)0x7fff001feff3 = t996;
    *(uint8_t*)0x7fff001feff2 = t997;
    *(uint8_t*)0x7fff001feff1 = t998;
    *(uint64_t*)0x7fff001feff0 = v14829;

    // 0x1800cb360: push r14
    *(uint8_t*)0x7fff001fefef = t999;
    *(uint8_t*)0x7fff001fefee = t1000;
    *(uint8_t*)0x7fff001fefed = t1001;
    *(uint8_t*)0x7fff001fefec = t1002;
    *(uint8_t*)0x7fff001fefeb = t1003;
    *(uint8_t*)0x7fff001fefea = t1004;
    *(uint8_t*)0x7fff001fefe9 = t1005;
    *(uint64_t*)0x7fff001fefe8 = v14833;

    // 0x1800cb362: push r12
    *(uint8_t*)0x7fff001fefe7 = t1006;
    *(uint8_t*)0x7fff001fefe6 = t1007;
    *(uint8_t*)0x7fff001fefe5 = t1008;
    *(uint8_t*)0x7fff001fefe4 = t1009;
    *(uint8_t*)0x7fff001fefe3 = t1010;
    *(uint8_t*)0x7fff001fefe2 = t1011;
    *(uint8_t*)0x7fff001fefe1 = t1012;
    *(uint64_t*)0x7fff001fefe0 = v14843;

    // 0x1800cb364: push rsi
    *(uint8_t*)0x7fff001fefdf = t1013;
    *(uint8_t*)0x7fff001fefde = t1014;
    *(uint8_t*)0x7fff001fefdd = t1015;
    *(uint8_t*)0x7fff001fefdc = t1016;
    *(uint8_t*)0x7fff001fefdb = t1017;
    *(uint8_t*)0x7fff001fefda = t1018;
    *(uint8_t*)0x7fff001fefd9 = t1019;
    *(uint64_t*)0x7fff001fefd8 = v14849;

    // 0x1800cb365: push rdi
    *(uint8_t*)0x7fff001fefd7 = t1020;
    *(uint8_t*)0x7fff001fefd6 = t1021;
    *(uint8_t*)0x7fff001fefd5 = t1022;
    *(uint8_t*)0x7fff001fefd4 = t1023;
    *(uint8_t*)0x7fff001fefd3 = t1024;
    *(uint8_t*)0x7fff001fefd2 = t1025;
    *(uint8_t*)0x7fff001fefd1 = t1026;
    *(uint64_t*)0x7fff001fefd0 = v14807;

    // 0x1800cb366: push rbx
    *(uint8_t*)0x7fff001fefcf = t1027;
    *(uint8_t*)0x7fff001fefce = t1028;
    *(uint8_t*)0x7fff001fefcd = t1029;
    *(uint8_t*)0x7fff001fefcc = t1030;
    *(uint8_t*)0x7fff001fefcb = t1031;
    *(uint8_t*)0x7fff001fefca = t1032;
    *(uint8_t*)0x7fff001fefc9 = t1033;
    *(uint64_t*)0x7fff001fefc8 = v14841;

    // 0x1800cb3f4: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xb3;
    *(uint64_t*)0x7fff001fef88 = 0x1800cb3f7;

    // 0xa375d6adeb356eb9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1034;
    *(uint8_t*)0xf827bf9e19b2a65f = t1034;

    // 0xa375d6adeb356ebb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1035;
    *(uint8_t*)0xf827bf9e19b2a65f = t1035;

    // 0xa375d6adeb356ebd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1036;
    *(uint8_t*)0xf827bf9e19b2a65f = t1036;

    // 0xa375d6adeb356ebf: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1037;
    *(uint8_t*)0xf827bf9e19b2a65f = t1037;

    // 0xa375d6adeb356ec1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1038;
    *(uint8_t*)0xf827bf9e19b2a65f = t1038;

    // 0xa375d6adeb356ec3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1039;
    *(uint8_t*)0xf827bf9e19b2a65f = t1039;

    // 0xa375d6adeb356ec5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1040;
    *(uint8_t*)0xf827bf9e19b2a65f = t1040;

    // 0xa375d6adeb356ec7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1041;
    *(uint8_t*)0xf827bf9e19b2a65f = t1041;

    // 0xa375d6adeb356ec9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1042;
    *(uint8_t*)0xf827bf9e19b2a65f = t1042;

    // 0xa375d6adeb356ecb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1043;
    *(uint8_t*)0xf827bf9e19b2a65f = t1043;

    // 0xa375d6adeb356ecd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1044;
    *(uint8_t*)0xf827bf9e19b2a65f = t1044;

    // 0xa375d6adeb356ecf: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1045;
    *(uint8_t*)0xf827bf9e19b2a65f = t1045;

    // 0xa375d6adeb356ed1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1046;
    *(uint8_t*)0xf827bf9e19b2a65f = t1046;

    // 0xa375d6adeb356ed3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1047;
    *(uint8_t*)0xf827bf9e19b2a65f = t1047;

    // 0xa375d6adeb356ed5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1048;
    *(uint8_t*)0xf827bf9e19b2a65f = t1048;

    // 0xa375d6adeb356ed7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1049;
    *(uint8_t*)0xf827bf9e19b2a65f = t1049;

    // 0xa375d6adeb356ed9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1050;
    *(uint8_t*)0xf827bf9e19b2a65f = t1050;

    // 0xa375d6adeb356edb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1051;
    *(uint8_t*)0xf827bf9e19b2a65f = t1051;

    // 0xa375d6adeb356edd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1052;
    *(uint8_t*)0xf827bf9e19b2a65f = t1052;

    // 0xa375d6adeb356edf: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1053;
    *(uint8_t*)0xf827bf9e19b2a65f = t1053;

    // 0xa375d6adeb356ee1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1054;
    *(uint8_t*)0xf827bf9e19b2a65f = t1054;

    // 0xa375d6adeb356ee3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1055;
    *(uint8_t*)0xf827bf9e19b2a65f = t1055;

    // 0xa375d6adeb356ee5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1056;
    *(uint8_t*)0xf827bf9e19b2a65f = t1056;

    // 0xa375d6adeb356ee7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1057;
    *(uint8_t*)0xf827bf9e19b2a65f = t1057;

    // 0xa375d6adeb356ee9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1058;
    *(uint8_t*)0xf827bf9e19b2a65f = t1058;

    // 0xa375d6adeb356eeb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1059;
    *(uint8_t*)0xf827bf9e19b2a65f = t1059;

    // 0xa375d6adeb356eed: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1060;
    *(uint8_t*)0xf827bf9e19b2a65f = t1060;

    // 0xa375d6adeb356eef: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1061;
    *(uint8_t*)0xf827bf9e19b2a65f = t1061;

    // 0xa375d6adeb356ef1: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1062;
    *(uint8_t*)0xf827bf9e19b2a65f = t1062;

    // 0xa375d6adeb356ef3: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1063;
    *(uint8_t*)0xf827bf9e19b2a65f = t1063;

    // 0xa375d6adeb356ef5: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1064;
    *(uint8_t*)0xf827bf9e19b2a65f = t1064;

    // 0xa375d6adeb356ef7: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1065;
    *(uint8_t*)0xf827bf9e19b2a65f = t1065;

    // 0xa375d6adeb356ef9: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1066;
    *(uint8_t*)0xf827bf9e19b2a65f = t1066;

    // 0xa375d6adeb356efb: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1067;
    *(uint8_t*)0xf827bf9e19b2a65f = t1067;

    // 0xa375d6adeb356efd: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1068;
    *(uint8_t*)0xf827bf9e19b2a65f = t1068;

    // 0xa375d6adeb356eff: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1069;
    *(uint8_t*)0xf827bf9e19b2a65f = t1069;

    // 0xa375d6adeb356f01: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1070;
    *(uint8_t*)0xf827bf9e19b2a65f = t1070;

    // 0xa375d6adeb356f03: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1071;
    *(uint8_t*)0xf827bf9e19b2a65f = t1071;

    // 0xa375d6adeb356f05: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1072;
    *(uint8_t*)0xf827bf9e19b2a65f = t1072;

    // 0xa375d6adeb356f07: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1073;
    *(uint8_t*)0xf827bf9e19b2a65f = t1073;

    // 0xa375d6adeb356f09: add byte ptr [rax], al
    *(uint8_t*)0xf827bf9e19b2a65f = t1074;
    *(uint8_t*)0xf827bf9e19b2a65f = t1074;
```
