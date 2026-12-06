# Devirtualized pseudocode — chain driver_140427265

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140427265` |
| seed | `0xda9b8afe4de2e084` |
| insns_emulated | `3861` |
| expected_insns | `1154` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa99c168b1c34edf4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1116 |
| raw mem_writes | 6812 |
| stmts after lifting | 2858 |
| constant-only writes before fold | 1295 |
| constant-only writes after fold  | 1295 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 708 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x1df3bbdf43
   rcx = 0xfbad62
   rdx = 0x1df3bbdf43
   r12 = 0x404bbea393a30cbb
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0xa99c168b1c34edf6
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3461)
    t2 = zext<?>(v3467)
    t3 = (v3472 ^ v3470)
    t4 = (v3476 * v3470)
    t5 = (v3487 >> 0x3c)
    t6 = (v3496 >> 0x20)
    t7 = (v3498 >> (zext<64>(extract<7:0>(v3489)) & 0x3f))
    t8 = (v3505 ^ v3483)
    t9 = (v3512 * v3470)
   t10 = (v3527 ^ v3525)
   t11 = (v3529 * v3525)
   t12 = (v3540 >> 0x3c)
   t13 = (v3549 >> 0x20)
   t14 = (v3551 >> (zext<64>(extract<7:0>(v3542)) & 0x3f))
   t15 = (v3558 ^ v3536)
   t16 = (v3565 * v3525)
   t17 = (v3572 ^ v3523)
   t18 = (v3583 ^ v3576)
   t19 = (v3605 ^ v3603)
   t20 = (v3620 * v3603)
   t21 = (v3631 >> 0x3c)
   t22 = (v3640 >> 0x20)
   t23 = (v3642 >> (zext<64>(extract<7:0>(v3633)) & 0x3f))
   t24 = (v3649 ^ v3627)
   t25 = (v3656 * v3603)
   t26 = (v3663 ^ v3523)
   t27 = (v3689 ^ v3687)
   t28 = (v3691 * v3687)
   t29 = (v3702 >> 0x3c)
   t30 = (v3711 >> 0x20)
   t31 = (v3713 >> (zext<64>(extract<7:0>(v3704)) & 0x3f))
   t32 = (v3727 ^ v3667)
   t33 = (v3720 ^ v3698)
   t34 = (v3747 * v3687)
   t35 = (v3754 ^ v3674)
   t36 = (v3765 ^ v3758)
   t37 = (v3789 ^ v3787)
   t38 = (v3793 * v3787)
   t39 = (v3804 >> 0x3c)
   t40 = (v3813 >> 0x20)
   t41 = (v3815 >> (zext<64>(extract<7:0>(v3806)) & 0x3f))
   t42 = (v3822 ^ v3800)
   t43 = (v3838 ^ v3836)
   t44 = (v3842 * v3836)
   t45 = (v3853 >> 0x3c)
   t46 = (v3862 >> 0x20)
   t47 = (v3864 >> (zext<64>(extract<7:0>(v3855)) & 0x3f))
   t48 = (v3829 * v3787)
   t49 = (v3871 ^ v3849)
   t50 = (v3882 * v3836)
   t51 = (v3878 ^ v3889)
   t52 = concat(0x0, ((v3915 == 1) ? 0x1 : 0x0))
   t53 = (v3928 ^ v3926)
   t54 = (v3941 * v3926)
   t55 = (v3952 >> 0x3c)
   t56 = (v3961 >> 0x20)
   t57 = (v3963 >> (zext<64>(extract<7:0>(v3954)) & 0x3f))
   t58 = (v3970 ^ v3948)
   t59 = (v3977 * v3926)
   t60 = (v3984 ^ v3889)
   t61 = concat(extract<63:8>(v3849), ((v4014 == 1) ? 0x1 : 0x0))
   t62 = (v4024 ^ v4022)
   t63 = (v4026 * v4022)
   t64 = (v4037 >> 0x3c)
   t65 = (v4046 >> 0x20)
   t66 = (v4048 >> (zext<64>(extract<7:0>(v4039)) & 0x3f))
   t67 = (v4055 ^ v4033)
   t68 = (v4062 * v4022)
   t69 = (v4069 ^ v3889)
   t70 = concat(0x0, ((v4088 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v4125)
   t72 = concat(extract<63:8>(v4126), (((v4014 == 1) ? 0x1 : 0x0) & ((v4088 == 1) ? 0x1 : 0x0)))
   t73 = concat(extract<63:8>(v4126), 0x0)
   t74 = (v3729 | v3767)
   t75 = (v4151 | v3585)
   t76 = concat(0x0, ((v4163 == 0) ? 0x1 : 0x0))
   t77 = concat(0x0, (((v4163 == 0) ? 0x1 : 0x0) | 0x1))
   t78 = zext<?>(v4182)
   t79 = (v4192 * v4185)
   t80 = (v4200 * v4198)
   t81 = extract<127:64>((zext<?>(v4200) * 0xdca21c397509e43a))
   t82 = (v4209 | v4194)
   t83 = (v4220 * v4218)
   t84 = extract<127:64>((zext<?>(v4220) * 0xd46a5ad0cb4af1a))
   t85 = (v4231 * v4185)
   t86 = (v4229 | v4233)
   t87 = (v4244 * v4185)
   t88 = (v4252 * v4250)
   t89 = extract<127:64>((zext<?>(v4252) * 0xac08018131eef138))
   t90 = (v4255 | v4246)
   t91 = (v4259 + v4268)
   t92 = ((v4289 + v4261) + zext<?>(v4272))
   t93 = (v4310 + v4227)
   t94 = ((v4331 + v4237) + zext<?>(v4314))
   t95 = (v4352 + v4207)
   t96 = ((v4375 + v4211) + zext<?>(v4356))
   t97 = (v4615 & v4628)
   t98 = (v4628 >> 0x29)
   t99 = (v4724 & v4720)
  t100 = (v4822 >> 0x23)
  t101 = (v4789 & v4720)
  t102 = (v4852 >> 0x24)
  t103 = zext<?>(v4869)
  t104 = (v4791 & v4720)
  t105 = (v4893 << 0x24)
  t106 = (v4901 | v4878)
  t107 = (v4934 - v4908)
  t108 = (v4926 + v4947)
  t109 = (v4976 + v4947)
  t110 = (v4983 - v4991)
  t111 = (v5003 + v4995)
  t112 = (v4908 + v4991)
  t113 = (v5019 ^ v5015)
  t114 = (v5021 * v5015)
  t115 = (v5032 >> 0x3c)
  t116 = (v5041 >> 0x20)
  t117 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
  t118 = (v5050 ^ v5028)
  t119 = (v5080 * v5015)
  t120 = (v5093 ^ v5091)
  t121 = (v5097 * v5091)
  t122 = (v5108 >> 0x3c)
  t123 = (v5117 >> 0x20)
  t124 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
  t125 = (v5135 ^ v5133)
  t126 = (v5137 * v5133)
  t127 = (v5148 >> 0x3c)
  t128 = (v5157 >> 0x20)
  t129 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
  t130 = (v5126 ^ v5104)
  t131 = (v5173 * v5091)
  t132 = (v5166 ^ v5144)
  t133 = (v5184 * v5133)
  t134 = (v5180 ^ v5087)
  t135 = (v5213 + v5195)
  t136 = (v5191 ^ v5087)
  t137 = (v5230 ^ v5223)
  t138 = concat(0x0, ((v5244 == 0) ? 0x1 : 0x0))
  t139 = (v5261 ^ v5259)
  t140 = (v5263 * v5259)
  t141 = (v5274 >> 0x3c)
  t142 = (v5283 >> 0x20)
  t143 = (v5285 >> (zext<64>(extract<7:0>(v5276)) & 0x3f))
  t144 = (v5292 ^ v5270)
  t145 = (v5299 * v5259)
  t146 = (v5306 ^ v5087)
  t147 = (v5317 ^ v5310)
  t148 = concat(0x0, ((v5331 == 0) ? 0x1 : 0x0))
  t149 = (v5326 | v5239)
  t150 = concat(0x0, ((v5358 == 1) ? 0x1 : 0x0))
  t151 = (v5364 ^ v5362)
  t152 = (v5366 * v5362)
  t153 = (v5377 >> 0x3c)
  t154 = (v5386 >> 0x20)
  t155 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
  t156 = (v5395 ^ v5373)
  t157 = (v5402 * v5362)
  t158 = (v5409 ^ v5087)
  t159 = concat(0x0, ((v5435 == 0) ? 0x1 : 0x0))
  t160 = concat(0x0, ((v5435 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v5454)
  t162 = (v5477 ^ v5475)
  t163 = (v5479 * v5475)
  t164 = (v5490 >> 0x3c)
  t165 = (v5499 >> 0x20)
  t166 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t167 = (v5508 ^ v5486)
  t168 = (v5524 ^ v5522)
  t169 = (v5526 * v5522)
  t170 = (v5537 >> 0x3c)
  t171 = (v5546 >> 0x20)
  t172 = (v5548 >> (zext<64>(extract<7:0>(v5539)) & 0x3f))
  t173 = (v5515 * v5475)
  t174 = (v5555 ^ v5533)
  t175 = (v5566 * v5522)
  t176 = (v5573 ^ v5562)
  t177 = (v5586 ^ v5584)
  t178 = (v5588 * v5584)
  t179 = (v5599 >> 0x3c)
  t180 = (v5608 >> 0x20)
  t181 = (v5610 >> (zext<64>(extract<7:0>(v5601)) & 0x3f))
  t182 = (v5624 ^ v5577)
  t183 = (v5617 ^ v5595)
  t184 = (v5633 * v5584)
  t185 = (v5640 ^ v5562)
  t186 = (v5651 ^ v5644)
  t187 = (v5653 | v5626)
  t188 = (v5682 ^ v5680)
  t189 = (v5684 * v5680)
  t190 = (v5695 >> 0x3c)
  t191 = (v5704 >> 0x20)
  t192 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
  t193 = (v5713 ^ v5691)
  t194 = (v5720 * v5680)
  t195 = (v5727 ^ v5562)
  t196 = (v5215 * v5462)
  t197 = (v5762 - v5738)
  t198 = (v5776 ^ v5731)
  t199 = concat(0x0, ((v5790 == 1) ? 0x1 : 0x0))
  t200 = (v5785 | v5667)
  t201 = concat(0x0, ((v5817 == 0) ? 0x1 : 0x0))
  t202 = zext<?>(v5875)
  t203 = (v5772 + v5738)
  t204 = (v5905 - v5912)
  t205 = (v5928 + v5920)
  t206 = (v5930 * v5876)
  t207 = (v5938 + v5912)
  t208 = (v5950 | v3585)
  t209 = (v5972 - v5942)
  t210 = (v5952 | v3767)
  t211 = concat(0x0, ((v6011 == 1) ? 0x1 : 0x0))
  t212 = (v6019 ^ v6017)
  t213 = (v6021 * v6017)
  t214 = (v6032 >> 0x3c)
  t215 = (v6041 >> 0x20)
  t216 = (v6043 >> (zext<64>(extract<7:0>(v6034)) & 0x3f))
  t217 = (v6050 ^ v6028)
  t218 = (v6226 * v6017)
  t219 = (v6233 ^ v3523)
  t220 = (v6255 - v5942)
  t221 = (v6273 + v6265)
  t222 = zext<?>(v6283)
  t223 = concat(extract<63:8>(v6284), (((v3915 == 1) ? 0x1 : 0x0) & ((v4014 == 1) ? 0x1 : 0x0)))
  t224 = concat(extract<63:8>(v6284), 0x0)
  t225 = (v6335 ^ v6333)
  t226 = (v6337 * v6333)
  t227 = (v6348 >> 0x3c)
  t228 = (v6357 >> 0x20)
  t229 = (v6359 >> (zext<64>(extract<7:0>(v6350)) & 0x3f))
  t230 = (v6366 ^ v6344)
  t231 = (v6373 * v6333)
  t232 = (v6380 ^ v3889)
  t233 = (v6384 - v5942)
  t234 = (v6440 - v6408)
  t235 = (v6475 + v6467)
  t236 = (v6408 + v6057)
  t237 = (v6501 + v6493)
  t238 = (v6585 * v6070)
  t239 = (v6591 - v6593)
  t240 = (v6603 * v6595)
  t241 = (v6593 + v6605)
  t242 = (v6587 - v6609)
  t243 = (v6605 + v6632)
  t244 = (v6595 - v6636)
  t245 = zext<?>(v6678)
  t246 = zext<?>(v6681)
  t247 = zext<?>(v6689)
  t248 = zext<?>(v6698)
  t249 = zext<?>(v6716)
  t250 = (v6725 >> 0x1a)
  t251 = (v6734 >> 0x1a)
  t252 = zext<?>(v6743)
  t253 = (v6751 - v6619)
  t254 = (v6753 - v6632)
  t255 = (v6761 * v5876)
  t256 = (v6644 - v6769)
  t257 = zext<?>(v6833)
  t258 = zext<?>(v6836)
  t259 = zext<?>(v6844)
  t260 = zext<?>(v6852)
  t261 = (v6860 >> 0x1b)
  t262 = (v6869 >> 0x1b)
  t263 = zext<?>(v6878)
  t264 = zext<?>(v6881)
  t265 = zext<?>(v6889)
  t266 = concat(0x0, (((~(v6907) & ~(v6911)) == 1) ? 0x1 : 0x0))
  t267 = concat(0x0, (((~(v6924) & ~(v6928)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v6932)
  t269 = zext<?>(v6943)
  t270 = zext<?>(v6951)
  t271 = zext<?>(v6960)
  t272 = zext<?>(v6971)
  t273 = (v6961 << 0x1b)
  t274 = (v6986 | v6853)
  t275 = (v7000 >> 0x35)
  t276 = (v6701 >> 0x35)
  t277 = zext<?>(v7018)
  t278 = (v7037 >> 0x36)
  t279 = (v7009 >> 0x36)
  t280 = concat(0x0, (((~(v7062) & ~(v7066)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v7087)
  t282 = concat(0x0, ((v7108 == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v7112)
  t284 = zext<?>(v7120)
  t285 = concat(0x0, (((~(v7137) & ~(v7141)) == 1) ? 0x1 : 0x0))
  t286 = zext<?>(v7145)
  t287 = zext<?>(v7154)
  t288 = concat(0x0, ((v7175 == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v7179)
  t290 = zext<?>(v7187)
  t291 = zext<?>(v7195)
  t292 = zext<?>(v7204)
  t293 = zext<?>(v7213)
  t294 = zext<?>(v7222)
  t295 = (v7231 & v6993)
  t296 = (v7223 << 0x36)
  t297 = (v7233 - v7247)
  t298 = (v7249 - v6632)
  t299 = (v7257 + v7240)
  t300 = (v6632 + v7247)
  t301 = (v7265 - v7281)
  t302 = (v7273 + v7281)
  t303 = concat(0x0, ((v7465 == 1) ? 0x1 : 0x0))
  t304 = zext<?>(v7471)
  t305 = (v7557 - v7532)
  t306 = (v7550 * v7559)
  t307 = (v7595 - v7532)
  t308 = (v7597 - v7580)
  t309 = (v7632 * v7628)
  t310 = (v7638 * v7630)
  t311 = (v7644 + v7640)
  t312 = (v7640 - v7656)
  t313 = (v7679 + v7671)
  t314 = (v7681 * v7689)
  t315 = (v7671 - v7691)
  t316 = (v7714 + v7706)
  t317 = (v7628 + v7741)
  t318 = (v7780 + v7772)
  t319 = (v7830 * v7812)
  t320 = (v7630 | v7654)
  t321 = -(v7903)
  t322 = (v7888 * v7905)
  t323 = (v7530 - v7903)
  t324 = (v7903 + v7913)
  t325 = (v7917 - v7913)
  t326 = (v7944 * v7689)
  t327 = (v7913 + v7952)
  t328 = (v7905 - v7967)
  t329 = (v7983 - v7985)
  t330 = (v7995 + v7985)
  t331 = (v8015 - v7999)
  t332 = (v8049 * v8029)
  t333 = (v8125 - v8123)
  t334 = (v8127 - v8116)
  t335 = (v8143 + v8135)
  t336 = (v8145 * v7812)
  t337 = (v8167 + v8153)
  t338 = -(v8194)
  t339 = (v8194 + v8204)
  t340 = (v8196 - v8204)
  t341 = (v8289 | v5744)
  t342 = (v8291 | v5333)
  t343 = (v8298 | v5246)
  t344 = (v8305 | v5876)
  t345 = (v8328 * v8330)
  t346 = (v8319 * v8330)
  t347 = (v8340 * v8336)
  t348 = (v8342 + v8332)
  t349 = (v8354 * v8330)
  t350 = (v8336 * v8326)
  t351 = (v8360 + v8356)
  t352 = (v8450 + v8448)
  t353 = (v8460 - v8448)
  t354 = (v8568 - v8566)
  t355 = (v8578 + v8570)
  t356 = -(v8566)
  t357 = (v8602 - v8600)
  t358 = (v8618 + v8610)
  t359 = (v7999 + v8600)
  t360 = (v8652 + v8644)
  t361 = (v8687 + v6384)
  t362 = (v8724 + v8716)
  t363 = (v7634 + v4934)
  t364 = (v8738 + v7656)
  t365 = (v8746 + v7691)
  t366 = (v8794 + v8786)
  t367 = (v8796 + v6515)
  t368 = (v9026 * v9024)
  t369 = (v9032 >> 0x20)
  t370 = (v9041 >> 0x3c)
  t371 = (v9034 >> (zext<64>(extract<7:0>(v9043)) & 0x3f))
  t372 = (v9022 << 0x2c)
  t373 = (v9057 | v8894)
  t374 = (v9028 ^ v9050)
  t375 = (v9082 * v9024)
  t376 = (v9089 ^ v9020)
  t377 = concat(extract<63:8>(v9043), ((v9124 == 0) ? 0x1 : 0x0))
  t378 = concat(0x0, ((v9136 == 1) ? 0x1 : 0x0))
  t379 = concat(0x0, (((v9136 == 1) ? 0x1 : 0x0) & ((v9124 == 0) ? 0x1 : 0x0)))
  t380 = zext<?>(v9160)
  t381 = zext<?>(v9163)
  t382 = zext<?>(v9170)
  t383 = (v9187 * v9093)
  t384 = (v9193 ^ v9189)
  t385 = (v9116 * v9093)
  t386 = (v9114 ^ v9020)
  t387 = (v9215 ^ v9211)
  t388 = zext<?>(v9229)
  t389 = zext<?>(v9232)
  t390 = (v9209 >> 0x1b)
  t391 = (v9118 * v9093)
  t392 = (v9251 - v9247)
  t393 = extract<63:56>(v2048)
  t394 = extract<55:48>(v2048)
  t395 = extract<47:40>(v2048)
  t396 = extract<39:32>(v2048)
  t397 = extract<31:24>(v2048)
  t398 = extract<23:16>(v2048)
  t399 = extract<15:8>(v2048)
  t400 = extract<63:56>(v2050)
  t401 = extract<55:48>(v2050)
  t402 = extract<47:40>(v2050)
  t403 = extract<39:32>(v2050)
  t404 = extract<31:24>(v2050)
  t405 = extract<23:16>(v2050)
  t406 = extract<15:8>(v2050)
  t407 = extract<63:56>(v2054)
  t408 = extract<55:48>(v2054)
  t409 = extract<47:40>(v2054)
  t410 = extract<39:32>(v2054)
  t411 = extract<31:24>(v2054)
  t412 = extract<23:16>(v2054)
  t413 = extract<15:8>(v2054)
  t414 = extract<63:56>(v2058)
  t415 = extract<55:48>(v2058)
  t416 = extract<47:40>(v2058)
  t417 = extract<39:32>(v2058)
  t418 = extract<31:24>(v2058)
  t419 = extract<23:16>(v2058)
  t420 = extract<15:8>(v2058)
  t421 = extract<63:56>(v2056)
  t422 = extract<55:48>(v2056)
  t423 = extract<47:40>(v2056)
  t424 = extract<39:32>(v2056)
  t425 = extract<31:24>(v2056)
  t426 = extract<23:16>(v2056)
  t427 = extract<15:8>(v2056)
  t428 = extract<63:56>(v2051)
  t429 = extract<55:48>(v2051)
  t430 = extract<47:40>(v2051)
  t431 = extract<39:32>(v2051)
  t432 = extract<31:24>(v2051)
  t433 = extract<23:16>(v2051)
  t434 = extract<15:8>(v2051)
  t435 = extract<63:56>(v2053)
  t436 = extract<55:48>(v2053)
  t437 = extract<47:40>(v2053)
  t438 = extract<39:32>(v2053)
  t439 = extract<31:24>(v2053)
  t440 = extract<23:16>(v2053)
  t441 = extract<15:8>(v2053)
  t442 = extract<63:56>(v2055)
  t443 = extract<55:48>(v2055)
  t444 = extract<47:40>(v2055)
  t445 = extract<39:32>(v2055)
  t446 = extract<31:24>(v2055)
  t447 = extract<23:16>(v2055)
  t448 = extract<15:8>(v2055)
  t449 = extract<63:56>(v2057)
  t450 = extract<55:48>(v2057)
  t451 = extract<47:40>(v2057)
  t452 = extract<39:32>(v2057)
  t453 = extract<31:24>(v2057)
  t454 = extract<23:16>(v2057)
  t455 = extract<15:8>(v2057)
  t456 = extract<63:56>(v2403)
  t457 = extract<55:48>(v2403)
  t458 = extract<47:40>(v2403)
  t459 = extract<39:32>(v2403)
  t460 = extract<31:24>(v2403)
  t461 = extract<23:16>(v2403)
  t462 = extract<15:8>(v2403)
  t463 = extract<63:56>(v2059)
  t464 = extract<55:48>(v2059)
  t465 = extract<47:40>(v2059)
  t466 = extract<39:32>(v2059)
  t467 = extract<31:24>(v2059)
  t468 = extract<23:16>(v2059)
  t469 = extract<15:8>(v2059)
  t470 = extract<63:56>(v2049)
  t471 = extract<55:48>(v2049)
  t472 = extract<47:40>(v2049)
  t473 = extract<39:32>(v2049)
  t474 = extract<31:24>(v2049)
  t475 = extract<23:16>(v2049)
  t476 = extract<15:8>(v2049)
  t477 = extract<63:56>(v3448)
  t478 = extract<55:48>(v3448)
  t479 = extract<47:40>(v3448)
  t480 = extract<39:32>(v3448)
  t481 = extract<31:24>(v3448)
  t482 = extract<23:16>(v3448)
  t483 = extract<15:8>(v3448)
  t484 = (extract<31:0>(v3448) * 0xd44ba49d)
  t485 = extract<7:0>(v3461)
  t486 = zext<?>(v3466)
  t487 = extract<63:56>(v3585)
  t488 = extract<55:48>(v3585)
  t489 = extract<47:40>(v3585)
  t490 = extract<39:32>(v3585)
  t491 = extract<31:24>(v3585)
  t492 = extract<23:16>(v3585)
  t493 = extract<15:8>(v3585)
  t494 = extract<63:56>(v3474)
  t495 = extract<55:48>(v3474)
  t496 = extract<47:40>(v3474)
  t497 = extract<39:32>(v3474)
  t498 = extract<31:24>(v3467)
  t499 = extract<23:16>(v3467)
  t500 = extract<15:8>(v3467)
  t501 = extract<63:56>(v3523)
  t502 = extract<55:48>(v3523)
  t503 = extract<47:40>(v3523)
  t504 = extract<39:32>(v3523)
  t505 = extract<31:24>(v3523)
  t506 = extract<23:16>(v3523)
  t507 = extract<15:8>(v3523)
  t508 = extract<63:56>(v3729)
  t509 = extract<55:48>(v3729)
  t510 = extract<47:40>(v3729)
  t511 = extract<39:32>(v3729)
  t512 = extract<31:24>(v3729)
  t513 = extract<23:16>(v3729)
  t514 = extract<15:8>(v3729)
  t515 = extract<63:56>(v3767)
  t516 = extract<55:48>(v3767)
  t517 = extract<47:40>(v3767)
  t518 = extract<39:32>(v3767)
  t519 = extract<31:24>(v3767)
  t520 = extract<23:16>(v3767)
  t521 = extract<15:8>(v3767)
  t522 = (v3893 - v3900)
  t523 = extract<31:0>(v3917)
  t524 = extract<63:56>(v3840)
  t525 = extract<55:48>(v3840)
  t526 = extract<47:40>(v3840)
  t527 = extract<39:32>(v3840)
  t528 = extract<31:24>(v3840)
  t529 = extract<23:16>(v3840)
  t530 = extract<15:8>(v3840)
  t531 = extract<63:56>(v3889)
  t532 = extract<55:48>(v3889)
  t533 = extract<47:40>(v3889)
  t534 = extract<39:32>(v3889)
  t535 = extract<31:24>(v3889)
  t536 = extract<23:16>(v3889)
  t537 = extract<15:8>(v3889)
  t538 = (v3988 - v4006)
  t539 = (v4073 - v4080)
  t540 = extract<31:0>(v4016)
  t541 = (((v4163 == 0) ? 0x1 : 0x0) | 0x1)
  t542 = zext<?>(v4181)
  t543 = extract<63:56>(v4270)
  t544 = extract<55:48>(v4270)
  t545 = extract<47:40>(v4270)
  t546 = extract<39:32>(v4270)
  t547 = extract<31:24>(v4270)
  t548 = extract<23:16>(v4270)
  t549 = extract<15:8>(v4270)
  t550 = extract<63:56>(v4291)
  t551 = extract<55:48>(v4291)
  t552 = extract<47:40>(v4291)
  t553 = extract<39:32>(v4291)
  t554 = extract<31:24>(v4291)
  t555 = extract<23:16>(v4291)
  t556 = extract<15:8>(v4291)
  t557 = extract<63:56>(v4312)
  t558 = extract<55:48>(v4312)
  t559 = extract<47:40>(v4312)
  t560 = extract<39:32>(v4312)
  t561 = extract<31:24>(v4312)
  t562 = extract<23:16>(v4312)
  t563 = extract<15:8>(v4312)
  t564 = extract<63:56>(v4333)
  t565 = extract<55:48>(v4333)
  t566 = extract<47:40>(v4333)
  t567 = extract<39:32>(v4333)
  t568 = extract<31:24>(v4333)
  t569 = extract<23:16>(v4333)
  t570 = extract<15:8>(v4333)
  t571 = extract<63:56>(v4354)
  t572 = extract<55:48>(v4354)
  t573 = extract<47:40>(v4354)
  t574 = extract<39:32>(v4354)
  t575 = extract<31:24>(v4354)
  t576 = extract<23:16>(v4354)
  t577 = extract<15:8>(v4354)
  t578 = extract<63:56>(v4377)
  t579 = extract<55:48>(v4377)
  t580 = extract<47:40>(v4377)
  t581 = extract<39:32>(v4377)
  t582 = extract<31:24>(v4377)
  t583 = extract<23:16>(v4377)
  t584 = extract<15:8>(v4377)
  t585 = (v4845 - v4726)
  t586 = (extract<31:0>(v4854) + zext<?>(v4863))
  t587 = extract<63:56>(v4908)
  t588 = extract<55:48>(v4908)
  t589 = extract<47:40>(v4908)
  t590 = extract<39:32>(v4908)
  t591 = extract<31:24>(v4908)
  t592 = extract<23:16>(v4908)
  t593 = extract<15:8>(v4908)
  t594 = extract<63:56>(v5061)
  t595 = extract<55:48>(v5061)
  t596 = extract<47:40>(v5061)
  t597 = extract<39:32>(v5061)
  t598 = extract<31:24>(v5061)
  t599 = extract<23:16>(v5061)
  t600 = extract<15:8>(v5061)
  t601 = extract<63:56>(v5195)
  t602 = extract<55:48>(v5195)
  t603 = extract<47:40>(v5195)
  t604 = extract<39:32>(v5195)
  t605 = extract<31:24>(v5195)
  t606 = extract<23:16>(v5195)
  t607 = extract<15:8>(v5195)
  t608 = (v5413 - v5420)
  t609 = (extract<31:0>(v5452) & extract<31:0>(v5360))
  t610 = extract<63:56>(v5455)
  t611 = extract<55:48>(v5455)
  t612 = extract<47:40>(v5455)
  t613 = extract<39:32>(v5455)
  t614 = extract<31:24>(v5454)
  t615 = extract<23:16>(v5454)
  t616 = extract<15:8>(v5454)
  t617 = extract<63:56>(v5660)
  t618 = extract<55:48>(v5660)
  t619 = extract<47:40>(v5660)
  t620 = extract<39:32>(v5660)
  t621 = extract<31:24>(v5660)
  t622 = extract<23:16>(v5660)
  t623 = extract<15:8>(v5660)
  t624 = (0x1 & extract<31:0>(v5819))
  t625 = extract<63:56>(v5876)
  t626 = extract<55:48>(v5876)
  t627 = extract<47:40>(v5876)
  t628 = extract<39:32>(v5876)
  t629 = extract<31:24>(v5875)
  t630 = extract<23:16>(v5875)
  t631 = extract<15:8>(v5875)
  t632 = extract<63:56>(v6085)
  t633 = extract<55:48>(v6085)
  t634 = extract<47:40>(v6085)
  t635 = extract<39:32>(v6085)
  t636 = extract<31:24>(v6085)
  t637 = extract<23:16>(v6085)
  t638 = extract<15:8>(v6085)
  t639 = extract<63:56>(v6111)
  t640 = extract<55:48>(v6111)
  t641 = extract<47:40>(v6111)
  t642 = extract<39:32>(v6111)
  t643 = extract<31:24>(v6111)
  t644 = extract<23:16>(v6111)
  t645 = extract<15:8>(v6111)
  t646 = extract<63:56>(v6124)
  t647 = extract<55:48>(v6124)
  t648 = extract<47:40>(v6124)
  t649 = extract<39:32>(v6124)
  t650 = extract<31:24>(v6124)
  t651 = extract<23:16>(v6124)
  t652 = extract<15:8>(v6124)
  t653 = extract<63:56>(v6137)
  t654 = extract<55:48>(v6137)
  t655 = extract<47:40>(v6137)
  t656 = extract<39:32>(v6137)
  t657 = extract<31:24>(v6137)
  t658 = extract<23:16>(v6137)
  t659 = extract<15:8>(v6137)
  t660 = extract<63:56>(v6163)
  t661 = extract<55:48>(v6163)
  t662 = extract<47:40>(v6163)
  t663 = extract<39:32>(v6163)
  t664 = extract<31:24>(v6163)
  t665 = extract<23:16>(v6163)
  t666 = extract<15:8>(v6163)
  t667 = extract<63:56>(v6237)
  t668 = extract<55:48>(v6237)
  t669 = extract<47:40>(v6237)
  t670 = extract<39:32>(v6237)
  t671 = extract<31:24>(v6237)
  t672 = extract<23:16>(v6237)
  t673 = extract<15:8>(v6237)
  t674 = extract<63:56>(v6384)
  t675 = extract<55:48>(v6384)
  t676 = extract<47:40>(v6384)
  t677 = extract<39:32>(v6384)
  t678 = extract<31:24>(v6384)
  t679 = extract<23:16>(v6384)
  t680 = extract<15:8>(v6384)
  t681 = extract<63:56>(v6515)
  t682 = extract<55:48>(v6515)
  t683 = extract<47:40>(v6515)
  t684 = extract<39:32>(v6515)
  t685 = extract<31:24>(v6515)
  t686 = extract<23:16>(v6515)
  t687 = extract<15:8>(v6515)
  t688 = extract<63:56>(v6609)
  t689 = extract<55:48>(v6609)
  t690 = extract<47:40>(v6609)
  t691 = extract<39:32>(v6609)
  t692 = extract<31:24>(v6609)
  t693 = extract<23:16>(v6609)
  t694 = extract<15:8>(v6609)
  t695 = extract<31:0>(v6676)
  t696 = (v6678 & extract<31:0>(v6593))
  t697 = (v6681 + v6681)
  t698 = extract<31:0>((v6676 + v6593))
  t699 = (v6698 - v6689)
  t700 = (extract<31:0>(v6736) & extract<31:0>(v6727))
  t701 = extract<63:56>(v6769)
  t702 = extract<55:48>(v6769)
  t703 = extract<47:40>(v6769)
  t704 = extract<39:32>(v6769)
  t705 = extract<31:24>(v6769)
  t706 = extract<23:16>(v6769)
  t707 = extract<15:8>(v6769)
  t708 = extract<31:0>(v6831)
  t709 = (v6833 & 0x7ffffff)
  t710 = (v6698 & 0x7ffffff)
  t711 = (v6716 & 0x7ffffff)
  t712 = extract<31:0>(v6871)
  t713 = (v6878 & 0x7ffffff)
  t714 = (extract<31:0>(v6871) + extract<31:0>(v6862))
  t715 = (v6836 - v6844)
  t716 = (v6852 - v6844)
  t717 = (v6889 + extract<31:0>(v6913))
  t718 = (v6932 & 0x7ffffff)
  t719 = (v6932 - v6743)
  t720 = (v6951 - extract<31:0>(v6930))
  t721 = (v6960 & 0x7ffffff)
  t722 = extract<31:24>(v6971)
  t723 = extract<23:16>(v6971)
  t724 = extract<15:8>(v6971)
  t725 = extract<7:0>(v6971)
  t726 = (extract<31:0>(v7011) & extract<31:0>(v7002))
  t727 = extract<63:56>(v7019)
  t728 = extract<55:48>(v7019)
  t729 = extract<47:40>(v7019)
  t730 = extract<39:32>(v7019)
  t731 = extract<31:24>(v7018)
  t732 = extract<23:16>(v7018)
  t733 = extract<15:8>(v7018)
  t734 = (v6881 - v6943)
  t735 = extract<63:56>(v7074)
  t736 = extract<55:48>(v7074)
  t737 = extract<47:40>(v7074)
  t738 = extract<39:32>(v7074)
  t739 = extract<31:24>(v7074)
  t740 = extract<23:16>(v7074)
  t741 = extract<15:8>(v7074)
  t742 = (extract<31:0>(v6862) + extract<31:0>(v6913))
  t743 = (v7087 & 0x7ffffff)
  t744 = (extract<31:0>(v7110) & extract<31:0>(v6913))
  t745 = (v7112 | extract<31:0>(v7068))
  t746 = (v6971 - v6943)
  t747 = (v6743 + extract<31:0>(v6930))
  t748 = -(v7145)
  t749 = (v7154 & 0x7ffffff)
  t750 = (extract<31:0>(v7177) & extract<31:0>(v6930))
  t751 = (v7179 | extract<31:0>(v7143))
  t752 = (v7187 + v7018)
  t753 = (extract<31:0>(v7046) + extract<31:0>(v7039))
  t754 = (v7204 + v7120)
  t755 = (v7213 - v7195)
  t756 = extract<63:56>(v7361)
  t757 = extract<55:48>(v7361)
  t758 = extract<47:40>(v7361)
  t759 = extract<39:32>(v7361)
  t760 = extract<31:24>(v7361)
  t761 = extract<23:16>(v7361)
  t762 = extract<15:8>(v7361)
  t763 = extract<63:56>(v7353)
  t764 = extract<55:48>(v7353)
  t765 = extract<47:40>(v7353)
  t766 = extract<39:32>(v7353)
  t767 = extract<31:24>(v7353)
  t768 = extract<23:16>(v7353)
  t769 = extract<15:8>(v7353)
  t770 = (extract<31:0>(v7469) & extract<31:0>(v7467))
  t771 = extract<63:56>(v7559)
  t772 = extract<55:48>(v7559)
  t773 = extract<47:40>(v7559)
  t774 = extract<39:32>(v7559)
  t775 = extract<31:24>(v7559)
  t776 = extract<23:16>(v7559)
  t777 = extract<15:8>(v7559)
  t778 = extract<63:56>(v7580)
  t779 = extract<55:48>(v7580)
  t780 = extract<47:40>(v7580)
  t781 = extract<39:32>(v7580)
  t782 = extract<31:24>(v7580)
  t783 = extract<23:16>(v7580)
  t784 = extract<15:8>(v7580)
  t785 = extract<63:56>(v7656)
  t786 = extract<55:48>(v7656)
  t787 = extract<47:40>(v7656)
  t788 = extract<39:32>(v7656)
  t789 = extract<31:24>(v7656)
  t790 = extract<23:16>(v7656)
  t791 = extract<15:8>(v7656)
  t792 = extract<63:56>(v7691)
  t793 = extract<55:48>(v7691)
  t794 = extract<47:40>(v7691)
  t795 = extract<39:32>(v7691)
  t796 = extract<31:24>(v7691)
  t797 = extract<23:16>(v7691)
  t798 = extract<15:8>(v7691)
  t799 = extract<63:56>(v7812)
  t800 = extract<55:48>(v7812)
  t801 = extract<47:40>(v7812)
  t802 = extract<39:32>(v7812)
  t803 = extract<31:24>(v7471)
  t804 = extract<23:16>(v7471)
  t805 = extract<15:8>(v7471)
  t806 = extract<63:56>(v7836)
  t807 = extract<55:48>(v7836)
  t808 = extract<47:40>(v7836)
  t809 = extract<39:32>(v7836)
  t810 = extract<31:24>(v7836)
  t811 = extract<23:16>(v7836)
  t812 = extract<15:8>(v7836)
  t813 = extract<63:56>(v7925)
  t814 = extract<55:48>(v7925)
  t815 = extract<47:40>(v7925)
  t816 = extract<39:32>(v7925)
  t817 = extract<31:24>(v7925)
  t818 = extract<23:16>(v7925)
  t819 = extract<15:8>(v7925)
  t820 = extract<63:56>(v7952)
  t821 = extract<55:48>(v7952)
  t822 = extract<47:40>(v7952)
  t823 = extract<39:32>(v7952)
  t824 = extract<31:24>(v7952)
  t825 = extract<23:16>(v7952)
  t826 = extract<15:8>(v7952)
  t827 = extract<63:56>(v8095)
  t828 = extract<55:48>(v8095)
  t829 = extract<47:40>(v8095)
  t830 = extract<39:32>(v8095)
  t831 = extract<31:24>(v8095)
  t832 = extract<23:16>(v8095)
  t833 = extract<15:8>(v8095)
  t834 = extract<63:56>(v8175)
  t835 = extract<55:48>(v8175)
  t836 = extract<47:40>(v8175)
  t837 = extract<39:32>(v8175)
  t838 = extract<31:24>(v8175)
  t839 = extract<23:16>(v8175)
  t840 = extract<15:8>(v8175)
  t841 = extract<63:56>(v8270)
  t842 = extract<55:48>(v8270)
  t843 = extract<47:40>(v8270)
  t844 = extract<39:32>(v8270)
  t845 = extract<31:24>(v8270)
  t846 = extract<23:16>(v8270)
  t847 = extract<15:8>(v8270)
  t848 = extract<63:56>(v8376)
  t849 = extract<55:48>(v8376)
  t850 = extract<47:40>(v8376)
  t851 = extract<39:32>(v8376)
  t852 = extract<31:24>(v8376)
  t853 = extract<23:16>(v8376)
  t854 = extract<15:8>(v8376)
  t855 = extract<63:56>(v8494)
  t856 = extract<55:48>(v8494)
  t857 = extract<47:40>(v8494)
  t858 = extract<39:32>(v8494)
  t859 = extract<31:24>(v8494)
  t860 = extract<23:16>(v8494)
  t861 = extract<15:8>(v8494)
  t862 = extract<63:56>(v8666)
  t863 = extract<55:48>(v8666)
  t864 = extract<47:40>(v8666)
  t865 = extract<39:32>(v8666)
  t866 = extract<31:24>(v8666)
  t867 = extract<23:16>(v8666)
  t868 = extract<15:8>(v8666)
  t869 = extract<63:56>(v8695)
  t870 = extract<55:48>(v8695)
  t871 = extract<47:40>(v8695)
  t872 = extract<39:32>(v8695)
  t873 = extract<31:24>(v8695)
  t874 = extract<23:16>(v8695)
  t875 = extract<15:8>(v8695)
  t876 = extract<63:56>(v8874)
  t877 = extract<55:48>(v8874)
  t878 = extract<47:40>(v8874)
  t879 = extract<39:32>(v8874)
  t880 = extract<31:24>(v8874)
  t881 = extract<23:16>(v8874)
  t882 = extract<15:8>(v8874)
  t883 = extract<63:56>(v8850)
  t884 = extract<55:48>(v8850)
  t885 = extract<47:40>(v8850)
  t886 = extract<39:32>(v8850)
  t887 = extract<31:24>(v8850)
  t888 = extract<23:16>(v8850)
  t889 = extract<15:8>(v8850)
  t890 = extract<63:56>(v8872)
  t891 = extract<55:48>(v8872)
  t892 = extract<47:40>(v8872)
  t893 = extract<39:32>(v8872)
  t894 = extract<31:24>(v8872)
  t895 = extract<23:16>(v8872)
  t896 = extract<15:8>(v8872)
  t897 = extract<63:56>(v8858)
  t898 = extract<55:48>(v8858)
  t899 = extract<47:40>(v8858)
  t900 = extract<39:32>(v8858)
  t901 = extract<31:24>(v8858)
  t902 = extract<23:16>(v8858)
  t903 = extract<15:8>(v8858)
  t904 = extract<63:56>(v8890)
  t905 = extract<55:48>(v8890)
  t906 = extract<47:40>(v8890)
  t907 = extract<39:32>(v8890)
  t908 = extract<31:24>(v8890)
  t909 = extract<23:16>(v8890)
  t910 = extract<15:8>(v8890)
  t911 = extract<63:56>(v8880)
  t912 = extract<55:48>(v8880)
  t913 = extract<47:40>(v8880)
  t914 = extract<39:32>(v8880)
  t915 = extract<31:24>(v8880)
  t916 = extract<23:16>(v8880)
  t917 = extract<15:8>(v8880)
  t918 = extract<63:56>(v8888)
  t919 = extract<55:48>(v8888)
  t920 = extract<47:40>(v8888)
  t921 = extract<39:32>(v8888)
  t922 = extract<31:24>(v8888)
  t923 = extract<23:16>(v8888)
  t924 = extract<15:8>(v8888)
  t925 = ((((v9136 == 1) ? 0x1 : 0x0) & ((v9124 == 0) ? 0x1 : 0x0)) - 0x1)
  t926 = extract<31:0>(v9093)
  t927 = (v9160 * 0x93a30cbb)
  t928 = (0x47de992b ^ v9163)
  t929 = extract<31:0>(v9209)
  t930 = (v9229 & 0x7ffffff)
  t931 = extract<7:0>(v9240)
  t932 = (0x2 * extract<7:0>(v9240))
  t933 = (0x3 * extract<7:0>(v9240))
  t934 = (0x4 * extract<7:0>(v9240))
  t935 = (0x5 * extract<7:0>(v9240))
  t936 = (0x6 * extract<7:0>(v9240))
  t937 = (0x7 * extract<7:0>(v9240))
  t938 = (0x8 * extract<7:0>(v9240))
  t939 = (0x9 * extract<7:0>(v9240))
  t940 = (0xa * extract<7:0>(v9240))
  t941 = (0xb * extract<7:0>(v9240))
  t942 = (0xc * extract<7:0>(v9240))
  t943 = (0xd * extract<7:0>(v9240))
  t944 = (0xe * extract<7:0>(v9240))
  t945 = (0xf * extract<7:0>(v9240))
  t946 = (0x10 * extract<7:0>(v9240))
  t947 = (0x11 * extract<7:0>(v9240))
  t948 = (0x12 * extract<7:0>(v9240))
  t949 = (0x13 * extract<7:0>(v9240))
  t950 = (0x14 * extract<7:0>(v9240))
  t951 = (0x15 * extract<7:0>(v9240))
  t952 = (0x16 * extract<7:0>(v9240))
  t953 = (0x17 * extract<7:0>(v9240))
  t954 = (0x18 * extract<7:0>(v9240))
  t955 = (0x19 * extract<7:0>(v9240))
  t956 = (0x1a * extract<7:0>(v9240))
  t957 = (0x1b * extract<7:0>(v9240))
  t958 = (0x1c * extract<7:0>(v9240))
  t959 = (0x1d * extract<7:0>(v9240))
  t960 = (0x1e * extract<7:0>(v9240))
  t961 = (0x1f * extract<7:0>(v9240))
  t962 = (0x20 * extract<7:0>(v9240))
  t963 = (0x21 * extract<7:0>(v9240))
  t964 = (0x22 * extract<7:0>(v9240))
  t965 = (0x23 * extract<7:0>(v9240))
  t966 = (0x24 * extract<7:0>(v9240))
  t967 = (0x25 * extract<7:0>(v9240))
  t968 = (0x26 * extract<7:0>(v9240))
  t969 = (0x27 * extract<7:0>(v9240))
  t970 = (0x28 * extract<7:0>(v9240))
  t971 = (0x29 * extract<7:0>(v9240))
  t972 = (0x2a * extract<7:0>(v9240))
  t973 = (0x2b * extract<7:0>(v9240))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427b464c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14101e660: mov rbp, rsp
    rbp = v2770;

    // 0x14101e66a: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14101e679: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14101e693: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14101e6c2: mov rdi, rcx
    rdi = v2860;

    // 0x14101e6c5: mov r10, rcx
    r10 = v2860;

    // 0x14101e6c8: xor rdi, rdx
    rdi = v2862;

    // 0x14101e6cf: mov rcx, rdi
    rcx = v2875;

    // 0x14101e6d6: mov r8, rdi
    r8 = v2875;

    // 0x14101e6f4: mov rdx, r10
    rdx = v2866;

    // 0x14101e6f7: mov r11, r10
    r11 = v2866;

    // 0x14101e6fa: xor rdx, rax
    rdx = v2923;

    // 0x14101e701: mov rcx, rdx
    rcx = v2936;

    // 0x14101e708: mov rdi, rdx
    rdi = v2936;

    // 0x14101e71c: mov r10, r8
    r10 = v2919;

    // 0x14101e747: mov rdi, r11
    rdi = v2927;

    // 0x14101e74e: xor rdi, rdx
    rdi = v3024;

    // 0x14101e755: mov rcx, rdi
    rcx = v3046;

    // 0x14101e75c: mov r8, rdi
    r8 = v3046;

    // 0x14101e7a6: mov rdx, r11
    rdx = v2927;

    // 0x14101e7a9: xor rdx, rax
    rdx = v3154;

    // 0x14101e7b0: mov rcx, rdx
    rcx = v3165;

    // 0x14101e7b7: mov rdi, rdx
    rdi = v3165;

    // 0x14101e7fa: imul r14, rcx
    r14 = v2904;

    // 0x14101e861: or rcx, rdx
    rcx = v3319;

    // 0x14101e889: mov r14, r9
    r14 = v2839;

    // 0x14101e890: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14101e89f: imul ecx, eax, 0xd44ba49d
    rcx = t1;

    // 0x14101e8a5: movzx ecx, cl
    rcx = t2;

    // 0x14101e8b2: mov rdi, rcx
    rdi = v3468;

    // 0x14101e8b5: mov r10, rcx
    r10 = v3468;

    // 0x14101e8b8: xor rdi, rdx
    rdi = t3;

    // 0x14101e8bb: imul rdi, rdx
    rdi = t4;

    // 0x14101e8bf: mov rcx, rdi
    rcx = v3483;

    // 0x14101e8c2: shr rcx, 0x3c
    rcx = t5;

    // 0x14101e8c6: mov r8, rdi
    r8 = v3483;

    // 0x14101e8c9: shr r8, 0x20
    r8 = t6;

    // 0x14101e8cd: shr r8, cl
    r8 = t7;

    // 0x14101e8d0: xor r8, rdi
    r8 = t8;

    // 0x14101e8d3: imul r8, rdx
    r8 = t9;

    // 0x14101e8d7: mov r9, r8
    r9 = v3519;

    // 0x14101e8e4: mov rdi, r10
    rdi = v3474;

    // 0x14101e8e7: xor rdi, rdx
    rdi = t10;

    // 0x14101e8ea: imul rdi, rdx
    rdi = t11;

    // 0x14101e8ee: mov rcx, rdi
    rcx = v3536;

    // 0x14101e8f1: shr rcx, 0x3c
    rcx = t12;

    // 0x14101e8f5: mov r8, rdi
    r8 = v3536;

    // 0x14101e8f8: shr r8, 0x20
    r8 = t13;

    // 0x14101e8fc: shr r8, cl
    r8 = t14;

    // 0x14101e8ff: xor r8, rdi
    r8 = t15;

    // 0x14101e902: imul r8, rdx
    r8 = t16;

    // 0x14101e906: xor r8, r9
    r8 = t17;

    // 0x14101e913: xor r13, r8
    r13 = t18;

    // 0x14101e927: mov r8, r10
    r8 = v3474;

    // 0x14101e92a: mov rbx, r10
    rbx = v3474;

    // 0x14101e934: xor r8, rdi
    r8 = t19;

    // 0x14101e937: imul r8, rdi
    r8 = t20;

    // 0x14101e93b: mov rcx, r8
    rcx = v3627;

    // 0x14101e93e: shr rcx, 0x3c
    rcx = t21;

    // 0x14101e942: mov rdx, r8
    rdx = v3627;

    // 0x14101e945: shr rdx, 0x20
    rdx = t22;

    // 0x14101e949: shr rdx, cl
    rdx = t23;

    // 0x14101e94c: xor rdx, r8
    rdx = t24;

    // 0x14101e94f: imul rdx, rdi
    rdx = t25;

    // 0x14101e953: xor rdx, r9
    rdx = t26;

    // 0x14101e956: mov r10, r9
    r10 = v3523;

    // 0x14101e96a: mov r8, rbx
    r8 = v3607;

    // 0x14101e96d: xor r8, rdi
    r8 = t27;

    // 0x14101e970: imul r8, rdi
    r8 = t28;

    // 0x14101e974: mov rcx, r8
    rcx = v3698;

    // 0x14101e977: shr rcx, 0x3c
    rcx = t29;

    // 0x14101e97b: mov r9, r8
    r9 = v3698;

    // 0x14101e97e: shr r9, 0x20
    r9 = t30;

    // 0x14101e982: shr r9, cl
    r9 = t31;

    // 0x14101e98f: xor rsi, rdx
    rsi = t32;

    // 0x14101e999: xor r9, r8
    r9 = t33;

    // 0x14101e99c: imul r9, rdi
    r9 = t34;

    // 0x14101e9a0: xor r9, r10
    r9 = t35;

    // 0x14101e9ad: xor rax, r9
    rax = t36;

    // 0x14101e9b7: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14101e9c9: mov rdi, rcx
    rdi = v3785;

    // 0x14101e9cc: mov rbx, rcx
    rbx = v3785;

    // 0x14101e9cf: xor rdi, r8
    rdi = t37;

    // 0x14101e9d2: imul rdi, r8
    rdi = t38;

    // 0x14101e9d6: mov rcx, rdi
    rcx = v3800;

    // 0x14101e9d9: shr rcx, 0x3c
    rcx = t39;

    // 0x14101e9dd: mov rdx, rdi
    rdx = v3800;

    // 0x14101e9e0: shr rdx, 0x20
    rdx = t40;

    // 0x14101e9e4: shr rdx, cl
    rdx = t41;

    // 0x14101e9e7: xor rdx, rdi
    rdx = t42;

    // 0x14101e9f4: mov r10, rbx
    r10 = v3791;

    // 0x14101e9f7: mov r15, rbx
    r15 = v3791;

    // 0x14101e9fa: xor r10, r9
    r10 = t43;

    // 0x14101e9fd: imul r10, r9
    r10 = t44;

    // 0x14101ea01: mov rcx, r10
    rcx = v3849;

    // 0x14101ea04: shr rcx, 0x3c
    rcx = t45;

    // 0x14101ea08: mov rdi, r10
    rdi = v3849;

    // 0x14101ea0b: shr rdi, 0x20
    rdi = t46;

    // 0x14101ea0f: shr rdi, cl
    rdi = t47;

    // 0x14101ea12: imul rdx, r8
    rdx = t48;

    // 0x14101ea16: xor rdi, r10
    rdi = t49;

    // 0x14101ea19: imul rdi, r9
    rdi = t50;

    // 0x14101ea1d: xor rdx, rdi
    rdx = t51;

    // 0x14101ea2f: sete bl
    rbx = t52;

    // 0x14101ea3f: mov r8, r15
    r8 = v3840;

    // 0x14101ea46: xor r8, rdx
    r8 = t53;

    // 0x14101ea49: imul r8, rdx
    r8 = t54;

    // 0x14101ea4d: mov rcx, r8
    rcx = v3948;

    // 0x14101ea50: shr rcx, 0x3c
    rcx = t55;

    // 0x14101ea54: mov r9, r8
    r9 = v3948;

    // 0x14101ea57: shr r9, 0x20
    r9 = t56;

    // 0x14101ea5b: shr r9, cl
    r9 = t57;

    // 0x14101ea5e: xor r9, r8
    r9 = t58;

    // 0x14101ea61: imul r9, rdx
    r9 = t59;

    // 0x14101ea65: xor r9, rdi
    r9 = t60;

    // 0x14101ea79: sete r10b
    r10 = t61;

    // 0x14101ea8b: mov r8, r15
    r8 = v3840;

    // 0x14101ea8e: xor r8, rdx
    r8 = t62;

    // 0x14101ea91: imul r8, rdx
    r8 = t63;

    // 0x14101ea95: mov rcx, r8
    rcx = v4033;

    // 0x14101ea98: shr rcx, 0x3c
    rcx = t64;

    // 0x14101ea9c: mov r9, r8
    r9 = v4033;

    // 0x14101ea9f: shr r9, 0x20
    r9 = t65;

    // 0x14101eaa3: shr r9, cl
    r9 = t66;

    // 0x14101eaa6: xor r9, r8
    r9 = t67;

    // 0x14101eaa9: imul r9, rdx
    r9 = t68;

    // 0x14101eaad: xor r9, rdi
    r9 = t69;

    // 0x14101eac2: sete dil
    rdi = t70;

    // 0x14101ead4: mov ecx, r10d
    rcx = t71;

    // 0x14101ead7: and cl, dil
    rcx = t72;

    // 0x14101eada: and cl, r11b
    rcx = t73;

    // 0x14101eae2: or rsi, rax
    rsi = t74;

    // 0x14101eae5: or rsi, r13
    rsi = t75;

    // 0x14101eae8: setne bl
    rbx = t76;

    // 0x14101eaeb: or rcx, rdx
    rcx = v4118;

    // 0x14101eaee: or bl, byte ptr [rbp - 0xf0]
    rbx = t77;

    // 0x14101eaf4: movzx eax, bl
    rax = t78;

    // 0x14101eaf7: or rcx, rax
    rcx = v4183;

    // 0x14101eb04: imul r8, rcx
    r8 = t79;

    // 0x14101eb12: mov rax, rcx
    rax = v4185;

    // 0x14101eb15: mul rdx
    rax = t80;
    rdx = t81;

    // 0x14101eb18: mov r10, rax
    r10 = v4202;

    // 0x14101eb1b: mov r9, rdx
    r9 = v4203;

    // 0x14101eb1e: or r9, r8
    r9 = t82;

    // 0x14101eb2b: mov rax, rcx
    rax = v4185;

    // 0x14101eb2e: mul rdx
    rax = t83;
    rdx = t84;

    // 0x14101eb31: mov r11, rax
    r11 = v4222;

    // 0x14101eb34: mov r8, rdx
    r8 = v4223;

    // 0x14101eb41: imul rax, rcx
    rax = t85;

    // 0x14101eb45: or r8, rax
    r8 = t86;

    // 0x14101eb52: imul rbx, rcx
    rbx = t87;

    // 0x14101eb60: mov rax, rcx
    rax = v4185;

    // 0x14101eb63: mul rdx
    rax = t88;
    rdx = t89;

    // 0x14101eb66: mov r15, rax
    r15 = v4254;

    // 0x14101eb69: or rdx, rbx
    rdx = t90;

    // 0x14101eb76: add r15, rcx
    r15 = t91;

    // 0x14101eb8a: adc rax, rdx
    rax = t92;

    // 0x14101eb9e: add rdi, r11
    rdi = t93;

    // 0x14101ebb2: adc rax, r8
    rax = t94;

    // 0x14101ebc6: add rax, r10
    rax = t95;

    // 0x14101ebc9: mov r10, rax
    r10 = v4354;

    // 0x14101ebdd: adc rax, r9
    rax = t96;

    // 0x14101ec05: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4415;

    // 0x14101ec11: mov rax, qword ptr [rbp - 0xd8]
    rax = v3273;

    // 0x14101ec36: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2792;

    // 0x14101ec53: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3349;

    // 0x14101ec57: imul r8, rbx
    r8 = v4487;

    // 0x14101ec79: sub rcx, rax
    rcx = v4548;

    // 0x14101ec8c: add r8, rax
    r8 = v4574;

    // 0x14101ec8f: mov r11, qword ptr [rbp - 0x20]
    r11 = v3446;

    // 0x14101ec97: add r8, rdx
    r8 = v4582;

    // 0x14101ecab: mov r8, qword ptr [rbp - 0x50]
    r8 = v2805;

    // 0x14101ecaf: mov rdx, r8
    rdx = v4617;

    // 0x14101ecb5: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14101ecbd: and rax, rsi
    rax = t97;

    // 0x14101ecc0: mov rcx, r8
    rcx = v4617;

    // 0x14101eccb: shr rsi, 0x29
    rsi = t98;

    // 0x14101ecd3: add rcx, rsi
    rcx = v4657;

    // 0x14101ed16: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3448;

    // 0x14101ed1d: mov r8, r15
    r8 = v4722;

    // 0x14101ed20: and r8, rsi
    r8 = t99;

    // 0x14101ed26: mov r9, rcx
    r9 = v4661;

    // 0x14101ed31: add rcx, rax
    rcx = v4733;

    // 0x14101ed37: mov r10, rcx
    r10 = v4754;

    // 0x14101ed3d: add r10, r10
    r10 = v4772;

    // 0x14101ed40: lea rax, [rcx + r15]
    rax = v4722;

    // 0x14101ed44: mov rdx, rax
    rdx = v4787;

    // 0x14101ed47: sub rax, r10
    rax = v4787;

    // 0x14101ed4e: mov r10, rcx
    r10 = v4754;

    // 0x14101ed58: mov r9, r15
    r9 = v4722;

    // 0x14101ed5b: shr r9, 0x23
    r9 = t100;

    // 0x14101ed66: and rdx, rsi
    rdx = t101;

    // 0x14101ed69: mov r9, r15
    r9 = v4722;

    // 0x14101ed6c: shr r9, 0x24
    r9 = t102;

    // 0x14101ed73: adc r10d, r9d
    r10 = t103;

    // 0x14101ed76: and rax, rsi
    rax = t104;

    // 0x14101ed7c: sbb r10d, ecx
    r10 = t103;

    // 0x14101ed7f: shl r10, 0x24
    r10 = t105;

    // 0x14101ed83: or r10, rax
    r10 = t106;

    // 0x14101eda0: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14101edaf: sub rax, r10
    rax = t107;

    // 0x14101edb9: add rcx, rax
    rcx = t108;

    // 0x14101edc9: add rdx, rax
    rdx = t109;

    // 0x14101edcc: imul rcx, rbx
    rcx = v4966;

    // 0x14101edd0: sub rdx, rcx
    rdx = t110;

    // 0x14101eddd: add rdi, rdx
    rdi = t111;

    // 0x14101ede0: lea rax, [r10 + rcx]
    rax = t112;

    // 0x14101edee: mov r13, qword ptr [rbp - 0x58]
    r13 = v3840;

    // 0x14101edf2: mov r8, r13
    r8 = v5017;

    // 0x14101edf5: xor r8, rsi
    r8 = t113;

    // 0x14101edf8: imul r8, rsi
    r8 = t114;

    // 0x14101edfc: mov rcx, r8
    rcx = v5028;

    // 0x14101edff: shr rcx, 0x3c
    rcx = t115;

    // 0x14101ee03: mov rdx, r8
    rdx = v5028;

    // 0x14101ee06: shr rdx, 0x20
    rdx = t116;

    // 0x14101ee0a: shr rdx, cl
    rdx = t117;

    // 0x14101ee11: add rdi, rax
    rdi = v5013;

    // 0x14101ee1b: xor rdx, r8
    rdx = t118;

    // 0x14101ee1e: imul rdx, rsi
    rdx = t119;

    // 0x14101ee2c: mov rsi, r13
    rsi = v5017;

    // 0x14101ee2f: mov r11, r13
    r11 = v5017;

    // 0x14101ee32: xor rsi, rax
    rsi = t120;

    // 0x14101ee35: imul rsi, rax
    rsi = t121;

    // 0x14101ee39: mov rcx, rsi
    rcx = v5104;

    // 0x14101ee3c: shr rcx, 0x3c
    rcx = t122;

    // 0x14101ee40: mov rdi, rsi
    rdi = v5104;

    // 0x14101ee43: shr rdi, 0x20
    rdi = t123;

    // 0x14101ee47: shr rdi, cl
    rdi = t124;

    // 0x14101ee54: mov r9, r13
    r9 = v5017;

    // 0x14101ee57: xor r9, r8
    r9 = t125;

    // 0x14101ee5a: imul r9, r8
    r9 = t126;

    // 0x14101ee5e: mov rcx, r9
    rcx = v5144;

    // 0x14101ee61: shr rcx, 0x3c
    rcx = t127;

    // 0x14101ee65: mov r10, r9
    r10 = v5144;

    // 0x14101ee68: shr r10, 0x20
    r10 = t128;

    // 0x14101ee6c: shr r10, cl
    r10 = t129;

    // 0x14101ee6f: xor rdi, rsi
    rdi = t130;

    // 0x14101ee72: imul rdi, rax
    rdi = t131;

    // 0x14101ee76: xor r10, r9
    r10 = t132;

    // 0x14101ee79: imul r10, r8
    r10 = t133;

    // 0x14101ee7d: xor rdi, rdx
    rdi = t134;

    // 0x14101ee91: add rax, rdi
    rax = t135;

    // 0x14101ee94: xor r10, rdx
    r10 = t136;

    // 0x14101eea3: xor r8, r10
    r8 = t137;

    // 0x14101eea6: setne cl
    rcx = t138;

    // 0x14101eeba: mov r9, r13
    r9 = v5017;

    // 0x14101eebd: xor r9, rsi
    r9 = t139;

    // 0x14101eec0: imul r9, rsi
    r9 = t140;

    // 0x14101eec4: mov rcx, r9
    rcx = v5270;

    // 0x14101eec7: shr rcx, 0x3c
    rcx = t141;

    // 0x14101eecb: mov r10, r9
    r10 = v5270;

    // 0x14101eece: shr r10, 0x20
    r10 = t142;

    // 0x14101eed2: shr r10, cl
    r10 = t143;

    // 0x14101eed5: xor r10, r9
    r10 = t144;

    // 0x14101eed8: imul r10, rsi
    r10 = t145;

    // 0x14101eedc: xor r10, rdx
    r10 = t146;

    // 0x14101eeeb: xor rcx, r10
    rcx = t147;

    // 0x14101eeee: setne sil
    rsi = t148;

    // 0x14101eefb: or rcx, r8
    rcx = t149;

    // 0x14101eefe: sete sil
    rsi = t150;

    // 0x14101ef0c: mov r9, r13
    r9 = v5017;

    // 0x14101ef0f: xor r9, r8
    r9 = t151;

    // 0x14101ef12: imul r9, r8
    r9 = t152;

    // 0x14101ef16: mov rcx, r9
    rcx = v5373;

    // 0x14101ef19: shr rcx, 0x3c
    rcx = t153;

    // 0x14101ef1d: mov r10, r9
    r10 = v5373;

    // 0x14101ef20: shr r10, 0x20
    r10 = t154;

    // 0x14101ef24: shr r10, cl
    r10 = t155;

    // 0x14101ef27: xor r10, r9
    r10 = t156;

    // 0x14101ef2a: imul r10, r8
    r10 = t157;

    // 0x14101ef2e: xor r10, rdx
    r10 = t158;

    // 0x14101ef40: setne dl
    rdx = t159;

    // 0x14101ef4f: sete cl
    rcx = t160;

    // 0x14101ef52: and ecx, esi
    rcx = t161;

    // 0x14101ef54: mov rdi, rcx
    rdi = v5455;

    // 0x14101ef65: mov r8, r13
    r8 = v5017;

    // 0x14101ef68: xor r8, rsi
    r8 = t162;

    // 0x14101ef6b: imul r8, rsi
    r8 = t163;

    // 0x14101ef6f: mov rcx, r8
    rcx = v5486;

    // 0x14101ef72: shr rcx, 0x3c
    rcx = t164;

    // 0x14101ef76: mov rdx, r8
    rdx = v5486;

    // 0x14101ef79: shr rdx, 0x20
    rdx = t165;

    // 0x14101ef7d: shr rdx, cl
    rdx = t166;

    // 0x14101ef80: xor rdx, r8
    rdx = t167;

    // 0x14101ef8d: mov r10, r13
    r10 = v5017;

    // 0x14101ef90: xor r10, r9
    r10 = t168;

    // 0x14101ef93: imul r10, r9
    r10 = t169;

    // 0x14101ef97: mov rcx, r10
    rcx = v5533;

    // 0x14101ef9a: shr rcx, 0x3c
    rcx = t170;

    // 0x14101ef9e: mov r8, r10
    r8 = v5533;

    // 0x14101efa1: shr r8, 0x20
    r8 = t171;

    // 0x14101efa5: shr r8, cl
    r8 = t172;

    // 0x14101efa8: imul rdx, rsi
    rdx = t173;

    // 0x14101efac: xor r8, r10
    r8 = t174;

    // 0x14101efaf: imul r8, r9
    r8 = t175;

    // 0x14101efb3: xor r8, rdx
    r8 = t176;

    // 0x14101efc0: mov r9, r13
    r9 = v5017;

    // 0x14101efc3: xor r9, rsi
    r9 = t177;

    // 0x14101efc6: imul r9, rsi
    r9 = t178;

    // 0x14101efca: mov rcx, r9
    rcx = v5595;

    // 0x14101efcd: shr rcx, 0x3c
    rcx = t179;

    // 0x14101efd1: mov r10, r9
    r10 = v5595;

    // 0x14101efd4: shr r10, 0x20
    r10 = t180;

    // 0x14101efd8: shr r10, cl
    r10 = t181;

    // 0x14101efe5: xor rcx, r8
    rcx = t182;

    // 0x14101efe8: xor r10, r9
    r10 = t183;

    // 0x14101efeb: imul r10, rsi
    r10 = t184;

    // 0x14101efef: xor r10, rdx
    r10 = t185;

    // 0x14101effc: xor rsi, r10
    rsi = t186;

    // 0x14101efff: or rsi, rcx
    rsi = t187;

    // 0x14101f002: mov r10, rsi
    r10 = v5660;

    // 0x14101f016: mov r8, r13
    r8 = v5017;

    // 0x14101f019: xor r8, rsi
    r8 = t188;

    // 0x14101f01c: imul r8, rsi
    r8 = t189;

    // 0x14101f020: mov rcx, r8
    rcx = v5691;

    // 0x14101f023: shr rcx, 0x3c
    rcx = t190;

    // 0x14101f027: mov r9, r8
    r9 = v5691;

    // 0x14101f02a: shr r9, 0x20
    r9 = t191;

    // 0x14101f02e: shr r9, cl
    r9 = t192;

    // 0x14101f031: xor r9, r8
    r9 = t193;

    // 0x14101f034: imul r9, rsi
    r9 = t194;

    // 0x14101f038: xor r9, rdx
    r9 = t195;

    // 0x14101f03b: imul rax, rdi
    rax = t196;

    // 0x14101f052: sub rdx, rax
    rdx = t197;

    // 0x14101f055: imul rdx, rcx
    rdx = v5764;

    // 0x14101f065: xor rcx, r9
    rcx = t198;

    // 0x14101f068: sete sil
    rsi = t199;

    // 0x14101f075: or rcx, r10
    rcx = t200;

    // 0x14101f078: setne sil
    rsi = t201;

    // 0x14101f08c: mov rdi, qword ptr [rbp - 8]
    rdi = v2927;

    // 0x14101f090: xor rdi, r8
    rdi = v5828;

    // 0x14101f097: mov rcx, rdi
    rcx = v5839;

    // 0x14101f09e: mov r9, rdi
    r9 = v5839;

    // 0x14101f0ab: and ebx, esi
    rbx = t202;

    // 0x14101f0bc: add rdx, rax
    rdx = t203;

    // 0x14101f0bf: sub r9, rdx
    r9 = t204;

    // 0x14101f0cc: add rax, r9
    rax = t205;

    // 0x14101f0cf: imul rax, rbx
    rax = t206;

    // 0x14101f0d3: add rax, rdx
    rax = t207;

    // 0x14101f0d6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3729;

    // 0x14101f0dd: or rsi, qword ptr [rbp - 0x88]
    rsi = t208;

    // 0x14101f0e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3319;

    // 0x14101f0ed: mov r15, r14
    r15 = v3444;

    // 0x14101f0fa: sub r8, rax
    r8 = t209;

    // 0x14101f10a: or rsi, qword ptr [rbp - 0xa0]
    rsi = t210;

    // 0x14101f111: sete cl
    rcx = t211;

    // 0x14101f114: mov r10, rcx
    r10 = v6013;

    // 0x14101f121: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3474;

    // 0x14101f128: xor r9, rsi
    r9 = t212;

    // 0x14101f12b: imul r9, rsi
    r9 = t213;

    // 0x14101f12f: mov rcx, r9
    rcx = v6028;

    // 0x14101f132: shr rcx, 0x3c
    rcx = t214;

    // 0x14101f136: mov rdi, r9
    rdi = v6028;

    // 0x14101f139: shr rdi, 0x20
    rdi = t215;

    // 0x14101f13d: shr rdi, cl
    rdi = t216;

    // 0x14101f140: mov r13, qword ptr [r12]
    r13 = v2710;

    // 0x14101f14b: mov r14, qword ptr [r12 + 8]
    r14 = v2048;

    // 0x14101f15c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14101f174: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14101f17d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14101f18c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14101f1aa: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14101f1c5: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3412;

    // 0x14101f1c9: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4431;

    // 0x14101f1d8: mov rbx, r10
    rbx = v6206;

    // 0x14101f1df: xor rdi, r9
    rdi = t217;

    // 0x14101f1e2: imul rdi, rsi
    rdi = t218;

    // 0x14101f1e6: xor rdi, qword ptr [rbp - 0x90]
    rdi = t219;

    // 0x14101f1f4: mov rcx, rdi
    rcx = v6237;

    // 0x14101f1f7: sub rcx, rax
    rcx = t220;

    // 0x14101f1fa: sub rcx, r8
    rcx = v6257;

    // 0x14101f207: add r9, rcx
    r9 = t221;

    // 0x14101f20a: mov ecx, dword ptr [rbp - 0x70]
    rcx = t222;

    // 0x14101f20d: and cl, byte ptr [rbp - 0x78]
    rcx = t223;

    // 0x14101f213: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3446;

    // 0x14101f21a: and cl, dl
    rcx = t224;

    // 0x14101f21f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4092;

    // 0x14101f233: mov rdi, r11
    rdi = v5095;

    // 0x14101f236: xor rdi, r10
    rdi = t225;

    // 0x14101f239: imul rdi, r10
    rdi = t226;

    // 0x14101f23d: mov rcx, rdi
    rcx = v6344;

    // 0x14101f240: shr rcx, 0x3c
    rcx = t227;

    // 0x14101f244: mov r11, rdi
    r11 = v6344;

    // 0x14101f247: shr r11, 0x20
    r11 = t228;

    // 0x14101f24b: shr r11, cl
    r11 = t229;

    // 0x14101f24e: xor r11, rdi
    r11 = t230;

    // 0x14101f251: imul r11, r10
    r11 = t231;

    // 0x14101f255: xor r11, qword ptr [rbp - 0x80]
    r11 = t232;

    // 0x14101f268: add rcx, rax
    rcx = v5942;

    // 0x14101f26b: sub r11, rax
    r11 = t233;

    // 0x14101f26e: sub r11, r8
    r11 = v6416;

    // 0x14101f271: sub r11, r9
    r11 = v6424;

    // 0x14101f27e: sub rax, rcx
    rax = t234;

    // 0x14101f28d: sub r11, rax
    r11 = v6432;

    // 0x14101f29a: add rsi, r11
    rsi = t235;

    // 0x14101f29d: add rcx, r13
    rcx = t236;

    // 0x14101f2a0: add rcx, rax
    rcx = v6485;

    // 0x14101f2ad: add rax, rcx
    rax = t237;

    // 0x14101f2b4: add rax, rsi
    rax = v6503;

    // 0x14101f2e3: mov rax, rcx
    rax = v6564;

    // 0x14101f2f4: imul rdx, r14
    rdx = t238;

    // 0x14101f2f8: mov r10, r14
    r10 = v6070;

    // 0x14101f2fb: mov r9, qword ptr [rbp - 8]
    r9 = v6111;

    // 0x14101f2ff: sub r10, r9
    r10 = t239;

    // 0x14101f302: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5455;

    // 0x14101f306: imul rcx, r10
    rcx = t240;

    // 0x14101f30a: lea r8, [r9 + rcx]
    r8 = t241;

    // 0x14101f30e: sub rdx, r8
    rdx = t242;

    // 0x14101f311: mov rdi, r8
    rdi = v6609;

    // 0x14101f31b: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6611;

    // 0x14101f320: add rcx, rdx
    rcx = t243;

    // 0x14101f323: sub r10, rcx
    r10 = t244;

    // 0x14101f332: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3448;

    // 0x14101f339: mov ecx, r15d
    rcx = t245;

    // 0x14101f33c: and ecx, r9d
    rcx = t246;

    // 0x14101f33f: add ecx, ecx
    rcx = t247;

    // 0x14101f341: lea r14d, [r15 + r9]
    r14 = t248;

    // 0x14101f345: mov r11, r9
    r11 = v6593;

    // 0x14101f34f: mov r12d, r14d
    r12 = t248;

    // 0x14101f352: sub r14d, ecx
    r14 = t249;

    // 0x14101f355: mov rcx, r15
    rcx = v6676;

    // 0x14101f358: shr rcx, 0x1a
    rcx = t250;

    // 0x14101f35c: mov r8, r9
    r8 = v6593;

    // 0x14101f35f: shr r8, 0x1a
    r8 = t251;

    // 0x14101f363: and r8d, ecx
    r8 = t252;

    // 0x14101f366: mov rcx, rax
    rcx = v6669;

    // 0x14101f369: sub rcx, rdi
    rcx = t253;

    // 0x14101f36c: sub rcx, rdx
    rcx = t254;

    // 0x14101f36f: imul rcx, qword ptr [rbp - 0x38]
    rcx = t255;

    // 0x14101f37b: mov rax, qword ptr [rbp - 0x18]
    rax = v6206;

    // 0x14101f37f: or rax, qword ptr [rbp - 0x48]
    rax = v5982;

    // 0x14101f387: sub r10, rcx
    r10 = t256;

    // 0x14101f38a: mov rcx, r10
    rcx = v6804;

    // 0x14101f39a: mov rax, r15
    rax = v6676;

    // 0x14101f39d: mov esi, eax
    rsi = t257;

    // 0x14101f39f: and esi, ecx
    rsi = t258;

    // 0x14101f3a1: and r12d, ecx
    r12 = t259;

    // 0x14101f3a4: and r14d, ecx
    r14 = t260;

    // 0x14101f3a7: mov r15, r9
    r15 = v6593;

    // 0x14101f3aa: shr r15, 0x1b
    r15 = t261;

    // 0x14101f3ae: mov r9, rax
    r9 = v6831;

    // 0x14101f3b1: shr r9, 0x1b
    r9 = t262;

    // 0x14101f3b5: mov edi, r9d
    rdi = t263;

    // 0x14101f3b8: and edi, ecx
    rdi = t264;

    // 0x14101f3ba: add r9d, r15d
    r9 = t265;

    // 0x14101f3c3: seta r13b
    r13 = t266;

    // 0x14101f3cc: seta sil
    rsi = t267;

    // 0x14101f3d0: add r9d, r13d
    r9 = t268;

    // 0x14101f3d3: mov r12d, r9d
    r12 = t268;

    // 0x14101f3d6: and r12d, ecx
    r12 = t269;

    // 0x14101f3d9: sub r9d, r8d
    r9 = t270;

    // 0x14101f3dc: sub r9d, esi
    r9 = t271;

    // 0x14101f3df: mov ebx, r9d
    rbx = t271;

    // 0x14101f3e2: and ebx, ecx
    rbx = t272;

    // 0x14101f3ea: shl r9, 0x1b
    r9 = t273;

    // 0x14101f3ee: or r9, r14
    r9 = t274;

    // 0x14101f3f1: mov rcx, rax
    rcx = v6831;

    // 0x14101f3f4: shr rcx, 0x35
    rcx = t275;

    // 0x14101f3f8: mov r14, r11
    r14 = v6701;

    // 0x14101f3fb: shr r11, 0x35
    r11 = t276;

    // 0x14101f3ff: and r11d, ecx
    r11 = t277;

    // 0x14101f406: mov rcx, rax
    rcx = v6831;

    // 0x14101f409: shr rcx, 0x36
    rcx = t278;

    // 0x14101f40d: shr r14, 0x36
    r14 = t279;

    // 0x14101f416: seta al
    rax = t280;

    // 0x14101f423: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4596;

    // 0x14101f42a: mov r11, qword ptr [rbp - 0x158]
    r11 = v5061;

    // 0x14101f435: add r15d, r13d
    r15 = t281;

    // 0x14101f441: sete dil
    rdi = t282;

    // 0x14101f445: and edi, r13d
    rdi = t283;

    // 0x14101f448: or edi, eax
    rdi = t284;

    // 0x14101f453: seta al
    rax = t285;

    // 0x14101f456: add r8d, esi
    r8 = t286;

    // 0x14101f459: neg r8d
    r8 = t287;

    // 0x14101f465: sete bl
    rbx = t288;

    // 0x14101f468: and ebx, esi
    rbx = t289;

    // 0x14101f46a: or ebx, eax
    rbx = t290;

    // 0x14101f46c: add ebx, dword ptr [rbp - 8]
    rbx = t291;

    // 0x14101f46f: add r14d, ecx
    r14 = t292;

    // 0x14101f472: add r14d, edi
    r14 = t293;

    // 0x14101f475: sub r14d, ebx
    r14 = t294;

    // 0x14101f482: and rcx, r9
    rcx = t295;

    // 0x14101f485: shl r14, 0x36
    r14 = t296;

    // 0x14101f489: mov rax, qword ptr [rbp - 0x128]
    rax = v6609;

    // 0x14101f490: sub rcx, rax
    rcx = t297;

    // 0x14101f493: sub rcx, rdx
    rcx = t298;

    // 0x14101f496: add rcx, r14
    rcx = t299;

    // 0x14101f499: add rdx, rax
    rdx = t300;

    // 0x14101f49c: mov rax, qword ptr [rbp - 0x130]
    rax = v6769;

    // 0x14101f4a3: sub rcx, rax
    rcx = t301;

    // 0x14101f4a6: add rdx, rax
    rdx = t302;

    // 0x14101f4a9: mov rax, qword ptr [rbp - 0x70]
    rax = v6814;

    // 0x14101f4ad: sub rcx, rax
    rcx = v7283;

    // 0x14101f4b0: sub r10, rax
    r10 = v6804;

    // 0x14101f4b3: add rdx, rax
    rdx = v7291;

    // 0x14101f4b6: mov r13, qword ptr [rbp - 0x78]
    r13 = v6450;

    // 0x14101f4be: sub r10, rcx
    r10 = v7309;

    // 0x14101f4c1: add rdx, rcx
    rdx = v7317;

    // 0x14101f4c4: mov r9, qword ptr [rbp - 0x60]
    r9 = v6315;

    // 0x14101f4cc: add rdx, r10
    rdx = v7339;

    // 0x14101f4cf: mov rax, qword ptr [rbp - 0x20]
    rax = v6515;

    // 0x14101f4d3: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2673;

    // 0x14101f4e1: mov rax, qword ptr [rbp - 0xa8]
    rax = v4354;

    // 0x14101f4e8: mov r8, qword ptr [rbp - 0x138]
    r8 = v6072;

    // 0x14101f4f2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4377;

    // 0x14101f4fd: add rdx, rcx
    rdx = v7398;

    // 0x14101f500: add rdx, qword ptr [rbp - 0xb0]
    rdx = v4671;

    // 0x14101f50f: mov rdi, qword ptr [rbp - 0x140]
    rdi = v6085;

    // 0x14101f516: mov r10, qword ptr [rbp - 0x68]
    r10 = v6193;

    // 0x14101f51a: sub rdi, r10
    rdi = v7440;

    // 0x14101f527: sete al
    rax = t303;

    // 0x14101f52a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5792;

    // 0x14101f531: and ecx, eax
    rcx = t304;

    // 0x14101f533: mov rax, qword ptr [rbp - 0x108]
    rax = v3121;

    // 0x14101f53a: or rax, qword ptr [rbp - 0xd0]
    rax = v3374;

    // 0x14101f541: or rax, qword ptr [rbp - 0xe8]
    rax = v3009;

    // 0x14101f548: or rax, qword ptr [rbp - 0xe0]
    rax = v3229;

    // 0x14101f54f: or rax, rcx
    rax = v7472;

    // 0x14101f552: mov rcx, rax
    rcx = v7502;

    // 0x14101f573: mov r15, rdx
    r15 = v7522;

    // 0x14101f57e: or rcx, qword ptr [rbp - 0x40]
    rcx = v7509;

    // 0x14101f582: mov rax, qword ptr [rbp - 0x30]
    rax = v6163;

    // 0x14101f586: sub rax, rdx
    rax = t305;

    // 0x14101f58d: mov rsi, rcx
    rsi = v7550;

    // 0x14101f590: imul rcx, rax
    rcx = t306;

    // 0x14101f59b: mov rax, qword ptr [rbp - 0x58]
    rax = v3840;

    // 0x14101f59f: sub rax, rdx
    rax = t307;

    // 0x14101f5a2: sub rax, rcx
    rax = t308;

    // 0x14101f5b7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5455;

    // 0x14101f5bb: mov rbx, rdx
    rbx = v7630;

    // 0x14101f5be: imul rbx, rax
    rbx = t309;

    // 0x14101f5cc: imul r11, rdx
    r11 = t310;

    // 0x14101f5da: add r8, r11
    r8 = t311;

    // 0x14101f5dd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5744;

    // 0x14101f5e1: imul r8, rcx
    r8 = v7646;

    // 0x14101f5ec: sub r11, r8
    r11 = t312;

    // 0x14101f5f9: add r14, r11
    r14 = t313;

    // 0x14101f5fc: mov r8, qword ptr [rbp - 0x38]
    r8 = v5876;

    // 0x14101f600: imul r14, r8
    r14 = t314;

    // 0x14101f60b: sub r11, r14
    r11 = t315;

    // 0x14101f618: add r12, r11
    r12 = t316;

    // 0x14101f61b: mov r14, qword ptr [rbp - 0x48]
    r14 = v5982;

    // 0x14101f62a: sub r11, r12
    r11 = v7706;

    // 0x14101f62d: add rax, r11
    rax = t317;

    // 0x14101f63c: sub r11, rax
    r11 = v7741;

    // 0x14101f649: add rax, r11
    rax = t318;

    // 0x14101f657: or r13, r9
    r13 = v7347;

    // 0x14101f65a: or rsi, r13
    rsi = v7578;

    // 0x14101f664: mov rax, rdi
    rax = v7444;

    // 0x14101f667: imul rax, rsi
    rax = t319;

    // 0x14101f66b: add rax, r10
    rax = v7832;

    // 0x14101f66e: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x14101f684: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6098;

    // 0x14101f693: add rax, rsi
    rax = v7859;

    // 0x14101f69b: or rdx, rcx
    rdx = t320;

    // 0x14101f6a8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x14101f6b0: mov rax, qword ptr [rbp - 0x198]
    rax = v4908;

    // 0x14101f6b7: sub rdi, rax
    rdi = t321;

    // 0x14101f6ba: imul rdx, rdi
    rdx = t322;

    // 0x14101f6be: sub r15, rax
    r15 = t323;

    // 0x14101f6c1: add rax, rdx
    rax = t324;

    // 0x14101f6c8: sub r15, rdx
    r15 = t325;

    // 0x14101f6cb: imul r15, r8
    r15 = t326;

    // 0x14101f6d3: add rdx, r15
    rdx = t327;

    // 0x14101f6d6: sub rdi, rdx
    rdi = t328;

    // 0x14101f6e3: mov rax, qword ptr [rbp - 0x180]
    rax = v5195;

    // 0x14101f6ea: sub r9, rax
    r9 = t329;

    // 0x14101f6ed: imul r9, rcx
    r9 = v7987;

    // 0x14101f6f1: add r9, rax
    r9 = t330;

    // 0x14101f6f4: mov r10, rdi
    r10 = v7975;

    // 0x14101f6f7: mov r8, r14
    r8 = v7724;

    // 0x14101f708: sub r15, r9
    r15 = t331;

    // 0x14101f70f: mov rax, qword ptr [rbp - 0xf8]
    rax = v3448;

    // 0x14101f728: add rdx, rax
    rdx = v8029;

    // 0x14101f735: imul rcx, rax
    rcx = t332;

    // 0x14101f747: add rcx, rax
    rcx = v8051;

    // 0x14101f74a: mov r8, qword ptr [rbp - 0x18]
    r8 = v6206;

    // 0x14101f752: add rdx, rcx
    rdx = v8041;

    // 0x14101f755: sub rax, rcx
    rax = v8057;

    // 0x14101f75c: add rax, rdx
    rax = v8075;

    // 0x14101f778: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2792;

    // 0x14101f77f: mov r14, qword ptr [rbp - 0x88]
    r14 = v6124;

    // 0x14101f786: sub r14, rdx
    r14 = t333;

    // 0x14101f789: sub r14, rax
    r14 = t334;

    // 0x14101f796: add rcx, r14
    rcx = t335;

    // 0x14101f799: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t336;

    // 0x14101f7b1: add rdx, rcx
    rdx = t337;

    // 0x14101f7bc: mov rax, qword ptr [rbp - 0x50]
    rax = v7925;

    // 0x14101f7c0: sub rsi, rax
    rsi = t338;

    // 0x14101f7c3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7952;

    // 0x14101f7c7: add rax, rcx
    rax = t339;

    // 0x14101f7ca: sub rsi, rcx
    rsi = t340;

    // 0x14101f7cd: add rax, r10
    rax = v8206;

    // 0x14101f7d0: sub rsi, r10
    rsi = v8214;

    // 0x14101f7d3: sub rdi, r10
    rdi = v7975;

    // 0x14101f7da: add rax, rsi
    rax = v8222;

    // 0x14101f7dd: sub rdi, rsi
    rdi = v8238;

    // 0x14101f7e4: add rdi, rax
    rdi = v8250;

    // 0x14101f7ef: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5437;

    // 0x14101f7f6: or rsi, qword ptr [rbp - 0x28]
    rsi = t341;

    // 0x14101f7fa: or rsi, qword ptr [rbp - 0x188]
    rsi = t342;

    // 0x14101f801: or rsi, qword ptr [rbp - 0x190]
    rsi = t343;

    // 0x14101f808: or rsi, qword ptr [rbp - 0x38]
    rsi = t344;

    // 0x14101f80c: or rsi, qword ptr [rbp - 0x40]
    rsi = v8312;

    // 0x14101f81e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6137;

    // 0x14101f825: imul rcx, rdi
    rcx = t345;

    // 0x14101f829: imul rsi, rdi
    rsi = t346;

    // 0x14101f837: imul rdx, rsi
    rdx = t347;

    // 0x14101f83b: add rdx, rcx
    rdx = t348;

    // 0x14101f848: imul rcx, rdi
    rcx = t349;

    // 0x14101f84c: imul rsi, rax
    rsi = t350;

    // 0x14101f850: add rsi, rcx
    rsi = t351;

    // 0x14101f857: add rsi, rdx
    rsi = v8346;

    // 0x14101f862: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4333;

    // 0x14101f869: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6150;

    // 0x14101f874: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4312;

    // 0x14101f87e: add rdx, rcx
    rdx = v8399;

    // 0x14101f881: add rdx, qword ptr [rbp - 0x1b0]
    rdx = v4688;

    // 0x14101f898: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7580;

    // 0x14101f89f: mov rax, qword ptr [rbp - 8]
    rax = v7532;

    // 0x14101f8a3: add rax, rdx
    rax = t352;

    // 0x14101f8a6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7559;

    // 0x14101f8aa: sub rcx, rdx
    rcx = t353;

    // 0x14101f8ad: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7613;

    // 0x14101f8b1: add rax, rdx
    rax = v8452;

    // 0x14101f8b4: sub rcx, rdx
    rcx = v8462;

    // 0x14101f8b7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6315;

    // 0x14101f8bf: add rcx, rax
    rcx = v8472;

    // 0x14101f8ca: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4270;

    // 0x14101f8d1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6176;

    // 0x14101f8db: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4291;

    // 0x14101f8e6: add rdx, rcx
    rdx = v8524;

    // 0x14101f8e9: add rdx, qword ptr [rbp - 0xd8]
    rdx = v4705;

    // 0x14101f900: lea rax, [r9 + r15]
    rax = v7999;

    // 0x14101f904: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6237;

    // 0x14101f90b: sub rdx, rax
    rdx = t354;

    // 0x14101f918: add rcx, rdx
    rcx = t355;

    // 0x14101f91f: neg rax
    rax = t356;

    // 0x14101f922: mov rdi, qword ptr [rbp - 0x170]
    rdi = v6057;

    // 0x14101f929: sub rax, rcx
    rax = v8592;

    // 0x14101f92c: sub rax, rdi
    rax = t357;

    // 0x14101f939: add rdx, rax
    rdx = t358;

    // 0x14101f93c: add r9, rdi
    r9 = t359;

    // 0x14101f93f: add r9, r15
    r9 = v8628;

    // 0x14101f942: add r9, rcx
    r9 = v8636;

    // 0x14101f94f: add rax, r9
    rax = t360;

    // 0x14101f956: add rax, rdx
    rax = v8654;

    // 0x14101f96e: add rax, qword ptr [rbp - 0x90]
    rax = t361;

    // 0x14101f97d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7790;

    // 0x14101f984: sub r11, rdx
    r11 = v7772;

    // 0x14101f991: add rax, r11
    rax = t362;

    // 0x14101f998: add rbx, qword ptr [rbp - 0x1a0]
    rbx = t363;

    // 0x14101f99f: add rbx, qword ptr [rbp - 0xe8]
    rbx = t364;

    // 0x14101f9a6: add rbx, qword ptr [rbp - 0xe0]
    rbx = t365;

    // 0x14101f9ad: add rbx, qword ptr [rbp - 0xd0]
    rbx = v8754;

    // 0x14101f9b4: add rbx, qword ptr [rbp - 0xc8]
    rbx = v8762;

    // 0x14101f9bb: add rbx, rdx
    rbx = v8770;

    // 0x14101f9be: add rbx, rax
    rbx = v8778;

    // 0x14101f9cb: add rax, rbx
    rax = t366;

    // 0x14101f9ce: add rax, qword ptr [rbp - 0x20]
    rax = t367;

    // 0x14101f9d9: pop rbp
    rbp = v2057;

    // 0x140490ceb: mov rsp, r12
    rsp = v7844;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7353;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7836;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7869;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8095;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8175;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8270;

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
    rbx = v8376;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8494;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14013c99c: mov rdi, r8
    rdi = v8844;

    // 0x14013c99f: mov rsi, rcx
    rsi = v8838;

    // 0x14013c9ac: mov r15, r8
    r15 = v8844;

    // 0x14013c9af: imul r15, rax
    r15 = t368;

    // 0x14013c9b3: mov r8, r15
    r8 = v9028;

    // 0x14013c9b6: shr r8, 0x20
    r8 = t369;

    // 0x14013c9ba: mov rcx, r15
    rcx = v9028;

    // 0x14013c9bd: shr rcx, 0x3c
    rcx = t370;

    // 0x14013c9c1: shr r8, cl
    r8 = t371;

    // 0x14013c9c4: shl rsi, 0x2c
    rsi = t372;

    // 0x14013c9c8: or rsi, rdx
    rsi = t373;

    // 0x14013c9e4: mov rbx, r9
    rbx = v8868;

    // 0x14013c9e7: xor r15, r8
    r15 = t374;

    // 0x14013c9ea: imul r15, rax
    r15 = t375;

    // 0x14013c9ee: xor r15, rdi
    r15 = t376;

    // 0x14013c9f1: movabs r14, 0x9eb23f4c47de992b
    r14 = 0x9eb23f4c47de992b;

    // 0x14013c9fb: movabs r12, 0x404bbea393a30cbb
    r12 = 0x404bbea393a30cbb;

    // 0x14013ca50: setae cl
    rcx = t377;

    // 0x14013ca5a: setb al
    rax = t378;

    // 0x14013ca5d: and al, cl
    rax = t379;

    // 0x14013cb0b: mov eax, r15d
    rax = t380;

    // 0x14013cb0e: imul eax, r12d
    rax = t381;

    // 0x14013cb15: xor ecx, eax
    rcx = t382;

    // 0x14013cb17: mov r11, rdx
    r11 = v9104;

    // 0x14013cb1a: shl r11, cl
    r11 = 0x0;

    // 0x14013cb27: imul rcx, r15
    rcx = t383;

    // 0x14013cb35: xor rax, rcx
    rax = t384;

    // 0x14013cb3b: cmovne rax, r11
    rax = v9195;

    // 0x14013cb3f: imul r10, r15
    r10 = t385;

    // 0x14013cb43: xor r8, rdi
    r8 = t386;

    // 0x14013cb46: xor r8, r10
    r8 = t387;

    // 0x14013cb49: mov ecx, eax
    rcx = t388;

    // 0x14013cb4b: and ecx, 0x7ffffff
    rcx = t389;

    // 0x14013cb51: shr rax, 0x1b
    rax = t390;

    // 0x14013cb55: imul r9, r15
    r9 = t391;

    // 0x14013cb60: sub r10, r9
    r10 = t392;

    // 0x14013cb63: mov rdx, rax
    rdx = v9240;

    // 0x14013cb66: mov r9, rsi
    r9 = v9064;

    // 0x14013cb69: call r10
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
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
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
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
    *(uint8_t*)0x7fff001feecf = t414;
    *(uint8_t*)0x7fff001feece = t415;
    *(uint8_t*)0x7fff001feecd = t416;
    *(uint8_t*)0x7fff001feecc = t417;
    *(uint8_t*)0x7fff001feecb = t418;
    *(uint8_t*)0x7fff001feeca = t419;
    *(uint8_t*)0x7fff001feec9 = t420;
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
    *(uint8_t*)0x7fff001fee27 = t421;
    *(uint8_t*)0x7fff001fee26 = t422;
    *(uint8_t*)0x7fff001fee25 = t423;
    *(uint8_t*)0x7fff001fee24 = t424;
    *(uint8_t*)0x7fff001fee23 = t425;
    *(uint8_t*)0x7fff001fee22 = t426;
    *(uint8_t*)0x7fff001fee21 = t427;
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
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t435;
    *(uint8_t*)0x7fff001fef3e = t436;
    *(uint8_t*)0x7fff001fef3d = t437;
    *(uint8_t*)0x7fff001fef3c = t438;
    *(uint8_t*)0x7fff001fef3b = t439;
    *(uint8_t*)0x7fff001fef3a = t440;
    *(uint8_t*)0x7fff001fef39 = t441;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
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
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t463;
    *(uint8_t*)0x7fff001fef9e = t464;
    *(uint8_t*)0x7fff001fef9d = t465;
    *(uint8_t*)0x7fff001fef9c = t466;
    *(uint8_t*)0x7fff001fef9b = t467;
    *(uint8_t*)0x7fff001fef9a = t468;
    *(uint8_t*)0x7fff001fef99 = t469;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14042727c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427b465d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427b466e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14101e65f: push rbp
    *(uint8_t*)0x7fff001fee37 = t449;
    *(uint8_t*)0x7fff001fee36 = t450;
    *(uint8_t*)0x7fff001fee35 = t451;
    *(uint8_t*)0x7fff001fee34 = t452;
    *(uint8_t*)0x7fff001fee33 = t453;
    *(uint8_t*)0x7fff001fee32 = t454;
    *(uint8_t*)0x7fff001fee31 = t455;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14101e672: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x14101e681: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x14101e68f: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x14101e72d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101e733: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v3009;

    // 0x14101e74a: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v2927;

    // 0x14101e770: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2983;

    // 0x14101e780: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101e786: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3121;

    // 0x14101e799: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x14101e7d7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101e7dd: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3229;

    // 0x14101e7ec: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x14101e7f6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3255;

    // 0x14101e7fe: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v3273;

    // 0x14101e80f: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe9a862f955278be1;

    // 0x14101e825: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe9a862f955278be2;

    // 0x14101e82b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3319;

    // 0x14101e83b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1b7acda042970ae6;

    // 0x14101e841: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3349;

    // 0x14101e84f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1b7acda042970ae5;

    // 0x14101e85a: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3374;

    // 0x14101e875: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3412;

    // 0x14101e886: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc54e48ee1a894f44;

    // 0x14101e898: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t477;
    *(uint8_t*)0x7fff001fed3e = t478;
    *(uint8_t*)0x7fff001fed3d = t479;
    *(uint8_t*)0x7fff001fed3c = t480;
    *(uint8_t*)0x7fff001fed3b = t481;
    *(uint8_t*)0x7fff001fed3a = t482;
    *(uint8_t*)0x7fff001fed39 = t483;
    *(uint64_t*)0x7fff001fed38 = v3448;

    // 0x14101e89f: imul ecx, eax, 0xd44ba49d
    *(bytes<0>*)<sym> = t484;

    // 0x14101e8a5: movzx ecx, cl
    *(bytes<0>*)<sym> = t485;
    *(bytes<0>*)<sym> = t486;

    // 0x14101e916: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t487;
    *(uint8_t*)0x7fff001fedae = t488;
    *(uint8_t*)0x7fff001fedad = t489;
    *(uint8_t*)0x7fff001fedac = t490;
    *(uint8_t*)0x7fff001fedab = t491;
    *(uint8_t*)0x7fff001fedaa = t492;
    *(uint8_t*)0x7fff001feda9 = t493;
    *(uint64_t*)0x7fff001feda8 = v3585;

    // 0x14101e92d: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t494;
    *(uint8_t*)0x7fff001fed7e = t495;
    *(uint8_t*)0x7fff001fed7d = t496;
    *(uint8_t*)0x7fff001fed7c = t497;
    *(uint8_t*)0x7fff001fed7b = t498;
    *(uint8_t*)0x7fff001fed7a = t499;
    *(uint8_t*)0x7fff001fed79 = t500;
    *(uint64_t*)0x7fff001fed78 = v3474;

    // 0x14101e959: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t501;
    *(uint8_t*)0x7fff001feda6 = t502;
    *(uint8_t*)0x7fff001feda5 = t503;
    *(uint8_t*)0x7fff001feda4 = t504;
    *(uint8_t*)0x7fff001feda3 = t505;
    *(uint8_t*)0x7fff001feda2 = t506;
    *(uint8_t*)0x7fff001feda1 = t507;
    *(uint64_t*)0x7fff001feda0 = v3523;

    // 0x14101e992: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t508;
    *(uint8_t*)0x7fff001fed9e = t509;
    *(uint8_t*)0x7fff001fed9d = t510;
    *(uint8_t*)0x7fff001fed9c = t511;
    *(uint8_t*)0x7fff001fed9b = t512;
    *(uint8_t*)0x7fff001fed9a = t513;
    *(uint8_t*)0x7fff001fed99 = t514;
    *(uint64_t*)0x7fff001fed98 = v3729;

    // 0x14101e9b0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t515;
    *(uint8_t*)0x7fff001fed96 = t516;
    *(uint8_t*)0x7fff001fed95 = t517;
    *(uint8_t*)0x7fff001fed94 = t518;
    *(uint8_t*)0x7fff001fed93 = t519;
    *(uint8_t*)0x7fff001fed92 = t520;
    *(uint8_t*)0x7fff001fed91 = t521;
    *(uint64_t*)0x7fff001fed90 = v3767;

    // 0x14101ea2c: cmp rdx, rcx
    *(bytes<0>*)<sym> = t522;

    // 0x14101ea32: mov dword ptr [rbp - 0x70], ebx
    *(uint32_t*)0x7fff001fedc0 = t523;

    // 0x14101ea42: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t524;
    *(uint8_t*)0x7fff001fedde = t525;
    *(uint8_t*)0x7fff001feddd = t526;
    *(uint8_t*)0x7fff001feddc = t527;
    *(uint8_t*)0x7fff001feddb = t528;
    *(uint8_t*)0x7fff001fedda = t529;
    *(uint8_t*)0x7fff001fedd9 = t530;
    *(uint64_t*)0x7fff001fedd8 = v3840;

    // 0x14101ea68: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t531;
    *(uint8_t*)0x7fff001fedb6 = t532;
    *(uint8_t*)0x7fff001fedb5 = t533;
    *(uint8_t*)0x7fff001fedb4 = t534;
    *(uint8_t*)0x7fff001fedb3 = t535;
    *(uint8_t*)0x7fff001fedb2 = t536;
    *(uint8_t*)0x7fff001fedb1 = t537;
    *(uint64_t*)0x7fff001fedb0 = v3889;

    // 0x14101ea76: cmp r9, rcx
    *(bytes<0>*)<sym> = t538;

    // 0x14101eaba: cmp r9, rcx
    *(bytes<0>*)<sym> = t539;

    // 0x14101eac6: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4092;

    // 0x14101eacd: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3446;

    // 0x14101ead4: mov ecx, r10d
    *(bytes<0>*)<sym> = t540;

    // 0x14101eaf4: movzx eax, bl
    *(bytes<0>*)<sym> = t541;
    *(bytes<0>*)<sym> = t542;

    // 0x14101eb79: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = t543;
    *(uint8_t*)0x7fff001fec7e = t544;
    *(uint8_t*)0x7fff001fec7d = t545;
    *(uint8_t*)0x7fff001fec7c = t546;
    *(uint8_t*)0x7fff001fec7b = t547;
    *(uint8_t*)0x7fff001fec7a = t548;
    *(uint8_t*)0x7fff001fec79 = t549;
    *(uint64_t*)0x7fff001fec78 = v4270;

    // 0x14101eb8d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t550;
    *(uint8_t*)0x7fff001fed46 = t551;
    *(uint8_t*)0x7fff001fed45 = t552;
    *(uint8_t*)0x7fff001fed44 = t553;
    *(uint8_t*)0x7fff001fed43 = t554;
    *(uint8_t*)0x7fff001fed42 = t555;
    *(uint8_t*)0x7fff001fed41 = t556;
    *(uint64_t*)0x7fff001fed40 = v4291;

    // 0x14101eba1: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t557;
    *(uint8_t*)0x7fff001fec8e = t558;
    *(uint8_t*)0x7fff001fec8d = t559;
    *(uint8_t*)0x7fff001fec8c = t560;
    *(uint8_t*)0x7fff001fec8b = t561;
    *(uint8_t*)0x7fff001fec8a = t562;
    *(uint8_t*)0x7fff001fec89 = t563;
    *(uint64_t*)0x7fff001fec88 = v4312;

    // 0x14101ebb5: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t564;
    *(uint8_t*)0x7fff001fec76 = t565;
    *(uint8_t*)0x7fff001fec75 = t566;
    *(uint8_t*)0x7fff001fec74 = t567;
    *(uint8_t*)0x7fff001fec73 = t568;
    *(uint8_t*)0x7fff001fec72 = t569;
    *(uint8_t*)0x7fff001fec71 = t570;
    *(uint64_t*)0x7fff001fec70 = v4333;

    // 0x14101ebcc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t571;
    *(uint8_t*)0x7fff001fed8e = t572;
    *(uint8_t*)0x7fff001fed8d = t573;
    *(uint8_t*)0x7fff001fed8c = t574;
    *(uint8_t*)0x7fff001fed8b = t575;
    *(uint8_t*)0x7fff001fed8a = t576;
    *(uint8_t*)0x7fff001fed89 = t577;
    *(uint64_t*)0x7fff001fed88 = v4354;

    // 0x14101ebe0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t578;
    *(uint8_t*)0x7fff001fed6e = t579;
    *(uint8_t*)0x7fff001fed6d = t580;
    *(uint8_t*)0x7fff001fed6c = t581;
    *(uint8_t*)0x7fff001fed6b = t582;
    *(uint8_t*)0x7fff001fed6a = t583;
    *(uint8_t*)0x7fff001fed69 = t584;
    *(uint64_t*)0x7fff001fed68 = v4377;

    // 0x14101ec1b: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4431;

    // 0x14101ec9a: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0xc7;
    *(uint8_t*)0x7fff001fecce = 0x37;
    *(uint8_t*)0x7fff001feccd = 0xb7;
    *(uint8_t*)0x7fff001feccc = 0x9f;
    *(uint8_t*)0x7fff001feccb = 0xc7;
    *(uint8_t*)0x7fff001fecca = 0xd7;
    *(uint8_t*)0x7fff001fecc9 = 0xa2;
    *(uint64_t*)0x7fff001fecc8 = v4596;

    // 0x14101ecdf: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4671;

    // 0x14101ecf2: mov qword ptr [rbp - 0x1b0], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4688;

    // 0x14101ed05: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4705;

    // 0x14101ed70: cmp rdx, r8
    *(bytes<0>*)<sym> = t585;

    // 0x14101ed73: adc r10d, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x14101ed79: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101eda8: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v4934;

    // 0x14101edb2: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = t587;
    *(uint8_t*)0x7fff001fec9e = t588;
    *(uint8_t*)0x7fff001fec9d = t589;
    *(uint8_t*)0x7fff001fec9c = t590;
    *(uint8_t*)0x7fff001fec9b = t591;
    *(uint8_t*)0x7fff001fec9a = t592;
    *(uint8_t*)0x7fff001fec99 = t593;
    *(uint64_t*)0x7fff001fec98 = v4908;

    // 0x14101ee14: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t594;
    *(uint8_t*)0x7fff001fecde = t595;
    *(uint8_t*)0x7fff001fecdd = t596;
    *(uint8_t*)0x7fff001fecdc = t597;
    *(uint8_t*)0x7fff001fecdb = t598;
    *(uint8_t*)0x7fff001fecda = t599;
    *(uint8_t*)0x7fff001fecd9 = t600;
    *(uint64_t*)0x7fff001fecd8 = v5061;

    // 0x14101ee80: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t601;
    *(uint8_t*)0x7fff001fecb6 = t602;
    *(uint8_t*)0x7fff001fecb5 = t603;
    *(uint8_t*)0x7fff001fecb4 = t604;
    *(uint8_t*)0x7fff001fecb3 = t605;
    *(uint8_t*)0x7fff001fecb2 = t606;
    *(uint8_t*)0x7fff001fecb1 = t607;
    *(uint64_t*)0x7fff001fecb0 = v5195;

    // 0x14101eea9: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v5246;

    // 0x14101eef2: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5333;

    // 0x14101ef3d: cmp r10, rcx
    *(bytes<0>*)<sym> = t608;

    // 0x14101ef43: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5437;

    // 0x14101ef52: and ecx, esi
    *(bytes<0>*)<sym> = t609;

    // 0x14101ef57: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t610;
    *(uint8_t*)0x7fff001fee26 = t611;
    *(uint8_t*)0x7fff001fee25 = t612;
    *(uint8_t*)0x7fff001fee24 = t613;
    *(uint8_t*)0x7fff001fee23 = t614;
    *(uint8_t*)0x7fff001fee22 = t615;
    *(uint8_t*)0x7fff001fee21 = t616;
    *(uint64_t*)0x7fff001fee20 = v5455;

    // 0x14101f005: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t617;
    *(uint8_t*)0x7fff001fecee = t618;
    *(uint8_t*)0x7fff001feced = t619;
    *(uint8_t*)0x7fff001fecec = t620;
    *(uint8_t*)0x7fff001feceb = t621;
    *(uint8_t*)0x7fff001fecea = t622;
    *(uint8_t*)0x7fff001fece9 = t623;
    *(uint64_t*)0x7fff001fece8 = v5660;

    // 0x14101f044: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5744;

    // 0x14101f06c: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5792;

    // 0x14101f0ab: and ebx, esi
    *(bytes<0>*)<sym> = t624;

    // 0x14101f0ad: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t625;
    *(uint8_t*)0x7fff001fedfe = t626;
    *(uint8_t*)0x7fff001fedfd = t627;
    *(uint8_t*)0x7fff001fedfc = t628;
    *(uint8_t*)0x7fff001fedfb = t629;
    *(uint8_t*)0x7fff001fedfa = t630;
    *(uint8_t*)0x7fff001fedf9 = t631;
    *(uint64_t*)0x7fff001fedf8 = v5876;

    // 0x14101f100: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5982;

    // 0x14101f144: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x2d;
    *(uint8_t*)0x7fff001fecc6 = 0x5e;
    *(uint8_t*)0x7fff001fecc5 = 0x1f;
    *(uint8_t*)0x7fff001fecc4 = 0x8f;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1b;
    *(uint8_t*)0x7fff001fecc1 = 0xd3;
    *(uint64_t*)0x7fff001fecc0 = v6057;

    // 0x14101f155: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6072;

    // 0x14101f161: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t632;
    *(uint8_t*)0x7fff001fecf6 = t633;
    *(uint8_t*)0x7fff001fecf5 = t634;
    *(uint8_t*)0x7fff001fecf4 = t635;
    *(uint8_t*)0x7fff001fecf3 = t636;
    *(uint8_t*)0x7fff001fecf2 = t637;
    *(uint8_t*)0x7fff001fecf1 = t638;
    *(uint64_t*)0x7fff001fecf0 = v6085;

    // 0x14101f16d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v6098;

    // 0x14101f179: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t639;
    *(uint8_t*)0x7fff001fee2e = t640;
    *(uint8_t*)0x7fff001fee2d = t641;
    *(uint8_t*)0x7fff001fee2c = t642;
    *(uint8_t*)0x7fff001fee2b = t643;
    *(uint8_t*)0x7fff001fee2a = t644;
    *(uint8_t*)0x7fff001fee29 = t645;
    *(uint64_t*)0x7fff001fee28 = v6111;

    // 0x14101f185: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t646;
    *(uint8_t*)0x7fff001fedae = t647;
    *(uint8_t*)0x7fff001fedad = t648;
    *(uint8_t*)0x7fff001fedac = t649;
    *(uint8_t*)0x7fff001fedab = t650;
    *(uint8_t*)0x7fff001fedaa = t651;
    *(uint8_t*)0x7fff001feda9 = t652;
    *(uint64_t*)0x7fff001feda8 = v6124;

    // 0x14101f194: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t653;
    *(uint8_t*)0x7fff001fed9e = t654;
    *(uint8_t*)0x7fff001fed9d = t655;
    *(uint8_t*)0x7fff001fed9c = t656;
    *(uint8_t*)0x7fff001fed9b = t657;
    *(uint8_t*)0x7fff001fed9a = t658;
    *(uint8_t*)0x7fff001fed99 = t659;
    *(uint64_t*)0x7fff001fed98 = v6137;

    // 0x14101f1a3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6150;

    // 0x14101f1b2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t660;
    *(uint8_t*)0x7fff001fee06 = t661;
    *(uint8_t*)0x7fff001fee05 = t662;
    *(uint8_t*)0x7fff001fee04 = t663;
    *(uint8_t*)0x7fff001fee03 = t664;
    *(uint8_t*)0x7fff001fee02 = t665;
    *(uint8_t*)0x7fff001fee01 = t666;
    *(uint64_t*)0x7fff001fee00 = v6163;

    // 0x14101f1be: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6176;

    // 0x14101f1d1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6193;

    // 0x14101f1db: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6206;

    // 0x14101f1ed: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t667;
    *(uint8_t*)0x7fff001fed76 = t668;
    *(uint8_t*)0x7fff001fed75 = t669;
    *(uint8_t*)0x7fff001fed74 = t670;
    *(uint8_t*)0x7fff001fed73 = t671;
    *(uint8_t*)0x7fff001fed72 = t672;
    *(uint8_t*)0x7fff001fed71 = t673;
    *(uint64_t*)0x7fff001fed70 = v6237;

    // 0x14101f20a: mov ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t523;

    // 0x14101f225: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6315;

    // 0x14101f259: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t674;
    *(uint8_t*)0x7fff001feda6 = t675;
    *(uint8_t*)0x7fff001feda5 = t676;
    *(uint8_t*)0x7fff001feda4 = t677;
    *(uint8_t*)0x7fff001feda3 = t678;
    *(uint8_t*)0x7fff001feda2 = t679;
    *(uint8_t*)0x7fff001feda1 = t680;
    *(uint64_t*)0x7fff001feda0 = v6384;

    // 0x14101f285: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6450;

    // 0x14101f2b7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t681;
    *(uint8_t*)0x7fff001fee16 = t682;
    *(uint8_t*)0x7fff001fee15 = t683;
    *(uint8_t*)0x7fff001fee14 = t684;
    *(uint8_t*)0x7fff001fee13 = t685;
    *(uint8_t*)0x7fff001fee12 = t686;
    *(uint8_t*)0x7fff001fee11 = t687;
    *(uint64_t*)0x7fff001fee10 = v6515;

    // 0x14101f2c5: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x70;
    *(uint8_t*)0x7fff001fed16 = 0x8b;
    *(uint8_t*)0x7fff001fed15 = 0xe5;
    *(uint8_t*)0x7fff001fed14 = 0xe0;
    *(uint8_t*)0x7fff001fed13 = 0x97;
    *(uint8_t*)0x7fff001fed12 = 0x15;
    *(uint8_t*)0x7fff001fed11 = 0x4a;
    *(uint64_t*)0x7fff001fed10 = v5970;

    // 0x14101f2e6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v6564;

    // 0x14101f314: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t688;
    *(uint8_t*)0x7fff001fed0e = t689;
    *(uint8_t*)0x7fff001fed0d = t690;
    *(uint8_t*)0x7fff001fed0c = t691;
    *(uint8_t*)0x7fff001fed0b = t692;
    *(uint8_t*)0x7fff001fed0a = t693;
    *(uint8_t*)0x7fff001fed09 = t694;
    *(uint64_t*)0x7fff001fed08 = v6609;

    // 0x14101f339: mov ecx, r15d
    *(bytes<0>*)<sym> = t695;

    // 0x14101f33c: and ecx, r9d
    *(bytes<0>*)<sym> = t696;

    // 0x14101f33f: add ecx, ecx
    *(bytes<0>*)<sym> = t697;

    // 0x14101f341: lea r14d, [r15 + r9]
    *(bytes<0>*)<sym> = t698;

    // 0x14101f348: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x14101f352: sub r14d, ecx
    *(bytes<0>*)<sym> = t699;

    // 0x14101f363: and r8d, ecx
    *(bytes<0>*)<sym> = t700;

    // 0x14101f374: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t701;
    *(uint8_t*)0x7fff001fed06 = t702;
    *(uint8_t*)0x7fff001fed05 = t703;
    *(uint8_t*)0x7fff001fed04 = t704;
    *(uint8_t*)0x7fff001fed03 = t705;
    *(uint8_t*)0x7fff001fed02 = t706;
    *(uint8_t*)0x7fff001fed01 = t707;
    *(uint64_t*)0x7fff001fed00 = v6769;

    // 0x14101f383: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6786;

    // 0x14101f391: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6814;

    // 0x14101f39d: mov esi, eax
    *(bytes<0>*)<sym> = t708;

    // 0x14101f39f: and esi, ecx
    *(bytes<0>*)<sym> = t709;

    // 0x14101f3a1: and r12d, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x14101f3a4: and r14d, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x14101f3b5: mov edi, r9d
    *(bytes<0>*)<sym> = t712;

    // 0x14101f3b8: and edi, ecx
    *(bytes<0>*)<sym> = t713;

    // 0x14101f3ba: add r9d, r15d
    *(bytes<0>*)<sym> = t714;

    // 0x14101f3c0: cmp esi, r12d
    *(bytes<0>*)<sym> = t715;

    // 0x14101f3c9: cmp r14d, r12d
    *(bytes<0>*)<sym> = t716;

    // 0x14101f3d0: add r9d, r13d
    *(bytes<0>*)<sym> = t717;

    // 0x14101f3d6: and r12d, ecx
    *(bytes<0>*)<sym> = t718;

    // 0x14101f3d9: sub r9d, r8d
    *(bytes<0>*)<sym> = t719;

    // 0x14101f3dc: sub r9d, esi
    *(bytes<0>*)<sym> = t720;

    // 0x14101f3e2: and ebx, ecx
    *(bytes<0>*)<sym> = t721;

    // 0x14101f3e4: mov dword ptr [rbp - 0x10c], ebx
    *(uint8_t*)0x7fff001fed27 = t722;
    *(uint8_t*)0x7fff001fed26 = t723;
    *(uint8_t*)0x7fff001fed25 = t724;
    *(uint8_t*)0x7fff001fed24 = t725;
    *(uint32_t*)0x7fff001fed24 = v6971;

    // 0x14101f3ff: and r11d, ecx
    *(bytes<0>*)<sym> = t726;

    // 0x14101f402: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t727;
    *(uint8_t*)0x7fff001fee2e = t728;
    *(uint8_t*)0x7fff001fee2d = t729;
    *(uint8_t*)0x7fff001fee2c = t730;
    *(uint8_t*)0x7fff001fee2b = t731;
    *(uint8_t*)0x7fff001fee2a = t732;
    *(uint8_t*)0x7fff001fee29 = t733;
    *(uint64_t*)0x7fff001fee28 = v7019;

    // 0x14101f413: cmp edi, r12d
    *(bytes<0>*)<sym> = t734;

    // 0x14101f431: mov qword ptr [rdi + rbx], r11
    *(uint8_t*)0x7fff001ff00f = t735;
    *(uint8_t*)0x7fff001ff00e = t736;
    *(uint8_t*)0x7fff001ff00d = t737;
    *(uint8_t*)0x7fff001ff00c = t738;
    *(uint8_t*)0x7fff001ff00b = t739;
    *(uint8_t*)0x7fff001ff00a = t740;
    *(uint8_t*)0x7fff001ff009 = t741;
    *(uint64_t*)0x7fff001ff008 = v7074;

    // 0x14101f435: add r15d, r13d
    *(bytes<0>*)<sym> = t742;

    // 0x14101f43a: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t743;

    // 0x14101f445: and edi, r13d
    *(bytes<0>*)<sym> = t744;

    // 0x14101f448: or edi, eax
    *(bytes<0>*)<sym> = t745;

    // 0x14101f44c: cmp dword ptr [rbp - 0x10c], r12d
    *(bytes<0>*)<sym> = t746;

    // 0x14101f456: add r8d, esi
    *(bytes<0>*)<sym> = t747;

    // 0x14101f459: neg r8d
    *(bytes<0>*)<sym> = t748;

    // 0x14101f45e: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t749;

    // 0x14101f468: and ebx, esi
    *(bytes<0>*)<sym> = t750;

    // 0x14101f46a: or ebx, eax
    *(bytes<0>*)<sym> = t751;

    // 0x14101f46c: add ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t752;

    // 0x14101f46f: add r14d, ecx
    *(bytes<0>*)<sym> = t753;

    // 0x14101f472: add r14d, edi
    *(bytes<0>*)<sym> = t754;

    // 0x14101f475: sub r14d, ebx
    *(bytes<0>*)<sym> = t755;

    // 0x14101f4da: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t756;
    *(uint8_t*)0x7fff001fee46 = t757;
    *(uint8_t*)0x7fff001fee45 = t758;
    *(uint8_t*)0x7fff001fee44 = t759;
    *(uint8_t*)0x7fff001fee43 = t760;
    *(uint8_t*)0x7fff001fee42 = t761;
    *(uint8_t*)0x7fff001fee41 = t762;
    *(uint64_t*)0x7fff001fee40 = v7361;

    // 0x14101f4dd: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t763;
    *(uint8_t*)0x7fff001fee4e = t764;
    *(uint8_t*)0x7fff001fee4d = t765;
    *(uint8_t*)0x7fff001fee4c = t766;
    *(uint8_t*)0x7fff001fee4b = t767;
    *(uint8_t*)0x7fff001fee4a = t768;
    *(uint8_t*)0x7fff001fee49 = t769;
    *(uint64_t*)0x7fff001fee48 = v7353;

    // 0x14101f507: mov qword ptr [rdi + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7410;

    // 0x14101f50b: mov qword ptr [rdi + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7391;

    // 0x14101f51f: cmp qword ptr [rbp - 0x148], 0
    *(bytes<0>*)<sym> = v5660;

    // 0x14101f531: and ecx, eax
    *(bytes<0>*)<sym> = t770;

    // 0x14101f57a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0xf;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint64_t*)0x7fff001fee28 = v7532;

    // 0x14101f589: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t771;
    *(uint8_t*)0x7fff001fee06 = t772;
    *(uint8_t*)0x7fff001fee05 = t773;
    *(uint8_t*)0x7fff001fee04 = t774;
    *(uint8_t*)0x7fff001fee03 = t775;
    *(uint8_t*)0x7fff001fee02 = t776;
    *(uint8_t*)0x7fff001fee01 = t777;
    *(uint64_t*)0x7fff001fee00 = v7559;

    // 0x14101f594: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t778;
    *(uint8_t*)0x7fff001fed2e = t779;
    *(uint8_t*)0x7fff001fed2d = t780;
    *(uint8_t*)0x7fff001fed2c = t781;
    *(uint8_t*)0x7fff001fed2b = t782;
    *(uint8_t*)0x7fff001fed2a = t783;
    *(uint8_t*)0x7fff001fed29 = t784;
    *(uint64_t*)0x7fff001fed28 = v7580;

    // 0x14101f5a9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7613;

    // 0x14101f5e5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t785;
    *(uint8_t*)0x7fff001fed4e = t786;
    *(uint8_t*)0x7fff001fed4d = t787;
    *(uint8_t*)0x7fff001fed4c = t788;
    *(uint8_t*)0x7fff001fed4b = t789;
    *(uint8_t*)0x7fff001fed4a = t790;
    *(uint8_t*)0x7fff001fed49 = t791;
    *(uint64_t*)0x7fff001fed48 = v7656;

    // 0x14101f604: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t792;
    *(uint8_t*)0x7fff001fed56 = t793;
    *(uint8_t*)0x7fff001fed55 = t794;
    *(uint8_t*)0x7fff001fed54 = t795;
    *(uint8_t*)0x7fff001fed53 = t796;
    *(uint8_t*)0x7fff001fed52 = t797;
    *(uint8_t*)0x7fff001fed51 = t798;
    *(uint64_t*)0x7fff001fed50 = v7691;

    // 0x14101f623: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7726;

    // 0x14101f635: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7757;

    // 0x14101f650: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7790;

    // 0x14101f65d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t799;
    *(uint8_t*)0x7fff001fed8e = t800;
    *(uint8_t*)0x7fff001fed8d = t801;
    *(uint8_t*)0x7fff001fed8c = t802;
    *(uint8_t*)0x7fff001fed8b = t803;
    *(uint8_t*)0x7fff001fed8a = t804;
    *(uint8_t*)0x7fff001fed89 = t805;
    *(uint64_t*)0x7fff001fed88 = v7812;

    // 0x14101f675: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t806;
    *(uint8_t*)0x7fff001fee76 = t807;
    *(uint8_t*)0x7fff001fee75 = t808;
    *(uint8_t*)0x7fff001fee74 = t809;
    *(uint8_t*)0x7fff001fee73 = t810;
    *(uint8_t*)0x7fff001fee72 = t811;
    *(uint8_t*)0x7fff001fee71 = t812;
    *(uint64_t*)0x7fff001fee70 = v7836;

    // 0x14101f696: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7869;

    // 0x14101f6c4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t813;
    *(uint8_t*)0x7fff001fede6 = t814;
    *(uint8_t*)0x7fff001fede5 = t815;
    *(uint8_t*)0x7fff001fede4 = t816;
    *(uint8_t*)0x7fff001fede3 = t817;
    *(uint8_t*)0x7fff001fede2 = t818;
    *(uint8_t*)0x7fff001fede1 = t819;
    *(uint64_t*)0x7fff001fede0 = v7925;

    // 0x14101f6cf: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t820;
    *(uint8_t*)0x7fff001fee26 = t821;
    *(uint8_t*)0x7fff001fee25 = t822;
    *(uint8_t*)0x7fff001fee24 = t823;
    *(uint8_t*)0x7fff001fee23 = t824;
    *(uint8_t*)0x7fff001fee22 = t825;
    *(uint8_t*)0x7fff001fee21 = t826;
    *(uint64_t*)0x7fff001fee20 = v7952;

    // 0x14101f75f: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t827;
    *(uint8_t*)0x7fff001feece = t828;
    *(uint8_t*)0x7fff001feecd = t829;
    *(uint8_t*)0x7fff001feecc = t830;
    *(uint8_t*)0x7fff001feecb = t831;
    *(uint8_t*)0x7fff001feeca = t832;
    *(uint8_t*)0x7fff001feec9 = t833;
    *(uint64_t*)0x7fff001feec8 = v8095;

    // 0x14101f7b4: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t834;
    *(uint8_t*)0x7fff001fef2e = t835;
    *(uint8_t*)0x7fff001fef2d = t836;
    *(uint8_t*)0x7fff001fef2c = t837;
    *(uint8_t*)0x7fff001fef2b = t838;
    *(uint8_t*)0x7fff001fef2a = t839;
    *(uint8_t*)0x7fff001fef29 = t840;
    *(uint64_t*)0x7fff001fef28 = v8175;

    // 0x14101f7e7: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t841;
    *(uint8_t*)0x7fff001fef36 = t842;
    *(uint8_t*)0x7fff001fef35 = t843;
    *(uint8_t*)0x7fff001fef34 = t844;
    *(uint8_t*)0x7fff001fef33 = t845;
    *(uint8_t*)0x7fff001fef32 = t846;
    *(uint8_t*)0x7fff001fef31 = t847;
    *(uint64_t*)0x7fff001fef30 = v8270;

    // 0x14101f85a: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t848;
    *(uint8_t*)0x7fff001fef96 = t849;
    *(uint8_t*)0x7fff001fef95 = t850;
    *(uint8_t*)0x7fff001fef94 = t851;
    *(uint8_t*)0x7fff001fef93 = t852;
    *(uint8_t*)0x7fff001fef92 = t853;
    *(uint8_t*)0x7fff001fef91 = t854;
    *(uint64_t*)0x7fff001fef90 = v8376;

    // 0x14101f888: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8405;

    // 0x14101f890: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8418;

    // 0x14101f8c2: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t855;
    *(uint8_t*)0x7fff001fefb6 = t856;
    *(uint8_t*)0x7fff001fefb5 = t857;
    *(uint8_t*)0x7fff001fefb4 = t858;
    *(uint8_t*)0x7fff001fefb3 = t859;
    *(uint8_t*)0x7fff001fefb2 = t860;
    *(uint8_t*)0x7fff001fefb1 = t861;
    *(uint64_t*)0x7fff001fefb0 = v8494;

    // 0x14101f8f0: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8536;

    // 0x14101f8f8: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8517;

    // 0x14101f959: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t862;
    *(uint8_t*)0x7fff001fefde = t863;
    *(uint8_t*)0x7fff001fefdd = t864;
    *(uint8_t*)0x7fff001fefdc = t865;
    *(uint8_t*)0x7fff001fefdb = t866;
    *(uint8_t*)0x7fff001fefda = t867;
    *(uint8_t*)0x7fff001fefd9 = t868;
    *(uint64_t*)0x7fff001fefd8 = v8666;

    // 0x14101f975: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t869;
    *(uint8_t*)0x7fff001fefe6 = t870;
    *(uint8_t*)0x7fff001fefe5 = t871;
    *(uint8_t*)0x7fff001fefe4 = t872;
    *(uint8_t*)0x7fff001fefe3 = t873;
    *(uint8_t*)0x7fff001fefe2 = t874;
    *(uint8_t*)0x7fff001fefe1 = t875;
    *(uint64_t*)0x7fff001fefe0 = v8695;

    // 0x140490cee: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x140490cf3;

    // 0x140490cfb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xc;
    *(uint64_t*)0x7fff001feff8 = 0x140490cff;

    // 0x14013c98c: push r15
    *(uint8_t*)0x7fff001feff7 = t876;
    *(uint8_t*)0x7fff001feff6 = t877;
    *(uint8_t*)0x7fff001feff5 = t878;
    *(uint8_t*)0x7fff001feff4 = t879;
    *(uint8_t*)0x7fff001feff3 = t880;
    *(uint8_t*)0x7fff001feff2 = t881;
    *(uint8_t*)0x7fff001feff1 = t882;
    *(uint64_t*)0x7fff001feff0 = v8874;

    // 0x14013c98e: push r14
    *(uint8_t*)0x7fff001fefef = t883;
    *(uint8_t*)0x7fff001fefee = t884;
    *(uint8_t*)0x7fff001fefed = t885;
    *(uint8_t*)0x7fff001fefec = t886;
    *(uint8_t*)0x7fff001fefeb = t887;
    *(uint8_t*)0x7fff001fefea = t888;
    *(uint8_t*)0x7fff001fefe9 = t889;
    *(uint64_t*)0x7fff001fefe8 = v8850;

    // 0x14013c990: push r13
    *(uint8_t*)0x7fff001fefe7 = t890;
    *(uint8_t*)0x7fff001fefe6 = t891;
    *(uint8_t*)0x7fff001fefe5 = t892;
    *(uint8_t*)0x7fff001fefe4 = t893;
    *(uint8_t*)0x7fff001fefe3 = t894;
    *(uint8_t*)0x7fff001fefe2 = t895;
    *(uint8_t*)0x7fff001fefe1 = t896;
    *(uint64_t*)0x7fff001fefe0 = v8872;

    // 0x14013c992: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8848;

    // 0x14013c994: push rsi
    *(uint8_t*)0x7fff001fefd7 = t897;
    *(uint8_t*)0x7fff001fefd6 = t898;
    *(uint8_t*)0x7fff001fefd5 = t899;
    *(uint8_t*)0x7fff001fefd4 = t900;
    *(uint8_t*)0x7fff001fefd3 = t901;
    *(uint8_t*)0x7fff001fefd2 = t902;
    *(uint8_t*)0x7fff001fefd1 = t903;
    *(uint64_t*)0x7fff001fefd0 = v8858;

    // 0x14013c995: push rdi
    *(uint8_t*)0x7fff001fefcf = t904;
    *(uint8_t*)0x7fff001fefce = t905;
    *(uint8_t*)0x7fff001fefcd = t906;
    *(uint8_t*)0x7fff001fefcc = t907;
    *(uint8_t*)0x7fff001fefcb = t908;
    *(uint8_t*)0x7fff001fefca = t909;
    *(uint8_t*)0x7fff001fefc9 = t910;
    *(uint64_t*)0x7fff001fefc8 = v8890;

    // 0x14013c996: push rbp
    *(uint8_t*)0x7fff001fefc7 = t911;
    *(uint8_t*)0x7fff001fefc6 = t912;
    *(uint8_t*)0x7fff001fefc5 = t913;
    *(uint8_t*)0x7fff001fefc4 = t914;
    *(uint8_t*)0x7fff001fefc3 = t915;
    *(uint8_t*)0x7fff001fefc2 = t916;
    *(uint8_t*)0x7fff001fefc1 = t917;
    *(uint64_t*)0x7fff001fefc0 = v8880;

    // 0x14013c997: push rbx
    *(uint8_t*)0x7fff001fefbf = t918;
    *(uint8_t*)0x7fff001fefbe = t919;
    *(uint8_t*)0x7fff001fefbd = t920;
    *(uint8_t*)0x7fff001fefbc = t921;
    *(uint8_t*)0x7fff001fefbb = t922;
    *(uint8_t*)0x7fff001fefba = t923;
    *(uint8_t*)0x7fff001fefb9 = t924;
    *(uint64_t*)0x7fff001fefb8 = v8888;

    // 0x14013c9cb: cmp byte ptr [rsi + 0x20], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013ca09: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013ca4d: cmp rbx, rax
    *(bytes<0>*)<sym> = v9080;

    // 0x14013ca57: cmp rbx, rax
    *(bytes<0>*)<sym> = v9080;

    // 0x14013ca5f: cmp al, 1
    *(bytes<0>*)<sym> = t925;

    // 0x14013cb0b: mov eax, r15d
    *(bytes<0>*)<sym> = t926;

    // 0x14013cb0e: imul eax, r12d
    *(bytes<0>*)<sym> = t927;

    // 0x14013cb15: xor ecx, eax
    *(bytes<0>*)<sym> = t928;

    // 0x14013cb38: test rdx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14013cb49: mov ecx, eax
    *(bytes<0>*)<sym> = t929;

    // 0x14013cb4b: and ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t930;

    // 0x14013cb69: call r10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x13;
    *(uint8_t*)0x7fff001fef89 = 0xcb;
    *(uint64_t*)0x7fff001fef88 = 0x14013cb6c;

    // 0xa99c168b1c34d9d2: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t931;
    *(uint8_t*)0x1df3bbdf43 = t931;

    // 0xa99c168b1c34d9d4: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t932;
    *(uint8_t*)0x1df3bbdf43 = t932;

    // 0xa99c168b1c34d9d6: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t933;
    *(uint8_t*)0x1df3bbdf43 = t933;

    // 0xa99c168b1c34d9d8: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t934;
    *(uint8_t*)0x1df3bbdf43 = t934;

    // 0xa99c168b1c34d9da: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t935;
    *(uint8_t*)0x1df3bbdf43 = t935;

    // 0xa99c168b1c34d9dc: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t936;
    *(uint8_t*)0x1df3bbdf43 = t936;

    // 0xa99c168b1c34d9de: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t937;
    *(uint8_t*)0x1df3bbdf43 = t937;

    // 0xa99c168b1c34d9e0: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t938;
    *(uint8_t*)0x1df3bbdf43 = t938;

    // 0xa99c168b1c34d9e2: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t939;
    *(uint8_t*)0x1df3bbdf43 = t939;

    // 0xa99c168b1c34d9e4: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t940;
    *(uint8_t*)0x1df3bbdf43 = t940;

    // 0xa99c168b1c34d9e6: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t941;
    *(uint8_t*)0x1df3bbdf43 = t941;

    // 0xa99c168b1c34d9e8: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t942;
    *(uint8_t*)0x1df3bbdf43 = t942;

    // 0xa99c168b1c34d9ea: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t943;
    *(uint8_t*)0x1df3bbdf43 = t943;

    // 0xa99c168b1c34d9ec: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t944;
    *(uint8_t*)0x1df3bbdf43 = t944;

    // 0xa99c168b1c34d9ee: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t945;
    *(uint8_t*)0x1df3bbdf43 = t945;

    // 0xa99c168b1c34d9f0: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t946;
    *(uint8_t*)0x1df3bbdf43 = t946;

    // 0xa99c168b1c34d9f2: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t947;
    *(uint8_t*)0x1df3bbdf43 = t947;

    // 0xa99c168b1c34d9f4: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t948;
    *(uint8_t*)0x1df3bbdf43 = t948;

    // 0xa99c168b1c34d9f6: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t949;
    *(uint8_t*)0x1df3bbdf43 = t949;

    // 0xa99c168b1c34d9f8: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t950;
    *(uint8_t*)0x1df3bbdf43 = t950;

    // 0xa99c168b1c34d9fa: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t951;
    *(uint8_t*)0x1df3bbdf43 = t951;

    // 0xa99c168b1c34d9fc: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t952;
    *(uint8_t*)0x1df3bbdf43 = t952;

    // 0xa99c168b1c34d9fe: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t953;
    *(uint8_t*)0x1df3bbdf43 = t953;

    // 0xa99c168b1c34da00: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t954;
    *(uint8_t*)0x1df3bbdf43 = t954;

    // 0xa99c168b1c34da02: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t955;
    *(uint8_t*)0x1df3bbdf43 = t955;

    // 0xa99c168b1c34da04: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t956;
    *(uint8_t*)0x1df3bbdf43 = t956;

    // 0xa99c168b1c34da06: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t957;
    *(uint8_t*)0x1df3bbdf43 = t957;

    // 0xa99c168b1c34da08: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t958;
    *(uint8_t*)0x1df3bbdf43 = t958;

    // 0xa99c168b1c34da0a: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t959;
    *(uint8_t*)0x1df3bbdf43 = t959;

    // 0xa99c168b1c34da0c: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t960;
    *(uint8_t*)0x1df3bbdf43 = t960;

    // 0xa99c168b1c34da0e: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t961;
    *(uint8_t*)0x1df3bbdf43 = t961;

    // 0xa99c168b1c34da10: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t962;
    *(uint8_t*)0x1df3bbdf43 = t962;

    // 0xa99c168b1c34da12: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t963;
    *(uint8_t*)0x1df3bbdf43 = t963;

    // 0xa99c168b1c34da14: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t964;
    *(uint8_t*)0x1df3bbdf43 = t964;

    // 0xa99c168b1c34da16: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t965;
    *(uint8_t*)0x1df3bbdf43 = t965;

    // 0xa99c168b1c34da18: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t966;
    *(uint8_t*)0x1df3bbdf43 = t966;

    // 0xa99c168b1c34da1a: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t967;
    *(uint8_t*)0x1df3bbdf43 = t967;

    // 0xa99c168b1c34da1c: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t968;
    *(uint8_t*)0x1df3bbdf43 = t968;

    // 0xa99c168b1c34da1e: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t969;
    *(uint8_t*)0x1df3bbdf43 = t969;

    // 0xa99c168b1c34da20: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t970;
    *(uint8_t*)0x1df3bbdf43 = t970;

    // 0xa99c168b1c34da22: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t971;
    *(uint8_t*)0x1df3bbdf43 = t971;

    // 0xa99c168b1c34da24: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t972;
    *(uint8_t*)0x1df3bbdf43 = t972;

    // 0xa99c168b1c34da26: add byte ptr [rax], al
    *(uint8_t*)0x1df3bbdf43 = t973;
    *(uint8_t*)0x1df3bbdf43 = t973;
```
