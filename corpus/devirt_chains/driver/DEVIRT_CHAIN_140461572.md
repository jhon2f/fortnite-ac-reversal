# Devirtualized pseudocode — chain driver_140461572

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140461572` |
| seed | `0x39566e0e3d224a20` |
| insns_emulated | `3716` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a86` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 980 |
| raw mem_writes | 6434 |
| stmts after lifting | 2262 |
| constant-only writes before fold | 997 |
| constant-only writes after fold  | 997 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 509 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.33 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a88
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2983)
    t2 = (v2991 * v2792)
    t3 = zext<?>(v2997)
    t4 = zext<?>(v3000)
    t5 = (v3008 >> 0x18)
    t6 = zext<?>(v3030)
    t7 = zext<?>(v3033)
    t8 = (v3041 >> 0x18)
    t9 = concat(0x0, (((~(v3072) & ~(v3076)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3080)
   t11 = zext<?>(v3089)
   t12 = (v3090 << 0x18)
   t13 = (v3001 | v3100)
   t14 = (v3114 >> 0x30)
   t15 = (v3123 >> 0x30)
   t16 = zext<?>(v3132)
   t17 = zext<?>(v3141)
   t18 = concat(0x0, (((~(v3158) & ~(v3162)) == 1) ? 0x1 : 0x0))
   t19 = concat(0x0, ((v3327 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3331)
   t21 = zext<?>(v3339)
   t22 = zext<?>(v3347)
   t23 = (v3348 << 0x30)
   t24 = (v3107 & v3363)
   t25 = (v3365 | v3356)
   t26 = (v3390 - v3372)
   t27 = (v3406 + v3398)
   t28 = (v3420 - v3372)
   t29 = (v3372 + v3416)
   t30 = (v3422 - v3416)
   t31 = zext<?>(v3469)
   t32 = (v3482 >> 0x17)
   t33 = zext<?>(v3577)
   t34 = zext<?>(v3582)
   t35 = zext<?>(v3590)
   t36 = zext<?>(v3600)
   t37 = zext<?>(v3621)
   t38 = zext<?>(v3630)
   t39 = (v3658 >> 0x18)
   t40 = zext<?>(v3669)
   t41 = zext<?>(v3672)
   t42 = concat(0x0, (((~(v3713) & ~(v3717)) == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v3765)
   t44 = zext<?>(v3776)
   t45 = zext<?>(v3785)
   t46 = (v3786 << 0x18)
   t47 = (v3719 | v3796)
   t48 = (v3854 >> 0x2f)
   t49 = zext<?>(v3872)
   t50 = (v3841 >> 0x30)
   t51 = zext<?>(v3916)
   t52 = zext<?>(v3997)
   t53 = concat(0x0, (((~(v4014) & ~(v4018)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4022)
   t55 = concat(0x0, ((v4043 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4047)
   t57 = zext<?>(v4055)
   t58 = zext<?>(v4118)
   t59 = zext<?>(v4143)
   t60 = (v4160 & v4162)
   t61 = (v4152 << 0x30)
   t62 = (v4164 | v4171)
   t63 = (v4187 ^ v4185)
   t64 = (v4191 * v4185)
   t65 = (v4202 >> 0x3c)
   t66 = (v4211 >> 0x20)
   t67 = (v4213 >> (zext<64>(extract<7:0>(v4204)) & 0x3f))
   t68 = (v4220 ^ v4198)
   t69 = (v4227 * v4185)
   t70 = (v4240 ^ v4238)
   t71 = (v4244 * v4238)
   t72 = (v4255 >> 0x3c)
   t73 = (v4264 >> 0x20)
   t74 = (v4266 >> (zext<64>(extract<7:0>(v4257)) & 0x3f))
   t75 = (v4273 ^ v4251)
   t76 = (v4280 * v4238)
   t77 = (v4287 ^ v4234)
   t78 = (v4298 ^ v4291)
   t79 = (v4309 ^ v4307)
   t80 = (v4313 * v4307)
   t81 = (v4324 >> 0x3c)
   t82 = (v4333 >> 0x20)
   t83 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t84 = (v4342 ^ v4320)
   t85 = (v4349 * v4307)
   t86 = (v4356 ^ v4234)
   t87 = (v4367 ^ v4360)
   t88 = (v4369 | v4300)
   t89 = concat(0x0, ((v4388 == 1) ? 0x1 : 0x0))
   t90 = (v4394 ^ v4392)
   t91 = (v4407 * v4392)
   t92 = (v4418 >> 0x3c)
   t93 = (v4427 >> 0x20)
   t94 = (v4429 >> (zext<64>(extract<7:0>(v4420)) & 0x3f))
   t95 = (v4436 ^ v4414)
   t96 = (v4443 * v4392)
   t97 = (v4450 ^ v4234)
   t98 = concat(0x0, ((v4469 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v4475)
  t100 = (v4483 * v4476)
  t101 = (v4517 - v4485)
  t102 = (v4533 + v4525)
  t103 = (v4557 - v4575)
  t104 = (v4579 - v4515)
  t105 = (v4565 + v4515)
  t106 = (v4595 + v4575)
  t107 = (v4690 ^ v4688)
  t108 = (v4692 * v4688)
  t109 = (v4703 >> 0x3c)
  t110 = (v4712 >> 0x20)
  t111 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
  t112 = (v4721 ^ v4699)
  t113 = (v4740 * v4688)
  t114 = (v4755 ^ v4751)
  t115 = (v4757 * v4751)
  t116 = (v4768 >> 0x3c)
  t117 = (v4777 >> 0x20)
  t118 = (v4779 >> (zext<64>(extract<7:0>(v4770)) & 0x3f))
  t119 = (v4747 ^ v4234)
  t120 = (v4786 ^ v4764)
  t121 = (v4813 * v4751)
  t122 = (v4826 ^ v4824)
  t123 = (v4828 * v4824)
  t124 = (v4839 >> 0x3c)
  t125 = (v4848 >> 0x20)
  t126 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
  t127 = (v4857 ^ v4835)
  t128 = (v4864 * v4824)
  t129 = (v4871 ^ v4820)
  t130 = (v4882 ^ v4875)
  t131 = (v4893 ^ v4891)
  t132 = (v4895 * v4891)
  t133 = (v4906 >> 0x3c)
  t134 = (v4915 >> 0x20)
  t135 = (v4917 >> (zext<64>(extract<7:0>(v4908)) & 0x3f))
  t136 = (v4924 ^ v4902)
  t137 = (v4931 * v4891)
  t138 = (v4938 ^ v4820)
  t139 = (v4951 ^ v4949)
  t140 = (v4953 * v4949)
  t141 = (v4964 >> 0x3c)
  t142 = (v4973 >> 0x20)
  t143 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
  t144 = (v4989 ^ v4942)
  t145 = (v4991 | v4884)
  t146 = (v4982 ^ v4960)
  t147 = (v5005 * v4949)
  t148 = (v5012 ^ v4820)
  t149 = (v5023 ^ v5016)
  t150 = (v5032 + v4800)
  t151 = (v5034 * v4489)
  t152 = (v5057 - v5042)
  t153 = (v5025 | v4998)
  t154 = concat(0x0, ((v5089 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v5095)
  t156 = (v5118 ^ v5116)
  t157 = (v5120 * v5116)
  t158 = (v5131 >> 0x3c)
  t159 = (v5140 >> 0x20)
  t160 = (v5142 >> (zext<64>(extract<7:0>(v5133)) & 0x3f))
  t161 = (v5149 ^ v5127)
  t162 = (v5156 * v5116)
  t163 = (v5163 ^ v4820)
  t164 = (v5080 + v5042)
  t165 = (v5193 - v5185)
  t166 = (v5203 + v5195)
  t167 = (v5205 * v5103)
  t168 = (v5255 + v5185)
  t169 = (v5497 - v5259)
  t170 = (v5616 - v5259)
  t171 = (v5634 + v5626)
  t172 = (v5669 ^ v5667)
  t173 = (v5671 * v5667)
  t174 = (v5682 >> 0x3c)
  t175 = (v5691 >> 0x20)
  t176 = (v5693 >> (zext<64>(extract<7:0>(v5684)) & 0x3f))
  t177 = (v5700 ^ v5678)
  t178 = (v5722 * v5667)
  t179 = (v5735 ^ v5733)
  t180 = (v5737 * v5733)
  t181 = (v5748 >> 0x3c)
  t182 = (v5757 >> 0x20)
  t183 = (v5759 >> (zext<64>(extract<7:0>(v5750)) & 0x3f))
  t184 = (v5766 ^ v5744)
  t185 = (v5773 * v5733)
  t186 = (v5780 ^ v5729)
  t187 = (v5791 ^ v5784)
  t188 = (v5802 ^ v5800)
  t189 = (v5804 * v5800)
  t190 = (v5815 >> 0x3c)
  t191 = (v5824 >> 0x20)
  t192 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
  t193 = (v5833 ^ v5811)
  t194 = (v5840 * v5800)
  t195 = (v5847 ^ v5729)
  t196 = (v5860 ^ v5858)
  t197 = (v5862 * v5858)
  t198 = (v5873 >> 0x3c)
  t199 = (v5882 >> 0x20)
  t200 = (v5884 >> (zext<64>(extract<7:0>(v5875)) & 0x3f))
  t201 = (v5898 ^ v5851)
  t202 = (v5900 | v5793)
  t203 = (v5891 ^ v5869)
  t204 = (v5914 * v5858)
  t205 = (v5921 ^ v5729)
  t206 = (v5932 ^ v5925)
  t207 = (v5975 - v5967)
  t208 = (v5934 | v5907)
  t209 = concat(0x0, ((v5994 == 1) ? 0x1 : 0x0))
  t210 = (v6011 ^ v6009)
  t211 = (v6013 * v6009)
  t212 = (v6024 >> 0x3c)
  t213 = (v6033 >> 0x20)
  t214 = (v6035 >> (zext<64>(extract<7:0>(v6026)) & 0x3f))
  t215 = (v6042 ^ v6020)
  t216 = (v6049 * v6009)
  t217 = (v6056 ^ v5729)
  t218 = (v6060 - v5259)
  t219 = (v6110 + v6102)
  t220 = (v5967 + v3164)
  t221 = (v6136 + v6128)
  t222 = (v6169 * v6171)
  t223 = (v6173 - v6177)
  t224 = (v6179 * v4476)
  t225 = (v6187 + v6177)
  t226 = -(v6191)
  t227 = (v6243 * v6171)
  t228 = (v6247 - v6191)
  t229 = (v6251 - v6239)
  t230 = (v6267 * v6245)
  t231 = (v6245 - v6191)
  t232 = (v6273 - v6239)
  t233 = (v6269 - v6191)
  t234 = (v6289 - v6239)
  t235 = (v6239 + v6191)
  t236 = (v6259 * v6313)
  t237 = (v6281 - v6315)
  t238 = (v6297 - v6315)
  t239 = (v6305 + v6315)
  t240 = (v6494 | v6447)
  t241 = (v6510 * v6503)
  t242 = (v6516 + v6512)
  t243 = (v6518 * v4753)
  t244 = (v6530 * v2792)
  t245 = (v6532 * v6503)
  t246 = (v6536 + v2993)
  t247 = zext<?>(v6552)
  t248 = zext<?>(v6560)
  t249 = (v6575 - v6573)
  t250 = (v6577 * v6463)
  t251 = (v6585 + v6573)
  t252 = zext<?>(v6610)
  t253 = zext<?>(v6613)
  t254 = zext<?>(v6621)
  t255 = (v6636 >> 0x19)
  t256 = zext<?>(v6645)
  t257 = zext<?>(v6648)
  t258 = zext<?>(v6665)
  t259 = zext<?>(v6668)
  t260 = concat(0x0, (((~(v6702) & ~(v6706)) == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v6720)
  t262 = zext<?>(v6736)
  t263 = zext<?>(v6745)
  t264 = (v6737 << 0x19)
  t265 = (v6767 >> 0x32)
  t266 = zext<?>(v6796)
  t267 = concat(0x0, (((~(v6868) & ~(v6872)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v6937)
  t269 = zext<?>(v6946)
  t270 = concat(0x0, ((v6967 == 1) ? 0x1 : 0x0))
  t271 = zext<?>(v6971)
  t272 = zext<?>(v6979)
  t273 = zext<?>(v6987)
  t274 = zext<?>(v6996)
  t275 = zext<?>(v7013)
  t276 = (v7022 & v6760)
  t277 = (v7014 << 0x32)
  t278 = (v7024 | v7031)
  t279 = (v7045 - v7038)
  t280 = (v7047 * v7055)
  t281 = (v7057 + v7038)
  t282 = -(v7082)
  t283 = -(v7080)
  t284 = (v7128 | v5067)
  t285 = (v7130 * v7118)
  t286 = (v7141 - v7137)
  t287 = (v7151 * v7159)
  t288 = (v7118 - v7137)
  t289 = (v7165 - v7161)
  t290 = (v7181 - v7161)
  t291 = (v7189 - v7161)
  t292 = (v7197 - v7161)
  t293 = (v7137 + v7080)
  t294 = (v7229 + v7161)
  t295 = (v7354 - v7356)
  t296 = (v7358 * v7055)
  t297 = (v7366 + v7356)
  t298 = (v7389 * v7126)
  t299 = (v7395 * v7126)
  t300 = (v7401 * v7403)
  t301 = (v7403 - v7080)
  t302 = (v7126 * v7411)
  t303 = (v7084 - v7419)
  t304 = (v7405 + v7423)
  t305 = (v7411 - v7419)
  t306 = (v7455 - v7451)
  t307 = (v7441 - v7451)
  t308 = (v7471 * v7159)
  t309 = (v7463 - v7479)
  t310 = (v7419 + v7409)
  t311 = (v7495 + v7451)
  t312 = (v7503 + v7479)
  t313 = (v7542 + v5167)
  t314 = (v7550 * v7159)
  t315 = (v7540 - v7558)
  t316 = (v7580 + v7572)
  t317 = (v7594 + v7572)
  t318 = (v7614 + v7612)
  t319 = (v7642 + v7634)
  t320 = (v7572 + v6060)
  t321 = (v7690 + v7682)
  t322 = (v7716 + v7708)
  t323 = (v7564 + v4793)
  t324 = (v7770 + v7397)
  t325 = (v7397 - v7780)
  t326 = (v7792 + v7784)
  t327 = (v7794 * v7159)
  t328 = (v7784 - v7802)
  t329 = (v7814 + v7806)
  t330 = (v7836 + v7828)
  t331 = (v7858 + v7850)
  t332 = (v7880 + v7872)
  t333 = (v7391 + v2805)
  t334 = (v7894 + v7780)
  t335 = (v7902 + v7802)
  t336 = (v7950 + v7942)
  t337 = (v7952 + v6150)
  t338 = (v8136 * v8134)
  t339 = (v8142 >> 0x20)
  t340 = (v8151 >> 0x3c)
  t341 = (v8144 >> (zext<64>(extract<7:0>(v8153)) & 0x3f))
  t342 = (v8160 ^ v8138)
  t343 = (v8169 * v8134)
  t344 = (v8176 ^ v8130)
  t345 = (v8132 << 0x30)
  t346 = (v8187 | v8026)
  t347 = (v8201 * v8180)
  t348 = -(v8203)
  t349 = (v8219 * v8180)
  t350 = (v8225 ^ v8130)
  t351 = (v8227 ^ v8221)
  t352 = (v8241 * v8180)
  t353 = (v8247 - v8243)
  t354 = extract<63:56>(v2048)
  t355 = extract<55:48>(v2048)
  t356 = extract<47:40>(v2048)
  t357 = extract<39:32>(v2048)
  t358 = extract<31:24>(v2048)
  t359 = extract<23:16>(v2048)
  t360 = extract<15:8>(v2048)
  t361 = extract<63:56>(v2050)
  t362 = extract<55:48>(v2050)
  t363 = extract<47:40>(v2050)
  t364 = extract<39:32>(v2050)
  t365 = extract<31:24>(v2050)
  t366 = extract<23:16>(v2050)
  t367 = extract<15:8>(v2050)
  t368 = extract<63:56>(v2054)
  t369 = extract<55:48>(v2054)
  t370 = extract<47:40>(v2054)
  t371 = extract<39:32>(v2054)
  t372 = extract<31:24>(v2054)
  t373 = extract<23:16>(v2054)
  t374 = extract<15:8>(v2054)
  t375 = extract<63:56>(v2058)
  t376 = extract<55:48>(v2058)
  t377 = extract<47:40>(v2058)
  t378 = extract<39:32>(v2058)
  t379 = extract<31:24>(v2058)
  t380 = extract<23:16>(v2058)
  t381 = extract<15:8>(v2058)
  t382 = extract<63:56>(v2056)
  t383 = extract<55:48>(v2056)
  t384 = extract<47:40>(v2056)
  t385 = extract<39:32>(v2056)
  t386 = extract<31:24>(v2056)
  t387 = extract<23:16>(v2056)
  t388 = extract<15:8>(v2056)
  t389 = extract<63:56>(v2051)
  t390 = extract<55:48>(v2051)
  t391 = extract<47:40>(v2051)
  t392 = extract<39:32>(v2051)
  t393 = extract<31:24>(v2051)
  t394 = extract<23:16>(v2051)
  t395 = extract<15:8>(v2051)
  t396 = extract<63:56>(v2053)
  t397 = extract<55:48>(v2053)
  t398 = extract<47:40>(v2053)
  t399 = extract<39:32>(v2053)
  t400 = extract<31:24>(v2053)
  t401 = extract<23:16>(v2053)
  t402 = extract<15:8>(v2053)
  t403 = extract<63:56>(v2055)
  t404 = extract<55:48>(v2055)
  t405 = extract<47:40>(v2055)
  t406 = extract<39:32>(v2055)
  t407 = extract<31:24>(v2055)
  t408 = extract<23:16>(v2055)
  t409 = extract<15:8>(v2055)
  t410 = extract<63:56>(v2057)
  t411 = extract<55:48>(v2057)
  t412 = extract<47:40>(v2057)
  t413 = extract<39:32>(v2057)
  t414 = extract<31:24>(v2057)
  t415 = extract<23:16>(v2057)
  t416 = extract<15:8>(v2057)
  t417 = extract<63:56>(v2403)
  t418 = extract<55:48>(v2403)
  t419 = extract<47:40>(v2403)
  t420 = extract<39:32>(v2403)
  t421 = extract<31:24>(v2403)
  t422 = extract<23:16>(v2403)
  t423 = extract<15:8>(v2403)
  t424 = extract<63:56>(v2059)
  t425 = extract<55:48>(v2059)
  t426 = extract<47:40>(v2059)
  t427 = extract<39:32>(v2059)
  t428 = extract<31:24>(v2059)
  t429 = extract<23:16>(v2059)
  t430 = extract<15:8>(v2059)
  t431 = extract<63:56>(v2049)
  t432 = extract<55:48>(v2049)
  t433 = extract<47:40>(v2049)
  t434 = extract<39:32>(v2049)
  t435 = extract<31:24>(v2049)
  t436 = extract<23:16>(v2049)
  t437 = extract<15:8>(v2049)
  t438 = extract<63:56>(v2792)
  t439 = extract<55:48>(v2792)
  t440 = extract<47:40>(v2792)
  t441 = extract<39:32>(v2792)
  t442 = extract<31:24>(v2792)
  t443 = extract<23:16>(v2792)
  t444 = extract<15:8>(v2792)
  t445 = (extract<31:0>(v2807) & 0xffffff)
  t446 = extract<31:0>((v2993 + v2981))
  t447 = (v2997 & 0xffffff)
  t448 = extract<63:56>(v2981)
  t449 = extract<55:48>(v2981)
  t450 = extract<47:40>(v2981)
  t451 = extract<39:32>(v2981)
  t452 = extract<31:24>(v2981)
  t453 = extract<23:16>(v2981)
  t454 = extract<15:8>(v2981)
  t455 = extract<31:0>(v3023)
  t456 = (v3030 & 0xffffff)
  t457 = extract<63:56>(v2993)
  t458 = extract<55:48>(v2993)
  t459 = extract<47:40>(v2993)
  t460 = extract<39:32>(v2993)
  t461 = extract<31:24>(v2993)
  t462 = extract<23:16>(v2993)
  t463 = extract<15:8>(v2993)
  t464 = (v2983 - v3000)
  t465 = (extract<31:0>(v3056) + extract<31:0>(v3078))
  t466 = (extract<31:0>(v3023) + v3080)
  t467 = (extract<31:0>(v3125) + extract<31:0>(v3116))
  t468 = (v3089 & 0xffffff)
  t469 = (v3033 - v3141)
  t470 = extract<63:56>(v3177)
  t471 = extract<55:48>(v3177)
  t472 = extract<47:40>(v3177)
  t473 = extract<39:32>(v3177)
  t474 = extract<31:24>(v3177)
  t475 = extract<23:16>(v3177)
  t476 = extract<15:8>(v3177)
  t477 = extract<63:56>(v3190)
  t478 = extract<55:48>(v3190)
  t479 = extract<47:40>(v3190)
  t480 = extract<39:32>(v3190)
  t481 = extract<31:24>(v3190)
  t482 = extract<23:16>(v3190)
  t483 = extract<15:8>(v3190)
  t484 = extract<63:56>(v3205)
  t485 = extract<55:48>(v3205)
  t486 = extract<47:40>(v3205)
  t487 = extract<39:32>(v3205)
  t488 = extract<31:24>(v3205)
  t489 = extract<23:16>(v3205)
  t490 = extract<15:8>(v3205)
  t491 = extract<63:56>(v3231)
  t492 = extract<55:48>(v3231)
  t493 = extract<47:40>(v3231)
  t494 = extract<39:32>(v3231)
  t495 = extract<31:24>(v3231)
  t496 = extract<23:16>(v3231)
  t497 = extract<15:8>(v3231)
  t498 = extract<63:56>(v3259)
  t499 = extract<55:48>(v3259)
  t500 = extract<47:40>(v3259)
  t501 = extract<39:32>(v3259)
  t502 = extract<31:24>(v3259)
  t503 = extract<23:16>(v3259)
  t504 = extract<15:8>(v3259)
  t505 = extract<63:56>(v3272)
  t506 = extract<55:48>(v3272)
  t507 = extract<47:40>(v3272)
  t508 = extract<39:32>(v3272)
  t509 = extract<31:24>(v3272)
  t510 = extract<23:16>(v3272)
  t511 = extract<15:8>(v3272)
  t512 = extract<63:56>(v3285)
  t513 = extract<55:48>(v3285)
  t514 = extract<47:40>(v3285)
  t515 = extract<39:32>(v3285)
  t516 = extract<31:24>(v3285)
  t517 = extract<23:16>(v3285)
  t518 = extract<15:8>(v3285)
  t519 = (v3080 & 0xffffff)
  t520 = (extract<31:0>(v3329) & extract<31:0>(v3078))
  t521 = (v3331 | extract<31:0>(v3313))
  t522 = (v3339 + v3132)
  t523 = extract<31:0>(v3257)
  t524 = (v3577 & 0xffffff)
  t525 = (v3469 & 0xffffff)
  t526 = (v3469 + 0x400)
  t527 = (v3621 & 0xffffff)
  t528 = extract<31:0>(v3662)
  t529 = (v3669 & 0xffffff)
  t530 = extract<31:24>(v3672)
  t531 = extract<23:16>(v3672)
  t532 = extract<15:8>(v3672)
  t533 = (v3600 - v3630)
  t534 = (0x600000 + v3765)
  t535 = (v3776 + extract<31:0>(v3721))
  t536 = extract<63:56>(v3803)
  t537 = extract<55:48>(v3803)
  t538 = extract<47:40>(v3803)
  t539 = extract<39:32>(v3803)
  t540 = extract<31:24>(v3803)
  t541 = extract<23:16>(v3803)
  t542 = extract<15:8>(v3803)
  t543 = extract<63:56>(v3660)
  t544 = extract<55:48>(v3660)
  t545 = extract<47:40>(v3660)
  t546 = extract<39:32>(v3660)
  t547 = extract<31:24>(v3660)
  t548 = extract<23:16>(v3660)
  t549 = extract<15:8>(v3660)
  t550 = (v3785 & 0xffffff)
  t551 = (v3765 & 0xffffff)
  t552 = (v3997 - v3872)
  t553 = (0x600000 + extract<31:0>(v3721))
  t554 = (v4022 & 0xffffff)
  t555 = (extract<31:0>(v4045) & extract<31:0>(v3721))
  t556 = (v4047 | extract<31:0>(v4020))
  t557 = extract<31:0>(v3880)
  t558 = (v4118 + v4055)
  t559 = extract<63:56>(v4311)
  t560 = extract<55:48>(v4311)
  t561 = extract<47:40>(v4311)
  t562 = extract<39:32>(v4311)
  t563 = extract<31:24>(v4311)
  t564 = extract<23:16>(v4311)
  t565 = extract<15:8>(v4311)
  t566 = (v4454 - v4461)
  t567 = (extract<31:0>(v4473) & extract<31:0>(v4390))
  t568 = extract<63:56>(v4476)
  t569 = extract<55:48>(v4476)
  t570 = extract<47:40>(v4476)
  t571 = extract<39:32>(v4476)
  t572 = extract<31:24>(v4475)
  t573 = extract<23:16>(v4475)
  t574 = extract<15:8>(v4475)
  t575 = extract<63:56>(v4615)
  t576 = extract<55:48>(v4615)
  t577 = extract<47:40>(v4615)
  t578 = extract<39:32>(v4615)
  t579 = extract<31:24>(v4615)
  t580 = extract<23:16>(v4615)
  t581 = extract<15:8>(v4615)
  t582 = extract<63:56>(v4793)
  t583 = extract<55:48>(v4793)
  t584 = extract<47:40>(v4793)
  t585 = extract<39:32>(v4793)
  t586 = extract<31:24>(v4793)
  t587 = extract<23:16>(v4793)
  t588 = extract<15:8>(v4793)
  t589 = (extract<31:0>(v5093) & 0x1)
  t590 = extract<63:56>(v5096)
  t591 = extract<55:48>(v5096)
  t592 = extract<47:40>(v5096)
  t593 = extract<39:32>(v5096)
  t594 = extract<31:24>(v5095)
  t595 = extract<23:16>(v5095)
  t596 = extract<15:8>(v5095)
  t597 = extract<63:56>(v5167)
  t598 = extract<55:48>(v5167)
  t599 = extract<47:40>(v5167)
  t600 = extract<39:32>(v5167)
  t601 = extract<31:24>(v5167)
  t602 = extract<23:16>(v5167)
  t603 = extract<15:8>(v5167)
  t604 = extract<63:56>(v6060)
  t605 = extract<55:48>(v6060)
  t606 = extract<47:40>(v6060)
  t607 = extract<39:32>(v6060)
  t608 = extract<31:24>(v6060)
  t609 = extract<23:16>(v6060)
  t610 = extract<15:8>(v6060)
  t611 = extract<63:56>(v6150)
  t612 = extract<55:48>(v6150)
  t613 = extract<47:40>(v6150)
  t614 = extract<39:32>(v6150)
  t615 = extract<31:24>(v6150)
  t616 = extract<23:16>(v6150)
  t617 = extract<15:8>(v6150)
  t618 = extract<63:56>(v6456)
  t619 = extract<55:48>(v6456)
  t620 = extract<47:40>(v6456)
  t621 = extract<39:32>(v6456)
  t622 = extract<31:0>(v6550)
  t623 = extract<63:56>(v6589)
  t624 = extract<55:48>(v6589)
  t625 = extract<47:40>(v6589)
  t626 = extract<39:32>(v6589)
  t627 = extract<31:24>(v6589)
  t628 = extract<23:16>(v6589)
  t629 = extract<15:8>(v6589)
  t630 = (v6610 & 0x1ffffff)
  t631 = (v6560 & 0x1ffffff)
  t632 = extract<31:0>(v6638)
  t633 = (v6645 & 0x1ffffff)
  t634 = -(v6621)
  t635 = (v6665 & 0x1ffffff)
  t636 = -(extract<31:0>(v6708))
  t637 = (0x1ffffff & v6736)
  t638 = extract<63:56>(v6769)
  t639 = extract<55:48>(v6769)
  t640 = extract<47:40>(v6769)
  t641 = extract<39:32>(v6769)
  t642 = extract<31:24>(v6769)
  t643 = extract<23:16>(v6769)
  t644 = extract<15:8>(v6769)
  t645 = extract<31:0>(v6769)
  t646 = (v6745 - v6720)
  t647 = extract<63:56>(v6876)
  t648 = extract<55:48>(v6876)
  t649 = extract<47:40>(v6876)
  t650 = extract<39:32>(v6876)
  t651 = extract<31:24>(v6876)
  t652 = extract<23:16>(v6876)
  t653 = extract<15:8>(v6876)
  t654 = extract<63:56>(v6419)
  t655 = extract<55:48>(v6419)
  t656 = extract<47:40>(v6419)
  t657 = extract<39:32>(v6419)
  t658 = extract<31:24>(v6419)
  t659 = extract<23:16>(v6419)
  t660 = extract<15:8>(v6419)
  t661 = extract<63:56>(v6900)
  t662 = extract<55:48>(v6900)
  t663 = extract<47:40>(v6900)
  t664 = extract<39:32>(v6900)
  t665 = extract<31:24>(v6900)
  t666 = extract<23:16>(v6900)
  t667 = extract<15:8>(v6900)
  t668 = extract<63:56>(v6526)
  t669 = extract<55:48>(v6526)
  t670 = extract<47:40>(v6526)
  t671 = extract<39:32>(v6526)
  t672 = extract<31:24>(v6526)
  t673 = extract<23:16>(v6526)
  t674 = extract<15:8>(v6526)
  t675 = extract<63:56>(v6540)
  t676 = extract<55:48>(v6540)
  t677 = extract<47:40>(v6540)
  t678 = extract<39:32>(v6540)
  t679 = extract<31:24>(v6540)
  t680 = extract<23:16>(v6540)
  t681 = extract<15:8>(v6540)
  t682 = (v6668 + extract<31:0>(v6708))
  t683 = -(v6937)
  t684 = (v6946 & 0x1ffffff)
  t685 = (extract<31:0>(v6969) & extract<31:0>(v6708))
  t686 = (v6971 | extract<31:0>(v6924))
  t687 = (v6979 + v6796)
  t688 = (v6996 - v6987)
  t689 = extract<63:56>(v7061)
  t690 = extract<55:48>(v7061)
  t691 = extract<47:40>(v7061)
  t692 = extract<39:32>(v7061)
  t693 = extract<31:24>(v7061)
  t694 = extract<23:16>(v7061)
  t695 = extract<15:8>(v7061)
  t696 = extract<63:56>(v7335)
  t697 = extract<55:48>(v7335)
  t698 = extract<47:40>(v7335)
  t699 = extract<39:32>(v7335)
  t700 = extract<31:24>(v7335)
  t701 = extract<23:16>(v7335)
  t702 = extract<15:8>(v7335)
  t703 = extract<63:56>(v7370)
  t704 = extract<55:48>(v7370)
  t705 = extract<47:40>(v7370)
  t706 = extract<39:32>(v7370)
  t707 = extract<31:24>(v7370)
  t708 = extract<23:16>(v7370)
  t709 = extract<15:8>(v7370)
  t710 = extract<63:56>(v7519)
  t711 = extract<55:48>(v7519)
  t712 = extract<47:40>(v7519)
  t713 = extract<39:32>(v7519)
  t714 = extract<31:24>(v7519)
  t715 = extract<23:16>(v7519)
  t716 = extract<15:8>(v7519)
  t717 = extract<63:56>(v7732)
  t718 = extract<55:48>(v7732)
  t719 = extract<47:40>(v7732)
  t720 = extract<39:32>(v7732)
  t721 = extract<31:24>(v7732)
  t722 = extract<23:16>(v7732)
  t723 = extract<15:8>(v7732)
  t724 = extract<63:56>(v7751)
  t725 = extract<55:48>(v7751)
  t726 = extract<47:40>(v7751)
  t727 = extract<39:32>(v7751)
  t728 = extract<31:24>(v7751)
  t729 = extract<23:16>(v7751)
  t730 = extract<15:8>(v7751)
  t731 = extract<63:56>(v8008)
  t732 = extract<55:48>(v8008)
  t733 = extract<47:40>(v8008)
  t734 = extract<39:32>(v8008)
  t735 = extract<31:24>(v8008)
  t736 = extract<23:16>(v8008)
  t737 = extract<15:8>(v8008)
  t738 = extract<63:56>(v8016)
  t739 = extract<55:48>(v8016)
  t740 = extract<47:40>(v8016)
  t741 = extract<39:32>(v8016)
  t742 = extract<31:24>(v8016)
  t743 = extract<23:16>(v8016)
  t744 = extract<15:8>(v8016)
  t745 = extract<63:56>(v8048)
  t746 = extract<55:48>(v8048)
  t747 = extract<47:40>(v8048)
  t748 = extract<39:32>(v8048)
  t749 = extract<31:24>(v8048)
  t750 = extract<23:16>(v8048)
  t751 = extract<15:8>(v8048)
  t752 = extract<63:56>(v8046)
  t753 = extract<55:48>(v8046)
  t754 = extract<47:40>(v8046)
  t755 = extract<39:32>(v8046)
  t756 = extract<31:24>(v8046)
  t757 = extract<23:16>(v8046)
  t758 = extract<15:8>(v8046)
  t759 = extract<7:0>(v8194)
  t760 = (0x2 * extract<7:0>(v8194))
  t761 = (0x3 * extract<7:0>(v8194))
  t762 = (0x4 * extract<7:0>(v8194))
  t763 = (0x5 * extract<7:0>(v8194))
  t764 = (0x6 * extract<7:0>(v8194))
  t765 = (0x7 * extract<7:0>(v8194))
  t766 = (0x8 * extract<7:0>(v8194))
  t767 = (0x9 * extract<7:0>(v8194))
  t768 = (0xa * extract<7:0>(v8194))
  t769 = (0xb * extract<7:0>(v8194))
  t770 = (0xc * extract<7:0>(v8194))
  t771 = (0xd * extract<7:0>(v8194))
  t772 = (0xe * extract<7:0>(v8194))
  t773 = (0xf * extract<7:0>(v8194))
  t774 = (0x10 * extract<7:0>(v8194))
  t775 = (0x11 * extract<7:0>(v8194))
  t776 = (0x12 * extract<7:0>(v8194))
  t777 = (0x13 * extract<7:0>(v8194))
  t778 = (0x14 * extract<7:0>(v8194))
  t779 = (0x15 * extract<7:0>(v8194))
  t780 = (0x16 * extract<7:0>(v8194))
  t781 = (0x17 * extract<7:0>(v8194))
  t782 = (0x18 * extract<7:0>(v8194))
  t783 = (0x19 * extract<7:0>(v8194))
  t784 = (0x1a * extract<7:0>(v8194))
  t785 = (0x1b * extract<7:0>(v8194))
  t786 = (0x1c * extract<7:0>(v8194))
  t787 = (0x1d * extract<7:0>(v8194))
  t788 = (0x1e * extract<7:0>(v8194))
  t789 = (0x1f * extract<7:0>(v8194))
  t790 = (0x20 * extract<7:0>(v8194))
  t791 = (0x21 * extract<7:0>(v8194))
  t792 = (0x22 * extract<7:0>(v8194))
  t793 = (0x23 * extract<7:0>(v8194))
  t794 = (0x24 * extract<7:0>(v8194))
  t795 = (0x25 * extract<7:0>(v8194))
  t796 = (0x26 * extract<7:0>(v8194))
  t797 = (0x27 * extract<7:0>(v8194))
  t798 = (0x28 * extract<7:0>(v8194))
  t799 = (0x29 * extract<7:0>(v8194))
  t800 = (0x2a * extract<7:0>(v8194))
  t801 = (0x2b * extract<7:0>(v8194))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141fb0d24: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142bf9310: mov rbp, rsp
    rbp = v2770;

    // 0x142bf931a: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x142bf9329: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x142bf9331: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142bf9339: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142bf9392: or rdx, r13
    rdx = v2848;

    // 0x142bf93be: add rcx, rax
    rcx = v2928;

    // 0x142bf93c7: mov rdx, rdi
    rdx = v2807;

    // 0x142bf93ca: and edi, r10d
    rdi = t1;

    // 0x142bf93d7: imul r9, r8
    r9 = t2;

    // 0x142bf93db: lea eax, [r9 + rdx]
    rax = t3;

    // 0x142bf93df: and eax, r10d
    rax = t4;

    // 0x142bf93e2: mov r8, rdx
    r8 = v2981;

    // 0x142bf93e5: mov r11, rdx
    r11 = v2981;

    // 0x142bf93ef: shr r8, 0x18
    r8 = t5;

    // 0x142bf93f3: mov ebx, r8d
    rbx = t6;

    // 0x142bf93f6: and ebx, r10d
    rbx = t7;

    // 0x142bf93f9: mov rsi, r9
    rsi = v2993;

    // 0x142bf93fc: mov r14, r9
    r14 = v2993;

    // 0x142bf9406: shr rsi, 0x18
    rsi = t8;

    // 0x142bf940e: seta dl
    rdx = t9;

    // 0x142bf9411: add esi, edx
    rsi = t10;

    // 0x142bf9413: add r8d, esi
    r8 = t11;

    // 0x142bf9416: mov r9d, r8d
    r9 = t11;

    // 0x142bf9419: shl r8, 0x18
    r8 = t12;

    // 0x142bf941d: or rax, r8
    rax = t13;

    // 0x142bf9420: mov r8, r11
    r8 = v3010;

    // 0x142bf9423: shr r8, 0x30
    r8 = t14;

    // 0x142bf9427: mov rdi, r14
    rdi = v3043;

    // 0x142bf942a: shr rdi, 0x30
    rdi = t15;

    // 0x142bf942e: add edi, r8d
    rdi = t16;

    // 0x142bf9431: and r9d, r10d
    r9 = t17;

    // 0x142bf943a: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x142bf9442: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x142bf944e: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x142bf945c: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x142bf9468: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x142bf9474: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x142bf9483: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x142bf9492: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x142bf949a: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x142bf94a6: mov r9, qword ptr [r12 + 0x150]
    r9 = v2403;

    // 0x142bf94b5: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x142bf94d6: seta r8b
    r8 = t18;

    // 0x142bf94e2: sete cl
    rcx = t19;

    // 0x142bf94e5: and ecx, edx
    rcx = t20;

    // 0x142bf94e7: or ecx, r8d
    rcx = t21;

    // 0x142bf94ea: add ecx, edi
    rcx = t22;

    // 0x142bf94ec: shl rcx, 0x30
    rcx = t23;

    // 0x142bf94fa: and rax, rdx
    rax = t24;

    // 0x142bf94fd: or rax, rcx
    rax = t25;

    // 0x142bf950a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2809;

    // 0x142bf9514: sub rcx, rax
    rcx = t26;

    // 0x142bf9521: add rdx, rcx
    rdx = t27;

    // 0x142bf9524: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3408;

    // 0x142bf9530: sub rcx, rax
    rcx = t28;

    // 0x142bf9533: add rax, rdx
    rax = t29;

    // 0x142bf9536: sub rcx, rdx
    rcx = t30;

    // 0x142bf9548: lea edx, [rcx + r11]
    rdx = t31;

    // 0x142bf954c: mov esi, edx
    rsi = t31;

    // 0x142bf954e: sub edx, eax
    rdx = t31;

    // 0x142bf9550: mov r9, r11
    r9 = v3257;

    // 0x142bf9553: shr r9, 0x17
    r9 = t32;

    // 0x142bf9557: mov rax, rcx
    rax = v3450;

    // 0x142bf9594: mov edi, r11d
    rdi = t33;

    // 0x142bf959c: and edi, eax
    rdi = t34;

    // 0x142bf959e: and esi, eax
    rsi = t35;

    // 0x142bf95a0: mov ebx, edx
    rbx = t31;

    // 0x142bf95a2: and ebx, eax
    rbx = t36;

    // 0x142bf95a4: mov r15, r14
    r15 = v3203;

    // 0x142bf95ab: add edx, r15d
    rdx = t37;

    // 0x142bf95ae: and edx, eax
    rdx = t38;

    // 0x142bf95b6: mov r10, rdx
    r10 = v3631;

    // 0x142bf95bd: mov rdx, rcx
    rdx = v3450;

    // 0x142bf95c4: mov rax, r11
    rax = v3257;

    // 0x142bf95c7: mov r13, r11
    r13 = v3257;

    // 0x142bf95ca: shr rax, 0x18
    rax = t39;

    // 0x142bf95ce: mov r11d, eax
    r11 = t40;

    // 0x142bf95d1: and r11d, r8d
    r11 = t41;

    // 0x142bf95e7: mov rdi, r10
    rdi = v3640;

    // 0x142bf95ea: seta r11b
    r11 = t42;

    // 0x142bf9604: add eax, edx
    rax = t43;

    // 0x142bf9606: lea r10d, [rax + r8]
    r10 = t43;

    // 0x142bf960a: add esi, r10d
    rsi = t44;

    // 0x142bf960d: add esi, r11d
    rsi = t45;

    // 0x142bf9610: mov ebx, esi
    rbx = t45;

    // 0x142bf9612: shl rsi, 0x18
    rsi = t46;

    // 0x142bf9616: or rdi, rsi
    rdi = t47;

    // 0x142bf9624: mov r14, rcx
    r14 = v3450;

    // 0x142bf962b: mov rsi, r13
    rsi = v3660;

    // 0x142bf9635: mov rdi, r13
    rdi = v3660;

    // 0x142bf9638: shr rdi, 0x2f
    rdi = t48;

    // 0x142bf9645: and ebx, r13d
    rbx = t49;

    // 0x142bf9648: shr rsi, 0x30
    rsi = t50;

    // 0x142bf964c: mov r14, rcx
    r14 = v3450;

    // 0x142bf965a: mov r12, qword ptr [rbp - 0x20]
    r12 = v3203;

    // 0x142bf9662: and r10d, r13d
    r10 = t51;

    // 0x142bf9684: sub eax, r9d
    rax = t43;

    // 0x142bf9687: add eax, r8d
    rax = t43;

    // 0x142bf968f: and eax, ecx
    rax = t52;

    // 0x142bf9695: seta dl
    rdx = t53;

    // 0x142bf9698: add r15d, r11d
    r15 = t54;

    // 0x142bf96a4: sete cl
    rcx = t55;

    // 0x142bf96a7: and ecx, r11d
    rcx = t56;

    // 0x142bf96aa: or ecx, edx
    rcx = t57;

    // 0x142bf96c7: add r12d, esi
    r12 = t58;

    // 0x142bf96ca: add r12d, r14d
    r12 = t58;

    // 0x142bf96cd: add r12d, r13d
    r12 = t58;

    // 0x142bf96d0: add r12d, ecx
    r12 = t59;

    // 0x142bf96d3: sub r12d, eax
    r12 = t59;

    // 0x142bf96d6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3803;

    // 0x142bf96e4: and rcx, rax
    rcx = t60;

    // 0x142bf96e7: shl r12, 0x30
    r12 = t61;

    // 0x142bf96eb: or rcx, r12
    rcx = t62;

    // 0x142bf96f8: mov rdx, rcx
    rdx = v4178;

    // 0x142bf96fb: mov rsi, rcx
    rsi = v4178;

    // 0x142bf96fe: xor rdx, rax
    rdx = t63;

    // 0x142bf9701: imul rdx, rax
    rdx = t64;

    // 0x142bf9705: mov rcx, rdx
    rcx = v4198;

    // 0x142bf9708: shr rcx, 0x3c
    rcx = t65;

    // 0x142bf970c: mov r14, rdx
    r14 = v4198;

    // 0x142bf970f: shr r14, 0x20
    r14 = t66;

    // 0x142bf9713: shr r14, cl
    r14 = t67;

    // 0x142bf9716: xor r14, rdx
    r14 = t68;

    // 0x142bf9719: imul r14, rax
    r14 = t69;

    // 0x142bf9727: mov rdx, rsi
    rdx = v4189;

    // 0x142bf972a: mov rdi, rsi
    rdi = v4189;

    // 0x142bf972d: xor rdx, rax
    rdx = t70;

    // 0x142bf9730: imul rdx, rax
    rdx = t71;

    // 0x142bf9734: mov rcx, rdx
    rcx = v4251;

    // 0x142bf9737: shr rcx, 0x3c
    rcx = t72;

    // 0x142bf973b: mov rsi, rdx
    rsi = v4251;

    // 0x142bf973e: shr rsi, 0x20
    rsi = t73;

    // 0x142bf9742: shr rsi, cl
    rsi = t74;

    // 0x142bf9745: xor rsi, rdx
    rsi = t75;

    // 0x142bf9748: imul rsi, rax
    rsi = t76;

    // 0x142bf974c: xor rsi, r14
    rsi = t77;

    // 0x142bf9759: xor rdx, rsi
    rdx = t78;

    // 0x142bf9766: mov rsi, rdi
    rsi = v4242;

    // 0x142bf9769: mov r8, rdi
    r8 = v4242;

    // 0x142bf976c: xor rsi, rax
    rsi = t79;

    // 0x142bf976f: imul rsi, rax
    rsi = t80;

    // 0x142bf9773: mov rcx, rsi
    rcx = v4320;

    // 0x142bf9776: shr rcx, 0x3c
    rcx = t81;

    // 0x142bf977a: mov rdi, rsi
    rdi = v4320;

    // 0x142bf977d: shr rdi, 0x20
    rdi = t82;

    // 0x142bf9781: shr rdi, cl
    rdi = t83;

    // 0x142bf9784: xor rdi, rsi
    rdi = t84;

    // 0x142bf9787: imul rdi, rax
    rdi = t85;

    // 0x142bf978b: xor rdi, r14
    rdi = t86;

    // 0x142bf9798: xor rcx, rdi
    rcx = t87;

    // 0x142bf979d: or rcx, rdx
    rcx = t88;

    // 0x142bf97a0: sete al
    rax = t89;

    // 0x142bf97ad: mov rsi, r8
    rsi = v4311;

    // 0x142bf97b4: xor rsi, rdx
    rsi = t90;

    // 0x142bf97b7: imul rsi, rdx
    rsi = t91;

    // 0x142bf97bb: mov rcx, rsi
    rcx = v4414;

    // 0x142bf97be: shr rcx, 0x3c
    rcx = t92;

    // 0x142bf97c2: mov rdi, rsi
    rdi = v4414;

    // 0x142bf97c5: shr rdi, 0x20
    rdi = t93;

    // 0x142bf97c9: shr rdi, cl
    rdi = t94;

    // 0x142bf97cc: xor rdi, rsi
    rdi = t95;

    // 0x142bf97cf: imul rdi, rdx
    rdi = t96;

    // 0x142bf97d3: xor rdi, r14
    rdi = t97;

    // 0x142bf97e8: sete cl
    rcx = t98;

    // 0x142bf97eb: and ecx, eax
    rcx = t99;

    // 0x142bf97ed: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3558;

    // 0x142bf97f1: imul rdx, rcx
    rdx = t100;

    // 0x142bf97f5: mov r11, rcx
    r11 = v4476;

    // 0x142bf9806: mov r10, qword ptr [rbp - 0x18]
    r10 = v2809;

    // 0x142bf980d: mov rdi, qword ptr [rbp - 8]
    rdi = v3509;

    // 0x142bf9811: mov rsi, rdx
    rsi = v4485;

    // 0x142bf9817: sub rax, rdx
    rax = t101;

    // 0x142bf9824: add rcx, rax
    rcx = t102;

    // 0x142bf982e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3529;

    // 0x142bf9835: mov rax, rdi
    rax = v4513;

    // 0x142bf983f: mov r15, qword ptr [rbp - 0x10]
    r15 = v2867;

    // 0x142bf9843: imul rcx, r15
    rcx = v4535;

    // 0x142bf9847: sub rdx, rcx
    rdx = t103;

    // 0x142bf984a: sub rdx, rsi
    rdx = t104;

    // 0x142bf984d: add rax, rsi
    rax = t105;

    // 0x142bf9850: add rax, rcx
    rax = t106;

    // 0x142bf9858: add rax, rdx
    rax = v4603;

    // 0x142bf98a7: mov rsi, r8
    rsi = v4311;

    // 0x142bf98aa: xor rsi, rax
    rsi = t107;

    // 0x142bf98ad: imul rsi, rax
    rsi = t108;

    // 0x142bf98b1: mov rcx, rsi
    rcx = v4699;

    // 0x142bf98b4: shr rcx, 0x3c
    rcx = t109;

    // 0x142bf98b8: mov rdi, rsi
    rdi = v4699;

    // 0x142bf98bb: shr rdi, 0x20
    rdi = t110;

    // 0x142bf98bf: shr rdi, cl
    rdi = t111;

    // 0x142bf98c2: imul rdx, r15
    rdx = v4662;

    // 0x142bf98c9: xor rdi, rsi
    rdi = t112;

    // 0x142bf98cc: imul rdi, rax
    rdi = t113;

    // 0x142bf98da: mov r13, qword ptr [rbp - 0x98]
    r13 = v3205;

    // 0x142bf98e1: mov rsi, r13
    rsi = v4753;

    // 0x142bf98e4: xor rsi, rax
    rsi = t114;

    // 0x142bf98e7: imul rsi, rax
    rsi = t115;

    // 0x142bf98eb: mov rcx, rsi
    rcx = v4764;

    // 0x142bf98ee: shr rcx, 0x3c
    rcx = t116;

    // 0x142bf98f2: mov rdx, rsi
    rdx = v4764;

    // 0x142bf98f5: shr rdx, 0x20
    rdx = t117;

    // 0x142bf98f9: shr rdx, cl
    rdx = t118;

    // 0x142bf98fc: xor rdi, r14
    rdi = t119;

    // 0x142bf98ff: mov r10, rdi
    r10 = v4793;

    // 0x142bf9906: xor rdx, rsi
    rdx = t120;

    // 0x142bf9909: imul rdx, rax
    rdx = t121;

    // 0x142bf9917: mov rsi, r13
    rsi = v4753;

    // 0x142bf991a: xor rsi, rax
    rsi = t122;

    // 0x142bf991d: imul rsi, rax
    rsi = t123;

    // 0x142bf9921: mov rcx, rsi
    rcx = v4835;

    // 0x142bf9924: shr rcx, 0x3c
    rcx = t124;

    // 0x142bf9928: mov rdi, rsi
    rdi = v4835;

    // 0x142bf992b: shr rdi, 0x20
    rdi = t125;

    // 0x142bf992f: shr rdi, cl
    rdi = t126;

    // 0x142bf9932: xor rdi, rsi
    rdi = t127;

    // 0x142bf9935: imul rdi, rax
    rdi = t128;

    // 0x142bf9939: xor rdi, rdx
    rdi = t129;

    // 0x142bf9946: xor rax, rdi
    rax = t130;

    // 0x142bf9953: mov r8, r13
    r8 = v4753;

    // 0x142bf9956: xor r8, rdi
    r8 = t131;

    // 0x142bf9959: imul r8, rdi
    r8 = t132;

    // 0x142bf995d: mov rcx, r8
    rcx = v4902;

    // 0x142bf9960: shr rcx, 0x3c
    rcx = t133;

    // 0x142bf9964: mov rsi, r8
    rsi = v4902;

    // 0x142bf9967: shr rsi, 0x20
    rsi = t134;

    // 0x142bf996b: shr rsi, cl
    rsi = t135;

    // 0x142bf996e: xor rsi, r8
    rsi = t136;

    // 0x142bf9971: imul rsi, rdi
    rsi = t137;

    // 0x142bf9975: xor rsi, rdx
    rsi = t138;

    // 0x142bf9982: mov r8, r13
    r8 = v4753;

    // 0x142bf9985: xor r8, rdi
    r8 = t139;

    // 0x142bf9988: imul r8, rdi
    r8 = t140;

    // 0x142bf998c: mov rcx, r8
    rcx = v4960;

    // 0x142bf998f: shr rcx, 0x3c
    rcx = t141;

    // 0x142bf9993: mov r9, r8
    r9 = v4960;

    // 0x142bf9996: shr r9, 0x20
    r9 = t142;

    // 0x142bf999a: shr r9, cl
    r9 = t143;

    // 0x142bf99a7: xor rcx, rsi
    rcx = t144;

    // 0x142bf99aa: or rcx, rax
    rcx = t145;

    // 0x142bf99ad: xor r9, r8
    r9 = t146;

    // 0x142bf99b0: imul r9, rdi
    r9 = t147;

    // 0x142bf99b4: xor r9, rdx
    r9 = t148;

    // 0x142bf99c1: xor rdi, r9
    rdi = t149;

    // 0x142bf99ce: add rsi, r10
    rsi = t150;

    // 0x142bf99d1: imul rsi, r11
    rsi = t151;

    // 0x142bf99d8: mov r11, qword ptr [rbp - 0x18]
    r11 = v2809;

    // 0x142bf99e9: sub rax, rsi
    rax = t152;

    // 0x142bf99f4: imul rax, r8
    rax = v5059;

    // 0x142bf99f8: or rdi, rcx
    rdi = t153;

    // 0x142bf9a00: sete cl
    rcx = t154;

    // 0x142bf9a03: and ecx, r15d
    rcx = t155;

    // 0x142bf9a06: mov r15, rcx
    r15 = v5096;

    // 0x142bf9a17: mov r8, r13
    r8 = v4753;

    // 0x142bf9a1a: xor r8, rdi
    r8 = t156;

    // 0x142bf9a1d: imul r8, rdi
    r8 = t157;

    // 0x142bf9a21: mov rcx, r8
    rcx = v5127;

    // 0x142bf9a24: shr rcx, 0x3c
    rcx = t158;

    // 0x142bf9a28: mov r9, r8
    r9 = v5127;

    // 0x142bf9a2b: shr r9, 0x20
    r9 = t159;

    // 0x142bf9a2f: shr r9, cl
    r9 = t160;

    // 0x142bf9a32: xor r9, r8
    r9 = t161;

    // 0x142bf9a35: imul r9, rdi
    r9 = t162;

    // 0x142bf9a39: xor r9, rdx
    r9 = t163;

    // 0x142bf9a43: add rax, rsi
    rax = t164;

    // 0x142bf9a46: mov rcx, r9
    rcx = v5167;

    // 0x142bf9a49: sub rcx, rax
    rcx = t165;

    // 0x142bf9a56: add r14, rcx
    r14 = t166;

    // 0x142bf9a63: mov r10, qword ptr [rbp - 0x20]
    r10 = v3203;

    // 0x142bf9a67: mov r8, r10
    r8 = v5215;

    // 0x142bf9a71: mov rcx, r8
    rcx = v5226;

    // 0x142bf9a78: mov rdx, r8
    rdx = v5226;

    // 0x142bf9a82: imul r14, r15
    r14 = t167;

    // 0x142bf9a86: add r14, rax
    r14 = t168;

    // 0x142bf9a9a: mov r8, r10
    r8 = v5215;

    // 0x142bf9aa4: mov rcx, r8
    rcx = v5289;

    // 0x142bf9aab: mov rax, r8
    rax = v5289;

    // 0x142bf9ac9: mov r8, r10
    r8 = v5215;

    // 0x142bf9ad3: mov rcx, r8
    rcx = v5347;

    // 0x142bf9ada: mov r9, r8
    r9 = v5347;

    // 0x142bf9b15: mov r8, r10
    r8 = v5215;

    // 0x142bf9b1f: mov rcx, r8
    rcx = v5430;

    // 0x142bf9b26: mov r9, r8
    r9 = v5430;

    // 0x142bf9b47: mov r9, qword ptr [rbp - 0x28]
    r9 = v2848;

    // 0x142bf9b5b: sub rdi, r14
    rdi = t169;

    // 0x142bf9b7e: mov r8, r10
    r8 = v5215;

    // 0x142bf9b88: mov rcx, r8
    rcx = v5551;

    // 0x142bf9b8f: mov r10, r8
    r10 = v5551;

    // 0x142bf9bad: mov rax, r10
    rax = v5598;

    // 0x142bf9bb0: sub rax, r14
    rax = t170;

    // 0x142bf9bb3: sub rax, rdi
    rax = v5618;

    // 0x142bf9bc0: add rsi, rax
    rsi = t171;

    // 0x142bf9be5: mov r10, r13
    r10 = v4753;

    // 0x142bf9be8: xor r10, r8
    r10 = t172;

    // 0x142bf9beb: imul r10, r8
    r10 = t173;

    // 0x142bf9bef: mov rcx, r10
    rcx = v5678;

    // 0x142bf9bf2: shr rcx, 0x3c
    rcx = t174;

    // 0x142bf9bf6: mov rdx, r10
    rdx = v5678;

    // 0x142bf9bf9: shr rdx, 0x20
    rdx = t175;

    // 0x142bf9bfd: shr rdx, cl
    rdx = t176;

    // 0x142bf9c0a: mov rax, qword ptr [rbp - 8]
    rax = v4615;

    // 0x142bf9c12: xor rdx, r10
    rdx = t177;

    // 0x142bf9c15: imul rdx, r8
    rdx = t178;

    // 0x142bf9c23: mov r10, r13
    r10 = v4753;

    // 0x142bf9c26: xor r10, r8
    r10 = t179;

    // 0x142bf9c29: imul r10, r8
    r10 = t180;

    // 0x142bf9c2d: mov rcx, r10
    rcx = v5744;

    // 0x142bf9c30: shr rcx, 0x3c
    rcx = t181;

    // 0x142bf9c34: mov r11, r10
    r11 = v5744;

    // 0x142bf9c37: shr r11, 0x20
    r11 = t182;

    // 0x142bf9c3b: shr r11, cl
    r11 = t183;

    // 0x142bf9c3e: xor r11, r10
    r11 = t184;

    // 0x142bf9c41: imul r11, r8
    r11 = t185;

    // 0x142bf9c45: xor r11, rdx
    r11 = t186;

    // 0x142bf9c52: xor r8, r11
    r8 = t187;

    // 0x142bf9c5f: mov rbx, r13
    rbx = v4753;

    // 0x142bf9c62: xor rbx, r11
    rbx = t188;

    // 0x142bf9c65: imul rbx, r11
    rbx = t189;

    // 0x142bf9c69: mov rcx, rbx
    rcx = v5811;

    // 0x142bf9c6c: shr rcx, 0x3c
    rcx = t190;

    // 0x142bf9c70: mov r10, rbx
    r10 = v5811;

    // 0x142bf9c73: shr r10, 0x20
    r10 = t191;

    // 0x142bf9c77: shr r10, cl
    r10 = t192;

    // 0x142bf9c7a: xor r10, rbx
    r10 = t193;

    // 0x142bf9c7d: imul r10, r11
    r10 = t194;

    // 0x142bf9c81: xor r10, rdx
    r10 = t195;

    // 0x142bf9c8e: mov rbx, r13
    rbx = v4753;

    // 0x142bf9c91: xor rbx, r11
    rbx = t196;

    // 0x142bf9c94: imul rbx, r11
    rbx = t197;

    // 0x142bf9c98: mov rcx, rbx
    rcx = v5869;

    // 0x142bf9c9b: shr rcx, 0x3c
    rcx = t198;

    // 0x142bf9c9f: mov r15, rbx
    r15 = v5869;

    // 0x142bf9ca2: shr r15, 0x20
    r15 = t199;

    // 0x142bf9ca6: shr r15, cl
    r15 = t200;

    // 0x142bf9cb3: xor rcx, r10
    rcx = t201;

    // 0x142bf9cb6: or rcx, r8
    rcx = t202;

    // 0x142bf9cb9: xor r15, rbx
    r15 = t203;

    // 0x142bf9cbc: imul r15, r11
    r15 = t204;

    // 0x142bf9cc0: xor r15, rdx
    r15 = t205;

    // 0x142bf9ccd: xor r11, r15
    r11 = t206;

    // 0x142bf9cd0: mov r15, qword ptr [rbp - 0x18]
    r15 = v2809;

    // 0x142bf9ce5: add r8, r14
    r8 = v5259;

    // 0x142bf9cf2: sub r10, r8
    r10 = t207;

    // 0x142bf9cf9: or r11, rcx
    r11 = t208;

    // 0x142bf9d01: sete cl
    rcx = t209;

    // 0x142bf9d07: mov rbx, rcx
    rbx = v6000;

    // 0x142bf9d14: mov rax, r13
    rax = v4753;

    // 0x142bf9d17: xor rax, r9
    rax = t210;

    // 0x142bf9d1a: imul rax, r9
    rax = t211;

    // 0x142bf9d1e: mov rcx, rax
    rcx = v6020;

    // 0x142bf9d21: shr rcx, 0x3c
    rcx = t212;

    // 0x142bf9d25: mov r11, rax
    r11 = v6020;

    // 0x142bf9d28: shr r11, 0x20
    r11 = t213;

    // 0x142bf9d2c: shr r11, cl
    r11 = t214;

    // 0x142bf9d2f: xor r11, rax
    r11 = t215;

    // 0x142bf9d32: imul r11, r9
    r11 = t216;

    // 0x142bf9d36: xor r11, rdx
    r11 = t217;

    // 0x142bf9d40: sub r11, r14
    r11 = t218;

    // 0x142bf9d43: sub r11, rdi
    r11 = v6078;

    // 0x142bf9d46: sub r11, rsi
    r11 = v6086;

    // 0x142bf9d49: sub r11, r10
    r11 = v6094;

    // 0x142bf9d56: add rcx, r11
    rcx = t219;

    // 0x142bf9d59: add r8, qword ptr [rbp - 0x80]
    r8 = t220;

    // 0x142bf9d5d: add r8, r10
    r8 = v6120;

    // 0x142bf9d6a: add rax, r8
    rax = t221;

    // 0x142bf9d71: add rax, rcx
    rax = v6138;

    // 0x142bf9d82: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3177;

    // 0x142bf9d89: imul rax, rsi
    rax = t222;

    // 0x142bf9d8d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3272;

    // 0x142bf9d94: sub rax, rcx
    rax = t223;

    // 0x142bf9d97: imul rax, qword ptr [rbp - 0x48]
    rax = t224;

    // 0x142bf9d9c: add rax, rcx
    rax = t225;

    // 0x142bf9daa: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3300;

    // 0x142bf9db1: mov r10, r11
    r10 = v6216;

    // 0x142bf9dba: sub r10, rax
    r10 = t226;

    // 0x142bf9dbd: mov r9, qword ptr [rbp - 0x30]
    r9 = v5067;

    // 0x142bf9dc1: imul r10, r9
    r10 = v6229;

    // 0x142bf9dcf: mov rcx, rsi
    rcx = v6171;

    // 0x142bf9dd2: imul rdi, rsi
    rdi = t227;

    // 0x142bf9dd6: sub rdi, rax
    rdi = t228;

    // 0x142bf9dd9: sub rdi, r10
    rdi = t229;

    // 0x142bf9de6: imul rsi, rcx
    rsi = t230;

    // 0x142bf9dea: sub rcx, rax
    rcx = t231;

    // 0x142bf9ded: sub rcx, r10
    rcx = t232;

    // 0x142bf9df0: sub rsi, rax
    rsi = t233;

    // 0x142bf9df3: sub rsi, r10
    rsi = t234;

    // 0x142bf9df6: add r10, rax
    r10 = t235;

    // 0x142bf9df9: mov r8, qword ptr [rbp - 0x38]
    r8 = v5096;

    // 0x142bf9dfd: imul rdi, r8
    rdi = t236;

    // 0x142bf9e01: sub rcx, rdi
    rcx = t237;

    // 0x142bf9e04: sub rsi, rdi
    rsi = t238;

    // 0x142bf9e07: add r10, rdi
    r10 = t239;

    // 0x142bf9e12: or rax, qword ptr [rbp - 0x60]
    rax = v2897;

    // 0x142bf9e16: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5507;

    // 0x142bf9e1a: or rdx, qword ptr [rbp - 8]
    rdx = v5952;

    // 0x142bf9e1e: or rax, rdx
    rax = v6363;

    // 0x142bf9e25: or rdx, r12
    rdx = v5580;

    // 0x142bf9e2c: sub rsi, rcx
    rsi = v6327;

    // 0x142bf9e2f: add r10, rcx
    r10 = v6335;

    // 0x142bf9e36: add r10, rsi
    r10 = v6407;

    // 0x142bf9e39: or rax, r12
    rax = v5580;

    // 0x142bf9e3c: mov rsi, rbx
    rsi = v6007;

    // 0x142bf9e43: mov rcx, r8
    rcx = v6313;

    // 0x142bf9e46: or rsi, r8
    rsi = v6313;

    // 0x142bf9e49: or rsi, rax
    rsi = v6449;

    // 0x142bf9e4c: mov r8, rsi
    r8 = v6456;

    // 0x142bf9e53: or rdx, rbx
    rdx = v6007;

    // 0x142bf9e5a: mov rax, r9
    rax = v6237;

    // 0x142bf9e5d: or rax, rcx
    rax = t240;

    // 0x142bf9e60: or rax, rdx
    rax = v6496;

    // 0x142bf9e6d: imul rcx, rax
    rcx = t241;

    // 0x142bf9e7b: add r14, rcx
    r14 = t242;

    // 0x142bf9e7e: imul r14, r13
    r14 = t243;

    // 0x142bf9e8c: imul r9, qword ptr [rbp - 0xe0]
    r9 = t244;

    // 0x142bf9e94: imul r9, rax
    r9 = t245;

    // 0x142bf9e98: add r9, qword ptr [rbp - 0xd8]
    r9 = t246;

    // 0x142bf9ea2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3285;

    // 0x142bf9ea6: or eax, edx
    rax = t247;

    // 0x142bf9ea8: lea edi, [r11 + rdx]
    rdi = t248;

    // 0x142bf9eac: mov ecx, edi
    rcx = t248;

    // 0x142bf9eb0: mov rax, qword ptr [rbp - 0x78]
    rax = v3259;

    // 0x142bf9eb4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3190;

    // 0x142bf9eb8: sub rsi, rax
    rsi = t249;

    // 0x142bf9ebb: imul rsi, r8
    rsi = t250;

    // 0x142bf9ebf: add rsi, rax
    rsi = t251;

    // 0x142bf9ecc: mov esi, edx
    rsi = t252;

    // 0x142bf9ece: and esi, r15d
    rsi = t253;

    // 0x142bf9ed1: and ecx, r15d
    rcx = t254;

    // 0x142bf9ed7: mov r8, rdx
    r8 = v6550;

    // 0x142bf9eda: shr r8, 0x19
    r8 = t255;

    // 0x142bf9ede: mov ebx, r8d
    rbx = t256;

    // 0x142bf9ee1: and ebx, r15d
    rbx = t257;

    // 0x142bf9ee4: mov r13, r11
    r13 = v6216;

    // 0x142bf9eeb: lea eax, [r8 + r13]
    rax = t258;

    // 0x142bf9eef: or r8d, r13d
    r8 = t259;

    // 0x142bf9efe: seta r12b
    r12 = t260;

    // 0x142bf9f02: add eax, edx
    rax = t258;

    // 0x142bf9f04: mov ecx, eax
    rcx = t258;

    // 0x142bf9f06: and ecx, r15d
    rcx = t261;

    // 0x142bf9f0c: sub eax, r12d
    rax = t262;

    // 0x142bf9f0f: and r15d, eax
    r15 = t263;

    // 0x142bf9f12: shl rax, 0x19
    rax = t264;

    // 0x142bf9f16: or rdi, rax
    rdi = v6753;

    // 0x142bf9f19: mov rax, qword ptr [rbp - 0x50]
    rax = v3285;

    // 0x142bf9f1d: shr rax, 0x32
    rax = t265;

    // 0x142bf9f2c: or esi, eax
    rsi = t266;

    // 0x142bf9f4d: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2673;

    // 0x142bf9f54: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6150;

    // 0x142bf9f60: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6589;

    // 0x142bf9f6c: seta al
    rax = t267;

    // 0x142bf9f76: add r8d, r12d
    r8 = t268;

    // 0x142bf9f79: neg r8d
    r8 = t269;

    // 0x142bf9f85: sete cl
    rcx = t270;

    // 0x142bf9f88: and ecx, r12d
    rcx = t271;

    // 0x142bf9f8b: or ecx, eax
    rcx = t272;

    // 0x142bf9f8d: add ecx, esi
    rcx = t273;

    // 0x142bf9f8f: add r11d, dword ptr [rbp - 0x50]
    r11 = t274;

    // 0x142bf9f93: add r11d, ebx
    r11 = t274;

    // 0x142bf9f96: sub r11d, ecx
    r11 = t275;

    // 0x142bf9fa3: and rax, rdi
    rax = t276;

    // 0x142bf9fa6: shl r11, 0x32
    r11 = t277;

    // 0x142bf9faa: or rax, r11
    rax = t278;

    // 0x142bf9fad: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3231;

    // 0x142bf9fb4: sub rcx, rax
    rcx = t279;

    // 0x142bf9fb7: mov r14, qword ptr [rbp - 0x60]
    r14 = v6456;

    // 0x142bf9fbb: imul rcx, r14
    rcx = t280;

    // 0x142bf9fbf: add rcx, rax
    rcx = t281;

    // 0x142bf9fc9: mov r15, qword ptr [rbp - 0x68]
    r15 = v4311;

    // 0x142bf9fcd: mov r8, r15
    r8 = v7080;

    // 0x142bf9fd0: neg r8
    r8 = t282;

    // 0x142bf9fdd: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3244;

    // 0x142bfa012: sub rcx, r15
    rcx = t283;

    // 0x142bfa015: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4476;

    // 0x142bfa019: mov rax, rbx
    rax = v7126;

    // 0x142bfa01c: or rax, qword ptr [rbp - 0x30]
    rax = t284;

    // 0x142bfa020: imul rax, rcx
    rax = t285;

    // 0x142bfa024: mov r9, r8
    r9 = v7084;

    // 0x142bfa027: sub r9, rax
    r9 = t286;

    // 0x142bfa02a: add rdx, r9
    rdx = v7143;

    // 0x142bfa02d: mov r12, qword ptr [rbp - 0x38]
    r12 = v5096;

    // 0x142bfa031: imul rdx, r12
    rdx = t287;

    // 0x142bfa035: sub rcx, rax
    rcx = t288;

    // 0x142bfa038: sub rcx, rdx
    rcx = t289;

    // 0x142bfa03b: add rsi, r9
    rsi = v7143;

    // 0x142bfa03e: add rdi, r9
    rdi = v7143;

    // 0x142bfa041: add r10, r9
    r10 = v7143;

    // 0x142bfa044: sub rsi, rdx
    rsi = t290;

    // 0x142bfa047: sub rdi, rdx
    rdi = t291;

    // 0x142bfa04a: sub r10, rdx
    r10 = t292;

    // 0x142bfa04d: add rax, r15
    rax = t293;

    // 0x142bfa050: add rax, rdx
    rax = t294;

    // 0x142bfa053: mov r11, qword ptr [rbp - 0x10]
    r11 = v5507;

    // 0x142bfa05b: sub rcx, rsi
    rcx = v7173;

    // 0x142bfa05e: sub rdi, rsi
    rdi = v7213;

    // 0x142bfa061: sub r10, rsi
    r10 = v7221;

    // 0x142bfa064: add rax, rsi
    rax = v7237;

    // 0x142bfa06c: sub rdi, rcx
    rdi = v7259;

    // 0x142bfa06f: sub r10, rcx
    r10 = v7267;

    // 0x142bfa072: add rax, rcx
    rax = v7275;

    // 0x142bfa07a: sub r10, rdi
    r10 = v7295;

    // 0x142bfa07d: add rax, rdi
    rax = v7303;

    // 0x142bfa085: add rax, r10
    rax = v7323;

    // 0x142bfa08f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3660;

    // 0x142bfa096: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3259;

    // 0x142bfa09a: sub rax, rcx
    rax = t295;

    // 0x142bfa09d: imul rax, r14
    rax = t296;

    // 0x142bfa0a1: add rax, rcx
    rax = t297;

    // 0x142bfa0b5: imul rax, rbx
    rax = t298;

    // 0x142bfa0c3: imul rdx, rbx
    rdx = t299;

    // 0x142bfa0d1: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2981;

    // 0x142bfa0d8: imul rsi, rdi
    rsi = t300;

    // 0x142bfa0dc: mov r10, r15
    r10 = v7080;

    // 0x142bfa0df: sub rdi, r15
    rdi = t301;

    // 0x142bfa0e2: imul rbx, rdi
    rbx = t302;

    // 0x142bfa0e6: sub r8, rbx
    r8 = t303;

    // 0x142bfa0e9: mov r9, qword ptr [rbp - 0x100]
    r9 = v3450;

    // 0x142bfa0f0: add r9, r8
    r9 = v7423;

    // 0x142bfa0f3: add rsi, r8
    rsi = t304;

    // 0x142bfa0f6: mov r15, qword ptr [rbp - 0x30]
    r15 = v5067;

    // 0x142bfa0fa: imul r9, r15
    r9 = v7433;

    // 0x142bfa0fe: sub rdi, rbx
    rdi = t305;

    // 0x142bfa101: sub rdi, r9
    rdi = t306;

    // 0x142bfa104: sub rsi, r9
    rsi = t307;

    // 0x142bfa107: imul rsi, r12
    rsi = t308;

    // 0x142bfa10b: sub rdi, rsi
    rdi = t309;

    // 0x142bfa113: add rbx, r10
    rbx = t310;

    // 0x142bfa116: add rbx, r9
    rbx = t311;

    // 0x142bfa119: add rbx, rsi
    rbx = t312;

    // 0x142bfa11c: add rbx, rdi
    rbx = v7511;

    // 0x142bfa130: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3164;

    // 0x142bfa137: add rsi, qword ptr [rbp - 0xb0]
    rsi = t313;

    // 0x142bfa13e: imul rsi, r12
    rsi = t314;

    // 0x142bfa14f: sub rdi, rsi
    rdi = t315;

    // 0x142bfa15c: add r8, rdi
    r8 = t316;

    // 0x142bfa163: mov r9, qword ptr [rbp - 0xa8]
    r9 = v5598;

    // 0x142bfa16a: add r9, rdi
    r9 = t317;

    // 0x142bfa16d: sub r9, r8
    r9 = v7596;

    // 0x142bfa170: mov r10, r9
    r10 = v7604;

    // 0x142bfa17d: add r9, r10
    r9 = t318;

    // 0x142bfa180: mov r14, qword ptr [rbp - 0x40]
    r14 = v5580;

    // 0x142bfa18c: mov r11, rdi
    r11 = v7572;

    // 0x142bfa18f: sub r11, r10
    r11 = v7632;

    // 0x142bfa19c: add rbx, r11
    rbx = t319;

    // 0x142bfa19f: add rdi, qword ptr [rbp - 0xa0]
    rdi = t320;

    // 0x142bfa1a6: sub rdi, r8
    rdi = v7652;

    // 0x142bfa1a9: sub rdi, r9
    rdi = v7660;

    // 0x142bfa1ac: mov r11, qword ptr [rbp - 8]
    r11 = v5952;

    // 0x142bfa1b4: sub rdi, rbx
    rdi = v7668;

    // 0x142bfa1c1: add r8, rdi
    r8 = t321;

    // 0x142bfa1c4: add rsi, r10
    rsi = v7558;

    // 0x142bfa1c7: add rsi, rbx
    rsi = v7700;

    // 0x142bfa1d4: add rdi, rsi
    rdi = t322;

    // 0x142bfa1d7: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6007;

    // 0x142bfa1df: add rdi, r8
    rdi = v7718;

    // 0x142bfa1e9: add rcx, qword ptr [rbp - 0x58]
    rcx = t323;

    // 0x142bfa1fe: add rcx, rdx
    rcx = t324;

    // 0x142bfa201: imul rcx, r15
    rcx = v7772;

    // 0x142bfa205: sub rdx, rcx
    rdx = t325;

    // 0x142bfa212: add rsi, rdx
    rsi = t326;

    // 0x142bfa215: imul rsi, r12
    rsi = t327;

    // 0x142bfa219: sub rdx, rsi
    rdx = t328;

    // 0x142bfa226: add rdi, rdx
    rdi = t329;

    // 0x142bfa22e: sub rdx, rdi
    rdx = v7806;

    // 0x142bfa23b: add r8, rdx
    r8 = t330;

    // 0x142bfa242: sub rdx, r8
    rdx = v7828;

    // 0x142bfa24f: add r9, rdx
    r9 = t331;

    // 0x142bfa256: sub rdx, r9
    rdx = v7850;

    // 0x142bfa263: add r10, rdx
    r10 = t332;

    // 0x142bfa26a: add rax, qword ptr [rbp - 0x88]
    rax = t333;

    // 0x142bfa271: add rax, rcx
    rax = t334;

    // 0x142bfa274: add rax, rsi
    rax = t335;

    // 0x142bfa277: add rax, rdi
    rax = v7910;

    // 0x142bfa27a: add rax, r8
    rax = v7918;

    // 0x142bfa27d: add rax, r9
    rax = v7926;

    // 0x142bfa280: add rax, r10
    rax = v7934;

    // 0x142bfa28d: add rcx, rax
    rcx = t336;

    // 0x142bfa290: add rcx, qword ptr [rbp - 0x28]
    rcx = t337;

    // 0x142bfa294: mov r12, r13
    r12 = v6874;

    // 0x142bfa29e: pop rbp
    rbp = v2057;

    // 0x1403ca78e: mov rsp, r12
    rsp = v7968;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6419;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6900;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6526;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6540;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7061;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7335;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7370;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7519;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8002;

    // 0x14014ff7b: mov rax, rcx
    rax = v7996;

    // 0x14014ff88: mov r10, rsi
    r10 = v8130;

    // 0x14014ff8b: imul r10, r8
    r10 = t338;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8138;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t339;

    // 0x14014ff96: mov rcx, r10
    rcx = v8138;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t340;

    // 0x14014ff9d: shr rbx, cl
    rbx = t341;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8052;

    // 0x14014ffa3: xor rbx, r10
    rbx = t342;

    // 0x14014ffa6: imul rbx, r8
    rbx = t343;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t344;

    // 0x14014ffad: shl rax, 0x30
    rax = t345;

    // 0x14014ffb1: or rax, r9
    rax = t346;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t347;

    // 0x14014ffc9: neg rcx
    rcx = t348;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t349;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t350;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t351;

    // 0x14014fff8: imul rdx, rbx
    rdx = t352;

    // 0x140150003: sub r9, rdx
    r9 = t353;

    // 0x140150006: mov rdx, rax
    rdx = v8194;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t354;
    *(uint8_t*)0x7fff001fee4e = t355;
    *(uint8_t*)0x7fff001fee4d = t356;
    *(uint8_t*)0x7fff001fee4c = t357;
    *(uint8_t*)0x7fff001fee4b = t358;
    *(uint8_t*)0x7fff001fee4a = t359;
    *(uint8_t*)0x7fff001fee49 = t360;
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
    *(uint8_t*)0x7fff001fee77 = t361;
    *(uint8_t*)0x7fff001fee76 = t362;
    *(uint8_t*)0x7fff001fee75 = t363;
    *(uint8_t*)0x7fff001fee74 = t364;
    *(uint8_t*)0x7fff001fee73 = t365;
    *(uint8_t*)0x7fff001fee72 = t366;
    *(uint8_t*)0x7fff001fee71 = t367;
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
    *(uint8_t*)0x7fff001fee97 = t368;
    *(uint8_t*)0x7fff001fee96 = t369;
    *(uint8_t*)0x7fff001fee95 = t370;
    *(uint8_t*)0x7fff001fee94 = t371;
    *(uint8_t*)0x7fff001fee93 = t372;
    *(uint8_t*)0x7fff001fee92 = t373;
    *(uint8_t*)0x7fff001fee91 = t374;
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
    *(uint8_t*)0x7fff001feecf = t375;
    *(uint8_t*)0x7fff001feece = t376;
    *(uint8_t*)0x7fff001feecd = t377;
    *(uint8_t*)0x7fff001feecc = t378;
    *(uint8_t*)0x7fff001feecb = t379;
    *(uint8_t*)0x7fff001feeca = t380;
    *(uint8_t*)0x7fff001feec9 = t381;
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
    *(uint8_t*)0x7fff001fee27 = t382;
    *(uint8_t*)0x7fff001fee26 = t383;
    *(uint8_t*)0x7fff001fee25 = t384;
    *(uint8_t*)0x7fff001fee24 = t385;
    *(uint8_t*)0x7fff001fee23 = t386;
    *(uint8_t*)0x7fff001fee22 = t387;
    *(uint8_t*)0x7fff001fee21 = t388;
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
    *(uint8_t*)0x7fff001fef2f = t389;
    *(uint8_t*)0x7fff001fef2e = t390;
    *(uint8_t*)0x7fff001fef2d = t391;
    *(uint8_t*)0x7fff001fef2c = t392;
    *(uint8_t*)0x7fff001fef2b = t393;
    *(uint8_t*)0x7fff001fef2a = t394;
    *(uint8_t*)0x7fff001fef29 = t395;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t396;
    *(uint8_t*)0x7fff001fef3e = t397;
    *(uint8_t*)0x7fff001fef3d = t398;
    *(uint8_t*)0x7fff001fef3c = t399;
    *(uint8_t*)0x7fff001fef3b = t400;
    *(uint8_t*)0x7fff001fef3a = t401;
    *(uint8_t*)0x7fff001fef39 = t402;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t403;
    *(uint8_t*)0x7fff001fef46 = t404;
    *(uint8_t*)0x7fff001fef45 = t405;
    *(uint8_t*)0x7fff001fef44 = t406;
    *(uint8_t*)0x7fff001fef43 = t407;
    *(uint8_t*)0x7fff001fef42 = t408;
    *(uint8_t*)0x7fff001fef41 = t409;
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
    *(uint8_t*)0x7fff001fef67 = t410;
    *(uint8_t*)0x7fff001fef66 = t411;
    *(uint8_t*)0x7fff001fef65 = t412;
    *(uint8_t*)0x7fff001fef64 = t413;
    *(uint8_t*)0x7fff001fef63 = t414;
    *(uint8_t*)0x7fff001fef62 = t415;
    *(uint8_t*)0x7fff001fef61 = t416;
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
    *(uint8_t*)0x7fff001fef97 = t417;
    *(uint8_t*)0x7fff001fef96 = t418;
    *(uint8_t*)0x7fff001fef95 = t419;
    *(uint8_t*)0x7fff001fef94 = t420;
    *(uint8_t*)0x7fff001fef93 = t421;
    *(uint8_t*)0x7fff001fef92 = t422;
    *(uint8_t*)0x7fff001fef91 = t423;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t424;
    *(uint8_t*)0x7fff001fef9e = t425;
    *(uint8_t*)0x7fff001fef9d = t426;
    *(uint8_t*)0x7fff001fef9c = t427;
    *(uint8_t*)0x7fff001fef9b = t428;
    *(uint8_t*)0x7fff001fef9a = t429;
    *(uint8_t*)0x7fff001fef99 = t430;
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
    *(uint8_t*)0x7fff001fefb7 = t431;
    *(uint8_t*)0x7fff001fefb6 = t432;
    *(uint8_t*)0x7fff001fefb5 = t433;
    *(uint8_t*)0x7fff001fefb4 = t434;
    *(uint8_t*)0x7fff001fefb3 = t435;
    *(uint8_t*)0x7fff001fefb2 = t436;
    *(uint8_t*)0x7fff001fefb1 = t437;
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

    // 0x140461589: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141fb0d35: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141fb0d46: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142bf930f: push rbp
    *(uint8_t*)0x7fff001fee37 = t410;
    *(uint8_t*)0x7fff001fee36 = t411;
    *(uint8_t*)0x7fff001fee35 = t412;
    *(uint8_t*)0x7fff001fee34 = t413;
    *(uint8_t*)0x7fff001fee33 = t414;
    *(uint8_t*)0x7fff001fee32 = t415;
    *(uint8_t*)0x7fff001fee31 = t416;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142bf9322: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t438;
    *(uint8_t*)0x7fff001fed56 = t439;
    *(uint8_t*)0x7fff001fed55 = t440;
    *(uint8_t*)0x7fff001fed54 = t441;
    *(uint8_t*)0x7fff001fed53 = t442;
    *(uint8_t*)0x7fff001fed52 = t443;
    *(uint8_t*)0x7fff001fed51 = t444;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x142bf9341: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2809;

    // 0x142bf935f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd8a1bd451f8921f0;

    // 0x142bf9372: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x405b6c61654d172;

    // 0x142bf9378: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x142bf9388: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x405b6c61654d171;

    // 0x142bf938e: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2897;

    // 0x142bf9395: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2848;

    // 0x142bf939c: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142bf93ca: and edi, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x142bf93db: lea eax, [r9 + rdx]
    *(bytes<0>*)<sym> = t446;

    // 0x142bf93df: and eax, r10d
    *(bytes<0>*)<sym> = t447;

    // 0x142bf93e8: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t448;
    *(uint8_t*)0x7fff001fed2e = t449;
    *(uint8_t*)0x7fff001fed2d = t450;
    *(uint8_t*)0x7fff001fed2c = t451;
    *(uint8_t*)0x7fff001fed2b = t452;
    *(uint8_t*)0x7fff001fed2a = t453;
    *(uint8_t*)0x7fff001fed29 = t454;
    *(uint64_t*)0x7fff001fed28 = v2981;

    // 0x142bf93f3: mov ebx, r8d
    *(bytes<0>*)<sym> = t455;

    // 0x142bf93f6: and ebx, r10d
    *(bytes<0>*)<sym> = t456;

    // 0x142bf93ff: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t457;
    *(uint8_t*)0x7fff001fed5e = t458;
    *(uint8_t*)0x7fff001fed5d = t459;
    *(uint8_t*)0x7fff001fed5c = t460;
    *(uint8_t*)0x7fff001fed5b = t461;
    *(uint8_t*)0x7fff001fed5a = t462;
    *(uint8_t*)0x7fff001fed59 = t463;
    *(uint64_t*)0x7fff001fed58 = v2993;

    // 0x142bf940c: cmp edi, eax
    *(bytes<0>*)<sym> = t464;

    // 0x142bf9411: add esi, edx
    *(bytes<0>*)<sym> = t465;

    // 0x142bf9413: add r8d, esi
    *(bytes<0>*)<sym> = t466;

    // 0x142bf942e: add edi, r8d
    *(bytes<0>*)<sym> = t467;

    // 0x142bf9431: and r9d, r10d
    *(bytes<0>*)<sym> = t468;

    // 0x142bf9437: cmp ebx, r9d
    *(bytes<0>*)<sym> = t469;

    // 0x142bf943e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x43;
    *(uint8_t*)0x7fff001fedb6 = 0x13;
    *(uint8_t*)0x7fff001fedb5 = 0x3e;
    *(uint8_t*)0x7fff001fedb4 = 0xa5;
    *(uint8_t*)0x7fff001fedb3 = 0x33;
    *(uint8_t*)0x7fff001fedb2 = 0xfc;
    *(uint8_t*)0x7fff001fedb1 = 0x36;
    *(uint64_t*)0x7fff001fedb0 = v3164;

    // 0x142bf9447: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t470;
    *(uint8_t*)0x7fff001fed76 = t471;
    *(uint8_t*)0x7fff001fed75 = t472;
    *(uint8_t*)0x7fff001fed74 = t473;
    *(uint8_t*)0x7fff001fed73 = t474;
    *(uint8_t*)0x7fff001fed72 = t475;
    *(uint8_t*)0x7fff001fed71 = t476;
    *(uint64_t*)0x7fff001fed70 = v3177;

    // 0x142bf9453: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t477;
    *(uint8_t*)0x7fff001fedc6 = t478;
    *(uint8_t*)0x7fff001fedc5 = t479;
    *(uint8_t*)0x7fff001fedc4 = t480;
    *(uint8_t*)0x7fff001fedc3 = t481;
    *(uint8_t*)0x7fff001fedc2 = t482;
    *(uint8_t*)0x7fff001fedc1 = t483;
    *(uint64_t*)0x7fff001fedc0 = v3190;

    // 0x142bf9461: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t484;
    *(uint8_t*)0x7fff001fed9e = t485;
    *(uint8_t*)0x7fff001fed9d = t486;
    *(uint8_t*)0x7fff001fed9c = t487;
    *(uint8_t*)0x7fff001fed9b = t488;
    *(uint8_t*)0x7fff001fed9a = t489;
    *(uint8_t*)0x7fff001fed99 = t490;
    *(uint64_t*)0x7fff001fed98 = v3205;

    // 0x142bf9470: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3218;

    // 0x142bf947c: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t491;
    *(uint8_t*)0x7fff001fed46 = t492;
    *(uint8_t*)0x7fff001fed45 = t493;
    *(uint8_t*)0x7fff001fed44 = t494;
    *(uint8_t*)0x7fff001fed43 = t495;
    *(uint8_t*)0x7fff001fed42 = t496;
    *(uint8_t*)0x7fff001fed41 = t497;
    *(uint64_t*)0x7fff001fed40 = v3231;

    // 0x142bf948b: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3244;

    // 0x142bf94a2: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t498;
    *(uint8_t*)0x7fff001fedbe = t499;
    *(uint8_t*)0x7fff001fedbd = t500;
    *(uint8_t*)0x7fff001fedbc = t501;
    *(uint8_t*)0x7fff001fedbb = t502;
    *(uint8_t*)0x7fff001fedba = t503;
    *(uint8_t*)0x7fff001fedb9 = t504;
    *(uint64_t*)0x7fff001fedb8 = v3259;

    // 0x142bf94ae: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t505;
    *(uint8_t*)0x7fff001fed7e = t506;
    *(uint8_t*)0x7fff001fed7d = t507;
    *(uint8_t*)0x7fff001fed7c = t508;
    *(uint8_t*)0x7fff001fed7b = t509;
    *(uint8_t*)0x7fff001fed7a = t510;
    *(uint8_t*)0x7fff001fed79 = t511;
    *(uint64_t*)0x7fff001fed78 = v3272;

    // 0x142bf94bd: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t512;
    *(uint8_t*)0x7fff001fede6 = t513;
    *(uint8_t*)0x7fff001fede5 = t514;
    *(uint8_t*)0x7fff001fede4 = t515;
    *(uint8_t*)0x7fff001fede3 = t516;
    *(uint8_t*)0x7fff001fede2 = t517;
    *(uint8_t*)0x7fff001fede1 = t518;
    *(uint64_t*)0x7fff001fede0 = v3285;

    // 0x142bf94cf: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3300;

    // 0x142bf94dc: test esi, 0xffffff
    *(bytes<0>*)<sym> = t519;

    // 0x142bf94e5: and ecx, edx
    *(bytes<0>*)<sym> = t520;

    // 0x142bf94e7: or ecx, r8d
    *(bytes<0>*)<sym> = t521;

    // 0x142bf94ea: add ecx, edi
    *(bytes<0>*)<sym> = t522;

    // 0x142bf9548: lea edx, [rcx + r11]
    *(bytes<0>*)<sym> = t523;

    // 0x142bf956e: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3509;

    // 0x142bf957f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3529;

    // 0x142bf9590: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3558;

    // 0x142bf9594: mov edi, r11d
    *(bytes<0>*)<sym> = t523;

    // 0x142bf959c: and edi, eax
    *(bytes<0>*)<sym> = t524;

    // 0x142bf959e: and esi, eax
    *(bytes<0>*)<sym> = t525;

    // 0x142bf95a2: and ebx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x142bf95a7: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3203;

    // 0x142bf95ab: add edx, r15d
    *(bytes<0>*)<sym> = t526;

    // 0x142bf95ae: and edx, eax
    *(bytes<0>*)<sym> = t527;

    // 0x142bf95ce: mov r11d, eax
    *(bytes<0>*)<sym> = t528;

    // 0x142bf95d1: and r11d, r8d
    *(bytes<0>*)<sym> = t529;

    // 0x142bf95d4: mov dword ptr [rbp - 0x58], r11d
    *(uint8_t*)0x7fff001feddb = t530;
    *(uint8_t*)0x7fff001fedda = t531;
    *(uint8_t*)0x7fff001fedd9 = t532;
    *(uint32_t*)0x7fff001fedd8 = v3672;

    // 0x142bf95db: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf95e4: cmp ebx, r10d
    *(bytes<0>*)<sym> = t533;

    // 0x142bf95f1: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf95f7: mov dword ptr [rbp - 0x48], r10d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x142bf9604: add eax, edx
    *(bytes<0>*)<sym> = t528;

    // 0x142bf960a: add esi, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x142bf960d: add esi, r11d
    *(bytes<0>*)<sym> = t535;

    // 0x142bf9619: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t536;
    *(uint8_t*)0x7fff001fedce = t537;
    *(uint8_t*)0x7fff001fedcd = t538;
    *(uint8_t*)0x7fff001fedcc = t539;
    *(uint8_t*)0x7fff001fedcb = t540;
    *(uint8_t*)0x7fff001fedca = t541;
    *(uint8_t*)0x7fff001fedc9 = t542;
    *(uint64_t*)0x7fff001fedc8 = v3803;

    // 0x142bf961d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3450;

    // 0x142bf962e: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = t543;
    *(uint8_t*)0x7fff001fed4e = t544;
    *(uint8_t*)0x7fff001fed4d = t545;
    *(uint8_t*)0x7fff001fed4c = t546;
    *(uint8_t*)0x7fff001fed4b = t547;
    *(uint8_t*)0x7fff001fed4a = t548;
    *(uint8_t*)0x7fff001fed49 = t549;
    *(uint64_t*)0x7fff001fed48 = v3660;

    // 0x142bf9645: and ebx, r13d
    *(bytes<0>*)<sym> = t550;

    // 0x142bf9653: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x142bf9662: and r10d, r13d
    *(bytes<0>*)<sym> = t551;

    // 0x142bf9667: cmp dword ptr [rbp - 0x58], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf9674: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf968f: and eax, ecx
    *(bytes<0>*)<sym> = t551;

    // 0x142bf9693: cmp eax, ebx
    *(bytes<0>*)<sym> = t552;

    // 0x142bf9698: add r15d, r11d
    *(bytes<0>*)<sym> = t553;

    // 0x142bf969d: test r15d, 0xffffff
    *(bytes<0>*)<sym> = t554;

    // 0x142bf96a7: and ecx, r11d
    *(bytes<0>*)<sym> = t555;

    // 0x142bf96aa: or ecx, edx
    *(bytes<0>*)<sym> = t556;

    // 0x142bf96ae: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf96b6: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf96c7: add r12d, esi
    *(bytes<0>*)<sym> = t557;

    // 0x142bf96d0: add r12d, ecx
    *(bytes<0>*)<sym> = t558;

    // 0x142bf97b0: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t559;
    *(uint8_t*)0x7fff001fedce = t560;
    *(uint8_t*)0x7fff001fedcd = t561;
    *(uint8_t*)0x7fff001fedcc = t562;
    *(uint8_t*)0x7fff001fedcb = t563;
    *(uint8_t*)0x7fff001fedca = t564;
    *(uint8_t*)0x7fff001fedc9 = t565;
    *(uint64_t*)0x7fff001fedc8 = v4311;

    // 0x142bf97e0: cmp rdi, rcx
    *(bytes<0>*)<sym> = t566;

    // 0x142bf97eb: and ecx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x142bf97f8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t568;
    *(uint8_t*)0x7fff001fedee = t569;
    *(uint8_t*)0x7fff001feded = t570;
    *(uint8_t*)0x7fff001fedec = t571;
    *(uint8_t*)0x7fff001fedeb = t572;
    *(uint8_t*)0x7fff001fedea = t573;
    *(uint8_t*)0x7fff001fede9 = t574;
    *(uint64_t*)0x7fff001fede8 = v4476;

    // 0x142bf985b: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t575;
    *(uint8_t*)0x7fff001fee2e = t576;
    *(uint8_t*)0x7fff001fee2d = t577;
    *(uint8_t*)0x7fff001fee2c = t578;
    *(uint8_t*)0x7fff001fee2b = t579;
    *(uint8_t*)0x7fff001fee2a = t580;
    *(uint8_t*)0x7fff001fee29 = t581;
    *(uint64_t*)0x7fff001fee28 = v4615;

    // 0x142bf9902: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t582;
    *(uint8_t*)0x7fff001fedde = t583;
    *(uint8_t*)0x7fff001feddd = t584;
    *(uint8_t*)0x7fff001feddc = t585;
    *(uint8_t*)0x7fff001feddb = t586;
    *(uint8_t*)0x7fff001fedda = t587;
    *(uint8_t*)0x7fff001fedd9 = t588;
    *(uint64_t*)0x7fff001fedd8 = v4793;

    // 0x142bf99f0: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5067;

    // 0x142bf9a03: and ecx, r15d
    *(bytes<0>*)<sym> = t589;

    // 0x142bf9a09: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t590;
    *(uint8_t*)0x7fff001fedfe = t591;
    *(uint8_t*)0x7fff001fedfd = t592;
    *(uint8_t*)0x7fff001fedfc = t593;
    *(uint8_t*)0x7fff001fedfb = t594;
    *(uint8_t*)0x7fff001fedfa = t595;
    *(uint8_t*)0x7fff001fedf9 = t596;
    *(uint64_t*)0x7fff001fedf8 = v5096;

    // 0x142bf9a3c: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t597;
    *(uint8_t*)0x7fff001fed86 = t598;
    *(uint8_t*)0x7fff001fed85 = t599;
    *(uint8_t*)0x7fff001fed84 = t600;
    *(uint8_t*)0x7fff001fed83 = t601;
    *(uint8_t*)0x7fff001fed82 = t602;
    *(uint8_t*)0x7fff001fed81 = t603;
    *(uint64_t*)0x7fff001fed80 = v5167;

    // 0x142bf9b62: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5507;

    // 0x142bf9ba6: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0xed;
    *(uint8_t*)0x7fff001fed8d = 0x3;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x38;
    *(uint8_t*)0x7fff001fed8a = 0xbe;
    *(uint8_t*)0x7fff001fed89 = 0xd6;
    *(uint64_t*)0x7fff001fed88 = v5598;

    // 0x142bf9bd4: cmp r11, rax
    *(bytes<0>*)<sym> = 0x860097eb6f346832;

    // 0x142bf9c0e: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4732;

    // 0x142bf9cdd: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5952;

    // 0x142bf9d39: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t604;
    *(uint8_t*)0x7fff001fed96 = t605;
    *(uint8_t*)0x7fff001fed95 = t606;
    *(uint8_t*)0x7fff001fed94 = t607;
    *(uint8_t*)0x7fff001fed93 = t608;
    *(uint8_t*)0x7fff001fed92 = t609;
    *(uint8_t*)0x7fff001fed91 = t610;
    *(uint64_t*)0x7fff001fed90 = v6060;

    // 0x142bf9d74: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t611;
    *(uint8_t*)0x7fff001fee0e = t612;
    *(uint8_t*)0x7fff001fee0d = t613;
    *(uint8_t*)0x7fff001fee0c = t614;
    *(uint8_t*)0x7fff001fee0b = t615;
    *(uint8_t*)0x7fff001fee0a = t616;
    *(uint8_t*)0x7fff001fee09 = t617;
    *(uint64_t*)0x7fff001fee08 = v6150;

    // 0x142bf9e21: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5580;

    // 0x142bf9e3f: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6007;

    // 0x142bf9e4f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t618;
    *(uint8_t*)0x7fff001fedd6 = t619;
    *(uint8_t*)0x7fff001fedd5 = t620;
    *(uint8_t*)0x7fff001fedd4 = t621;
    *(uint8_t*)0x7fff001fedd3 = t594;
    *(uint8_t*)0x7fff001fedd2 = t595;
    *(uint8_t*)0x7fff001fedd1 = t596;
    *(uint64_t*)0x7fff001fedd0 = v6456;

    // 0x142bf9e56: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6476;

    // 0x142bf9ea6: or eax, edx
    *(bytes<0>*)<sym> = t622;

    // 0x142bf9ea8: lea edi, [r11 + rdx]
    *(bytes<0>*)<sym> = t622;

    // 0x142bf9ec2: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t623;
    *(uint8_t*)0x7fff001fedc6 = t624;
    *(uint8_t*)0x7fff001fedc5 = t625;
    *(uint8_t*)0x7fff001fedc4 = t626;
    *(uint8_t*)0x7fff001fedc3 = t627;
    *(uint8_t*)0x7fff001fedc2 = t628;
    *(uint8_t*)0x7fff001fedc1 = t629;
    *(uint64_t*)0x7fff001fedc0 = v6589;

    // 0x142bf9ecc: mov esi, edx
    *(bytes<0>*)<sym> = t622;

    // 0x142bf9ece: and esi, r15d
    *(bytes<0>*)<sym> = t630;

    // 0x142bf9ed1: and ecx, r15d
    *(bytes<0>*)<sym> = t631;

    // 0x142bf9ede: mov ebx, r8d
    *(bytes<0>*)<sym> = t632;

    // 0x142bf9ee1: and ebx, r15d
    *(bytes<0>*)<sym> = t633;

    // 0x142bf9eeb: lea eax, [r8 + r13]
    *(bytes<0>*)<sym> = t632;

    // 0x142bf9eef: or r8d, r13d
    *(bytes<0>*)<sym> = t632;

    // 0x142bf9ef4: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf9efc: cmp edi, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x142bf9f06: and ecx, r15d
    *(bytes<0>*)<sym> = t635;

    // 0x142bf9f0c: sub eax, r12d
    *(bytes<0>*)<sym> = t636;

    // 0x142bf9f0f: and r15d, eax
    *(bytes<0>*)<sym> = t637;

    // 0x142bf9f21: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t638;
    *(uint8_t*)0x7fff001fede6 = t639;
    *(uint8_t*)0x7fff001fede5 = t640;
    *(uint8_t*)0x7fff001fede4 = t641;
    *(uint8_t*)0x7fff001fede3 = t642;
    *(uint8_t*)0x7fff001fede2 = t643;
    *(uint8_t*)0x7fff001fede1 = t644;
    *(uint64_t*)0x7fff001fede0 = v6769;

    // 0x142bf9f2c: or esi, eax
    *(bytes<0>*)<sym> = t645;

    // 0x142bf9f30: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf9f3a: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf9f4a: cmp r15d, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x142bf9f58: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = t647;
    *(uint8_t*)0x7fff001fee46 = t648;
    *(uint8_t*)0x7fff001fee45 = t649;
    *(uint8_t*)0x7fff001fee44 = t650;
    *(uint8_t*)0x7fff001fee43 = t651;
    *(uint8_t*)0x7fff001fee42 = t652;
    *(uint8_t*)0x7fff001fee41 = t653;
    *(uint64_t*)0x7fff001fee40 = v6876;

    // 0x142bf9f5c: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t654;
    *(uint8_t*)0x7fff001fee4e = t655;
    *(uint8_t*)0x7fff001fee4d = t656;
    *(uint8_t*)0x7fff001fee4c = t657;
    *(uint8_t*)0x7fff001fee4b = t658;
    *(uint8_t*)0x7fff001fee4a = t659;
    *(uint8_t*)0x7fff001fee49 = t660;
    *(uint64_t*)0x7fff001fee48 = v6419;

    // 0x142bf9f64: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t661;
    *(uint8_t*)0x7fff001fee76 = t662;
    *(uint8_t*)0x7fff001fee75 = t663;
    *(uint8_t*)0x7fff001fee74 = t664;
    *(uint8_t*)0x7fff001fee73 = t665;
    *(uint8_t*)0x7fff001fee72 = t666;
    *(uint8_t*)0x7fff001fee71 = t667;
    *(uint64_t*)0x7fff001fee70 = v6900;

    // 0x142bf9f68: mov qword ptr [r13 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t668;
    *(uint8_t*)0x7fff001fee96 = t669;
    *(uint8_t*)0x7fff001fee95 = t670;
    *(uint8_t*)0x7fff001fee94 = t671;
    *(uint8_t*)0x7fff001fee93 = t672;
    *(uint8_t*)0x7fff001fee92 = t673;
    *(uint8_t*)0x7fff001fee91 = t674;
    *(uint64_t*)0x7fff001fee90 = v6526;

    // 0x142bf9f6f: mov qword ptr [r13 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t675;
    *(uint8_t*)0x7fff001feece = t676;
    *(uint8_t*)0x7fff001feecd = t677;
    *(uint8_t*)0x7fff001feecc = t678;
    *(uint8_t*)0x7fff001feecb = t679;
    *(uint8_t*)0x7fff001feeca = t680;
    *(uint8_t*)0x7fff001feec9 = t681;
    *(uint64_t*)0x7fff001feec8 = v6540;

    // 0x142bf9f76: add r8d, r12d
    *(bytes<0>*)<sym> = t682;

    // 0x142bf9f79: neg r8d
    *(bytes<0>*)<sym> = t683;

    // 0x142bf9f7e: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t684;

    // 0x142bf9f88: and ecx, r12d
    *(bytes<0>*)<sym> = t685;

    // 0x142bf9f8b: or ecx, eax
    *(bytes<0>*)<sym> = t686;

    // 0x142bf9f8d: add ecx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x142bf9f8f: add r11d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t645;

    // 0x142bf9f96: sub r11d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x142bf9fc2: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t689;
    *(uint8_t*)0x7fff001fef2e = t690;
    *(uint8_t*)0x7fff001fef2d = t691;
    *(uint8_t*)0x7fff001fef2c = t692;
    *(uint8_t*)0x7fff001fef2b = t693;
    *(uint8_t*)0x7fff001fef2a = t694;
    *(uint8_t*)0x7fff001fef29 = t695;
    *(uint64_t*)0x7fff001fef28 = v7061;

    // 0x142bfa088: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t696;
    *(uint8_t*)0x7fff001fef36 = t697;
    *(uint8_t*)0x7fff001fef35 = t698;
    *(uint8_t*)0x7fff001fef34 = t699;
    *(uint8_t*)0x7fff001fef33 = t700;
    *(uint8_t*)0x7fff001fef32 = t701;
    *(uint8_t*)0x7fff001fef31 = t702;
    *(uint64_t*)0x7fff001fef30 = v7335;

    // 0x142bfa0a4: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t703;
    *(uint8_t*)0x7fff001fef46 = t704;
    *(uint8_t*)0x7fff001fef45 = t705;
    *(uint8_t*)0x7fff001fef44 = t706;
    *(uint8_t*)0x7fff001fef43 = t707;
    *(uint8_t*)0x7fff001fef42 = t708;
    *(uint8_t*)0x7fff001fef41 = t709;
    *(uint64_t*)0x7fff001fef40 = v7370;

    // 0x142bfa11f: mov qword ptr [r13 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t710;
    *(uint8_t*)0x7fff001fefb6 = t711;
    *(uint8_t*)0x7fff001fefb5 = t712;
    *(uint8_t*)0x7fff001fefb4 = t713;
    *(uint8_t*)0x7fff001fefb3 = t714;
    *(uint8_t*)0x7fff001fefb2 = t715;
    *(uint8_t*)0x7fff001fefb1 = t716;
    *(uint64_t*)0x7fff001fefb0 = v7519;

    // 0x142bfa1e2: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t717;
    *(uint8_t*)0x7fff001fefde = t718;
    *(uint8_t*)0x7fff001fefdd = t719;
    *(uint8_t*)0x7fff001fefdc = t720;
    *(uint8_t*)0x7fff001fefdb = t721;
    *(uint8_t*)0x7fff001fefda = t722;
    *(uint8_t*)0x7fff001fefd9 = t723;
    *(uint64_t*)0x7fff001fefd8 = v7732;

    // 0x142bfa1ed: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t724;
    *(uint8_t*)0x7fff001fefe6 = t725;
    *(uint8_t*)0x7fff001fefe5 = t726;
    *(uint8_t*)0x7fff001fefe4 = t727;
    *(uint8_t*)0x7fff001fefe3 = t728;
    *(uint8_t*)0x7fff001fefe2 = t729;
    *(uint8_t*)0x7fff001fefe1 = t730;
    *(uint64_t*)0x7fff001fefe0 = v7751;

    // 0x1403ca791: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ca796;

    // 0x1403ca79e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xa7;
    *(uint64_t*)0x7fff001feff8 = 0x1403ca7a2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t731;
    *(uint8_t*)0x7fff001feff6 = t732;
    *(uint8_t*)0x7fff001feff5 = t733;
    *(uint8_t*)0x7fff001feff4 = t734;
    *(uint8_t*)0x7fff001feff3 = t735;
    *(uint8_t*)0x7fff001feff2 = t736;
    *(uint8_t*)0x7fff001feff1 = t737;
    *(uint64_t*)0x7fff001feff0 = v8008;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t738;
    *(uint8_t*)0x7fff001fefee = t739;
    *(uint8_t*)0x7fff001fefed = t740;
    *(uint8_t*)0x7fff001fefec = t741;
    *(uint8_t*)0x7fff001fefeb = t742;
    *(uint8_t*)0x7fff001fefea = t743;
    *(uint8_t*)0x7fff001fefe9 = t744;
    *(uint64_t*)0x7fff001fefe8 = v8016;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t745;
    *(uint8_t*)0x7fff001fefe6 = t746;
    *(uint8_t*)0x7fff001fefe5 = t747;
    *(uint8_t*)0x7fff001fefe4 = t748;
    *(uint8_t*)0x7fff001fefe3 = t749;
    *(uint8_t*)0x7fff001fefe2 = t750;
    *(uint8_t*)0x7fff001fefe1 = t751;
    *(uint64_t*)0x7fff001fefe0 = v8048;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t752;
    *(uint8_t*)0x7fff001fefde = t753;
    *(uint8_t*)0x7fff001fefdd = t754;
    *(uint8_t*)0x7fff001fefdc = t755;
    *(uint8_t*)0x7fff001fefdb = t756;
    *(uint8_t*)0x7fff001fefda = t757;
    *(uint8_t*)0x7fff001fefd9 = t758;
    *(uint64_t*)0x7fff001fefd8 = v8046;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;
```
