# Devirtualized pseudocode — chain driver_140495cb0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140495cb0` |
| seed | `0x475e6b2cc417691f` |
| insns_emulated | `4000` |
| expected_insns | `6454` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14164cc15` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3697 |
| raw mem_writes | 2134 |
| stmts after lifting | 5831 |
| constant-only writes before fold | 4034 |
| constant-only writes after fold  | 4034 |
| byte-stores coalesced | 214 |
| stmts killed by DCE | 3022 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xa0
   rcx = 0xccb2826daff06fd8
   rdx = 0xfdbfc3edbff76fde
   r12 = 0x3fd0d91a45816391
   r13 = 0xffffff00
   rsp = 0x7fff001feb60
   rip = 0x14164cc18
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
   t37 = (v3714 * v3707)
   t38 = (v3707 * v3720)
   t39 = extract<127:64>((zext<?>(v3707) * 0xd74e715aae811aa4))
   t40 = (v3723 + v3716)
   t41 = (v3727 + v3737)
   t42 = ((v3758 + v3729) + zext<?>(v3741))
   t43 = (v3785 ^ v3783)
   t44 = (v3787 * v3783)
   t45 = (v3798 >> 0x3c)
   t46 = (v3807 >> 0x20)
   t47 = (v3809 >> (zext<64>(extract<7:0>(v3800)) & 0x3f))
   t48 = (v3816 ^ v3794)
   t49 = (v3832 ^ v3830)
   t50 = (v3834 * v3830)
   t51 = (v3845 >> 0x3c)
   t52 = (v3854 >> 0x20)
   t53 = (v3856 >> (zext<64>(extract<7:0>(v3847)) & 0x3f))
   t54 = (v3823 * v3783)
   t55 = (v3863 ^ v3841)
   t56 = (v3874 * v3830)
   t57 = (v3881 ^ v3870)
   t58 = (v3894 ^ v3892)
   t59 = (v3896 * v3892)
   t60 = (v3907 >> 0x3c)
   t61 = (v3916 >> 0x20)
   t62 = (v3918 >> (zext<64>(extract<7:0>(v3909)) & 0x3f))
   t63 = (v3932 + v3885)
   t64 = (v3925 ^ v3903)
   t65 = (v3942 * v3892)
   t66 = (v3949 ^ v3870)
   t67 = (v3960 ^ v3953)
   t68 = (v3971 ^ v3969)
   t69 = (v3973 * v3969)
   t70 = (v3984 >> 0x3c)
   t71 = (v3993 >> 0x20)
   t72 = (v3995 >> (zext<64>(extract<7:0>(v3986)) & 0x3f))
   t73 = (v4002 ^ v3980)
   t74 = (v4009 * v3969)
   t75 = (v4016 ^ v3870)
   t76 = (v4027 ^ v4020)
   t77 = (v4029 | v3962)
   t78 = concat(0x0, ((v4067 == 1) ? 0x1 : 0x0))
   t79 = (v3781 ^ v4071)
   t80 = (v4073 * v4071)
   t81 = (v4084 >> 0x3c)
   t82 = (v4093 >> 0x20)
   t83 = (v4095 >> (zext<64>(extract<7:0>(v4086)) & 0x3f))
   t84 = (v4102 ^ v4080)
   t85 = (v4109 * v4071)
   t86 = (v4116 ^ v3870)
   t87 = concat(0x0, ((v4135 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4141)
   t89 = (v4142 * v3934)
   t90 = (v4178 ^ v4176)
   t91 = (v4182 * v4176)
   t92 = (v4193 >> 0x3c)
   t93 = (v4202 >> 0x20)
   t94 = (v4204 >> (zext<64>(extract<7:0>(v4195)) & 0x3f))
   t95 = (v4211 ^ v4189)
   t96 = (v4227 ^ v4225)
   t97 = (v4229 * v4225)
   t98 = (v4240 >> 0x3c)
   t99 = (v4249 >> 0x20)
  t100 = (v4251 >> (zext<64>(extract<7:0>(v4242)) & 0x3f))
  t101 = (v4218 * v4176)
  t102 = (v4258 ^ v4236)
  t103 = (v4269 * v4225)
  t104 = (v4265 ^ v4276)
  t105 = (v4289 ^ v4287)
  t106 = (v4291 * v4287)
  t107 = (v4302 >> 0x3c)
  t108 = (v4311 >> 0x20)
  t109 = (v4313 >> (zext<64>(extract<7:0>(v4304)) & 0x3f))
  t110 = (v4327 ^ v4280)
  t111 = (v4320 ^ v4298)
  t112 = (v4336 * v4287)
  t113 = (v4343 ^ v4276)
  t114 = (v4354 ^ v4347)
  t115 = (v4390 - v4149)
  t116 = (v4356 | v4329)
  t117 = concat(extract<63:8>(v4298), ((v4409 == 1) ? 0x1 : 0x0))
  t118 = (v4415 ^ v4413)
  t119 = (v4430 * v4413)
  t120 = (v4441 >> 0x3c)
  t121 = (v4450 >> 0x20)
  t122 = (v4452 >> (zext<64>(extract<7:0>(v4443)) & 0x3f))
  t123 = (v4459 ^ v4437)
  t124 = (v4466 * v4413)
  t125 = concat(0x0, (0x1 & ((v4409 == 1) ? 0x1 : 0x0)))
  t126 = (v4473 ^ v4276)
  t127 = concat(0x0, ((v4508 == 1) ? 0x1 : 0x0))
  t128 = (v4417 ^ v4514)
  t129 = (v4516 * v4514)
  t130 = (v4527 >> 0x3c)
  t131 = (v4536 >> 0x20)
  t132 = (v4538 >> (zext<64>(extract<7:0>(v4529)) & 0x3f))
  t133 = zext<?>(v4553)
  t134 = zext<?>(v4558)
  t135 = (v4545 ^ v4523)
  t136 = (v4577 * v4514)
  t137 = (v4584 ^ v4276)
  t138 = (v4400 + v4149)
  t139 = (v4588 - v4606)
  t140 = (v4616 + v4608)
  t141 = (v4618 * v4559)
  t142 = (v4653 ^ v4651)
  t143 = (v4655 * v4651)
  t144 = (v4666 >> 0x3c)
  t145 = (v4675 >> 0x20)
  t146 = (v4677 >> (zext<64>(extract<7:0>(v4668)) & 0x3f))
  t147 = (v4684 ^ v4662)
  t148 = (v4691 * v4651)
  t149 = (v4698 ^ v3036)
  t150 = (v4606 + v4626)
  t151 = (v4626 + v4400)
  t152 = (v4743 - v4709)
  t153 = (v4702 - v4149)
  t154 = (v4802 - v4717)
  t155 = (v4804 - v4766)
  t156 = (v4820 + v4812)
  t157 = concat(extract<63:8>(v4812), ((v3263 == 1) ? 0x1 : 0x0))
  t158 = concat(extract<63:8>(v4812), (((v3263 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0)))
  t159 = concat(extract<63:8>(v4812), ((((v3263 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0)) & ((v3240 == 1) ? 0x1 : 0x0)))
  t160 = zext<?>(v4847)
  t161 = zext<?>(v4850)
  t162 = (v4822 * v4851)
  t163 = (v4766 + v4869)
  t164 = (v4875 - v4709)
  t165 = (v4877 - v4873)
  t166 = (v4996 - v4709)
  t167 = (v4998 - v4766)
  t168 = (v5006 - v4869)
  t169 = (v5047 + v5039)
  t170 = (v5059 + v4789)
  t171 = (v4717 + v5072)
  t172 = (v5091 + v4873)
  t173 = (v5107 + v5132)
  t174 = (v5165 * v5161)
  t175 = (v5173 | v4559)
  t176 = (v5187 | v4851)
  t177 = (v5196 * v5161)
  t178 = (v5204 * v5198)
  t179 = (v5206 + v5167)
  t180 = (v5161 * v5202)
  t181 = (v5224 & v5222)
  t182 = (v5226 + v5226)
  t183 = (v5222 + v5241)
  t184 = (v5243 - v5233)
  t185 = (v5245 & v5262)
  t186 = (v5271 >> 0x25)
  t187 = (v5222 >> 0x24)
  t188 = zext<?>(v5287)
  t189 = zext<?>(v5303)
  t190 = (v5247 & v5262)
  t191 = zext<?>(v5327)
  t192 = (v5198 * v5387)
  t193 = (v5312 + v5218)
  t194 = zext<?>(v5401)
  t195 = (v5402 << 0x25)
  t196 = (v5393 + v5410)
  t197 = (v5417 + v5389)
  t198 = (v5340 - v5338)
  t199 = (v5520 * v5502)
  t200 = (v5526 + v5522)
  t201 = (v5528 * v2794)
  t202 = zext<?>(v5722)
  t203 = concat(0x0, ((v3286 == 1) ? 0x1 : 0x0))
  t204 = concat(0x0, (((v3286 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)))
  t205 = concat(0x0, ((((v3286 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)) & ((v3263 == 1) ? 0x1 : 0x0)))
  t206 = zext<?>(v5814)
  t207 = zext<?>(v5817)
  t208 = (v6063 - v6065)
  t209 = (v6067 + v6056)
  t210 = (v6083 + v6075)
  t211 = (v6190 - v4149)
  t212 = (v6200 + v6192)
  t213 = (v6192 + v4588)
  t214 = (v6210 - v6220)
  t215 = (v6232 + v6224)
  t216 = (v6234 * v6242)
  t217 = (v6242 | v6218)
  t218 = (v6180 * v6248)
  t219 = (v6259 - v6255)
  t220 = (v6269 + v6261)
  t221 = (v6261 + v4978)
  t222 = (v6255 + v6289)
  t223 = (v6279 - v6289)
  t224 = (v6309 - v6293)
  t225 = (v6311 * v6319)
  t226 = (v6301 - v6321)
  t227 = (v6335 + v6333)
  t228 = (v6321 + v6293)
  t229 = (v6353 + v6345)
  t230 = (v6388 - v6220)
  t231 = (v6390 - v6244)
  t232 = (v6408 + v6406)
  t233 = (v6220 + v5072)
  t234 = (v6418 + v6244)
  t235 = (v6434 + v6426)
  t236 = (v6410 * v6319)
  t237 = (v6436 + v6446)
  t238 = (v6469 * v6248)
  t239 = (v6477 * v6248)
  t240 = (v6489 + v6485)
  t241 = (v6485 - v6499)
  t242 = (v6444 * v6503)
  t243 = (v6503 - v6511)
  t244 = (v6523 + v6515)
  t245 = (v6537 + v6545)
  t246 = (v6547 + 0xf119)
  t247 = (v6471 + v6188)
  t248 = (v6567 + v6499)
  t249 = (v6575 + v6511)
  t250 = (v6607 + v6599)
  t251 = (v6609 + v5142)
  t252 = concat(0x0, (((~(v6741) & ~(v6745)) == 1) ? 0x1 : 0x0))
  t253 = (v6751 - v6749)
  t254 = (v6774 ^ v6714)
  t255 = (v6776 + v6766)
  t256 = (v6791 + v6783)
  t257 = (v6793 * v6747)
  t258 = (v6924 ^ v6714)
  t259 = (v6926 + v6766)
  t260 = (v6941 + v6933)
  t261 = (v6951 ^ v6714)
  t262 = (v6953 + v6962)
  t263 = (v6978 + v6970)
  t264 = (v6943 * v6747)
  t265 = (v6980 * v6747)
  t266 = (v7020 ^ v6714)
  t267 = (v7022 + v6962)
  t268 = (v7037 + v7029)
  t269 = (v7340 ^ v6714)
  t270 = (v7371 - v6753)
  t271 = (v7373 - v7353)
  t272 = (v7431 + v7381)
  t273 = (v7039 * v7005)
  t274 = (v7518 ^ v6714)
  t275 = concat(extract<63:8>(v7514), 0x0)
  t276 = (v12799 - v12797)
  t277 = (v12809 + v12801)
  t278 = (v12811 + v12793)
  t279 = (v12819 * v12827)
  t280 = (v12797 + v6712)
  t281 = (v12833 + v12829)
  t282 = (v12860 ^ v12862)
  t283 = (v12871 ^ v12862)
  t284 = (v12873 - v12864)
  t285 = (v12888 + v12880)
  t286 = (v12864 + v6801)
  t287 = (v12906 + v12898)
  t288 = (v12890 * v12827)
  t289 = (v12908 + v12916)
  t290 = zext<?>(v13333)
  t291 = zext<?>(v13336)
  t292 = zext<?>(v13344)
  t293 = zext<?>(v13417)
  t294 = concat(extract<63:8>(v13418), ~(extract<7:0>(v13331)))
  t295 = concat(extract<63:8>(v13418), (~(extract<7:0>(v13331)) | ((v6720 == 1) ? 0x1 : 0x0)))
  t296 = concat(0x0, (0x1 & (((~(v6741) & ~(v6745)) == 1) ? 0x1 : 0x0)))
  t297 = zext<?>(v13441)
  t298 = concat(extract<63:8>(v13444), (v13440 | (~(extract<7:0>(v13331)) | ((v6720 == 1) ? 0x1 : 0x0))))
  t299 = zext<?>(v13465)
  t300 = zext<?>(v13527)
  t301 = (v13517 * v13528)
  t302 = (v13558 - v13550)
  t303 = (v13550 + v6660)
  t304 = (v13576 + v13568)
  t305 = (v13560 * v13442)
  t306 = (v13578 + v13586)
  t307 = (v13609 ^ v13525)
  t308 = (v13620 - v13618)
  t309 = (v13622 - v13611)
  t310 = (v13640 + v13638)
  t311 = (v13611 + v13618)
  t312 = (v13658 + v13650)
  t313 = zext<?>(v13668)
  t314 = (v13642 * v13669)
  t315 = (v13660 + v13687)
  t316 = (v13710 - v13712)
  t317 = (v13714 * v13669)
  t318 = (v13722 + v13712)
  t319 = (v13745 & v13747)
  t320 = (v13749 + v13749)
  t321 = (v13747 + v13764)
  t322 = (v13766 - v13756)
  t323 = (v13768 & v13778)
  t324 = (v13787 >> 0x26)
  t325 = (v13747 >> 0x25)
  t326 = zext<?>(v13803)
  t327 = zext<?>(v13819)
  t328 = (v13770 & v13778)
  t329 = zext<?>(v13843)
  t330 = zext<?>(v14090)
  t331 = (v14091 << 0x26)
  t332 = (v14099 | v13828)
  t333 = (v14113 - v14106)
  t334 = (v14115 * v13669)
  t335 = (v14123 + v14106)
  t336 = extract<63:56>(v2048)
  t337 = extract<55:48>(v2048)
  t338 = extract<47:40>(v2048)
  t339 = extract<39:32>(v2048)
  t340 = extract<31:24>(v2048)
  t341 = extract<23:16>(v2048)
  t342 = extract<15:8>(v2048)
  t343 = extract<63:56>(v2050)
  t344 = extract<55:48>(v2050)
  t345 = extract<47:40>(v2050)
  t346 = extract<39:32>(v2050)
  t347 = extract<31:24>(v2050)
  t348 = extract<23:16>(v2050)
  t349 = extract<15:8>(v2050)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2056)
  t365 = extract<55:48>(v2056)
  t366 = extract<47:40>(v2056)
  t367 = extract<39:32>(v2056)
  t368 = extract<31:24>(v2056)
  t369 = extract<23:16>(v2056)
  t370 = extract<15:8>(v2056)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2055)
  t386 = extract<55:48>(v2055)
  t387 = extract<47:40>(v2055)
  t388 = extract<39:32>(v2055)
  t389 = extract<31:24>(v2055)
  t390 = extract<23:16>(v2055)
  t391 = extract<15:8>(v2055)
  t392 = extract<63:56>(v2057)
  t393 = extract<55:48>(v2057)
  t394 = extract<47:40>(v2057)
  t395 = extract<39:32>(v2057)
  t396 = extract<31:24>(v2057)
  t397 = extract<23:16>(v2057)
  t398 = extract<15:8>(v2057)
  t399 = extract<63:56>(v2403)
  t400 = extract<55:48>(v2403)
  t401 = extract<47:40>(v2403)
  t402 = extract<39:32>(v2403)
  t403 = extract<31:24>(v2403)
  t404 = extract<23:16>(v2403)
  t405 = extract<15:8>(v2403)
  t406 = extract<63:56>(v2059)
  t407 = extract<55:48>(v2059)
  t408 = extract<47:40>(v2059)
  t409 = extract<39:32>(v2059)
  t410 = extract<31:24>(v2059)
  t411 = extract<23:16>(v2059)
  t412 = extract<15:8>(v2059)
  t413 = extract<63:56>(v2049)
  t414 = extract<55:48>(v2049)
  t415 = extract<47:40>(v2049)
  t416 = extract<39:32>(v2049)
  t417 = extract<31:24>(v2049)
  t418 = extract<23:16>(v2049)
  t419 = extract<15:8>(v2049)
  t420 = extract<63:56>(v2792)
  t421 = extract<55:48>(v2792)
  t422 = extract<47:40>(v2792)
  t423 = extract<39:32>(v2792)
  t424 = extract<31:24>(v2792)
  t425 = extract<23:16>(v2792)
  t426 = extract<15:8>(v2792)
  t427 = (v3218 - v3225)
  t428 = ((v3240 == 1) ? 0x1 : 0x0)
  t429 = (v3211 - v3248)
  t430 = ((v3263 == 1) ? 0x1 : 0x0)
  t431 = (v3204 - v3271)
  t432 = ((v3286 == 1) ? 0x1 : 0x0)
  t433 = extract<63:56>(v3739)
  t434 = extract<55:48>(v3739)
  t435 = extract<47:40>(v3739)
  t436 = extract<39:32>(v3739)
  t437 = extract<31:24>(v3739)
  t438 = extract<23:16>(v3739)
  t439 = extract<15:8>(v3739)
  t440 = extract<63:56>(v3760)
  t441 = extract<55:48>(v3760)
  t442 = extract<47:40>(v3760)
  t443 = extract<39:32>(v3760)
  t444 = extract<31:24>(v3760)
  t445 = extract<23:16>(v3760)
  t446 = extract<15:8>(v3760)
  t447 = (v4120 - v4127)
  t448 = (extract<31:0>(v4139) & extract<31:0>(v4069))
  t449 = extract<63:56>(v4180)
  t450 = extract<55:48>(v4180)
  t451 = extract<47:40>(v4180)
  t452 = extract<39:32>(v4180)
  t453 = extract<31:24>(v4180)
  t454 = extract<23:16>(v4180)
  t455 = extract<15:8>(v4180)
  t456 = (v4486 - v4493)
  t457 = (0x1 & ((v4409 == 1) ? 0x1 : 0x0))
  t458 = zext<?>(v4552)
  t459 = (extract<31:0>(v4556) & v4553)
  t460 = extract<63:56>(v4559)
  t461 = extract<55:48>(v4559)
  t462 = extract<47:40>(v4559)
  t463 = extract<39:32>(v4559)
  t464 = extract<31:24>(v4558)
  t465 = extract<23:16>(v4558)
  t466 = extract<15:8>(v4558)
  t467 = extract<63:56>(v4588)
  t468 = extract<55:48>(v4588)
  t469 = extract<47:40>(v4588)
  t470 = extract<39:32>(v4588)
  t471 = extract<31:24>(v4588)
  t472 = extract<23:16>(v4588)
  t473 = extract<15:8>(v4588)
  t474 = extract<63:56>(v4770)
  t475 = extract<55:48>(v4770)
  t476 = extract<47:40>(v4770)
  t477 = extract<39:32>(v4770)
  t478 = extract<31:24>(v4770)
  t479 = extract<23:16>(v4770)
  t480 = extract<15:8>(v4770)
  t481 = extract<63:56>(v4149)
  t482 = extract<55:48>(v4149)
  t483 = extract<47:40>(v4149)
  t484 = extract<39:32>(v4149)
  t485 = extract<31:24>(v4149)
  t486 = extract<23:16>(v4149)
  t487 = extract<15:8>(v4149)
  t488 = ((((v3263 == 1) ? 0x1 : 0x0) & ((v3286 == 1) ? 0x1 : 0x0)) & ((v3240 == 1) ? 0x1 : 0x0))
  t489 = zext<?>(v4846)
  t490 = (v4847 & 0x1)
  t491 = extract<63:56>(v4851)
  t492 = extract<55:48>(v4851)
  t493 = extract<47:40>(v4851)
  t494 = extract<39:32>(v4851)
  t495 = extract<31:24>(v4850)
  t496 = extract<23:16>(v4850)
  t497 = extract<15:8>(v4850)
  t498 = extract<63:56>(v5072)
  t499 = extract<55:48>(v5072)
  t500 = extract<47:40>(v5072)
  t501 = extract<39:32>(v5072)
  t502 = extract<31:24>(v5072)
  t503 = extract<23:16>(v5072)
  t504 = extract<15:8>(v5072)
  t505 = extract<63:56>(v5142)
  t506 = extract<55:48>(v5142)
  t507 = extract<47:40>(v5142)
  t508 = extract<39:32>(v5142)
  t509 = extract<31:24>(v5142)
  t510 = extract<23:16>(v5142)
  t511 = extract<15:8>(v5142)
  t512 = (extract<31:0>(v5280) & 0x5c79be3)
  t513 = (v5264 - v5241)
  t514 = (extract<31:0>(v5273) + zext<?>(v5297))
  t515 = (v5264 - v5312)
  t516 = (v5303 - (v5287 + zext<?>(v5321)))
  t517 = (v5327 + 0x6e3cdf1)
  t518 = extract<63:56>(v5445)
  t519 = extract<55:48>(v5445)
  t520 = extract<47:40>(v5445)
  t521 = extract<39:32>(v5445)
  t522 = extract<31:24>(v5445)
  t523 = extract<23:16>(v5445)
  t524 = extract<15:8>(v5445)
  t525 = extract<63:56>(v5437)
  t526 = extract<55:48>(v5437)
  t527 = extract<47:40>(v5437)
  t528 = extract<39:32>(v5437)
  t529 = extract<31:24>(v5437)
  t530 = extract<23:16>(v5437)
  t531 = extract<15:8>(v5437)
  t532 = extract<63:56>(v5483)
  t533 = extract<55:48>(v5483)
  t534 = extract<47:40>(v5483)
  t535 = extract<39:32>(v5483)
  t536 = extract<31:24>(v5483)
  t537 = extract<23:16>(v5483)
  t538 = extract<15:8>(v5483)
  t539 = extract<63:56>(v5536)
  t540 = extract<55:48>(v5536)
  t541 = extract<47:40>(v5536)
  t542 = extract<39:32>(v5536)
  t543 = extract<31:24>(v5536)
  t544 = extract<23:16>(v5536)
  t545 = extract<15:8>(v5536)
  t546 = (0x1 | v4558)
  t547 = ((((v3286 == 1) ? 0x1 : 0x0) & ((v3240 == 1) ? 0x1 : 0x0)) & ((v3263 == 1) ? 0x1 : 0x0))
  t548 = zext<?>(v5813)
  t549 = (v5814 & 0x1)
  t550 = extract<63:56>(v6097)
  t551 = extract<55:48>(v6097)
  t552 = extract<47:40>(v6097)
  t553 = extract<39:32>(v6097)
  t554 = extract<31:24>(v6097)
  t555 = extract<23:16>(v6097)
  t556 = extract<15:8>(v6097)
  t557 = extract<63:56>(v6369)
  t558 = extract<55:48>(v6369)
  t559 = extract<47:40>(v6369)
  t560 = extract<39:32>(v6369)
  t561 = extract<31:24>(v6369)
  t562 = extract<23:16>(v6369)
  t563 = extract<15:8>(v6369)
  t564 = extract<63:56>(v6450)
  t565 = extract<55:48>(v6450)
  t566 = extract<47:40>(v6450)
  t567 = extract<39:32>(v6450)
  t568 = extract<31:24>(v6450)
  t569 = extract<23:16>(v6450)
  t570 = extract<15:8>(v6450)
  t571 = extract<63:56>(v6633)
  t572 = extract<55:48>(v6633)
  t573 = extract<47:40>(v6633)
  t574 = extract<39:32>(v6633)
  t575 = extract<31:24>(v6633)
  t576 = extract<23:16>(v6633)
  t577 = extract<15:8>(v6633)
  t578 = extract<63:56>(v6660)
  t579 = extract<55:48>(v6660)
  t580 = extract<47:40>(v6660)
  t581 = extract<39:32>(v6660)
  t582 = extract<31:24>(v6660)
  t583 = extract<23:16>(v6660)
  t584 = extract<15:8>(v6660)
  t585 = extract<63:56>(v6673)
  t586 = extract<55:48>(v6673)
  t587 = extract<47:40>(v6673)
  t588 = extract<39:32>(v6673)
  t589 = extract<31:24>(v6673)
  t590 = extract<23:16>(v6673)
  t591 = extract<15:8>(v6673)
  t592 = extract<63:56>(v6686)
  t593 = extract<55:48>(v6686)
  t594 = extract<47:40>(v6686)
  t595 = extract<39:32>(v6686)
  t596 = extract<31:24>(v6686)
  t597 = extract<23:16>(v6686)
  t598 = extract<15:8>(v6686)
  t599 = extract<63:56>(v6699)
  t600 = extract<55:48>(v6699)
  t601 = extract<47:40>(v6699)
  t602 = extract<39:32>(v6699)
  t603 = extract<31:24>(v6699)
  t604 = extract<23:16>(v6699)
  t605 = extract<15:8>(v6699)
  t606 = (v6714 - v6716)
  t607 = (v6714 - v6730)
  t608 = extract<63:56>(v6712)
  t609 = extract<55:48>(v6712)
  t610 = extract<47:40>(v6712)
  t611 = extract<39:32>(v6712)
  t612 = extract<31:24>(v6712)
  t613 = extract<23:16>(v6712)
  t614 = extract<15:8>(v6712)
  t615 = extract<63:56>(v6818)
  t616 = extract<55:48>(v6818)
  t617 = extract<47:40>(v6818)
  t618 = extract<39:32>(v6818)
  t619 = extract<31:24>(v6818)
  t620 = extract<23:16>(v6818)
  t621 = extract<15:8>(v6818)
  t622 = extract<63:56>(v6844)
  t623 = extract<55:48>(v6844)
  t624 = extract<47:40>(v6844)
  t625 = extract<39:32>(v6844)
  t626 = extract<31:24>(v6844)
  t627 = extract<23:16>(v6844)
  t628 = extract<15:8>(v6844)
  t629 = extract<63:56>(v6883)
  t630 = extract<55:48>(v6883)
  t631 = extract<47:40>(v6883)
  t632 = extract<39:32>(v6883)
  t633 = extract<31:24>(v6883)
  t634 = extract<23:16>(v6883)
  t635 = extract<15:8>(v6883)
  t636 = extract<63:56>(v6714)
  t637 = extract<55:48>(v6714)
  t638 = extract<47:40>(v6714)
  t639 = extract<39:32>(v6714)
  t640 = extract<31:24>(v6714)
  t641 = extract<23:16>(v6714)
  t642 = extract<15:8>(v6714)
  t643 = extract<63:56>(v7353)
  t644 = extract<55:48>(v7353)
  t645 = extract<47:40>(v7353)
  t646 = extract<39:32>(v7353)
  t647 = extract<31:24>(v7353)
  t648 = extract<23:16>(v7353)
  t649 = extract<15:8>(v7353)
  t650 = extract<63:56>(v7433)
  t651 = extract<55:48>(v7433)
  t652 = extract<47:40>(v7433)
  t653 = extract<39:32>(v7433)
  t654 = extract<31:24>(v7433)
  t655 = extract<23:16>(v7433)
  t656 = extract<15:8>(v7433)
  t657 = extract<63:56>(v7520)
  t658 = extract<55:48>(v7520)
  t659 = extract<47:40>(v7520)
  t660 = extract<39:32>(v7520)
  t661 = extract<31:24>(v7520)
  t662 = extract<23:16>(v7520)
  t663 = extract<15:8>(v7520)
  t664 = extract<63:56>(v12841)
  t665 = extract<55:48>(v12841)
  t666 = extract<47:40>(v12841)
  t667 = extract<39:32>(v12841)
  t668 = extract<31:24>(v12841)
  t669 = extract<23:16>(v12841)
  t670 = extract<15:8>(v12841)
  t671 = extract<63:56>(v12920)
  t672 = extract<55:48>(v12920)
  t673 = extract<47:40>(v12920)
  t674 = extract<39:32>(v12920)
  t675 = extract<31:24>(v12920)
  t676 = extract<23:16>(v12920)
  t677 = extract<15:8>(v12920)
  t678 = extract<31:0>(v13331)
  t679 = (v13333 ^ 0xb5)
  t680 = (v13336 + 0x296a29c9)
  t681 = (0x1 & (((~(v6741) & ~(v6745)) == 1) ? 0x1 : 0x0))
  t682 = zext<?>(v13440)
  t683 = extract<63:56>(v13442)
  t684 = extract<55:48>(v13442)
  t685 = extract<47:40>(v13442)
  t686 = extract<39:32>(v13442)
  t687 = extract<31:24>(v13441)
  t688 = extract<23:16>(v13441)
  t689 = extract<15:8>(v13441)
  t690 = (v13440 | (~(extract<7:0>(v13331)) | ((v6720 == 1) ? 0x1 : 0x0)))
  t691 = zext<?>(v13464)
  t692 = (extract<31:0>(v13331) & extract<31:0>(v13429))
  t693 = extract<63:56>(v13528)
  t694 = extract<55:48>(v13528)
  t695 = extract<47:40>(v13528)
  t696 = extract<39:32>(v13528)
  t697 = extract<31:24>(v13527)
  t698 = extract<23:16>(v13527)
  t699 = extract<15:8>(v13527)
  t700 = extract<63:56>(v13590)
  t701 = extract<55:48>(v13590)
  t702 = extract<47:40>(v13590)
  t703 = extract<39:32>(v13590)
  t704 = extract<31:24>(v13590)
  t705 = extract<23:16>(v13590)
  t706 = extract<15:8>(v13590)
  t707 = (v13465 & 0x1)
  t708 = extract<63:56>(v13669)
  t709 = extract<55:48>(v13669)
  t710 = extract<47:40>(v13669)
  t711 = extract<39:32>(v13669)
  t712 = extract<31:24>(v13668)
  t713 = extract<23:16>(v13668)
  t714 = extract<15:8>(v13668)
  t715 = extract<63:56>(v13691)
  t716 = extract<55:48>(v13691)
  t717 = extract<47:40>(v13691)
  t718 = extract<39:32>(v13691)
  t719 = extract<31:24>(v13691)
  t720 = extract<23:16>(v13691)
  t721 = extract<15:8>(v13691)
  t722 = extract<63:56>(v13726)
  t723 = extract<55:48>(v13726)
  t724 = extract<47:40>(v13726)
  t725 = extract<39:32>(v13726)
  t726 = extract<31:24>(v13726)
  t727 = extract<23:16>(v13726)
  t728 = extract<15:8>(v13726)
  t729 = (extract<31:0>(v13796) & 0x4dff7b)
  t730 = (v13780 - v13764)
  t731 = (extract<31:0>(v13789) + zext<?>(v13813))
  t732 = (v13780 - v13828)
  t733 = (v13819 - (v13803 + zext<?>(v13837)))
  t734 = (v13843 + 0x226ffbd)
  t735 = extract<63:56>(v14127)
  t736 = extract<55:48>(v14127)
  t737 = extract<47:40>(v14127)
  t738 = extract<39:32>(v14127)
  t739 = extract<31:24>(v14127)
  t740 = extract<23:16>(v14127)
  t741 = extract<15:8>(v14127)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423321f4: mov rax, qword ptr [r12]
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
    rax = v3700;

    // 0x1429933d0: imul rcx, rax
    rcx = t37;

    // 0x1429933de: mul rdx
    rax = t38;
    rdx = t39;

    // 0x1429933e1: mov rsi, rax
    rsi = v3722;

    // 0x1429933e4: add rdx, rcx
    rdx = t40;

    // 0x1429933f1: add rsi, rcx
    rsi = t41;

    // 0x142993405: adc rax, rdx
    rax = t42;

    // 0x14299340f: mov r9, qword ptr [rbp - 0x28]
    r9 = v2673;

    // 0x142993413: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x142993424: mov rbx, rax
    rbx = v3781;

    // 0x142993427: xor rbx, r10
    rbx = t43;

    // 0x14299342a: imul rbx, r10
    rbx = t44;

    // 0x14299342e: mov rcx, rbx
    rcx = v3794;

    // 0x142993431: shr rcx, 0x3c
    rcx = t45;

    // 0x142993435: mov rdx, rbx
    rdx = v3794;

    // 0x142993438: shr rdx, 0x20
    rdx = t46;

    // 0x14299343c: shr rdx, cl
    rdx = t47;

    // 0x14299343f: xor rdx, rbx
    rdx = t48;

    // 0x14299344c: mov r15, rax
    r15 = v3781;

    // 0x14299344f: xor r15, r14
    r15 = t49;

    // 0x142993452: imul r15, r14
    r15 = t50;

    // 0x142993456: mov rcx, r15
    rcx = v3841;

    // 0x142993459: shr rcx, 0x3c
    rcx = t51;

    // 0x14299345d: mov rbx, r15
    rbx = v3841;

    // 0x142993460: shr rbx, 0x20
    rbx = t52;

    // 0x142993464: shr rbx, cl
    rbx = t53;

    // 0x142993467: imul rdx, r10
    rdx = t54;

    // 0x14299346b: xor rbx, r15
    rbx = t55;

    // 0x14299346e: imul rbx, r14
    rbx = t56;

    // 0x142993472: xor rbx, rdx
    rbx = t57;

    // 0x14299347f: mov r15, rax
    r15 = v3781;

    // 0x142993482: xor r15, r14
    r15 = t58;

    // 0x142993485: imul r15, r14
    r15 = t59;

    // 0x142993489: mov rcx, r15
    rcx = v3903;

    // 0x14299348c: shr rcx, 0x3c
    rcx = t60;

    // 0x142993490: mov r12, r15
    r12 = v3903;

    // 0x142993493: shr r12, 0x20
    r12 = t61;

    // 0x142993497: shr r12, cl
    r12 = t62;

    // 0x1429934a4: add r10, rbx
    r10 = t63;

    // 0x1429934a7: xor r12, r15
    r12 = t64;

    // 0x1429934aa: imul r12, r14
    r12 = t65;

    // 0x1429934ae: xor r12, rdx
    r12 = t66;

    // 0x1429934bb: xor r14, r12
    r14 = t67;

    // 0x1429934c8: mov r15, rax
    r15 = v3781;

    // 0x1429934cb: xor r15, rbx
    r15 = t68;

    // 0x1429934ce: imul r15, rbx
    r15 = t69;

    // 0x1429934d2: mov rcx, r15
    rcx = v3980;

    // 0x1429934d5: shr rcx, 0x3c
    rcx = t70;

    // 0x1429934d9: mov r12, r15
    r12 = v3980;

    // 0x1429934dc: shr r12, 0x20
    r12 = t71;

    // 0x1429934e0: shr r12, cl
    r12 = t72;

    // 0x1429934e3: xor r12, r15
    r12 = t73;

    // 0x1429934e6: imul r12, rbx
    r12 = t74;

    // 0x1429934ea: xor r12, rdx
    r12 = t75;

    // 0x1429934f7: xor rcx, r12
    rcx = t76;

    // 0x1429934fa: mov r12, r9
    r12 = v3779;

    // 0x142993511: or rcx, r14
    rcx = t77;

    // 0x142993514: sete bl
    rbx = t78;

    // 0x142993521: xor rax, r14
    rax = t79;

    // 0x142993524: imul rax, r14
    rax = t80;

    // 0x142993528: mov rcx, rax
    rcx = v4080;

    // 0x14299352b: shr rcx, 0x3c
    rcx = t81;

    // 0x14299352f: mov r15, rax
    r15 = v4080;

    // 0x142993532: shr r15, 0x20
    r15 = t82;

    // 0x142993536: shr r15, cl
    r15 = t83;

    // 0x142993539: xor r15, rax
    r15 = t84;

    // 0x14299353c: imul r15, r14
    r15 = t85;

    // 0x142993540: xor r15, rdx
    r15 = t86;

    // 0x142993556: sete r13b
    r13 = t87;

    // 0x14299355a: and r13d, ebx
    r13 = t88;

    // 0x14299355d: imul r13, r10
    r13 = t89;

    // 0x142993576: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x142993588: mov rax, rcx
    rax = v4174;

    // 0x14299358b: mov r15, rcx
    r15 = v4174;

    // 0x14299358e: xor rax, r10
    rax = t90;

    // 0x142993591: imul rax, r10
    rax = t91;

    // 0x142993595: mov rcx, rax
    rcx = v4189;

    // 0x142993598: shr rcx, 0x3c
    rcx = t92;

    // 0x14299359c: mov rdx, rax
    rdx = v4189;

    // 0x14299359f: shr rdx, 0x20
    rdx = t93;

    // 0x1429935a3: shr rdx, cl
    rdx = t94;

    // 0x1429935a6: xor rdx, rax
    rdx = t95;

    // 0x1429935b3: mov r14, r15
    r14 = v4180;

    // 0x1429935b6: xor r14, rbx
    r14 = t96;

    // 0x1429935b9: imul r14, rbx
    r14 = t97;

    // 0x1429935bd: mov rcx, r14
    rcx = v4236;

    // 0x1429935c0: shr rcx, 0x3c
    rcx = t98;

    // 0x1429935c4: mov rsi, r14
    rsi = v4236;

    // 0x1429935c7: shr rsi, 0x20
    rsi = t99;

    // 0x1429935cb: shr rsi, cl
    rsi = t100;

    // 0x1429935ce: imul rdx, r10
    rdx = t101;

    // 0x1429935d2: xor rsi, r14
    rsi = t102;

    // 0x1429935d5: imul rsi, rbx
    rsi = t103;

    // 0x1429935d9: xor rdx, rsi
    rdx = t104;

    // 0x1429935e6: mov rbx, r15
    rbx = v4180;

    // 0x1429935e9: xor rbx, r10
    rbx = t105;

    // 0x1429935ec: imul rbx, r10
    rbx = t106;

    // 0x1429935f0: mov rcx, rbx
    rcx = v4298;

    // 0x1429935f3: shr rcx, 0x3c
    rcx = t107;

    // 0x1429935f7: mov r14, rbx
    r14 = v4298;

    // 0x1429935fa: shr r14, 0x20
    r14 = t108;

    // 0x1429935fe: shr r14, cl
    r14 = t109;

    // 0x14299360b: xor rcx, rdx
    rcx = t110;

    // 0x14299360e: xor r14, rbx
    r14 = t111;

    // 0x142993611: imul r14, r10
    r14 = t112;

    // 0x142993615: xor r14, rsi
    r14 = t113;

    // 0x142993622: xor r10, r14
    r10 = t114;

    // 0x14299363c: sub rdx, r13
    rdx = t115;

    // 0x14299363f: imul rdx, rax
    rdx = v4392;

    // 0x142993643: or r10, rcx
    r10 = t116;

    // 0x142993646: sete bl
    rbx = t117;

    // 0x142993653: mov r14, r15
    r14 = v4180;

    // 0x142993656: mov rax, r15
    rax = v4180;

    // 0x142993660: xor r14, r10
    r14 = t118;

    // 0x142993663: imul r14, r10
    r14 = t119;

    // 0x142993667: mov rcx, r14
    rcx = v4437;

    // 0x14299366a: shr rcx, 0x3c
    rcx = t120;

    // 0x14299366e: mov r15, r14
    r15 = v4437;

    // 0x142993671: shr r15, 0x20
    r15 = t121;

    // 0x142993675: shr r15, cl
    r15 = t122;

    // 0x142993678: xor r15, r14
    r15 = t123;

    // 0x14299367b: imul r15, r10
    r15 = t124;

    // 0x142993682: and r10b, bl
    r10 = t125;

    // 0x142993685: xor r15, rsi
    r15 = t126;

    // 0x142993697: sete bl
    rbx = t127;

    // 0x14299369a: mov r15, rbx
    r15 = v4510;

    // 0x1429936a7: xor rax, rbx
    rax = t128;

    // 0x1429936aa: imul rax, rbx
    rax = t129;

    // 0x1429936ae: mov rcx, rax
    rcx = v4523;

    // 0x1429936b1: shr rcx, 0x3c
    rcx = t130;

    // 0x1429936b5: mov r14, rax
    r14 = v4523;

    // 0x1429936b8: shr r14, 0x20
    r14 = t131;

    // 0x1429936bc: shr r14, cl
    r14 = t132;

    // 0x1429936bf: movzx ecx, r10b
    rcx = t133;

    // 0x1429936c3: mov r9, r15
    r9 = v4512;

    // 0x1429936c6: and r9d, ecx
    r9 = t134;

    // 0x1429936cd: xor r14, rax
    r14 = t135;

    // 0x1429936d0: imul r14, rbx
    r14 = t136;

    // 0x1429936d4: xor r14, rsi
    r14 = t137;

    // 0x1429936de: lea rax, [rdx + r13]
    rax = t138;

    // 0x1429936e2: sub r14, rax
    r14 = t139;

    // 0x1429936ef: add r15, r14
    r15 = t140;

    // 0x1429936f2: imul r15, r9
    r15 = t141;

    // 0x142993703: mov rbx, rdi
    rbx = v3618;

    // 0x142993717: mov r14, qword ptr [rbp - 0x20]
    r14 = v2792;

    // 0x14299371b: xor r14, r10
    r14 = t142;

    // 0x14299371e: imul r14, r10
    r14 = t143;

    // 0x142993722: mov rcx, r14
    rcx = v4662;

    // 0x142993725: shr rcx, 0x3c
    rcx = t144;

    // 0x142993729: mov rdi, r14
    rdi = v4662;

    // 0x14299372c: shr rdi, 0x20
    rdi = t145;

    // 0x142993730: shr rdi, cl
    rdi = t146;

    // 0x142993733: xor rdi, r14
    rdi = t147;

    // 0x142993736: imul rdi, r10
    rdi = t148;

    // 0x14299373a: xor rdi, r8
    rdi = t149;

    // 0x14299373d: add rax, r15
    rax = t150;

    // 0x142993740: add r15, rdx
    r15 = t151;

    // 0x142993759: sub rdx, rax
    rdx = t152;

    // 0x142993763: imul rdx, rcx
    rdx = v4745;

    // 0x142993767: sub rdi, r13
    rdi = t153;

    // 0x142993771: mov r9, r13
    r9 = v4149;

    // 0x14299377b: mov rcx, rdi
    rcx = v4770;

    // 0x14299377e: sub rcx, r15
    rcx = t154;

    // 0x142993781: sub rcx, rdx
    rcx = t155;

    // 0x14299378e: add r10, rcx
    r10 = t156;

    // 0x142993791: mov cl, byte ptr [rbp - 2]
    rcx = t157;

    // 0x142993794: and cl, byte ptr [rbp - 1]
    rcx = t158;

    // 0x142993797: and cl, byte ptr [rbp - 3]
    rcx = t159;

    // 0x14299379a: movzx ecx, cl
    rcx = t160;

    // 0x14299379d: and ecx, r8d
    rcx = t161;

    // 0x1429937a4: imul r10, rcx
    r10 = t162;

    // 0x1429937a8: lea rsi, [rdx + r10]
    rsi = t163;

    // 0x1429937b6: sub r8, rax
    r8 = t164;

    // 0x1429937b9: sub r8, rsi
    r8 = t165;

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
    rcx = t166;

    // 0x14299380f: sub rcx, rdx
    rcx = t167;

    // 0x142993812: sub rcx, r10
    rcx = t168;

    // 0x142993824: sub rcx, r8
    rcx = v5014;

    // 0x142993831: add rax, rcx
    rax = t169;

    // 0x142993834: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2673;

    // 0x142993838: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x142993842: add rcx, r9
    rcx = t170;

    // 0x142993849: add r15, rcx
    r15 = t171;

    // 0x14299384c: add r15, rsi
    r15 = t172;

    // 0x14299384f: add r15, r8
    r15 = v5099;

    // 0x142993856: mov r14, r13
    r14 = v4920;

    // 0x142993867: add r15, rcx
    r15 = t173;

    // 0x14299386a: add r15, rax
    r15 = v5134;

    // 0x142993871: mov rdx, qword ptr [rdi + 8]
    rdx = v2048;

    // 0x142993883: imul rsi, rdx
    rsi = t174;

    // 0x142993887: mov rax, qword ptr [rbp - 0x60]
    rax = v4753;

    // 0x14299388f: or rax, qword ptr [rbp - 0x18]
    rax = t175;

    // 0x142993893: mov rcx, rax
    rcx = v5180;

    // 0x142993896: or rcx, qword ptr [rbp - 0x20]
    rcx = t176;

    // 0x14299389a: mov r10, rcx
    r10 = v5189;

    // 0x14299389d: imul r10, rdx
    r10 = t177;

    // 0x1429938af: imul r9, r10
    r9 = t178;

    // 0x1429938b3: add r9, rsi
    r9 = t179;

    // 0x1429938b6: imul rdx, r11
    rdx = t180;

    // 0x1429938ba: mov rsi, qword ptr [rdi + 0x88]
    rsi = v2058;

    // 0x1429938cb: and rbx, rsi
    rbx = t181;

    // 0x1429938ce: add rbx, rbx
    rbx = t182;

    // 0x1429938db: lea r11, [rsi + r8]
    r11 = t183;

    // 0x1429938df: mov r15, r11
    r15 = v5243;

    // 0x1429938e2: sub r11, rbx
    r11 = t184;

    // 0x1429938e5: or r14, r12
    r14 = v5022;

    // 0x1429938f2: and r15, r13
    r15 = t185;

    // 0x1429938f5: mov rbx, rsi
    rbx = v5222;

    // 0x1429938f8: shr rbx, 0x25
    rbx = t186;

    // 0x1429938fc: shr rsi, 0x24
    rsi = t187;

    // 0x142993900: and esi, 0x5c79be3
    rsi = t188;

    // 0x142993909: adc ebx, 0
    rbx = t189;

    // 0x14299390c: and r11, r13
    r11 = t190;

    // 0x142993912: sbb ebx, esi
    rbx = t191;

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
    r10 = t192;

    // 0x142993969: add r11, rdx
    r11 = t193;

    // 0x14299396c: add ebx, 0x6e3cdf1
    rbx = t194;

    // 0x142993972: shl rbx, 0x25
    rbx = t195;

    // 0x142993976: add r11, rbx
    r11 = t196;

    // 0x142993979: add r11, r10
    r11 = t197;

    // 0x142993980: add r11, r9
    r11 = v5210;

    // 0x142993983: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5142;

    // 0x142993987: mov r10, qword ptr [rbp - 0x28]
    r10 = v2673;

    // 0x142993992: sub r13, r12
    r13 = t198;

    // 0x142993999: add r13, r12
    r13 = v5338;

    // 0x1429939a0: or rcx, r14
    rcx = v5189;

    // 0x1429939b4: imul rdx, rcx
    rdx = t199;

    // 0x1429939c2: add rcx, rdx
    rcx = t200;

    // 0x1429939c5: imul rcx, qword ptr [rbp - 0x78]
    rcx = t201;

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
    r8 = t202;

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
    rax = t203;

    // 0x142993ac3: and al, byte ptr [rbp - 3]
    rax = t204;

    // 0x142993ac6: and al, byte ptr [rbp - 2]
    rax = t205;

    // 0x142993ac9: movzx esi, al
    rsi = t206;

    // 0x142993acc: and esi, r11d
    rsi = t207;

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
    rcx = t208;

    // 0x142993ba1: add rcx, rax
    rcx = t209;

    // 0x142993bae: add rax, rcx
    rax = t210;

    // 0x142993bb9: add rax, rdx
    rax = v6065;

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
    rdx = t211;

    // 0x142993c2f: add rcx, rdx
    rcx = t212;

    // 0x142993c32: add rdx, qword ptr [rbp - 0xc0]
    rdx = t213;

    // 0x142993c39: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4372;

    // 0x142993c3d: imul rcx, rdi
    rcx = v6202;

    // 0x142993c41: sub rdx, rcx
    rdx = t214;

    // 0x142993c4e: add rsi, rdx
    rsi = t215;

    // 0x142993c51: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4559;

    // 0x142993c55: imul rsi, rdx
    rsi = t216;

    // 0x142993c59: or rdx, rdi
    rdx = t217;

    // 0x142993c5c: imul rax, rdx
    rax = t218;

    // 0x142993c60: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5059;

    // 0x142993c67: sub r8, rax
    r8 = t219;

    // 0x142993c74: add rdi, r8
    rdi = t220;

    // 0x142993c77: add r8, qword ptr [rbp - 0x30]
    r8 = t221;

    // 0x142993c7b: mov r10, qword ptr [rbp - 0x60]
    r10 = v4753;

    // 0x142993c7f: imul rdi, r10
    rdi = v6271;

    // 0x142993c83: add rax, rdi
    rax = t222;

    // 0x142993c86: sub r8, rdi
    r8 = t223;

    // 0x142993c93: sub rdi, rax
    rdi = t224;

    // 0x142993c96: mov r11, qword ptr [rbp - 0x20]
    r11 = v4851;

    // 0x142993c9a: imul rdi, r11
    rdi = t225;

    // 0x142993c9e: sub r8, rdi
    r8 = t226;

    // 0x142993ca1: mov rbx, r8
    rbx = v6325;

    // 0x142993cae: add r8, rbx
    r8 = t227;

    // 0x142993cb1: add rdi, rax
    rdi = t228;

    // 0x142993cbe: add rax, rdi
    rax = t229;

    // 0x142993cc1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4920;

    // 0x142993cc9: add rax, r8
    rax = v6355;

    // 0x142993cd4: mov rax, qword ptr [rbp - 0xb8]
    rax = v4770;

    // 0x142993cdb: sub rax, rcx
    rax = t230;

    // 0x142993cde: sub rax, rsi
    rax = t231;

    // 0x142993ce1: mov rdi, rax
    rdi = v6398;

    // 0x142993cee: add rax, rdi
    rax = t232;

    // 0x142993cf1: add rcx, qword ptr [rbp - 0x38]
    rcx = t233;

    // 0x142993cf5: add rcx, rsi
    rcx = t234;

    // 0x142993d02: add rsi, rcx
    rsi = t235;

    // 0x142993d05: mov rdi, r11
    rdi = v6319;

    // 0x142993d08: imul rax, r11
    rax = t236;

    // 0x142993d0c: add rsi, rax
    rsi = t237;

    // 0x142993d21: imul rax, rdx
    rax = t238;

    // 0x142993d36: imul rsi, rdx
    rsi = t239;

    // 0x142993d44: add rcx, rsi
    rcx = t240;

    // 0x142993d47: imul rcx, r10
    rcx = v6491;

    // 0x142993d4b: sub rsi, rcx
    rsi = t241;

    // 0x142993d4e: imul rdi, rsi
    rdi = t242;

    // 0x142993d52: sub rsi, rdi
    rsi = t243;

    // 0x142993d5f: add rdx, rsi
    rdx = t244;

    // 0x142993d6a: sub rsi, rdx
    rsi = v6515;

    // 0x142993d77: add rsi, r8
    rsi = t245;

    // 0x142993d7a: add rsi, 0xf119
    rsi = t246;

    // 0x142993d85: add rax, r9
    rax = t247;

    // 0x142993d88: add rax, rcx
    rax = t248;

    // 0x142993d8b: add rax, rdi
    rax = t249;

    // 0x142993d8e: add rax, rdx
    rax = v6583;

    // 0x142993d91: add rax, rsi
    rax = v6591;

    // 0x142993d9e: add rcx, rax
    rcx = t250;

    // 0x142993da1: add rcx, qword ptr [rbp - 0x10]
    rcx = t251;

    // 0x142993dac: pop rbp
    rbp = v2057;

    // 0x14164982a: mov rbp, rsp
    rbp = v6638;

    // 0x14164982d: sub rsp, 0x2d0
    rsp = 0x7fff001feb60;

    // 0x141649834: mov rax, qword ptr [r12]
    rax = v5445;

    // 0x14164983f: mov rax, qword ptr [r12 + 8]
    rax = v5437;

    // 0x14164984b: mov rax, qword ptr [r12 + 0x30]
    rax = v5483;

    // 0x141649857: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141649866: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v5536;

    // 0x14164986e: mov r9, qword ptr [r12 + 0x198]
    r9 = v6369;

    // 0x14164989a: seta r8b
    r8 = t252;

    // 0x1416498a5: mov rcx, rdx
    rcx = v6712;

    // 0x1416498a8: mov r14, rdx
    r14 = v6712;

    // 0x1416498b2: sub rcx, rbx
    rcx = t253;

    // 0x1416498bf: xor rdx, r9
    rdx = t254;

    // 0x1416498c2: add rdx, rcx
    rdx = t255;

    // 0x1416498cf: add rsi, rdx
    rsi = t256;

    // 0x1416498d2: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1416498e1: imul rsi, r8
    rsi = t257;

    // 0x1416498e5: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1416498f4: mov rax, qword ptr [r12 + 0xf0]
    rax = v5635;

    // 0x141649900: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14164990f: mov rdx, qword ptr [r12 + 0x168]
    rdx = v6020;

    // 0x14164991e: mov rdx, qword ptr [r12 + 0x160]
    rdx = v6012;

    // 0x14164992d: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6097;

    // 0x14164993c: mov rdx, qword ptr [r12 + 0x180]
    rdx = v6139;

    // 0x14164994b: mov rdx, qword ptr [r12 + 0x178]
    rdx = v6126;

    // 0x14164995a: movdqu xmm0, xmmword ptr [rsi + rbx]
    zmm0 = 0x0;

    // 0x141649969: xor rdx, r9
    rdx = t258;

    // 0x14164996c: add rdx, rcx
    rdx = t259;

    // 0x141649979: add rcx, rdx
    rcx = t260;

    // 0x141649986: xor rdx, r9
    rdx = t261;

    // 0x141649989: mov rsi, rdi
    rsi = v6801;

    // 0x14164998f: add rdx, rsi
    rdx = t262;

    // 0x14164999c: add rdi, rdx
    rdi = t263;

    // 0x14164999f: imul rcx, r8
    rcx = t264;

    // 0x1416499a9: imul rdi, r8
    rdi = t265;

    // 0x1416499ad: mov r13, r8
    r13 = v6747;

    // 0x1416499c6: xor rcx, r9
    rcx = t266;

    // 0x1416499c9: add rcx, rsi
    rcx = t267;

    // 0x1416499d6: add rdx, rcx
    rdx = t268;

    // 0x1416499e3: mov rcx, r10
    rcx = v7049;

    // 0x1416499ea: mov rdi, rcx
    rdi = v7053;

    // 0x1416499f9: mov rcx, r11
    rcx = v7073;

    // 0x141649a17: mov rsi, r11
    rsi = v7073;

    // 0x141649a31: mov rsi, r11
    rsi = v7073;

    // 0x141649a4b: mov rsi, r10
    rsi = v7049;

    // 0x141649a5d: or rcx, rsi
    rcx = v7231;

    // 0x141649a60: mov rsi, r11
    rsi = v7073;

    // 0x141649a7c: or rcx, rsi
    rcx = v7265;

    // 0x141649a7f: mov rdi, r11
    rdi = v7073;

    // 0x141649a86: mov rsi, r11
    rsi = v7073;

    // 0x141649a8e: or rdi, rcx
    rdi = v7281;

    // 0x141649a91: mov r15, rsi
    r15 = v7299;

    // 0x141649aa5: or rdi, rsi
    rdi = v7315;

    // 0x141649aa8: mov rcx, rdi
    rcx = v7331;

    // 0x141649abc: xor rax, r9
    rax = t269;

    // 0x141649acd: sub rsi, r14
    rsi = t270;

    // 0x141649ad0: sub rsi, rax
    rsi = t271;

    // 0x141649add: mov r8, rcx
    r8 = v7338;

    // 0x141649ae0: mov rax, rcx
    rax = v7338;

    // 0x141649ae3: xor r8, rdi
    r8 = v7389;

    // 0x141649aea: mov rcx, r8
    rcx = v7402;

    // 0x141649af1: mov r14, r8
    r14 = v7402;

    // 0x141649b05: add rcx, rsi
    rcx = t272;

    // 0x141649b20: mov rdi, rax
    rdi = v7393;

    // 0x141649b23: xor rdi, rsi
    rdi = v7463;

    // 0x141649b2a: mov rcx, rdi
    rcx = v7474;

    // 0x141649b31: mov r8, rdi
    r8 = v7474;

    // 0x141649b42: imul rdx, r13
    rdx = t273;

    // 0x141649b50: xor rcx, r9
    rcx = t274;

    // 0x141649b5a: mov rcx, r11
    rcx = v7073;

    // 0x141649b68: mov rcx, r10
    rcx = v7049;

    // 0x141649b76: mov r9, r11
    r9 = v7073;

    // 0x141649b79: mov r13, r11
    r13 = v7073;

    // 0x141649bb8: mov rdi, rax
    rdi = v7393;

    // 0x141649bc2: xor rdi, rsi
    rdi = v7643;

    // 0x141649bc9: mov rcx, rdi
    rcx = v7665;

    // 0x141649bd0: mov r8, rdi
    r8 = v7665;

    // 0x141649c0a: xor rax, rsi
    rax = v7739;

    // 0x141649c11: mov rcx, rax
    rcx = v7748;

    // 0x141649c18: mov r8, rax
    r8 = v7748;

    // 0x141649c22: movdqu xmm1, xmmword ptr [rdx + rbx]
    zmm1 = 0x656fdca03e09a85356737b2c0089a098;

    // 0x141649c41: setne dl
    rdx = t275;

    // 0x141649c4e: mov rcx, r13
    rcx = v7580;

    // 0x141649c70: mov rax, r13
    rax = v7580;

    // 0x141649c8c: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x141649c91: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x656fdca03e09a853656fdca03e09a853;

    // 0x141649c9b: mov rcx, rax
    rcx = v7925;

    // 0x141649c9e: mov r8, rax
    r8 = v7925;

    // 0x141649caa: mov rax, r13
    rax = v7938;

    // 0x141649cb6: mov rcx, rsi
    rcx = v7957;

    // 0x141649cc4: or r9, rcx
    r9 = v7972;

    // 0x141649cce: mov rcx, r8
    rcx = v7929;

    // 0x141649cd5: mov rdx, r13
    rdx = v7938;

    // 0x141649d1d: mov rax, rcx
    rax = v8138;

    // 0x141649d20: mov rdi, rcx
    rdi = v8138;

    // 0x141649d81: mov rcx, r13
    rcx = v7938;

    // 0x141649d88: mov rdx, r8
    rdx = v7929;

    // 0x141649d96: mov rcx, rsi
    rcx = v8337;

    // 0x141649d99: mov rdi, rsi
    rdi = v8337;

    // 0x141649dbe: mov rcx, r13
    rcx = v7938;

    // 0x141649dc5: mov rsi, r8
    rsi = v7929;

    // 0x141649dc8: mov rbx, r8
    rbx = v7929;

    // 0x141649e08: mov rsi, r14
    rsi = v8508;

    // 0x141649e14: mov rax, rcx
    rax = v8519;

    // 0x141649e17: mov rdi, rcx
    rdi = v8519;

    // 0x141649e27: mov rsi, rdx
    rsi = v8542;

    // 0x141649e4c: mov rsi, r14
    rsi = v8508;

    // 0x141649e53: mov r8, rdi
    r8 = v8523;

    // 0x141649e9b: mov r8, r9
    r8 = v8704;

    // 0x141649e9e: mov r11, r9
    r11 = v8704;

    // 0x141649ea8: mov rcx, r8
    rcx = v8724;

    // 0x141649eaf: mov rax, r8
    rax = v8724;

    // 0x141649ec3: mov r10, r11
    r10 = v8715;

    // 0x141649ecd: mov rcx, r10
    rcx = v8764;

    // 0x141649ed4: mov rdx, r10
    rdx = v8764;

    // 0x141649eef: mov r9, rdx
    r9 = v8811;

    // 0x141649f16: mov rsi, r11
    rsi = v8715;

    // 0x141649f20: mov rcx, rsi
    rcx = v8862;

    // 0x141649f27: mov r8, rsi
    r8 = v8862;

    // 0x141649f3b: mov rdx, r9
    rdx = v8822;

    // 0x141649f62: mov r8, r11
    r8 = v8715;

    // 0x141649f6c: mov rcx, r8
    rcx = v8952;

    // 0x141649f73: mov r9, r8
    r9 = v8952;

    // 0x141649fa6: mov rax, r13
    rax = v7938;

    // 0x141649fb4: mov r8, rdi
    r8 = v8523;

    // 0x141649fb7: mov rcx, rdi
    rcx = v8523;

    // 0x141649fc0: mov rdx, rcx
    rdx = v9057;

    // 0x141649fc5: mov r15, rbx
    r15 = v8410;

    // 0x141649fc8: mov rdi, rbx
    rdi = v8410;

    // 0x141649fcf: mov rsi, r14
    rsi = v8508;

    // 0x141649fe7: mov rcx, r13
    rcx = v7938;

    // 0x141649fea: mov r11, r13
    r11 = v7938;

    // 0x141649ff5: mov r9, r8
    r9 = v9053;

    // 0x141649ff8: mov r10, r8
    r10 = v9053;

    // 0x141649fff: mov r8, rbx
    r8 = v8410;

    // 0x14164a00e: mov r8, r14
    r8 = v8508;

    // 0x14164a047: mov r13, qword ptr [rbp - 0x48]
    r13 = v7049;

    // 0x14164a063: mov r9, rax
    r9 = v9327;

    // 0x14164a0ea: mov r11, r10
    r11 = v9153;

    // 0x14164a0fc: mov r15, r14
    r15 = v8508;

    // 0x14164a133: mov rsi, r14
    rsi = v8508;

    // 0x14164a13a: mov rax, r10
    rax = v9153;

    // 0x14164a169: mov rsi, r14
    rsi = v8508;

    // 0x14164a170: mov r9, r10
    r9 = v9153;

    // 0x14164a1b8: mov rsi, rdx
    rsi = v9880;

    // 0x14164a1bb: mov r10, rdx
    r10 = v9880;

    // 0x14164a1c9: or r13, rsi
    r13 = v9847;

    // 0x14164a1cc: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8410;

    // 0x14164a1d7: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7938;

    // 0x14164a1f5: mov r12, rbx
    r12 = v9922;

    // 0x14164a1fc: mov rdx, r11
    rdx = v9547;

    // 0x14164a241: mov rax, rdx
    rax = v10086;

    // 0x14164a29e: mov rax, qword ptr [rbp - 0xe8]
    rax = v9035;

    // 0x14164a2ab: mov rax, rdx
    rax = v10238;

    // 0x14164a305: mov rsi, r11
    rsi = v9547;

    // 0x14164a323: mov rax, rdx
    rax = v10430;

    // 0x14164a326: mov r8, rdx
    r8 = v10430;

    // 0x14164a344: mov rdx, rbx
    rdx = v9922;

    // 0x14164a34e: mov r12, qword ptr [rbp - 0x38]
    r12 = v8410;

    // 0x14164a3b1: mov r8, r13
    r8 = v10623;

    // 0x14164a3bb: mov rcx, r8
    rcx = v10641;

    // 0x14164a3c2: mov rax, r8
    rax = v10641;

    // 0x14164a3d6: mov r9, r13
    r9 = v10623;

    // 0x14164a3e0: mov rcx, r9
    rcx = v10681;

    // 0x14164a3e7: mov r14, r9
    r14 = v10681;

    // 0x14164a419: mov rsi, r13
    rsi = v10623;

    // 0x14164a42b: mov rcx, rsi
    rcx = v10766;

    // 0x14164a432: mov r8, rsi
    r8 = v10766;

    // 0x14164a46e: mov rsi, r13
    rsi = v10623;

    // 0x14164a480: mov rcx, rsi
    rcx = v10860;

    // 0x14164a487: mov r8, rsi
    r8 = v10860;

    // 0x14164a4ef: mov r10, qword ptr [rbp - 0x58]
    r10 = v7938;

    // 0x14164a55a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9547;

    // 0x14164a563: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9574;

    // 0x14164a585: mov rcx, r10
    rcx = v11045;

    // 0x14164a5ec: mov r10, qword ptr [rbp - 0x48]
    r10 = v7049;

    // 0x14164a65c: mov rsi, r8
    rsi = v11611;

    // 0x14164a6bc: mov rcx, rdx
    rcx = v11777;

    // 0x14164a716: mov r8, qword ptr [rbp - 0x40]
    r8 = v9547;

    // 0x14164a71a: mov rax, r8
    rax = v11929;

    // 0x14164a721: mov rsi, rdi
    rsi = v11224;

    // 0x14164a72e: mov rax, rcx
    rax = v11957;

    // 0x14164a731: mov rdx, rcx
    rdx = v11957;

    // 0x14164a74f: mov r9, qword ptr [rbp - 0x58]
    r9 = v7938;

    // 0x14164a753: mov rax, r9
    rax = v11997;

    // 0x14164a75a: mov rcx, r12
    rcx = v10481;

    // 0x14164a7b3: mov rcx, rsi
    rcx = v12157;

    // 0x14164a812: mov rdx, rbx
    rdx = v12299;

    // 0x14164a81c: mov rcx, rdx
    rcx = v12317;

    // 0x14164a823: mov r9, rdx
    r9 = v12317;

    // 0x14164a837: mov rdi, rbx
    rdi = v12299;

    // 0x14164a841: mov rcx, rdi
    rcx = v12357;

    // 0x14164a848: mov r8, rdi
    r8 = v12357;

    // 0x14164a863: mov rdi, r9
    rdi = v12393;

    // 0x14164a87d: mov rax, rbx
    rax = v12299;

    // 0x14164a88f: mov rcx, rax
    rcx = v12444;

    // 0x14164a896: mov rdx, rax
    rdx = v12444;

    // 0x14164a8c5: mov rdx, rbx
    rdx = v12299;

    // 0x14164a8da: mov rcx, rdx
    rcx = v12529;

    // 0x14164a8e1: mov rsi, rdx
    rsi = v12529;

    // 0x14164a913: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6831;

    // 0x14164a917: mov r12, rdi
    r12 = v12602;

    // 0x14164a920: xor r12, rcx
    r12 = v12600;

    // 0x14164a927: mov rcx, r12
    rcx = v12619;

    // 0x14164a92e: mov r15, r12
    r15 = v12619;

    // 0x14164a942: mov r11, rdi
    r11 = v12602;

    // 0x14164a945: xor r11, rcx
    r11 = v12648;

    // 0x14164a94c: mov rcx, r11
    rcx = v12659;

    // 0x14164a953: mov r14, r11
    r14 = v12659;

    // 0x14164a967: mov r10, rdi
    r10 = v12602;

    // 0x14164a96a: xor r10, rcx
    r10 = v12688;

    // 0x14164a971: mov rcx, r10
    rcx = v12699;

    // 0x14164a978: mov r8, r10
    r8 = v12699;

    // 0x14164a98c: xor rdi, rcx
    rdi = v12728;

    // 0x14164a993: mov rcx, rdi
    rcx = v12737;

    // 0x14164a99a: mov rsi, rdi
    rsi = v12737;

    // 0x14164a9b2: imul rcx, qword ptr [rbp - 0x100]
    rcx = v7433;

    // 0x14164a9ba: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7520;

    // 0x14164a9c1: mov r9, qword ptr [rbp - 0x130]
    r9 = v7353;

    // 0x14164a9c8: sub r9, rdx
    r9 = t276;

    // 0x14164a9d5: add rax, r9
    rax = t277;

    // 0x14164a9d8: add rax, rcx
    rax = t278;

    // 0x14164a9db: mov r9, qword ptr [rbp - 0x160]
    r9 = v6747;

    // 0x14164a9e2: imul rax, r9
    rax = t279;

    // 0x14164a9e6: add rdx, qword ptr [rbp - 0x168]
    rdx = t280;

    // 0x14164a9ed: add rdx, rax
    rdx = t281;

    // 0x14164aa01: mov rdx, qword ptr [rbp - 0x170]
    rdx = v6714;

    // 0x14164aa08: xor rax, rdx
    rax = t282;

    // 0x14164aa15: xor rcx, rdx
    rcx = t283;

    // 0x14164aa18: sub rcx, rax
    rcx = t284;

    // 0x14164aa25: add rdx, rcx
    rdx = t285;

    // 0x14164aa28: add rax, qword ptr [rbp - 0x1d0]
    rax = t286;

    // 0x14164aa39: add rcx, rax
    rcx = t287;

    // 0x14164aa3c: imul rdx, r9
    rdx = t288;

    // 0x14164aa40: add rcx, rdx
    rcx = t289;

    // 0x14164aada: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6831;

    // 0x14164aade: xor rdx, rax
    rdx = v13074;

    // 0x14164aae5: mov rcx, rdx
    rcx = v13085;

    // 0x14164aaec: mov rsi, rdx
    rsi = v13085;

    // 0x14164ab1e: mov r14, qword ptr [rbp - 0x218]
    r14 = v7393;

    // 0x14164ab25: xor r14, rax
    r14 = v13151;

    // 0x14164ab2c: mov rcx, r14
    rcx = v13162;

    // 0x14164ab33: mov r9, r14
    r9 = v13162;

    // 0x14164ab47: mov rsi, qword ptr [rbp - 0x200]
    rsi = v8715;

    // 0x14164ab55: mov rcx, rsi
    rcx = v13202;

    // 0x14164ab5c: mov rdi, rsi
    rdi = v13202;

    // 0x14164ab5f: mov r12, rsi
    r12 = v13202;

    // 0x14164ab7a: mov rcx, rbx
    rcx = v13242;

    // 0x14164ab81: mov r8, rbx
    r8 = v13242;

    // 0x14164ab95: mov rdx, r13
    rdx = v10623;

    // 0x14164ab9f: mov rax, rdx
    rax = v13282;

    // 0x14164aba6: mov r13, rdx
    r13 = v13282;

    // 0x14164abc0: mov rax, qword ptr [rbp - 0x170]
    rax = v6714;

    // 0x14164abc7: mov ecx, eax
    rcx = t290;

    // 0x14164abc9: xor ecx, 0xb5
    rcx = t291;

    // 0x14164abcf: add ecx, 0x296a29c9
    rcx = t292;

    // 0x14164abfd: mov ecx, eax
    rcx = t293;

    // 0x14164abff: not cl
    rcx = t294;

    // 0x14164ac01: or cl, byte ptr [rbp - 0xc8]
    rcx = t295;

    // 0x14164ac07: mov rsi, qword ptr [rbp - 0x160]
    rsi = v6747;

    // 0x14164ac0e: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12773;

    // 0x14164ac12: and dl, sil
    rdx = t296;

    // 0x14164ac15: movzx edi, dl
    rdi = t297;

    // 0x14164ac18: mov edx, edi
    rdx = t297;

    // 0x14164ac1e: or dl, cl
    rdx = t298;

    // 0x14164ac20: movzx r8d, dl
    r8 = t299;

    // 0x14164ac48: sub r9, r15
    r9 = v13492;

    // 0x14164ac5b: mov rdx, rax
    rdx = v13331;

    // 0x14164ac5e: and eax, esi
    rax = t300;

    // 0x14164ac67: imul rcx, rax
    rcx = t301;

    // 0x14164ac6b: add rcx, r15
    rcx = v13546;

    // 0x14164ac78: sub rax, rcx
    rax = t302;

    // 0x14164ac7b: add rcx, qword ptr [rbp - 0x1d8]
    rcx = t303;

    // 0x14164ac8c: add rsi, rcx
    rsi = t304;

    // 0x14164ac8f: imul rax, rdi
    rax = t305;

    // 0x14164ac93: add rsi, rax
    rsi = t306;

    // 0x14164aca4: xor rax, rdx
    rax = t307;

    // 0x14164aca7: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6712;

    // 0x14164acae: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6673;

    // 0x14164acb5: sub rcx, rdx
    rcx = t308;

    // 0x14164acb8: sub rcx, rax
    rcx = t309;

    // 0x14164acbb: mov rsi, rcx
    rsi = v13630;

    // 0x14164acc8: add rcx, rsi
    rcx = t310;

    // 0x14164accb: add rax, rdx
    rax = t311;

    // 0x14164acd8: add rdx, rax
    rdx = t312;

    // 0x14164acdb: and r8d, 1
    r8 = t313;

    // 0x14164ace3: imul rcx, r8
    rcx = t314;

    // 0x14164ace7: add rdx, rcx
    rdx = t315;

    // 0x14164acf1: mov rax, qword ptr [rbp - 0x158]
    rax = v6686;

    // 0x14164acf8: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6844;

    // 0x14164acff: sub rax, rcx
    rax = t316;

    // 0x14164ad02: imul rax, r8
    rax = t317;

    // 0x14164ad06: add rax, rcx
    rax = t318;

    // 0x14164ad1a: mov r8, qword ptr [rbp - 0x128]
    r8 = v6699;

    // 0x14164ad21: and rcx, r8
    rcx = t319;

    // 0x14164ad24: add rcx, rcx
    rcx = t320;

    // 0x14164ad31: lea rax, [r8 + rsi]
    rax = t321;

    // 0x14164ad35: mov rdi, rax
    rdi = v13766;

    // 0x14164ad38: sub rax, rcx
    rax = t322;

    // 0x14164ad45: and rdi, rcx
    rdi = t323;

    // 0x14164ad48: mov rdx, r8
    rdx = v13747;

    // 0x14164ad4b: shr rdx, 0x26
    rdx = t324;

    // 0x14164ad4f: shr r8, 0x25
    r8 = t325;

    // 0x14164ad53: and r8d, 0x4dff7b
    r8 = t326;

    // 0x14164ad5d: adc edx, 0
    rdx = t327;

    // 0x14164ad60: and rax, rcx
    rax = t328;

    // 0x14164ad66: sbb edx, r8d
    rdx = t329;

    // 0x14164ad78: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8138;

    // 0x14164ad8b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8273;

    // 0x14164adac: mov r8, rdi
    r8 = v13925;

    // 0x14164adb6: mov rcx, r8
    rcx = v13943;

    // 0x14164adbd: mov rsi, r8
    rsi = v13943;

    // 0x14164add1: mov r10, rdi
    r10 = v13925;

    // 0x14164addb: mov rcx, r10
    rcx = v13983;

    // 0x14164ade2: mov r11, r10
    r11 = v13983;

    // 0x14164adf6: mov r14, rdi
    r14 = v13925;

    // 0x14164ae00: mov rcx, r14
    rcx = v14023;

    // 0x14164ae07: mov r15, r14
    r15 = v14023;

    // 0x14164ae22: mov rcx, rdi
    rcx = v14061;

    // 0x14164ae29: mov r13, rdi
    r13 = v14061;

    // 0x14164ae33: add edx, 0x226ffbd
    rdx = t330;

    // 0x14164ae39: shl rdx, 0x26
    rdx = t331;

    // 0x14164ae3d: or rdx, rax
    rdx = t332;

    // 0x14164ae40: mov rax, qword ptr [rbp - 0x150]
    rax = v6818;

    // 0x14164ae47: sub rax, rdx
    rax = t333;

    // 0x14164ae4a: imul rax, qword ptr [rbp - 0x38]
    rax = t334;

    // 0x14164ae4f: add rax, rdx
    rax = t335;

    // 0x14164aec8: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v10430;

    // 0x14164aede: mov rax, qword ptr [rbp - 0x78]
    rax = v10594;

    // 0x14164af01: mov rax, rsi
    rax = v14331;

    // 0x14164af0b: mov rcx, rax
    rcx = v14349;

    // 0x14164af12: mov r8, rax
    r8 = v14349;

    // 0x14164af26: mov r10, rsi
    r10 = v14331;

    // 0x14164af30: mov rcx, r10
    rcx = v14389;

    // 0x14164af37: mov r9, r10
    r9 = v14389;

    // 0x14164af3e: shr r9, cl
    r9 = v14404;

    // 0x14164af4b: mov rdx, rsi
    rdx = v14331;

    // 0x14164af55: mov rcx, rdx
    rcx = v14429;

    // 0x14164af5c: mov r11, rdx
    r11 = v14429;

    // 0x14164af77: mov rcx, rsi
    rcx = v14467;

    // 0x14164af7e: mov r14, rsi
    r14 = v14467;

    // 0x14164af85: shr r14, cl
    r14 = v14482;

    // 0x14164aff7: mov rcx, qword ptr [rbp - 0x108]
    rcx = v9327;

    // 0x14164b01a: mov r10, rcx
    r10 = v14660;

    // 0x14164b01d: mov rdi, rcx
    rdi = v14660;

    // 0x14164b027: mov rcx, r10
    rcx = v14680;

    // 0x14164b02e: mov r8, r10
    r8 = v14680;

    // 0x14164b042: mov r11, rdi
    r11 = v14671;

    // 0x14164b04c: mov rcx, r11
    rcx = v14720;

    // 0x14164b053: mov r14, r11
    r14 = v14720;

    // 0x14164b067: mov rbx, rdi
    rbx = v14671;

    // 0x14164b071: mov rcx, rbx
    rcx = v14760;

    // 0x14164b078: mov r15, rbx
    r15 = v14760;

    // 0x14164b093: mov rcx, rdi
    rcx = v14798;

    // 0x14164b09a: mov r13, rdi
    r13 = v14798;

    // 0x14164b108: mov rax, qword ptr [rbp - 0x1e8]
    rax = v11902;

    // 0x14164b118: mov rdx, qword ptr [rbp - 0x220]
    rdx = v9880;

    // 0x14164b12b: mov rax, qword ptr [rbp - 0x90]
    rax = v10042;

    // 0x14164b14f: mov r11, rdx
    r11 = v15028;

    // 0x14164b159: mov rcx, r11
    rcx = v15046;

    // 0x14164b160: mov r9, r11
    r9 = v15046;

    // 0x14164b174: mov r14, rdx
    r14 = v15028;

    // 0x14164b17e: mov rcx, r14
    rcx = v15086;

    // 0x14164b185: mov r15, r14
    r15 = v15086;

    // 0x14164b199: mov rdi, rdx
    rdi = v15028;

    // 0x14164b1a3: mov rcx, rdi
    rcx = v15126;

    // 0x14164b1aa: mov rbx, rdi
    rbx = v15126;

    // 0x14164b1c5: mov rcx, rdx
    rcx = v15164;

    // 0x14164b1cc: mov r13, rdx
    r13 = v15164;

    // 0x14164b275: mov r11, r8
    r11 = v15374;

    // 0x14164b27f: mov rcx, r11
    rcx = v15392;

    // 0x14164b286: mov r9, r11
    r9 = v15392;

    // 0x14164b29a: mov r14, r8
    r14 = v15374;

    // 0x14164b2a4: mov rcx, r14
    rcx = v15432;

    // 0x14164b2ab: mov rdx, r14
    rdx = v15432;

    // 0x14164b2bf: mov rbx, r8
    rbx = v15374;

    // 0x14164b2c9: mov rcx, rbx
    rcx = v15472;

    // 0x14164b2d0: mov r15, rbx
    r15 = v15472;

    // 0x14164b2eb: mov rcx, r8
    rcx = v15510;

    // 0x14164b2f2: mov r13, r8
    r13 = v15510;

    // 0x14164b35b: mov r11, qword ptr [rbp - 0x88]
    r11 = v7213;

    // 0x14164b393: mov rax, r11
    rax = v15701;

    // 0x14164b39d: mov rcx, rax
    rcx = v15719;

    // 0x14164b3a4: mov r14, rax
    r14 = v15719;

    // 0x14164b3ab: shr r14, cl
    r14 = v15734;

    // 0x14164b3b8: mov r12, r11
    r12 = v15701;

    // 0x14164b3c2: mov rcx, r12
    rcx = v15759;

    // 0x14164b3c9: mov r15, r12
    r15 = v15759;

    // 0x14164b3dd: mov rdi, r11
    rdi = v15701;

    // 0x14164b3e7: mov rcx, rdi
    rcx = v15799;

    // 0x14164b3ee: mov rbx, rdi
    rbx = v15799;

    // 0x14164b409: mov rcx, r11
    rcx = v15837;

    // 0x14164b410: mov r9, r11
    r9 = v15837;

    // 0x14164b489: mov rax, qword ptr [rbp - 0x210]
    rax = v11957;

    // 0x14164b498: mov rbx, qword ptr [rbp - 0x118]
    rbx = v7560;

    // 0x14164b4a3: mov rax, qword ptr [rbp - 0x80]
    rax = v12120;

    // 0x14164b4c6: mov r9, rbx
    r9 = v16062;

    // 0x14164b4d0: mov rcx, r9
    rcx = v16080;

    // 0x14164b4d7: mov r10, r9
    r10 = v16080;

    // 0x14164b4eb: mov r14, rbx
    r14 = v16062;

    // 0x14164b4f5: mov rcx, r14
    rcx = v16120;

    // 0x14164b4fc: mov rax, r14
    rax = v16120;

    // 0x14164b510: mov rsi, rbx
    rsi = v16062;

    // 0x14164b51a: mov rcx, rsi
    rcx = v16160;

    // 0x14164b521: mov rdi, rsi
    rdi = v16160;

    // 0x14164b53c: mov rcx, rbx
    rcx = v16198;

    // 0x14164b543: mov r12, rbx
    r12 = v16198;

    // 0x14164b5a2: mov rax, qword ptr [rbp - 0x248]
    rax = v8542;

    // 0x14164b5ac: mov r14, qword ptr [rbp - 0xa0]
    r14 = v7077;

    // 0x14164b5be: mov rax, qword ptr [rbp - 0xb8]
    rax = v8675;

    // 0x14164b5e0: mov rax, r14
    rax = v16387;

    // 0x14164b5ea: mov rcx, rax
    rcx = v16405;

    // 0x14164b5f1: mov r10, rax
    r10 = v16405;

    // 0x14164b605: mov r15, r14
    r15 = v16387;

    // 0x14164b60f: mov rcx, r15
    rcx = v16445;

    // 0x14164b616: mov rdx, r15
    rdx = v16445;

    // 0x14164b62a: mov rsi, r14
    rsi = v16387;

    // 0x14164b634: mov rcx, rsi
    rcx = v16485;

    // 0x14164b63b: mov r12, rsi
    r12 = v16485;

    // 0x14164b642: shr r12, cl
    r12 = v16500;

    // 0x14164b656: mov rcx, r14
    rcx = v16523;

    // 0x14164b65d: mov r8, r14
    r8 = v16523;

    // 0x14164b6bc: mov r10, qword ptr [rbp - 0x98]
    r10 = v7580;

    // 0x14164b6f7: mov r15, r10
    r15 = v16705;

    // 0x14164b701: mov rcx, r15
    rcx = v16723;

    // 0x14164b708: mov r11, r15
    r11 = v16723;

    // 0x14164b71c: mov r12, r10
    r12 = v16705;

    // 0x14164b726: mov rcx, r12
    rcx = v16763;

    // 0x14164b72d: mov r13, r12
    r13 = v16763;

    // 0x14164b741: mov rax, r10
    rax = v16705;

    // 0x14164b74b: mov rcx, rax
    rcx = v16803;

    // 0x14164b752: mov rdi, rax
    rdi = v16803;

    // 0x14164b774: mov rcx, r10
    rcx = v16855;

    // 0x14164b77b: mov rbx, r10
    rbx = v16855;

    // 0x14164b7ec: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7170;

    // 0x14164b825: mov r14, r10
    r14 = v17060;

    // 0x14164b82f: mov rcx, r14
    rcx = v17078;

    // 0x14164b836: mov r15, r14
    r15 = v17078;

    // 0x14164b84a: mov r13, r10
    r13 = v17060;

    // 0x14164b854: mov rcx, r13
    rcx = v17118;

    // 0x14164b85b: mov r12, r13
    r12 = v17118;

    // 0x14164b86f: mov rsi, r10
    rsi = v17060;

    // 0x14164b879: mov rcx, rsi
    rcx = v17158;

    // 0x14164b880: mov rdi, rsi
    rdi = v17158;

    // 0x14164b89f: mov rcx, r10
    rcx = v17198;

    // 0x14164b8a6: mov rbx, r10
    rbx = v17198;

    // 0x14164b920: mov rax, qword ptr [rbp - 0x240]
    rax = v11611;

    // 0x14164b92a: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7880;

    // 0x14164b93c: mov rax, qword ptr [rbp - 0xc0]
    rax = v11724;

    // 0x14164b963: mov r11, r8
    r11 = v17419;

    // 0x14164b96d: mov rcx, r11
    rcx = v17437;

    // 0x14164b974: mov r14, r11
    r14 = v17437;

    // 0x14164b988: mov r12, r8
    r12 = v17419;

    // 0x14164b992: mov rcx, r12
    rcx = v17477;

    // 0x14164b999: mov rax, r12
    rax = v17477;

    // 0x14164b9ad: mov rsi, r8
    rsi = v17419;

    // 0x14164b9b7: mov rcx, rsi
    rcx = v17517;

    // 0x14164b9be: mov rdi, rsi
    rdi = v17517;

    // 0x14164b9d9: mov rcx, r8
    rcx = v17555;

    // 0x14164b9e0: mov r13, r8
    r13 = v17555;

    // 0x14164ba47: mov rax, qword ptr [rbp - 0x250]
    rax = v10086;

    // 0x14164ba51: mov r15, qword ptr [rbp - 0xd8]
    r15 = v7833;

    // 0x14164ba63: mov rax, qword ptr [rbp - 0x1b8]
    rax = v10192;

    // 0x14164ba8a: mov rax, r15
    rax = v17760;

    // 0x14164ba94: mov rcx, rax
    rcx = v17778;

    // 0x14164ba9b: mov r11, rax
    r11 = v17778;

    // 0x14164baaf: mov r12, r15
    r12 = v17760;

    // 0x14164bab9: mov rcx, r12
    rcx = v17818;

    // 0x14164bac0: mov r13, r12
    r13 = v17818;

    // 0x14164bad4: mov rsi, r15
    rsi = v17760;

    // 0x14164bade: mov rcx, rsi
    rcx = v17858;

    // 0x14164bae5: mov rdi, rsi
    rdi = v17858;

    // 0x14164bb00: mov rcx, r15
    rcx = v17896;

    // 0x14164bb07: mov r10, r15
    r10 = v17896;

    // 0x14164bb7b: mov rax, qword ptr [rbp - 0x258]
    rax = v10238;

    // 0x14164bb85: mov r15, qword ptr [rbp - 0xe0]
    r15 = v7540;

    // 0x14164bb97: mov rax, qword ptr [rbp - 0xe8]
    rax = v10344;

    // 0x14164bbbe: mov rax, r15
    rax = v18110;

    // 0x14164bbc8: mov rcx, rax
    rcx = v18128;

    // 0x14164bbcf: mov r11, rax
    r11 = v18128;

    // 0x14164bbe3: mov r12, r15
    r12 = v18110;

    // 0x14164bbed: mov rcx, r12
    rcx = v18168;

    // 0x14164bbf4: mov r13, r12
    r13 = v18168;

    // 0x14164bc08: mov rsi, r15
    rsi = v18110;

    // 0x14164bc12: mov rcx, rsi
    rcx = v18208;

    // 0x14164bc19: mov rdi, rsi
    rdi = v18208;

    // 0x14164bc34: mov rcx, r15
    rcx = v18246;

    // 0x14164bc3b: mov r10, r15
    r10 = v18246;

    // 0x14164bcaf: mov rax, qword ptr [rbp - 0x260]
    rax = v8337;

    // 0x14164bcb9: mov r15, qword ptr [rbp - 0xf8]
    r15 = v7127;

    // 0x14164bccb: mov rax, qword ptr [rbp - 0x1c0]
    rax = v8472;

    // 0x14164bcf2: mov rax, r15
    rax = v18460;

    // 0x14164bcfc: mov rcx, rax
    rcx = v18478;

    // 0x14164bd03: mov r11, rax
    r11 = v18478;

    // 0x14164bd17: mov r12, r15
    r12 = v18460;

    // 0x14164bd21: mov rcx, r12
    rcx = v18518;

    // 0x14164bd28: mov r13, r12
    r13 = v18518;

    // 0x14164bd3c: mov rsi, r15
    rsi = v18460;

    // 0x14164bd46: mov rcx, rsi
    rcx = v18558;

    // 0x14164bd4d: mov rdi, rsi
    rdi = v18558;

    // 0x14164bd68: mov rcx, r15
    rcx = v18596;

    // 0x14164bd6f: mov r10, r15
    r10 = v18596;

    // 0x14164bde3: mov rax, qword ptr [rbp - 0x30]
    rax = v12157;

    // 0x14164bdea: mov r10, qword ptr [rbp - 0xf0]
    r10 = v7582;

    // 0x14164bdfc: mov rax, qword ptr [rbp - 0x58]
    rax = v12279;

    // 0x14164be20: mov r14, r10
    r14 = v18810;

    // 0x14164be2a: mov rcx, r14
    rcx = v18828;

    // 0x14164be31: mov r11, r14
    r11 = v18828;

    // 0x14164be45: mov r15, r10
    r15 = v18810;

    // 0x14164be4f: mov rcx, r15
    rcx = v18868;

    // 0x14164be56: mov r12, r15
    r12 = v18868;

    // 0x14164be6a: mov rsi, r10
    rsi = v18810;

    // 0x14164be74: mov rcx, rsi
    rcx = v18908;

    // 0x14164be7b: mov rdi, rsi
    rdi = v18908;

    // 0x14164be96: mov rcx, r10
    rcx = v18946;

    // 0x14164be9d: mov r13, r10
    r13 = v18946;

    // 0x14164bf11: mov rcx, qword ptr [rbp - 0x268]
    rcx = v7957;

    // 0x14164bf1b: mov rax, qword ptr [rbp - 0x68]
    rax = v7247;

    // 0x14164bf2b: mov rax, qword ptr [rbp - 0x1c8]
    rax = v8079;

    // 0x14164bf4a: mov r14, r10
    r14 = v19146;

    // 0x14164bf54: mov rcx, r14
    rcx = v19164;

    // 0x14164bf5b: mov r15, r14
    r15 = v19164;

    // 0x14164bf65: mov rax, r10
    rax = v19146;

    // 0x14164bf79: mov rcx, rax
    rcx = v19204;

    // 0x14164bf80: mov r12, rax
    r12 = v19204;

    // 0x14164bf94: mov rsi, r10
    rsi = v19146;

    // 0x14164bf9e: mov rcx, rsi
    rcx = v19244;

    // 0x14164bfa5: mov rdi, rsi
    rdi = v19244;

    // 0x14164bfc0: mov rcx, r10
    rcx = v19282;

    // 0x14164bfc7: mov r13, r10
    r13 = v19282;

    // 0x14164c03b: mov rax, qword ptr [rbp - 0x70]
    rax = v8273;

    // 0x14164c052: mov rdi, rsi
    rdi = v19459;

    // 0x14164c05c: mov rcx, rdi
    rcx = v19472;

    // 0x14164c063: mov r11, rdi
    r11 = v19472;

    // 0x14164c06a: shr r11, cl
    r11 = v19487;

    // 0x14164c077: mov rax, rsi
    rax = v19459;

    // 0x14164c081: mov rcx, rax
    rcx = v19512;

    // 0x14164c088: mov r13, rax
    r13 = v19512;

    // 0x14164c08f: shr r13, cl
    r13 = v19527;

    // 0x14164c09c: mov r15, rsi
    r15 = v19459;

    // 0x14164c0a6: mov rcx, r15
    rcx = v19552;

    // 0x14164c0ad: mov r10, r15
    r10 = v19552;

    // 0x14164c0c8: mov rcx, rsi
    rcx = v19590;

    // 0x14164c0cf: mov rdx, rsi
    rdx = v19590;

    // 0x14164c0fd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6831;

    // 0x14164c101: sub r9, rcx
    r9 = v19642;

    // 0x14164c10c: sub r8, rcx
    r8 = v19651;

    // 0x14164c10f: add rcx, r9
    rcx = v19665;

    // 0x14164c112: sub r8, r9
    r8 = v19669;

    // 0x14164c11a: add r8, rcx
    r8 = v19677;

    // 0x14164c187: mov r12, qword ptr [rbp - 0x110]
    r12 = v14284;

    // 0x14164c18e: mov r9, r12
    r9 = v19826;

    // 0x14164c19c: mov rcx, r9
    rcx = v19839;

    // 0x14164c1a3: mov r10, r9
    r10 = v19839;

    // 0x14164c1b7: mov r14, r12
    r14 = v19826;

    // 0x14164c1c1: mov rcx, r14
    rcx = v19879;

    // 0x14164c1c8: mov rax, r14
    rax = v19879;

    // 0x14164c1dc: mov rdi, r12
    rdi = v19826;

    // 0x14164c1e6: mov rcx, rdi
    rcx = v19919;

    // 0x14164c1ed: mov rbx, rdi
    rbx = v19919;

    // 0x14164c208: mov rcx, r12
    rcx = v19957;

    // 0x14164c20f: mov r15, r12
    r15 = v19957;

    // 0x14164c216: shr r15, cl
    r15 = v19972;

    // 0x14164c293: mov rax, r11
    rax = v20128;

    // 0x14164c29d: mov rcx, rax
    rcx = v20141;

    // 0x14164c2a4: mov r14, rax
    r14 = v20141;

    // 0x14164c2b8: mov r15, r11
    r15 = v20128;

    // 0x14164c2c2: mov rcx, r15
    rcx = v20181;

    // 0x14164c2c9: mov r8, r15
    r8 = v20181;

    // 0x14164c2dd: mov r12, r11
    r12 = v20128;

    // 0x14164c2e7: mov rcx, r12
    rcx = v20221;

    // 0x14164c2ee: mov rbx, r12
    rbx = v20221;

    // 0x14164c309: mov rcx, r11
    rcx = v20259;

    // 0x14164c310: mov r9, r11
    r9 = v20259;

    // 0x14164c38f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14981;

    // 0x14164c393: mov r9, rdx
    r9 = v20424;

    // 0x14164c39d: mov rcx, r9
    rcx = v20435;

    // 0x14164c3a4: mov r10, r9
    r10 = v20435;

    // 0x14164c3b8: mov r11, rdx
    r11 = v20424;

    // 0x14164c3c2: mov rcx, r11
    rcx = v20475;

    // 0x14164c3c9: mov r8, r11
    r8 = v20475;

    // 0x14164c3dd: mov r14, rdx
    r14 = v20424;

    // 0x14164c3e7: mov rcx, r14
    rcx = v20515;

    // 0x14164c3ee: mov rbx, r14
    rbx = v20515;

    // 0x14164c409: mov rcx, rdx
    rcx = v20553;

    // 0x14164c410: mov r12, rdx
    r12 = v20553;

    // 0x14164c491: mov rdx, qword ptr [rbp - 0x270]
    rdx = v7053;

    // 0x14164c4a5: mov r9, rdx
    r9 = v20738;

    // 0x14164c4a8: xor r9, rax
    r9 = v20745;

    // 0x14164c4af: mov rcx, r9
    rcx = v20756;

    // 0x14164c4b6: mov rsi, r9
    rsi = v20756;

    // 0x14164c4ca: mov r8, rdx
    r8 = v20738;

    // 0x14164c4cd: xor r8, r13
    r8 = v20785;

    // 0x14164c4d4: mov rcx, r8
    rcx = v20796;

    // 0x14164c4db: mov r10, r8
    r10 = v20796;

    // 0x14164c4ef: mov rbx, rdx
    rbx = v20738;

    // 0x14164c4f2: xor rbx, r11
    rbx = v20825;

    // 0x14164c4f9: mov rcx, rbx
    rcx = v20836;

    // 0x14164c500: mov r14, rbx
    r14 = v20836;

    // 0x14164c514: xor rdx, r15
    rdx = v20865;

    // 0x14164c51b: mov rcx, rdx
    rcx = v20874;

    // 0x14164c522: mov r12, rdx
    r12 = v20874;

    // 0x14164c531: mov rax, qword ptr [rbp - 0x10]
    rax = v20598;

    // 0x14164c53c: mov rdi, rax
    rdi = v20921;

    // 0x14164c57e: or rcx, rax
    rcx = v20964;

    // 0x14164c59a: or rax, rcx
    rax = v20998;

    // 0x14164c5a0: mov rax, qword ptr [rbp - 0x88]
    rax = v7213;

    // 0x14164c5b9: mov r9, rax
    r9 = v21052;

    // 0x14164c5bc: mov r13, rax
    r13 = v21052;

    // 0x14164c5bf: xor r9, rcx
    r9 = v21059;

    // 0x14164c5c6: mov rcx, r9
    rcx = v21072;

    // 0x14164c5cd: mov rsi, r9
    rsi = v21072;

    // 0x14164c5e1: mov r8, r13
    r8 = v21063;

    // 0x14164c5e4: xor r8, rax
    r8 = v21101;

    // 0x14164c5eb: mov rcx, r8
    rcx = v21112;

    // 0x14164c5f2: mov r10, r8
    r10 = v21112;

    // 0x14164c606: mov rbx, r13
    rbx = v21063;

    // 0x14164c609: xor rbx, r11
    rbx = v21141;

    // 0x14164c610: mov rcx, rbx
    rcx = v21152;

    // 0x14164c617: mov r14, rbx
    r14 = v21152;

    // 0x14164c62b: xor r13, r15
    r13 = v21181;

    // 0x14164c632: mov rcx, r13
    rcx = v21190;

    // 0x14164c639: mov r12, r13
    r12 = v21190;

    // 0x14164c649: or rdi, rdx
    rdi = v21227;

    // 0x14164c68f: or rcx, rax
    rcx = v21285;

    // 0x14164c6ab: or rax, rcx
    rax = v21319;

    // 0x14164c6bb: mov r13, qword ptr [rbp - 0x278]
    r13 = v7602;

    // 0x14164c6c2: mov rdi, r13
    rdi = v21371;

    // 0x14164c6c5: xor rdi, rax
    rdi = v21369;

    // 0x14164c6cc: mov rcx, rdi
    rcx = v21382;

    // 0x14164c6d3: mov r9, rdi
    r9 = v21382;

    // 0x14164c6e7: mov r10, r13
    r10 = v21371;

    // 0x14164c6ea: xor r10, rax
    r10 = v21411;

    // 0x14164c6f1: mov rcx, r10
    rcx = v21422;

    // 0x14164c6f8: mov r8, r10
    r8 = v21422;

    // 0x14164c70c: mov rbx, r13
    rbx = v21371;

    // 0x14164c70f: xor rbx, r11
    rbx = v21451;

    // 0x14164c716: mov rcx, rbx
    rcx = v21462;

    // 0x14164c71d: mov r14, rbx
    r14 = v21462;

    // 0x14164c724: shr r14, cl
    r14 = v21477;

    // 0x14164c731: xor r13, r15
    r13 = v21491;

    // 0x14164c738: mov rcx, r13
    rcx = v21500;

    // 0x14164c73f: mov r12, r13
    r12 = v21500;

    // 0x14164c759: mov rsi, qword ptr [rbp - 0x10]
    rsi = v21234;

    // 0x14164c7a6: or rcx, rax
    rcx = v21606;

    // 0x14164c7c2: or rax, rcx
    rax = v21640;

    // 0x14164c7c8: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7077;

    // 0x14164c7e1: mov r9, r13
    r9 = v21694;

    // 0x14164c7e4: xor r9, rax
    r9 = v21701;

    // 0x14164c7eb: mov rcx, r9
    rcx = v21712;

    // 0x14164c7f2: mov rsi, r9
    rsi = v21712;

    // 0x14164c806: mov r8, r13
    r8 = v21694;

    // 0x14164c809: xor r8, rax
    r8 = v21741;

    // 0x14164c810: mov rcx, r8
    rcx = v21752;

    // 0x14164c817: mov r10, r8
    r10 = v21752;

    // 0x14164c82b: mov rbx, r13
    rbx = v21694;

    // 0x14164c82e: xor rbx, r11
    rbx = v21781;

    // 0x14164c835: mov rcx, rbx
    rcx = v21792;

    // 0x14164c83c: mov r14, rbx
    r14 = v21792;

    // 0x14164c850: xor r13, r15
    r13 = v21821;

    // 0x14164c857: mov rcx, r13
    rcx = v21830;

    // 0x14164c85e: mov r12, r13
    r12 = v21830;

    // 0x14164c878: mov rdi, qword ptr [rbp - 0x10]
    rdi = v21555;

    // 0x14164c8c5: or rcx, rax
    rcx = v21936;

    // 0x14164c8e1: or rax, rcx
    rax = v21970;

    // 0x14164c8e7: mov r13, qword ptr [rbp - 0x98]
    r13 = v7580;

    // 0x14164c900: mov rdi, r13
    rdi = v22024;

    // 0x14164c903: xor rdi, rax
    rdi = v22031;

    // 0x14164c90a: mov rcx, rdi
    rcx = v22042;

    // 0x14164c911: mov r9, rdi
    r9 = v22042;

    // 0x14164c925: mov r10, r13
    r10 = v22024;

    // 0x14164c928: xor r10, rax
    r10 = v22071;

    // 0x14164c92f: mov rcx, r10
    rcx = v22082;

    // 0x14164c936: mov r8, r10
    r8 = v22082;

    // 0x14164c94a: mov rbx, r13
    rbx = v22024;

    // 0x14164c94d: xor rbx, r11
    rbx = v22111;

    // 0x14164c954: mov rcx, rbx
    rcx = v22122;

    // 0x14164c95b: mov r14, rbx
    r14 = v22122;

    // 0x14164c96f: xor r13, r15
    r13 = v22151;

    // 0x14164c976: mov rcx, r13
    rcx = v22160;

    // 0x14164c97d: mov r12, r13
    r12 = v22160;

    // 0x14164c997: mov rsi, qword ptr [rbp - 0x10]
    rsi = v21885;

    // 0x14164c9e4: or rcx, rax
    rcx = v22266;

    // 0x14164ca00: or rax, rcx
    rax = v22300;

    // 0x14164ca06: mov r13, rdx
    r13 = v22348;

    // 0x14164ca09: mov r15, qword ptr [rbp - 0xa8]
    r15 = v7170;

    // 0x14164ca22: mov rsi, r15
    rsi = v22356;

    // 0x14164ca25: xor rsi, rdx
    rsi = v22363;

    // 0x14164ca2c: mov rcx, rsi
    rcx = v22374;

    // 0x14164ca33: mov rdi, rsi
    rdi = v22374;

    // 0x14164ca47: mov r9, r15
    r9 = v22356;

    // 0x14164ca4a: xor r9, r8
    r9 = v22403;

    // 0x14164ca51: mov rcx, r9
    rcx = v22414;

    // 0x14164ca58: mov rax, r9
    rax = v22414;

    // 0x14164ca62: mov r10, r15
    r10 = v22356;

    // 0x14164ca6f: xor r10, r12
    r10 = v22445;

    // 0x14164ca76: mov rcx, r10
    rcx = v22454;

    // 0x14164ca7d: mov r11, r10
    r11 = v22454;

    // 0x14164ca91: xor r15, rbx
    r15 = v22483;

    // 0x14164ca98: mov rcx, r15
    rcx = v22492;

    // 0x14164ca9f: mov r14, r15
    r14 = v22492;

    // 0x14164cade: or rdx, rcx
    rdx = v22552;

    // 0x14164cb01: or rax, rdx
    rax = v22586;

    // 0x14164cb17: mov r12, qword ptr [rbp - 0x128]
    r12 = v13878;

    // 0x14164cb1e: mov rsi, r12
    rsi = v22664;

    // 0x14164cb28: mov rcx, rsi
    rcx = v22675;

    // 0x14164cb2f: mov rdi, rsi
    rdi = v22675;

    // 0x14164cb39: movabs r9, 0x1d58912d56496aa3
    r9 = 0x1d58912d56496aa3;

    // 0x14164cb43: mov r10, r12
    r10 = v22664;

    // 0x14164cb4d: mov rcx, r10
    rcx = v22715;

    // 0x14164cb54: mov rax, r10
    rax = v22715;

    // 0x14164cb5e: movabs r8, 0xa6cecbb75155ccb7
    r8 = 0xa6cecbb75155ccb7;

    // 0x14164cb68: mov r11, r12
    r11 = v22664;

    // 0x14164cb6e: imul r11, r8
    r11 = 0xa1d4168c2da56999;

    // 0x14164cb72: mov rcx, r11
    rcx = v22755;

    // 0x14164cb79: mov rbx, r11
    rbx = v22755;

    // 0x14164cb83: movabs r14, 0x3b68d4cb254eec8d
    r14 = 0x3b68d4cb254eec8d;

    // 0x14164cb90: imul r12, r14
    r12 = 0x3fd0d91a45816391;

    // 0x14164cb94: mov rcx, r12
    rcx = v22793;

    // 0x14164cb9b: mov r15, r12
    r15 = v22793;

    // 0x14164cbc0: xor rcx, rdi
    rcx = 0xccb2826daff06fd8;

    // 0x14164cbca: xor rbx, rax
    rbx = 0x6a644bf06b697305;

    // 0x14164cbda: or rdx, rcx
    rdx = 0xfdbfc3edbff76fde;

    // 0x14164cbe4: xor r15, rax
    r15 = 0xe5080bea449f228b;

    // 0x14164cbf7: sete r13b
    r13 = 0xffffff00;

    // 0x14164cbfb: mov rax, qword ptr [rbp - 0x78]
    rax = v10594;

    // 0x14164cc02: add al, byte ptr [rbp - 0x12]
    rax = 0xa0;

    // 0x14164cc05: movzx esi, al
    rsi = 0xa0;

    // 0x14164cc08: movabs rdi, 0xc8a4dd6524ab656b
    rdi = 0xc8a4dd6524ab656b;

    // 0x14164cc12: mov r10, rsi
    r10 = v22947;

    // 0x14164cc15: xor r10, rdi
    r10 = 0xc8a4dd6524ab65cb;

    // 0x140495cb8: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x140495cbd;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t336;
    *(uint8_t*)0x7fff001fee4e = t337;
    *(uint8_t*)0x7fff001fee4d = t338;
    *(uint8_t*)0x7fff001fee4c = t339;
    *(uint8_t*)0x7fff001fee4b = t340;
    *(uint8_t*)0x7fff001fee4a = t341;
    *(uint8_t*)0x7fff001fee49 = t342;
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
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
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
    *(uint8_t*)0x7fff001fee97 = t350;
    *(uint8_t*)0x7fff001fee96 = t351;
    *(uint8_t*)0x7fff001fee95 = t352;
    *(uint8_t*)0x7fff001fee94 = t353;
    *(uint8_t*)0x7fff001fee93 = t354;
    *(uint8_t*)0x7fff001fee92 = t355;
    *(uint8_t*)0x7fff001fee91 = t356;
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
    *(uint8_t*)0x7fff001feecf = t357;
    *(uint8_t*)0x7fff001feece = t358;
    *(uint8_t*)0x7fff001feecd = t359;
    *(uint8_t*)0x7fff001feecc = t360;
    *(uint8_t*)0x7fff001feecb = t361;
    *(uint8_t*)0x7fff001feeca = t362;
    *(uint8_t*)0x7fff001feec9 = t363;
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
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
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
    *(uint8_t*)0x7fff001fef2f = t371;
    *(uint8_t*)0x7fff001fef2e = t372;
    *(uint8_t*)0x7fff001fef2d = t373;
    *(uint8_t*)0x7fff001fef2c = t374;
    *(uint8_t*)0x7fff001fef2b = t375;
    *(uint8_t*)0x7fff001fef2a = t376;
    *(uint8_t*)0x7fff001fef29 = t377;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t378;
    *(uint8_t*)0x7fff001fef3e = t379;
    *(uint8_t*)0x7fff001fef3d = t380;
    *(uint8_t*)0x7fff001fef3c = t381;
    *(uint8_t*)0x7fff001fef3b = t382;
    *(uint8_t*)0x7fff001fef3a = t383;
    *(uint8_t*)0x7fff001fef39 = t384;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t385;
    *(uint8_t*)0x7fff001fef46 = t386;
    *(uint8_t*)0x7fff001fef45 = t387;
    *(uint8_t*)0x7fff001fef44 = t388;
    *(uint8_t*)0x7fff001fef43 = t389;
    *(uint8_t*)0x7fff001fef42 = t390;
    *(uint8_t*)0x7fff001fef41 = t391;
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
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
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
    *(uint8_t*)0x7fff001fef97 = t399;
    *(uint8_t*)0x7fff001fef96 = t400;
    *(uint8_t*)0x7fff001fef95 = t401;
    *(uint8_t*)0x7fff001fef94 = t402;
    *(uint8_t*)0x7fff001fef93 = t403;
    *(uint8_t*)0x7fff001fef92 = t404;
    *(uint8_t*)0x7fff001fef91 = t405;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t406;
    *(uint8_t*)0x7fff001fef9e = t407;
    *(uint8_t*)0x7fff001fef9d = t408;
    *(uint8_t*)0x7fff001fef9c = t409;
    *(uint8_t*)0x7fff001fef9b = t410;
    *(uint8_t*)0x7fff001fef9a = t411;
    *(uint8_t*)0x7fff001fef99 = t412;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t413;
    *(uint8_t*)0x7fff001fefb6 = t414;
    *(uint8_t*)0x7fff001fefb5 = t415;
    *(uint8_t*)0x7fff001fefb4 = t416;
    *(uint8_t*)0x7fff001fefb3 = t417;
    *(uint8_t*)0x7fff001fefb2 = t418;
    *(uint8_t*)0x7fff001fefb1 = t419;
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

    // 0x140495cc7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142332205: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142332216: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429930b7: push rbp
    *(uint8_t*)0x7fff001fee37 = t392;
    *(uint8_t*)0x7fff001fee36 = t393;
    *(uint8_t*)0x7fff001fee35 = t394;
    *(uint8_t*)0x7fff001fee34 = t395;
    *(uint8_t*)0x7fff001fee33 = t396;
    *(uint8_t*)0x7fff001fee32 = t397;
    *(uint8_t*)0x7fff001fee31 = t398;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429930cf: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v2794;

    // 0x1429930db: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v2807;

    // 0x1429930f6: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xe760b60e92c4c670;

    // 0x142993100: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2839;

    // 0x142993135: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v2895;

    // 0x142993146: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2863;

    // 0x14299315d: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2940;

    // 0x142993170: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9372f19261ac1b;

    // 0x142993176: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2976;

    // 0x1429931db: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t420;
    *(uint8_t*)0x7fff001fee16 = t421;
    *(uint8_t*)0x7fff001fee15 = t422;
    *(uint8_t*)0x7fff001fee14 = t423;
    *(uint8_t*)0x7fff001fee13 = t424;
    *(uint8_t*)0x7fff001fee12 = t425;
    *(uint8_t*)0x7fff001fee11 = t426;
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x142993243: cmp r11, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x142993249: sete byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t428;
    *(uint8_t*)0x7fff001fee2d = t428;

    // 0x14299325a: cmp r9, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x142993261: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t430;
    *(uint8_t*)0x7fff001fee2e = t430;

    // 0x142993271: cmp rdi, rcx
    *(bytes<0>*)<sym> = t431;

    // 0x142993277: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t432;
    *(uint8_t*)0x7fff001fee2f = t432;

    // 0x1429932ab: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x1429932f2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x916be68eae588939;

    // 0x142993305: mov qword ptr [rbp - 0x70], rsi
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
    *(uint32_t*)0x7fff001feddc = 0x1;

    // 0x1429933b2: mov qword ptr [rbp - 0xd8], r14
    *(uint64_t*)0x7fff001fed58 = v3668;

    // 0x1429933f4: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t433;
    *(uint8_t*)0x7fff001fed6e = t434;
    *(uint8_t*)0x7fff001fed6d = t435;
    *(uint8_t*)0x7fff001fed6c = t436;
    *(uint8_t*)0x7fff001fed6b = t437;
    *(uint8_t*)0x7fff001fed6a = t438;
    *(uint8_t*)0x7fff001fed69 = t439;
    *(uint64_t*)0x7fff001fed68 = v3739;

    // 0x142993408: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t440;
    *(uint8_t*)0x7fff001fed56 = t441;
    *(uint8_t*)0x7fff001fed55 = t442;
    *(uint8_t*)0x7fff001fed54 = t443;
    *(uint8_t*)0x7fff001fed53 = t444;
    *(uint8_t*)0x7fff001fed52 = t445;
    *(uint8_t*)0x7fff001fed51 = t446;
    *(uint64_t*)0x7fff001fed50 = v3760;

    // 0x142993508: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v4040;

    // 0x14299354d: cmp r15, rax
    *(bytes<0>*)<sym> = t447;

    // 0x14299355a: and r13d, ebx
    *(bytes<0>*)<sym> = t448;

    // 0x14299356d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x561f7766301f1c00;

    // 0x14299362e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4372;

    // 0x142993659: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t449;
    *(uint8_t*)0x7fff001fed86 = t450;
    *(uint8_t*)0x7fff001fed85 = t451;
    *(uint8_t*)0x7fff001fed84 = t452;
    *(uint8_t*)0x7fff001fed83 = t453;
    *(uint8_t*)0x7fff001fed82 = t454;
    *(uint8_t*)0x7fff001fed81 = t455;
    *(uint64_t*)0x7fff001fed80 = v4180;

    // 0x142993694: cmp r15, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x1429936bf: movzx ecx, r10b
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x1429936c6: and r9d, ecx
    *(bytes<0>*)<sym> = t459;

    // 0x1429936c9: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t460;
    *(uint8_t*)0x7fff001fee1e = t461;
    *(uint8_t*)0x7fff001fee1d = t462;
    *(uint8_t*)0x7fff001fee1c = t463;
    *(uint8_t*)0x7fff001fee1b = t464;
    *(uint8_t*)0x7fff001fee1a = t465;
    *(uint8_t*)0x7fff001fee19 = t466;
    *(uint64_t*)0x7fff001fee18 = v4559;

    // 0x1429936d7: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v4588;

    // 0x142993706: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9372f19261ac1c;

    // 0x14299375f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4753;

    // 0x14299376a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t474;
    *(uint8_t*)0x7fff001fed7e = t475;
    *(uint8_t*)0x7fff001fed7d = t476;
    *(uint8_t*)0x7fff001fed7c = t477;
    *(uint8_t*)0x7fff001fed7b = t478;
    *(uint8_t*)0x7fff001fed7a = t479;
    *(uint8_t*)0x7fff001fed79 = t480;
    *(uint64_t*)0x7fff001fed78 = v4770;

    // 0x142993774: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t481;
    *(uint8_t*)0x7fff001fed9e = t482;
    *(uint8_t*)0x7fff001fed9d = t483;
    *(uint8_t*)0x7fff001fed9c = t484;
    *(uint8_t*)0x7fff001fed9b = t485;
    *(uint8_t*)0x7fff001fed9a = t486;
    *(uint8_t*)0x7fff001fed99 = t487;
    *(uint64_t*)0x7fff001fed98 = v4149;

    // 0x14299379a: movzx ecx, cl
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x14299379d: and ecx, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x1429937a0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t491;
    *(uint8_t*)0x7fff001fee16 = t492;
    *(uint8_t*)0x7fff001fee15 = t493;
    *(uint8_t*)0x7fff001fee14 = t494;
    *(uint8_t*)0x7fff001fee13 = t495;
    *(uint8_t*)0x7fff001fee12 = t496;
    *(uint8_t*)0x7fff001fee11 = t497;
    *(uint64_t*)0x7fff001fee10 = v4851;

    // 0x142993805: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4978;

    // 0x14299381d: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v5022;

    // 0x14299383b: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v5059;

    // 0x142993845: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t498;
    *(uint8_t*)0x7fff001fedfe = t499;
    *(uint8_t*)0x7fff001fedfd = t500;
    *(uint8_t*)0x7fff001fedfc = t501;
    *(uint8_t*)0x7fff001fedfb = t502;
    *(uint8_t*)0x7fff001fedfa = t503;
    *(uint8_t*)0x7fff001fedf9 = t504;
    *(uint64_t*)0x7fff001fedf8 = v5072;

    // 0x142993859: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v4920;

    // 0x14299386d: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t505;
    *(uint8_t*)0x7fff001fee26 = t506;
    *(uint8_t*)0x7fff001fee25 = t507;
    *(uint8_t*)0x7fff001fee24 = t508;
    *(uint8_t*)0x7fff001fee23 = t509;
    *(uint8_t*)0x7fff001fee22 = t510;
    *(uint8_t*)0x7fff001fee21 = t511;
    *(uint64_t*)0x7fff001fee20 = v5142;

    // 0x142993900: and esi, 0x5c79be3
    *(bytes<0>*)<sym> = t512;

    // 0x142993906: cmp r15, r8
    *(bytes<0>*)<sym> = t513;

    // 0x142993909: adc ebx, 0
    *(bytes<0>*)<sym> = t514;

    // 0x14299390f: cmp r15, r11
    *(bytes<0>*)<sym> = t515;

    // 0x142993912: sbb ebx, esi
    *(bytes<0>*)<sym> = t516;

    // 0x142993930: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5344;

    // 0x14299393b: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v5357;

    // 0x142993957: mov qword ptr [r15 + rsi], r8
    *(uint64_t*)0x7fff001fed30 = v5374;

    // 0x14299396c: add ebx, 0x6e3cdf1
    *(bytes<0>*)<sym> = t517;

    // 0x14299398b: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t518;
    *(uint8_t*)0x7fff001fee46 = t519;
    *(uint8_t*)0x7fff001fee45 = t520;
    *(uint8_t*)0x7fff001fee44 = t521;
    *(uint8_t*)0x7fff001fee43 = t522;
    *(uint8_t*)0x7fff001fee42 = t523;
    *(uint8_t*)0x7fff001fee41 = t524;
    *(uint64_t*)0x7fff001fee40 = v5445;

    // 0x14299398e: mov qword ptr [r10 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v5437;

    // 0x14299399c: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t532;
    *(uint8_t*)0x7fff001fee76 = t533;
    *(uint8_t*)0x7fff001fee75 = t534;
    *(uint8_t*)0x7fff001fee74 = t535;
    *(uint8_t*)0x7fff001fee73 = t536;
    *(uint8_t*)0x7fff001fee72 = t537;
    *(uint8_t*)0x7fff001fee71 = t538;
    *(uint64_t*)0x7fff001fee70 = v5483;

    // 0x1429939a3: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v5255;

    // 0x1429939ca: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t539;
    *(uint8_t*)0x7fff001feeee = t540;
    *(uint8_t*)0x7fff001feeed = t541;
    *(uint8_t*)0x7fff001feeec = t542;
    *(uint8_t*)0x7fff001feeeb = t543;
    *(uint8_t*)0x7fff001feeea = t544;
    *(uint8_t*)0x7fff001feee9 = t545;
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
    *(bytes<0>*)<sym> = t546;

    // 0x142993ac9: movzx esi, al
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x142993acc: and esi, r11d
    *(bytes<0>*)<sym> = t549;

    // 0x142993b72: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6012;

    // 0x142993b7a: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6020;

    // 0x142993bbc: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
    *(uint64_t*)0x7fff001fefb0 = v6097;

    // 0x142993bea: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v6126;

    // 0x142993bf2: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6139;

    // 0x142993ccc: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t557;
    *(uint8_t*)0x7fff001fefde = t558;
    *(uint8_t*)0x7fff001fefdd = t559;
    *(uint8_t*)0x7fff001fefdc = t560;
    *(uint8_t*)0x7fff001fefdb = t561;
    *(uint8_t*)0x7fff001fefda = t562;
    *(uint8_t*)0x7fff001fefd9 = t563;
    *(uint64_t*)0x7fff001fefd8 = v6369;

    // 0x142993d0f: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t564;
    *(uint8_t*)0x7fff001fefe6 = t565;
    *(uint8_t*)0x7fff001fefe5 = t566;
    *(uint8_t*)0x7fff001fefe4 = t567;
    *(uint8_t*)0x7fff001fefe3 = t568;
    *(uint8_t*)0x7fff001fefe2 = t569;
    *(uint8_t*)0x7fff001fefe1 = t570;
    *(uint64_t*)0x7fff001fefe0 = v6450;

    // 0x141649829: push rbp
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v6633;

    // 0x141649838: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t578;
    *(uint8_t*)0x7fff001fec5e = t579;
    *(uint8_t*)0x7fff001fec5d = t580;
    *(uint8_t*)0x7fff001fec5c = t581;
    *(uint8_t*)0x7fff001fec5b = t582;
    *(uint8_t*)0x7fff001fec5a = t583;
    *(uint8_t*)0x7fff001fec59 = t584;
    *(uint64_t*)0x7fff001fec58 = v6660;

    // 0x141649844: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t585;
    *(uint8_t*)0x7fff001fecfe = t586;
    *(uint8_t*)0x7fff001fecfd = t587;
    *(uint8_t*)0x7fff001fecfc = t588;
    *(uint8_t*)0x7fff001fecfb = t589;
    *(uint8_t*)0x7fff001fecfa = t590;
    *(uint8_t*)0x7fff001fecf9 = t591;
    *(uint64_t*)0x7fff001fecf8 = v6673;

    // 0x141649850: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t592;
    *(uint8_t*)0x7fff001fecde = t593;
    *(uint8_t*)0x7fff001fecdd = t594;
    *(uint8_t*)0x7fff001fecdc = t595;
    *(uint8_t*)0x7fff001fecdb = t596;
    *(uint8_t*)0x7fff001fecda = t597;
    *(uint8_t*)0x7fff001fecd9 = t598;
    *(uint64_t*)0x7fff001fecd8 = v6686;

    // 0x14164985f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t599;
    *(uint8_t*)0x7fff001fed0e = t600;
    *(uint8_t*)0x7fff001fed0d = t601;
    *(uint8_t*)0x7fff001fed0c = t602;
    *(uint8_t*)0x7fff001fed0b = t603;
    *(uint8_t*)0x7fff001fed0a = t604;
    *(uint8_t*)0x7fff001fed09 = t605;
    *(uint64_t*)0x7fff001fed08 = v6699;

    // 0x141649880: cmp r9, rax
    *(bytes<0>*)<sym> = t606;

    // 0x141649897: cmp r9, rax
    *(bytes<0>*)<sym> = t607;

    // 0x1416498ab: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t608;
    *(uint8_t*)0x7fff001fecce = t609;
    *(uint8_t*)0x7fff001feccd = t610;
    *(uint8_t*)0x7fff001feccc = t611;
    *(uint8_t*)0x7fff001feccb = t612;
    *(uint8_t*)0x7fff001fecca = t613;
    *(uint8_t*)0x7fff001fecc9 = t614;
    *(uint64_t*)0x7fff001fecc8 = v6712;

    // 0x1416498da: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint8_t*)0x7fff001fec63 = 0x40;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x3d;
    *(uint64_t*)0x7fff001fec60 = v6801;

    // 0x1416498ed: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t615;
    *(uint8_t*)0x7fff001fece6 = t616;
    *(uint8_t*)0x7fff001fece5 = t617;
    *(uint8_t*)0x7fff001fece4 = t618;
    *(uint8_t*)0x7fff001fece3 = t619;
    *(uint8_t*)0x7fff001fece2 = t620;
    *(uint8_t*)0x7fff001fece1 = t621;
    *(uint64_t*)0x7fff001fece0 = v6818;

    // 0x1416498fc: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6831;

    // 0x141649908: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t622;
    *(uint8_t*)0x7fff001fed16 = t623;
    *(uint8_t*)0x7fff001fed15 = t624;
    *(uint8_t*)0x7fff001fed14 = t625;
    *(uint8_t*)0x7fff001fed13 = t626;
    *(uint8_t*)0x7fff001fed12 = t627;
    *(uint8_t*)0x7fff001fed11 = t628;
    *(uint64_t*)0x7fff001fed10 = v6844;

    // 0x141649917: mov qword ptr [rbp - 0x2a0], rdx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v6857;

    // 0x141649926: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v6870;

    // 0x141649935: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = t629;
    *(uint8_t*)0x7fff001feb8e = t630;
    *(uint8_t*)0x7fff001feb8d = t631;
    *(uint8_t*)0x7fff001feb8c = t632;
    *(uint8_t*)0x7fff001feb8b = t633;
    *(uint8_t*)0x7fff001feb8a = t634;
    *(uint8_t*)0x7fff001feb89 = t635;
    *(uint64_t*)0x7fff001feb88 = v6883;

    // 0x141649944: mov qword ptr [rbp - 0x2b8], rdx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v6896;

    // 0x141649953: mov qword ptr [rbp - 0x2b0], rdx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v6909;

    // 0x1416499a6: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1416499b0: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6747;

    // 0x1416499ed: mov qword ptr [rbp - 0x270], rcx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint64_t*)0x7fff001febc0 = v7053;

    // 0x141649a01: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7077;

    // 0x141649a12: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x141649a1e: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v7127;

    // 0x141649a38: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7170;

    // 0x141649a52: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7213;

    // 0x141649a67: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7247;

    // 0x141649ab5: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t636;
    *(uint8_t*)0x7fff001fecc6 = t637;
    *(uint8_t*)0x7fff001fecc5 = t638;
    *(uint8_t*)0x7fff001fecc4 = t639;
    *(uint8_t*)0x7fff001fecc3 = t640;
    *(uint8_t*)0x7fff001fecc2 = t641;
    *(uint8_t*)0x7fff001fecc1 = t642;
    *(uint64_t*)0x7fff001fecc0 = v6714;

    // 0x141649abf: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t643;
    *(uint8_t*)0x7fff001fed06 = t644;
    *(uint8_t*)0x7fff001fed05 = t645;
    *(uint8_t*)0x7fff001fed04 = t646;
    *(uint8_t*)0x7fff001fed03 = t647;
    *(uint8_t*)0x7fff001fed02 = t648;
    *(uint8_t*)0x7fff001fed01 = t649;
    *(uint64_t*)0x7fff001fed00 = v7353;

    // 0x141649b08: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t650;
    *(uint8_t*)0x7fff001fed36 = t651;
    *(uint8_t*)0x7fff001fed35 = t652;
    *(uint8_t*)0x7fff001fed34 = t653;
    *(uint8_t*)0x7fff001fed33 = t654;
    *(uint8_t*)0x7fff001fed32 = t655;
    *(uint8_t*)0x7fff001fed31 = t656;
    *(uint64_t*)0x7fff001fed30 = v7433;

    // 0x141649b53: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t657;
    *(uint8_t*)0x7fff001fecee = t658;
    *(uint8_t*)0x7fff001feced = t659;
    *(uint8_t*)0x7fff001fecec = t660;
    *(uint8_t*)0x7fff001feceb = t661;
    *(uint8_t*)0x7fff001fecea = t662;
    *(uint8_t*)0x7fff001fece9 = t663;
    *(uint64_t*)0x7fff001fece8 = v7520;

    // 0x141649b61: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7540;

    // 0x141649b6f: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7560;

    // 0x141649b80: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7582;

    // 0x141649b8f: mov qword ptr [rbp - 0x278], r15
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v7602;

    // 0x141649ba3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141649baa: mov byte ptr [rbp - 0x23], r11b
    *(uint8_t*)0x7fff001fee0d = 0x0;

    // 0x141649bbb: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v7393;

    // 0x141649be4: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v7459;

    // 0x141649bf5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141649bfc: mov byte ptr [rbp - 0x24], r15b
    *(uint8_t*)0x7fff001fee0c = 0x0;

    // 0x141649c3e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141649c44: mov byte ptr [rbp - 0x22], dl
    *(uint8_t*)0x7fff001fee0e = 0x0;

    // 0x141649c47: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7580;

    // 0x141649c55: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7833;

    // 0x141649c77: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7880;

    // 0x141649cb9: mov qword ptr [rbp - 0x268], rsi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v7957;

    // 0x141649ce1: mov byte ptr [rbp - 0x21], bl
    *(uint8_t*)0x7fff001fee0f = 0x1b;

    // 0x141649ce4: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141649ce9: cmp al, 1
    *(bytes<0>*)<sym> = 0x1a;

    // 0x141649cf3: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8079;

    // 0x141649d13: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v7049;

    // 0x141649d23: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8138;

    // 0x141649d55: mov byte ptr [rbp - 0x11], bl
    *(uint8_t*)0x7fff001fee1f = 0x9;

    // 0x141649d58: cmp bl, al
    *(bytes<0>*)<sym> = 0x9;

    // 0x141649d5d: cmp cl, 1
    *(bytes<0>*)<sym> = 0x8;

    // 0x141649d69: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8273;

    // 0x141649d9c: mov qword ptr [rbp - 0x260], rsi
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v8337;

    // 0x141649dcf: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x141649ddd: mov byte ptr [rbp - 0x1e], dl
    *(uint8_t*)0x7fff001fee12 = 0x1c;

    // 0x141649de0: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141649de8: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8472;

    // 0x141649e2a: mov qword ptr [rbp - 0x248], rdx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v8542;

    // 0x141649e5d: mov byte ptr [rbp - 0x16], dl
    *(uint8_t*)0x7fff001fee1a = 0xa;

    // 0x141649e60: cmp dl, cl
    *(bytes<0>*)<sym> = 0xa;

    // 0x141649e68: cmp al, 1
    *(bytes<0>*)<sym> = 0x9;

    // 0x141649e76: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8675;

    // 0x141649efc: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x96fae53957ea1a4e;

    // 0x141649f0f: mov qword ptr [rbp - 0x200], r11
    *(uint8_t*)0x7fff001fec37 = 0xaa;
    *(uint8_t*)0x7fff001fec36 = 0xdc;
    *(uint8_t*)0x7fff001fec35 = 0x29;
    *(uint8_t*)0x7fff001fec34 = 0x9b;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v8715;

    // 0x141649f3e: mov qword ptr [rbp - 0x208], r9
    *(uint8_t*)0x7fff001fec2f = 0xc3;
    *(uint8_t*)0x7fff001fec2e = 0xde;
    *(uint8_t*)0x7fff001fec2d = 0xcc;
    *(uint8_t*)0x7fff001fec2c = 0xa1;
    *(uint8_t*)0x7fff001fec2b = 0xba;
    *(uint8_t*)0x7fff001fec2a = 0x43;
    *(uint8_t*)0x7fff001fec29 = 0x77;
    *(uint64_t*)0x7fff001fec28 = v8822;

    // 0x141649f52: cmp r8, rax
    *(bytes<0>*)<sym> = 0x130f45d771b12f53;

    // 0x141649f91: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe473ee6c9f3472af;

    // 0x141649f99: mov byte ptr [rbp - 0x1f], cl
    *(uint8_t*)0x7fff001fee11 = 0x1;

    // 0x141649fad: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v9035;

    // 0x141649fd9: mov qword ptr [rbp - 0x238], rdx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x56;
    *(uint8_t*)0x7fff001febfa = 0x73;
    *(uint8_t*)0x7fff001febf9 = 0x7b;
    *(uint64_t*)0x7fff001febf8 = v9095;

    // 0x141649fed: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v7938;

    // 0x14164a002: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v8410;

    // 0x14164a00a: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v9175;

    // 0x14164a015: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14164a026: cmp sil, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164a02d: mov qword ptr [rbp - 0x230], r9
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x2;
    *(uint8_t*)0x7fff001fec02 = 0xb3;
    *(uint8_t*)0x7fff001fec01 = 0x9b;
    *(uint64_t*)0x7fff001fec00 = v9243;

    // 0x14164a066: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3a;
    *(uint64_t*)0x7fff001fed28 = v9327;

    // 0x14164a07d: mov dword ptr [rbp - 0x1a4], edx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1a;
    *(uint32_t*)0x7fff001fec8c = 0x1a;

    // 0x14164a083: cmp dl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164a088: cmp sil, 1
    *(bytes<0>*)<sym> = 0x19;

    // 0x14164a094: mov dword ptr [rbp - 0x1a0], eax
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x61;
    *(uint32_t*)0x7fff001fec90 = 0x61;

    // 0x14164a09f: mov dword ptr [rbp - 0x18c], edx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0xc;
    *(uint8_t*)0x7fff001feca5 = 0x20;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0xc2000;

    // 0x14164a0a8: mov qword ptr [rbp - 0x280], rax
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v9444;

    // 0x14164a0e4: mov dword ptr [rbp - 0x80], esi
    *(uint32_t*)0x7fff001fedb0 = 0x1f04d42;

    // 0x14164a0f6: mov dword ptr [rbp - 0x50], ebx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14164a103: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14164a10f: mov dword ptr [rbp - 0x188], edx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x18;
    *(uint32_t*)0x7fff001feca8 = 0x18;

    // 0x14164a115: cmp dl, al
    *(bytes<0>*)<sym> = 0x18;

    // 0x14164a11f: mov dword ptr [rbp - 0x184], eax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x4;
    *(uint32_t*)0x7fff001fecac = 0x4;

    // 0x14164a14d: mov dword ptr [rbp - 0x194], edx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x85;
    *(uint32_t*)0x7fff001fec9c = 0x85;

    // 0x14164a17a: mov byte ptr [rbp - 0x15], dl
    *(uint8_t*)0x7fff001fee1b = 0x5;

    // 0x14164a17d: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x5;

    // 0x14164a184: cmp al, 1
    *(bytes<0>*)<sym> = 0x4;

    // 0x14164a191: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x64;

    // 0x14164a1be: mov qword ptr [rbp - 0x220], rdx
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v9880;

    // 0x14164a1ee: mov qword ptr [rbp - 0x290], r12
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x7f;
    *(uint8_t*)0x7fff001feba4 = 0xff;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x1f;
    *(uint8_t*)0x7fff001feba1 = 0xee;
    *(uint64_t*)0x7fff001feba0 = v6028;

    // 0x14164a207: mov byte ptr [rbp - 0x14], r10b
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x14164a20b: cmp r10b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164a212: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14164a21f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10042;

    // 0x14164a244: mov qword ptr [rbp - 0x250], rdx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v10086;

    // 0x14164a266: cmp r9b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14164a275: mov byte ptr [rbp - 0x19], al
    *(uint8_t*)0x7fff001fee17 = 0x1e;

    // 0x14164a278: cmp al, r9b
    *(bytes<0>*)<sym> = 0x1e;

    // 0x14164a283: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v10192;

    // 0x14164a2ae: mov qword ptr [rbp - 0x258], rdx
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v10238;

    // 0x14164a2d0: cmp dil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14164a2de: mov byte ptr [rbp - 0x1a], al
    *(uint8_t*)0x7fff001fee16 = 0x0;

    // 0x14164a2e1: cmp al, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164a2ea: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10344;

    // 0x14164a308: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v9547;

    // 0x14164a311: mov qword ptr [rbp - 0x140], r15
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9574;

    // 0x14164a329: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v10430;

    // 0x14164a372: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14164a382: mov byte ptr [rbp - 0x12], sil
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x14164a386: cmp sil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164a38f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10594;

    // 0x14164a40c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x36be61f489c23179;

    // 0x14164a420: mov byte ptr [rbp - 0x1d], r9b
    *(uint8_t*)0x7fff001fee13 = 0x1;

    // 0x14164a44d: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x4;
    *(uint8_t*)0x7fff001fec56 = 0x32;
    *(uint8_t*)0x7fff001fec55 = 0x7;
    *(uint8_t*)0x7fff001fec54 = 0xe6;
    *(uint8_t*)0x7fff001fec53 = 0xcc;
    *(uint8_t*)0x7fff001fec52 = 0xb6;
    *(uint8_t*)0x7fff001fec51 = 0x27;
    *(uint64_t*)0x7fff001fec50 = v10717;

    // 0x14164a461: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x668538b02bc71d44;

    // 0x14164a475: mov byte ptr [rbp - 0x1c], r9b
    *(uint8_t*)0x7fff001fee14 = 0x1;

    // 0x14164a4a5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1666c0e4aea7b08d;

    // 0x14164a4ab: mov byte ptr [rbp - 0x1b], cl
    *(uint8_t*)0x7fff001fee15 = 0x1;

    // 0x14164a4bb: mov dword ptr [rbp - 0x198], r10d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x3e;
    *(uint8_t*)0x7fff001fec99 = 0x9;
    *(uint8_t*)0x7fff001fec98 = 0xa8;
    *(uint32_t*)0x7fff001fec98 = 0x3e09a8;

    // 0x14164a4c9: cmp r11b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14164a4d9: cmp cl, r11b
    *(bytes<0>*)<sym> = 0x8;

    // 0x14164a4df: mov dword ptr [rbp - 0x19c], ebx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x1;
    *(uint8_t*)0x7fff001fec95 = 0xf0;
    *(uint8_t*)0x7fff001fec94 = 0x4d;
    *(uint32_t*)0x7fff001fec94 = 0x1f04d;

    // 0x14164a50e: mov qword ptr [rbp - 0x228], r8
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0xad;
    *(uint64_t*)0x7fff001fec08 = v11085;

    // 0x14164a519: mov dword ptr [rbp - 0x1ac], esi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0xd;
    *(uint32_t*)0x7fff001fec84 = 0xd;

    // 0x14164a51f: cmp sil, cl
    *(bytes<0>*)<sym> = 0xd;

    // 0x14164a52b: mov qword ptr [rbp - 0x288], rax
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v11135;

    // 0x14164a532: cmp dl, 1
    *(bytes<0>*)<sym> = 0xc;

    // 0x14164a53e: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0xbd;
    *(uint32_t*)0x7fff001fec88 = 0xbd;

    // 0x14164a547: mov dword ptr [rbp - 0x190], ecx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x17;
    *(uint8_t*)0x7fff001feca1 = 0xa0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x17a000;

    // 0x14164a5b2: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14164a5c0: mov dword ptr [rbp - 0x180], r9d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x9;
    *(uint32_t*)0x7fff001fecb0 = 0x9;

    // 0x14164a5c7: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x9;

    // 0x14164a5d7: mov dword ptr [rbp - 0x17c], edx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x4;
    *(uint32_t*)0x7fff001fecb4 = 0x4;

    // 0x14164a626: mov dword ptr [rbp - 0x178], r9d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x2;
    *(uint32_t*)0x7fff001fecb8 = 0x2;

    // 0x14164a62d: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164a633: cmp sil, 1
    *(bytes<0>*)<sym> = 0x1;

    // 0x14164a647: mov dword ptr [rbp - 0x174], edx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0xca;
    *(uint32_t*)0x7fff001fecbc = 0xca;

    // 0x14164a65f: mov qword ptr [rbp - 0x240], r8
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v11611;

    // 0x14164a67b: mov byte ptr [rbp - 0x17], sil
    *(uint8_t*)0x7fff001fee19 = 0x17;

    // 0x14164a67f: cmp sil, dl
    *(bytes<0>*)<sym> = 0x17;

    // 0x14164a685: cmp al, 1
    *(bytes<0>*)<sym> = 0x16;

    // 0x14164a69d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v11724;

    // 0x14164a6e4: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v11835;

    // 0x14164a6eb: cmp dl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x14164a6f0: cmp al, 1
    *(bytes<0>*)<sym> = 0xc;

    // 0x14164a708: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11902;

    // 0x14164a734: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v11957;

    // 0x14164a778: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14164a786: mov byte ptr [rbp - 0x13], dl
    *(uint8_t*)0x7fff001fee1d = 0x13;

    // 0x14164a789: cmp dl, sil
    *(bytes<0>*)<sym> = 0x13;

    // 0x14164a7a1: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12120;

    // 0x14164a7b6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12157;

    // 0x14164a7dd: cmp cl, dl
    *(bytes<0>*)<sym> = 0x11;

    // 0x14164a7e3: cmp al, 1
    *(bytes<0>*)<sym> = 0x10;

    // 0x14164a7fd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12279;

    // 0x14164a870: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4cbb729713042ae4;

    // 0x14164a884: mov byte ptr [rbp - 0x50], r9b
    *(uint8_t*)0x7fff001fede0 = 0x1;

    // 0x14164a8aa: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v12415;

    // 0x14164a8b8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf47b43bd47a287e5;

    // 0x14164a906: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x6f0320d399b83d8f;

    // 0x14164a91d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14164a9ab: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v12773;

    // 0x14164a9f0: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t664;
    *(uint8_t*)0x7fff001fecee = t665;
    *(uint8_t*)0x7fff001feced = t666;
    *(uint8_t*)0x7fff001fecec = t667;
    *(uint8_t*)0x7fff001feceb = t668;
    *(uint8_t*)0x7fff001fecea = t669;
    *(uint8_t*)0x7fff001fece9 = t670;
    *(uint64_t*)0x7fff001fece8 = v12841;

    // 0x14164aa43: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t671;
    *(uint8_t*)0x7fff001fed06 = t672;
    *(uint8_t*)0x7fff001fed05 = t673;
    *(uint8_t*)0x7fff001fed04 = t674;
    *(uint8_t*)0x7fff001fed03 = t675;
    *(uint8_t*)0x7fff001fed02 = t676;
    *(uint8_t*)0x7fff001fed01 = t677;
    *(uint64_t*)0x7fff001fed00 = v12920;

    // 0x14164aa7c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12974;

    // 0x14164aaca: mov dword ptr [rbp - 0x100], edx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x14164ab0d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x36cbcd5b75193a22;

    // 0x14164abc7: mov ecx, eax
    *(bytes<0>*)<sym> = t678;

    // 0x14164abc9: xor ecx, 0xb5
    *(bytes<0>*)<sym> = t679;

    // 0x14164abcf: add ecx, 0x296a29c9
    *(bytes<0>*)<sym> = t680;

    // 0x14164abfd: mov ecx, eax
    *(bytes<0>*)<sym> = t678;

    // 0x14164ac15: movzx edi, dl
    *(bytes<0>*)<sym> = t681;
    *(bytes<0>*)<sym> = t682;

    // 0x14164ac1a: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t683;
    *(uint8_t*)0x7fff001fedf6 = t684;
    *(uint8_t*)0x7fff001fedf5 = t685;
    *(uint8_t*)0x7fff001fedf4 = t686;
    *(uint8_t*)0x7fff001fedf3 = t687;
    *(uint8_t*)0x7fff001fedf2 = t688;
    *(uint8_t*)0x7fff001fedf1 = t689;
    *(uint64_t*)0x7fff001fedf0 = v13442;

    // 0x14164ac20: movzx r8d, dl
    *(bytes<0>*)<sym> = t690;
    *(bytes<0>*)<sym> = t691;

    // 0x14164ac5e: and eax, esi
    *(bytes<0>*)<sym> = t692;

    // 0x14164ac60: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t693;
    *(uint8_t*)0x7fff001fed6e = t694;
    *(uint8_t*)0x7fff001fed6d = t695;
    *(uint8_t*)0x7fff001fed6c = t696;
    *(uint8_t*)0x7fff001fed6b = t697;
    *(uint8_t*)0x7fff001fed6a = t698;
    *(uint8_t*)0x7fff001fed69 = t699;
    *(uint64_t*)0x7fff001fed68 = v13528;

    // 0x14164ac96: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t700;
    *(uint8_t*)0x7fff001fedee = t701;
    *(uint8_t*)0x7fff001feded = t702;
    *(uint8_t*)0x7fff001fedec = t703;
    *(uint8_t*)0x7fff001fedeb = t704;
    *(uint8_t*)0x7fff001fedea = t705;
    *(uint8_t*)0x7fff001fede9 = t706;
    *(uint64_t*)0x7fff001fede8 = v13590;

    // 0x14164acdb: and r8d, 1
    *(bytes<0>*)<sym> = t707;

    // 0x14164acdf: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t708;
    *(uint8_t*)0x7fff001fedfe = t709;
    *(uint8_t*)0x7fff001fedfd = t710;
    *(uint8_t*)0x7fff001fedfc = t711;
    *(uint8_t*)0x7fff001fedfb = t712;
    *(uint8_t*)0x7fff001fedfa = t713;
    *(uint8_t*)0x7fff001fedf9 = t714;
    *(uint64_t*)0x7fff001fedf8 = v13669;

    // 0x14164acea: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t715;
    *(uint8_t*)0x7fff001fecfe = t716;
    *(uint8_t*)0x7fff001fecfd = t717;
    *(uint8_t*)0x7fff001fecfc = t718;
    *(uint8_t*)0x7fff001fecfb = t719;
    *(uint8_t*)0x7fff001fecfa = t720;
    *(uint8_t*)0x7fff001fecf9 = t721;
    *(uint64_t*)0x7fff001fecf8 = v13691;

    // 0x14164ad09: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t722;
    *(uint8_t*)0x7fff001fecde = t723;
    *(uint8_t*)0x7fff001fecdd = t724;
    *(uint8_t*)0x7fff001fecdc = t725;
    *(uint8_t*)0x7fff001fecdb = t726;
    *(uint8_t*)0x7fff001fecda = t727;
    *(uint8_t*)0x7fff001fecd9 = t728;
    *(uint64_t*)0x7fff001fecd8 = v13726;

    // 0x14164ad53: and r8d, 0x4dff7b
    *(bytes<0>*)<sym> = t729;

    // 0x14164ad5a: cmp rdi, rsi
    *(bytes<0>*)<sym> = t730;

    // 0x14164ad5d: adc edx, 0
    *(bytes<0>*)<sym> = t731;

    // 0x14164ad63: cmp rdi, rax
    *(bytes<0>*)<sym> = t732;

    // 0x14164ad66: sbb edx, r8d
    *(bytes<0>*)<sym> = t733;

    // 0x14164ad82: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v13878;

    // 0x14164ae33: add edx, 0x226ffbd
    *(bytes<0>*)<sym> = t734;

    // 0x14164ae52: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t735;
    *(uint8_t*)0x7fff001fece6 = t736;
    *(uint8_t*)0x7fff001fece5 = t737;
    *(uint8_t*)0x7fff001fece4 = t738;
    *(uint8_t*)0x7fff001fece3 = t739;
    *(uint8_t*)0x7fff001fece2 = t740;
    *(uint8_t*)0x7fff001fece1 = t741;
    *(uint64_t*)0x7fff001fece0 = v14127;

    // 0x14164aed5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v14284;

    // 0x14164aff0: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v14621;

    // 0x14164b125: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14981;

    // 0x14164b486: mov byte ptr [rbp - 0x4c], al
    *(uint8_t*)0x7fff001fede4 = 0x0;

    // 0x14164b8b7: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x14164c11d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v19697;

    // 0x14164c426: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v20598;

    // 0x14164c64c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v21234;

    // 0x14164c763: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v21555;

    // 0x14164c882: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v21885;

    // 0x14164c9a1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v22215;

    // 0x14164cafb: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0xff;
    *(uint8_t*)0x7fff001fee02 = 0xff;
    *(uint8_t*)0x7fff001fee01 = 0xff;
    *(uint64_t*)0x7fff001fee00 = v22620;

    // 0x14164cb07: mov dword ptr [rbp - 0x88], ecx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x1;
```
