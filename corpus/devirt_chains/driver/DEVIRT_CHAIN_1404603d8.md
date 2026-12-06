# Devirtualized pseudocode — chain driver_1404603d8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404603d8` |
| seed | `0x595bcc04bc480108` |
| insns_emulated | `938` |
| expected_insns | `793` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 825 |
| raw mem_writes | 1296 |
| stmts after lifting | 2121 |
| constant-only writes before fold | 1206 |
| constant-only writes after fold  | 1206 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 624 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x284e605932263a14
   r13 = 0x0
   rsp = 0x7fff001fee00
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2991 ^ v2989)
    t2 = (v2993 * v2989)
    t3 = (v3004 >> 0x3c)
    t4 = (v3013 >> 0x20)
    t5 = (v3015 >> (zext<64>(extract<7:0>(v3006)) & 0x3f))
    t6 = (v3022 ^ v3000)
    t7 = (v3029 * v2989)
    t8 = (v3042 ^ v3040)
    t9 = (v3044 * v3040)
   t10 = (v3055 >> 0x3c)
   t11 = (v3064 >> 0x20)
   t12 = (v3066 >> (zext<64>(extract<7:0>(v3057)) & 0x3f))
   t13 = (v3073 ^ v3051)
   t14 = (v3089 ^ v3087)
   t15 = (v3102 * v3087)
   t16 = (v3113 >> 0x3c)
   t17 = (v3122 >> 0x20)
   t18 = (v3124 >> (zext<64>(extract<7:0>(v3115)) & 0x3f))
   t19 = (v3080 * v3040)
   t20 = (v3131 ^ v3109)
   t21 = (v3142 * v3087)
   t22 = (v3155 ^ v3153)
   t23 = (v3157 * v3153)
   t24 = (v3168 >> 0x3c)
   t25 = (v3177 >> 0x20)
   t26 = (v3179 >> (zext<64>(extract<7:0>(v3170)) & 0x3f))
   t27 = (v3186 ^ v3164)
   t28 = (v3193 * v3153)
   t29 = (v3138 ^ v3036)
   t30 = (v3149 ^ v3036)
   t31 = (v3200 ^ v3036)
   t32 = concat(0x0, ((v3240 == 0) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v3263 == 0) ? 0x1 : 0x0))
   t34 = concat(0x0, ((v3286 == 0) ? 0x1 : 0x0))
   t35 = (v3265 | v3288)
   t36 = (v3242 | v3686)
   t37 = (v3700 | v3668)
   t38 = (v3714 * v3707)
   t39 = (v3707 * v3720)
   t40 = extract<127:64>((zext<?>(v3707) * 0xd74e715aae811aa4))
   t41 = (v3723 + v3716)
   t42 = (v3727 + v3737)
   t43 = ((v3758 + v3729) + zext<?>(v3741))
   t44 = (v3785 ^ v3783)
   t45 = (v3787 * v3783)
   t46 = (v3798 >> 0x3c)
   t47 = (v3807 >> 0x20)
   t48 = (v3809 >> (zext<64>(extract<7:0>(v3800)) & 0x3f))
   t49 = (v3816 ^ v3794)
   t50 = (v3832 ^ v3830)
   t51 = (v3834 * v3830)
   t52 = (v3845 >> 0x3c)
   t53 = (v3854 >> 0x20)
   t54 = (v3856 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
   t55 = (v3823 * v3783)
   t56 = (v3863 ^ v3841)
   t57 = (v3874 * v3830)
   t58 = (v3881 ^ v3870)
   t59 = (v3894 ^ v3892)
   t60 = (v3896 * v3892)
   t61 = (v3907 >> 0x3c)
   t62 = (v3916 >> 0x20)
   t63 = (v3918 >> (zext<64>(extract<7:0>(v3909)) & 0x3f))
   t64 = (v3932 + v3885)
   t65 = (v3925 ^ v3903)
   t66 = (v3942 * v3892)
   t67 = (v3949 ^ v3870)
   t68 = (v3960 ^ v3953)
   t69 = (v3971 ^ v3969)
   t70 = (v3973 * v3969)
   t71 = (v3984 >> 0x3c)
   t72 = (v3993 >> 0x20)
   t73 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
   t74 = (v4002 ^ v3980)
   t75 = (v4009 * v3969)
   t76 = (v4016 ^ v3870)
   t77 = (v4027 ^ v4020)
   t78 = (v4029 | v3962)
   t79 = concat(0x0, ((v4067 == 1) ? 0x1 : 0x0))
   t80 = (v3781 ^ v4071)
   t81 = (v4073 * v4071)
   t82 = (v4084 >> 0x3c)
   t83 = (v4093 >> 0x20)
   t84 = (v4095 >> (zext<64>(extract<7:0>(v4086)) & 0x3f))
   t85 = (v4102 ^ v4080)
   t86 = (v4109 * v4071)
   t87 = (v4116 ^ v3870)
   t88 = concat(0x0, ((v4135 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v4141)
   t90 = (v4142 * v3934)
   t91 = (v4178 ^ v4176)
   t92 = (v4182 * v4176)
   t93 = (v4193 >> 0x3c)
   t94 = (v4202 >> 0x20)
   t95 = (v4204 >> (zext<64>(extract<7:0>(v4195)) & 0x3f))
   t96 = (v4211 ^ v4189)
   t97 = (v4227 ^ v4225)
   t98 = (v4229 * v4225)
   t99 = (v4240 >> 0x3c)
  t100 = (v4249 >> 0x20)
  t101 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
  t102 = (v4218 * v4176)
  t103 = (v4258 ^ v4236)
  t104 = (v4269 * v4225)
  t105 = (v4265 ^ v4276)
  t106 = (v4289 ^ v4287)
  t107 = (v4291 * v4287)
  t108 = (v4302 >> 0x3c)
  t109 = (v4311 >> 0x20)
  t110 = (v4313 >> (zext<64>(extract<7:0>(v4304)) & 0x3f))
  t111 = (v4327 ^ v4280)
  t112 = (v4320 ^ v4298)
  t113 = (v4336 * v4287)
  t114 = (v4343 ^ v4276)
  t115 = (v4354 ^ v4347)
  t116 = (v4390 - v4149)
  t117 = (v4356 | v4329)
  t118 = concat(extract<63:8>(v4298), ((v4409 == 1) ? 0x1 : 0x0))
  t119 = (v4415 ^ v4413)
  t120 = (v4430 * v4413)
  t121 = (v4441 >> 0x3c)
  t122 = (v4450 >> 0x20)
  t123 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
  t124 = (v4459 ^ v4437)
  t125 = (v4466 * v4413)
  t126 = concat(0x0, (0x1 & ((v4409 == 1) ? 0x1 : 0x0)))
  t127 = (v4473 ^ v4276)
  t128 = concat(0x0, ((v4508 == 1) ? 0x1 : 0x0))
  t129 = (v4417 ^ v4514)
  t130 = (v4516 * v4514)
  t131 = (v4527 >> 0x3c)
  t132 = (v4536 >> 0x20)
  t133 = (v4538 >> (zext<64>(extract<7:0>(v4529)) & 0x3f))
  t134 = zext<?>(v4553)
  t135 = zext<?>(v4558)
  t136 = (v4545 ^ v4523)
  t137 = (v4577 * v4514)
  t138 = (v4584 ^ v4276)
  t139 = (v4400 + v4149)
  t140 = (v4588 - v4606)
  t141 = (v4616 + v4608)
  t142 = (v4618 * v4559)
  t143 = (v4653 ^ v4651)
  t144 = (v4655 * v4651)
  t145 = (v4666 >> 0x3c)
  t146 = (v4675 >> 0x20)
  t147 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
  t148 = (v4684 ^ v4662)
  t149 = (v4691 * v4651)
  t150 = (v4698 ^ v3036)
  t151 = (v4606 + v4626)
  t152 = (v4626 + v4400)
  t153 = (v4743 - v4709)
  t154 = (v4702 - v4149)
  t155 = (v4802 - v4717)
  t156 = (v4804 - v4766)
  t157 = (v4820 + v4812)
  t158 = concat(extract<63:8>(v4812), ((v3263 == 1) ? 0x1 : 0x0))
  t159 = concat(extract<63:8>(v4812), (((v3263 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0)))
  t160 = concat(extract<63:8>(v4812), ((((v3263 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0)) & ((v3240 == 1) ? 0x1 : 0x0)))
  t161 = zext<?>(v4847)
  t162 = zext<?>(v4850)
  t163 = (v4822 * v4851)
  t164 = (v4766 + v4869)
  t165 = (v4875 - v4709)
  t166 = (v4877 - v4873)
  t167 = (v4996 - v4709)
  t168 = (v4998 - v4766)
  t169 = (v5006 - v4869)
  t170 = (v5014 - v5024)
  t171 = (v5047 + v5039)
  t172 = (v5059 + v4789)
  t173 = (v4717 + v5072)
  t174 = (v5091 + v4873)
  t175 = (v5099 + v5024)
  t176 = (v5107 + v5132)
  t177 = (v5165 * v5161)
  t178 = (v5173 | v4559)
  t179 = (v5187 | v4851)
  t180 = (v5196 * v5161)
  t181 = (v5204 * v5198)
  t182 = (v5206 + v5167)
  t183 = (v5161 * v5202)
  t184 = (v5224 & v5222)
  t185 = (v5226 + v5226)
  t186 = (v5222 + v5241)
  t187 = (v5243 - v5233)
  t188 = (v5245 & v5262)
  t189 = (v5271 >> 0x25)
  t190 = (v5222 >> 0x24)
  t191 = zext<?>(v5287)
  t192 = zext<?>(v5303)
  t193 = (v5247 & v5262)
  t194 = zext<?>(v5327)
  t195 = (v5198 * v5387)
  t196 = (v5312 + v5218)
  t197 = zext<?>(v5401)
  t198 = (v5402 << 0x25)
  t199 = (v5393 + v5410)
  t200 = (v5417 + v5389)
  t201 = (v5433 + v5210)
  t202 = (v5340 - v5338)
  t203 = (v5479 + v5338)
  t204 = (v5189 | v5255)
  t205 = (v5520 * v5502)
  t206 = (v5526 + v5522)
  t207 = (v5528 * v2794)
  t208 = zext<?>(v5722)
  t209 = concat(0x0, ((v3286 == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((v3286 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)))
  t211 = concat(0x0, ((((v3286 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)) & ((v3263 == 1) ? 0x1 : 0x0)))
  t212 = zext<?>(v5814)
  t213 = zext<?>(v5817)
  t214 = (v6063 - v6065)
  t215 = (v6067 + v6056)
  t216 = (v6083 + v6075)
  t217 = (v6093 + v6065)
  t218 = (v6190 - v4149)
  t219 = (v6200 + v6192)
  t220 = (v6192 + v4588)
  t221 = (v6210 - v6220)
  t222 = (v6232 + v6224)
  t223 = (v6234 * v6242)
  t224 = (v6242 | v6218)
  t225 = (v6180 * v6248)
  t226 = (v6259 - v6255)
  t227 = (v6269 + v6261)
  t228 = (v6261 + v4978)
  t229 = (v6255 + v6289)
  t230 = (v6279 - v6289)
  t231 = (v6309 - v6293)
  t232 = (v6311 * v6319)
  t233 = (v6301 - v6321)
  t234 = (v6335 + v6333)
  t235 = (v6321 + v6293)
  t236 = (v6353 + v6345)
  t237 = (v6388 - v6220)
  t238 = (v6390 - v6244)
  t239 = (v6408 + v6406)
  t240 = (v6220 + v5072)
  t241 = (v6418 + v6244)
  t242 = (v6434 + v6426)
  t243 = (v6410 * v6319)
  t244 = (v6436 + v6446)
  t245 = (v6469 * v6248)
  t246 = (v6477 * v6248)
  t247 = (v6489 + v6485)
  t248 = (v6485 - v6499)
  t249 = (v6444 * v6503)
  t250 = (v6503 - v6511)
  t251 = (v6523 + v6515)
  t252 = (v6515 - v6533)
  t253 = (v6537 + v6545)
  t254 = (v6547 + 0xf119)
  t255 = (v6471 + v6188)
  t256 = (v6567 + v6499)
  t257 = (v6575 + v6511)
  t258 = (v6583 + v6533)
  t259 = (v6607 + v6599)
  t260 = (v6609 + v5142)
  t261 = (v6924 * v6922)
  t262 = (v6930 >> 0x20)
  t263 = (v6939 >> 0x3c)
  t264 = (v6932 >> (zext<64>(extract<7:0>(v6941)) & 0x3f))
  t265 = (v6948 ^ v6926)
  t266 = (v6957 * v6922)
  t267 = (v6964 ^ v6920)
  t268 = (v6975 * v6968)
  t269 = (v6981 ^ v6977)
  t270 = concat(extract<63:8>(v6983), 0x0)
  t271 = concat(extract<63:8>(v6983), 0x8)
  t272 = extract<63:56>(v2048)
  t273 = extract<55:48>(v2048)
  t274 = extract<47:40>(v2048)
  t275 = extract<39:32>(v2048)
  t276 = extract<31:24>(v2048)
  t277 = extract<23:16>(v2048)
  t278 = extract<15:8>(v2048)
  t279 = extract<63:56>(v2050)
  t280 = extract<55:48>(v2050)
  t281 = extract<47:40>(v2050)
  t282 = extract<39:32>(v2050)
  t283 = extract<31:24>(v2050)
  t284 = extract<23:16>(v2050)
  t285 = extract<15:8>(v2050)
  t286 = extract<63:56>(v2054)
  t287 = extract<55:48>(v2054)
  t288 = extract<47:40>(v2054)
  t289 = extract<39:32>(v2054)
  t290 = extract<31:24>(v2054)
  t291 = extract<23:16>(v2054)
  t292 = extract<15:8>(v2054)
  t293 = extract<63:56>(v2058)
  t294 = extract<55:48>(v2058)
  t295 = extract<47:40>(v2058)
  t296 = extract<39:32>(v2058)
  t297 = extract<31:24>(v2058)
  t298 = extract<23:16>(v2058)
  t299 = extract<15:8>(v2058)
  t300 = extract<63:56>(v2056)
  t301 = extract<55:48>(v2056)
  t302 = extract<47:40>(v2056)
  t303 = extract<39:32>(v2056)
  t304 = extract<31:24>(v2056)
  t305 = extract<23:16>(v2056)
  t306 = extract<15:8>(v2056)
  t307 = extract<63:56>(v2051)
  t308 = extract<55:48>(v2051)
  t309 = extract<47:40>(v2051)
  t310 = extract<39:32>(v2051)
  t311 = extract<31:24>(v2051)
  t312 = extract<23:16>(v2051)
  t313 = extract<15:8>(v2051)
  t314 = extract<63:56>(v2053)
  t315 = extract<55:48>(v2053)
  t316 = extract<47:40>(v2053)
  t317 = extract<39:32>(v2053)
  t318 = extract<31:24>(v2053)
  t319 = extract<23:16>(v2053)
  t320 = extract<15:8>(v2053)
  t321 = extract<63:56>(v2055)
  t322 = extract<55:48>(v2055)
  t323 = extract<47:40>(v2055)
  t324 = extract<39:32>(v2055)
  t325 = extract<31:24>(v2055)
  t326 = extract<23:16>(v2055)
  t327 = extract<15:8>(v2055)
  t328 = extract<63:56>(v2057)
  t329 = extract<55:48>(v2057)
  t330 = extract<47:40>(v2057)
  t331 = extract<39:32>(v2057)
  t332 = extract<31:24>(v2057)
  t333 = extract<23:16>(v2057)
  t334 = extract<15:8>(v2057)
  t335 = extract<63:56>(v2403)
  t336 = extract<55:48>(v2403)
  t337 = extract<47:40>(v2403)
  t338 = extract<39:32>(v2403)
  t339 = extract<31:24>(v2403)
  t340 = extract<23:16>(v2403)
  t341 = extract<15:8>(v2403)
  t342 = extract<63:56>(v2059)
  t343 = extract<55:48>(v2059)
  t344 = extract<47:40>(v2059)
  t345 = extract<39:32>(v2059)
  t346 = extract<31:24>(v2059)
  t347 = extract<23:16>(v2059)
  t348 = extract<15:8>(v2059)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v2792)
  t357 = extract<55:48>(v2792)
  t358 = extract<47:40>(v2792)
  t359 = extract<39:32>(v2792)
  t360 = extract<31:24>(v2792)
  t361 = extract<23:16>(v2792)
  t362 = extract<15:8>(v2792)
  t363 = (v3218 - v3225)
  t364 = ((v3240 == 1) ? 0x1 : 0x0)
  t365 = (v3211 - v3248)
  t366 = ((v3263 == 1) ? 0x1 : 0x0)
  t367 = (v3204 - v3271)
  t368 = ((v3286 == 1) ? 0x1 : 0x0)
  t369 = extract<63:56>(v3739)
  t370 = extract<55:48>(v3739)
  t371 = extract<47:40>(v3739)
  t372 = extract<39:32>(v3739)
  t373 = extract<31:24>(v3739)
  t374 = extract<23:16>(v3739)
  t375 = extract<15:8>(v3739)
  t376 = extract<63:56>(v3760)
  t377 = extract<55:48>(v3760)
  t378 = extract<47:40>(v3760)
  t379 = extract<39:32>(v3760)
  t380 = extract<31:24>(v3760)
  t381 = extract<23:16>(v3760)
  t382 = extract<15:8>(v3760)
  t383 = (v4120 - v4127)
  t384 = (extract<31:0>(v4139) & extract<31:0>(v4069))
  t385 = extract<63:56>(v4180)
  t386 = extract<55:48>(v4180)
  t387 = extract<47:40>(v4180)
  t388 = extract<39:32>(v4180)
  t389 = extract<31:24>(v4180)
  t390 = extract<23:16>(v4180)
  t391 = extract<15:8>(v4180)
  t392 = (v4486 - v4493)
  t393 = (0x1 & ((v4409 == 1) ? 0x1 : 0x0))
  t394 = zext<?>(v4552)
  t395 = (extract<31:0>(v4556) & v4553)
  t396 = extract<63:56>(v4559)
  t397 = extract<55:48>(v4559)
  t398 = extract<47:40>(v4559)
  t399 = extract<39:32>(v4559)
  t400 = extract<31:24>(v4558)
  t401 = extract<23:16>(v4558)
  t402 = extract<15:8>(v4558)
  t403 = extract<63:56>(v4588)
  t404 = extract<55:48>(v4588)
  t405 = extract<47:40>(v4588)
  t406 = extract<39:32>(v4588)
  t407 = extract<31:24>(v4588)
  t408 = extract<23:16>(v4588)
  t409 = extract<15:8>(v4588)
  t410 = extract<63:56>(v4770)
  t411 = extract<55:48>(v4770)
  t412 = extract<47:40>(v4770)
  t413 = extract<39:32>(v4770)
  t414 = extract<31:24>(v4770)
  t415 = extract<23:16>(v4770)
  t416 = extract<15:8>(v4770)
  t417 = extract<63:56>(v4149)
  t418 = extract<55:48>(v4149)
  t419 = extract<47:40>(v4149)
  t420 = extract<39:32>(v4149)
  t421 = extract<31:24>(v4149)
  t422 = extract<23:16>(v4149)
  t423 = extract<15:8>(v4149)
  t424 = ((((v3263 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0)) & ((v3240 == 1) ? 0x1 : 0x0))
  t425 = zext<?>(v4846)
  t426 = (v4847 & 0x1)
  t427 = extract<63:56>(v4851)
  t428 = extract<55:48>(v4851)
  t429 = extract<47:40>(v4851)
  t430 = extract<39:32>(v4851)
  t431 = extract<31:24>(v4850)
  t432 = extract<23:16>(v4850)
  t433 = extract<15:8>(v4850)
  t434 = extract<63:56>(v5072)
  t435 = extract<55:48>(v5072)
  t436 = extract<47:40>(v5072)
  t437 = extract<39:32>(v5072)
  t438 = extract<31:24>(v5072)
  t439 = extract<23:16>(v5072)
  t440 = extract<15:8>(v5072)
  t441 = extract<63:56>(v5142)
  t442 = extract<55:48>(v5142)
  t443 = extract<47:40>(v5142)
  t444 = extract<39:32>(v5142)
  t445 = extract<31:24>(v5142)
  t446 = extract<23:16>(v5142)
  t447 = extract<15:8>(v5142)
  t448 = (extract<31:0>(v5280) & 0x5c79be3)
  t449 = (v5264 - v5241)
  t450 = (extract<31:0>(v5273) + zext<?>(v5297))
  t451 = (v5264 - v5312)
  t452 = (v5303 - (v5287 + zext<?>(v5321)))
  t453 = (v5327 + 0x6e3cdf1)
  t454 = extract<63:56>(v5445)
  t455 = extract<55:48>(v5445)
  t456 = extract<47:40>(v5445)
  t457 = extract<39:32>(v5445)
  t458 = extract<31:24>(v5445)
  t459 = extract<23:16>(v5445)
  t460 = extract<15:8>(v5445)
  t461 = extract<63:56>(v5437)
  t462 = extract<55:48>(v5437)
  t463 = extract<47:40>(v5437)
  t464 = extract<39:32>(v5437)
  t465 = extract<31:24>(v5437)
  t466 = extract<23:16>(v5437)
  t467 = extract<15:8>(v5437)
  t468 = extract<63:56>(v5483)
  t469 = extract<55:48>(v5483)
  t470 = extract<47:40>(v5483)
  t471 = extract<39:32>(v5483)
  t472 = extract<31:24>(v5483)
  t473 = extract<23:16>(v5483)
  t474 = extract<15:8>(v5483)
  t475 = extract<63:56>(v5536)
  t476 = extract<55:48>(v5536)
  t477 = extract<47:40>(v5536)
  t478 = extract<39:32>(v5536)
  t479 = extract<31:24>(v5536)
  t480 = extract<23:16>(v5536)
  t481 = extract<15:8>(v5536)
  t482 = (0x1 | v4558)
  t483 = ((((v3286 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)) & ((v3263 == 1) ? 0x1 : 0x0))
  t484 = zext<?>(v5813)
  t485 = (v5814 & 0x1)
  t486 = extract<63:56>(v6097)
  t487 = extract<55:48>(v6097)
  t488 = extract<47:40>(v6097)
  t489 = extract<39:32>(v6097)
  t490 = extract<31:24>(v6097)
  t491 = extract<23:16>(v6097)
  t492 = extract<15:8>(v6097)
  t493 = extract<63:56>(v6369)
  t494 = extract<55:48>(v6369)
  t495 = extract<47:40>(v6369)
  t496 = extract<39:32>(v6369)
  t497 = extract<31:24>(v6369)
  t498 = extract<23:16>(v6369)
  t499 = extract<15:8>(v6369)
  t500 = extract<63:56>(v6450)
  t501 = extract<55:48>(v6450)
  t502 = extract<47:40>(v6450)
  t503 = extract<39:32>(v6450)
  t504 = extract<31:24>(v6450)
  t505 = extract<23:16>(v6450)
  t506 = extract<15:8>(v6450)
  t507 = extract<63:56>(v6687)
  t508 = extract<55:48>(v6687)
  t509 = extract<47:40>(v6687)
  t510 = extract<39:32>(v6687)
  t511 = extract<31:24>(v6687)
  t512 = extract<23:16>(v6687)
  t513 = extract<15:8>(v6687)
  t514 = extract<63:56>(v6663)
  t515 = extract<55:48>(v6663)
  t516 = extract<47:40>(v6663)
  t517 = extract<39:32>(v6663)
  t518 = extract<31:24>(v6663)
  t519 = extract<23:16>(v6663)
  t520 = extract<15:8>(v6663)
  t521 = extract<63:56>(v6685)
  t522 = extract<55:48>(v6685)
  t523 = extract<47:40>(v6685)
  t524 = extract<39:32>(v6685)
  t525 = extract<31:24>(v6685)
  t526 = extract<23:16>(v6685)
  t527 = extract<15:8>(v6685)
  t528 = extract<63:56>(v6671)
  t529 = extract<55:48>(v6671)
  t530 = extract<47:40>(v6671)
  t531 = extract<39:32>(v6671)
  t532 = extract<31:24>(v6671)
  t533 = extract<23:16>(v6671)
  t534 = extract<15:8>(v6671)
  t535 = extract<63:56>(v6703)
  t536 = extract<55:48>(v6703)
  t537 = extract<47:40>(v6703)
  t538 = extract<39:32>(v6703)
  t539 = extract<31:24>(v6703)
  t540 = extract<23:16>(v6703)
  t541 = extract<15:8>(v6703)
  t542 = extract<63:56>(v6701)
  t543 = extract<55:48>(v6701)
  t544 = extract<47:40>(v6701)
  t545 = extract<39:32>(v6701)
  t546 = extract<31:24>(v6701)
  t547 = extract<23:16>(v6701)
  t548 = extract<15:8>(v6701)
  t549 = (v6983 - 0x40)
  t550 = (v6983 - 0x320)
  t551 = extract<63:56>(v6918)
  t552 = extract<55:48>(v6918)
  t553 = extract<47:40>(v6918)
  t554 = extract<39:32>(v6918)
  t555 = extract<31:24>(v6918)
  t556 = extract<23:16>(v6918)
  t557 = extract<15:8>(v6918)
  t558 = extract<63:56>(v6983)
  t559 = extract<55:48>(v6983)
  t560 = extract<47:40>(v6983)
  t561 = extract<39:32>(v6983)
  t562 = extract<31:24>(v6983)
  t563 = extract<23:16>(v6983)
  t564 = extract<15:8>(v6983)
  t565 = extract<63:56>(v6920)
  t566 = extract<55:48>(v6920)
  t567 = extract<47:40>(v6920)
  t568 = extract<39:32>(v6920)
  t569 = extract<31:24>(v6920)
  t570 = extract<23:16>(v6920)
  t571 = extract<15:8>(v6920)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419d446e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429930b8: mov rbp, rsp
    rbp = v2770;

    // 0x1429930c2: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1429930c7: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1429930d3: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1429930e2: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1429930fd: mov r10, rdi
    r10 = v2839;

    // 0x142993111: mov rdi, rcx
    rdi = v2820;

    // 0x14299311b: mov rcx, r8
    rcx = v2794;

    // 0x142993131: imul rax, r10
    rax = v2887;

    // 0x142993184: mov rdi, rsi
    rdi = v2792;

    // 0x142993187: xor rdi, rax
    rdi = t1;

    // 0x14299318a: imul rdi, rax
    rdi = t2;

    // 0x14299318e: mov rcx, rdi
    rcx = v3000;

    // 0x142993191: shr rcx, 0x3c
    rcx = t3;

    // 0x142993195: mov r8, rdi
    r8 = v3000;

    // 0x142993198: shr r8, 0x20
    r8 = t4;

    // 0x14299319c: shr r8, cl
    r8 = t5;

    // 0x14299319f: xor r8, rdi
    r8 = t6;

    // 0x1429931a2: imul r8, rax
    r8 = t7;

    // 0x1429931b0: mov r9, rsi
    r9 = v2792;

    // 0x1429931b3: xor r9, rax
    r9 = t8;

    // 0x1429931b6: imul r9, rax
    r9 = t9;

    // 0x1429931ba: mov rcx, r9
    rcx = v3051;

    // 0x1429931bd: shr rcx, 0x3c
    rcx = t10;

    // 0x1429931c1: mov rdi, r9
    rdi = v3051;

    // 0x1429931c4: shr rdi, 0x20
    rdi = t11;

    // 0x1429931c8: shr rdi, cl
    rdi = t12;

    // 0x1429931cb: xor rdi, r9
    rdi = t13;

    // 0x1429931d8: mov r11, rsi
    r11 = v2792;

    // 0x1429931df: xor r11, r10
    r11 = t14;

    // 0x1429931e2: imul r11, r10
    r11 = t15;

    // 0x1429931e6: mov rcx, r11
    rcx = v3109;

    // 0x1429931e9: shr rcx, 0x3c
    rcx = t16;

    // 0x1429931ed: mov r9, r11
    r9 = v3109;

    // 0x1429931f0: shr r9, 0x20
    r9 = t17;

    // 0x1429931f4: shr r9, cl
    r9 = t18;

    // 0x1429931f7: imul rdi, rax
    rdi = t19;

    // 0x1429931fb: xor r9, r11
    r9 = t20;

    // 0x1429931fe: imul r9, r10
    r9 = t21;

    // 0x14299320c: mov r10, rsi
    r10 = v2792;

    // 0x14299320f: xor r10, rax
    r10 = t22;

    // 0x142993212: imul r10, rax
    r10 = t23;

    // 0x142993216: mov rcx, r10
    rcx = v3164;

    // 0x142993219: shr rcx, 0x3c
    rcx = t24;

    // 0x14299321d: mov r11, r10
    r11 = v3164;

    // 0x142993220: shr r11, 0x20
    r11 = t25;

    // 0x142993224: shr r11, cl
    r11 = t26;

    // 0x142993227: xor r11, r10
    r11 = t27;

    // 0x14299322a: imul r11, rax
    r11 = t28;

    // 0x14299322e: xor rdi, r8
    rdi = t29;

    // 0x142993231: xor r9, r8
    r9 = t30;

    // 0x142993234: xor r11, r8
    r11 = t31;

    // 0x142993246: setne al
    rax = t32;

    // 0x14299325d: setne r10b
    r10 = t33;

    // 0x142993274: setne bl
    rbx = t34;

    // 0x14299327b: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14299328d: mov r15, rcx
    r15 = v3294;

    // 0x142993290: mov rsi, rcx
    rsi = v3294;

    // 0x142993293: xor r15, r14
    r15 = v3296;

    // 0x14299329a: mov rcx, r15
    rcx = v3309;

    // 0x1429932a1: mov r11, r15
    r11 = v3309;

    // 0x1429932b9: mov r13, rsi
    r13 = v3300;

    // 0x1429932bc: xor r13, r12
    r13 = v3349;

    // 0x1429932c3: mov rcx, r13
    rcx = v3360;

    // 0x1429932ca: mov rdx, r13
    rdx = v3360;

    // 0x1429932e5: mov r9, rdx
    r9 = v3407;

    // 0x142993309: mov r14, rsi
    r14 = v3300;

    // 0x14299330c: xor r14, r11
    r14 = v3436;

    // 0x142993313: mov rcx, r14
    rcx = v3458;

    // 0x14299331a: mov r15, r14
    r15 = v3458;

    // 0x142993350: mov r15, rsi
    r15 = v3300;

    // 0x142993353: xor r15, r14
    r15 = v3535;

    // 0x14299335a: mov rcx, r15
    rcx = v3546;

    // 0x142993361: mov r12, r15
    r12 = v3546;

    // 0x14299338f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2863;

    // 0x14299339b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2839;

    // 0x1429933b9: or r10, rbx
    r10 = t35;

    // 0x1429933bc: or rax, r10
    rax = t36;

    // 0x1429933bf: or rax, qword ptr [rbp - 0x18]
    rax = v3693;

    // 0x1429933c3: or rax, r14
    rax = t37;

    // 0x1429933d0: imul rcx, rax
    rcx = t38;

    // 0x1429933de: mul rdx
    rax = t39;
    rdx = t40;

    // 0x1429933e1: mov rsi, rax
    rsi = v3722;

    // 0x1429933e4: add rdx, rcx
    rdx = t41;

    // 0x1429933f1: add rsi, rcx
    rsi = t42;

    // 0x142993405: adc rax, rdx
    rax = t43;

    // 0x14299340f: mov r9, qword ptr [rbp - 0x28]
    r9 = v2673;

    // 0x142993413: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x142993424: mov rbx, rax
    rbx = v3781;

    // 0x142993427: xor rbx, r10
    rbx = t44;

    // 0x14299342a: imul rbx, r10
    rbx = t45;

    // 0x14299342e: mov rcx, rbx
    rcx = v3794;

    // 0x142993431: shr rcx, 0x3c
    rcx = t46;

    // 0x142993435: mov rdx, rbx
    rdx = v3794;

    // 0x142993438: shr rdx, 0x20
    rdx = t47;

    // 0x14299343c: shr rdx, cl
    rdx = t48;

    // 0x14299343f: xor rdx, rbx
    rdx = t49;

    // 0x14299344c: mov r15, rax
    r15 = v3781;

    // 0x14299344f: xor r15, r14
    r15 = t50;

    // 0x142993452: imul r15, r14
    r15 = t51;

    // 0x142993456: mov rcx, r15
    rcx = v3841;

    // 0x142993459: shr rcx, 0x3c
    rcx = t52;

    // 0x14299345d: mov rbx, r15
    rbx = v3841;

    // 0x142993460: shr rbx, 0x20
    rbx = t53;

    // 0x142993464: shr rbx, cl
    rbx = t54;

    // 0x142993467: imul rdx, r10
    rdx = t55;

    // 0x14299346b: xor rbx, r15
    rbx = t56;

    // 0x14299346e: imul rbx, r14
    rbx = t57;

    // 0x142993472: xor rbx, rdx
    rbx = t58;

    // 0x14299347f: mov r15, rax
    r15 = v3781;

    // 0x142993482: xor r15, r14
    r15 = t59;

    // 0x142993485: imul r15, r14
    r15 = t60;

    // 0x142993489: mov rcx, r15
    rcx = v3903;

    // 0x14299348c: shr rcx, 0x3c
    rcx = t61;

    // 0x142993490: mov r12, r15
    r12 = v3903;

    // 0x142993493: shr r12, 0x20
    r12 = t62;

    // 0x142993497: shr r12, cl
    r12 = t63;

    // 0x1429934a4: add r10, rbx
    r10 = t64;

    // 0x1429934a7: xor r12, r15
    r12 = t65;

    // 0x1429934aa: imul r12, r14
    r12 = t66;

    // 0x1429934ae: xor r12, rdx
    r12 = t67;

    // 0x1429934bb: xor r14, r12
    r14 = t68;

    // 0x1429934c8: mov r15, rax
    r15 = v3781;

    // 0x1429934cb: xor r15, rbx
    r15 = t69;

    // 0x1429934ce: imul r15, rbx
    r15 = t70;

    // 0x1429934d2: mov rcx, r15
    rcx = v3980;

    // 0x1429934d5: shr rcx, 0x3c
    rcx = t71;

    // 0x1429934d9: mov r12, r15
    r12 = v3980;

    // 0x1429934dc: shr r12, 0x20
    r12 = t72;

    // 0x1429934e0: shr r12, cl
    r12 = t73;

    // 0x1429934e3: xor r12, r15
    r12 = t74;

    // 0x1429934e6: imul r12, rbx
    r12 = t75;

    // 0x1429934ea: xor r12, rdx
    r12 = t76;

    // 0x1429934f7: xor rcx, r12
    rcx = t77;

    // 0x1429934fa: mov r12, r9
    r12 = v3779;

    // 0x142993511: or rcx, r14
    rcx = t78;

    // 0x142993514: sete bl
    rbx = t79;

    // 0x142993521: xor rax, r14
    rax = t80;

    // 0x142993524: imul rax, r14
    rax = t81;

    // 0x142993528: mov rcx, rax
    rcx = v4080;

    // 0x14299352b: shr rcx, 0x3c
    rcx = t82;

    // 0x14299352f: mov r15, rax
    r15 = v4080;

    // 0x142993532: shr r15, 0x20
    r15 = t83;

    // 0x142993536: shr r15, cl
    r15 = t84;

    // 0x142993539: xor r15, rax
    r15 = t85;

    // 0x14299353c: imul r15, r14
    r15 = t86;

    // 0x142993540: xor r15, rdx
    r15 = t87;

    // 0x142993556: sete r13b
    r13 = t88;

    // 0x14299355a: and r13d, ebx
    r13 = t89;

    // 0x14299355d: imul r13, r10
    r13 = t90;

    // 0x142993576: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142993588: mov rax, rcx
    rax = v4174;

    // 0x14299358b: mov r15, rcx
    r15 = v4174;

    // 0x14299358e: xor rax, r10
    rax = t91;

    // 0x142993591: imul rax, r10
    rax = t92;

    // 0x142993595: mov rcx, rax
    rcx = v4189;

    // 0x142993598: shr rcx, 0x3c
    rcx = t93;

    // 0x14299359c: mov rdx, rax
    rdx = v4189;

    // 0x14299359f: shr rdx, 0x20
    rdx = t94;

    // 0x1429935a3: shr rdx, cl
    rdx = t95;

    // 0x1429935a6: xor rdx, rax
    rdx = t96;

    // 0x1429935b3: mov r14, r15
    r14 = v4180;

    // 0x1429935b6: xor r14, rbx
    r14 = t97;

    // 0x1429935b9: imul r14, rbx
    r14 = t98;

    // 0x1429935bd: mov rcx, r14
    rcx = v4236;

    // 0x1429935c0: shr rcx, 0x3c
    rcx = t99;

    // 0x1429935c4: mov rsi, r14
    rsi = v4236;

    // 0x1429935c7: shr rsi, 0x20
    rsi = t100;

    // 0x1429935cb: shr rsi, cl
    rsi = t101;

    // 0x1429935ce: imul rdx, r10
    rdx = t102;

    // 0x1429935d2: xor rsi, r14
    rsi = t103;

    // 0x1429935d5: imul rsi, rbx
    rsi = t104;

    // 0x1429935d9: xor rdx, rsi
    rdx = t105;

    // 0x1429935e6: mov rbx, r15
    rbx = v4180;

    // 0x1429935e9: xor rbx, r10
    rbx = t106;

    // 0x1429935ec: imul rbx, r10
    rbx = t107;

    // 0x1429935f0: mov rcx, rbx
    rcx = v4298;

    // 0x1429935f3: shr rcx, 0x3c
    rcx = t108;

    // 0x1429935f7: mov r14, rbx
    r14 = v4298;

    // 0x1429935fa: shr r14, 0x20
    r14 = t109;

    // 0x1429935fe: shr r14, cl
    r14 = t110;

    // 0x14299360b: xor rcx, rdx
    rcx = t111;

    // 0x14299360e: xor r14, rbx
    r14 = t112;

    // 0x142993611: imul r14, r10
    r14 = t113;

    // 0x142993615: xor r14, rsi
    r14 = t114;

    // 0x142993622: xor r10, r14
    r10 = t115;

    // 0x14299363c: sub rdx, r13
    rdx = t116;

    // 0x14299363f: imul rdx, rax
    rdx = v4392;

    // 0x142993643: or r10, rcx
    r10 = t117;

    // 0x142993646: sete bl
    rbx = t118;

    // 0x142993653: mov r14, r15
    r14 = v4180;

    // 0x142993656: mov rax, r15
    rax = v4180;

    // 0x142993660: xor r14, r10
    r14 = t119;

    // 0x142993663: imul r14, r10
    r14 = t120;

    // 0x142993667: mov rcx, r14
    rcx = v4437;

    // 0x14299366a: shr rcx, 0x3c
    rcx = t121;

    // 0x14299366e: mov r15, r14
    r15 = v4437;

    // 0x142993671: shr r15, 0x20
    r15 = t122;

    // 0x142993675: shr r15, cl
    r15 = t123;

    // 0x142993678: xor r15, r14
    r15 = t124;

    // 0x14299367b: imul r15, r10
    r15 = t125;

    // 0x142993682: and r10b, bl
    r10 = t126;

    // 0x142993685: xor r15, rsi
    r15 = t127;

    // 0x142993697: sete bl
    rbx = t128;

    // 0x14299369a: mov r15, rbx
    r15 = v4510;

    // 0x1429936a7: xor rax, rbx
    rax = t129;

    // 0x1429936aa: imul rax, rbx
    rax = t130;

    // 0x1429936ae: mov rcx, rax
    rcx = v4523;

    // 0x1429936b1: shr rcx, 0x3c
    rcx = t131;

    // 0x1429936b5: mov r14, rax
    r14 = v4523;

    // 0x1429936b8: shr r14, 0x20
    r14 = t132;

    // 0x1429936bc: shr r14, cl
    r14 = t133;

    // 0x1429936bf: movzx ecx, r10b
    rcx = t134;

    // 0x1429936c3: mov r9, r15
    r9 = v4512;

    // 0x1429936c6: and r9d, ecx
    r9 = t135;

    // 0x1429936cd: xor r14, rax
    r14 = t136;

    // 0x1429936d0: imul r14, rbx
    r14 = t137;

    // 0x1429936d4: xor r14, rsi
    r14 = t138;

    // 0x1429936de: lea rax, [rdx + r13]
    rax = t139;

    // 0x1429936e2: sub r14, rax
    r14 = t140;

    // 0x1429936ef: add r15, r14
    r15 = t141;

    // 0x1429936f2: imul r15, r9
    r15 = t142;

    // 0x142993703: mov rbx, rdi
    rbx = v3618;

    // 0x142993717: mov r14, qword ptr [rbp - 0x20]
    r14 = v2792;

    // 0x14299371b: xor r14, r10
    r14 = t143;

    // 0x14299371e: imul r14, r10
    r14 = t144;

    // 0x142993722: mov rcx, r14
    rcx = v4662;

    // 0x142993725: shr rcx, 0x3c
    rcx = t145;

    // 0x142993729: mov rdi, r14
    rdi = v4662;

    // 0x14299372c: shr rdi, 0x20
    rdi = t146;

    // 0x142993730: shr rdi, cl
    rdi = t147;

    // 0x142993733: xor rdi, r14
    rdi = t148;

    // 0x142993736: imul rdi, r10
    rdi = t149;

    // 0x14299373a: xor rdi, r8
    rdi = t150;

    // 0x14299373d: add rax, r15
    rax = t151;

    // 0x142993740: add r15, rdx
    r15 = t152;

    // 0x142993759: sub rdx, rax
    rdx = t153;

    // 0x142993763: imul rdx, rcx
    rdx = v4745;

    // 0x142993767: sub rdi, r13
    rdi = t154;

    // 0x142993771: mov r9, r13
    r9 = v4149;

    // 0x14299377b: mov rcx, rdi
    rcx = v4770;

    // 0x14299377e: sub rcx, r15
    rcx = t155;

    // 0x142993781: sub rcx, rdx
    rcx = t156;

    // 0x14299378e: add r10, rcx
    r10 = t157;

    // 0x142993791: mov cl, byte ptr [rbp - 2]
    rcx = t158;

    // 0x142993794: and cl, byte ptr [rbp - 1]
    rcx = t159;

    // 0x142993797: and cl, byte ptr [rbp - 3]
    rcx = t160;

    // 0x14299379a: movzx ecx, cl
    rcx = t161;

    // 0x14299379d: and ecx, r8d
    rcx = t162;

    // 0x1429937a4: imul r10, rcx
    r10 = t163;

    // 0x1429937a8: lea rsi, [rdx + r10]
    rsi = t164;

    // 0x1429937b6: sub r8, rax
    r8 = t165;

    // 0x1429937b9: sub r8, rsi
    r8 = t166;

    // 0x1429937c0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2839;

    // 0x1429937cd: mov r13, qword ptr [rbp - 0x48]
    r13 = v3605;

    // 0x1429937de: mov r14, qword ptr [rbp - 0x70]
    r14 = v3300;

    // 0x1429937e2: xor r14, r11
    r14 = v4927;

    // 0x1429937e9: mov rcx, r14
    rcx = v4938;

    // 0x1429937f0: mov rdi, r14
    rdi = v4938;

    // 0x142993809: mov rcx, rdi
    rcx = v4978;

    // 0x14299380c: sub rcx, rax
    rcx = t167;

    // 0x14299380f: sub rcx, rdx
    rcx = t168;

    // 0x142993812: sub rcx, r10
    rcx = t169;

    // 0x142993819: imul r8, r12
    r8 = v4885;

    // 0x142993824: sub rcx, r8
    rcx = t170;

    // 0x142993831: add rax, rcx
    rax = t171;

    // 0x142993834: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2673;

    // 0x142993838: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x142993842: add rcx, r9
    rcx = t172;

    // 0x142993849: add r15, rcx
    r15 = t173;

    // 0x14299384c: add r15, rsi
    r15 = t174;

    // 0x14299384f: add r15, r8
    r15 = t175;

    // 0x142993856: mov r14, r13
    r14 = v4920;

    // 0x142993867: add r15, rcx
    r15 = t176;

    // 0x14299386a: add r15, rax
    r15 = v5134;

    // 0x142993871: mov rdx, qword ptr [rdi + 8]
    rdx = v2048;

    // 0x142993883: imul rsi, rdx
    rsi = t177;

    // 0x142993887: mov rax, qword ptr [rbp - 0x60]
    rax = v4753;

    // 0x14299388f: or rax, qword ptr [rbp - 0x18]
    rax = t178;

    // 0x142993893: mov rcx, rax
    rcx = v5180;

    // 0x142993896: or rcx, qword ptr [rbp - 0x20]
    rcx = t179;

    // 0x14299389a: mov r10, rcx
    r10 = v5189;

    // 0x14299389d: imul r10, rdx
    r10 = t180;

    // 0x1429938af: imul r9, r10
    r9 = t181;

    // 0x1429938b3: add r9, rsi
    r9 = t182;

    // 0x1429938b6: imul rdx, r11
    rdx = t183;

    // 0x1429938ba: mov rsi, qword ptr [rdi + 0x88]
    rsi = v2058;

    // 0x1429938cb: and rbx, rsi
    rbx = t184;

    // 0x1429938ce: add rbx, rbx
    rbx = t185;

    // 0x1429938db: lea r11, [rsi + r8]
    r11 = t186;

    // 0x1429938df: mov r15, r11
    r15 = v5243;

    // 0x1429938e2: sub r11, rbx
    r11 = t187;

    // 0x1429938e5: or r14, r12
    r14 = v5022;

    // 0x1429938f2: and r15, r13
    r15 = t188;

    // 0x1429938f5: mov rbx, rsi
    rbx = v5222;

    // 0x1429938f8: shr rbx, 0x25
    rbx = t189;

    // 0x1429938fc: shr rsi, 0x24
    rsi = t190;

    // 0x142993900: and esi, 0x5c79be3
    rsi = t191;

    // 0x142993909: adc ebx, 0
    rbx = t192;

    // 0x14299390c: and r11, r13
    r11 = t193;

    // 0x142993912: sbb ebx, esi
    rbx = t194;

    // 0x142993914: mov rsi, rdi
    rsi = v5057;

    // 0x142993917: mov r12, qword ptr [rdi + 0x30]
    r12 = v2050;

    // 0x14299391b: mov r13, qword ptr [rdi + 0x100]
    r13 = v2055;

    // 0x142993949: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2895;

    // 0x142993950: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2940;

    // 0x142993965: imul r10, rsi
    r10 = t195;

    // 0x142993969: add r11, rdx
    r11 = t196;

    // 0x14299396c: add ebx, 0x6e3cdf1
    rbx = t197;

    // 0x142993972: shl rbx, 0x25
    rbx = t198;

    // 0x142993976: add r11, rbx
    r11 = t199;

    // 0x142993979: add r11, r10
    r11 = t200;

    // 0x14299397c: imul r11, r14
    r11 = v5425;

    // 0x142993980: add r11, r9
    r11 = t201;

    // 0x142993983: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5142;

    // 0x142993987: mov r10, qword ptr [rbp - 0x28]
    r10 = v2673;

    // 0x142993992: sub r13, r12
    r13 = t202;

    // 0x142993995: imul r13, r14
    r13 = v5471;

    // 0x142993999: add r13, r12
    r13 = t203;

    // 0x1429939a0: or rcx, r14
    rcx = t204;

    // 0x1429939b4: imul rdx, rcx
    rdx = t205;

    // 0x1429939c2: add rcx, rdx
    rcx = t206;

    // 0x1429939c5: imul rcx, qword ptr [rbp - 0x78]
    rcx = t207;

    // 0x1429939df: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3300;

    // 0x1429939f5: mov rcx, rax
    rcx = v5561;

    // 0x1429939fc: add rcx, r8
    rcx = v5557;

    // 0x142993a15: add rdx, rax
    rdx = v5581;

    // 0x142993a18: add rsi, rax
    rsi = v5581;

    // 0x142993a20: add rcx, rdx
    rcx = v5611;

    // 0x142993a23: sub rsi, rdx
    rsi = v5603;

    // 0x142993a2a: add rsi, rcx
    rsi = v5615;

    // 0x142993a3e: mov r12, qword ptr [rbp - 0x80]
    r12 = v5344;

    // 0x142993a42: mov rax, r12
    rax = v5656;

    // 0x142993a48: mov r9, rax
    r9 = v5660;

    // 0x142993a55: mov rax, r12
    rax = v5656;

    // 0x142993a5c: add rdx, rax
    rdx = v5671;

    // 0x142993a63: add r10, rdx
    r10 = v5675;

    // 0x142993a6c: mov r8, qword ptr [rbp - 0x40]
    r8 = v2863;

    // 0x142993a7a: or r8d, dword ptr [rbp - 0x18]
    r8 = t208;

    // 0x142993a7e: mov r13, r8
    r13 = v5723;

    // 0x142993a8f: mov rcx, r8
    rcx = v5732;

    // 0x142993aa0: mov rax, r8
    rax = v5732;

    // 0x142993aa6: mov rbx, rax
    rbx = v5748;

    // 0x142993aa9: add rdx, rcx
    rdx = v5740;

    // 0x142993ab0: mov rcx, r13
    rcx = v5763;

    // 0x142993ab7: add rcx, rdx
    rcx = v5755;

    // 0x142993aba: add rbx, r9
    rbx = v5665;

    // 0x142993ac0: mov al, byte ptr [rbp - 1]
    rax = t209;

    // 0x142993ac3: and al, byte ptr [rbp - 3]
    rax = t210;

    // 0x142993ac6: and al, byte ptr [rbp - 2]
    rax = t211;

    // 0x142993ac9: movzx esi, al
    rsi = t212;

    // 0x142993acc: and esi, r11d
    rsi = t213;

    // 0x142993ae7: mov rax, r12
    rax = v5656;

    // 0x142993aed: mov r9, rax
    r9 = v5835;

    // 0x142993af0: add rdx, r11
    rdx = v5827;

    // 0x142993af7: add r10, rdx
    r10 = v5842;

    // 0x142993b08: mov rax, r8
    rax = v5732;

    // 0x142993b0e: mov r8, rax
    r8 = v5870;

    // 0x142993b11: add rdx, r14
    rdx = v5862;

    // 0x142993b18: add r13, rdx
    r13 = v5877;

    // 0x142993b1b: add r9, rax
    r9 = v5870;

    // 0x142993b29: add rbx, r9
    rbx = v5917;

    // 0x142993b33: mov rax, r12
    rax = v5656;

    // 0x142993b43: add rdx, r15
    rdx = v5937;

    // 0x142993b4a: add rdi, rdx
    rdi = v5950;

    // 0x142993b4d: add rax, r8
    rax = v5875;

    // 0x142993b53: sub rax, r9
    rax = v5970;

    // 0x142993b56: sbb rdi, r10
    rdi = v5978;

    // 0x142993b59: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3668;

    // 0x142993b68: add rax, rbx
    rax = v5921;

    // 0x142993b6e: mov r12, qword ptr [rbp - 0x28]
    r12 = v2673;

    // 0x142993b8c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2863;

    // 0x142993b93: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2794;

    // 0x142993b97: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4180;

    // 0x142993b9e: sub rcx, rdx
    rcx = t214;

    // 0x142993ba1: add rcx, rax
    rcx = t215;

    // 0x142993bae: add rax, rcx
    rax = t216;

    // 0x142993bb1: imul rax, qword ptr [rbp - 0x88]
    rax = v6085;

    // 0x142993bb9: add rax, rdx
    rax = t217;

    // 0x142993bc4: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3760;

    // 0x142993bcb: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5357;

    // 0x142993bd6: mov rax, qword ptr [rbp - 0xc8]
    rax = v3739;

    // 0x142993be0: add rdx, rcx
    rdx = v6120;

    // 0x142993be3: add rdx, qword ptr [rbp - 0xd0]
    rdx = v4040;

    // 0x142993c14: mov r9, qword ptr [rbp - 0xf8]
    r9 = v2807;

    // 0x142993c1b: mov rdx, r9
    rdx = v6188;

    // 0x142993c1e: sub rdx, qword ptr [rbp - 0x98]
    rdx = t218;

    // 0x142993c2f: add rcx, rdx
    rcx = t219;

    // 0x142993c32: add rdx, qword ptr [rbp - 0xc0]
    rdx = t220;

    // 0x142993c39: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4372;

    // 0x142993c3d: imul rcx, rdi
    rcx = v6202;

    // 0x142993c41: sub rdx, rcx
    rdx = t221;

    // 0x142993c4e: add rsi, rdx
    rsi = t222;

    // 0x142993c51: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4559;

    // 0x142993c55: imul rsi, rdx
    rsi = t223;

    // 0x142993c59: or rdx, rdi
    rdx = t224;

    // 0x142993c5c: imul rax, rdx
    rax = t225;

    // 0x142993c60: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5059;

    // 0x142993c67: sub r8, rax
    r8 = t226;

    // 0x142993c74: add rdi, r8
    rdi = t227;

    // 0x142993c77: add r8, qword ptr [rbp - 0x30]
    r8 = t228;

    // 0x142993c7b: mov r10, qword ptr [rbp - 0x60]
    r10 = v4753;

    // 0x142993c7f: imul rdi, r10
    rdi = v6271;

    // 0x142993c83: add rax, rdi
    rax = t229;

    // 0x142993c86: sub r8, rdi
    r8 = t230;

    // 0x142993c93: sub rdi, rax
    rdi = t231;

    // 0x142993c96: mov r11, qword ptr [rbp - 0x20]
    r11 = v4851;

    // 0x142993c9a: imul rdi, r11
    rdi = t232;

    // 0x142993c9e: sub r8, rdi
    r8 = t233;

    // 0x142993ca1: mov rbx, r8
    rbx = v6325;

    // 0x142993cae: add r8, rbx
    r8 = t234;

    // 0x142993cb1: add rdi, rax
    rdi = t235;

    // 0x142993cbe: add rax, rdi
    rax = t236;

    // 0x142993cc1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4920;

    // 0x142993cc9: add rax, r8
    rax = v6355;

    // 0x142993cd4: mov rax, qword ptr [rbp - 0xb8]
    rax = v4770;

    // 0x142993cdb: sub rax, rcx
    rax = t237;

    // 0x142993cde: sub rax, rsi
    rax = t238;

    // 0x142993ce1: mov rdi, rax
    rdi = v6398;

    // 0x142993cee: add rax, rdi
    rax = t239;

    // 0x142993cf1: add rcx, qword ptr [rbp - 0x38]
    rcx = t240;

    // 0x142993cf5: add rcx, rsi
    rcx = t241;

    // 0x142993d02: add rsi, rcx
    rsi = t242;

    // 0x142993d05: mov rdi, r11
    rdi = v6319;

    // 0x142993d08: imul rax, r11
    rax = t243;

    // 0x142993d0c: add rsi, rax
    rsi = t244;

    // 0x142993d21: imul rax, rdx
    rax = t245;

    // 0x142993d36: imul rsi, rdx
    rsi = t246;

    // 0x142993d44: add rcx, rsi
    rcx = t247;

    // 0x142993d47: imul rcx, r10
    rcx = v6491;

    // 0x142993d4b: sub rsi, rcx
    rsi = t248;

    // 0x142993d4e: imul rdi, rsi
    rdi = t249;

    // 0x142993d52: sub rsi, rdi
    rsi = t250;

    // 0x142993d5f: add rdx, rsi
    rdx = t251;

    // 0x142993d62: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v6525;

    // 0x142993d6a: sub rsi, rdx
    rsi = t252;

    // 0x142993d77: add rsi, r8
    rsi = t253;

    // 0x142993d7a: add rsi, 0xf119
    rsi = t254;

    // 0x142993d85: add rax, r9
    rax = t255;

    // 0x142993d88: add rax, rcx
    rax = t256;

    // 0x142993d8b: add rax, rdi
    rax = t257;

    // 0x142993d8e: add rax, rdx
    rax = t258;

    // 0x142993d91: add rax, rsi
    rax = v6591;

    // 0x142993d9e: add rcx, rax
    rcx = t259;

    // 0x142993da1: add rcx, qword ptr [rbp - 0x10]
    rcx = t260;

    // 0x142993dac: pop rbp
    rbp = v2057;

    // 0x140495c9c: mov rsp, r12
    rsp = v6028;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5437;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5483;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    rax = v5635;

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
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6097;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140043b58: mov rsi, r8
    rsi = v6657;

    // 0x140043b5b: mov rdi, rdx
    rdi = v6707;

    // 0x140043b5e: mov rbx, rcx
    rbx = v6651;

    // 0x140043b6b: mov rdx, rcx
    rdx = v6651;

    // 0x140043b6e: imul rdx, rax
    rdx = t261;

    // 0x140043b72: mov r15, rdx
    r15 = v6926;

    // 0x140043b75: shr r15, 0x20
    r15 = t262;

    // 0x140043b79: mov rcx, rdx
    rcx = v6926;

    // 0x140043b7c: shr rcx, 0x3c
    rcx = t263;

    // 0x140043b80: shr r15, cl
    r15 = t264;

    // 0x140043b83: movabs r12, 0x284e605932263a14
    r12 = 0x284e605932263a14;

    // 0x140043b8d: xor r15, rdx
    r15 = t265;

    // 0x140043b90: imul r15, rax
    r15 = t266;

    // 0x140043b94: xor r15, rbx
    r15 = t267;

    // 0x140043ba1: imul rax, r15
    rax = t268;

    // 0x140043baf: xor r8, rax
    r8 = t269;

    // 0x140043bb2: xor r13d, r13d
    r13 = 0x0;

    // 0x140043bb5: lea r14, [rsp + 0x30]
    r14 = 0x7fff001feec0;

    // 0x140043bba: mov rcx, r14
    rcx = v6997;

    // 0x14027c200: mov rax, rcx
    rax = v6999;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee00;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t270;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t271;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t272;
    *(uint8_t*)0x7fff001fee4e = t273;
    *(uint8_t*)0x7fff001fee4d = t274;
    *(uint8_t*)0x7fff001fee4c = t275;
    *(uint8_t*)0x7fff001fee4b = t276;
    *(uint8_t*)0x7fff001fee4a = t277;
    *(uint8_t*)0x7fff001fee49 = t278;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t279;
    *(uint8_t*)0x7fff001fee76 = t280;
    *(uint8_t*)0x7fff001fee75 = t281;
    *(uint8_t*)0x7fff001fee74 = t282;
    *(uint8_t*)0x7fff001fee73 = t283;
    *(uint8_t*)0x7fff001fee72 = t284;
    *(uint8_t*)0x7fff001fee71 = t285;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t286;
    *(uint8_t*)0x7fff001fee96 = t287;
    *(uint8_t*)0x7fff001fee95 = t288;
    *(uint8_t*)0x7fff001fee94 = t289;
    *(uint8_t*)0x7fff001fee93 = t290;
    *(uint8_t*)0x7fff001fee92 = t291;
    *(uint8_t*)0x7fff001fee91 = t292;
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
    *(uint8_t*)0x7fff001feecf = t293;
    *(uint8_t*)0x7fff001feece = t294;
    *(uint8_t*)0x7fff001feecd = t295;
    *(uint8_t*)0x7fff001feecc = t296;
    *(uint8_t*)0x7fff001feecb = t297;
    *(uint8_t*)0x7fff001feeca = t298;
    *(uint8_t*)0x7fff001feec9 = t299;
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
    *(uint8_t*)0x7fff001fee27 = t300;
    *(uint8_t*)0x7fff001fee26 = t301;
    *(uint8_t*)0x7fff001fee25 = t302;
    *(uint8_t*)0x7fff001fee24 = t303;
    *(uint8_t*)0x7fff001fee23 = t304;
    *(uint8_t*)0x7fff001fee22 = t305;
    *(uint8_t*)0x7fff001fee21 = t306;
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
    *(uint8_t*)0x7fff001fef2f = t307;
    *(uint8_t*)0x7fff001fef2e = t308;
    *(uint8_t*)0x7fff001fef2d = t309;
    *(uint8_t*)0x7fff001fef2c = t310;
    *(uint8_t*)0x7fff001fef2b = t311;
    *(uint8_t*)0x7fff001fef2a = t312;
    *(uint8_t*)0x7fff001fef29 = t313;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t314;
    *(uint8_t*)0x7fff001fef3e = t315;
    *(uint8_t*)0x7fff001fef3d = t316;
    *(uint8_t*)0x7fff001fef3c = t317;
    *(uint8_t*)0x7fff001fef3b = t318;
    *(uint8_t*)0x7fff001fef3a = t319;
    *(uint8_t*)0x7fff001fef39 = t320;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t321;
    *(uint8_t*)0x7fff001fef46 = t322;
    *(uint8_t*)0x7fff001fef45 = t323;
    *(uint8_t*)0x7fff001fef44 = t324;
    *(uint8_t*)0x7fff001fef43 = t325;
    *(uint8_t*)0x7fff001fef42 = t326;
    *(uint8_t*)0x7fff001fef41 = t327;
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
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t335;
    *(uint8_t*)0x7fff001fef96 = t336;
    *(uint8_t*)0x7fff001fef95 = t337;
    *(uint8_t*)0x7fff001fef94 = t338;
    *(uint8_t*)0x7fff001fef93 = t339;
    *(uint8_t*)0x7fff001fef92 = t340;
    *(uint8_t*)0x7fff001fef91 = t341;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t342;
    *(uint8_t*)0x7fff001fef9e = t343;
    *(uint8_t*)0x7fff001fef9d = t344;
    *(uint8_t*)0x7fff001fef9c = t345;
    *(uint8_t*)0x7fff001fef9b = t346;
    *(uint8_t*)0x7fff001fef9a = t347;
    *(uint8_t*)0x7fff001fef99 = t348;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404603ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419d447f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419d4490: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429930b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t328;
    *(uint8_t*)0x7fff001fee36 = t329;
    *(uint8_t*)0x7fff001fee35 = t330;
    *(uint8_t*)0x7fff001fee34 = t331;
    *(uint8_t*)0x7fff001fee33 = t332;
    *(uint8_t*)0x7fff001fee32 = t333;
    *(uint8_t*)0x7fff001fee31 = t334;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429930cf: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x1429930db: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v2807;

    // 0x1429930f6: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7c9defa4654b5ea;

    // 0x142993100: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2839;

    // 0x142993135: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x2;
    *(uint64_t*)0x7fff001fed40 = v2895;

    // 0x142993146: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0xf9;
    *(uint8_t*)0x7fff001fedf6 = 0x3e;
    *(uint8_t*)0x7fff001fedf5 = 0xcd;
    *(uint8_t*)0x7fff001fedf4 = 0x6d;
    *(uint8_t*)0x7fff001fedf3 = 0xcf;
    *(uint8_t*)0x7fff001fedf2 = 0xc7;
    *(uint8_t*)0x7fff001fedf1 = 0xc6;
    *(uint64_t*)0x7fff001fedf0 = v2863;

    // 0x14299315d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x4;
    *(uint8_t*)0x7fff001fed49 = 0x3b;
    *(uint64_t*)0x7fff001fed48 = v2940;

    // 0x142993170: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x20fc9bdd45f19b95;

    // 0x142993176: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2976;

    // 0x1429931db: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t356;
    *(uint8_t*)0x7fff001fee16 = t357;
    *(uint8_t*)0x7fff001fee15 = t358;
    *(uint8_t*)0x7fff001fee14 = t359;
    *(uint8_t*)0x7fff001fee13 = t360;
    *(uint8_t*)0x7fff001fee12 = t361;
    *(uint8_t*)0x7fff001fee11 = t362;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x142993243: cmp r11, rcx
    *(bytes<0>*)<sym> = t363;

    // 0x142993249: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t364;
    *(uint8_t*)0x7fff001fee2d = t364;

    // 0x14299325a: cmp r9, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x142993261: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t366;
    *(uint8_t*)0x7fff001fee2e = t366;

    // 0x142993271: cmp rdi, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x142993277: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t368;
    *(uint8_t*)0x7fff001fee2f = t368;

    // 0x1429932ab: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1429932f2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x916be68eae588939;

    // 0x142993305: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3300;

    // 0x14299332e: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3418;

    // 0x14299333f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xd84b64323c30a484;

    // 0x14299337f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8fabe323ec2c69b;

    // 0x14299338b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3605;

    // 0x142993398: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x1429933b2: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3668;

    // 0x1429933f4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t369;
    *(uint8_t*)0x7fff001fed6e = t370;
    *(uint8_t*)0x7fff001fed6d = t371;
    *(uint8_t*)0x7fff001fed6c = t372;
    *(uint8_t*)0x7fff001fed6b = t373;
    *(uint8_t*)0x7fff001fed6a = t374;
    *(uint8_t*)0x7fff001fed69 = t375;
    *(uint64_t*)0x7fff001fed68 = v3739;

    // 0x142993408: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t376;
    *(uint8_t*)0x7fff001fed56 = t377;
    *(uint8_t*)0x7fff001fed55 = t378;
    *(uint8_t*)0x7fff001fed54 = t379;
    *(uint8_t*)0x7fff001fed53 = t380;
    *(uint8_t*)0x7fff001fed52 = t381;
    *(uint8_t*)0x7fff001fed51 = t382;
    *(uint64_t*)0x7fff001fed50 = v3760;

    // 0x142993508: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4040;

    // 0x14299354d: cmp r15, rax
    *(bytes<0>*)<sym> = t383;

    // 0x14299355a: and r13d, ebx
    *(bytes<0>*)<sym> = t384;

    // 0x14299356d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x7688a051e3af0b7a;

    // 0x142993627: mov dword ptr [rbp - 0x50], r9d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint8_t*)0x7fff001fede0 = 0x1;
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x14299362e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4372;

    // 0x142993659: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v4180;

    // 0x142993694: cmp r15, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x1429936bf: movzx ecx, r10b
    *(bytes<0>*)<sym> = t393;
    *(bytes<0>*)<sym> = t394;

    // 0x1429936c6: and r9d, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x1429936c9: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t396;
    *(uint8_t*)0x7fff001fee1e = t397;
    *(uint8_t*)0x7fff001fee1d = t398;
    *(uint8_t*)0x7fff001fee1c = t399;
    *(uint8_t*)0x7fff001fee1b = t400;
    *(uint8_t*)0x7fff001fee1a = t401;
    *(uint8_t*)0x7fff001fee19 = t402;
    *(uint64_t*)0x7fff001fee18 = v4559;

    // 0x1429936d7: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t403;
    *(uint8_t*)0x7fff001fed76 = t404;
    *(uint8_t*)0x7fff001fed75 = t405;
    *(uint8_t*)0x7fff001fed74 = t406;
    *(uint8_t*)0x7fff001fed73 = t407;
    *(uint8_t*)0x7fff001fed72 = t408;
    *(uint8_t*)0x7fff001fed71 = t409;
    *(uint64_t*)0x7fff001fed70 = v4588;

    // 0x142993706: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x20fc9bdd45f19b96;

    // 0x142993748: mov dword ptr [rbp - 0x4c], r9d
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x14299375f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4753;

    // 0x14299376a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t410;
    *(uint8_t*)0x7fff001fed7e = t411;
    *(uint8_t*)0x7fff001fed7d = t412;
    *(uint8_t*)0x7fff001fed7c = t413;
    *(uint8_t*)0x7fff001fed7b = t414;
    *(uint8_t*)0x7fff001fed7a = t415;
    *(uint8_t*)0x7fff001fed79 = t416;
    *(uint64_t*)0x7fff001fed78 = v4770;

    // 0x142993774: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t417;
    *(uint8_t*)0x7fff001fed9e = t418;
    *(uint8_t*)0x7fff001fed9d = t419;
    *(uint8_t*)0x7fff001fed9c = t420;
    *(uint8_t*)0x7fff001fed9b = t421;
    *(uint8_t*)0x7fff001fed9a = t422;
    *(uint8_t*)0x7fff001fed99 = t423;
    *(uint64_t*)0x7fff001fed98 = v4149;

    // 0x14299379a: movzx ecx, cl
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x14299379d: and ecx, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x1429937a0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t427;
    *(uint8_t*)0x7fff001fee16 = t428;
    *(uint8_t*)0x7fff001fee15 = t429;
    *(uint8_t*)0x7fff001fee14 = t430;
    *(uint8_t*)0x7fff001fee13 = t431;
    *(uint8_t*)0x7fff001fee12 = t432;
    *(uint8_t*)0x7fff001fee11 = t433;
    *(uint64_t*)0x7fff001fee10 = v4851;

    // 0x142993805: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4978;

    // 0x14299381d: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5022;

    // 0x14299383b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x3c;
    *(uint8_t*)0x7fff001fed96 = 0xfb;
    *(uint8_t*)0x7fff001fed95 = 0xcf;
    *(uint8_t*)0x7fff001fed94 = 0x54;
    *(uint8_t*)0x7fff001fed93 = 0x64;
    *(uint8_t*)0x7fff001fed92 = 0xef;
    *(uint8_t*)0x7fff001fed91 = 0x78;
    *(uint64_t*)0x7fff001fed90 = v5059;

    // 0x142993845: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t434;
    *(uint8_t*)0x7fff001fedfe = t435;
    *(uint8_t*)0x7fff001fedfd = t436;
    *(uint8_t*)0x7fff001fedfc = t437;
    *(uint8_t*)0x7fff001fedfb = t438;
    *(uint8_t*)0x7fff001fedfa = t439;
    *(uint8_t*)0x7fff001fedf9 = t440;
    *(uint64_t*)0x7fff001fedf8 = v5072;

    // 0x142993859: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4920;

    // 0x14299386d: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t441;
    *(uint8_t*)0x7fff001fee26 = t442;
    *(uint8_t*)0x7fff001fee25 = t443;
    *(uint8_t*)0x7fff001fee24 = t444;
    *(uint8_t*)0x7fff001fee23 = t445;
    *(uint8_t*)0x7fff001fee22 = t446;
    *(uint8_t*)0x7fff001fee21 = t447;
    *(uint64_t*)0x7fff001fee20 = v5142;

    // 0x142993900: and esi, 0x5c79be3
    *(bytes<0>*)<sym> = t448;

    // 0x142993906: cmp r15, r8
    *(bytes<0>*)<sym> = t449;

    // 0x142993909: adc ebx, 0
    *(bytes<0>*)<sym> = t450;

    // 0x14299390f: cmp r15, r11
    *(bytes<0>*)<sym> = t451;

    // 0x142993912: sbb ebx, esi
    *(bytes<0>*)<sym> = t452;

    // 0x142993930: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5344;

    // 0x14299393b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5357;

    // 0x142993957: mov qword ptr [r15 + rsi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x3b;
    *(uint64_t*)0x7fff001ff008 = v5374;

    // 0x14299396c: add ebx, 0x6e3cdf1
    *(bytes<0>*)<sym> = t453;

    // 0x14299398b: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v5445;

    // 0x14299398e: mov qword ptr [r10 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
    *(uint64_t*)0x7fff001fee48 = v5437;

    // 0x14299399c: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t468;
    *(uint8_t*)0x7fff001fee76 = t469;
    *(uint8_t*)0x7fff001fee75 = t470;
    *(uint8_t*)0x7fff001fee74 = t471;
    *(uint8_t*)0x7fff001fee73 = t472;
    *(uint8_t*)0x7fff001fee72 = t473;
    *(uint8_t*)0x7fff001fee71 = t474;
    *(uint64_t*)0x7fff001fee70 = v5483;

    // 0x1429939a3: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5255;

    // 0x1429939ca: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t475;
    *(uint8_t*)0x7fff001feeee = t476;
    *(uint8_t*)0x7fff001feeed = t477;
    *(uint8_t*)0x7fff001feeec = t478;
    *(uint8_t*)0x7fff001feeeb = t479;
    *(uint8_t*)0x7fff001feeea = t480;
    *(uint8_t*)0x7fff001feee9 = t481;
    *(uint64_t*)0x7fff001feee8 = v5536;

    // 0x142993a2d: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5635;

    // 0x142993a7a: or r8d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t482;

    // 0x142993ac9: movzx esi, al
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x142993acc: and esi, r11d
    *(bytes<0>*)<sym> = t485;

    // 0x142993b72: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6012;

    // 0x142993b7a: mov qword ptr [r12 + 0x168], rdi
    *(uint64_t*)0x7fff001fefa8 = v6020;

    // 0x142993bbc: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
    *(uint64_t*)0x7fff001fefb0 = v6097;

    // 0x142993bea: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v6126;

    // 0x142993bf2: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v6139;

    // 0x142993ccc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t493;
    *(uint8_t*)0x7fff001fefde = t494;
    *(uint8_t*)0x7fff001fefdd = t495;
    *(uint8_t*)0x7fff001fefdc = t496;
    *(uint8_t*)0x7fff001fefdb = t497;
    *(uint8_t*)0x7fff001fefda = t498;
    *(uint8_t*)0x7fff001fefd9 = t499;
    *(uint64_t*)0x7fff001fefd8 = v6369;

    // 0x142993d0f: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t500;
    *(uint8_t*)0x7fff001fefe6 = t501;
    *(uint8_t*)0x7fff001fefe5 = t502;
    *(uint8_t*)0x7fff001fefe4 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v6450;

    // 0x140495c9f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x140495ca4;

    // 0x140495cac: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x5c;
    *(uint64_t*)0x7fff001feff8 = 0x140495cb0;

    // 0x140043b16: push r15
    *(uint8_t*)0x7fff001feff7 = t507;
    *(uint8_t*)0x7fff001feff6 = t508;
    *(uint8_t*)0x7fff001feff5 = t509;
    *(uint8_t*)0x7fff001feff4 = t510;
    *(uint8_t*)0x7fff001feff3 = t511;
    *(uint8_t*)0x7fff001feff2 = t512;
    *(uint8_t*)0x7fff001feff1 = t513;
    *(uint64_t*)0x7fff001feff0 = v6687;

    // 0x140043b18: push r14
    *(uint8_t*)0x7fff001fefef = t514;
    *(uint8_t*)0x7fff001fefee = t515;
    *(uint8_t*)0x7fff001fefed = t516;
    *(uint8_t*)0x7fff001fefec = t517;
    *(uint8_t*)0x7fff001fefeb = t518;
    *(uint8_t*)0x7fff001fefea = t519;
    *(uint8_t*)0x7fff001fefe9 = t520;
    *(uint64_t*)0x7fff001fefe8 = v6663;

    // 0x140043b1a: push r13
    *(uint8_t*)0x7fff001fefe7 = t521;
    *(uint8_t*)0x7fff001fefe6 = t522;
    *(uint8_t*)0x7fff001fefe5 = t523;
    *(uint8_t*)0x7fff001fefe4 = t524;
    *(uint8_t*)0x7fff001fefe3 = t525;
    *(uint8_t*)0x7fff001fefe2 = t526;
    *(uint8_t*)0x7fff001fefe1 = t527;
    *(uint64_t*)0x7fff001fefe0 = v6685;

    // 0x140043b1c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v6661;

    // 0x140043b1e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t528;
    *(uint8_t*)0x7fff001fefd6 = t529;
    *(uint8_t*)0x7fff001fefd5 = t530;
    *(uint8_t*)0x7fff001fefd4 = t531;
    *(uint8_t*)0x7fff001fefd3 = t532;
    *(uint8_t*)0x7fff001fefd2 = t533;
    *(uint8_t*)0x7fff001fefd1 = t534;
    *(uint64_t*)0x7fff001fefd0 = v6671;

    // 0x140043b1f: push rdi
    *(uint8_t*)0x7fff001fefcf = t535;
    *(uint8_t*)0x7fff001fefce = t536;
    *(uint8_t*)0x7fff001fefcd = t537;
    *(uint8_t*)0x7fff001fefcc = t538;
    *(uint8_t*)0x7fff001fefcb = t539;
    *(uint8_t*)0x7fff001fefca = t540;
    *(uint8_t*)0x7fff001fefc9 = t541;
    *(uint64_t*)0x7fff001fefc8 = v6703;

    // 0x140043b20: push rbx
    *(uint8_t*)0x7fff001fefc7 = t542;
    *(uint8_t*)0x7fff001fefc6 = t543;
    *(uint8_t*)0x7fff001fefc5 = t544;
    *(uint8_t*)0x7fff001fefc4 = t545;
    *(uint8_t*)0x7fff001fefc3 = t546;
    *(uint8_t*)0x7fff001fefc2 = t547;
    *(uint8_t*)0x7fff001fefc1 = t548;
    *(uint64_t*)0x7fff001fefc0 = v6701;

    // 0x140043b28: movdqa xmmword ptr [rsp + 0x120], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140043b32: movdqa xmmword ptr [rsp + 0x110], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x140043b3c: movdqa xmmword ptr [rsp + 0x100], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x140043b46: movdqa xmmword ptr [rsp + 0xf0], xmm7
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

    // 0x140043b4f: movdqa xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x140043bbf: call 0x14027c200
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x4;
    *(uint8_t*)0x7fff001fee89 = 0x3b;
    *(uint64_t*)0x7fff001fee88 = 0x140043bc4;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t549;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t550;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee87 = t551;
    *(uint8_t*)0x7fff001fee86 = t552;
    *(uint8_t*)0x7fff001fee85 = t553;
    *(uint8_t*)0x7fff001fee84 = t554;
    *(uint8_t*)0x7fff001fee83 = t555;
    *(uint8_t*)0x7fff001fee82 = t556;
    *(uint8_t*)0x7fff001fee81 = t557;
    *(uint64_t*)0x7fff001fee80 = v6918;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x1;
    *(uint8_t*)0x7fff001fee7b = 0x40;
    *(uint8_t*)0x7fff001fee7a = 0x27;
    *(uint8_t*)0x7fff001fee79 = 0xc3;
    *(uint64_t*)0x7fff001fee78 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee77 = 0x1;
    *(uint8_t*)0x7fff001fee76 = 0x1;
    *(uint8_t*)0x7fff001fee75 = 0x1;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x1;
    *(uint8_t*)0x7fff001fee72 = 0x1;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v7024;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee6f = t558;
    *(uint8_t*)0x7fff001fee6e = t559;
    *(uint8_t*)0x7fff001fee6d = t560;
    *(uint8_t*)0x7fff001fee6c = t561;
    *(uint8_t*)0x7fff001fee6b = t562;
    *(uint8_t*)0x7fff001fee6a = t563;
    *(uint8_t*)0x7fff001fee69 = t564;
    *(uint64_t*)0x7fff001fee68 = v6983;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v7026;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xee;
    *(uint64_t*)0x7fff001fee58 = v6999;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x7f;
    *(uint8_t*)0x7fff001fee54 = 0xff;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x1f;
    *(uint8_t*)0x7fff001fee51 = 0xee;
    *(uint64_t*)0x7fff001fee50 = v7020;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x27;
    *(uint8_t*)0x7fff001fee19 = 0xc3;
    *(uint64_t*)0x7fff001fee18 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee17 = t565;
    *(uint8_t*)0x7fff001fee16 = t566;
    *(uint8_t*)0x7fff001fee15 = t567;
    *(uint8_t*)0x7fff001fee14 = t568;
    *(uint8_t*)0x7fff001fee13 = t569;
    *(uint8_t*)0x7fff001fee12 = t570;
    *(uint8_t*)0x7fff001fee11 = t571;
    *(uint64_t*)0x7fff001fee10 = v6920;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x3;
    *(uint8_t*)0x7fff001fee01 = 0x6;
    *(uint32_t*)0x7fff001fee00 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee07 = 0x2;
    *(uint8_t*)0x7fff001fee06 = 0x10;
    *(uint8_t*)0x7fff001fee05 = 0x8;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee0b = 0x7f;
    *(uint8_t*)0x7fff001fee0a = 0xba;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint32_t*)0x7fff001fee08 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee0f = 0xbf;
    *(uint8_t*)0x7fff001fee0e = 0xeb;
    *(uint8_t*)0x7fff001fee0d = 0xfb;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xbfebfbff;
```
