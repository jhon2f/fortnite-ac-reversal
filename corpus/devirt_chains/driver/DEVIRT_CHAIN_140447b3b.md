# Devirtualized pseudocode — chain driver_140447b3b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140447b3b` |
| seed | `0xe19da621930a22c5` |
| insns_emulated | `3768` |
| expected_insns | `1154` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1057 |
| raw mem_writes | 6669 |
| stmts after lifting | 2706 |
| constant-only writes before fold | 1299 |
| constant-only writes after fold  | 1299 |
| byte-stores coalesced | 160 |
| stmts killed by DCE | 653 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13f2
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
  t110 = (v5003 + v4995)
  t111 = (v5019 ^ v5015)
  t112 = (v5021 * v5015)
  t113 = (v5032 >> 0x3c)
  t114 = (v5041 >> 0x20)
  t115 = (v5043 >> (zext<64>(extract<7:0>(v5034)) & 0x3f))
  t116 = (v5050 ^ v5028)
  t117 = (v5080 * v5015)
  t118 = (v5093 ^ v5091)
  t119 = (v5097 * v5091)
  t120 = (v5108 >> 0x3c)
  t121 = (v5117 >> 0x20)
  t122 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
  t123 = (v5135 ^ v5133)
  t124 = (v5137 * v5133)
  t125 = (v5148 >> 0x3c)
  t126 = (v5157 >> 0x20)
  t127 = (v5159 >> (zext<64>(extract<7:0>(v5150)) & 0x3f))
  t128 = (v5126 ^ v5104)
  t129 = (v5173 * v5091)
  t130 = (v5166 ^ v5144)
  t131 = (v5184 * v5133)
  t132 = (v5180 ^ v5087)
  t133 = (v5213 + v5195)
  t134 = (v5191 ^ v5087)
  t135 = (v5230 ^ v5223)
  t136 = concat(0x0, ((v5244 == 0) ? 0x1 : 0x0))
  t137 = (v5261 ^ v5259)
  t138 = (v5263 * v5259)
  t139 = (v5274 >> 0x3c)
  t140 = (v5283 >> 0x20)
  t141 = (v5285 >> (zext<64>(extract<7:0>(v5276)) & 0x3f))
  t142 = (v5292 ^ v5270)
  t143 = (v5299 * v5259)
  t144 = (v5306 ^ v5087)
  t145 = (v5317 ^ v5310)
  t146 = concat(0x0, ((v5331 == 0) ? 0x1 : 0x0))
  t147 = (v5326 | v5239)
  t148 = concat(0x0, ((v5358 == 1) ? 0x1 : 0x0))
  t149 = (v5364 ^ v5362)
  t150 = (v5366 * v5362)
  t151 = (v5377 >> 0x3c)
  t152 = (v5386 >> 0x20)
  t153 = (v5388 >> (zext<64>(extract<7:0>(v5379)) & 0x3f))
  t154 = (v5395 ^ v5373)
  t155 = (v5402 * v5362)
  t156 = (v5409 ^ v5087)
  t157 = concat(0x0, ((v5435 == 0) ? 0x1 : 0x0))
  t158 = concat(0x0, ((v5435 == 1) ? 0x1 : 0x0))
  t159 = zext<?>(v5454)
  t160 = (v5477 ^ v5475)
  t161 = (v5479 * v5475)
  t162 = (v5490 >> 0x3c)
  t163 = (v5499 >> 0x20)
  t164 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
  t165 = (v5508 ^ v5486)
  t166 = (v5524 ^ v5522)
  t167 = (v5526 * v5522)
  t168 = (v5537 >> 0x3c)
  t169 = (v5546 >> 0x20)
  t170 = (v5548 >> (zext<64>(extract<7:0>(v5539)) & 0x3f))
  t171 = (v5515 * v5475)
  t172 = (v5555 ^ v5533)
  t173 = (v5566 * v5522)
  t174 = (v5573 ^ v5562)
  t175 = (v5586 ^ v5584)
  t176 = (v5588 * v5584)
  t177 = (v5599 >> 0x3c)
  t178 = (v5608 >> 0x20)
  t179 = (v5610 >> (zext<64>(extract<7:0>(v5601)) & 0x3f))
  t180 = (v5624 ^ v5577)
  t181 = (v5617 ^ v5595)
  t182 = (v5633 * v5584)
  t183 = (v5640 ^ v5562)
  t184 = (v5651 ^ v5644)
  t185 = (v5653 | v5626)
  t186 = (v5682 ^ v5680)
  t187 = (v5684 * v5680)
  t188 = (v5695 >> 0x3c)
  t189 = (v5704 >> 0x20)
  t190 = (v5706 >> (zext<64>(extract<7:0>(v5697)) & 0x3f))
  t191 = (v5713 ^ v5691)
  t192 = (v5720 * v5680)
  t193 = (v5727 ^ v5562)
  t194 = (v5215 * v5462)
  t195 = (v5762 - v5738)
  t196 = (v5776 ^ v5731)
  t197 = concat(0x0, ((v5790 == 1) ? 0x1 : 0x0))
  t198 = (v5785 | v5667)
  t199 = concat(0x0, ((v5817 == 0) ? 0x1 : 0x0))
  t200 = (v5904 - v5911)
  t201 = (v5927 + v5919)
  t202 = (v5949 | v3585)
  t203 = (v5971 - v5941)
  t204 = (v5951 | v3767)
  t205 = concat(0x0, ((v6010 == 1) ? 0x1 : 0x0))
  t206 = (v6018 ^ v6016)
  t207 = (v6020 * v6016)
  t208 = (v6031 >> 0x3c)
  t209 = (v6040 >> 0x20)
  t210 = (v6042 >> (zext<64>(extract<7:0>(v6033)) & 0x3f))
  t211 = (v6049 ^ v6027)
  t212 = (v6225 * v6016)
  t213 = (v6232 ^ v3523)
  t214 = (v6254 - v5941)
  t215 = (v6272 + v6264)
  t216 = zext<?>(v6282)
  t217 = concat(extract<63:8>(v6283), (((v3915 == 1) ? 0x1 : 0x0) & ((v4014 == 1) ? 0x1 : 0x0)))
  t218 = concat(extract<63:8>(v6283), 0x0)
  t219 = (v6334 ^ v6332)
  t220 = (v6336 * v6332)
  t221 = (v6347 >> 0x3c)
  t222 = (v6356 >> 0x20)
  t223 = (v6358 >> (zext<64>(extract<7:0>(v6349)) & 0x3f))
  t224 = (v6365 ^ v6343)
  t225 = (v6372 * v6332)
  t226 = (v6379 ^ v3889)
  t227 = (v6383 - v5941)
  t228 = (v6439 - v6407)
  t229 = (v6474 + v6466)
  t230 = (v6407 + v6056)
  t231 = (v6500 + v6492)
  t232 = (v6584 * v6069)
  t233 = (v6590 - v6592)
  t234 = (v6602 * v6594)
  t235 = (v6592 + v6604)
  t236 = (v6586 - v6608)
  t237 = (v6594 - v6635)
  t238 = zext<?>(v6677)
  t239 = zext<?>(v6680)
  t240 = zext<?>(v6688)
  t241 = zext<?>(v6697)
  t242 = zext<?>(v6715)
  t243 = (v6724 >> 0x1a)
  t244 = (v6733 >> 0x1a)
  t245 = zext<?>(v6742)
  t246 = (v6750 - v6618)
  t247 = zext<?>(v6832)
  t248 = zext<?>(v6835)
  t249 = zext<?>(v6843)
  t250 = zext<?>(v6851)
  t251 = (v6859 >> 0x1b)
  t252 = (v6868 >> 0x1b)
  t253 = zext<?>(v6877)
  t254 = zext<?>(v6880)
  t255 = zext<?>(v6888)
  t256 = concat(0x0, (((~(v6906) & ~(v6910)) == 1) ? 0x1 : 0x0))
  t257 = concat(0x0, (((~(v6923) & ~(v6927)) == 1) ? 0x1 : 0x0))
  t258 = zext<?>(v6931)
  t259 = zext<?>(v6942)
  t260 = zext<?>(v6950)
  t261 = zext<?>(v6959)
  t262 = zext<?>(v6970)
  t263 = (v6960 << 0x1b)
  t264 = (v6985 | v6852)
  t265 = (v6999 >> 0x35)
  t266 = (v6700 >> 0x35)
  t267 = zext<?>(v7017)
  t268 = (v7036 >> 0x36)
  t269 = (v7008 >> 0x36)
  t270 = concat(0x0, (((~(v7061) & ~(v7065)) == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v7086)
  t272 = concat(0x0, ((v7107 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v7111)
  t274 = zext<?>(v7119)
  t275 = concat(0x0, (((~(v7136) & ~(v7140)) == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v7144)
  t277 = zext<?>(v7153)
  t278 = concat(0x0, ((v7174 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v7178)
  t280 = zext<?>(v7186)
  t281 = zext<?>(v7194)
  t282 = zext<?>(v7203)
  t283 = zext<?>(v7212)
  t284 = zext<?>(v7221)
  t285 = (v7230 & v6992)
  t286 = (v7222 << 0x36)
  t287 = (v7232 - v7246)
  t288 = (v7256 + v7239)
  t289 = concat(0x0, ((v7464 == 1) ? 0x1 : 0x0))
  t290 = zext<?>(v7470)
  t291 = (v7494 | v7471)
  t292 = (v7556 - v7531)
  t293 = (v7549 * v7558)
  t294 = (v7594 - v7531)
  t295 = (v7596 - v7579)
  t296 = (v7631 * v7627)
  t297 = (v7637 * v7629)
  t298 = (v7643 + v7639)
  t299 = (v7678 + v7670)
  t300 = (v7713 + v7705)
  t301 = (v7627 + v7740)
  t302 = (v7779 + v7771)
  t303 = (v7829 * v7811)
  t304 = -(v7902)
  t305 = (v7887 * v7904)
  t306 = (v7529 - v7902)
  t307 = (v7902 + v7912)
  t308 = (v7916 - v7912)
  t309 = (v7904 - v7966)
  t310 = (v7982 - v7984)
  t311 = (v8014 - v7998)
  t312 = (v8048 * v8028)
  t313 = (v8124 - v8122)
  t314 = (v8126 - v8115)
  t315 = (v8142 + v8134)
  t316 = (v8144 * v7811)
  t317 = (v8166 + v8152)
  t318 = -(v8193)
  t319 = (v8290 | v5333)
  t320 = (v8297 | v5246)
  t321 = (v8327 * v8329)
  t322 = (v8318 * v8329)
  t323 = (v8339 * v8335)
  t324 = (v8341 + v8331)
  t325 = (v8353 * v8329)
  t326 = (v8335 * v8325)
  t327 = (v8359 + v8355)
  t328 = (v8449 + v8447)
  t329 = (v8459 - v8447)
  t330 = (v8567 - v8565)
  t331 = (v8577 + v8569)
  t332 = -(v8565)
  t333 = (v8601 - v8599)
  t334 = (v8617 + v8609)
  t335 = (v7998 + v8599)
  t336 = (v8651 + v8643)
  t337 = (v8686 + v6383)
  t338 = (v8723 + v8715)
  t339 = (v7633 + v4934)
  t340 = (v8793 + v8785)
  t341 = (v8795 + v6514)
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2050)
  t350 = extract<55:48>(v2050)
  t351 = extract<47:40>(v2050)
  t352 = extract<39:32>(v2050)
  t353 = extract<31:24>(v2050)
  t354 = extract<23:16>(v2050)
  t355 = extract<15:8>(v2050)
  t356 = extract<63:56>(v2054)
  t357 = extract<55:48>(v2054)
  t358 = extract<47:40>(v2054)
  t359 = extract<39:32>(v2054)
  t360 = extract<31:24>(v2054)
  t361 = extract<23:16>(v2054)
  t362 = extract<15:8>(v2054)
  t363 = extract<63:56>(v2058)
  t364 = extract<55:48>(v2058)
  t365 = extract<47:40>(v2058)
  t366 = extract<39:32>(v2058)
  t367 = extract<31:24>(v2058)
  t368 = extract<23:16>(v2058)
  t369 = extract<15:8>(v2058)
  t370 = extract<63:56>(v2056)
  t371 = extract<55:48>(v2056)
  t372 = extract<47:40>(v2056)
  t373 = extract<39:32>(v2056)
  t374 = extract<31:24>(v2056)
  t375 = extract<23:16>(v2056)
  t376 = extract<15:8>(v2056)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2053)
  t385 = extract<55:48>(v2053)
  t386 = extract<47:40>(v2053)
  t387 = extract<39:32>(v2053)
  t388 = extract<31:24>(v2053)
  t389 = extract<23:16>(v2053)
  t390 = extract<15:8>(v2053)
  t391 = extract<63:56>(v2055)
  t392 = extract<55:48>(v2055)
  t393 = extract<47:40>(v2055)
  t394 = extract<39:32>(v2055)
  t395 = extract<31:24>(v2055)
  t396 = extract<23:16>(v2055)
  t397 = extract<15:8>(v2055)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v2403)
  t406 = extract<55:48>(v2403)
  t407 = extract<47:40>(v2403)
  t408 = extract<39:32>(v2403)
  t409 = extract<31:24>(v2403)
  t410 = extract<23:16>(v2403)
  t411 = extract<15:8>(v2403)
  t412 = extract<63:56>(v2059)
  t413 = extract<55:48>(v2059)
  t414 = extract<47:40>(v2059)
  t415 = extract<39:32>(v2059)
  t416 = extract<31:24>(v2059)
  t417 = extract<23:16>(v2059)
  t418 = extract<15:8>(v2059)
  t419 = extract<63:56>(v2049)
  t420 = extract<55:48>(v2049)
  t421 = extract<47:40>(v2049)
  t422 = extract<39:32>(v2049)
  t423 = extract<31:24>(v2049)
  t424 = extract<23:16>(v2049)
  t425 = extract<15:8>(v2049)
  t426 = extract<63:56>(v3448)
  t427 = extract<55:48>(v3448)
  t428 = extract<47:40>(v3448)
  t429 = extract<39:32>(v3448)
  t430 = extract<31:24>(v3448)
  t431 = extract<23:16>(v3448)
  t432 = extract<15:8>(v3448)
  t433 = (extract<31:0>(v3448) * 0xd44ba49d)
  t434 = extract<7:0>(v3461)
  t435 = zext<?>(v3466)
  t436 = extract<63:56>(v3585)
  t437 = extract<55:48>(v3585)
  t438 = extract<47:40>(v3585)
  t439 = extract<39:32>(v3585)
  t440 = extract<31:24>(v3585)
  t441 = extract<23:16>(v3585)
  t442 = extract<15:8>(v3585)
  t443 = extract<63:56>(v3474)
  t444 = extract<55:48>(v3474)
  t445 = extract<47:40>(v3474)
  t446 = extract<39:32>(v3474)
  t447 = extract<31:24>(v3467)
  t448 = extract<23:16>(v3467)
  t449 = extract<15:8>(v3467)
  t450 = extract<63:56>(v3523)
  t451 = extract<55:48>(v3523)
  t452 = extract<47:40>(v3523)
  t453 = extract<39:32>(v3523)
  t454 = extract<31:24>(v3523)
  t455 = extract<23:16>(v3523)
  t456 = extract<15:8>(v3523)
  t457 = extract<63:56>(v3729)
  t458 = extract<55:48>(v3729)
  t459 = extract<47:40>(v3729)
  t460 = extract<39:32>(v3729)
  t461 = extract<31:24>(v3729)
  t462 = extract<23:16>(v3729)
  t463 = extract<15:8>(v3729)
  t464 = extract<63:56>(v3767)
  t465 = extract<55:48>(v3767)
  t466 = extract<47:40>(v3767)
  t467 = extract<39:32>(v3767)
  t468 = extract<31:24>(v3767)
  t469 = extract<23:16>(v3767)
  t470 = extract<15:8>(v3767)
  t471 = (v3893 - v3900)
  t472 = extract<31:0>(v3917)
  t473 = extract<63:56>(v3840)
  t474 = extract<55:48>(v3840)
  t475 = extract<47:40>(v3840)
  t476 = extract<39:32>(v3840)
  t477 = extract<31:24>(v3840)
  t478 = extract<23:16>(v3840)
  t479 = extract<15:8>(v3840)
  t480 = extract<63:56>(v3889)
  t481 = extract<55:48>(v3889)
  t482 = extract<47:40>(v3889)
  t483 = extract<39:32>(v3889)
  t484 = extract<31:24>(v3889)
  t485 = extract<23:16>(v3889)
  t486 = extract<15:8>(v3889)
  t487 = (v3988 - v4006)
  t488 = (v4073 - v4080)
  t489 = extract<31:0>(v4016)
  t490 = (((v4163 == 0) ? 0x1 : 0x0) | 0x1)
  t491 = zext<?>(v4181)
  t492 = extract<63:56>(v4270)
  t493 = extract<55:48>(v4270)
  t494 = extract<47:40>(v4270)
  t495 = extract<39:32>(v4270)
  t496 = extract<31:24>(v4270)
  t497 = extract<23:16>(v4270)
  t498 = extract<15:8>(v4270)
  t499 = extract<63:56>(v4291)
  t500 = extract<55:48>(v4291)
  t501 = extract<47:40>(v4291)
  t502 = extract<39:32>(v4291)
  t503 = extract<31:24>(v4291)
  t504 = extract<23:16>(v4291)
  t505 = extract<15:8>(v4291)
  t506 = extract<63:56>(v4312)
  t507 = extract<55:48>(v4312)
  t508 = extract<47:40>(v4312)
  t509 = extract<39:32>(v4312)
  t510 = extract<31:24>(v4312)
  t511 = extract<23:16>(v4312)
  t512 = extract<15:8>(v4312)
  t513 = extract<63:56>(v4333)
  t514 = extract<55:48>(v4333)
  t515 = extract<47:40>(v4333)
  t516 = extract<39:32>(v4333)
  t517 = extract<31:24>(v4333)
  t518 = extract<23:16>(v4333)
  t519 = extract<15:8>(v4333)
  t520 = extract<63:56>(v4354)
  t521 = extract<55:48>(v4354)
  t522 = extract<47:40>(v4354)
  t523 = extract<39:32>(v4354)
  t524 = extract<31:24>(v4354)
  t525 = extract<23:16>(v4354)
  t526 = extract<15:8>(v4354)
  t527 = extract<63:56>(v4377)
  t528 = extract<55:48>(v4377)
  t529 = extract<47:40>(v4377)
  t530 = extract<39:32>(v4377)
  t531 = extract<31:24>(v4377)
  t532 = extract<23:16>(v4377)
  t533 = extract<15:8>(v4377)
  t534 = (v4845 - v4726)
  t535 = (extract<31:0>(v4854) + zext<?>(v4863))
  t536 = extract<63:56>(v4908)
  t537 = extract<55:48>(v4908)
  t538 = extract<47:40>(v4908)
  t539 = extract<39:32>(v4908)
  t540 = extract<31:24>(v4908)
  t541 = extract<23:16>(v4908)
  t542 = extract<15:8>(v4908)
  t543 = extract<63:56>(v5061)
  t544 = extract<55:48>(v5061)
  t545 = extract<47:40>(v5061)
  t546 = extract<39:32>(v5061)
  t547 = extract<31:24>(v5061)
  t548 = extract<23:16>(v5061)
  t549 = extract<15:8>(v5061)
  t550 = extract<63:56>(v5195)
  t551 = extract<55:48>(v5195)
  t552 = extract<47:40>(v5195)
  t553 = extract<39:32>(v5195)
  t554 = extract<31:24>(v5195)
  t555 = extract<23:16>(v5195)
  t556 = extract<15:8>(v5195)
  t557 = (v5413 - v5420)
  t558 = (extract<31:0>(v5452) & extract<31:0>(v5360))
  t559 = extract<63:56>(v5455)
  t560 = extract<55:48>(v5455)
  t561 = extract<47:40>(v5455)
  t562 = extract<39:32>(v5455)
  t563 = extract<31:24>(v5454)
  t564 = extract<23:16>(v5454)
  t565 = extract<15:8>(v5454)
  t566 = extract<63:56>(v5660)
  t567 = extract<55:48>(v5660)
  t568 = extract<47:40>(v5660)
  t569 = extract<39:32>(v5660)
  t570 = extract<31:24>(v5660)
  t571 = extract<23:16>(v5660)
  t572 = extract<15:8>(v5660)
  t573 = extract<63:56>(v6084)
  t574 = extract<55:48>(v6084)
  t575 = extract<47:40>(v6084)
  t576 = extract<39:32>(v6084)
  t577 = extract<31:24>(v6084)
  t578 = extract<23:16>(v6084)
  t579 = extract<15:8>(v6084)
  t580 = extract<63:56>(v6110)
  t581 = extract<55:48>(v6110)
  t582 = extract<47:40>(v6110)
  t583 = extract<39:32>(v6110)
  t584 = extract<31:24>(v6110)
  t585 = extract<23:16>(v6110)
  t586 = extract<15:8>(v6110)
  t587 = extract<63:56>(v6123)
  t588 = extract<55:48>(v6123)
  t589 = extract<47:40>(v6123)
  t590 = extract<39:32>(v6123)
  t591 = extract<31:24>(v6123)
  t592 = extract<23:16>(v6123)
  t593 = extract<15:8>(v6123)
  t594 = extract<63:56>(v6136)
  t595 = extract<55:48>(v6136)
  t596 = extract<47:40>(v6136)
  t597 = extract<39:32>(v6136)
  t598 = extract<31:24>(v6136)
  t599 = extract<23:16>(v6136)
  t600 = extract<15:8>(v6136)
  t601 = extract<63:56>(v6162)
  t602 = extract<55:48>(v6162)
  t603 = extract<47:40>(v6162)
  t604 = extract<39:32>(v6162)
  t605 = extract<31:24>(v6162)
  t606 = extract<23:16>(v6162)
  t607 = extract<15:8>(v6162)
  t608 = extract<63:56>(v6236)
  t609 = extract<55:48>(v6236)
  t610 = extract<47:40>(v6236)
  t611 = extract<39:32>(v6236)
  t612 = extract<31:24>(v6236)
  t613 = extract<23:16>(v6236)
  t614 = extract<15:8>(v6236)
  t615 = extract<63:56>(v6383)
  t616 = extract<55:48>(v6383)
  t617 = extract<47:40>(v6383)
  t618 = extract<39:32>(v6383)
  t619 = extract<31:24>(v6383)
  t620 = extract<23:16>(v6383)
  t621 = extract<15:8>(v6383)
  t622 = extract<63:56>(v6514)
  t623 = extract<55:48>(v6514)
  t624 = extract<47:40>(v6514)
  t625 = extract<39:32>(v6514)
  t626 = extract<31:24>(v6514)
  t627 = extract<23:16>(v6514)
  t628 = extract<15:8>(v6514)
  t629 = extract<63:56>(v6608)
  t630 = extract<55:48>(v6608)
  t631 = extract<47:40>(v6608)
  t632 = extract<39:32>(v6608)
  t633 = extract<31:24>(v6608)
  t634 = extract<23:16>(v6608)
  t635 = extract<15:8>(v6608)
  t636 = extract<31:0>(v6675)
  t637 = (v6677 & extract<31:0>(v6592))
  t638 = (v6680 + v6680)
  t639 = extract<31:0>((v6675 + v6592))
  t640 = (v6697 - v6688)
  t641 = (extract<31:0>(v6735) & extract<31:0>(v6726))
  t642 = extract<31:0>(v6830)
  t643 = (v6832 & 0x7ffffff)
  t644 = (v6697 & 0x7ffffff)
  t645 = (v6715 & 0x7ffffff)
  t646 = extract<31:0>(v6870)
  t647 = (v6877 & 0x7ffffff)
  t648 = (extract<31:0>(v6870) + extract<31:0>(v6861))
  t649 = (v6835 - v6843)
  t650 = (v6851 - v6843)
  t651 = (v6888 + extract<31:0>(v6912))
  t652 = (v6931 & 0x7ffffff)
  t653 = (v6931 - v6742)
  t654 = (v6950 - extract<31:0>(v6929))
  t655 = (v6959 & 0x7ffffff)
  t656 = extract<31:24>(v6970)
  t657 = extract<23:16>(v6970)
  t658 = extract<15:8>(v6970)
  t659 = extract<7:0>(v6970)
  t660 = (extract<31:0>(v7010) & extract<31:0>(v7001))
  t661 = extract<63:56>(v7018)
  t662 = extract<55:48>(v7018)
  t663 = extract<47:40>(v7018)
  t664 = extract<39:32>(v7018)
  t665 = extract<31:24>(v7017)
  t666 = extract<23:16>(v7017)
  t667 = extract<15:8>(v7017)
  t668 = (v6880 - v6942)
  t669 = extract<63:56>(v7073)
  t670 = extract<55:48>(v7073)
  t671 = extract<47:40>(v7073)
  t672 = extract<39:32>(v7073)
  t673 = extract<31:24>(v7073)
  t674 = extract<23:16>(v7073)
  t675 = extract<15:8>(v7073)
  t676 = (extract<31:0>(v6861) + extract<31:0>(v6912))
  t677 = (v7086 & 0x7ffffff)
  t678 = (extract<31:0>(v7109) & extract<31:0>(v6912))
  t679 = (v7111 | extract<31:0>(v7067))
  t680 = (v6970 - v6942)
  t681 = (v6742 + extract<31:0>(v6929))
  t682 = -(v7144)
  t683 = (v7153 & 0x7ffffff)
  t684 = (extract<31:0>(v7176) & extract<31:0>(v6929))
  t685 = (v7178 | extract<31:0>(v7142))
  t686 = (v7186 + v7017)
  t687 = (extract<31:0>(v7045) + extract<31:0>(v7038))
  t688 = (v7203 + v7119)
  t689 = (v7212 - v7194)
  t690 = extract<63:56>(v7360)
  t691 = extract<55:48>(v7360)
  t692 = extract<47:40>(v7360)
  t693 = extract<39:32>(v7360)
  t694 = extract<31:24>(v7360)
  t695 = extract<23:16>(v7360)
  t696 = extract<15:8>(v7360)
  t697 = extract<63:56>(v7352)
  t698 = extract<55:48>(v7352)
  t699 = extract<47:40>(v7352)
  t700 = extract<39:32>(v7352)
  t701 = extract<31:24>(v7352)
  t702 = extract<23:16>(v7352)
  t703 = extract<15:8>(v7352)
  t704 = (extract<31:0>(v7468) & extract<31:0>(v7466))
  t705 = extract<63:56>(v7558)
  t706 = extract<55:48>(v7558)
  t707 = extract<47:40>(v7558)
  t708 = extract<39:32>(v7558)
  t709 = extract<31:24>(v7558)
  t710 = extract<23:16>(v7558)
  t711 = extract<15:8>(v7558)
  t712 = extract<63:56>(v7579)
  t713 = extract<55:48>(v7579)
  t714 = extract<47:40>(v7579)
  t715 = extract<39:32>(v7579)
  t716 = extract<31:24>(v7579)
  t717 = extract<23:16>(v7579)
  t718 = extract<15:8>(v7579)
  t719 = extract<63:56>(v7811)
  t720 = extract<55:48>(v7811)
  t721 = extract<47:40>(v7811)
  t722 = extract<39:32>(v7811)
  t723 = extract<31:24>(v7811)
  t724 = extract<23:16>(v7811)
  t725 = extract<15:8>(v7811)
  t726 = extract<63:56>(v7835)
  t727 = extract<55:48>(v7835)
  t728 = extract<47:40>(v7835)
  t729 = extract<39:32>(v7835)
  t730 = extract<31:24>(v7835)
  t731 = extract<23:16>(v7835)
  t732 = extract<15:8>(v7835)
  t733 = extract<63:56>(v7924)
  t734 = extract<55:48>(v7924)
  t735 = extract<47:40>(v7924)
  t736 = extract<39:32>(v7924)
  t737 = extract<31:24>(v7924)
  t738 = extract<23:16>(v7924)
  t739 = extract<15:8>(v7924)
  t740 = extract<63:56>(v8094)
  t741 = extract<55:48>(v8094)
  t742 = extract<47:40>(v8094)
  t743 = extract<39:32>(v8094)
  t744 = extract<31:24>(v8094)
  t745 = extract<23:16>(v8094)
  t746 = extract<15:8>(v8094)
  t747 = extract<63:56>(v8174)
  t748 = extract<55:48>(v8174)
  t749 = extract<47:40>(v8174)
  t750 = extract<39:32>(v8174)
  t751 = extract<31:24>(v8174)
  t752 = extract<23:16>(v8174)
  t753 = extract<15:8>(v8174)
  t754 = extract<63:56>(v8269)
  t755 = extract<55:48>(v8269)
  t756 = extract<47:40>(v8269)
  t757 = extract<39:32>(v8269)
  t758 = extract<31:24>(v8269)
  t759 = extract<23:16>(v8269)
  t760 = extract<15:8>(v8269)
  t761 = extract<63:56>(v8375)
  t762 = extract<55:48>(v8375)
  t763 = extract<47:40>(v8375)
  t764 = extract<39:32>(v8375)
  t765 = extract<31:24>(v8375)
  t766 = extract<23:16>(v8375)
  t767 = extract<15:8>(v8375)
  t768 = extract<63:56>(v8493)
  t769 = extract<55:48>(v8493)
  t770 = extract<47:40>(v8493)
  t771 = extract<39:32>(v8493)
  t772 = extract<31:24>(v8493)
  t773 = extract<23:16>(v8493)
  t774 = extract<15:8>(v8493)
  t775 = extract<63:56>(v8665)
  t776 = extract<55:48>(v8665)
  t777 = extract<47:40>(v8665)
  t778 = extract<39:32>(v8665)
  t779 = extract<31:24>(v8665)
  t780 = extract<23:16>(v8665)
  t781 = extract<15:8>(v8665)
  t782 = extract<63:56>(v8694)
  t783 = extract<55:48>(v8694)
  t784 = extract<47:40>(v8694)
  t785 = extract<39:32>(v8694)
  t786 = extract<31:24>(v8694)
  t787 = extract<23:16>(v8694)
  t788 = extract<15:8>(v8694)
  t789 = extract<7:0>(v8869)
  t790 = (0x2 * extract<7:0>(v8869))
  t791 = (0x3 * extract<7:0>(v8869))
  t792 = (0x4 * extract<7:0>(v8869))
  t793 = (0x5 * extract<7:0>(v8869))
  t794 = (0x6 * extract<7:0>(v8869))
  t795 = (0x7 * extract<7:0>(v8869))
  t796 = (0x8 * extract<7:0>(v8869))
  t797 = (0x9 * extract<7:0>(v8869))
  t798 = (0xa * extract<7:0>(v8869))
  t799 = (0xb * extract<7:0>(v8869))
  t800 = (0xc * extract<7:0>(v8869))
  t801 = (0xd * extract<7:0>(v8869))
  t802 = (0xe * extract<7:0>(v8869))
  t803 = (0xf * extract<7:0>(v8869))
  t804 = (0x10 * extract<7:0>(v8869))
  t805 = (0x11 * extract<7:0>(v8869))
  t806 = (0x12 * extract<7:0>(v8869))
  t807 = (0x13 * extract<7:0>(v8869))
  t808 = (0x14 * extract<7:0>(v8869))
  t809 = (0x15 * extract<7:0>(v8869))
  t810 = (0x16 * extract<7:0>(v8869))
  t811 = (0x17 * extract<7:0>(v8869))
  t812 = (0x18 * extract<7:0>(v8869))
  t813 = (0x19 * extract<7:0>(v8869))
  t814 = (0x1a * extract<7:0>(v8869))
  t815 = (0x1b * extract<7:0>(v8869))
  t816 = (0x1c * extract<7:0>(v8869))
  t817 = (0x1d * extract<7:0>(v8869))
  t818 = (0x1e * extract<7:0>(v8869))
  t819 = (0x1f * extract<7:0>(v8869))
  t820 = (0x20 * extract<7:0>(v8869))
  t821 = (0x21 * extract<7:0>(v8869))
  t822 = (0x22 * extract<7:0>(v8869))
  t823 = (0x23 * extract<7:0>(v8869))
  t824 = (0x24 * extract<7:0>(v8869))
  t825 = (0x25 * extract<7:0>(v8869))
  t826 = (0x26 * extract<7:0>(v8869))
  t827 = (0x27 * extract<7:0>(v8869))
  t828 = (0x28 * extract<7:0>(v8869))
  t829 = (0x29 * extract<7:0>(v8869))
  t830 = (0x2a * extract<7:0>(v8869))
  t831 = (0x2b * extract<7:0>(v8869))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dd7a6: mov rax, qword ptr [r12]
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
    rcx = v3374;

    // 0x14101e871: imul rdx, rcx
    rdx = v3404;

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

    // 0x14101ec5e: sub rax, r8
    rax = v4511;

    // 0x14101ec61: add r8, rdx
    r8 = v4452;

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

    // 0x14101edd0: sub rdx, rcx
    rdx = v4983;

    // 0x14101eddd: add rdi, rdx
    rdi = t110;

    // 0x14101ede0: lea rax, [r10 + rcx]
    rax = v4908;

    // 0x14101edee: mov r13, qword ptr [rbp - 0x58]
    r13 = v3840;

    // 0x14101edf2: mov r8, r13
    r8 = v5017;

    // 0x14101edf5: xor r8, rsi
    r8 = t111;

    // 0x14101edf8: imul r8, rsi
    r8 = t112;

    // 0x14101edfc: mov rcx, r8
    rcx = v5028;

    // 0x14101edff: shr rcx, 0x3c
    rcx = t113;

    // 0x14101ee03: mov rdx, r8
    rdx = v5028;

    // 0x14101ee06: shr rdx, 0x20
    rdx = t114;

    // 0x14101ee0a: shr rdx, cl
    rdx = t115;

    // 0x14101ee11: add rdi, rax
    rdi = v5013;

    // 0x14101ee1b: xor rdx, r8
    rdx = t116;

    // 0x14101ee1e: imul rdx, rsi
    rdx = t117;

    // 0x14101ee2c: mov rsi, r13
    rsi = v5017;

    // 0x14101ee2f: mov r11, r13
    r11 = v5017;

    // 0x14101ee32: xor rsi, rax
    rsi = t118;

    // 0x14101ee35: imul rsi, rax
    rsi = t119;

    // 0x14101ee39: mov rcx, rsi
    rcx = v5104;

    // 0x14101ee3c: shr rcx, 0x3c
    rcx = t120;

    // 0x14101ee40: mov rdi, rsi
    rdi = v5104;

    // 0x14101ee43: shr rdi, 0x20
    rdi = t121;

    // 0x14101ee47: shr rdi, cl
    rdi = t122;

    // 0x14101ee54: mov r9, r13
    r9 = v5017;

    // 0x14101ee57: xor r9, r8
    r9 = t123;

    // 0x14101ee5a: imul r9, r8
    r9 = t124;

    // 0x14101ee5e: mov rcx, r9
    rcx = v5144;

    // 0x14101ee61: shr rcx, 0x3c
    rcx = t125;

    // 0x14101ee65: mov r10, r9
    r10 = v5144;

    // 0x14101ee68: shr r10, 0x20
    r10 = t126;

    // 0x14101ee6c: shr r10, cl
    r10 = t127;

    // 0x14101ee6f: xor rdi, rsi
    rdi = t128;

    // 0x14101ee72: imul rdi, rax
    rdi = t129;

    // 0x14101ee76: xor r10, r9
    r10 = t130;

    // 0x14101ee79: imul r10, r8
    r10 = t131;

    // 0x14101ee7d: xor rdi, rdx
    rdi = t132;

    // 0x14101ee91: add rax, rdi
    rax = t133;

    // 0x14101ee94: xor r10, rdx
    r10 = t134;

    // 0x14101eea3: xor r8, r10
    r8 = t135;

    // 0x14101eea6: setne cl
    rcx = t136;

    // 0x14101eeba: mov r9, r13
    r9 = v5017;

    // 0x14101eebd: xor r9, rsi
    r9 = t137;

    // 0x14101eec0: imul r9, rsi
    r9 = t138;

    // 0x14101eec4: mov rcx, r9
    rcx = v5270;

    // 0x14101eec7: shr rcx, 0x3c
    rcx = t139;

    // 0x14101eecb: mov r10, r9
    r10 = v5270;

    // 0x14101eece: shr r10, 0x20
    r10 = t140;

    // 0x14101eed2: shr r10, cl
    r10 = t141;

    // 0x14101eed5: xor r10, r9
    r10 = t142;

    // 0x14101eed8: imul r10, rsi
    r10 = t143;

    // 0x14101eedc: xor r10, rdx
    r10 = t144;

    // 0x14101eeeb: xor rcx, r10
    rcx = t145;

    // 0x14101eeee: setne sil
    rsi = t146;

    // 0x14101eefb: or rcx, r8
    rcx = t147;

    // 0x14101eefe: sete sil
    rsi = t148;

    // 0x14101ef0c: mov r9, r13
    r9 = v5017;

    // 0x14101ef0f: xor r9, r8
    r9 = t149;

    // 0x14101ef12: imul r9, r8
    r9 = t150;

    // 0x14101ef16: mov rcx, r9
    rcx = v5373;

    // 0x14101ef19: shr rcx, 0x3c
    rcx = t151;

    // 0x14101ef1d: mov r10, r9
    r10 = v5373;

    // 0x14101ef20: shr r10, 0x20
    r10 = t152;

    // 0x14101ef24: shr r10, cl
    r10 = t153;

    // 0x14101ef27: xor r10, r9
    r10 = t154;

    // 0x14101ef2a: imul r10, r8
    r10 = t155;

    // 0x14101ef2e: xor r10, rdx
    r10 = t156;

    // 0x14101ef40: setne dl
    rdx = t157;

    // 0x14101ef4f: sete cl
    rcx = t158;

    // 0x14101ef52: and ecx, esi
    rcx = t159;

    // 0x14101ef54: mov rdi, rcx
    rdi = v5455;

    // 0x14101ef65: mov r8, r13
    r8 = v5017;

    // 0x14101ef68: xor r8, rsi
    r8 = t160;

    // 0x14101ef6b: imul r8, rsi
    r8 = t161;

    // 0x14101ef6f: mov rcx, r8
    rcx = v5486;

    // 0x14101ef72: shr rcx, 0x3c
    rcx = t162;

    // 0x14101ef76: mov rdx, r8
    rdx = v5486;

    // 0x14101ef79: shr rdx, 0x20
    rdx = t163;

    // 0x14101ef7d: shr rdx, cl
    rdx = t164;

    // 0x14101ef80: xor rdx, r8
    rdx = t165;

    // 0x14101ef8d: mov r10, r13
    r10 = v5017;

    // 0x14101ef90: xor r10, r9
    r10 = t166;

    // 0x14101ef93: imul r10, r9
    r10 = t167;

    // 0x14101ef97: mov rcx, r10
    rcx = v5533;

    // 0x14101ef9a: shr rcx, 0x3c
    rcx = t168;

    // 0x14101ef9e: mov r8, r10
    r8 = v5533;

    // 0x14101efa1: shr r8, 0x20
    r8 = t169;

    // 0x14101efa5: shr r8, cl
    r8 = t170;

    // 0x14101efa8: imul rdx, rsi
    rdx = t171;

    // 0x14101efac: xor r8, r10
    r8 = t172;

    // 0x14101efaf: imul r8, r9
    r8 = t173;

    // 0x14101efb3: xor r8, rdx
    r8 = t174;

    // 0x14101efc0: mov r9, r13
    r9 = v5017;

    // 0x14101efc3: xor r9, rsi
    r9 = t175;

    // 0x14101efc6: imul r9, rsi
    r9 = t176;

    // 0x14101efca: mov rcx, r9
    rcx = v5595;

    // 0x14101efcd: shr rcx, 0x3c
    rcx = t177;

    // 0x14101efd1: mov r10, r9
    r10 = v5595;

    // 0x14101efd4: shr r10, 0x20
    r10 = t178;

    // 0x14101efd8: shr r10, cl
    r10 = t179;

    // 0x14101efe5: xor rcx, r8
    rcx = t180;

    // 0x14101efe8: xor r10, r9
    r10 = t181;

    // 0x14101efeb: imul r10, rsi
    r10 = t182;

    // 0x14101efef: xor r10, rdx
    r10 = t183;

    // 0x14101effc: xor rsi, r10
    rsi = t184;

    // 0x14101efff: or rsi, rcx
    rsi = t185;

    // 0x14101f002: mov r10, rsi
    r10 = v5660;

    // 0x14101f016: mov r8, r13
    r8 = v5017;

    // 0x14101f019: xor r8, rsi
    r8 = t186;

    // 0x14101f01c: imul r8, rsi
    r8 = t187;

    // 0x14101f020: mov rcx, r8
    rcx = v5691;

    // 0x14101f023: shr rcx, 0x3c
    rcx = t188;

    // 0x14101f027: mov r9, r8
    r9 = v5691;

    // 0x14101f02a: shr r9, 0x20
    r9 = t189;

    // 0x14101f02e: shr r9, cl
    r9 = t190;

    // 0x14101f031: xor r9, r8
    r9 = t191;

    // 0x14101f034: imul r9, rsi
    r9 = t192;

    // 0x14101f038: xor r9, rdx
    r9 = t193;

    // 0x14101f03b: imul rax, rdi
    rax = t194;

    // 0x14101f052: sub rdx, rax
    rdx = t195;

    // 0x14101f065: xor rcx, r9
    rcx = t196;

    // 0x14101f068: sete sil
    rsi = t197;

    // 0x14101f075: or rcx, r10
    rcx = t198;

    // 0x14101f078: setne sil
    rsi = t199;

    // 0x14101f08c: mov rdi, qword ptr [rbp - 8]
    rdi = v2927;

    // 0x14101f090: xor rdi, r8
    rdi = v5828;

    // 0x14101f097: mov rcx, rdi
    rcx = v5839;

    // 0x14101f09e: mov r9, rdi
    r9 = v5839;

    // 0x14101f0bc: add rdx, rax
    rdx = v5738;

    // 0x14101f0bf: sub r9, rdx
    r9 = t200;

    // 0x14101f0cc: add rax, r9
    rax = t201;

    // 0x14101f0d3: add rax, rdx
    rax = v5911;

    // 0x14101f0d6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3729;

    // 0x14101f0dd: or rsi, qword ptr [rbp - 0x88]
    rsi = t202;

    // 0x14101f0e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3319;

    // 0x14101f0ed: mov r15, r14
    r15 = v3444;

    // 0x14101f0fa: sub r8, rax
    r8 = t203;

    // 0x14101f10a: or rsi, qword ptr [rbp - 0xa0]
    rsi = t204;

    // 0x14101f111: sete cl
    rcx = t205;

    // 0x14101f114: mov r10, rcx
    r10 = v6012;

    // 0x14101f121: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3474;

    // 0x14101f128: xor r9, rsi
    r9 = t206;

    // 0x14101f12b: imul r9, rsi
    r9 = t207;

    // 0x14101f12f: mov rcx, r9
    rcx = v6027;

    // 0x14101f132: shr rcx, 0x3c
    rcx = t208;

    // 0x14101f136: mov rdi, r9
    rdi = v6027;

    // 0x14101f139: shr rdi, 0x20
    rdi = t209;

    // 0x14101f13d: shr rdi, cl
    rdi = t210;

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
    rbx = v6205;

    // 0x14101f1df: xor rdi, r9
    rdi = t211;

    // 0x14101f1e2: imul rdi, rsi
    rdi = t212;

    // 0x14101f1e6: xor rdi, qword ptr [rbp - 0x90]
    rdi = t213;

    // 0x14101f1f4: mov rcx, rdi
    rcx = v6236;

    // 0x14101f1f7: sub rcx, rax
    rcx = t214;

    // 0x14101f1fa: sub rcx, r8
    rcx = v6256;

    // 0x14101f207: add r9, rcx
    r9 = t215;

    // 0x14101f20a: mov ecx, dword ptr [rbp - 0x70]
    rcx = t216;

    // 0x14101f20d: and cl, byte ptr [rbp - 0x78]
    rcx = t217;

    // 0x14101f213: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3446;

    // 0x14101f21a: and cl, dl
    rcx = t218;

    // 0x14101f21f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4092;

    // 0x14101f233: mov rdi, r11
    rdi = v5095;

    // 0x14101f236: xor rdi, r10
    rdi = t219;

    // 0x14101f239: imul rdi, r10
    rdi = t220;

    // 0x14101f23d: mov rcx, rdi
    rcx = v6343;

    // 0x14101f240: shr rcx, 0x3c
    rcx = t221;

    // 0x14101f244: mov r11, rdi
    r11 = v6343;

    // 0x14101f247: shr r11, 0x20
    r11 = t222;

    // 0x14101f24b: shr r11, cl
    r11 = t223;

    // 0x14101f24e: xor r11, rdi
    r11 = t224;

    // 0x14101f251: imul r11, r10
    r11 = t225;

    // 0x14101f255: xor r11, qword ptr [rbp - 0x80]
    r11 = t226;

    // 0x14101f268: add rcx, rax
    rcx = v5941;

    // 0x14101f26b: sub r11, rax
    r11 = t227;

    // 0x14101f26e: sub r11, r8
    r11 = v6415;

    // 0x14101f271: sub r11, r9
    r11 = v6423;

    // 0x14101f27e: sub rax, rcx
    rax = t228;

    // 0x14101f28d: sub r11, rax
    r11 = v6431;

    // 0x14101f29a: add rsi, r11
    rsi = t229;

    // 0x14101f29d: add rcx, r13
    rcx = t230;

    // 0x14101f2a0: add rcx, rax
    rcx = v6484;

    // 0x14101f2ad: add rax, rcx
    rax = t231;

    // 0x14101f2b4: add rax, rsi
    rax = v6502;

    // 0x14101f2e3: mov rax, rcx
    rax = v6563;

    // 0x14101f2f4: imul rdx, r14
    rdx = t232;

    // 0x14101f2f8: mov r10, r14
    r10 = v6069;

    // 0x14101f2fb: mov r9, qword ptr [rbp - 8]
    r9 = v6110;

    // 0x14101f2ff: sub r10, r9
    r10 = t233;

    // 0x14101f302: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5455;

    // 0x14101f306: imul rcx, r10
    rcx = t234;

    // 0x14101f30a: lea r8, [r9 + rcx]
    r8 = t235;

    // 0x14101f30e: sub rdx, r8
    rdx = t236;

    // 0x14101f311: mov rdi, r8
    rdi = v6608;

    // 0x14101f320: add rcx, rdx
    rcx = v6604;

    // 0x14101f323: sub r10, rcx
    r10 = t237;

    // 0x14101f332: mov r15, qword ptr [rbp - 0xf8]
    r15 = v3448;

    // 0x14101f339: mov ecx, r15d
    rcx = t238;

    // 0x14101f33c: and ecx, r9d
    rcx = t239;

    // 0x14101f33f: add ecx, ecx
    rcx = t240;

    // 0x14101f341: lea r14d, [r15 + r9]
    r14 = t241;

    // 0x14101f345: mov r11, r9
    r11 = v6592;

    // 0x14101f34f: mov r12d, r14d
    r12 = t241;

    // 0x14101f352: sub r14d, ecx
    r14 = t242;

    // 0x14101f355: mov rcx, r15
    rcx = v6675;

    // 0x14101f358: shr rcx, 0x1a
    rcx = t243;

    // 0x14101f35c: mov r8, r9
    r8 = v6592;

    // 0x14101f35f: shr r8, 0x1a
    r8 = t244;

    // 0x14101f363: and r8d, ecx
    r8 = t245;

    // 0x14101f366: mov rcx, rax
    rcx = v6668;

    // 0x14101f369: sub rcx, rdi
    rcx = t246;

    // 0x14101f36c: sub rcx, rdx
    rcx = v6752;

    // 0x14101f37b: mov rax, qword ptr [rbp - 0x18]
    rax = v6205;

    // 0x14101f37f: or rax, qword ptr [rbp - 0x48]
    rax = v5981;

    // 0x14101f387: sub r10, rcx
    r10 = v6643;

    // 0x14101f38a: mov rcx, r10
    rcx = v6803;

    // 0x14101f39a: mov rax, r15
    rax = v6675;

    // 0x14101f39d: mov esi, eax
    rsi = t247;

    // 0x14101f39f: and esi, ecx
    rsi = t248;

    // 0x14101f3a1: and r12d, ecx
    r12 = t249;

    // 0x14101f3a4: and r14d, ecx
    r14 = t250;

    // 0x14101f3a7: mov r15, r9
    r15 = v6592;

    // 0x14101f3aa: shr r15, 0x1b
    r15 = t251;

    // 0x14101f3ae: mov r9, rax
    r9 = v6830;

    // 0x14101f3b1: shr r9, 0x1b
    r9 = t252;

    // 0x14101f3b5: mov edi, r9d
    rdi = t253;

    // 0x14101f3b8: and edi, ecx
    rdi = t254;

    // 0x14101f3ba: add r9d, r15d
    r9 = t255;

    // 0x14101f3c3: seta r13b
    r13 = t256;

    // 0x14101f3cc: seta sil
    rsi = t257;

    // 0x14101f3d0: add r9d, r13d
    r9 = t258;

    // 0x14101f3d3: mov r12d, r9d
    r12 = t258;

    // 0x14101f3d6: and r12d, ecx
    r12 = t259;

    // 0x14101f3d9: sub r9d, r8d
    r9 = t260;

    // 0x14101f3dc: sub r9d, esi
    r9 = t261;

    // 0x14101f3df: mov ebx, r9d
    rbx = t261;

    // 0x14101f3e2: and ebx, ecx
    rbx = t262;

    // 0x14101f3ea: shl r9, 0x1b
    r9 = t263;

    // 0x14101f3ee: or r9, r14
    r9 = t264;

    // 0x14101f3f1: mov rcx, rax
    rcx = v6830;

    // 0x14101f3f4: shr rcx, 0x35
    rcx = t265;

    // 0x14101f3f8: mov r14, r11
    r14 = v6700;

    // 0x14101f3fb: shr r11, 0x35
    r11 = t266;

    // 0x14101f3ff: and r11d, ecx
    r11 = t267;

    // 0x14101f406: mov rcx, rax
    rcx = v6830;

    // 0x14101f409: shr rcx, 0x36
    rcx = t268;

    // 0x14101f40d: shr r14, 0x36
    r14 = t269;

    // 0x14101f416: seta al
    rax = t270;

    // 0x14101f423: mov rbx, qword ptr [rbp - 0x168]
    rbx = v4596;

    // 0x14101f42a: mov r11, qword ptr [rbp - 0x158]
    r11 = v5061;

    // 0x14101f435: add r15d, r13d
    r15 = t271;

    // 0x14101f441: sete dil
    rdi = t272;

    // 0x14101f445: and edi, r13d
    rdi = t273;

    // 0x14101f448: or edi, eax
    rdi = t274;

    // 0x14101f453: seta al
    rax = t275;

    // 0x14101f456: add r8d, esi
    r8 = t276;

    // 0x14101f459: neg r8d
    r8 = t277;

    // 0x14101f465: sete bl
    rbx = t278;

    // 0x14101f468: and ebx, esi
    rbx = t279;

    // 0x14101f46a: or ebx, eax
    rbx = t280;

    // 0x14101f46c: add ebx, dword ptr [rbp - 8]
    rbx = t281;

    // 0x14101f46f: add r14d, ecx
    r14 = t282;

    // 0x14101f472: add r14d, edi
    r14 = t283;

    // 0x14101f475: sub r14d, ebx
    r14 = t284;

    // 0x14101f482: and rcx, r9
    rcx = t285;

    // 0x14101f485: shl r14, 0x36
    r14 = t286;

    // 0x14101f489: mov rax, qword ptr [rbp - 0x128]
    rax = v6608;

    // 0x14101f490: sub rcx, rax
    rcx = t287;

    // 0x14101f493: sub rcx, rdx
    rcx = v7248;

    // 0x14101f496: add rcx, r14
    rcx = t288;

    // 0x14101f499: add rdx, rax
    rdx = v7246;

    // 0x14101f49c: mov rax, qword ptr [rbp - 0x130]
    rax = v6768;

    // 0x14101f4a3: sub rcx, rax
    rcx = v7264;

    // 0x14101f4a6: add rdx, rax
    rdx = v7272;

    // 0x14101f4a9: mov rax, qword ptr [rbp - 0x70]
    rax = v6813;

    // 0x14101f4ad: sub rcx, rax
    rcx = v7282;

    // 0x14101f4b0: sub r10, rax
    r10 = v6803;

    // 0x14101f4b3: add rdx, rax
    rdx = v7290;

    // 0x14101f4b6: mov r13, qword ptr [rbp - 0x78]
    r13 = v6449;

    // 0x14101f4be: sub r10, rcx
    r10 = v7308;

    // 0x14101f4c1: add rdx, rcx
    rdx = v7316;

    // 0x14101f4c4: mov r9, qword ptr [rbp - 0x60]
    r9 = v6314;

    // 0x14101f4cc: add rdx, r10
    rdx = v7338;

    // 0x14101f4cf: mov rax, qword ptr [rbp - 0x20]
    rax = v6514;

    // 0x14101f4d3: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2673;

    // 0x14101f4e1: mov rax, qword ptr [rbp - 0xa8]
    rax = v4354;

    // 0x14101f4e8: mov r8, qword ptr [rbp - 0x138]
    r8 = v6071;

    // 0x14101f4f2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4377;

    // 0x14101f4fd: add rdx, rcx
    rdx = v7397;

    // 0x14101f500: add rdx, qword ptr [rbp - 0xb0]
    rdx = v4671;

    // 0x14101f50f: mov rdi, qword ptr [rbp - 0x140]
    rdi = v6084;

    // 0x14101f516: mov r10, qword ptr [rbp - 0x68]
    r10 = v6192;

    // 0x14101f51a: sub rdi, r10
    rdi = v7439;

    // 0x14101f527: sete al
    rax = t289;

    // 0x14101f52a: mov rcx, qword ptr [rbp - 0x150]
    rcx = v5792;

    // 0x14101f531: and ecx, eax
    rcx = t290;

    // 0x14101f533: mov rax, qword ptr [rbp - 0x108]
    rax = v3121;

    // 0x14101f53a: or rax, qword ptr [rbp - 0xd0]
    rax = v3374;

    // 0x14101f541: or rax, qword ptr [rbp - 0xe8]
    rax = v7480;

    // 0x14101f548: or rax, qword ptr [rbp - 0xe0]
    rax = v7487;

    // 0x14101f54f: or rax, rcx
    rax = t291;

    // 0x14101f552: mov rcx, rax
    rcx = v7501;

    // 0x14101f573: mov r15, rdx
    r15 = v7521;

    // 0x14101f57e: or rcx, qword ptr [rbp - 0x40]
    rcx = v7508;

    // 0x14101f582: mov rax, qword ptr [rbp - 0x30]
    rax = v6162;

    // 0x14101f586: sub rax, rdx
    rax = t292;

    // 0x14101f58d: mov rsi, rcx
    rsi = v7549;

    // 0x14101f590: imul rcx, rax
    rcx = t293;

    // 0x14101f59b: mov rax, qword ptr [rbp - 0x58]
    rax = v3840;

    // 0x14101f59f: sub rax, rdx
    rax = t294;

    // 0x14101f5a2: sub rax, rcx
    rax = t295;

    // 0x14101f5b7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5455;

    // 0x14101f5bb: mov rbx, rdx
    rbx = v7629;

    // 0x14101f5be: imul rbx, rax
    rbx = t296;

    // 0x14101f5cc: imul r11, rdx
    r11 = t297;

    // 0x14101f5da: add r8, r11
    r8 = t298;

    // 0x14101f5dd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5744;

    // 0x14101f5ec: sub r11, r8
    r11 = v7639;

    // 0x14101f5f9: add r14, r11
    r14 = t299;

    // 0x14101f5fc: mov r8, qword ptr [rbp - 0x38]
    r8 = v5875;

    // 0x14101f60b: sub r11, r14
    r11 = v7670;

    // 0x14101f618: add r12, r11
    r12 = t300;

    // 0x14101f61b: mov r14, qword ptr [rbp - 0x48]
    r14 = v5981;

    // 0x14101f62a: sub r11, r12
    r11 = v7705;

    // 0x14101f62d: add rax, r11
    rax = t301;

    // 0x14101f63c: sub r11, rax
    r11 = v7740;

    // 0x14101f649: add rax, r11
    rax = t302;

    // 0x14101f657: or r13, r9
    r13 = v7346;

    // 0x14101f65a: or rsi, r13
    rsi = v7577;

    // 0x14101f664: mov rax, rdi
    rax = v7443;

    // 0x14101f667: imul rax, rsi
    rax = t303;

    // 0x14101f66b: add rax, r10
    rax = v7831;

    // 0x14101f66e: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x14101f684: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6097;

    // 0x14101f693: add rax, rsi
    rax = v7858;

    // 0x14101f69b: or rdx, rcx
    rdx = v7629;

    // 0x14101f6a8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2805;

    // 0x14101f6b0: mov rax, qword ptr [rbp - 0x198]
    rax = v4908;

    // 0x14101f6b7: sub rdi, rax
    rdi = t304;

    // 0x14101f6ba: imul rdx, rdi
    rdx = t305;

    // 0x14101f6be: sub r15, rax
    r15 = t306;

    // 0x14101f6c1: add rax, rdx
    rax = t307;

    // 0x14101f6c8: sub r15, rdx
    r15 = t308;

    // 0x14101f6d3: add rdx, r15
    rdx = v7912;

    // 0x14101f6d6: sub rdi, rdx
    rdi = t309;

    // 0x14101f6e3: mov rax, qword ptr [rbp - 0x180]
    rax = v5195;

    // 0x14101f6ea: sub r9, rax
    r9 = t310;

    // 0x14101f6f1: add r9, rax
    r9 = v7984;

    // 0x14101f6f4: mov r10, rdi
    r10 = v7974;

    // 0x14101f6f7: mov r8, r14
    r8 = v7723;

    // 0x14101f708: sub r15, r9
    r15 = t311;

    // 0x14101f70f: mov rax, qword ptr [rbp - 0xf8]
    rax = v3448;

    // 0x14101f728: add rdx, rax
    rdx = v8028;

    // 0x14101f735: imul rcx, rax
    rcx = t312;

    // 0x14101f747: add rcx, rax
    rcx = v8050;

    // 0x14101f74a: mov r8, qword ptr [rbp - 0x18]
    r8 = v6205;

    // 0x14101f752: add rdx, rcx
    rdx = v8040;

    // 0x14101f755: sub rax, rcx
    rax = v8056;

    // 0x14101f75c: add rax, rdx
    rax = v8074;

    // 0x14101f778: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2792;

    // 0x14101f77f: mov r14, qword ptr [rbp - 0x88]
    r14 = v6123;

    // 0x14101f786: sub r14, rdx
    r14 = t313;

    // 0x14101f789: sub r14, rax
    r14 = t314;

    // 0x14101f796: add rcx, r14
    rcx = t315;

    // 0x14101f799: imul rcx, qword ptr [rbp - 0xa8]
    rcx = t316;

    // 0x14101f7b1: add rdx, rcx
    rdx = t317;

    // 0x14101f7bc: mov rax, qword ptr [rbp - 0x50]
    rax = v7924;

    // 0x14101f7c0: sub rsi, rax
    rsi = t318;

    // 0x14101f7c3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7951;

    // 0x14101f7c7: add rax, rcx
    rax = v8193;

    // 0x14101f7ca: sub rsi, rcx
    rsi = v8195;

    // 0x14101f7cd: add rax, r10
    rax = v8205;

    // 0x14101f7d0: sub rsi, r10
    rsi = v8213;

    // 0x14101f7d3: sub rdi, r10
    rdi = v7974;

    // 0x14101f7da: add rax, rsi
    rax = v8221;

    // 0x14101f7dd: sub rdi, rsi
    rdi = v8237;

    // 0x14101f7e4: add rdi, rax
    rdi = v8249;

    // 0x14101f7ef: mov rsi, qword ptr [rbp - 0x178]
    rsi = v5437;

    // 0x14101f7f6: or rsi, qword ptr [rbp - 0x28]
    rsi = v8288;

    // 0x14101f7fa: or rsi, qword ptr [rbp - 0x188]
    rsi = t319;

    // 0x14101f801: or rsi, qword ptr [rbp - 0x190]
    rsi = t320;

    // 0x14101f808: or rsi, qword ptr [rbp - 0x38]
    rsi = v8304;

    // 0x14101f80c: or rsi, qword ptr [rbp - 0x40]
    rsi = v8311;

    // 0x14101f81e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6136;

    // 0x14101f825: imul rcx, rdi
    rcx = t321;

    // 0x14101f829: imul rsi, rdi
    rsi = t322;

    // 0x14101f837: imul rdx, rsi
    rdx = t323;

    // 0x14101f83b: add rdx, rcx
    rdx = t324;

    // 0x14101f848: imul rcx, rdi
    rcx = t325;

    // 0x14101f84c: imul rsi, rax
    rsi = t326;

    // 0x14101f850: add rsi, rcx
    rsi = t327;

    // 0x14101f857: add rsi, rdx
    rsi = v8345;

    // 0x14101f862: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v4333;

    // 0x14101f869: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6149;

    // 0x14101f874: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4312;

    // 0x14101f87e: add rdx, rcx
    rdx = v8398;

    // 0x14101f881: add rdx, qword ptr [rbp - 0x1b0]
    rdx = v4688;

    // 0x14101f898: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7579;

    // 0x14101f89f: mov rax, qword ptr [rbp - 8]
    rax = v7531;

    // 0x14101f8a3: add rax, rdx
    rax = t328;

    // 0x14101f8a6: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7558;

    // 0x14101f8aa: sub rcx, rdx
    rcx = t329;

    // 0x14101f8ad: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7612;

    // 0x14101f8b1: add rax, rdx
    rax = v8451;

    // 0x14101f8b4: sub rcx, rdx
    rcx = v8461;

    // 0x14101f8b7: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6314;

    // 0x14101f8bf: add rcx, rax
    rcx = v8471;

    // 0x14101f8ca: mov rax, qword ptr [rbp - 0x1b8]
    rax = v4270;

    // 0x14101f8d1: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6175;

    // 0x14101f8db: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4291;

    // 0x14101f8e6: add rdx, rcx
    rdx = v8523;

    // 0x14101f8e9: add rdx, qword ptr [rbp - 0xd8]
    rdx = v4705;

    // 0x14101f900: lea rax, [r9 + r15]
    rax = v7998;

    // 0x14101f904: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6236;

    // 0x14101f90b: sub rdx, rax
    rdx = t330;

    // 0x14101f918: add rcx, rdx
    rcx = t331;

    // 0x14101f91f: neg rax
    rax = t332;

    // 0x14101f922: mov rdi, qword ptr [rbp - 0x170]
    rdi = v6056;

    // 0x14101f929: sub rax, rcx
    rax = v8591;

    // 0x14101f92c: sub rax, rdi
    rax = t333;

    // 0x14101f939: add rdx, rax
    rdx = t334;

    // 0x14101f93c: add r9, rdi
    r9 = t335;

    // 0x14101f93f: add r9, r15
    r9 = v8627;

    // 0x14101f942: add r9, rcx
    r9 = v8635;

    // 0x14101f94f: add rax, r9
    rax = t336;

    // 0x14101f956: add rax, rdx
    rax = v8653;

    // 0x14101f96e: add rax, qword ptr [rbp - 0x90]
    rax = t337;

    // 0x14101f97d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v7789;

    // 0x14101f984: sub r11, rdx
    r11 = v7771;

    // 0x14101f991: add rax, r11
    rax = t338;

    // 0x14101f998: add rbx, qword ptr [rbp - 0x1a0]
    rbx = t339;

    // 0x14101f99f: add rbx, qword ptr [rbp - 0xe8]
    rbx = v8737;

    // 0x14101f9a6: add rbx, qword ptr [rbp - 0xe0]
    rbx = v8745;

    // 0x14101f9ad: add rbx, qword ptr [rbp - 0xd0]
    rbx = v8753;

    // 0x14101f9b4: add rbx, qword ptr [rbp - 0xc8]
    rbx = v8761;

    // 0x14101f9bb: add rbx, rdx
    rbx = v8769;

    // 0x14101f9be: add rbx, rax
    rbx = v8777;

    // 0x14101f9cb: add rax, rbx
    rax = t340;

    // 0x14101f9ce: add rax, qword ptr [rbp - 0x20]
    rax = t341;

    // 0x14101f9d9: pop rbp
    rbp = v2057;

    // 0x140465f25: mov rsp, r12
    rsp = v7843;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7352;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7835;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7868;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8094;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8174;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8269;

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
    rbx = v8375;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8493;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140465f35: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t342;
    *(uint8_t*)0x7fff001fee4e = t343;
    *(uint8_t*)0x7fff001fee4d = t344;
    *(uint8_t*)0x7fff001fee4c = t345;
    *(uint8_t*)0x7fff001fee4b = t346;
    *(uint8_t*)0x7fff001fee4a = t347;
    *(uint8_t*)0x7fff001fee49 = t348;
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
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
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
    *(uint8_t*)0x7fff001fee97 = t356;
    *(uint8_t*)0x7fff001fee96 = t357;
    *(uint8_t*)0x7fff001fee95 = t358;
    *(uint8_t*)0x7fff001fee94 = t359;
    *(uint8_t*)0x7fff001fee93 = t360;
    *(uint8_t*)0x7fff001fee92 = t361;
    *(uint8_t*)0x7fff001fee91 = t362;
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
    *(uint8_t*)0x7fff001feecf = t363;
    *(uint8_t*)0x7fff001feece = t364;
    *(uint8_t*)0x7fff001feecd = t365;
    *(uint8_t*)0x7fff001feecc = t366;
    *(uint8_t*)0x7fff001feecb = t367;
    *(uint8_t*)0x7fff001feeca = t368;
    *(uint8_t*)0x7fff001feec9 = t369;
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
    *(uint8_t*)0x7fff001fee27 = t370;
    *(uint8_t*)0x7fff001fee26 = t371;
    *(uint8_t*)0x7fff001fee25 = t372;
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint8_t*)0x7fff001fee23 = t374;
    *(uint8_t*)0x7fff001fee22 = t375;
    *(uint8_t*)0x7fff001fee21 = t376;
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
    *(uint8_t*)0x7fff001fef2f = t377;
    *(uint8_t*)0x7fff001fef2e = t378;
    *(uint8_t*)0x7fff001fef2d = t379;
    *(uint8_t*)0x7fff001fef2c = t380;
    *(uint8_t*)0x7fff001fef2b = t381;
    *(uint8_t*)0x7fff001fef2a = t382;
    *(uint8_t*)0x7fff001fef29 = t383;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t384;
    *(uint8_t*)0x7fff001fef3e = t385;
    *(uint8_t*)0x7fff001fef3d = t386;
    *(uint8_t*)0x7fff001fef3c = t387;
    *(uint8_t*)0x7fff001fef3b = t388;
    *(uint8_t*)0x7fff001fef3a = t389;
    *(uint8_t*)0x7fff001fef39 = t390;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t391;
    *(uint8_t*)0x7fff001fef46 = t392;
    *(uint8_t*)0x7fff001fef45 = t393;
    *(uint8_t*)0x7fff001fef44 = t394;
    *(uint8_t*)0x7fff001fef43 = t395;
    *(uint8_t*)0x7fff001fef42 = t396;
    *(uint8_t*)0x7fff001fef41 = t397;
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
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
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
    *(uint8_t*)0x7fff001fef97 = t405;
    *(uint8_t*)0x7fff001fef96 = t406;
    *(uint8_t*)0x7fff001fef95 = t407;
    *(uint8_t*)0x7fff001fef94 = t408;
    *(uint8_t*)0x7fff001fef93 = t409;
    *(uint8_t*)0x7fff001fef92 = t410;
    *(uint8_t*)0x7fff001fef91 = t411;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t412;
    *(uint8_t*)0x7fff001fef9e = t413;
    *(uint8_t*)0x7fff001fef9d = t414;
    *(uint8_t*)0x7fff001fef9c = t415;
    *(uint8_t*)0x7fff001fef9b = t416;
    *(uint8_t*)0x7fff001fef9a = t417;
    *(uint8_t*)0x7fff001fef99 = t418;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x140447b52: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dd7b7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dd7c8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14101e65f: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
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
    *(bytes<0>*)<sym> = 0xa0616b65a8ddd129;

    // 0x14101e825: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa0616b65a8ddd12a;

    // 0x14101e82b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3319;

    // 0x14101e83b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd233d60c964d502e;

    // 0x14101e841: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3349;

    // 0x14101e84f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd233d60c964d502d;

    // 0x14101e85a: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3374;

    // 0x14101e875: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3412;

    // 0x14101e886: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7c07515a6e3f948c;

    // 0x14101e898: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t426;
    *(uint8_t*)0x7fff001fed3e = t427;
    *(uint8_t*)0x7fff001fed3d = t428;
    *(uint8_t*)0x7fff001fed3c = t429;
    *(uint8_t*)0x7fff001fed3b = t430;
    *(uint8_t*)0x7fff001fed3a = t431;
    *(uint8_t*)0x7fff001fed39 = t432;
    *(uint64_t*)0x7fff001fed38 = v3448;

    // 0x14101e89f: imul ecx, eax, 0xd44ba49d
    *(bytes<0>*)<sym> = t433;

    // 0x14101e8a5: movzx ecx, cl
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x14101e916: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t436;
    *(uint8_t*)0x7fff001fedae = t437;
    *(uint8_t*)0x7fff001fedad = t438;
    *(uint8_t*)0x7fff001fedac = t439;
    *(uint8_t*)0x7fff001fedab = t440;
    *(uint8_t*)0x7fff001fedaa = t441;
    *(uint8_t*)0x7fff001feda9 = t442;
    *(uint64_t*)0x7fff001feda8 = v3585;

    // 0x14101e92d: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t443;
    *(uint8_t*)0x7fff001fed7e = t444;
    *(uint8_t*)0x7fff001fed7d = t445;
    *(uint8_t*)0x7fff001fed7c = t446;
    *(uint8_t*)0x7fff001fed7b = t447;
    *(uint8_t*)0x7fff001fed7a = t448;
    *(uint8_t*)0x7fff001fed79 = t449;
    *(uint64_t*)0x7fff001fed78 = v3474;

    // 0x14101e959: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t450;
    *(uint8_t*)0x7fff001feda6 = t451;
    *(uint8_t*)0x7fff001feda5 = t452;
    *(uint8_t*)0x7fff001feda4 = t453;
    *(uint8_t*)0x7fff001feda3 = t454;
    *(uint8_t*)0x7fff001feda2 = t455;
    *(uint8_t*)0x7fff001feda1 = t456;
    *(uint64_t*)0x7fff001feda0 = v3523;

    // 0x14101e992: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t457;
    *(uint8_t*)0x7fff001fed9e = t458;
    *(uint8_t*)0x7fff001fed9d = t459;
    *(uint8_t*)0x7fff001fed9c = t460;
    *(uint8_t*)0x7fff001fed9b = t461;
    *(uint8_t*)0x7fff001fed9a = t462;
    *(uint8_t*)0x7fff001fed99 = t463;
    *(uint64_t*)0x7fff001fed98 = v3729;

    // 0x14101e9b0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t464;
    *(uint8_t*)0x7fff001fed96 = t465;
    *(uint8_t*)0x7fff001fed95 = t466;
    *(uint8_t*)0x7fff001fed94 = t467;
    *(uint8_t*)0x7fff001fed93 = t468;
    *(uint8_t*)0x7fff001fed92 = t469;
    *(uint8_t*)0x7fff001fed91 = t470;
    *(uint64_t*)0x7fff001fed90 = v3767;

    // 0x14101ea2c: cmp rdx, rcx
    *(bytes<0>*)<sym> = t471;

    // 0x14101ea32: mov dword ptr [rbp - 0x70], ebx
    *(uint32_t*)0x7fff001fedc0 = t472;

    // 0x14101ea42: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t473;
    *(uint8_t*)0x7fff001fedde = t474;
    *(uint8_t*)0x7fff001feddd = t475;
    *(uint8_t*)0x7fff001feddc = t476;
    *(uint8_t*)0x7fff001feddb = t477;
    *(uint8_t*)0x7fff001fedda = t478;
    *(uint8_t*)0x7fff001fedd9 = t479;
    *(uint64_t*)0x7fff001fedd8 = v3840;

    // 0x14101ea68: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t480;
    *(uint8_t*)0x7fff001fedb6 = t481;
    *(uint8_t*)0x7fff001fedb5 = t482;
    *(uint8_t*)0x7fff001fedb4 = t483;
    *(uint8_t*)0x7fff001fedb3 = t484;
    *(uint8_t*)0x7fff001fedb2 = t485;
    *(uint8_t*)0x7fff001fedb1 = t486;
    *(uint64_t*)0x7fff001fedb0 = v3889;

    // 0x14101ea76: cmp r9, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x14101eaba: cmp r9, rcx
    *(bytes<0>*)<sym> = t488;

    // 0x14101eac6: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4092;

    // 0x14101eacd: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3446;

    // 0x14101ead4: mov ecx, r10d
    *(bytes<0>*)<sym> = t489;

    // 0x14101eaf4: movzx eax, bl
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x14101eb79: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = t492;
    *(uint8_t*)0x7fff001fec7e = t493;
    *(uint8_t*)0x7fff001fec7d = t494;
    *(uint8_t*)0x7fff001fec7c = t495;
    *(uint8_t*)0x7fff001fec7b = t496;
    *(uint8_t*)0x7fff001fec7a = t497;
    *(uint8_t*)0x7fff001fec79 = t498;
    *(uint64_t*)0x7fff001fec78 = v4270;

    // 0x14101eb8d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t499;
    *(uint8_t*)0x7fff001fed46 = t500;
    *(uint8_t*)0x7fff001fed45 = t501;
    *(uint8_t*)0x7fff001fed44 = t502;
    *(uint8_t*)0x7fff001fed43 = t503;
    *(uint8_t*)0x7fff001fed42 = t504;
    *(uint8_t*)0x7fff001fed41 = t505;
    *(uint64_t*)0x7fff001fed40 = v4291;

    // 0x14101eba1: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t506;
    *(uint8_t*)0x7fff001fec8e = t507;
    *(uint8_t*)0x7fff001fec8d = t508;
    *(uint8_t*)0x7fff001fec8c = t509;
    *(uint8_t*)0x7fff001fec8b = t510;
    *(uint8_t*)0x7fff001fec8a = t511;
    *(uint8_t*)0x7fff001fec89 = t512;
    *(uint64_t*)0x7fff001fec88 = v4312;

    // 0x14101ebb5: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t513;
    *(uint8_t*)0x7fff001fec76 = t514;
    *(uint8_t*)0x7fff001fec75 = t515;
    *(uint8_t*)0x7fff001fec74 = t516;
    *(uint8_t*)0x7fff001fec73 = t517;
    *(uint8_t*)0x7fff001fec72 = t518;
    *(uint8_t*)0x7fff001fec71 = t519;
    *(uint64_t*)0x7fff001fec70 = v4333;

    // 0x14101ebcc: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t520;
    *(uint8_t*)0x7fff001fed8e = t521;
    *(uint8_t*)0x7fff001fed8d = t522;
    *(uint8_t*)0x7fff001fed8c = t523;
    *(uint8_t*)0x7fff001fed8b = t524;
    *(uint8_t*)0x7fff001fed8a = t525;
    *(uint8_t*)0x7fff001fed89 = t526;
    *(uint64_t*)0x7fff001fed88 = v4354;

    // 0x14101ebe0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t527;
    *(uint8_t*)0x7fff001fed6e = t528;
    *(uint8_t*)0x7fff001fed6d = t529;
    *(uint8_t*)0x7fff001fed6c = t530;
    *(uint8_t*)0x7fff001fed6b = t531;
    *(uint8_t*)0x7fff001fed6a = t532;
    *(uint8_t*)0x7fff001fed69 = t533;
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
    *(bytes<0>*)<sym> = t534;

    // 0x14101ed73: adc r10d, r9d
    *(bytes<0>*)<sym> = t535;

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
    *(uint8_t*)0x7fff001fec9f = t536;
    *(uint8_t*)0x7fff001fec9e = t537;
    *(uint8_t*)0x7fff001fec9d = t538;
    *(uint8_t*)0x7fff001fec9c = t539;
    *(uint8_t*)0x7fff001fec9b = t540;
    *(uint8_t*)0x7fff001fec9a = t541;
    *(uint8_t*)0x7fff001fec99 = t542;
    *(uint64_t*)0x7fff001fec98 = v4908;

    // 0x14101ee14: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = t543;
    *(uint8_t*)0x7fff001fecde = t544;
    *(uint8_t*)0x7fff001fecdd = t545;
    *(uint8_t*)0x7fff001fecdc = t546;
    *(uint8_t*)0x7fff001fecdb = t547;
    *(uint8_t*)0x7fff001fecda = t548;
    *(uint8_t*)0x7fff001fecd9 = t549;
    *(uint64_t*)0x7fff001fecd8 = v5061;

    // 0x14101ee80: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t550;
    *(uint8_t*)0x7fff001fecb6 = t551;
    *(uint8_t*)0x7fff001fecb5 = t552;
    *(uint8_t*)0x7fff001fecb4 = t553;
    *(uint8_t*)0x7fff001fecb3 = t554;
    *(uint8_t*)0x7fff001fecb2 = t555;
    *(uint8_t*)0x7fff001fecb1 = t556;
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
    *(bytes<0>*)<sym> = t557;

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
    *(bytes<0>*)<sym> = t558;

    // 0x14101ef57: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t559;
    *(uint8_t*)0x7fff001fee26 = t560;
    *(uint8_t*)0x7fff001fee25 = t561;
    *(uint8_t*)0x7fff001fee24 = t562;
    *(uint8_t*)0x7fff001fee23 = t563;
    *(uint8_t*)0x7fff001fee22 = t564;
    *(uint8_t*)0x7fff001fee21 = t565;
    *(uint64_t*)0x7fff001fee20 = v5455;

    // 0x14101f005: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t566;
    *(uint8_t*)0x7fff001fecee = t567;
    *(uint8_t*)0x7fff001feced = t568;
    *(uint8_t*)0x7fff001fecec = t569;
    *(uint8_t*)0x7fff001feceb = t570;
    *(uint8_t*)0x7fff001fecea = t571;
    *(uint8_t*)0x7fff001fece9 = t572;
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

    // 0x14101f0ad: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5875;

    // 0x14101f100: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5981;

    // 0x14101f144: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x2d;
    *(uint8_t*)0x7fff001fecc6 = 0x5e;
    *(uint8_t*)0x7fff001fecc5 = 0x1f;
    *(uint8_t*)0x7fff001fecc4 = 0x8f;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1b;
    *(uint8_t*)0x7fff001fecc1 = 0xd3;
    *(uint64_t*)0x7fff001fecc0 = v6056;

    // 0x14101f155: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6071;

    // 0x14101f161: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t573;
    *(uint8_t*)0x7fff001fecf6 = t574;
    *(uint8_t*)0x7fff001fecf5 = t575;
    *(uint8_t*)0x7fff001fecf4 = t576;
    *(uint8_t*)0x7fff001fecf3 = t577;
    *(uint8_t*)0x7fff001fecf2 = t578;
    *(uint8_t*)0x7fff001fecf1 = t579;
    *(uint64_t*)0x7fff001fecf0 = v6084;

    // 0x14101f16d: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v6097;

    // 0x14101f179: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t580;
    *(uint8_t*)0x7fff001fee2e = t581;
    *(uint8_t*)0x7fff001fee2d = t582;
    *(uint8_t*)0x7fff001fee2c = t583;
    *(uint8_t*)0x7fff001fee2b = t584;
    *(uint8_t*)0x7fff001fee2a = t585;
    *(uint8_t*)0x7fff001fee29 = t586;
    *(uint64_t*)0x7fff001fee28 = v6110;

    // 0x14101f185: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t587;
    *(uint8_t*)0x7fff001fedae = t588;
    *(uint8_t*)0x7fff001fedad = t589;
    *(uint8_t*)0x7fff001fedac = t590;
    *(uint8_t*)0x7fff001fedab = t591;
    *(uint8_t*)0x7fff001fedaa = t592;
    *(uint8_t*)0x7fff001feda9 = t593;
    *(uint64_t*)0x7fff001feda8 = v6123;

    // 0x14101f194: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t594;
    *(uint8_t*)0x7fff001fed9e = t595;
    *(uint8_t*)0x7fff001fed9d = t596;
    *(uint8_t*)0x7fff001fed9c = t597;
    *(uint8_t*)0x7fff001fed9b = t598;
    *(uint8_t*)0x7fff001fed9a = t599;
    *(uint8_t*)0x7fff001fed99 = t600;
    *(uint64_t*)0x7fff001fed98 = v6136;

    // 0x14101f1a3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6149;

    // 0x14101f1b2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t601;
    *(uint8_t*)0x7fff001fee06 = t602;
    *(uint8_t*)0x7fff001fee05 = t603;
    *(uint8_t*)0x7fff001fee04 = t604;
    *(uint8_t*)0x7fff001fee03 = t605;
    *(uint8_t*)0x7fff001fee02 = t606;
    *(uint8_t*)0x7fff001fee01 = t607;
    *(uint64_t*)0x7fff001fee00 = v6162;

    // 0x14101f1be: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6175;

    // 0x14101f1d1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6192;

    // 0x14101f1db: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6205;

    // 0x14101f1ed: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t608;
    *(uint8_t*)0x7fff001fed76 = t609;
    *(uint8_t*)0x7fff001fed75 = t610;
    *(uint8_t*)0x7fff001fed74 = t611;
    *(uint8_t*)0x7fff001fed73 = t612;
    *(uint8_t*)0x7fff001fed72 = t613;
    *(uint8_t*)0x7fff001fed71 = t614;
    *(uint64_t*)0x7fff001fed70 = v6236;

    // 0x14101f20a: mov ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t472;

    // 0x14101f225: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6314;

    // 0x14101f259: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t615;
    *(uint8_t*)0x7fff001feda6 = t616;
    *(uint8_t*)0x7fff001feda5 = t617;
    *(uint8_t*)0x7fff001feda4 = t618;
    *(uint8_t*)0x7fff001feda3 = t619;
    *(uint8_t*)0x7fff001feda2 = t620;
    *(uint8_t*)0x7fff001feda1 = t621;
    *(uint64_t*)0x7fff001feda0 = v6383;

    // 0x14101f285: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6449;

    // 0x14101f2b7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t622;
    *(uint8_t*)0x7fff001fee16 = t623;
    *(uint8_t*)0x7fff001fee15 = t624;
    *(uint8_t*)0x7fff001fee14 = t625;
    *(uint8_t*)0x7fff001fee13 = t626;
    *(uint8_t*)0x7fff001fee12 = t627;
    *(uint8_t*)0x7fff001fee11 = t628;
    *(uint64_t*)0x7fff001fee10 = v6514;

    // 0x14101f2c5: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x27;
    *(uint8_t*)0x7fff001fed16 = 0x44;
    *(uint8_t*)0x7fff001fed15 = 0xee;
    *(uint8_t*)0x7fff001fed14 = 0x4c;
    *(uint8_t*)0x7fff001fed13 = 0xea;
    *(uint8_t*)0x7fff001fed12 = 0xcb;
    *(uint8_t*)0x7fff001fed11 = 0x8f;
    *(uint64_t*)0x7fff001fed10 = v5969;

    // 0x14101f2e6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x50;
    *(uint8_t*)0x7fff001fedb6 = 0xc5;
    *(uint8_t*)0x7fff001fedb5 = 0x87;
    *(uint8_t*)0x7fff001fedb4 = 0x93;
    *(uint8_t*)0x7fff001fedb3 = 0x73;
    *(uint8_t*)0x7fff001fedb2 = 0xca;
    *(uint8_t*)0x7fff001fedb1 = 0x34;
    *(uint64_t*)0x7fff001fedb0 = v6563;

    // 0x14101f314: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t629;
    *(uint8_t*)0x7fff001fed0e = t630;
    *(uint8_t*)0x7fff001fed0d = t631;
    *(uint8_t*)0x7fff001fed0c = t632;
    *(uint8_t*)0x7fff001fed0b = t633;
    *(uint8_t*)0x7fff001fed0a = t634;
    *(uint8_t*)0x7fff001fed09 = t635;
    *(uint64_t*)0x7fff001fed08 = v6608;

    // 0x14101f339: mov ecx, r15d
    *(bytes<0>*)<sym> = t636;

    // 0x14101f33c: and ecx, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x14101f33f: add ecx, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x14101f341: lea r14d, [r15 + r9]
    *(bytes<0>*)<sym> = t639;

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
    *(bytes<0>*)<sym> = t640;

    // 0x14101f363: and r8d, ecx
    *(bytes<0>*)<sym> = t641;

    // 0x14101f374: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6768;

    // 0x14101f383: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6785;

    // 0x14101f391: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6813;

    // 0x14101f39d: mov esi, eax
    *(bytes<0>*)<sym> = t642;

    // 0x14101f39f: and esi, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x14101f3a1: and r12d, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x14101f3a4: and r14d, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x14101f3b5: mov edi, r9d
    *(bytes<0>*)<sym> = t646;

    // 0x14101f3b8: and edi, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x14101f3ba: add r9d, r15d
    *(bytes<0>*)<sym> = t648;

    // 0x14101f3c0: cmp esi, r12d
    *(bytes<0>*)<sym> = t649;

    // 0x14101f3c9: cmp r14d, r12d
    *(bytes<0>*)<sym> = t650;

    // 0x14101f3d0: add r9d, r13d
    *(bytes<0>*)<sym> = t651;

    // 0x14101f3d6: and r12d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x14101f3d9: sub r9d, r8d
    *(bytes<0>*)<sym> = t653;

    // 0x14101f3dc: sub r9d, esi
    *(bytes<0>*)<sym> = t654;

    // 0x14101f3e2: and ebx, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x14101f3e4: mov dword ptr [rbp - 0x10c], ebx
    *(uint8_t*)0x7fff001fed27 = t656;
    *(uint8_t*)0x7fff001fed26 = t657;
    *(uint8_t*)0x7fff001fed25 = t658;
    *(uint8_t*)0x7fff001fed24 = t659;
    *(uint32_t*)0x7fff001fed24 = v6970;

    // 0x14101f3ff: and r11d, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x14101f402: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t661;
    *(uint8_t*)0x7fff001fee2e = t662;
    *(uint8_t*)0x7fff001fee2d = t663;
    *(uint8_t*)0x7fff001fee2c = t664;
    *(uint8_t*)0x7fff001fee2b = t665;
    *(uint8_t*)0x7fff001fee2a = t666;
    *(uint8_t*)0x7fff001fee29 = t667;
    *(uint64_t*)0x7fff001fee28 = v7018;

    // 0x14101f413: cmp edi, r12d
    *(bytes<0>*)<sym> = t668;

    // 0x14101f431: mov qword ptr [rdi + rbx], r11
    *(uint8_t*)0x7fff001ff00f = t669;
    *(uint8_t*)0x7fff001ff00e = t670;
    *(uint8_t*)0x7fff001ff00d = t671;
    *(uint8_t*)0x7fff001ff00c = t672;
    *(uint8_t*)0x7fff001ff00b = t673;
    *(uint8_t*)0x7fff001ff00a = t674;
    *(uint8_t*)0x7fff001ff009 = t675;
    *(uint64_t*)0x7fff001ff008 = v7073;

    // 0x14101f435: add r15d, r13d
    *(bytes<0>*)<sym> = t676;

    // 0x14101f43a: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = t677;

    // 0x14101f445: and edi, r13d
    *(bytes<0>*)<sym> = t678;

    // 0x14101f448: or edi, eax
    *(bytes<0>*)<sym> = t679;

    // 0x14101f44c: cmp dword ptr [rbp - 0x10c], r12d
    *(bytes<0>*)<sym> = t680;

    // 0x14101f456: add r8d, esi
    *(bytes<0>*)<sym> = t681;

    // 0x14101f459: neg r8d
    *(bytes<0>*)<sym> = t682;

    // 0x14101f45e: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = t683;

    // 0x14101f468: and ebx, esi
    *(bytes<0>*)<sym> = t684;

    // 0x14101f46a: or ebx, eax
    *(bytes<0>*)<sym> = t685;

    // 0x14101f46c: add ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t686;

    // 0x14101f46f: add r14d, ecx
    *(bytes<0>*)<sym> = t687;

    // 0x14101f472: add r14d, edi
    *(bytes<0>*)<sym> = t688;

    // 0x14101f475: sub r14d, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x14101f4da: mov qword ptr [rdi], rax
    *(uint8_t*)0x7fff001fee47 = t690;
    *(uint8_t*)0x7fff001fee46 = t691;
    *(uint8_t*)0x7fff001fee45 = t692;
    *(uint8_t*)0x7fff001fee44 = t693;
    *(uint8_t*)0x7fff001fee43 = t694;
    *(uint8_t*)0x7fff001fee42 = t695;
    *(uint8_t*)0x7fff001fee41 = t696;
    *(uint64_t*)0x7fff001fee40 = v7360;

    // 0x14101f4dd: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t697;
    *(uint8_t*)0x7fff001fee4e = t698;
    *(uint8_t*)0x7fff001fee4d = t699;
    *(uint8_t*)0x7fff001fee4c = t700;
    *(uint8_t*)0x7fff001fee4b = t701;
    *(uint8_t*)0x7fff001fee4a = t702;
    *(uint8_t*)0x7fff001fee49 = t703;
    *(uint64_t*)0x7fff001fee48 = v7352;

    // 0x14101f507: mov qword ptr [rdi + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7409;

    // 0x14101f50b: mov qword ptr [rdi + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7390;

    // 0x14101f51f: cmp qword ptr [rbp - 0x148], 0
    *(bytes<0>*)<sym> = v5660;

    // 0x14101f531: and ecx, eax
    *(bytes<0>*)<sym> = t704;

    // 0x14101f57a: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x40;
    *(uint8_t*)0x7fff001fee2e = 0x41;
    *(uint8_t*)0x7fff001fee2d = 0x3;
    *(uint8_t*)0x7fff001fee2c = 0x10;
    *(uint8_t*)0x7fff001fee2b = 0x13;
    *(uint8_t*)0x7fff001fee2a = 0x48;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7531;

    // 0x14101f589: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t705;
    *(uint8_t*)0x7fff001fee06 = t706;
    *(uint8_t*)0x7fff001fee05 = t707;
    *(uint8_t*)0x7fff001fee04 = t708;
    *(uint8_t*)0x7fff001fee03 = t709;
    *(uint8_t*)0x7fff001fee02 = t710;
    *(uint8_t*)0x7fff001fee01 = t711;
    *(uint64_t*)0x7fff001fee00 = v7558;

    // 0x14101f594: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t712;
    *(uint8_t*)0x7fff001fed2e = t713;
    *(uint8_t*)0x7fff001fed2d = t714;
    *(uint8_t*)0x7fff001fed2c = t715;
    *(uint8_t*)0x7fff001fed2b = t716;
    *(uint8_t*)0x7fff001fed2a = t717;
    *(uint8_t*)0x7fff001fed29 = t718;
    *(uint64_t*)0x7fff001fed28 = v7579;

    // 0x14101f5a9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7612;

    // 0x14101f5e5: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7655;

    // 0x14101f604: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7690;

    // 0x14101f623: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7725;

    // 0x14101f635: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7756;

    // 0x14101f650: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7789;

    // 0x14101f65d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t719;
    *(uint8_t*)0x7fff001fed8e = t720;
    *(uint8_t*)0x7fff001fed8d = t721;
    *(uint8_t*)0x7fff001fed8c = t722;
    *(uint8_t*)0x7fff001fed8b = t723;
    *(uint8_t*)0x7fff001fed8a = t724;
    *(uint8_t*)0x7fff001fed89 = t725;
    *(uint64_t*)0x7fff001fed88 = v7811;

    // 0x14101f675: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t726;
    *(uint8_t*)0x7fff001fee76 = t727;
    *(uint8_t*)0x7fff001fee75 = t728;
    *(uint8_t*)0x7fff001fee74 = t729;
    *(uint8_t*)0x7fff001fee73 = t730;
    *(uint8_t*)0x7fff001fee72 = t731;
    *(uint8_t*)0x7fff001fee71 = t732;
    *(uint64_t*)0x7fff001fee70 = v7835;

    // 0x14101f696: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7868;

    // 0x14101f6c4: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t733;
    *(uint8_t*)0x7fff001fede6 = t734;
    *(uint8_t*)0x7fff001fede5 = t735;
    *(uint8_t*)0x7fff001fede4 = t736;
    *(uint8_t*)0x7fff001fede3 = t737;
    *(uint8_t*)0x7fff001fede2 = t738;
    *(uint8_t*)0x7fff001fede1 = t739;
    *(uint64_t*)0x7fff001fede0 = v7924;

    // 0x14101f6cf: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7951;

    // 0x14101f75f: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t740;
    *(uint8_t*)0x7fff001feece = t741;
    *(uint8_t*)0x7fff001feecd = t742;
    *(uint8_t*)0x7fff001feecc = t743;
    *(uint8_t*)0x7fff001feecb = t744;
    *(uint8_t*)0x7fff001feeca = t745;
    *(uint8_t*)0x7fff001feec9 = t746;
    *(uint64_t*)0x7fff001feec8 = v8094;

    // 0x14101f7b4: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t747;
    *(uint8_t*)0x7fff001fef2e = t748;
    *(uint8_t*)0x7fff001fef2d = t749;
    *(uint8_t*)0x7fff001fef2c = t750;
    *(uint8_t*)0x7fff001fef2b = t751;
    *(uint8_t*)0x7fff001fef2a = t752;
    *(uint8_t*)0x7fff001fef29 = t753;
    *(uint64_t*)0x7fff001fef28 = v8174;

    // 0x14101f7e7: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t754;
    *(uint8_t*)0x7fff001fef36 = t755;
    *(uint8_t*)0x7fff001fef35 = t756;
    *(uint8_t*)0x7fff001fef34 = t757;
    *(uint8_t*)0x7fff001fef33 = t758;
    *(uint8_t*)0x7fff001fef32 = t759;
    *(uint8_t*)0x7fff001fef31 = t760;
    *(uint64_t*)0x7fff001fef30 = v8269;

    // 0x14101f85a: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t761;
    *(uint8_t*)0x7fff001fef96 = t762;
    *(uint8_t*)0x7fff001fef95 = t763;
    *(uint8_t*)0x7fff001fef94 = t764;
    *(uint8_t*)0x7fff001fef93 = t765;
    *(uint8_t*)0x7fff001fef92 = t766;
    *(uint8_t*)0x7fff001fef91 = t767;
    *(uint64_t*)0x7fff001fef90 = v8375;

    // 0x14101f888: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8404;

    // 0x14101f890: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8417;

    // 0x14101f8c2: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v8493;

    // 0x14101f8f0: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8535;

    // 0x14101f8f8: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8516;

    // 0x14101f959: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t775;
    *(uint8_t*)0x7fff001fefde = t776;
    *(uint8_t*)0x7fff001fefdd = t777;
    *(uint8_t*)0x7fff001fefdc = t778;
    *(uint8_t*)0x7fff001fefdb = t779;
    *(uint8_t*)0x7fff001fefda = t780;
    *(uint8_t*)0x7fff001fefd9 = t781;
    *(uint64_t*)0x7fff001fefd8 = v8665;

    // 0x14101f975: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t782;
    *(uint8_t*)0x7fff001fefe6 = t783;
    *(uint8_t*)0x7fff001fefe5 = t784;
    *(uint8_t*)0x7fff001fefe4 = t785;
    *(uint8_t*)0x7fff001fefe3 = t786;
    *(uint8_t*)0x7fff001fefe2 = t787;
    *(uint8_t*)0x7fff001fefe1 = t788;
    *(uint64_t*)0x7fff001fefe0 = v8694;

    // 0x140465f28: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140465f2d;

    // 0x140465f35: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x140465f39;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;
```
