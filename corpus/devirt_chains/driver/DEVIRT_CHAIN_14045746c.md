# Devirtualized pseudocode — chain driver_14045746c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045746c` |
| seed | `0xa0cce3c4370a41f8` |
| insns_emulated | `4000` |
| expected_insns | `6565` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140a95a78` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3546 |
| raw mem_writes | 2951 |
| stmts after lifting | 6497 |
| constant-only writes before fold | 4535 |
| constant-only writes after fold  | 4535 |
| byte-stores coalesced | 306 |
| stmts killed by DCE | 3225 |
| CSE duplicate RHS avoided | 43 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5fd8be62db408766
   rdx = 0xfffffffffffffc01
   r12 = 0x6d9ee647eba886e9
   r13 = 0xe8b349544ca9cdad
   rsp = 0x7fff001fea40
   rip = 0x140a95a82
```

## CSE common sub-expressions

```
    t1 = (v4098 * v3549)
    t2 = zext<?>(v4104)
    t3 = zext<?>(v4107)
    t4 = zext<?>(v4117)
    t5 = zext<?>(v4120)
    t6 = zext<?>(v4128)
    t7 = zext<?>(v4131)
    t8 = concat(extract<63:16>(v4108), (extract<15:0>(v4107) + zext<?>(v4141)))
    t9 = zext<?>(v4155)
   t10 = zext<?>(v4163)
   t11 = zext<?>(v4171)
   t12 = zext<?>(v4190)
   t13 = zext<?>(v4193)
   t14 = concat(extract<63:8>(v4201), (extract<7:0>(v4193) ^ extract<7:0>(v4171)))
   t15 = concat(extract<63:8>(v4201), ((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)))
   t16 = zext<?>(v4217)
   t17 = (v4222 ^ v4220)
   t18 = (v4224 * v4220)
   t19 = (v4235 >> 0x3c)
   t20 = (v4261 >> 0x10)
   t21 = zext<?>(v4272)
   t22 = (v4265 >> (zext<64>(extract<7:0>(v4237)) & 0x3f))
   t23 = concat(extract<63:8>(v4201), (((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)) ^ extract<7:0>(v4171)))
   t24 = (v4291 ^ v4289)
   t25 = (v4293 * v4289)
   t26 = (v4304 >> 0x3c)
   t27 = (v4313 >> 0x10)
   t28 = zext<?>(v4324)
   t29 = (v4317 >> (zext<64>(extract<7:0>(v4306)) & 0x3f))
   t30 = (v4275 ^ v4231)
   t31 = (v4334 * v4220)
   t32 = (v4327 ^ v4300)
   t33 = (v4345 * v4289)
   t34 = (v4341 ^ v4352)
   t35 = (v4376 ^ v4363)
   t36 = (v4378 * v4363)
   t37 = (v4389 >> 0x3c)
   t38 = (v4398 >> 0x10)
   t39 = zext<?>(v4413)
   t40 = (v4406 >> (zext<64>(extract<7:0>(v4391)) & 0x3f))
   t41 = (v4423 ^ v4356)
   t42 = (v4416 ^ v4385)
   t43 = (v4432 * v4363)
   t44 = (v4439 ^ v4352)
   t45 = (v4450 ^ v4443)
   t46 = (v4452 | v4425)
   t47 = (v4218 ^ v4466)
   t48 = (v4468 * v4466)
   t49 = (v4479 >> 0x3c)
   t50 = (v4488 >> 0x10)
   t51 = zext<?>(v4499)
   t52 = (v4492 >> (zext<64>(extract<7:0>(v4481)) & 0x3f))
   t53 = (v4502 ^ v4475)
   t54 = (v4509 * v4466)
   t55 = (v4516 ^ v4352)
   t56 = (v4527 ^ v4520)
   t57 = (v4529 | v4459)
   t58 = concat(extract<63:8>(v4201), ~((((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)) ^ extract<7:0>(v4171))))
   t59 = concat(extract<63:8>(v4536), ((v4541 == 0) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v4536), (((v4541 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)) ^ extract<7:0>(v4171)))))
   t61 = concat(extract<63:8>(v4554), (extract<7:0>(v4193) ^ (((v4541 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)) ^ extract<7:0>(v4171))))))
   t62 = concat(extract<63:8>(v4554), ((extract<7:0>(v4193) ^ (((v4541 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)) ^ extract<7:0>(v4171))))) & extract<7:0>(v4193)))
   t63 = concat(extract<63:8>(v4554), (((extract<7:0>(v4193) ^ (((v4541 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)) ^ extract<7:0>(v4171))))) & extract<7:0>(v4193)) ^ (((v4541 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)) ^ extract<7:0>(v4171))))))
   t64 = zext<?>(v4588)
   t65 = (v4602 * v4589)
   t66 = (v4572 + v4604)
   t67 = (v4616 - v4086)
   t68 = (v4618 - v4941)
   t69 = (v6207 & v6194)
   t70 = (v6216 >> 0x26)
   t71 = zext<?>(v6242)
   t72 = (v6243 << 0x26)
   t73 = (v6264 | v6209)
   t74 = (v6278 - v6271)
   t75 = (v6271 - v6288)
   t76 = (v6280 * v6298)
   t77 = (v6300 + v6290)
   t78 = (v6403 * v6298)
   t79 = (v6415 + v6411)
   t80 = (v6417 + v6439)
   t81 = (v6704 + v6717)
   t82 = (v6719 & v6721)
   t83 = zext<?>(v6747)
   t84 = (v6748 << 0x26)
   t85 = (v6769 | v6723)
   t86 = (v6783 - v6776)
   t87 = (v6776 - v6793)
   t88 = (v6785 * v6298)
   t89 = (v6805 + v6795)
   t90 = zext<?>(v6819)
   t91 = zext<?>(v6824)
   t92 = concat(extract<63:8>(v6843), 0x0)
   t93 = zext<?>(v6862)
   t94 = concat(extract<63:8>(v6863), extract<7:0>((v6825 + v6845)))
   t95 = concat(extract<63:8>(v6879), (extract<7:0>(v6824) & 0x1f))
   t96 = concat(extract<63:8>(v6865), (extract<7:0>((v6825 + v6845)) & 0x1f))
   t97 = concat(extract<63:8>(v6910), (extract<7:0>(v6824) >> 0x5))
   t98 = concat(extract<63:8>(v6932), (extract<7:0>(v6824) >> 0x4))
   t99 = concat(extract<63:8>(v6932), 0x0)
  t100 = concat(extract<63:8>(v6910), ((extract<7:0>(v6824) >> 0x5) + zext<?>(v6950)))
  t101 = concat(extract<63:8>(v6863), (extract<7:0>((v6825 + v6845)) & 0x1f))
  t102 = concat(extract<63:8>(v6910), (((extract<7:0>(v6824) >> 0x5) + zext<?>(v6950)) << 0x5))
  t103 = concat(extract<63:8>(v6910), ((((extract<7:0>(v6824) >> 0x5) + zext<?>(v6950)) << 0x5) | (extract<7:0>((v6825 + v6845)) & 0x1f)))
  t104 = zext<?>(v7010)
  t105 = zext<?>(v7019)
  t106 = zext<?>(v7022)
  t107 = zext<?>(v7025)
  t108 = zext<?>(v7033)
  t109 = zext<?>(v7044)
  t110 = zext<?>(v7057)
  t111 = zext<?>(v7065)
  t112 = zext<?>(v7073)
  t113 = concat(extract<63:16>(v7074), (extract<15:0>(v7073) + zext<?>(v7083)))
  t114 = zext<?>(v7097)
  t115 = concat(extract<63:16>(v7074), ((extract<15:0>(v7073) + zext<?>(v7083)) - zext<?>(v7107)))
  t116 = zext<?>(v7121)
  t117 = zext<?>(v7129)
  t118 = (v7169 * v6803)
  t119 = (v7187 + v7195)
  t120 = zext<?>(v7226)
  t121 = zext<?>(v7234)
  t122 = zext<?>(v7237)
  t123 = zext<?>(v7245)
  t124 = concat(extract<63:16>(v7246), (extract<15:0>(v7245) + zext<?>(v7255)))
  t125 = zext<?>(v7269)
  t126 = zext<?>(v7277)
  t127 = (v8313 ^ v8309)
  t128 = (v8315 * v8309)
  t129 = (v8326 >> 0x3c)
  t130 = (v8335 >> 0x10)
  t131 = zext<?>(v8348)
  t132 = (v8341 >> (zext<64>(extract<7:0>(v8328)) & 0x3f))
  t133 = (v8351 ^ v8322)
  t134 = (v8358 * v8309)
  t135 = (v8371 ^ v8369)
  t136 = (v8373 * v8369)
  t137 = (v8384 >> 0x3c)
  t138 = (v8393 >> 0x10)
  t139 = zext<?>(v8404)
  t140 = (v8397 >> (zext<64>(extract<7:0>(v8386)) & 0x3f))
  t141 = (v8407 ^ v8380)
  t142 = (v8414 * v8369)
  t143 = (v8365 ^ v8421)
  t144 = (v8432 ^ v8425)
  t145 = (v8443 ^ v8441)
  t146 = (v8445 * v8441)
  t147 = (v8456 >> 0x3c)
  t148 = (v8465 >> 0x10)
  t149 = zext<?>(v8476)
  t150 = (v8469 >> (zext<64>(extract<7:0>(v8458)) & 0x3f))
  t151 = (v8479 ^ v8452)
  t152 = (v8486 * v8441)
  t153 = (v8493 ^ v8421)
  t154 = (v8504 ^ v8497)
  t155 = (v8506 | v8434)
  t156 = (v8522 ^ v8520)
  t157 = (v8524 * v8520)
  t158 = (v8535 >> 0x3c)
  t159 = (v8544 >> 0x10)
  t160 = zext<?>(v8557)
  t161 = (v8550 >> (zext<64>(extract<7:0>(v8537)) & 0x3f))
  t162 = (v8560 ^ v8546)
  t163 = (v8567 * v8520)
  t164 = (v8574 ^ v8421)
  t165 = (v8585 ^ v8578)
  t166 = (v8587 | v8513)
  t167 = concat(0x0, ((v8610 == 0) ? 0x1 : 0x0))
  t168 = concat(extract<63:8>(v9062), 0x0)
  t169 = (v9185 - v9183)
  t170 = (v9187 - v9176)
  t171 = (v9205 + v9203)
  t172 = (v9243 - v9237)
  t173 = (v9261 + v9259)
  t174 = (v9207 - v9237)
  t175 = (v9333 + v9237)
  t176 = (v9357 + v9349)
  t177 = (v9359 + v9329)
  t178 = (v9404 - v9406)
  t179 = (v9430 + v9406)
  t180 = zext<?>(v9459)
  t181 = zext<?>(v9468)
  t182 = (v9469 | v9460)
  t183 = (v9478 * v9471)
  t184 = (v9612 * v4100)
  t185 = zext<?>(v9643)
  t186 = concat(extract<63:8>(v9644), (extract<7:0>(v9639) | 0xb5))
  t187 = zext<?>(v9653)
  t188 = concat(extract<63:8>(v9654), (extract<7:0>((v9639 + v9631)) - (extract<7:0>(v9639) | 0xb5)))
  t189 = (v9480 - v9442)
  t190 = zext<?>(v9691)
  t191 = concat(extract<63:8>(v9692), (extract<7:0>(v9689) & 0x1f))
  t192 = concat(extract<63:8>(v9656), (extract<7:0>((v9639 + v9631)) & 0x1f))
  t193 = zext<?>(v9717)
  t194 = concat(extract<63:8>(v9725), (extract<7:0>(v9717) | 0x5))
  t195 = concat(extract<63:8>(v9718), ((extract<7:0>(v9717) + 0x5) + zext<?>(v9736)))
  t196 = concat(extract<63:8>(v9654), ((extract<7:0>((v9639 + v9631)) - (extract<7:0>(v9639) | 0xb5)) & 0x1f))
  t197 = concat(extract<63:8>(v9718), (((extract<7:0>(v9717) + 0x5) + zext<?>(v9736)) - ((extract<7:0>(v9717) | 0x5) + zext<?>(v9759))))
  t198 = concat(extract<63:8>(v9718), ((((extract<7:0>(v9717) + 0x5) + zext<?>(v9736)) - ((extract<7:0>(v9717) | 0x5) + zext<?>(v9759))) << 0x5))
  t199 = concat(extract<63:8>(v9718), (((((extract<7:0>(v9717) + 0x5) + zext<?>(v9736)) - ((extract<7:0>(v9717) | 0x5) + zext<?>(v9759))) << 0x5) | ((extract<7:0>((v9639 + v9631)) - (extract<7:0>(v9639) | 0xb5)) & 0x1f)))
  t200 = zext<?>(v11864)
  t201 = zext<?>(v11902)
  t202 = concat(extract<63:8>(v11903), extract<7:0>((v11865 + v11900)))
  t203 = concat(extract<63:8>(v11930), (extract<7:0>(v11864) >> 0x4))
  t204 = concat(extract<63:8>(v11930), 0x0)
  t205 = concat(extract<63:8>(v11946), (extract<7:0>(v11864) & 0x1f))
  t206 = concat(extract<63:8>(v11920), (extract<7:0>((v11865 + v11900)) & 0x1f))
  t207 = concat(extract<63:8>(v11865), (extract<7:0>(v11864) >> 0x5))
  t208 = concat(extract<63:8>(v11865), ((extract<7:0>(v11864) >> 0x5) + zext<?>(v11971)))
  t209 = concat(extract<63:8>(v11903), (extract<7:0>((v11865 + v11900)) & 0x1f))
  t210 = concat(extract<63:8>(v11865), (((extract<7:0>(v11864) >> 0x5) + zext<?>(v11971)) << 0x5))
  t211 = concat(extract<63:8>(v11865), ((((extract<7:0>(v11864) >> 0x5) + zext<?>(v11971)) << 0x5) | (extract<7:0>((v11865 + v11900)) & 0x1f)))
  t212 = zext<?>(v12024)
  t213 = zext<?>(v12033)
  t214 = (v12034 | v12025)
  t215 = (v12043 * v12036)
  t216 = (v12049 * v3484)
  t217 = (v12051 - v12055)
  t218 = (v12045 - v12067)
  t219 = (v12117 * v12119)
  t220 = (v12150 + v12158)
  t221 = (v12160 + v12162)
  t222 = (v12179 - v12166)
  t223 = (v12195 + v12187)
  t224 = (v12160 + v12243)
  t225 = (v12251 - v12166)
  t226 = (v12150 - v12166)
  t227 = (v12271 + v12243)
  t228 = (v12371 - v12267)
  t229 = (v12501 * v3523)
  t230 = (v12509 + v12503)
  t231 = (v12517 - v12141)
  t232 = (v12525 - v12166)
  t233 = (v12533 + v12166)
  t234 = (v12541 - v12267)
  t235 = (v12557 + v12267)
  t236 = (v12617 + v12609)
  t237 = (v12940 - v12933)
  t238 = (v12942 + v12950)
  t239 = (v12933 + v12954)
  t240 = (v12960 - v12967)
  t241 = (v12977 + v12969)
  t242 = (v12987 * v7278)
  t243 = (v12942 + v12997)
  t244 = (v13005 - v12954)
  t245 = (v13013 - v12954)
  t246 = (v12989 + v13029)
  t247 = (v13029 + v4100)
  t248 = (v13037 - v13061)
  t249 = (v13045 - v13061)
  t250 = (v13053 + v13061)
  t251 = (v13109 + v13101)
  t252 = zext<?>(v13800)
  t253 = (v19640 - v19642)
  t254 = (v19644 + v19633)
  t255 = (v19660 + v19652)
  t256 = (v19728 * v13853)
  t257 = (v19736 & v19734)
  t258 = (v19796 & v19734)
  t259 = (v19777 - v19818)
  t260 = (v19861 & v19859)
  t261 = (v19914 & v19859)
  t262 = (v19730 >> 0x26)
  t263 = concat(0x0, (((~(v19988) & ~(v19992)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v20100)
  t265 = zext<?>(v20117)
  t266 = zext<?>(v20134)
  t267 = zext<?>(v20143)
  t268 = (v20144 << 0x26)
  t269 = (v20152 | v19923)
  t270 = (v20168 ^ v20166)
  t271 = (v20170 * v20166)
  t272 = (v20181 >> 0x3c)
  t273 = (v20190 >> 0x12)
  t274 = zext<?>(v20203)
  t275 = (v20196 >> (zext<64>(extract<7:0>(v20183)) & 0x3f))
  t276 = (v20215 ^ v20213)
  t277 = (v20217 * v20213)
  t278 = (v20228 >> 0x3c)
  t279 = (v20237 >> 0x12)
  t280 = zext<?>(v20250)
  t281 = (v20243 >> (zext<64>(extract<7:0>(v20230)) & 0x3f))
  t282 = (v20206 ^ v20177)
  t283 = (v20260 * v20166)
  t284 = (v20253 ^ v20224)
  t285 = (v20271 * v20213)
  t286 = (v20278 ^ v20267)
  t287 = (v20289 ^ v20282)
  t288 = concat(0x0, ((v20303 == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v20318)
  t290 = (v20341 ^ v20328)
  t291 = (v20343 * v20328)
  t292 = (v20354 >> 0x3c)
  t293 = (v20363 >> 0x12)
  t294 = zext<?>(v20374)
  t295 = (v20367 >> (zext<64>(extract<7:0>(v20356)) & 0x3f))
  t296 = (v20377 ^ v20350)
  t297 = (v20384 * v20328)
  t298 = (v20391 ^ v20267)
  t299 = (v20413 ^ v20406)
  t300 = concat(0x0, ((v20427 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v20442)
  t302 = (v20447 ^ v20445)
  t303 = (v20449 * v20445)
  t304 = (v20460 >> 0x3c)
  t305 = (v20469 >> 0x12)
  t306 = zext<?>(v20482)
  t307 = (v20475 >> (zext<64>(extract<7:0>(v20462)) & 0x3f))
  t308 = (v20485 ^ v20456)
  t309 = (v20492 * v20445)
  t310 = (v20499 ^ v20267)
  t311 = (v20510 ^ v20503)
  t312 = concat(0x0, ((v20524 == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v20539)
  t314 = concat(extract<63:8>(v20590), (((v20303 == 1) ? 0x1 : 0x0) & ((v20524 == 1) ? 0x1 : 0x0)))
  t315 = zext<?>(v20599)
  t316 = concat(extract<63:8>(v20600), ((((v20303 == 1) ? 0x1 : 0x0) & ((v20524 == 1) ? 0x1 : 0x0)) & ((v20427 == 1) ? 0x1 : 0x0)))
  t317 = (v20659 & v20661)
  t318 = (0x10 + v20657)
  t319 = (v20681 & v20661)
  t320 = (v20690 >> 0x26)
  t321 = zext<?>(v20718)
  t322 = zext<?>(v20985)
  t323 = (v20719 << 0x26)
  t324 = (v20988 | v20683)
  t325 = (v21024 - v20995)
  t326 = zext<?>(v21045)
  t327 = (v22685 | v21046)
  t328 = (v20995 - v22714)
  t329 = (v22741 + v22733)
  t330 = (v22751 * v22692)
  t331 = (v22743 + v22753)
  t332 = concat(0xcead6dd2dd48aa, ((((v20303 == 1) ? 0x1 : 0x0) & ((v20524 == 1) ? 0x1 : 0x0)) & ((v20427 == 1) ? 0x1 : 0x0)))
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
  t417 = extract<63:56>(v3471)
  t418 = extract<55:48>(v3471)
  t419 = extract<47:40>(v3471)
  t420 = extract<39:32>(v3471)
  t421 = extract<31:24>(v3471)
  t422 = extract<23:16>(v3471)
  t423 = extract<15:8>(v3471)
  t424 = extract<63:56>(v3484)
  t425 = extract<55:48>(v3484)
  t426 = extract<47:40>(v3484)
  t427 = extract<39:32>(v3484)
  t428 = extract<31:24>(v3484)
  t429 = extract<23:16>(v3484)
  t430 = extract<15:8>(v3484)
  t431 = extract<63:56>(v3497)
  t432 = extract<55:48>(v3497)
  t433 = extract<47:40>(v3497)
  t434 = extract<39:32>(v3497)
  t435 = extract<31:24>(v3497)
  t436 = extract<23:16>(v3497)
  t437 = extract<15:8>(v3497)
  t438 = extract<63:56>(v3523)
  t439 = extract<55:48>(v3523)
  t440 = extract<47:40>(v3523)
  t441 = extract<39:32>(v3523)
  t442 = extract<31:24>(v3523)
  t443 = extract<23:16>(v3523)
  t444 = extract<15:8>(v3523)
  t445 = extract<63:56>(v3536)
  t446 = extract<55:48>(v3536)
  t447 = extract<47:40>(v3536)
  t448 = extract<39:32>(v3536)
  t449 = extract<31:24>(v3536)
  t450 = extract<23:16>(v3536)
  t451 = extract<15:8>(v3536)
  t452 = extract<63:56>(v3549)
  t453 = extract<55:48>(v3549)
  t454 = extract<47:40>(v3549)
  t455 = extract<39:32>(v3549)
  t456 = extract<31:24>(v3549)
  t457 = extract<23:16>(v3549)
  t458 = extract<15:8>(v3549)
  t459 = extract<31:0>(v4100)
  t460 = (v4104 >> 0x13)
  t461 = (v4117 & 0x7ffff)
  t462 = extract<31:0>((0x78001 + v4100))
  t463 = (v4128 & 0x7ffff)
  t464 = (v4131 - v4120)
  t465 = (extract<31:0>(v4147) - 0x1)
  t466 = (v4155 >> 0xc)
  t467 = (v4163 & 0x1)
  t468 = extract<63:56>(v4100)
  t469 = extract<55:48>(v4100)
  t470 = extract<47:40>(v4100)
  t471 = extract<39:32>(v4100)
  t472 = extract<31:24>(v4100)
  t473 = extract<23:16>(v4100)
  t474 = extract<15:8>(v4100)
  t475 = (v4190 >> 0x1f)
  t476 = extract<31:0>(v4237)
  t477 = extract<31:0>(v4306)
  t478 = extract<63:56>(v4218)
  t479 = extract<55:48>(v4218)
  t480 = extract<47:40>(v4218)
  t481 = extract<39:32>(v4218)
  t482 = extract<31:0>(v4391)
  t483 = extract<31:0>(v4481)
  t484 = (((extract<7:0>(v4193) ^ (((v4541 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)) ^ extract<7:0>(v4171))))) & extract<7:0>(v4193)) ^ (((v4541 == 0) ? 0x1 : 0x0) & ~((((extract<7:0>(v4193) ^ extract<7:0>(v4171)) & extract<7:0>(v4193)) ^ extract<7:0>(v4171)))))
  t485 = zext<?>(v4587)
  t486 = extract<63:56>(v4589)
  t487 = extract<55:48>(v4589)
  t488 = extract<47:40>(v4589)
  t489 = extract<39:32>(v4589)
  t490 = extract<31:24>(v4588)
  t491 = extract<23:16>(v4588)
  t492 = extract<15:8>(v4588)
  t493 = extract<63:56>(v4608)
  t494 = extract<55:48>(v4608)
  t495 = extract<47:40>(v4608)
  t496 = extract<39:32>(v4608)
  t497 = extract<31:24>(v4608)
  t498 = extract<23:16>(v4608)
  t499 = extract<15:8>(v4608)
  t500 = (extract<31:0>(v6218) + zext<?>(v6236))
  t501 = (v6723 - v6717)
  t502 = (0x1ff + zext<?>(v6741))
  t503 = extract<31:0>((v6817 * 0x8))
  t504 = (0xe422cdd0 >> (zext<32>(extract<7:0>((v6817 * 0x8))) & 0x1f))
  t505 = extract<63:56>(v6825)
  t506 = extract<55:48>(v6825)
  t507 = extract<47:40>(v6825)
  t508 = extract<39:32>(v6825)
  t509 = extract<31:24>(v6824)
  t510 = extract<23:16>(v6824)
  t511 = extract<15:8>(v6824)
  t512 = extract<31:0>((v6825 + v6845))
  t513 = ((extract<7:0>((v6825 + v6845)) & 0x1f) - (extract<7:0>(v6824) & 0x1f))
  t514 = ((((extract<7:0>(v6824) >> 0x5) + zext<?>(v6950)) << 0x5) | (extract<7:0>((v6825 + v6845)) & 0x1f))
  t515 = zext<?>(v7009)
  t516 = concat(0x0, 0x0, 0x0, v7006)
  t517 = extract<31:0>((v7020 + v7011))
  t518 = (v7010 & v7019)
  t519 = (v7025 + v7025)
  t520 = (v7022 - v7033)
  t521 = (v7019 & 0x7ffff)
  t522 = (v7022 & 0x7ffff)
  t523 = (v7019 >> 0x13)
  t524 = (v7065 - v7057)
  t525 = (v7044 & 0x7ffff)
  t526 = (v7065 - v7097)
  t527 = (extract<31:0>(v7113) << 0x13)
  t528 = (v7121 | v7097)
  t529 = extract<31:24>(v7129)
  t530 = extract<23:16>(v7129)
  t531 = extract<15:8>(v7129)
  t532 = (v7129 & 0x7ffff)
  t533 = extract<31:0>((0x1 + v7222))
  t534 = (v7234 & 0x7ffff)
  t535 = (v7129 >> 0x13)
  t536 = (v7237 - v7226)
  t537 = (extract<31:0>(v7261) << 0x13)
  t538 = (v7269 | v7237)
  t539 = extract<63:56>(v7278)
  t540 = extract<55:48>(v7278)
  t541 = extract<47:40>(v7278)
  t542 = extract<39:32>(v7278)
  t543 = extract<31:24>(v7277)
  t544 = extract<23:16>(v7277)
  t545 = extract<15:8>(v7277)
  t546 = extract<31:0>(v8328)
  t547 = extract<31:0>(v8386)
  t548 = extract<31:0>(v8458)
  t549 = extract<31:0>(v8537)
  t550 = extract<63:56>(v9367)
  t551 = extract<55:48>(v9367)
  t552 = extract<47:40>(v9367)
  t553 = extract<39:32>(v9367)
  t554 = extract<31:24>(v9367)
  t555 = extract<23:16>(v9367)
  t556 = extract<15:8>(v9367)
  t557 = extract<63:56>(v9434)
  t558 = extract<55:48>(v9434)
  t559 = extract<47:40>(v9434)
  t560 = extract<39:32>(v9434)
  t561 = extract<31:24>(v9434)
  t562 = extract<23:16>(v9434)
  t563 = extract<15:8>(v9434)
  t564 = (v6824 & 0xffffff00)
  t565 = zext<?>(v9467)
  t566 = extract<31:0>(v9639)
  t567 = extract<31:0>((v9639 + v9631))
  t568 = extract<31:0>(v9689)
  t569 = (extract<31:0>(v9689) >> 0x5)
  t570 = ((extract<7:0>((v9639 + v9631)) & 0x1f) - (extract<7:0>(v9689) & 0x1f))
  t571 = ((extract<7:0>((v9639 + v9631)) & 0x1f) - ((extract<7:0>((v9639 + v9631)) - (extract<7:0>(v9639) | 0xb5)) & 0x1f))
  t572 = extract<63:56>(v9718)
  t573 = extract<55:48>(v9718)
  t574 = extract<47:40>(v9718)
  t575 = extract<39:32>(v9718)
  t576 = extract<31:24>(v9717)
  t577 = extract<23:16>(v9717)
  t578 = extract<15:8>(v9717)
  t579 = (0x1035a024 >> (zext<32>((((((extract<7:0>(v9717) + 0x5) + zext<?>(v9736)) - ((extract<7:0>(v9717) | 0x5) + zext<?>(v9759))) << 0x5) | ((extract<7:0>((v9639 + v9631)) - (extract<7:0>(v9639) | 0xb5)) & 0x1f))) & 0x1f))
  t580 = extract<63:56>(v11887)
  t581 = extract<55:48>(v11887)
  t582 = extract<47:40>(v11887)
  t583 = extract<39:32>(v11887)
  t584 = extract<31:24>(v11887)
  t585 = extract<23:16>(v11887)
  t586 = extract<15:8>(v11887)
  t587 = extract<31:0>((v11865 + v11900))
  t588 = ((extract<7:0>((v11865 + v11900)) & 0x1f) - (extract<7:0>(v11864) & 0x1f))
  t589 = (v11864 & 0xffffff00)
  t590 = ((((extract<7:0>(v11864) >> 0x5) + zext<?>(v11971)) << 0x5) | (extract<7:0>((v11865 + v11900)) & 0x1f))
  t591 = zext<?>(v12032)
  t592 = extract<63:56>(v12109)
  t593 = extract<55:48>(v12109)
  t594 = extract<47:40>(v12109)
  t595 = extract<39:32>(v12109)
  t596 = extract<31:24>(v12109)
  t597 = extract<23:16>(v12109)
  t598 = extract<15:8>(v12109)
  t599 = extract<63:56>(v12129)
  t600 = extract<55:48>(v12129)
  t601 = extract<47:40>(v12129)
  t602 = extract<39:32>(v12129)
  t603 = extract<31:24>(v12129)
  t604 = extract<23:16>(v12129)
  t605 = extract<15:8>(v12129)
  t606 = extract<63:56>(v12631)
  t607 = extract<55:48>(v12631)
  t608 = extract<47:40>(v12631)
  t609 = extract<39:32>(v12631)
  t610 = extract<31:24>(v12631)
  t611 = extract<23:16>(v12631)
  t612 = extract<15:8>(v12631)
  t613 = extract<63:56>(v13123)
  t614 = extract<55:48>(v13123)
  t615 = extract<47:40>(v13123)
  t616 = extract<39:32>(v13123)
  t617 = extract<31:24>(v13123)
  t618 = extract<23:16>(v13123)
  t619 = extract<15:8>(v13123)
  t620 = extract<63:56>(v13445)
  t621 = extract<55:48>(v13445)
  t622 = extract<47:40>(v13445)
  t623 = extract<39:32>(v13445)
  t624 = extract<31:24>(v13445)
  t625 = extract<23:16>(v13445)
  t626 = extract<15:8>(v13445)
  t627 = extract<63:56>(v13485)
  t628 = extract<55:48>(v13485)
  t629 = extract<47:40>(v13485)
  t630 = extract<39:32>(v13485)
  t631 = extract<31:24>(v13485)
  t632 = extract<23:16>(v13485)
  t633 = extract<15:8>(v13485)
  t634 = extract<63:56>(v13696)
  t635 = extract<55:48>(v13696)
  t636 = extract<47:40>(v13696)
  t637 = extract<39:32>(v13696)
  t638 = extract<31:24>(v13696)
  t639 = extract<23:16>(v13696)
  t640 = extract<15:8>(v13696)
  t641 = extract<63:56>(v13722)
  t642 = extract<55:48>(v13722)
  t643 = extract<47:40>(v13722)
  t644 = extract<39:32>(v13722)
  t645 = extract<31:24>(v13722)
  t646 = extract<23:16>(v13722)
  t647 = extract<15:8>(v13722)
  t648 = extract<63:56>(v13735)
  t649 = extract<55:48>(v13735)
  t650 = extract<47:40>(v13735)
  t651 = extract<39:32>(v13735)
  t652 = extract<31:24>(v13735)
  t653 = extract<23:16>(v13735)
  t654 = extract<15:8>(v13735)
  t655 = extract<63:56>(v13761)
  t656 = extract<55:48>(v13761)
  t657 = extract<47:40>(v13761)
  t658 = extract<39:32>(v13761)
  t659 = extract<31:24>(v13761)
  t660 = extract<23:16>(v13761)
  t661 = extract<15:8>(v13761)
  t662 = extract<63:56>(v13787)
  t663 = extract<55:48>(v13787)
  t664 = extract<47:40>(v13787)
  t665 = extract<39:32>(v13787)
  t666 = extract<31:24>(v13787)
  t667 = extract<23:16>(v13787)
  t668 = extract<15:8>(v13787)
  t669 = extract<31:0>(v2055)
  t670 = extract<63:56>(v13801)
  t671 = extract<55:48>(v13801)
  t672 = extract<47:40>(v13801)
  t673 = extract<39:32>(v13801)
  t674 = extract<63:56>(v13827)
  t675 = extract<55:48>(v13827)
  t676 = extract<47:40>(v13827)
  t677 = extract<39:32>(v13827)
  t678 = extract<31:24>(v13827)
  t679 = extract<23:16>(v13827)
  t680 = extract<15:8>(v13827)
  t681 = extract<63:56>(v13853)
  t682 = extract<55:48>(v13853)
  t683 = extract<47:40>(v13853)
  t684 = extract<39:32>(v13853)
  t685 = extract<31:24>(v13853)
  t686 = extract<23:16>(v13853)
  t687 = extract<15:8>(v13853)
  t688 = extract<63:56>(v13866)
  t689 = extract<55:48>(v13866)
  t690 = extract<47:40>(v13866)
  t691 = extract<39:32>(v13866)
  t692 = extract<31:24>(v13866)
  t693 = extract<23:16>(v13866)
  t694 = extract<15:8>(v13866)
  t695 = extract<63:56>(v13905)
  t696 = extract<55:48>(v13905)
  t697 = extract<47:40>(v13905)
  t698 = extract<39:32>(v13905)
  t699 = extract<31:24>(v13905)
  t700 = extract<23:16>(v13905)
  t701 = extract<15:8>(v13905)
  t702 = extract<63:56>(v19738)
  t703 = extract<55:48>(v19738)
  t704 = extract<47:40>(v19738)
  t705 = extract<39:32>(v19738)
  t706 = extract<31:24>(v19738)
  t707 = extract<23:16>(v19738)
  t708 = extract<15:8>(v19738)
  t709 = extract<63:56>(v19798)
  t710 = extract<55:48>(v19798)
  t711 = extract<47:40>(v19798)
  t712 = extract<39:32>(v19798)
  t713 = extract<31:24>(v19798)
  t714 = extract<23:16>(v19798)
  t715 = extract<15:8>(v19798)
  t716 = (v19852 - v19916)
  t717 = (v20090 - v19738)
  t718 = (extract<31:0>(v19930) + zext<?>(v20094))
  t719 = (v19923 - v19916)
  t720 = ((v20100 + extract<31:0>(v19994)) + zext<?>(v20111))
  t721 = ((v20117 + 0xffffffff) + 0x1)
  t722 = (v20134 - 0x3596a98)
  t723 = extract<31:0>(v20183)
  t724 = extract<31:0>(v20230)
  t725 = extract<63:56>(v20298)
  t726 = extract<55:48>(v20298)
  t727 = extract<47:40>(v20298)
  t728 = extract<39:32>(v20298)
  t729 = extract<31:24>(v20298)
  t730 = extract<23:16>(v20298)
  t731 = extract<15:8>(v20298)
  t732 = extract<31:0>(v20316)
  t733 = ((v20303 == 1) ? 0x1 : 0x0)
  t734 = extract<63:56>(v20159)
  t735 = extract<55:48>(v20159)
  t736 = extract<47:40>(v20159)
  t737 = extract<39:32>(v20159)
  t738 = extract<31:24>(v20159)
  t739 = extract<23:16>(v20159)
  t740 = extract<15:8>(v20159)
  t741 = extract<31:0>(v20356)
  t742 = extract<63:56>(v20267)
  t743 = extract<55:48>(v20267)
  t744 = extract<47:40>(v20267)
  t745 = extract<39:32>(v20267)
  t746 = extract<31:24>(v20267)
  t747 = extract<23:16>(v20267)
  t748 = extract<15:8>(v20267)
  t749 = extract<63:56>(v20422)
  t750 = extract<55:48>(v20422)
  t751 = extract<47:40>(v20422)
  t752 = extract<39:32>(v20422)
  t753 = extract<31:24>(v20422)
  t754 = extract<23:16>(v20422)
  t755 = extract<15:8>(v20422)
  t756 = extract<31:0>(v20440)
  t757 = extract<31:0>(v20462)
  t758 = extract<63:56>(v20519)
  t759 = extract<55:48>(v20519)
  t760 = extract<47:40>(v20519)
  t761 = extract<39:32>(v20519)
  t762 = extract<31:24>(v20519)
  t763 = extract<23:16>(v20519)
  t764 = extract<15:8>(v20519)
  t765 = extract<31:0>(v20537)
  t766 = ((v20524 == 1) ? 0x1 : 0x0)
  t767 = extract<31:0>(v20592)
  t768 = ((v20427 == 1) ? 0x1 : 0x0)
  t769 = extract<63:56>(v20663)
  t770 = extract<55:48>(v20663)
  t771 = extract<47:40>(v20663)
  t772 = extract<39:32>(v20663)
  t773 = extract<31:24>(v20663)
  t774 = extract<23:16>(v20663)
  t775 = extract<15:8>(v20663)
  t776 = extract<63:56>(v20692)
  t777 = extract<55:48>(v20692)
  t778 = extract<47:40>(v20692)
  t779 = extract<39:32>(v20692)
  t780 = extract<31:24>(v20692)
  t781 = extract<23:16>(v20692)
  t782 = extract<15:8>(v20692)
  t783 = (v20683 - v20663)
  t784 = (extract<31:0>(v20692) + zext<?>(v20712))
  t785 = (((v20303 == 1) ? 0x1 : 0x0) & ((v20524 == 1) ? 0x1 : 0x0))
  t786 = zext<?>(v20984)
  t787 = extract<63:56>(v21026)
  t788 = extract<55:48>(v21026)
  t789 = extract<47:40>(v21026)
  t790 = extract<39:32>(v21026)
  t791 = extract<31:24>(v21026)
  t792 = extract<23:16>(v21026)
  t793 = extract<15:8>(v21026)
  t794 = (v20985 & v20442)
  t795 = extract<63:56>(v21046)
  t796 = extract<55:48>(v21046)
  t797 = extract<47:40>(v21046)
  t798 = extract<39:32>(v21046)
  t799 = extract<31:24>(v21045)
  t800 = extract<23:16>(v21045)
  t801 = extract<15:8>(v21045)
  t802 = extract<63:56>(v22692)
  t803 = extract<55:48>(v22692)
  t804 = extract<47:40>(v22692)
  t805 = extract<39:32>(v22692)
  t806 = extract<31:24>(v22692)
  t807 = extract<23:16>(v22692)
  t808 = extract<15:8>(v22692)
  t809 = extract<63:56>(v22974)
  t810 = extract<55:48>(v22974)
  t811 = extract<47:40>(v22974)
  t812 = extract<39:32>(v22974)
  t813 = extract<31:24>(v22974)
  t814 = extract<23:16>(v22974)
  t815 = extract<15:8>(v22974)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421351b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b7e858: mov rbp, rsp
    rbp = v2770;

    // 0x140b7e862: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140b7e86a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140b7e879: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140b7e88e: mov r9, rcx
    r9 = v2811;

    // 0x140b7e891: mov rcx, rdx
    rcx = v2792;

    // 0x140b7e894: mov r10, rdx
    r10 = v2792;

    // 0x140b7e8b2: mov rsi, rax
    rsi = v2854;

    // 0x140b7e8b5: mov r8, rax
    r8 = v2854;

    // 0x140b7e8b8: xor rsi, rdx
    rsi = v2856;

    // 0x140b7e8bf: mov rax, rsi
    rax = v2869;

    // 0x140b7e8d1: mov rdi, rsi
    rdi = v2869;

    // 0x140b7e8e6: mov rbx, rdi
    rbx = v2926;

    // 0x140b7e8f3: mov rsi, r8
    rsi = v2860;

    // 0x140b7e8f6: xor rsi, rdx
    rsi = v2932;

    // 0x140b7e8fd: mov rax, rsi
    rax = v2943;

    // 0x140b7e904: mov rdi, rsi
    rdi = v2943;

    // 0x140b7e933: mov rdi, r8
    rdi = v2860;

    // 0x140b7e936: mov r15, r8
    r15 = v2860;

    // 0x140b7e940: xor rdi, rdx
    rdi = v3003;

    // 0x140b7e947: mov rax, rdi
    rax = v3027;

    // 0x140b7e94e: mov r8, rdi
    r8 = v3027;

    // 0x140b7e96d: mov r13, rbx
    r13 = v2930;

    // 0x140b7e987: mov r10, rcx
    r10 = v3102;

    // 0x140b7e997: mov rbx, r9
    rbx = v2818;

    // 0x140b7e9a3: or rax, rsi
    rax = v2996;

    // 0x140b7e9b4: mov r8, r15
    r8 = v3007;

    // 0x140b7e9b7: xor r8, rsi
    r8 = v3151;

    // 0x140b7e9be: mov rax, r8
    rax = v3162;

    // 0x140b7e9c5: mov r9, r8
    r9 = v3162;

    // 0x140b7e9d0: shr r9, cl
    r9 = v3179;

    // 0x140b7ea00: imul rax, rcx
    rax = v3256;

    // 0x140b7ea10: mov r15, r11
    r15 = v2807;

    // 0x140b7ea1a: mov r8, rsi
    r8 = v3281;

    // 0x140b7ea59: mov r11, qword ptr [rbp - 0x70]
    r11 = v2792;

    // 0x140b7ea70: mov rbx, r11
    rbx = v3358;

    // 0x140b7ea83: add rax, rdx
    rax = v3403;

    // 0x140b7ea8d: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140b7ea98: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140b7eaa4: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140b7eab0: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140b7eabf: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140b7eace: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140b7eadd: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140b7eae9: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140b7eb12: mov rax, r10
    rax = v3110;

    // 0x140b7eb2f: mov r8, rcx
    r8 = v3564;

    // 0x140b7eb32: mov r12, rcx
    r12 = v3564;

    // 0x140b7eb35: xor r8, rdx
    r8 = v3595;

    // 0x140b7eb3c: mov rax, r8
    rax = v3608;

    // 0x140b7eb43: mov r9, r8
    r9 = v3608;

    // 0x140b7eb54: mov r11, r9
    r11 = v3641;

    // 0x140b7eb61: mov r10, r12
    r10 = v3599;

    // 0x140b7eb64: xor r10, r9
    r10 = v3650;

    // 0x140b7eb6b: mov rax, r10
    rax = v3661;

    // 0x140b7eb72: mov r8, r10
    r8 = v3661;

    // 0x140b7eb98: mov r10, r12
    r10 = v3599;

    // 0x140b7eb9b: mov r13, r12
    r13 = v3599;

    // 0x140b7eba2: xor r10, r9
    r10 = v3716;

    // 0x140b7eba9: mov rax, r10
    rax = v3740;

    // 0x140b7ebb0: mov rdx, r10
    rdx = v3740;

    // 0x140b7ebd5: mov r14, rax
    r14 = v3781;

    // 0x140b7ebfa: mov r9, r13
    r9 = v3720;

    // 0x140b7ebfd: xor r9, r8
    r9 = v3830;

    // 0x140b7ec04: mov rax, r9
    rax = v3841;

    // 0x140b7ec0b: mov r10, r9
    r10 = v3841;

    // 0x140b7ec7b: or rcx, qword ptr [rbp - 0x78]
    rcx = v3963;

    // 0x140b7ec83: imul rsi, rcx
    rsi = v3587;

    // 0x140b7ec9b: mov rax, qword ptr [rbp - 0x28]
    rax = v3110;

    // 0x140b7ecb6: imul r11, qword ptr [rbp - 0x10]
    r11 = v4027;

    // 0x140b7ecc8: imul rsi, qword ptr [rbp - 0x158]
    rsi = t1;

    // 0x140b7ecd0: mov eax, esi
    rax = t2;

    // 0x140b7ecd2: shr eax, 0x13
    rax = t3;

    // 0x140b7ecda: mov ecx, esi
    rcx = t4;

    // 0x140b7ecdc: and ecx, edi
    rcx = t5;

    // 0x140b7ecde: lea edx, [rsi + 0x78001]
    rdx = t6;

    // 0x140b7ece4: and edx, edi
    rdx = t7;

    // 0x140b7ece8: adc ax, 0
    rax = t8;

    // 0x140b7ecec: dec eax
    rax = t9;

    // 0x140b7ecee: shr eax, 0xc
    rax = t10;

    // 0x140b7ecf1: and eax, 1
    rax = t11;

    // 0x140b7ecfb: mov r13d, esi
    r13 = t12;

    // 0x140b7ecfe: shr r13d, 0x1f
    r13 = t13;

    // 0x140b7ed02: mov r9d, r13d
    r9 = t13;

    // 0x140b7ed05: xor r9b, al
    r9 = t14;

    // 0x140b7ed08: and r9b, r13b
    r9 = t15;

    // 0x140b7ed0b: mov r14d, esi
    r14 = t16;

    // 0x140b7ed18: mov r8, r14
    r8 = v4218;

    // 0x140b7ed1b: xor r8, rdi
    r8 = t17;

    // 0x140b7ed1e: imul r8, rdi
    r8 = t18;

    // 0x140b7ed22: mov rsi, r8
    rsi = v4231;

    // 0x140b7ed25: shr rsi, 0x3c
    rsi = t19;

    // 0x140b7ed34: mov rdx, r8
    rdx = v4231;

    // 0x140b7ed3a: shr rdx, cl
    rdx = t20;

    // 0x140b7ed3d: mov ecx, esi
    rcx = t21;

    // 0x140b7ed3f: shr rdx, cl
    rdx = t22;

    // 0x140b7ed42: xor r9b, al
    r9 = t23;

    // 0x140b7ed4f: mov r15, r14
    r15 = v4218;

    // 0x140b7ed52: xor r15, rbx
    r15 = t24;

    // 0x140b7ed55: imul r15, rbx
    r15 = t25;

    // 0x140b7ed59: mov rsi, r15
    rsi = v4300;

    // 0x140b7ed5c: shr rsi, 0x3c
    rsi = t26;

    // 0x140b7ed60: mov rax, r15
    rax = v4300;

    // 0x140b7ed66: shr rax, cl
    rax = t27;

    // 0x140b7ed69: mov ecx, esi
    rcx = t28;

    // 0x140b7ed6b: shr rax, cl
    rax = t29;

    // 0x140b7ed6e: xor rdx, r8
    rdx = t30;

    // 0x140b7ed71: imul rdx, rdi
    rdx = t31;

    // 0x140b7ed75: xor rax, r15
    rax = t32;

    // 0x140b7ed78: imul rax, rbx
    rax = t33;

    // 0x140b7ed7c: xor rdx, rax
    rdx = t34;

    // 0x140b7ed90: mov r8, r14
    r8 = v4218;

    // 0x140b7ed93: xor r8, rdi
    r8 = t35;

    // 0x140b7ed96: imul r8, rdi
    r8 = t36;

    // 0x140b7ed9a: mov rsi, r8
    rsi = v4385;

    // 0x140b7ed9d: shr rsi, 0x3c
    rsi = t37;

    // 0x140b7eda1: mov rbx, r8
    rbx = v4385;

    // 0x140b7edab: shr rbx, cl
    rbx = t38;

    // 0x140b7edae: mov ecx, esi
    rcx = t39;

    // 0x140b7edb0: shr rbx, cl
    rbx = t40;

    // 0x140b7edbd: xor rcx, rdx
    rcx = t41;

    // 0x140b7edc0: xor rbx, r8
    rbx = t42;

    // 0x140b7edc3: imul rbx, rdi
    rbx = t43;

    // 0x140b7edc7: xor rbx, rax
    rbx = t44;

    // 0x140b7edd4: xor rdx, rbx
    rdx = t45;

    // 0x140b7edd7: or rdx, rcx
    rdx = t46;

    // 0x140b7ede4: xor r14, rdi
    r14 = t47;

    // 0x140b7ede7: imul r14, rdi
    r14 = t48;

    // 0x140b7edeb: mov rsi, r14
    rsi = v4475;

    // 0x140b7edee: shr rsi, 0x3c
    rsi = t49;

    // 0x140b7edf2: mov rbx, r14
    rbx = v4475;

    // 0x140b7edf8: shr rbx, cl
    rbx = t50;

    // 0x140b7edfb: mov ecx, esi
    rcx = t51;

    // 0x140b7edfd: shr rbx, cl
    rbx = t52;

    // 0x140b7ee00: xor rbx, r14
    rbx = t53;

    // 0x140b7ee03: imul rbx, rdi
    rbx = t54;

    // 0x140b7ee07: xor rbx, rax
    rbx = t55;

    // 0x140b7ee14: xor rax, rbx
    rax = t56;

    // 0x140b7ee17: or rax, rdx
    rax = t57;

    // 0x140b7ee1a: not r9b
    r9 = t58;

    // 0x140b7ee1d: setne al
    rax = t59;

    // 0x140b7ee20: and al, r9b
    rax = t60;

    // 0x140b7ee23: mov ecx, r13d
    rcx = t13;

    // 0x140b7ee26: xor cl, al
    rcx = t61;

    // 0x140b7ee28: and cl, r13b
    rcx = t62;

    // 0x140b7ee38: xor cl, al
    rcx = t63;

    // 0x140b7ee3a: movzx eax, cl
    rax = t64;

    // 0x140b7ee44: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4067;

    // 0x140b7ee4b: imul rcx, rax
    rcx = t65;

    // 0x140b7ee4f: add rdx, rcx
    rdx = t66;

    // 0x140b7ee52: mov rax, rdx
    rax = v4608;

    // 0x140b7ee55: mov r13, rdx
    r13 = v4608;

    // 0x140b7ee5f: sub rax, r11
    rax = t67;

    // 0x140b7ee6d: mov r12, qword ptr [rbp - 0x30]
    r12 = v3281;

    // 0x140b7ee82: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3271;

    // 0x140b7ee96: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3110;

    // 0x140b7ee9e: mov r14, qword ptr [rbp - 0x50]
    r14 = v4005;

    // 0x140b7eea2: imul rcx, r14
    rcx = v4674;

    // 0x140b7eea6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3360;

    // 0x140b7eeb0: mov r8, qword ptr [rbp - 0x70]
    r8 = v2792;

    // 0x140b7eeba: mov r15, qword ptr [rbp - 0x38]
    r15 = v3422;

    // 0x140b7eec2: add r11, rax
    r11 = v4710;

    // 0x140b7eee3: imul rcx, r14
    rcx = v4751;

    // 0x140b7eef7: add r10, rax
    r10 = v4785;

    // 0x140b7ef07: mov rdx, rdi
    rdx = v4672;

    // 0x140b7ef2b: imul rax, r14
    rax = v4822;

    // 0x140b7ef53: mov r8, rdx
    r8 = v4882;

    // 0x140b7ef56: mov rbx, rsi
    rbx = v4649;

    // 0x140b7ef5f: imul r15, qword ptr [rbp - 0x10]
    r15 = v4889;

    // 0x140b7ef64: sub r13, r15
    r13 = t68;

    // 0x140b7ef89: mov rsi, rbx
    rsi = v4921;

    // 0x140b7eff7: add rcx, rsi
    rcx = v5146;

    // 0x140b7f023: mov r8, rcx
    r8 = v5156;

    // 0x140b7f1ac: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4921;

    // 0x140b7f1b5: mov r8, qword ptr [rbp - 0x30]
    r8 = v3281;

    // 0x140b7f1bf: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4961;

    // 0x140b7f1d4: mov r11, qword ptr [rbp - 0x68]
    r11 = v3271;

    // 0x140b7f1db: mov r14, qword ptr [rbp - 0x28]
    r14 = v3110;

    // 0x140b7f1df: mov rax, r14
    rax = v5947;

    // 0x140b7f20f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4005;

    // 0x140b7f213: imul rdx, rbx
    rdx = v5961;

    // 0x140b7f21a: mov r13, qword ptr [rbp - 0x10]
    r13 = v3313;

    // 0x140b7f21e: imul rsi, r13
    rsi = v6002;

    // 0x140b7f222: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3360;

    // 0x140b7f239: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2792;

    // 0x140b7f247: add rax, rdx
    rax = v6054;

    // 0x140b7f267: mov rsi, rdx
    rsi = v6076;

    // 0x140b7f285: mov rcx, rdx
    rcx = v6115;

    // 0x140b7f288: imul rcx, r13
    rcx = v6134;

    // 0x140b7f2c9: mov rdx, r9
    rdx = v6179;

    // 0x140b7f2cf: mov r8, qword ptr [rbp - 0x58]
    r8 = v3536;

    // 0x140b7f2d3: lea rsi, [r9 + r8]
    rsi = v6205;

    // 0x140b7f2d7: and rsi, rdi
    rsi = t69;

    // 0x140b7f2da: mov rdi, r8
    rdi = v6205;

    // 0x140b7f2dd: shr rdi, 0x26
    rdi = t70;

    // 0x140b7f2e1: mov r8, r9
    r8 = v6179;

    // 0x140b7f2eb: adc r8d, edi
    r8 = t71;

    // 0x140b7f2fc: shl r8, 0x26
    r8 = t72;

    // 0x140b7f300: or r8, rsi
    r8 = t73;

    // 0x140b7f30a: sub r10, r8
    r10 = t74;

    // 0x140b7f314: sub r8, r12
    r8 = t75;

    // 0x140b7f317: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4589;

    // 0x140b7f31e: imul r10, r15
    r10 = t76;

    // 0x140b7f322: add r10, r8
    r10 = t77;

    // 0x140b7f332: mov rax, r14
    rax = v5947;

    // 0x140b7f362: mov r8, rbx
    r8 = v5996;

    // 0x140b7f365: imul rsi, rbx
    rsi = v6333;

    // 0x140b7f379: mov rsi, r14
    rsi = v5947;

    // 0x140b7f38c: imul rdi, r15
    rdi = t78;

    // 0x140b7f39a: add rsi, rdi
    rsi = t79;

    // 0x140b7f39d: mov rbx, r13
    rbx = v6010;

    // 0x140b7f3a0: imul rcx, r13
    rcx = v6374;

    // 0x140b7f3aa: add rsi, rdx
    rsi = t80;

    // 0x140b7f3ad: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2792;

    // 0x140b7f3b7: mov r13, qword ptr [rbp - 0x30]
    r13 = v3281;

    // 0x140b7f3bf: add rax, rsi
    rax = v6465;

    // 0x140b7f3db: mov r9, qword ptr [rcx + rax]
    r9 = v6169;

    // 0x140b7f3fc: imul rdx, r8
    rdx = v6527;

    // 0x140b7f420: imul rsi, rbx
    rsi = v6566;

    // 0x140b7f424: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3360;

    // 0x140b7f42e: mov rdx, rcx
    rdx = v6588;

    // 0x140b7f448: add rax, rcx
    rax = v6616;

    // 0x140b7f455: mov r12, r11
    r12 = v5938;

    // 0x140b7f48c: imul rsi, rbx
    rsi = v6666;

    // 0x140b7f493: mov rdi, r9
    rdi = v6506;

    // 0x140b7f49d: mov r9, qword ptr [rbp - 0xd0]
    r9 = v4218;

    // 0x140b7f4a4: lea rcx, [rdi + r9]
    rcx = t81;

    // 0x140b7f4b2: and rcx, rsi
    rcx = t82;

    // 0x140b7f4b5: mov rsi, rdi
    rsi = v6704;

    // 0x140b7f4bf: adc esi, 0
    rsi = t83;

    // 0x140b7f4d0: shl rsi, 0x26
    rsi = t84;

    // 0x140b7f4d4: or rsi, rcx
    rsi = t85;

    // 0x140b7f4de: sub r11, rsi
    r11 = t86;

    // 0x140b7f4e8: sub rsi, r14
    rsi = t87;

    // 0x140b7f4eb: mov r8, r15
    r8 = v6298;

    // 0x140b7f4ee: imul r11, r15
    r11 = t88;

    // 0x140b7f4f2: add r11, rsi
    r11 = t89;

    // 0x140b7f4f5: mov rax, qword ptr [rbp - 0x120]
    rax = v4100;

    // 0x140b7f4fc: lea ecx, [rax*8]
    rcx = t90;

    // 0x140b7f503: mov r15, qword ptr [rbp - 0x38]
    r15 = v5884;

    // 0x140b7f507: shr r15d, cl
    r15 = t91;

    // 0x140b7f50e: mov eax, r15d
    rax = t91;

    // 0x140b7f511: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v6491;

    // 0x140b7f518: and al, sil
    rax = t92;

    // 0x140b7f51b: add al, al
    rax = t92;

    // 0x140b7f51d: lea ecx, [r15 + rsi]
    rcx = t93;

    // 0x140b7f521: mov edx, ecx
    rdx = t93;

    // 0x140b7f523: sub cl, al
    rcx = t94;

    // 0x140b7f529: mov ebx, r15d
    rbx = t91;

    // 0x140b7f52c: and bl, 0x1f
    rbx = t95;

    // 0x140b7f52f: and dl, 0x1f
    rdx = t96;

    // 0x140b7f53c: mov eax, r15d
    rax = t91;

    // 0x140b7f53f: shr al, 5
    rax = t97;

    // 0x140b7f54d: mov esi, r15d
    rsi = t91;

    // 0x140b7f550: shr sil, 4
    rsi = t98;

    // 0x140b7f554: and sil, r9b
    rsi = t99;

    // 0x140b7f559: adc al, dil
    rax = t100;

    // 0x140b7f55c: and cl, 0x1f
    rcx = t101;

    // 0x140b7f561: sbb al, sil
    rax = t100;

    // 0x140b7f564: shl al, 5
    rax = t102;

    // 0x140b7f567: or al, cl
    rax = t103;

    // 0x140b7f573: movzx edx, byte ptr [r10 + r14]
    rdx = t104;

    // 0x140b7f578: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4608;

    // 0x140b7f583: mov ecx, dword ptr [r9 + r14]
    rcx = t105;

    // 0x140b7f587: lea esi, [rcx + rdx]
    rsi = t106;

    // 0x140b7f58a: and edx, ecx
    rdx = t107;

    // 0x140b7f58c: add edx, edx
    rdx = t108;

    // 0x140b7f58e: mov edi, esi
    rdi = t106;

    // 0x140b7f590: sub esi, edx
    rsi = t109;

    // 0x140b7f592: mov edx, ecx
    rdx = t105;

    // 0x140b7f599: and edx, ebx
    rdx = t110;

    // 0x140b7f59b: and edi, ebx
    rdi = t111;

    // 0x140b7f59d: shr ecx, 0x13
    rcx = t112;

    // 0x140b7f5a2: adc cx, 0
    rcx = t113;

    // 0x140b7f5a6: and esi, ebx
    rsi = t114;

    // 0x140b7f5aa: sbb cx, 0
    rcx = t115;

    // 0x140b7f5ae: shl ecx, 0x13
    rcx = t116;

    // 0x140b7f5b1: or ecx, esi
    rcx = t117;

    // 0x140b7f5b3: mov rax, r14
    rax = v6793;

    // 0x140b7f5c4: mov r14, r12
    r14 = v6638;

    // 0x140b7f5ca: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3110;

    // 0x140b7f5ef: imul rdx, r8
    rdx = t118;

    // 0x140b7f5f3: add rsi, rdx
    rsi = t119;

    // 0x140b7f601: mov esi, dword ptr [rsi + rax]
    rsi = t117;

    // 0x140b7f604: mov ecx, esi
    rcx = t117;

    // 0x140b7f606: and ecx, ebx
    rcx = t120;

    // 0x140b7f608: lea edx, [rsi + 1]
    rdx = t121;

    // 0x140b7f60b: and edx, ebx
    rdx = t122;

    // 0x140b7f60d: shr esi, 0x13
    rsi = t123;

    // 0x140b7f612: adc si, 0
    rsi = t124;

    // 0x140b7f616: shl esi, 0x13
    rsi = t125;

    // 0x140b7f619: or esi, edx
    rsi = t126;

    // 0x140b7f62c: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6506;

    // 0x140b7f633: mov r8, r12
    r8 = v7298;

    // 0x140b7f63d: mov rsi, r8
    rsi = v7309;

    // 0x140b7f64d: mov rdi, r8
    rdi = v7309;

    // 0x140b7f667: mov r11, r12
    r11 = v7298;

    // 0x140b7f671: mov rsi, r11
    rsi = v7377;

    // 0x140b7f678: mov r10, r11
    r10 = v7377;

    // 0x140b7f69d: mov r15, r12
    r15 = v7298;

    // 0x140b7f6a7: mov rsi, r15
    rsi = v7443;

    // 0x140b7f6ae: mov r8, r15
    r8 = v7443;

    // 0x140b7f6dc: mov r11, r12
    r11 = v7298;

    // 0x140b7f6e6: mov rsi, r11
    rsi = v7515;

    // 0x140b7f6ed: mov r15, r11
    r15 = v7515;

    // 0x140b7f731: mov r11, r12
    r11 = v7298;

    // 0x140b7f73b: mov rsi, r11
    rsi = v7611;

    // 0x140b7f742: mov r15, r11
    r15 = v7611;

    // 0x140b7f76c: mov rbx, rsi
    rbx = v7679;

    // 0x140b7f779: mov r12, qword ptr [rbp - 0x80]
    r12 = v3599;

    // 0x140b7f77d: mov r11, r12
    r11 = v7685;

    // 0x140b7f780: xor r11, r8
    r11 = v7683;

    // 0x140b7f787: mov rsi, r11
    rsi = v7696;

    // 0x140b7f78e: mov r10, r11
    r10 = v7696;

    // 0x140b7f7a5: mov rax, rbx
    rax = v7731;

    // 0x140b7f7bd: mov r8, r12
    r8 = v7685;

    // 0x140b7f7c0: xor r8, rdi
    r8 = v7762;

    // 0x140b7f7c7: mov rsi, r8
    rsi = v7773;

    // 0x140b7f7ce: mov r11, r8
    r11 = v7773;

    // 0x140b7f7d9: shr r11, cl
    r11 = v7790;

    // 0x140b7f7fd: mov r11, r12
    r11 = v7685;

    // 0x140b7f800: xor r11, r8
    r11 = v7833;

    // 0x140b7f807: mov rsi, r11
    rsi = v7844;

    // 0x140b7f80e: mov rbx, r11
    rbx = v7844;

    // 0x140b7f83d: mov r11, r12
    r11 = v7685;

    // 0x140b7f840: xor r11, r8
    r11 = v7904;

    // 0x140b7f847: mov rsi, r11
    rsi = v7915;

    // 0x140b7f84e: mov rbx, r11
    rbx = v7915;

    // 0x140b7f873: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3914;

    // 0x140b7f888: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3313;

    // 0x140b7f89c: sub r8, rdx
    r8 = v8010;

    // 0x140b7f89f: imul r8, rax
    r8 = v8012;

    // 0x140b7f8cd: xor r12, r10
    r12 = v8065;

    // 0x140b7f8d4: mov rsi, r12
    rsi = v8074;

    // 0x140b7f8db: mov r15, r12
    r15 = v8074;

    // 0x140b7f8f7: add r8, rdx
    r8 = v8020;

    // 0x140b7f911: mov rax, rbx
    rax = v7990;

    // 0x140b7f916: mov rdi, rcx
    rdi = v8162;

    // 0x140b7f91d: mov r12, qword ptr [rbp - 0x78]
    r12 = v3227;

    // 0x140b7f932: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2860;

    // 0x140b7f939: xor rcx, rdx
    rcx = v8202;

    // 0x140b7f940: mov rsi, rcx
    rsi = v8213;

    // 0x140b7f947: mov rbx, rcx
    rbx = v8213;

    // 0x140b7f94a: mov r11, rcx
    r11 = v8213;

    // 0x140b7f971: add r10, r8
    r10 = v8125;

    // 0x140b7f974: mov rcx, rbx
    rcx = v8259;

    // 0x140b7f991: mov rax, qword ptr [rbp - 0x58]
    rax = v3536;

    // 0x140b7f995: mov r8, rax
    r8 = v8311;

    // 0x140b7f998: xor r8, rsi
    r8 = t127;

    // 0x140b7f99b: imul r8, rsi
    r8 = t128;

    // 0x140b7f99f: mov rdx, r8
    rdx = v8322;

    // 0x140b7f9a2: shr rdx, 0x3c
    rdx = t129;

    // 0x140b7f9a6: mov rdi, r8
    rdi = v8322;

    // 0x140b7f9b0: shr rdi, cl
    rdi = t130;

    // 0x140b7f9b3: mov ecx, edx
    rcx = t131;

    // 0x140b7f9b5: shr rdi, cl
    rdi = t132;

    // 0x140b7f9b8: xor rdi, r8
    rdi = t133;

    // 0x140b7f9bb: imul rdi, rsi
    rdi = t134;

    // 0x140b7f9c9: mov r11, rax
    r11 = v8311;

    // 0x140b7f9cc: xor r11, r8
    r11 = t135;

    // 0x140b7f9cf: imul r11, r8
    r11 = t136;

    // 0x140b7f9d3: mov rdx, r11
    rdx = v8380;

    // 0x140b7f9d6: shr rdx, 0x3c
    rdx = t137;

    // 0x140b7f9da: mov rsi, r11
    rsi = v8380;

    // 0x140b7f9e0: shr rsi, cl
    rsi = t138;

    // 0x140b7f9e3: mov ecx, edx
    rcx = t139;

    // 0x140b7f9e5: shr rsi, cl
    rsi = t140;

    // 0x140b7f9e8: xor rsi, r11
    rsi = t141;

    // 0x140b7f9eb: imul rsi, r8
    rsi = t142;

    // 0x140b7f9ef: xor rdi, rsi
    rdi = t143;

    // 0x140b7f9fc: xor r8, rdi
    r8 = t144;

    // 0x140b7fa09: mov r11, rax
    r11 = v8311;

    // 0x140b7fa0c: xor r11, rdi
    r11 = t145;

    // 0x140b7fa0f: imul r11, rdi
    r11 = t146;

    // 0x140b7fa13: mov rdx, r11
    rdx = v8452;

    // 0x140b7fa16: shr rdx, 0x3c
    rdx = t147;

    // 0x140b7fa1a: mov r15, r11
    r15 = v8452;

    // 0x140b7fa20: shr r15, cl
    r15 = t148;

    // 0x140b7fa23: mov ecx, edx
    rcx = t149;

    // 0x140b7fa25: shr r15, cl
    r15 = t150;

    // 0x140b7fa28: xor r15, r11
    r15 = t151;

    // 0x140b7fa2b: imul r15, rdi
    r15 = t152;

    // 0x140b7fa2f: xor r15, rsi
    r15 = t153;

    // 0x140b7fa3c: xor rdi, r15
    rdi = t154;

    // 0x140b7fa3f: or rdi, r8
    rdi = t155;

    // 0x140b7fa4c: mov rcx, rax
    rcx = v8311;

    // 0x140b7fa4f: xor rcx, r8
    rcx = t156;

    // 0x140b7fa52: imul rcx, r8
    rcx = t157;

    // 0x140b7fa56: mov rdx, rcx
    rdx = v8531;

    // 0x140b7fa59: shr rdx, 0x3c
    rdx = t158;

    // 0x140b7fa5d: mov r11, rcx
    r11 = v8531;

    // 0x140b7fa60: mov r15, rcx
    r15 = v8531;

    // 0x140b7fa66: shr r11, cl
    r11 = t159;

    // 0x140b7fa69: mov ecx, edx
    rcx = t160;

    // 0x140b7fa6b: shr r11, cl
    r11 = t161;

    // 0x140b7fa6e: xor r11, r15
    r11 = t162;

    // 0x140b7fa71: imul r11, r8
    r11 = t163;

    // 0x140b7fa75: xor r11, rsi
    r11 = t164;

    // 0x140b7fa82: xor rcx, r11
    rcx = t165;

    // 0x140b7fa8b: or rcx, rdi
    rcx = t166;

    // 0x140b7fa8e: setne al
    rax = t167;

    // 0x140b7fa9b: mov r13, qword ptr [rbp - 0x138]
    r13 = v6179;

    // 0x140b7faa2: mov r11, r13
    r11 = v8616;

    // 0x140b7faa5: xor r11, r8
    r11 = v8614;

    // 0x140b7faac: mov rdx, r11
    rdx = v8627;

    // 0x140b7fab3: mov rdi, r11
    rdi = v8627;

    // 0x140b7fac1: add r14, r10
    r14 = v8281;

    // 0x140b7face: mov r15, r13
    r15 = v8616;

    // 0x140b7fad1: xor r15, r10
    r15 = v8668;

    // 0x140b7fad8: mov rdx, r15
    rdx = v8679;

    // 0x140b7fadf: mov rsi, r15
    rsi = v8679;

    // 0x140b7fb08: mov r10, r13
    r10 = v8616;

    // 0x140b7fb0b: xor r10, r8
    r10 = v8741;

    // 0x140b7fb12: mov rdx, r10
    rdx = v8752;

    // 0x140b7fb19: mov r11, r10
    r11 = v8752;

    // 0x140b7fb4b: mov r12, qword ptr [rbp - 0x30]
    r12 = v3281;

    // 0x140b7fb78: mov r11, r13
    r11 = v8616;

    // 0x140b7fb7b: xor r11, rax
    r11 = v8864;

    // 0x140b7fb82: mov rdx, r11
    rdx = v8875;

    // 0x140b7fb89: mov r15, r11
    r15 = v8875;

    // 0x140b7fbc3: mov r11, r13
    r11 = v8616;

    // 0x140b7fbc6: xor r11, rbx
    r11 = v8954;

    // 0x140b7fbcd: mov rdx, r11
    rdx = v8965;

    // 0x140b7fbd4: mov r9, r11
    r9 = v8965;

    // 0x140b7fbeb: mov rdi, rax
    rdi = v9002;

    // 0x140b7fbff: lea rcx, [r14 + r8]
    rcx = v8660;

    // 0x140b7fc03: mov rdx, r9
    rdx = v9022;

    // 0x140b7fc16: mov rax, qword ptr [rbp - 0xa0]
    rax = v4589;

    // 0x140b7fc1d: and al, r12b
    rax = t168;

    // 0x140b7fc24: mov rbx, rdi
    rbx = v9009;

    // 0x140b7fc2e: sub rcx, rsi
    rcx = v9088;

    // 0x140b7fc45: add r14, r8
    r14 = v9114;

    // 0x140b7fc48: add r14, rsi
    r14 = v9122;

    // 0x140b7fc56: add r14, rdx
    r14 = v9130;

    // 0x140b7fc6e: mov r11, qword ptr [rbp - 0x70]
    r11 = v2792;

    // 0x140b7fc72: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3471;

    // 0x140b7fc79: sub rdx, r11
    rdx = t169;

    // 0x140b7fc7c: sub rdx, rcx
    rdx = t170;

    // 0x140b7fc7f: mov rsi, rdx
    rsi = v9195;

    // 0x140b7fc8c: add rdx, rsi
    rdx = t171;

    // 0x140b7fc8f: mov r9, qword ptr [rbp - 0x40]
    r9 = v7731;

    // 0x140b7fc93: or r9, qword ptr [rbp - 0x28]
    r9 = v7992;

    // 0x140b7fc97: mov rsi, r9
    rsi = v9217;

    // 0x140b7fca1: imul rsi, rdx
    rsi = v9207;

    // 0x140b7fca5: mov rdi, qword ptr [rbp - 0x118]
    rdi = v2818;

    // 0x140b7fcaf: sub rdi, rsi
    rdi = t172;

    // 0x140b7fcb2: mov r8, rdi
    r8 = v9251;

    // 0x140b7fcbf: add rdi, r8
    rdi = t173;

    // 0x140b7fcc7: sub rdx, rsi
    rdx = t174;

    // 0x140b7fcca: sub rdx, rdi
    rdx = v9275;

    // 0x140b7fccd: or rax, rbx
    rax = v9075;

    // 0x140b7fcd7: mov r12, qword ptr [rbp - 0x50]
    r12 = v8823;

    // 0x140b7fcdb: mov r8, r12
    r8 = v9309;

    // 0x140b7fcde: mov r10, qword ptr [rbp - 0x78]
    r10 = v8184;

    // 0x140b7fce2: or r8, r10
    r8 = v9313;

    // 0x140b7fce5: or r8, rax
    r8 = v9315;

    // 0x140b7fce8: imul r8, rdx
    r8 = v9283;

    // 0x140b7fcef: add rcx, rsi
    rcx = t175;

    // 0x140b7fcf2: add rcx, rdi
    rcx = v9341;

    // 0x140b7fcff: add rax, rcx
    rax = t176;

    // 0x140b7fd02: add rax, r8
    rax = t177;

    // 0x140b7fd18: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3343;

    // 0x140b7fd21: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3484;

    // 0x140b7fd28: mov rax, qword ptr [rbp - 0xb8]
    rax = v6506;

    // 0x140b7fd2f: sub rcx, rax
    rcx = t178;

    // 0x140b7fd38: imul rdx, rcx
    rdx = v9408;

    // 0x140b7fd3c: add rdx, rax
    rdx = t179;

    // 0x140b7fd3f: mov r10, rdx
    r10 = v9434;

    // 0x140b7fd4e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6825;

    // 0x140b7fd52: and ecx, eax
    rcx = t180;

    // 0x140b7fd54: movzx eax, byte ptr [rbp - 0xd8]
    rax = t181;

    // 0x140b7fd5b: or rax, rcx
    rax = t182;

    // 0x140b7fd68: imul r11, rax
    r11 = t183;

    // 0x140b7fd76: mov rsi, r13
    rsi = v8616;

    // 0x140b7fd79: xor rsi, rdi
    rsi = v9484;

    // 0x140b7fd80: mov rdx, rsi
    rdx = v9495;

    // 0x140b7fd87: mov rax, rsi
    rax = v9495;

    // 0x140b7fda2: xor r13, r8
    r13 = v9535;

    // 0x140b7fda9: mov rdx, r13
    rdx = v9544;

    // 0x140b7fdb0: mov rsi, r13
    rsi = v9544;

    // 0x140b7fdc9: mov rdi, rsi
    rdi = v9588;

    // 0x140b7fdeb: mov r14, rdi
    r14 = v9594;

    // 0x140b7fdf4: imul r9, qword ptr [rbp - 0x120]
    r9 = t184;

    // 0x140b7fdfc: mov ecx, r9d
    rcx = t185;

    // 0x140b7fdff: or cl, dl
    rcx = t186;

    // 0x140b7fe01: lea edi, [r9 + rdx]
    rdi = t187;

    // 0x140b7fe05: mov r8d, edi
    r8 = t187;

    // 0x140b7fe08: sub dil, cl
    rdi = t188;

    // 0x140b7fe0b: sub r11, r10
    r11 = t189;

    // 0x140b7fe16: mov r10, r9
    r10 = v9639;

    // 0x140b7fe19: mov ecx, r10d
    rcx = t190;

    // 0x140b7fe1c: and cl, 0x1f
    rcx = t191;

    // 0x140b7fe1f: and r8b, 0x1f
    r8 = t192;

    // 0x140b7fe28: shr r10d, 5
    r10 = t193;

    // 0x140b7fe2c: mov r9d, r10d
    r9 = t193;

    // 0x140b7fe2f: or r9b, bl
    r9 = t194;

    // 0x140b7fe35: adc r10b, bl
    r10 = t195;

    // 0x140b7fe38: and dil, 0x1f
    rdi = t196;

    // 0x140b7fe3f: sbb r10b, r9b
    r10 = t197;

    // 0x140b7fe42: shl r10b, 5
    r10 = t198;

    // 0x140b7fe46: or r10b, dil
    r10 = t199;

    // 0x140b7fe6f: mov r8, r14
    r8 = v9622;

    // 0x140b7fe78: mov r14, qword ptr [rbp - 0x98]
    r14 = v4854;

    // 0x140b7fea5: mov r15, r8
    r15 = v9826;

    // 0x140b7fef0: mov r8, rsi
    r8 = v9816;

    // 0x140b7ff21: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4921;

    // 0x140b7ff9e: add r14, rsi
    r14 = v10271;

    // 0x140b7ffa5: add r14, rdx
    r14 = v10282;

    // 0x140b7ffc4: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3271;

    // 0x140b80125: mov r8, qword ptr [rbp - 0x80]
    r8 = v9826;

    // 0x140b80169: mov rcx, r8
    rcx = v10887;

    // 0x140b8024d: mov rax, qword ptr [rbp - 0x88]
    rax = v10880;

    // 0x140b8027a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7278;

    // 0x140b80281: mov r15, qword ptr [rbp - 0xf8]
    r15 = v7207;

    // 0x140b80321: mov r8, qword ptr [rbp - 0xd8]
    r8 = v9910;

    // 0x140b80343: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9870;

    // 0x140b8037a: mov rax, qword ptr [rbp - 0xf0]
    rax = v9155;

    // 0x140b8038e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9780;

    // 0x140b80395: shr r8d, cl
    r8 = t200;

    // 0x140b80398: mov rsi, r8
    rsi = v11865;

    // 0x140b8039b: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2673;

    // 0x140b803a5: mov rax, qword ptr [rbp - 0x118]
    rax = v9367;

    // 0x140b803b0: mov rax, qword ptr [rbp - 0xc8]
    rax = v6491;

    // 0x140b803b7: lea ecx, [r8 + rax]
    rcx = t201;

    // 0x140b803c0: mov edx, ecx
    rdx = t201;

    // 0x140b803c2: sub cl, al
    rcx = t202;

    // 0x140b803c4: mov ebx, esi
    rbx = t200;

    // 0x140b803c6: shr bl, 4
    rbx = t203;

    // 0x140b803c9: and bl, byte ptr [rbp - 5]
    rbx = t204;

    // 0x140b803cc: mov edi, esi
    rdi = t200;

    // 0x140b803ce: and dil, 0x1f
    rdi = t205;

    // 0x140b803d2: and dl, 0x1f
    rdx = t206;

    // 0x140b803d5: shr r8b, 5
    r8 = t207;

    // 0x140b803dc: adc r8b, byte ptr [rbp - 6]
    r8 = t208;

    // 0x140b803e0: and cl, 0x1f
    rcx = t209;

    // 0x140b803e5: sbb r8b, bl
    r8 = t208;

    // 0x140b803e8: shl r8b, 5
    r8 = t210;

    // 0x140b803ec: or r8b, cl
    r8 = t211;

    // 0x140b803f4: and esi, eax
    rsi = t212;

    // 0x140b803f6: movzx ecx, r8b
    rcx = t213;

    // 0x140b803fa: or rcx, rsi
    rcx = t214;

    // 0x140b80407: imul rdx, rcx
    rdx = t215;

    // 0x140b80415: imul r11, qword ptr [rbp - 0x148]
    r11 = t216;

    // 0x140b8041d: mov rax, qword ptr [rbp - 0x128]
    rax = v9434;

    // 0x140b80424: sub r11, rax
    r11 = t217;

    // 0x140b80427: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9674;

    // 0x140b8042b: lea rcx, [rax + rsi]
    rcx = v12055;

    // 0x140b8042f: sub r11, rsi
    r11 = v12057;

    // 0x140b80432: sub rdx, rcx
    rdx = t218;

    // 0x140b8043a: add rcx, rdx
    rcx = v12067;

    // 0x140b8043d: sub r11, rdx
    r11 = v12069;

    // 0x140b80445: add r11, rcx
    r11 = v12089;

    // 0x140b80452: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3497;

    // 0x140b80459: imul rbx, rax
    rbx = t219;

    // 0x140b80465: add rbx, rax
    rbx = v12119;

    // 0x140b80472: mov rax, qword ptr [rbp - 0x68]
    rax = v3271;

    // 0x140b80479: mov rdi, qword ptr [rbp - 0x160]
    rdi = v2835;

    // 0x140b80483: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3523;

    // 0x140b8048a: lea r9, [rdi + rdx]
    r9 = t220;

    // 0x140b80498: lea r13, [r9 + rdx]
    r13 = t221;

    // 0x140b8049c: imul r13, qword ptr [rbp - 0xc0]
    r13 = v12164;

    // 0x140b804b4: sub r14, r13
    r14 = t222;

    // 0x140b804c1: add r10, r14
    r10 = t223;

    // 0x140b804c4: mov r14, qword ptr [rbp - 0x1a0]
    r14 = v4919;

    // 0x140b804cb: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4921;

    // 0x140b804d2: add r14, r8
    r14 = v12207;

    // 0x140b804d5: mov rax, qword ptr [rbp - 0x1a8]
    rax = v4899;

    // 0x140b804dc: add rax, rax
    rax = v12217;

    // 0x140b804df: mov r15, r14
    r15 = v12209;

    // 0x140b804e2: mov r12, r14
    r12 = v12209;

    // 0x140b804e5: sub r15, rax
    r15 = v12227;

    // 0x140b804ed: sub rdx, r10
    rdx = v12162;

    // 0x140b804f0: add r9, rdx
    r9 = t224;

    // 0x140b804f3: sub r9, r13
    r9 = t225;

    // 0x140b804f6: imul r9, qword ptr [rbp - 0x78]
    r9 = v12259;

    // 0x140b804fb: sub rdi, r13
    rdi = t226;

    // 0x140b80520: or r15, r14
    r15 = v12312;

    // 0x140b80531: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10091;

    // 0x140b80538: add r8, rsi
    r8 = v12341;

    // 0x140b8053b: mov rax, qword ptr [rbp - 0xb8]
    rax = v10111;

    // 0x140b80542: add rax, rax
    rax = v12351;

    // 0x140b80545: mov r15, r8
    r15 = v12343;

    // 0x140b80548: sub r15, rax
    r15 = v12361;

    // 0x140b8054b: add rdi, rdx
    rdi = t227;

    // 0x140b8054e: sub rdi, r9
    rdi = t228;

    // 0x140b80551: add r14, rdi
    r14 = v12379;

    // 0x140b80563: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2673;

    // 0x140b8058d: or r15, r12
    r15 = v12465;

    // 0x140b8059e: sub rdi, r14
    rdi = v12379;

    // 0x140b805a1: add rdi, r11
    rdi = v12485;

    // 0x140b805ae: imul r11, qword ptr [rbp - 0x150]
    r11 = t229;

    // 0x140b805b6: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x140b805bd: add rdx, r11
    rdx = t230;

    // 0x140b805c0: sub rdx, rcx
    rdx = t231;

    // 0x140b805c6: sub rdx, r13
    rdx = t232;

    // 0x140b805c9: add rcx, r13
    rcx = t233;

    // 0x140b805cc: add rcx, r10
    rcx = v12549;

    // 0x140b805cf: sub rdx, r9
    rdx = t234;

    // 0x140b805d2: add rcx, r9
    rcx = t235;

    // 0x140b805d5: sub rdx, r14
    rdx = v12565;

    // 0x140b805d8: add rcx, r14
    rcx = v12573;

    // 0x140b805e0: sub rdx, rdi
    rdx = v12581;

    // 0x140b805e3: add rcx, rdi
    rcx = v12589;

    // 0x140b805f0: add rdi, rcx
    rdi = t236;

    // 0x140b805f8: add rdi, rdx
    rdi = v12619;

    // 0x140b80602: mov r14, rsi
    r14 = v12416;

    // 0x140b80605: mov r10, qword ptr [rbp - 0x160]
    r10 = v2835;

    // 0x140b8061d: mov r11, qword ptr [rbp - 0x168]
    r11 = v2794;

    // 0x140b80636: add rcx, rdi
    rcx = v12672;

    // 0x140b8064c: add rdx, r10
    rdx = v12654;

    // 0x140b8064f: sub rdx, rcx
    rdx = v12692;

    // 0x140b80655: mov r8, rdx
    r8 = v12708;

    // 0x140b80658: imul r8, qword ptr [rbp - 0x28]
    r8 = v12716;

    // 0x140b8065d: mov rax, qword ptr [rbp - 0x190]
    rax = v6115;

    // 0x140b80664: sub rax, rcx
    rax = v12722;

    // 0x140b8066a: add r10, r11
    r10 = v12654;

    // 0x140b8066d: mov r15, qword ptr [rbp - 0x60]
    r15 = v8162;

    // 0x140b80675: lea r9, [r8 + rax]
    r9 = v12718;

    // 0x140b8067c: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8184;

    // 0x140b80684: sub r10, rcx
    r10 = v12740;

    // 0x140b8068a: sub r10, rax
    r10 = v12778;

    // 0x140b8068d: mov rsi, rax
    rsi = v12750;

    // 0x140b80690: sub r10, rdx
    r10 = v12786;

    // 0x140b80693: mov r11, r10
    r11 = v12796;

    // 0x140b806a3: mov rax, qword ptr [rbp - 0x138]
    rax = v6179;

    // 0x140b806aa: add rax, rdi
    rax = v12672;

    // 0x140b806ad: sub rax, rcx
    rax = v12818;

    // 0x140b806b3: sub rax, rsi
    rax = v12834;

    // 0x140b806b6: add rcx, qword ptr [rbp - 0x198]
    rcx = v6150;

    // 0x140b806c0: sub rax, rdx
    rax = v12842;

    // 0x140b806c3: add rcx, rdx
    rcx = v12766;

    // 0x140b806c6: mov r12, qword ptr [rbp - 0x50]
    r12 = v8823;

    // 0x140b806ce: sub rax, r10
    rax = v12866;

    // 0x140b806d1: add rcx, r10
    rcx = v12884;

    // 0x140b806d4: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9291;

    // 0x140b806df: add rcx, rax
    rcx = v12906;

    // 0x140b806f3: mov rax, qword ptr [rbp - 0x68]
    rax = v3271;

    // 0x140b806fa: mov r11, qword ptr [rbp - 0x158]
    r11 = v3549;

    // 0x140b80701: sub r11, r8
    r11 = t237;

    // 0x140b8070e: lea r10, [r11 + rcx]
    r10 = t238;

    // 0x140b80712: imul r10, qword ptr [rbp - 0xc0]
    r10 = v12952;

    // 0x140b80727: lea rdi, [r8 + r10]
    rdi = t239;

    // 0x140b8072b: sub r9, rdi
    r9 = t240;

    // 0x140b80738: add rdx, r9
    rdx = t241;

    // 0x140b80745: imul r9, qword ptr [rbp - 0xd0]
    r9 = t242;

    // 0x140b80751: sub rcx, rdx
    rcx = v12950;

    // 0x140b80754: add r11, rcx
    r11 = t243;

    // 0x140b8075a: sub r11, r10
    r11 = t244;

    // 0x140b8075d: sub rcx, r10
    rcx = t245;

    // 0x140b80760: add r9, rcx
    r9 = t246;

    // 0x140b80763: add rcx, qword ptr [rbp - 0x120]
    rcx = t247;

    // 0x140b8076a: add rdx, rdi
    rdx = v12967;

    // 0x140b8076d: imul r11, rbx
    r11 = v13021;

    // 0x140b80771: sub r9, r11
    r9 = t248;

    // 0x140b80774: sub rcx, r11
    rcx = t249;

    // 0x140b80777: add rdx, r11
    rdx = t250;

    // 0x140b8077e: sub rcx, r9
    rcx = v13073;

    // 0x140b80781: add rdx, r9
    rdx = v13081;

    // 0x140b8078e: add rdi, rdx
    rdi = t251;

    // 0x140b80795: add rdi, rcx
    rdi = v13111;

    // 0x140b807be: sub rdx, rcx
    rdx = v13156;

    // 0x140b807c5: add rdx, rcx
    rdx = v13152;

    // 0x140b807c8: mov rax, qword ptr [rbp - 0x100]
    rax = v9022;

    // 0x140b807cf: sub rax, rdx
    rax = v13178;

    // 0x140b807e4: add rcx, rdx
    rcx = v13170;

    // 0x140b807f1: sub rdx, rcx
    rdx = v13210;

    // 0x140b807f9: add rcx, qword ptr [rbp - 0x170]
    rcx = v3458;

    // 0x140b8080d: add rdi, rdx
    rdi = v13234;

    // 0x140b80821: mov rax, qword ptr [rbp - 0x40]
    rax = v7731;

    // 0x140b80841: lea rdi, [r8 + rdx]
    rdi = v13275;

    // 0x140b80845: imul rdi, qword ptr [rbp - 0x28]
    rdi = v13277;

    // 0x140b8085e: sub r8, r9
    r8 = v13283;

    // 0x140b80868: sub r8, rdx
    r8 = v13305;

    // 0x140b8087c: sub r8, rax
    r8 = v13325;

    // 0x140b80890: add rcx, qword ptr [rbp - 0x178]
    rcx = v3510;

    // 0x140b8089a: add rcx, r9
    rcx = v13377;

    // 0x140b8089d: add rcx, rdx
    rcx = v13385;

    // 0x140b808a0: add rcx, rax
    rcx = v13393;

    // 0x140b808a3: add rcx, r10
    rcx = v13401;

    // 0x140b808b7: mov r12, r14
    r12 = v12650;

    // 0x140b808c1: pop rbp
    rbp = v2057;

    // 0x140a93c15: mov rbp, rsp
    rbp = v13450;

    // 0x140a93c18: sub rsp, 0x3f0
    rsp = 0x7fff001fea40;

    // 0x140a93c1f: mov rax, qword ptr [r12]
    rax = v11843;

    // 0x140a93c2a: mov rax, qword ptr [r12 + 8]
    rax = v11887;

    // 0x140a93c36: mov r8, qword ptr [r12 + 0x198]
    r8 = v13242;

    // 0x140a93c50: mov r14, rdx
    r14 = v13517;

    // 0x140a93c86: mov rdi, rdx
    rdi = v13577;

    // 0x140a93c89: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140a93ca8: mov rcx, rdx
    rcx = v13594;

    // 0x140a93cab: mov rbx, rdx
    rbx = v13594;

    // 0x140a93cc3: mov r11, rdi
    r11 = v13579;

    // 0x140a93ccd: imul rdx, rcx
    rdx = v13616;

    // 0x140a93cd1: mov rsi, rcx
    rsi = v13646;

    // 0x140a93cf2: mov rcx, qword ptr [r12 + 0x30]
    rcx = v12109;

    // 0x140a93d0a: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a93d16: mov rcx, qword ptr [r12 + 0x88]
    rcx = v12129;

    // 0x140a93d25: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140a93d34: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v12631;

    // 0x140a93d43: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v12910;

    // 0x140a93d52: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140a93d5e: mov ecx, dword ptr [r12 + 0x100]
    rcx = t252;

    // 0x140a93d7c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140a93d9a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140a93da9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140a93dd6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v13123;

    // 0x140a93e0d: movdqu xmm0, xmmword ptr [rcx + rax]
    zmm0 = 0x0;

    // 0x140a93e1f: mov rcx, rbx
    rcx = v13604;

    // 0x140a93e32: imul rdx, rsi
    rdx = v13969;

    // 0x140a93e36: mov rdi, rsi
    rdi = v13652;

    // 0x140a93e7b: imul rdx, r14
    rdx = v14042;

    // 0x140a93e86: mov rcx, rbx
    rcx = v13604;

    // 0x140a93ea2: imul rsi, r11
    rsi = v14085;

    // 0x140a93eca: mov rcx, rbx
    rcx = v13604;

    // 0x140a93edd: imul rdx, rdi
    rdx = v14157;

    // 0x140a93ef1: movdqu xmm1, xmmword ptr [rcx + rax]
    zmm1 = 0x0;

    // 0x140a93f00: mov r14, r8
    r14 = v13498;

    // 0x140a93f11: mov rcx, r9
    rcx = v13581;

    // 0x140a93f2e: pshufd xmm2, xmm0, 0xee
    zmm2 = 0x0;

    // 0x140a93f33: pshufd xmm3, xmm1, 0xee
    zmm3 = 0x0;

    // 0x140a93f4c: mov rax, rsi
    rax = v14200;

    // 0x140a93f5b: mov rax, rcx
    rax = v14297;

    // 0x140a93f5e: mov r11, rcx
    r11 = v14297;

    // 0x140a93f71: mov rcx, rax
    rcx = v14321;

    // 0x140a93f74: mov r13, rax
    r13 = v14321;

    // 0x140a93f7d: mov rdx, rcx
    rdx = v14327;

    // 0x140a93f87: mov rcx, r15
    rcx = v14345;

    // 0x140a93f9a: mov rcx, r9
    rcx = v14367;

    // 0x140a93fa3: mov rdi, rdx
    rdi = v14378;

    // 0x140a93faf: mov rdx, r11
    rdx = v14301;

    // 0x140a93fbd: mov rsi, r13
    rsi = v14325;

    // 0x140a93fc4: mov rdx, r15
    rdx = v14345;

    // 0x140a93fd2: mov rdx, r9
    rdx = v14367;

    // 0x140a9400f: mov rcx, r15
    rcx = v14345;

    // 0x140a94016: mov rdx, r11
    rdx = v14301;

    // 0x140a94040: mov rax, r15
    rax = v14345;

    // 0x140a94047: mov rcx, r11
    rcx = v14301;

    // 0x140a9407e: mov rsi, r13
    rsi = v14325;

    // 0x140a94091: mov r8, rdx
    r8 = v14812;

    // 0x140a940b3: mov rdx, r11
    rdx = v14301;

    // 0x140a940c6: mov rcx, r15
    rcx = v14345;

    // 0x140a94116: mov r8, qword ptr [rbp - 0x98]
    r8 = v14123;

    // 0x140a94144: mov r11, r10
    r11 = v14012;

    // 0x140a94177: mov rcx, rdi
    rcx = v15104;

    // 0x140a94188: mov rdi, rcx
    rdi = v15218;

    // 0x140a9418b: mov rdx, rcx
    rdx = v15218;

    // 0x140a9418e: xor rdi, rsi
    rdi = v15225;

    // 0x140a94195: mov rax, rdi
    rax = v15238;

    // 0x140a941a7: mov r10, rdi
    r10 = v15238;

    // 0x140a941c6: mov rdi, rdx
    rdi = v15229;

    // 0x140a941c9: xor rdi, rsi
    rdi = v15299;

    // 0x140a941d0: mov rax, rdi
    rax = v15310;

    // 0x140a941d7: mov r9, rdi
    r9 = v15310;

    // 0x140a94220: mov rdi, rdx
    rdi = v15229;

    // 0x140a9422a: xor rdi, rsi
    rdi = v15405;

    // 0x140a94231: mov rax, rdi
    rax = v15427;

    // 0x140a94238: mov r9, rdi
    r9 = v15427;

    // 0x140a9428b: xor rdx, r9
    rdx = v15537;

    // 0x140a94292: mov rax, rdx
    rax = v15546;

    // 0x140a94299: mov rdi, rdx
    rdi = v15546;

    // 0x140a942a4: shr rdi, cl
    rdi = v15563;

    // 0x140a942e6: mov r14, qword ptr [rbp - 0x98]
    r14 = v14123;

    // 0x140a942f7: mov r10, r11
    r10 = v15128;

    // 0x140a943b5: mov r12, qword ptr [rbp - 0x18]
    r12 = v14367;

    // 0x140a943b9: mov rax, r12
    rax = v15996;

    // 0x140a943c0: mov r9, qword ptr [rbp - 0x70]
    r9 = v14325;

    // 0x140a943c4: mov r13, r9
    r13 = v16007;

    // 0x140a943d5: mov r8, rcx
    r8 = v16028;

    // 0x140a943eb: mov rcx, r15
    rcx = v14345;

    // 0x140a943f5: mov rax, r15
    rax = v14345;

    // 0x140a943ff: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14301;

    // 0x140a94403: mov rdi, rsi
    rdi = v16097;

    // 0x140a94415: mov r10, r12
    r10 = v15996;

    // 0x140a94420: mov r14, r9
    r14 = v16007;

    // 0x140a94423: mov r15, r9
    r15 = v16007;

    // 0x140a9446a: mov r9, r8
    r9 = v16250;

    // 0x140a944c1: mov r9, r15
    r9 = v16148;

    // 0x140a944cf: mov rax, rcx
    rax = v16423;

    // 0x140a944d2: mov r8, rcx
    r8 = v16423;

    // 0x140a944e0: or rdx, rax
    rdx = v16440;

    // 0x140a944e3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v14345;

    // 0x140a944ef: mov r15, qword ptr [rbp - 0x60]
    r15 = v14301;

    // 0x140a94506: mov r11, r12
    r11 = v15996;

    // 0x140a94554: or rdx, r10
    rdx = v16596;

    // 0x140a94557: mov r10, r11
    r10 = v16507;

    // 0x140a9455a: mov r14, r11
    r14 = v16507;

    // 0x140a94561: mov r13, r9
    r13 = v16404;

    // 0x140a94564: mov r11, r9
    r11 = v16404;

    // 0x140a94575: mov r10, r9
    r10 = v16651;

    // 0x140a94589: or rdx, r10
    rdx = v16655;

    // 0x140a94596: mov r10, r14
    r10 = v16621;

    // 0x140a9459d: mov r14, r11
    r14 = v16632;

    // 0x140a945a7: mov r13, rdi
    r13 = v16454;

    // 0x140a945e3: or rdx, r10
    rdx = v16787;

    // 0x140a945e6: mov r8, rdx
    r8 = v16803;

    // 0x140a945fb: mov r10, rdx
    r10 = v16826;

    // 0x140a94616: or r8, r10
    r8 = v16841;

    // 0x140a94634: mov rdx, qword ptr [rbp - 0x88]
    rdx = v14939;

    // 0x140a9465f: or r8, rdx
    r8 = v16948;

    // 0x140a94669: mov rdx, r9
    rdx = v16979;

    // 0x140a9467d: or r8, rdx
    r8 = v16983;

    // 0x140a946b6: or r8, rax
    r8 = v17084;

    // 0x140a946c3: mov rdi, r8
    rdi = v17100;

    // 0x140a946c6: xor rdi, rdx
    rdi = v17107;

    // 0x140a946cd: mov rax, rdi
    rax = v17118;

    // 0x140a946d4: mov rsi, rdi
    rsi = v17118;

    // 0x140a946f7: mov rdi, r8
    rdi = v17100;

    // 0x140a946fa: mov r9, r8
    r9 = v17100;

    // 0x140a94701: xor rdi, rdx
    rdi = v17164;

    // 0x140a94708: mov rax, rdi
    rax = v17188;

    // 0x140a9470f: mov r8, rdi
    r8 = v17188;

    // 0x140a9475a: mov rsi, r9
    rsi = v17168;

    // 0x140a9475d: xor rsi, rdx
    rsi = v17294;

    // 0x140a94764: mov rax, rsi
    rax = v17305;

    // 0x140a9476b: mov rdi, rsi
    rdi = v17305;

    // 0x140a947ac: mov rcx, r13
    rcx = v16726;

    // 0x140a947b3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v14301;

    // 0x140a947b7: mov rax, rdi
    rax = v17416;

    // 0x140a947c0: mov rsi, rcx
    rsi = v17427;

    // 0x140a947ce: mov rdx, r13
    rdx = v16726;

    // 0x140a947d5: mov rcx, rdi
    rcx = v17416;

    // 0x140a94802: mov rax, qword ptr [rbp - 0x18]
    rax = v14367;

    // 0x140a94812: mov r9, rdi
    r9 = v17416;

    // 0x140a94818: mov r8, qword ptr [rbp - 0x70]
    r8 = v14325;

    // 0x140a94890: mov rdi, qword ptr [rbp - 0x158]
    rdi = v14303;

    // 0x140a94897: mov rax, qword ptr [rbp - 0x128]
    rax = v14349;

    // 0x140a948bb: mov rsi, rdi
    rsi = v17775;

    // 0x140a948c8: mov rdi, qword ptr [rbp - 0x130]
    rdi = v14445;

    // 0x140a948fe: mov r9, qword ptr [rbp - 0x2b8]
    r9 = v15676;

    // 0x140a9490b: mov r14, qword ptr [rbp - 0x98]
    r14 = v14123;

    // 0x140a9497e: mov rdi, r8
    rdi = v17589;

    // 0x140a94985: mov r15, qword ptr [rbp - 0x18]
    r15 = v14367;

    // 0x140a94989: mov rsi, r15
    rsi = v18123;

    // 0x140a94999: mov rdi, rax
    rdi = v18144;

    // 0x140a949a7: or r10, rdi
    r10 = v18159;

    // 0x140a949b4: mov rdi, r8
    rdi = v17589;

    // 0x140a949bb: mov r9, r15
    r9 = v18123;

    // 0x140a949f6: or r10, rsi
    r10 = v18271;

    // 0x140a949ff: mov rdx, rax
    rdx = v18302;

    // 0x140a94a1a: or r10, rdx
    r10 = v18317;

    // 0x140a94a53: or r10, rax
    r10 = v18413;

    // 0x140a94a56: mov rsi, r8
    rsi = v17589;

    // 0x140a94a5b: mov rdi, r15
    rdi = v18123;

    // 0x140a94a64: mov rax, rcx
    rax = v18450;

    // 0x140a94a67: mov r8, rcx
    r8 = v18450;

    // 0x140a94a82: or r10, rax
    r10 = v18467;

    // 0x140a94a8c: mov r11, qword ptr [rbp - 0x60]
    r11 = v14301;

    // 0x140a94ad0: or r10, rdx
    r10 = v18599;

    // 0x140a94ad3: mov r8, r11
    r8 = v18507;

    // 0x140a94add: mov rdx, rsi
    rdx = v18632;

    // 0x140a94ae0: mov rdi, rsi
    rdi = v18632;

    // 0x140a94afb: or r10, rdx
    r10 = v18649;

    // 0x140a94afe: mov rdx, r11
    rdx = v18507;

    // 0x140a94b32: or r10, rax
    r10 = v18747;

    // 0x140a94b3f: mov rdi, r10
    rdi = v18763;

    // 0x140a94b42: xor rdi, rdx
    rdi = v18770;

    // 0x140a94b49: mov rax, rdi
    rax = v18781;

    // 0x140a94b50: mov rsi, rdi
    rsi = v18781;

    // 0x140a94b73: mov rdi, r10
    rdi = v18763;

    // 0x140a94b76: mov r11, r10
    r11 = v18763;

    // 0x140a94b79: xor rdi, rdx
    rdi = v18827;

    // 0x140a94b80: mov rax, rdi
    rax = v18840;

    // 0x140a94b87: mov r9, rdi
    r9 = v18840;

    // 0x140a94b9f: mov r10, r9
    r10 = v18880;

    // 0x140a94bc0: mov r9, rdx
    r9 = v18930;

    // 0x140a94bd1: mov rsi, r11
    rsi = v18831;

    // 0x140a94bdb: xor rsi, rdx
    rsi = v18945;

    // 0x140a94be2: mov rax, rsi
    rax = v18967;

    // 0x140a94be9: mov rdi, rsi
    rdi = v18967;

    // 0x140a94c37: mov rsi, qword ptr [rbp - 0x38]
    rsi = v17100;

    // 0x140a94c3b: xor rsi, rdx
    rsi = v19073;

    // 0x140a94c42: mov rax, rsi
    rax = v19084;

    // 0x140a94c49: mov rdi, rsi
    rdi = v19084;

    // 0x140a94c92: mov rsi, r11
    rsi = v18831;

    // 0x140a94c95: xor rsi, rdx
    rsi = v19179;

    // 0x140a94c9c: mov rax, rsi
    rax = v19190;

    // 0x140a94ca3: mov rdi, rsi
    rdi = v19190;

    // 0x140a94cfe: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14278;

    // 0x140a94d02: mov r8, qword ptr [rbp - 0x230]
    r8 = v14258;

    // 0x140a94d1e: mov rcx, qword ptr [rbp - 0x110]
    rcx = v14233;

    // 0x140a94d29: add rdx, rcx
    rdx = v19337;

    // 0x140a94d2c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v13517;

    // 0x140a94d33: imul rdx, rdi
    rdx = v19360;

    // 0x140a94d41: mov r10, qword ptr [rbp - 0x30]
    r10 = v13498;

    // 0x140a94d5b: mov r9, qword ptr [rbp - 0x20]
    r9 = v13581;

    // 0x140a94d5f: mov rcx, r8
    rcx = v19325;

    // 0x140a94d68: imul rsi, qword ptr [rbp - 0x50]
    rsi = v19403;

    // 0x140a94d70: mov rdx, rcx
    rdx = v19435;

    // 0x140a94d8e: mov r8, qword ptr [rbp - 0xe0]
    r8 = v13604;

    // 0x140a94d95: mov rcx, r8
    rcx = v19458;

    // 0x140a94da8: imul rdx, rdi
    rdx = v19472;

    // 0x140a94dc3: mov rcx, r8
    rcx = v19458;

    // 0x140a94dd6: imul rdx, rdi
    rdx = v19532;

    // 0x140a94df4: mov rcx, r8
    rcx = v19458;

    // 0x140a94e07: imul rdx, rdi
    rdx = v19592;

    // 0x140a94e25: mov rdx, qword ptr [rbp - 0x28]
    rdx = v13787;

    // 0x140a94e30: sub rdx, rdi
    rdx = t253;

    // 0x140a94e33: add rdx, rcx
    rdx = t254;

    // 0x140a94e40: add rcx, rdx
    rcx = t255;

    // 0x140a94e51: sub rdx, rcx
    rdx = v19676;

    // 0x140a94e54: add rcx, rdi
    rcx = v19642;

    // 0x140a94e5e: imul rdx, qword ptr [rbp - 0x40]
    rdx = v19684;

    // 0x140a94e78: imul rdi, qword ptr [rbp - 0x138]
    rdi = t256;

    // 0x140a94e8a: mov rax, rdi
    rax = v19730;

    // 0x140a94e8d: and rax, rcx
    rax = t257;

    // 0x140a94e94: mov r11, rsi
    r11 = v19447;

    // 0x140a94e97: mov r8, rsi
    r8 = v19447;

    // 0x140a94ea0: mov r10, rdi
    r10 = v19730;

    // 0x140a94ea3: sub r10, rsi
    r10 = v19775;

    // 0x140a94ead: mov rax, r10
    rax = v19777;

    // 0x140a94eb0: and rax, rcx
    rax = t258;

    // 0x140a94ec9: mov rax, rdx
    rax = v19818;

    // 0x140a94ed6: mov r12, rdx
    r12 = v19818;

    // 0x140a94edf: mov rsi, rcx
    rsi = v19734;

    // 0x140a94ee2: sub r10, rdx
    r10 = t259;

    // 0x140a94ef1: mov r15, qword ptr [rbp - 0x2a8]
    r15 = v13774;

    // 0x140a94f09: mov rcx, r15
    rcx = v19882;

    // 0x140a94f13: lea r14, [r10 + r13]
    r14 = v19861;

    // 0x140a94f17: and r10, rsi
    r10 = t260;

    // 0x140a94f1a: and r14, rsi
    r14 = t261;

    // 0x140a94f1d: shr rdi, 0x26
    rdi = t262;

    // 0x140a94f25: mov r9, r11
    r9 = v19937;

    // 0x140a94f2f: mov rax, rdx
    rax = v19818;

    // 0x140a94f36: mov rdx, rax
    rdx = v19959;

    // 0x140a94f45: seta sil
    rsi = t263;

    // 0x140a94f49: mov rax, r15
    rax = v19882;

    // 0x140a94f66: mov r15, rax
    r15 = v19998;

    // 0x140a94f86: mov rcx, qword ptr [rbp - 0x28]
    rcx = v19798;

    // 0x140a94f8e: adc r15d, edi
    r15 = t264;

    // 0x140a94f94: adc r15d, esi
    r15 = t265;

    // 0x140a94f9b: adc r15d, -1
    r15 = t266;

    // 0x140a94f9f: sub r15d, eax
    r15 = t267;

    // 0x140a94fa2: shl r15, 0x26
    r15 = t268;

    // 0x140a94fa6: or r15, r14
    r15 = t269;

    // 0x140a94fb3: mov rsi, r15
    rsi = v20159;

    // 0x140a94fb6: xor rsi, rdx
    rsi = t270;

    // 0x140a94fb9: imul rsi, rdx
    rsi = t271;

    // 0x140a94fbd: mov rax, rsi
    rax = v20177;

    // 0x140a94fc0: shr rax, 0x3c
    rax = t272;

    // 0x140a94fc4: mov r9, rsi
    r9 = v20177;

    // 0x140a94fcc: shr r9, cl
    r9 = t273;

    // 0x140a94fcf: mov ecx, eax
    rcx = t274;

    // 0x140a94fd1: shr r9, cl
    r9 = t275;

    // 0x140a94fde: mov r8, r15
    r8 = v20159;

    // 0x140a94fe1: xor r8, rdi
    r8 = t276;

    // 0x140a94fe4: imul r8, rdi
    r8 = t277;

    // 0x140a94fe8: mov rax, r8
    rax = v20224;

    // 0x140a94feb: shr rax, 0x3c
    rax = t278;

    // 0x140a94fef: mov r10, r8
    r10 = v20224;

    // 0x140a94ff7: shr r10, cl
    r10 = t279;

    // 0x140a94ffa: mov ecx, eax
    rcx = t280;

    // 0x140a94ffc: shr r10, cl
    r10 = t281;

    // 0x140a94fff: xor r9, rsi
    r9 = t282;

    // 0x140a95002: imul r9, rdx
    r9 = t283;

    // 0x140a95006: xor r10, r8
    r10 = t284;

    // 0x140a95009: imul r10, rdi
    r10 = t285;

    // 0x140a9500d: xor r10, r9
    r10 = t286;

    // 0x140a9501c: xor rax, r10
    rax = t287;

    // 0x140a95026: sete cl
    rcx = t288;

    // 0x140a95029: mov ebx, ecx
    rbx = t289;

    // 0x140a95042: mov rsi, r15
    rsi = v20159;

    // 0x140a95045: xor rsi, rdx
    rsi = t290;

    // 0x140a95048: imul rsi, rdx
    rsi = t291;

    // 0x140a9504c: mov rax, rsi
    rax = v20350;

    // 0x140a9504f: shr rax, 0x3c
    rax = t292;

    // 0x140a95053: mov rdi, rsi
    rdi = v20350;

    // 0x140a95059: shr rdi, cl
    rdi = t293;

    // 0x140a9505c: mov ecx, eax
    rcx = t294;

    // 0x140a9505e: shr rdi, cl
    rdi = t295;

    // 0x140a95061: xor rdi, rsi
    rdi = t296;

    // 0x140a95064: imul rdi, rdx
    rdi = t297;

    // 0x140a9506f: xor rdi, r9
    rdi = t298;

    // 0x140a9507e: xor rax, rdi
    rax = t299;

    // 0x140a95088: sete cl
    rcx = t300;

    // 0x140a9508b: mov r8d, ecx
    r8 = t301;

    // 0x140a95098: mov rsi, r15
    rsi = v20159;

    // 0x140a9509b: xor rsi, rdx
    rsi = t302;

    // 0x140a9509e: imul rsi, rdx
    rsi = t303;

    // 0x140a950a2: mov rax, rsi
    rax = v20456;

    // 0x140a950a5: shr rax, 0x3c
    rax = t304;

    // 0x140a950a9: mov rdi, rsi
    rdi = v20456;

    // 0x140a950b2: shr rdi, cl
    rdi = t305;

    // 0x140a950b5: mov ecx, eax
    rcx = t306;

    // 0x140a950b7: shr rdi, cl
    rdi = t307;

    // 0x140a950ba: xor rdi, rsi
    rdi = t308;

    // 0x140a950bd: imul rdi, rdx
    rdi = t309;

    // 0x140a950c1: xor rdi, r9
    rdi = t310;

    // 0x140a950d0: xor rax, rdi
    rax = t311;

    // 0x140a950da: sete cl
    rcx = t312;

    // 0x140a950dd: mov esi, ecx
    rsi = t313;

    // 0x140a950ef: mov rdi, qword ptr [rbp - 0x30]
    rdi = v13498;

    // 0x140a950f6: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13581;

    // 0x140a95114: mov r9d, ebx
    r9 = t289;

    // 0x140a95117: and r9b, sil
    r9 = t314;

    // 0x140a9511a: mov ecx, r9d
    rcx = t315;

    // 0x140a9511d: and cl, r8b
    rcx = t316;

    // 0x140a95123: mov r11d, r8d
    r11 = t301;

    // 0x140a9512d: imul rax, qword ptr [rbp - 0x50]
    rax = v20582;

    // 0x140a9514a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v13866;

    // 0x140a95151: mov rax, rcx
    rax = v20657;

    // 0x140a9515e: and rax, rdx
    rax = t317;

    // 0x140a95168: lea r10, [rcx + 0x10]
    r10 = t318;

    // 0x140a9516c: and r10, rdx
    r10 = t319;

    // 0x140a9516f: mov r13, rcx
    r13 = v20657;

    // 0x140a95172: shr r13, 0x26
    r13 = t320;

    // 0x140a95180: adc r13d, 0
    r13 = t321;

    // 0x140a95184: mov rax, qword ptr [rbp - 0x170]
    rax = v17071;

    // 0x140a95194: mov rcx, rax
    rcx = v20736;

    // 0x140a95197: mov rax, qword ptr [rbp - 0x250]
    rax = v15073;

    // 0x140a951c1: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v18632;

    // 0x140a951d4: mov rcx, qword ptr [rbp - 0x130]
    rcx = v18734;

    // 0x140a951e7: mov rdx, qword ptr [rbp - 0x2e0]
    rdx = v18302;

    // 0x140a951fa: mov rcx, qword ptr [rbp - 0x140]
    rcx = v18400;

    // 0x140a95217: mov rbx, rax
    rbx = v20893;

    // 0x140a9521a: xor rbx, rdx
    rbx = v20900;

    // 0x140a95221: mov rsi, rbx
    rsi = v20911;

    // 0x140a9522a: mov rcx, rbx
    rcx = v20911;

    // 0x140a9523e: mov r8, rax
    r8 = v20893;

    // 0x140a95241: xor r8, rdi
    r8 = v20942;

    // 0x140a95248: mov r14, r8
    r14 = v20953;

    // 0x140a95251: mov rcx, r8
    rcx = v20953;

    // 0x140a95258: shr r14, cl
    r14 = v20961;

    // 0x140a9525b: movzx r9d, r9b
    r9 = t322;

    // 0x140a9525f: shl r13, 0x26
    r13 = t323;

    // 0x140a95263: or r13, r10
    r13 = t324;

    // 0x140a9527b: sub rcx, r13
    rcx = t325;

    // 0x140a95285: and r9d, r11d
    r9 = t326;

    // 0x140a952af: mov r8, rax
    r8 = v20893;

    // 0x140a952b2: xor r8, rdx
    r8 = v21090;

    // 0x140a952b9: mov rbx, r8
    rbx = v21101;

    // 0x140a952c2: mov rcx, r8
    rcx = v21101;

    // 0x140a952f4: xor rax, rdx
    rax = v21169;

    // 0x140a952fb: mov rbx, rax
    rbx = v21178;

    // 0x140a95304: mov rcx, rax
    rcx = v21178;

    // 0x140a9530e: or r10, rdi
    r10 = v21167;

    // 0x140a9532f: mov rax, qword ptr [rbp - 0x1c8]
    rax = v16774;

    // 0x140a95349: mov r9, qword ptr [rbp - 0x1f8]
    r9 = v15854;

    // 0x140a95385: mov rax, qword ptr [rbp - 0x2e8]
    rax = v18450;

    // 0x140a9539a: mov rax, qword ptr [rbp - 0x68]
    rax = v18586;

    // 0x140a953ac: mov rax, qword ptr [rbp - 0x300]
    rax = v17787;

    // 0x140a953b7: or r9, rax
    r9 = v21409;

    // 0x140a953ba: mov rax, qword ptr [rbp - 0x158]
    rax = v17889;

    // 0x140a953d2: or r9, rax
    r9 = v21425;

    // 0x140a953d5: mov rax, qword ptr [rbp - 0x1e8]
    rax = v16250;

    // 0x140a953ed: or r9, rax
    r9 = v21450;

    // 0x140a953f0: mov rax, qword ptr [rbp - 0x2c0]
    rax = v16359;

    // 0x140a95408: or r9, rax
    r9 = v21475;

    // 0x140a9540b: mov rax, qword ptr [rbp - 0x1d8]
    rax = v16423;

    // 0x140a95423: or r9, rax
    r9 = v21500;

    // 0x140a95426: mov rax, qword ptr [rbp - 0x2b0]
    rax = v16583;

    // 0x140a9543e: or r9, rax
    r9 = v21525;

    // 0x140a95441: mov rcx, qword ptr [rbp - 0x2f8]
    rcx = v17957;

    // 0x140a95459: or r9, rcx
    r9 = v21550;

    // 0x140a9545c: mov rax, qword ptr [rbp - 0x118]
    rax = v18078;

    // 0x140a95474: or r9, rax
    r9 = v21575;

    // 0x140a95481: mov r14, r9
    r14 = v21591;

    // 0x140a95484: xor r14, rbx
    r14 = v21598;

    // 0x140a9548b: mov rax, r14
    rax = v21609;

    // 0x140a95497: mov rcx, r14
    rcx = v21609;

    // 0x140a954ab: mov r15, r9
    r15 = v21591;

    // 0x140a954ae: xor r15, rsi
    r15 = v21642;

    // 0x140a954b5: mov rdi, r15
    rdi = v21653;

    // 0x140a954be: mov rcx, r15
    rcx = v21653;

    // 0x140a95557: mov rax, qword ptr [rbp - 0x308]
    rax = v18144;

    // 0x140a95574: mov rax, qword ptr [rbp - 0x128]
    rax = v18258;

    // 0x140a95581: mov rax, qword ptr [rbp - 0x1e0]
    rax = v16826;

    // 0x140a9558c: or r10, rax
    r10 = v21912;

    // 0x140a9559c: mov rax, qword ptr [rbp - 0x160]
    rax = v16935;

    // 0x140a955a7: or r10, rax
    r10 = v21937;

    // 0x140a955aa: mov rax, qword ptr [rbp - 0x208]
    rax = v16028;

    // 0x140a955c2: or r10, rax
    r10 = v21953;

    // 0x140a955d2: mov rax, qword ptr [rbp - 0x150]
    rax = v16202;

    // 0x140a955dd: or r10, rax
    r10 = v21987;

    // 0x140a955e0: mov rax, qword ptr [rbp - 0xd0]
    rax = v14812;

    // 0x140a955ee: or r10, rax
    r10 = v22003;

    // 0x140a955fe: mov rax, qword ptr [rbp - 0x148]
    rax = v15009;

    // 0x140a95609: or r10, rax
    r10 = v22035;

    // 0x140a95621: or r10, rax
    r10 = v22051;

    // 0x140a95639: or r10, rax
    r10 = v22085;

    // 0x140a95646: mov r12, r10
    r12 = v22092;

    // 0x140a95649: xor r12, rbx
    r12 = v22099;

    // 0x140a95650: mov rdx, r12
    rdx = v22110;

    // 0x140a95659: mov rcx, r12
    rcx = v22110;

    // 0x140a9566d: mov rax, r10
    rax = v22092;

    // 0x140a95670: xor rax, rsi
    rax = v22141;

    // 0x140a95677: mov r15, rax
    r15 = v22152;

    // 0x140a95680: mov rcx, rax
    rcx = v22152;

    // 0x140a9568a: or r14, r8
    r14 = v21737;

    // 0x140a956bc: mov rsi, r9
    rsi = v21591;

    // 0x140a956bf: xor rsi, rax
    rsi = v22238;

    // 0x140a956c6: mov rbx, rsi
    rbx = v22249;

    // 0x140a956cf: mov rcx, rsi
    rcx = v22249;

    // 0x140a95704: mov rsi, r10
    rsi = v22092;

    // 0x140a95707: xor rsi, rax
    rsi = v22324;

    // 0x140a9570e: mov rbx, rsi
    rbx = v22335;

    // 0x140a95717: mov rcx, rsi
    rcx = v22335;

    // 0x140a95721: or r14, r8
    r14 = v22322;

    // 0x140a9574c: xor r10, rax
    r10 = v22410;

    // 0x140a95753: mov rsi, r10
    rsi = v22419;

    // 0x140a9575c: mov rcx, r10
    rcx = v22419;

    // 0x140a95791: xor r9, rax
    r9 = v22494;

    // 0x140a95798: mov rdx, r9
    rdx = v22503;

    // 0x140a957a1: mov rcx, r9
    rcx = v22503;

    // 0x140a957ab: or r8, r12
    r8 = v22492;

    // 0x140a957d6: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v19447;

    // 0x140a957dd: mov rax, rdx
    rax = v22580;

    // 0x140a957e0: xor rax, r10
    rax = v22578;

    // 0x140a957e7: mov r15, qword ptr [rbp - 0x30]
    r15 = v13498;

    // 0x140a957f2: add r11b, 0x7a
    r11 = 0x6905dd20;

    // 0x140a957f6: mov r12, rax
    r12 = v22591;

    // 0x140a957ff: mov rcx, rax
    rcx = v22591;

    // 0x140a95813: mov r14, rdx
    r14 = v22580;

    // 0x140a95816: mov rdi, rdx
    rdi = v22580;

    // 0x140a95819: xor r14, rbx
    r14 = v22641;

    // 0x140a95820: mov rsi, r14
    rsi = v22654;

    // 0x140a95829: mov rcx, r14
    rcx = v22654;

    // 0x140a95836: or r9, qword ptr [rbp - 0x170]
    r9 = t327;

    // 0x140a95841: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13581;

    // 0x140a95845: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20639;

    // 0x140a95853: sub r13, rcx
    r13 = t328;

    // 0x140a95860: add r8, r13
    r8 = t329;

    // 0x140a95863: mov rcx, qword ptr [rbp - 0x178]
    rcx = v21026;

    // 0x140a9586a: imul rcx, r9
    rcx = t330;

    // 0x140a9586e: add r8, rcx
    r8 = t331;

    // 0x140a9587b: xor r9, r15
    r9 = 0x9a2cbfb0579f52a5;

    // 0x140a9587e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v14278;

    // 0x140a958a7: imul r8, qword ptr [rbp - 0x90]
    r8 = v22757;

    // 0x140a958c9: mov rbx, rdi
    rbx = v22645;

    // 0x140a958d7: xor rdi, rax
    rdi = v22848;

    // 0x140a958de: mov r10, rdi
    r10 = v22865;

    // 0x140a958e7: mov rcx, rdi
    rcx = v22865;

    // 0x140a95912: mov rdi, rbx
    rdi = v22850;

    // 0x140a9591e: xor rdi, rax
    rdi = v22924;

    // 0x140a95925: mov r10, rdi
    r10 = v22941;

    // 0x140a9592e: mov rcx, rdi
    rcx = v22941;

    // 0x140a95942: mov r14, qword ptr [rbp - 0xb0]
    r14 = v13722;

    // 0x140a95949: mov r12, qword ptr [rbp - 0x70]
    r12 = v19492;

    // 0x140a9595b: mov r14, qword ptr [rbp - 0x188]
    r14 = v19552;

    // 0x140a95970: mov rbx, qword ptr [rbp - 0x98]
    rbx = v14123;

    // 0x140a95977: mov r14, qword ptr [rbp - 0x180]
    r14 = v19612;

    // 0x140a95982: mov cl, byte ptr [rbp - 0x18]
    rcx = t332;

    // 0x140a95985: mov rbx, qword ptr [rbp - 0x318]
    rbx = v19692;

    // 0x140a9598c: mov r14, qword ptr [rbp - 0x310]
    r14 = v19711;

    // 0x140a959a1: and dl, r15b
    rdx = 0xfffffffffffffc01;

    // 0x140a959ba: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v20622;

    // 0x140a959c1: mov eax, dword ptr [rcx + rax]
    rax = 0x0;

    // 0x140a959cd: movabs r13, 0xe8b349544ca9cdad
    r13 = 0xe8b349544ca9cdad;

    // 0x140a959d7: mov r12, rax
    r12 = v23073;

    // 0x140a959da: xor r12, r13
    r12 = v23084;

    // 0x140a959dd: imul r12, r13
    r12 = 0x6d9ee647eba886e9;

    // 0x140a959e1: mov r10, r12
    r10 = v23095;

    // 0x140a959ea: mov rcx, r12
    rcx = v23095;

    // 0x140a959fe: mov rsi, rax
    rsi = v23073;

    // 0x140a95a01: xor rsi, rdi
    rsi = v23126;

    // 0x140a95a08: mov r14, rsi
    r14 = v23137;

    // 0x140a95a11: mov rcx, rsi
    rcx = v23137;

    // 0x140a95a22: imul r10, r13
    r10 = 0xf840f8696d3f4b0;

    // 0x140a95a2d: and r15d, ebx
    r15 = 0x1;

    // 0x140a95a40: movabs rsi, 0x566717223b1d265d
    rsi = 0x566717223b1d265d;

    // 0x140a95a4a: mov rdi, rax
    rdi = v23073;

    // 0x140a95a4d: sete bl
    rbx = 0x0;

    // 0x140a95a50: xor rdi, rsi
    rdi = v23216;

    // 0x140a95a53: imul rdi, rsi
    rdi = 0x591f59b494d1bdc9;

    // 0x140a95a57: mov r14, rdi
    r14 = v23229;

    // 0x140a95a64: mov rcx, rdi
    rcx = v23229;

    // 0x140a95a75: xor r14, r10
    r14 = 0xe09e0c23a9fe90c4;

    // 0x140a95a78: movabs rcx, 0x5fd8be62db408766
    rcx = 0x5fd8be62db408766;

    // 0x140457474: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x74;
    *(uint64_t*)0x7fff001fee38 = 0x140457479;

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

    // 0x140457483: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421351c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421351d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b7e857: push rbp
    *(uint8_t*)0x7fff001fee37 = t389;
    *(uint8_t*)0x7fff001fee36 = t390;
    *(uint8_t*)0x7fff001fee35 = t391;
    *(uint8_t*)0x7fff001fee34 = t392;
    *(uint8_t*)0x7fff001fee33 = t393;
    *(uint8_t*)0x7fff001fee32 = t394;
    *(uint8_t*)0x7fff001fee31 = t395;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b7e872: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v2794;

    // 0x140b7e897: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x140b7e89e: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v2835;

    // 0x140b7e939: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v2860;

    // 0x140b7e970: mov qword ptr [rbp - 0x100], rbx
    *(uint64_t*)0x7fff001fed30 = v2930;

    // 0x140b7e99a: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x140b7e9e7: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7e9f4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3227;

    // 0x140b7e9f8: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v3110;

    // 0x140b7ea13: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd9bc9a35dbd860c4;

    // 0x140b7ea1d: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3281;

    // 0x140b7ea2d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x101839aaa7245ba8;

    // 0x140b7ea34: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3313;

    // 0x140b7ea44: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x101839aaa7245ba7;

    // 0x140b7ea4b: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v3343;

    // 0x140b7ea60: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3360;

    // 0x140b7ea7b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3422;

    // 0x140b7ea86: mov qword ptr [rbp - 0x140], r12
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x140b7ea91: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v3458;

    // 0x140b7ea9d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t417;
    *(uint8_t*)0x7fff001fed76 = t418;
    *(uint8_t*)0x7fff001fed75 = t419;
    *(uint8_t*)0x7fff001fed74 = t420;
    *(uint8_t*)0x7fff001fed73 = t421;
    *(uint8_t*)0x7fff001fed72 = t422;
    *(uint8_t*)0x7fff001fed71 = t423;
    *(uint64_t*)0x7fff001fed70 = v3471;

    // 0x140b7eaa9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t424;
    *(uint8_t*)0x7fff001fecee = t425;
    *(uint8_t*)0x7fff001feced = t426;
    *(uint8_t*)0x7fff001fecec = t427;
    *(uint8_t*)0x7fff001feceb = t428;
    *(uint8_t*)0x7fff001fecea = t429;
    *(uint8_t*)0x7fff001fece9 = t430;
    *(uint64_t*)0x7fff001fece8 = v3484;

    // 0x140b7eab8: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t431;
    *(uint8_t*)0x7fff001fec86 = t432;
    *(uint8_t*)0x7fff001fec85 = t433;
    *(uint8_t*)0x7fff001fec84 = t434;
    *(uint8_t*)0x7fff001fec83 = t435;
    *(uint8_t*)0x7fff001fec82 = t436;
    *(uint8_t*)0x7fff001fec81 = t437;
    *(uint64_t*)0x7fff001fec80 = v3497;

    // 0x140b7eac7: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3510;

    // 0x140b7ead6: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t438;
    *(uint8_t*)0x7fff001fece6 = t439;
    *(uint8_t*)0x7fff001fece5 = t440;
    *(uint8_t*)0x7fff001fece4 = t441;
    *(uint8_t*)0x7fff001fece3 = t442;
    *(uint8_t*)0x7fff001fece2 = t443;
    *(uint8_t*)0x7fff001fece1 = t444;
    *(uint64_t*)0x7fff001fece0 = v3523;

    // 0x140b7eae5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t445;
    *(uint8_t*)0x7fff001fedde = t446;
    *(uint8_t*)0x7fff001feddd = t447;
    *(uint8_t*)0x7fff001feddc = t448;
    *(uint8_t*)0x7fff001feddb = t449;
    *(uint8_t*)0x7fff001fedda = t450;
    *(uint8_t*)0x7fff001fedd9 = t451;
    *(uint64_t*)0x7fff001fedd8 = v3536;

    // 0x140b7eaf1: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t452;
    *(uint8_t*)0x7fff001fecde = t453;
    *(uint8_t*)0x7fff001fecdd = t454;
    *(uint8_t*)0x7fff001fecdc = t455;
    *(uint8_t*)0x7fff001fecdb = t456;
    *(uint8_t*)0x7fff001fecda = t457;
    *(uint8_t*)0x7fff001fecd9 = t458;
    *(uint64_t*)0x7fff001fecd8 = v3549;

    // 0x140b7eb9e: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v3599;

    // 0x140b7ebd8: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3781;

    // 0x140b7ebe9: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v3694;

    // 0x140b7ec26: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3876;

    // 0x140b7ec44: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3914;

    // 0x140b7ec60: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3963;

    // 0x140b7ec67: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3934;

    // 0x140b7ec7f: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4005;

    // 0x140b7ec94: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3271;

    // 0x140b7ecaf: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4067;

    // 0x140b7ecd0: mov eax, esi
    *(bytes<0>*)<sym> = t459;

    // 0x140b7ecd2: shr eax, 0x13
    *(bytes<0>*)<sym> = t460;

    // 0x140b7ecda: mov ecx, esi
    *(bytes<0>*)<sym> = t459;

    // 0x140b7ecdc: and ecx, edi
    *(bytes<0>*)<sym> = t461;

    // 0x140b7ecde: lea edx, [rsi + 0x78001]
    *(bytes<0>*)<sym> = t462;

    // 0x140b7ece4: and edx, edi
    *(bytes<0>*)<sym> = t463;

    // 0x140b7ece6: cmp edx, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x140b7ecec: dec eax
    *(bytes<0>*)<sym> = t465;

    // 0x140b7ecee: shr eax, 0xc
    *(bytes<0>*)<sym> = t466;

    // 0x140b7ecf1: and eax, 1
    *(bytes<0>*)<sym> = t467;

    // 0x140b7ecf4: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t468;
    *(uint8_t*)0x7fff001fed16 = t469;
    *(uint8_t*)0x7fff001fed15 = t470;
    *(uint8_t*)0x7fff001fed14 = t471;
    *(uint8_t*)0x7fff001fed13 = t472;
    *(uint8_t*)0x7fff001fed12 = t473;
    *(uint8_t*)0x7fff001fed11 = t474;
    *(uint64_t*)0x7fff001fed10 = v4100;

    // 0x140b7ecfb: mov r13d, esi
    *(bytes<0>*)<sym> = t459;

    // 0x140b7ecfe: shr r13d, 0x1f
    *(bytes<0>*)<sym> = t475;

    // 0x140b7ed0b: mov r14d, esi
    *(bytes<0>*)<sym> = t459;

    // 0x140b7ed3d: mov ecx, esi
    *(bytes<0>*)<sym> = t476;

    // 0x140b7ed69: mov ecx, esi
    *(bytes<0>*)<sym> = t477;

    // 0x140b7ed89: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t478;
    *(uint8_t*)0x7fff001fed66 = t479;
    *(uint8_t*)0x7fff001fed65 = t480;
    *(uint8_t*)0x7fff001fed64 = t481;
    *(uint8_t*)0x7fff001fed63 = t472;
    *(uint8_t*)0x7fff001fed62 = t473;
    *(uint8_t*)0x7fff001fed61 = t474;
    *(uint64_t*)0x7fff001fed60 = v4218;

    // 0x140b7edae: mov ecx, esi
    *(bytes<0>*)<sym> = t482;

    // 0x140b7edfb: mov ecx, esi
    *(bytes<0>*)<sym> = t483;

    // 0x140b7ee3a: movzx eax, cl
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x140b7ee3d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t486;
    *(uint8_t*)0x7fff001fed96 = t487;
    *(uint8_t*)0x7fff001fed95 = t488;
    *(uint8_t*)0x7fff001fed94 = t489;
    *(uint8_t*)0x7fff001fed93 = t490;
    *(uint8_t*)0x7fff001fed92 = t491;
    *(uint8_t*)0x7fff001fed91 = t492;
    *(uint64_t*)0x7fff001fed90 = v4589;

    // 0x140b7ee58: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t493;
    *(uint8_t*)0x7fff001fed3e = t494;
    *(uint8_t*)0x7fff001fed3d = t495;
    *(uint8_t*)0x7fff001fed3c = t496;
    *(uint8_t*)0x7fff001fed3b = t497;
    *(uint8_t*)0x7fff001fed3a = t498;
    *(uint8_t*)0x7fff001fed39 = t499;
    *(uint64_t*)0x7fff001fed38 = v4608;

    // 0x140b7ef34: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4854;

    // 0x140b7ef49: mov qword ptr [rbp - 0x1a8], rdi
    *(uint64_t*)0x7fff001fec88 = v4899;

    // 0x140b7ef6e: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v4961;

    // 0x140b7ef8c: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v4921;

    // 0x140b7ef9d: mov qword ptr [rbp - 0x1a0], r8
    *(uint64_t*)0x7fff001fec90 = v4919;

    // 0x140b7efc1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7efc7: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7f02a: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7f079: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x4000;

    // 0x140b7f080: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x12293;

    // 0x140b7f0fa: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x935;

    // 0x140b7f102: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x22;

    // 0x140b7f114: mov qword ptr [rcx + r10], r12
    *(uint64_t*)0x7fff001fecb0 = v5410;

    // 0x140b7f131: cmp esi, r11d
    *(bytes<0>*)<sym> = 0x14000;

    // 0x140b7f16a: cmp eax, edx
    *(bytes<0>*)<sym> = 0x28100;

    // 0x140b7f170: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x174c0;

    // 0x140b7f198: cmp eax, ecx
    *(bytes<0>*)<sym> = 0xfffd4956;

    // 0x140b7f1a8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5884;

    // 0x140b7f1c6: mov dword ptr [rcx + r15], eax
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x140b7f26a: mov qword ptr [rbp - 0x188], rdx
    *(uint64_t*)0x7fff001feca8 = v6076;

    // 0x140b7f27e: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0xf1;
    *(uint8_t*)0x7fff001feca6 = 0x66;
    *(uint8_t*)0x7fff001feca5 = 0x19;
    *(uint8_t*)0x7fff001feca4 = 0xfe;
    *(uint64_t*)0x7fff001feca0 = v6115;

    // 0x140b7f29c: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0xe;
    *(uint8_t*)0x7fff001fec9e = 0x9a;
    *(uint8_t*)0x7fff001fec9d = 0x66;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v6150;

    // 0x140b7f2b8: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v6179;

    // 0x140b7f2e8: cmp rsi, rdx
    *(bytes<0>*)<sym> = v6209;

    // 0x140b7f2eb: adc r8d, edi
    *(bytes<0>*)<sym> = t500;

    // 0x140b7f2f8: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fecb0 = v6169;

    // 0x140b7f3ca: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6491;

    // 0x140b7f496: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v6506;

    // 0x140b7f4bc: cmp rcx, r9
    *(bytes<0>*)<sym> = t501;

    // 0x140b7f4bf: adc esi, 0
    *(bytes<0>*)<sym> = t502;

    // 0x140b7f4cc: mov qword ptr [rdi + rax], rdx
    *(uint64_t*)0x7fff001fecb0 = v6696;

    // 0x140b7f4fc: lea ecx, [rax*8]
    *(bytes<0>*)<sym> = t503;

    // 0x140b7f507: shr r15d, cl
    *(bytes<0>*)<sym> = t504;

    // 0x140b7f50a: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v6825;

    // 0x140b7f51d: lea ecx, [r15 + rsi]
    *(bytes<0>*)<sym> = t512;

    // 0x140b7f557: cmp dl, bl
    *(bytes<0>*)<sym> = t513;

    // 0x140b7f55f: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7f573: movzx edx, byte ptr [r10 + r14]
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x140b7f583: mov ecx, dword ptr [r9 + r14]
    *(bytes<0>*)<sym> = t516;

    // 0x140b7f587: lea esi, [rcx + rdx]
    *(bytes<0>*)<sym> = t517;

    // 0x140b7f58a: and edx, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x140b7f58c: add edx, edx
    *(bytes<0>*)<sym> = t519;

    // 0x140b7f590: sub esi, edx
    *(bytes<0>*)<sym> = t520;

    // 0x140b7f599: and edx, ebx
    *(bytes<0>*)<sym> = t521;

    // 0x140b7f59b: and edi, ebx
    *(bytes<0>*)<sym> = t522;

    // 0x140b7f59d: shr ecx, 0x13
    *(bytes<0>*)<sym> = t523;

    // 0x140b7f5a0: cmp edi, edx
    *(bytes<0>*)<sym> = t524;

    // 0x140b7f5a6: and esi, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x140b7f5a8: cmp edi, esi
    *(bytes<0>*)<sym> = t526;

    // 0x140b7f5ae: shl ecx, 0x13
    *(bytes<0>*)<sym> = t527;

    // 0x140b7f5b1: or ecx, esi
    *(bytes<0>*)<sym> = t528;

    // 0x140b7f5b6: mov dword ptr [r9 + r14], ecx
    *(uint8_t*)0x7fff001fed83 = t529;
    *(uint8_t*)0x7fff001fed82 = t530;
    *(uint8_t*)0x7fff001fed81 = t531;
    *(uint32_t*)0x7fff001fed80 = v7129;

    // 0x140b7f5fa: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v7207;

    // 0x140b7f606: and ecx, ebx
    *(bytes<0>*)<sym> = t532;

    // 0x140b7f608: lea edx, [rsi + 1]
    *(bytes<0>*)<sym> = t533;

    // 0x140b7f60b: and edx, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x140b7f60d: shr esi, 0x13
    *(bytes<0>*)<sym> = t535;

    // 0x140b7f610: cmp edx, ecx
    *(bytes<0>*)<sym> = t536;

    // 0x140b7f616: shl esi, 0x13
    *(bytes<0>*)<sym> = t537;

    // 0x140b7f619: or esi, edx
    *(bytes<0>*)<sym> = t538;

    // 0x140b7f61b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t539;
    *(uint8_t*)0x7fff001fed66 = t540;
    *(uint8_t*)0x7fff001fed65 = t541;
    *(uint8_t*)0x7fff001fed64 = t542;
    *(uint8_t*)0x7fff001fed63 = t543;
    *(uint8_t*)0x7fff001fed62 = t544;
    *(uint8_t*)0x7fff001fed61 = t545;
    *(uint64_t*)0x7fff001fed60 = v7278;

    // 0x140b7f765: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8529540a3b2413ba;

    // 0x140b7f7a8: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v7731;

    // 0x140b7f88e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7992;

    // 0x140b7f8b9: mov dword ptr [rbp - 0x90], eax
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x140b7f919: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8162;

    // 0x140b7f924: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v8184;

    // 0x140b7f966: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0xf5;
    *(uint8_t*)0x7fff001fed2e = 0x8;
    *(uint8_t*)0x7fff001fed2d = 0xc0;
    *(uint8_t*)0x7fff001fed2c = 0xe0;
    *(uint64_t*)0x7fff001fed28 = v8259;

    // 0x140b7f9b3: mov ecx, edx
    *(bytes<0>*)<sym> = t546;

    // 0x140b7f9e3: mov ecx, edx
    *(bytes<0>*)<sym> = t547;

    // 0x140b7fa23: mov ecx, edx
    *(bytes<0>*)<sym> = t548;

    // 0x140b7fa69: mov ecx, edx
    *(bytes<0>*)<sym> = t549;

    // 0x140b7fb52: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8823;

    // 0x140b7fbb3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7c6bf59681b62df9;

    // 0x140b7fbf8: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v9022;

    // 0x140b7fc27: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v9009;

    // 0x140b7fc52: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9138;

    // 0x140b7fc59: mov qword ptr [rbp - 0xf0], r14
    *(uint64_t*)0x7fff001fed40 = v9155;

    // 0x140b7fc9a: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v9217;

    // 0x140b7fcd0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9291;

    // 0x140b7fd05: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t550;
    *(uint8_t*)0x7fff001fed1e = t551;
    *(uint8_t*)0x7fff001fed1d = t552;
    *(uint8_t*)0x7fff001fed1c = t553;
    *(uint8_t*)0x7fff001fed1b = t554;
    *(uint8_t*)0x7fff001fed1a = t555;
    *(uint8_t*)0x7fff001fed19 = t556;
    *(uint64_t*)0x7fff001fed18 = v9367;

    // 0x140b7fd42: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t557;
    *(uint8_t*)0x7fff001fed0e = t558;
    *(uint8_t*)0x7fff001fed0d = t559;
    *(uint8_t*)0x7fff001fed0c = t560;
    *(uint8_t*)0x7fff001fed0b = t561;
    *(uint8_t*)0x7fff001fed0a = t562;
    *(uint8_t*)0x7fff001fed09 = t563;
    *(uint64_t*)0x7fff001fed08 = v9434;

    // 0x140b7fd52: and ecx, eax
    *(bytes<0>*)<sym> = t564;

    // 0x140b7fd54: movzx eax, byte ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t565;

    // 0x140b7fdfc: mov ecx, r9d
    *(bytes<0>*)<sym> = t566;

    // 0x140b7fe01: lea edi, [r9 + rdx]
    *(bytes<0>*)<sym> = t567;

    // 0x140b7fe12: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v9674;

    // 0x140b7fe19: mov ecx, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x140b7fe28: shr r10d, 5
    *(bytes<0>*)<sym> = t569;

    // 0x140b7fe32: cmp r8b, cl
    *(bytes<0>*)<sym> = t570;

    // 0x140b7fe3c: cmp r8b, dil
    *(bytes<0>*)<sym> = t571;

    // 0x140b7fe49: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t572;
    *(uint8_t*)0x7fff001feda6 = t573;
    *(uint8_t*)0x7fff001feda5 = t574;
    *(uint8_t*)0x7fff001feda4 = t575;
    *(uint8_t*)0x7fff001feda3 = t576;
    *(uint8_t*)0x7fff001feda2 = t577;
    *(uint8_t*)0x7fff001feda1 = t578;
    *(uint64_t*)0x7fff001feda0 = v9780;

    // 0x140b7fe9b: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v9870;

    // 0x140b7fea8: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v9826;

    // 0x140b7feb8: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9910;

    // 0x140b7feca: mov dword ptr [rbp - 0xe0], r8d
    *(uint32_t*)0x7fff001fed50 = 0x5c9a9;

    // 0x140b7ff00: cmp r11b, r14b
    *(bytes<0>*)<sym> = 0x1c;

    // 0x140b7ff0c: cmp dl, r11b
    *(bytes<0>*)<sym> = 0xf5;

    // 0x140b7ff15: cmp dl, r9b
    *(bytes<0>*)<sym> = 0xfd;

    // 0x140b7ff2e: mov qword ptr [rbp - 0x110], r14
    *(uint64_t*)0x7fff001fed20 = v10091;

    // 0x140b7ff3b: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v10111;

    // 0x140b7ff67: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7ff6d: cmp edx, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b7ffe9: mov dword ptr [rbp - 0x12c], r8d
    *(uint32_t*)0x7fff001fed04 = 0x28800000;

    // 0x140b80092: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b800b2: cmp esi, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b800fe: cmp ecx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b80137: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b80139: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v10880;

    // 0x140b80144: cmp edx, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b8018a: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x80000000;

    // 0x140b801ae: mov dword ptr [rbp - 0x14], edi
    *(uint32_t*)0x7fff001fee1c = 0x1d4000;

    // 0x140b801cd: mov dword ptr [rbp - 0x44], r14d
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x140b801f6: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140b80208: mov dword ptr [rbp - 0x18], r12d
    *(uint32_t*)0x7fff001fee18 = 0xcd79d5c4;

    // 0x140b8020f: mov dword ptr [rbp - 0x1c], edx
    *(uint32_t*)0x7fff001fee14 = 0xcd79d5c4;

    // 0x140b8022a: mov dword ptr [rbp - 4], r11d
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x140b80244: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b8024a: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x140b8026d: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x452;

    // 0x140b80274: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x196e9;

    // 0x140b8028f: mov dword ptr [r15 + r13], edx
    *(uint8_t*)0x7fff001fed83 = t543;
    *(uint8_t*)0x7fff001fed82 = t544;
    *(uint8_t*)0x7fff001fed81 = t545;
    *(uint32_t*)0x7fff001fed80 = v7277;

    // 0x140b802d8: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b80309: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b80310: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b80363: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x49dc0;

    // 0x140b8038a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee22 = 0xd9;
    *(uint8_t*)0x7fff001fee21 = 0x50;
    *(uint64_t*)0x7fff001fee20 = v11843;

    // 0x140b80395: shr r8d, cl
    *(bytes<0>*)<sym> = t579;

    // 0x140b803a2: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = 0x2;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0x89;
    *(uint8_t*)0x7fff001fee44 = 0x9f;
    *(uint8_t*)0x7fff001fee43 = 0x67;
    *(uint8_t*)0x7fff001fee42 = 0xd9;
    *(uint8_t*)0x7fff001fee41 = 0x50;
    *(uint64_t*)0x7fff001fee40 = v11843;

    // 0x140b803ac: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v11887;

    // 0x140b803b7: lea ecx, [r8 + rax]
    *(bytes<0>*)<sym> = t587;

    // 0x140b803d9: cmp dl, dil
    *(bytes<0>*)<sym> = t588;

    // 0x140b803e3: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b803f4: and esi, eax
    *(bytes<0>*)<sym> = t589;

    // 0x140b803f6: movzx ecx, r8b
    *(bytes<0>*)<sym> = t590;
    *(bytes<0>*)<sym> = t591;

    // 0x140b80501: cmp r8, r12
    *(bytes<0>*)<sym> = v12207;

    // 0x140b80508: cmp r12, r15
    *(bytes<0>*)<sym> = v12229;

    // 0x140b8055c: cmp rsi, r8
    *(bytes<0>*)<sym> = v12341;

    // 0x140b8056a: mov qword ptr [rsi + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t592;
    *(uint8_t*)0x7fff001fee76 = t593;
    *(uint8_t*)0x7fff001fee75 = t594;
    *(uint8_t*)0x7fff001fee74 = t595;
    *(uint8_t*)0x7fff001fee73 = t596;
    *(uint8_t*)0x7fff001fee72 = t597;
    *(uint8_t*)0x7fff001fee71 = t598;
    *(uint64_t*)0x7fff001fee70 = v12109;

    // 0x140b8056e: cmp r8, r15
    *(bytes<0>*)<sym> = v12343;

    // 0x140b80575: mov qword ptr [rsi + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t599;
    *(uint8_t*)0x7fff001feece = t600;
    *(uint8_t*)0x7fff001feecd = t601;
    *(uint8_t*)0x7fff001feecc = t602;
    *(uint8_t*)0x7fff001feecb = t603;
    *(uint8_t*)0x7fff001feeca = t604;
    *(uint8_t*)0x7fff001feec9 = t605;
    *(uint64_t*)0x7fff001feec8 = v12129;

    // 0x140b805fb: mov qword ptr [rsi + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t606;
    *(uint8_t*)0x7fff001fef2e = t607;
    *(uint8_t*)0x7fff001fef2d = t608;
    *(uint8_t*)0x7fff001fef2c = t609;
    *(uint8_t*)0x7fff001fef2b = t610;
    *(uint8_t*)0x7fff001fef2a = t611;
    *(uint8_t*)0x7fff001fef29 = t612;
    *(uint64_t*)0x7fff001fef28 = v12631;

    // 0x140b806e2: mov qword ptr [r14 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12910;

    // 0x140b80798: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t613;
    *(uint8_t*)0x7fff001fefb6 = t614;
    *(uint8_t*)0x7fff001fefb5 = t615;
    *(uint8_t*)0x7fff001fefb4 = t616;
    *(uint8_t*)0x7fff001fefb3 = t617;
    *(uint8_t*)0x7fff001fefb2 = t618;
    *(uint8_t*)0x7fff001fefb1 = t619;
    *(uint64_t*)0x7fff001fefb0 = v13123;

    // 0x140b80810: mov qword ptr [r14 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0xf7;
    *(uint8_t*)0x7fff001fefde = 0x32;
    *(uint8_t*)0x7fff001fefdd = 0xa9;
    *(uint8_t*)0x7fff001fefdc = 0xa9;
    *(uint8_t*)0x7fff001fefdb = 0x69;
    *(uint8_t*)0x7fff001fefda = 0x5;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v13242;

    // 0x140a93c14: push rbp
    *(uint8_t*)0x7fff001fee37 = t620;
    *(uint8_t*)0x7fff001fee36 = t621;
    *(uint8_t*)0x7fff001fee35 = t622;
    *(uint8_t*)0x7fff001fee34 = t623;
    *(uint8_t*)0x7fff001fee33 = t624;
    *(uint8_t*)0x7fff001fee32 = t625;
    *(uint8_t*)0x7fff001fee31 = t626;
    *(uint64_t*)0x7fff001fee30 = v13445;

    // 0x140a93c23: mov qword ptr [rbp - 0x2d0], rax
    *(uint8_t*)0x7fff001feb67 = 0x2;
    *(uint8_t*)0x7fff001feb66 = 0xb8;
    *(uint8_t*)0x7fff001feb65 = 0x89;
    *(uint8_t*)0x7fff001feb64 = 0x9f;
    *(uint8_t*)0x7fff001feb63 = 0x67;
    *(uint8_t*)0x7fff001feb62 = 0xd9;
    *(uint8_t*)0x7fff001feb61 = 0x50;
    *(uint64_t*)0x7fff001feb60 = v13472;

    // 0x140a93c2f: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = t627;
    *(uint8_t*)0x7fff001febee = t628;
    *(uint8_t*)0x7fff001febed = t629;
    *(uint8_t*)0x7fff001febec = t630;
    *(uint8_t*)0x7fff001febeb = t631;
    *(uint8_t*)0x7fff001febea = t632;
    *(uint8_t*)0x7fff001febe9 = t633;
    *(uint64_t*)0x7fff001febe8 = v13485;

    // 0x140a93c4a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb9af0e83337b2e76;

    // 0x140a93c53: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13517;

    // 0x140a93c66: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb9af0e83337b2e75;

    // 0x140a93c6e: mov dword ptr [rbp - 0x288], edx
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x140a93c80: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1dca24a279fbb2fe;

    // 0x140a93cc6: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13579;

    // 0x140a93cdf: mov qword ptr [rbp - 0x380], rcx
    *(uint8_t*)0x7fff001feab7 = 0x0;
    *(uint8_t*)0x7fff001feab6 = 0x0;
    *(uint8_t*)0x7fff001feab5 = 0x0;
    *(uint8_t*)0x7fff001feab4 = 0x0;
    *(uint8_t*)0x7fff001feab3 = 0x0;
    *(uint8_t*)0x7fff001feab2 = 0x0;
    *(uint8_t*)0x7fff001feab1 = 0x0;
    *(uint64_t*)0x7fff001feab0 = v13670;

    // 0x140a93ceb: mov qword ptr [rbp - 0x378], rcx
    *(uint8_t*)0x7fff001feabf = 0x0;
    *(uint8_t*)0x7fff001feabe = 0x0;
    *(uint8_t*)0x7fff001feabd = 0x0;
    *(uint8_t*)0x7fff001feabc = 0x0;
    *(uint8_t*)0x7fff001feabb = 0x0;
    *(uint8_t*)0x7fff001feaba = 0x0;
    *(uint8_t*)0x7fff001feab9 = 0x0;
    *(uint64_t*)0x7fff001feab8 = v13683;

    // 0x140a93cf7: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t634;
    *(uint8_t*)0x7fff001febde = t635;
    *(uint8_t*)0x7fff001febdd = t636;
    *(uint8_t*)0x7fff001febdc = t637;
    *(uint8_t*)0x7fff001febdb = t638;
    *(uint8_t*)0x7fff001febda = t639;
    *(uint8_t*)0x7fff001febd9 = t640;
    *(uint64_t*)0x7fff001febd8 = v13696;

    // 0x140a93d03: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v13709;

    // 0x140a93d0f: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t641;
    *(uint8_t*)0x7fff001fed86 = t642;
    *(uint8_t*)0x7fff001fed85 = t643;
    *(uint8_t*)0x7fff001fed84 = t644;
    *(uint8_t*)0x7fff001fed83 = t645;
    *(uint8_t*)0x7fff001fed82 = t646;
    *(uint8_t*)0x7fff001fed81 = t647;
    *(uint64_t*)0x7fff001fed80 = v13722;

    // 0x140a93d1e: mov qword ptr [rbp - 0x398], rcx
    *(uint8_t*)0x7fff001fea9f = t648;
    *(uint8_t*)0x7fff001fea9e = t649;
    *(uint8_t*)0x7fff001fea9d = t650;
    *(uint8_t*)0x7fff001fea9c = t651;
    *(uint8_t*)0x7fff001fea9b = t652;
    *(uint8_t*)0x7fff001fea9a = t653;
    *(uint8_t*)0x7fff001fea99 = t654;
    *(uint64_t*)0x7fff001fea98 = v13735;

    // 0x140a93d2d: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x1;
    *(uint8_t*)0x7fff001feb6b = 0x40;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x3d;
    *(uint64_t*)0x7fff001feb68 = v13748;

    // 0x140a93d3c: mov qword ptr [rbp - 0x390], rcx
    *(uint8_t*)0x7fff001feaa7 = t655;
    *(uint8_t*)0x7fff001feaa6 = t656;
    *(uint8_t*)0x7fff001feaa5 = t657;
    *(uint8_t*)0x7fff001feaa4 = t658;
    *(uint8_t*)0x7fff001feaa3 = t659;
    *(uint8_t*)0x7fff001feaa2 = t660;
    *(uint8_t*)0x7fff001feaa1 = t661;
    *(uint64_t*)0x7fff001feaa0 = v13761;

    // 0x140a93d4b: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v13774;

    // 0x140a93d5a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t662;
    *(uint8_t*)0x7fff001fee0e = t663;
    *(uint8_t*)0x7fff001fee0d = t664;
    *(uint8_t*)0x7fff001fee0c = t665;
    *(uint8_t*)0x7fff001fee0b = t666;
    *(uint8_t*)0x7fff001fee0a = t667;
    *(uint8_t*)0x7fff001fee09 = t668;
    *(uint64_t*)0x7fff001fee08 = v13787;

    // 0x140a93d5e: mov ecx, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t669;

    // 0x140a93d66: mov qword ptr [rbp - 0x388], rcx
    *(uint8_t*)0x7fff001feaaf = t670;
    *(uint8_t*)0x7fff001feaae = t671;
    *(uint8_t*)0x7fff001feaad = t672;
    *(uint8_t*)0x7fff001feaac = t673;
    *(uint8_t*)0x7fff001feaab = t386;
    *(uint8_t*)0x7fff001feaaa = t387;
    *(uint8_t*)0x7fff001feaa9 = t388;
    *(uint64_t*)0x7fff001feaa8 = v13801;

    // 0x140a93d75: mov qword ptr [rbp - 0x3a0], rcx
    *(uint8_t*)0x7fff001fea97 = 0x0;
    *(uint8_t*)0x7fff001fea96 = 0x0;
    *(uint8_t*)0x7fff001fea95 = 0x0;
    *(uint8_t*)0x7fff001fea94 = 0x0;
    *(uint8_t*)0x7fff001fea93 = 0x0;
    *(uint8_t*)0x7fff001fea92 = 0x0;
    *(uint8_t*)0x7fff001fea91 = 0x0;
    *(uint64_t*)0x7fff001fea90 = v13814;

    // 0x140a93d84: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = t674;
    *(uint8_t*)0x7fff001fec16 = t675;
    *(uint8_t*)0x7fff001fec15 = t676;
    *(uint8_t*)0x7fff001fec14 = t677;
    *(uint8_t*)0x7fff001fec13 = t678;
    *(uint8_t*)0x7fff001fec12 = t679;
    *(uint8_t*)0x7fff001fec11 = t680;
    *(uint64_t*)0x7fff001fec10 = v13827;

    // 0x140a93d93: mov qword ptr [rbp - 0x3a8], rcx
    *(uint8_t*)0x7fff001fea8f = 0x0;
    *(uint8_t*)0x7fff001fea8e = 0x0;
    *(uint8_t*)0x7fff001fea8d = 0x0;
    *(uint8_t*)0x7fff001fea8c = 0x0;
    *(uint8_t*)0x7fff001fea8b = 0x0;
    *(uint8_t*)0x7fff001fea8a = 0x0;
    *(uint8_t*)0x7fff001fea89 = 0x0;
    *(uint64_t*)0x7fff001fea88 = v13840;

    // 0x140a93da2: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t681;
    *(uint8_t*)0x7fff001fecfe = t682;
    *(uint8_t*)0x7fff001fecfd = t683;
    *(uint8_t*)0x7fff001fecfc = t684;
    *(uint8_t*)0x7fff001fecfb = t685;
    *(uint8_t*)0x7fff001fecfa = t686;
    *(uint8_t*)0x7fff001fecf9 = t687;
    *(uint64_t*)0x7fff001fecf8 = v13853;

    // 0x140a93db1: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t688;
    *(uint8_t*)0x7fff001fed4e = t689;
    *(uint8_t*)0x7fff001fed4d = t690;
    *(uint8_t*)0x7fff001fed4c = t691;
    *(uint8_t*)0x7fff001fed4b = t692;
    *(uint8_t*)0x7fff001fed4a = t693;
    *(uint8_t*)0x7fff001fed49 = t694;
    *(uint64_t*)0x7fff001fed48 = v13866;

    // 0x140a93dc0: mov qword ptr [rbp - 0x3d0], rcx
    *(uint8_t*)0x7fff001fea67 = 0x0;
    *(uint8_t*)0x7fff001fea66 = 0x0;
    *(uint8_t*)0x7fff001fea65 = 0x0;
    *(uint8_t*)0x7fff001fea64 = 0x0;
    *(uint8_t*)0x7fff001fea63 = 0x0;
    *(uint8_t*)0x7fff001fea62 = 0x0;
    *(uint8_t*)0x7fff001fea61 = 0x0;
    *(uint64_t*)0x7fff001fea60 = v13879;

    // 0x140a93dcf: mov qword ptr [rbp - 0x3c8], rcx
    *(uint8_t*)0x7fff001fea6f = 0x0;
    *(uint8_t*)0x7fff001fea6e = 0x0;
    *(uint8_t*)0x7fff001fea6d = 0x0;
    *(uint8_t*)0x7fff001fea6c = 0x0;
    *(uint8_t*)0x7fff001fea6b = 0x0;
    *(uint8_t*)0x7fff001fea6a = 0x0;
    *(uint8_t*)0x7fff001fea69 = 0x0;
    *(uint64_t*)0x7fff001fea68 = v13892;

    // 0x140a93dde: mov qword ptr [rbp - 0x3d8], rcx
    *(uint8_t*)0x7fff001fea5f = t695;
    *(uint8_t*)0x7fff001fea5e = t696;
    *(uint8_t*)0x7fff001fea5d = t697;
    *(uint8_t*)0x7fff001fea5c = t698;
    *(uint8_t*)0x7fff001fea5b = t699;
    *(uint8_t*)0x7fff001fea5a = t700;
    *(uint8_t*)0x7fff001fea59 = t701;
    *(uint64_t*)0x7fff001fea58 = v13905;

    // 0x140a93ded: mov qword ptr [rbp - 0x3e8], rcx
    *(uint8_t*)0x7fff001fea4f = 0x0;
    *(uint8_t*)0x7fff001fea4e = 0x0;
    *(uint8_t*)0x7fff001fea4d = 0x0;
    *(uint8_t*)0x7fff001fea4c = 0x0;
    *(uint8_t*)0x7fff001fea4b = 0x0;
    *(uint8_t*)0x7fff001fea4a = 0x0;
    *(uint8_t*)0x7fff001fea49 = 0x0;
    *(uint64_t*)0x7fff001fea48 = v13918;

    // 0x140a93dfc: mov qword ptr [rbp - 0x3e0], rcx
    *(uint8_t*)0x7fff001fea57 = 0x0;
    *(uint8_t*)0x7fff001fea56 = 0x0;
    *(uint8_t*)0x7fff001fea55 = 0x0;
    *(uint8_t*)0x7fff001fea54 = 0x0;
    *(uint8_t*)0x7fff001fea53 = 0x0;
    *(uint8_t*)0x7fff001fea52 = 0x0;
    *(uint8_t*)0x7fff001fea51 = 0x0;
    *(uint64_t*)0x7fff001fea50 = v13931;

    // 0x140a93e39: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13652;

    // 0x140a93e7f: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0xff;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xfb;
    *(uint64_t*)0x7fff001fed50 = v13604;

    // 0x140a93eb6: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14123;

    // 0x140a93f0d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v13581;

    // 0x140a93f27: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v14233;

    // 0x140a93f45: mov qword ptr [rbp - 0x230], rax
    *(uint64_t*)0x7fff001fec00 = v14258;

    // 0x140a93f52: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xff;
    *(uint8_t*)0x7fff001fedee = 0xff;
    *(uint8_t*)0x7fff001feded = 0xff;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0xff;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xfc;
    *(uint64_t*)0x7fff001fede8 = v14278;

    // 0x140a93f65: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v14303;

    // 0x140a93f8e: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v14349;

    // 0x140a93fa6: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v14378;

    // 0x140a93fb6: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v14416;

    // 0x140a93fcb: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v14445;

    // 0x140a93fd9: mov qword ptr [rbp - 0x3c0], r12
    *(uint8_t*)0x7fff001fea77 = 0x0;
    *(uint8_t*)0x7fff001fea76 = 0x0;
    *(uint8_t*)0x7fff001fea75 = 0x7f;
    *(uint8_t*)0x7fff001fea74 = 0xff;
    *(uint8_t*)0x7fff001fea73 = 0x0;
    *(uint8_t*)0x7fff001fea72 = 0x1f;
    *(uint8_t*)0x7fff001fea71 = 0xee;
    *(uint64_t*)0x7fff001fea70 = v13435;

    // 0x140a93fe3: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0xf7;
    *(uint8_t*)0x7fff001fee06 = 0x32;
    *(uint8_t*)0x7fff001fee05 = 0xa9;
    *(uint8_t*)0x7fff001fee04 = 0xa9;
    *(uint8_t*)0x7fff001fee03 = 0x69;
    *(uint8_t*)0x7fff001fee02 = 0x5;
    *(uint8_t*)0x7fff001fee01 = 0xdd;
    *(uint64_t*)0x7fff001fee00 = v13498;

    // 0x140a93ff8: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a93ffe: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94004: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14551;

    // 0x140a9402b: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140a94037: mov qword ptr [rbp - 0x3b0], rax
    *(uint8_t*)0x7fff001fea87 = 0x0;
    *(uint8_t*)0x7fff001fea86 = 0x0;
    *(uint8_t*)0x7fff001fea85 = 0x0;
    *(uint8_t*)0x7fff001fea84 = 0x0;
    *(uint8_t*)0x7fff001fea83 = 0x0;
    *(uint8_t*)0x7fff001fea82 = 0x0;
    *(uint8_t*)0x7fff001fea81 = 0x0;
    *(uint64_t*)0x7fff001fea80 = v14647;

    // 0x140a9404e: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94058: mov byte ptr [rbp - 0xd], cl
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x140a9405b: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94062: mov dword ptr [rbp - 0x100], eax
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140a94074: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v14367;

    // 0x140a94081: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v14325;

    // 0x140a94094: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v14812;

    // 0x140a940ad: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x140a940b6: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v14301;

    // 0x140a940cd: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v14914;

    // 0x140a940d9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14939;

    // 0x140a940e4: cmp r12b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a940f3: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a940fd: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v15009;

    // 0x140a9412a: mov qword ptr [rbp - 0x250], rdx
    *(uint64_t*)0x7fff001febe0 = v15073;

    // 0x140a94155: mov byte ptr [rbp - 0x238], bl
    *(uint8_t*)0x7fff001febf8 = 0x0;

    // 0x140a9415b: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94160: cmp r12b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94169: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140a941fd: cmp r9, rax
    *(bytes<0>*)<sym> = 0xeaf17a86c72a03a2;

    // 0x140a94203: mov dword ptr [rbp - 0x284], ecx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x1;
    *(uint32_t*)0x7fff001febac = 0x1;

    // 0x140a94210: mov dword ptr [rbp - 0xf4], esi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint32_t*)0x7fff001fed3c = 0x0;

    // 0x140a94223: mov qword ptr [rbp - 0x240], rdx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v15229;

    // 0x140a9423e: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x52;

    // 0x140a94254: mov qword ptr [rbp - 0x1f0], r10
    *(uint8_t*)0x7fff001fec47 = 0xa7;
    *(uint8_t*)0x7fff001fec46 = 0x2a;
    *(uint8_t*)0x7fff001fec45 = 0x96;
    *(uint8_t*)0x7fff001fec44 = 0x48;
    *(uint8_t*)0x7fff001fec43 = 0x74;
    *(uint8_t*)0x7fff001fec42 = 0xb2;
    *(uint8_t*)0x7fff001fec41 = 0xb4;
    *(uint64_t*)0x7fff001fec40 = v15295;

    // 0x140a94269: cmp r9, rax
    *(bytes<0>*)<sym> = 0x263daeb7753d6ba6;

    // 0x140a9426f: mov dword ptr [rbp - 0x280], ecx
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint8_t*)0x7fff001febb0 = 0x1;
    *(uint32_t*)0x7fff001febb0 = 0x1;

    // 0x140a9427b: mov dword ptr [rbp - 0xf8], esi
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x140a942c4: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xab4a568cad1bf496;

    // 0x140a942ca: mov dword ptr [rbp - 0x27c], ecx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x1;
    *(uint32_t*)0x7fff001febb4 = 0x1;

    // 0x140a942d8: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140a94304: mov dword ptr [rbp - 0x210], edx
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x140a94320: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94328: cmp r12b, cl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a9432e: mov dword ptr [rbp - 0x218], edx
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x0;
    *(uint32_t*)0x7fff001fec18 = 0x0;

    // 0x140a9434a: mov qword ptr [rbp - 0x2b8], r10
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v15676;

    // 0x140a94362: mov qword ptr [rbp - 0x1f8], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v15854;

    // 0x140a94379: mov dword ptr [rbp - 0x228], r9d
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x140a94380: cmp r9b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94387: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94391: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140a9439a: mov dword ptr [rbp - 0x200], ecx
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x140a943a3: mov qword ptr [rbp - 0x370], rax
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x0;
    *(uint8_t*)0x7fff001feac3 = 0x0;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x0;
    *(uint64_t*)0x7fff001feac0 = v15959;

    // 0x140a943d8: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v16028;

    // 0x140a943ee: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14345;

    // 0x140a9442a: cmp r11b, r13b
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94437: mov byte ptr [rbp - 9], r14b
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x140a9443b: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94446: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v16202;

    // 0x140a9446d: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v16250;

    // 0x140a94490: mov byte ptr [rbp - 0xc], dil
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x140a94494: cmp dil, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9449e: cmp r11b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a944a8: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v16359;

    // 0x140a944d5: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v16423;

    // 0x140a94503: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140a9451d: cmp r13b, bl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a9452d: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140a94531: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9453c: mov qword ptr [rbp - 0x2b0], r10
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v16583;

    // 0x140a945a4: cmp r12b, r13b
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a945b9: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16740;

    // 0x140a945c0: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a945cb: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint64_t*)0x7fff001fec68 = v16774;

    // 0x140a945fe: mov qword ptr [rbp - 0x1e0], rdx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v16826;

    // 0x140a9462d: mov byte ptr [rbp - 0xb], r10b
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x140a94631: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9463e: cmp r12b, r9b
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94647: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v16935;

    // 0x140a94688: mov qword ptr [rbp - 0x178], r9
    *(uint64_t*)0x7fff001fecb8 = v17021;

    // 0x140a9468f: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94695: cmp r12b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a9469e: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v17071;

    // 0x140a946fd: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17100;

    // 0x140a94727: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x5e;
    *(uint8_t*)0x7fff001fedb6 = 0xdc;
    *(uint8_t*)0x7fff001fedb5 = 0xd9;
    *(uint8_t*)0x7fff001fedb4 = 0xbf;
    *(uint8_t*)0x7fff001fedb3 = 0x10;
    *(uint8_t*)0x7fff001fedb2 = 0x11;
    *(uint8_t*)0x7fff001fedb1 = 0x2;
    *(uint64_t*)0x7fff001fedb0 = v17228;

    // 0x140a94739: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x3c2f7bc0aaf59312;

    // 0x140a9473f: mov dword ptr [rbp - 0x278], ecx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x1;
    *(uint32_t*)0x7fff001febb8 = 0x1;

    // 0x140a9474a: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x140a94797: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x9387a98fc93f5a75;

    // 0x140a9479d: mov dword ptr [rbp - 0x274], ecx
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x1;
    *(uint32_t*)0x7fff001febbc = 0x1;

    // 0x140a947a6: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x140a947c3: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v17427;

    // 0x140a947dc: cmp r12b, al
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a947e6: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a947eb: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v17514;

    // 0x140a9483b: mov qword ptr [rbp - 0x3b8], rcx
    *(uint8_t*)0x7fff001fea7f = 0x0;
    *(uint8_t*)0x7fff001fea7e = 0x0;
    *(uint8_t*)0x7fff001fea7d = 0x0;
    *(uint8_t*)0x7fff001fea7c = 0x0;
    *(uint8_t*)0x7fff001fea7b = 0x0;
    *(uint8_t*)0x7fff001fea7a = 0x0;
    *(uint8_t*)0x7fff001fea79 = 0x0;
    *(uint64_t*)0x7fff001fea78 = v17634;

    // 0x140a9484b: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140a94860: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a9486a: mov dword ptr [rbp - 0x198], r14d
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140a94871: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9487c: mov dword ptr [rbp - 0x190], esi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x140a948a6: mov qword ptr [rbp - 0x300], rax
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v17787;

    // 0x140a948c5: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a948db: mov byte ptr [rbp - 0xa], bl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x140a948de: cmp bl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a948e9: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v17889;

    // 0x140a94923: mov qword ptr [rbp - 0x2f8], rax
    *(uint8_t*)0x7fff001feb3f = 0x0;
    *(uint8_t*)0x7fff001feb3e = 0x0;
    *(uint8_t*)0x7fff001feb3d = 0x0;
    *(uint8_t*)0x7fff001feb3c = 0x0;
    *(uint8_t*)0x7fff001feb3b = 0x0;
    *(uint8_t*)0x7fff001feb3a = 0x0;
    *(uint8_t*)0x7fff001feb39 = 0x0;
    *(uint64_t*)0x7fff001feb38 = v17957;

    // 0x140a94954: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140a94958: cmp r9b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9495f: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94969: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v18078;

    // 0x140a9499c: mov qword ptr [rbp - 0x308], rax
    *(uint8_t*)0x7fff001feb2f = 0x0;
    *(uint8_t*)0x7fff001feb2e = 0x0;
    *(uint8_t*)0x7fff001feb2d = 0x0;
    *(uint8_t*)0x7fff001feb2c = 0x0;
    *(uint8_t*)0x7fff001feb2b = 0x0;
    *(uint8_t*)0x7fff001feb2a = 0x0;
    *(uint8_t*)0x7fff001feb29 = 0x0;
    *(uint64_t*)0x7fff001feb28 = v18144;

    // 0x140a949c9: mov byte ptr [rbp - 5], r14b
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x140a949cd: cmp r14b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a949d4: cmp r12b, sil
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a949de: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v18258;

    // 0x140a94a02: mov qword ptr [rbp - 0x2e0], rax
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v18302;

    // 0x140a94a29: mov byte ptr [rbp - 7], dl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140a94a2c: cmp dl, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94a32: cmp r12b, r11b
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94a3b: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v18400;

    // 0x140a94a6a: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v18450;

    // 0x140a94aa8: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140a94aab: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94ab1: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94abb: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v18586;

    // 0x140a94ae3: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v18632;

    // 0x140a94b06: cmp r12b, dl
    *(bytes<0>*)<sym> = 0x12;

    // 0x140a94b10: mov byte ptr [rbp - 6], cl
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x140a94b13: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a94b1a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18734;

    // 0x140a94bb0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x51dc0af78fcbaff5;

    // 0x140a94bb6: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v18917;

    // 0x140a94bc3: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v18930;

    // 0x140a94bd4: mov qword ptr [rbp - 0x1b8], r11
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v18831;

    // 0x140a94c01: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0xfd;
    *(uint8_t*)0x7fff001fec76 = 0xb8;
    *(uint8_t*)0x7fff001fec75 = 0x1c;
    *(uint8_t*)0x7fff001fec74 = 0xa5;
    *(uint8_t*)0x7fff001fec73 = 0x50;
    *(uint8_t*)0x7fff001fec72 = 0x65;
    *(uint8_t*)0x7fff001fec71 = 0x64;
    *(uint64_t*)0x7fff001fec70 = v18891;

    // 0x140a94c16: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5b5f35566d80e024;

    // 0x140a94c1c: mov dword ptr [rbp - 0x270], ecx
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x1;
    *(uint32_t*)0x7fff001febc0 = 0x1;

    // 0x140a94c27: mov dword ptr [rbp - 0xa8], edx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140a94c70: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x75b49a7c8c6a0601;

    // 0x140a94c76: mov dword ptr [rbp - 0x26c], ecx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x1;
    *(uint32_t*)0x7fff001febc4 = 0x1;

    // 0x140a94c82: mov dword ptr [rbp - 0x108], edx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x140a94cc9: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x5cbd92f887348274;

    // 0x140a94ccf: mov dword ptr [rbp - 0x268], ecx
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x1;
    *(uint32_t*)0x7fff001febc8 = 0x1;

    // 0x140a94cda: mov dword ptr [rbp - 0xfc], edx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x140a94ce9: mov byte ptr [rbp - 0x9c], al
    *(uint8_t*)0x7fff001fed94 = 0x0;

    // 0x140a94db2: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x25;
    *(uint8_t*)0x7fff001fedc6 = 0x9c;
    *(uint8_t*)0x7fff001fedc5 = 0xf2;
    *(uint8_t*)0x7fff001fedc4 = 0xd0;
    *(uint8_t*)0x7fff001fedc3 = 0xb2;
    *(uint8_t*)0x7fff001fedc2 = 0xe6;
    *(uint8_t*)0x7fff001fedc1 = 0x89;
    *(uint64_t*)0x7fff001fedc0 = v19492;

    // 0x140a94de0: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x17;
    *(uint8_t*)0x7fff001fecae = 0x49;
    *(uint8_t*)0x7fff001fecad = 0x8a;
    *(uint8_t*)0x7fff001fecac = 0xdf;
    *(uint8_t*)0x7fff001fecab = 0xc8;
    *(uint8_t*)0x7fff001fecaa = 0x57;
    *(uint8_t*)0x7fff001feca9 = 0x12;
    *(uint64_t*)0x7fff001feca8 = v19552;

    // 0x140a94e11: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x31;
    *(uint8_t*)0x7fff001fecb6 = 0x53;
    *(uint8_t*)0x7fff001fecb5 = 0x12;
    *(uint8_t*)0x7fff001fecb4 = 0x2c;
    *(uint8_t*)0x7fff001fecb3 = 0x22;
    *(uint8_t*)0x7fff001fecb2 = 0xd7;
    *(uint8_t*)0x7fff001fecb1 = 0x40;
    *(uint64_t*)0x7fff001fecb0 = v19612;

    // 0x140a94e57: mov qword ptr [rbp - 0x318], rcx
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x7f;
    *(uint8_t*)0x7fff001feb1c = 0xff;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x1f;
    *(uint8_t*)0x7fff001feb19 = 0xec;
    *(uint64_t*)0x7fff001feb18 = v19692;

    // 0x140a94e63: mov qword ptr [rbp - 0x310], rdx
    *(uint8_t*)0x7fff001feb27 = 0xff;
    *(uint8_t*)0x7fff001feb26 = 0xff;
    *(uint8_t*)0x7fff001feb25 = 0xff;
    *(uint8_t*)0x7fff001feb24 = 0xff;
    *(uint8_t*)0x7fff001feb23 = 0xff;
    *(uint8_t*)0x7fff001feb22 = 0xff;
    *(uint8_t*)0x7fff001feb21 = 0xfe;
    *(uint64_t*)0x7fff001feb20 = v19711;

    // 0x140a94e90: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t702;
    *(uint8_t*)0x7fff001fee1e = t703;
    *(uint8_t*)0x7fff001fee1d = t704;
    *(uint8_t*)0x7fff001fee1c = t705;
    *(uint8_t*)0x7fff001fee1b = t706;
    *(uint8_t*)0x7fff001fee1a = t707;
    *(uint8_t*)0x7fff001fee19 = t708;
    *(uint64_t*)0x7fff001fee18 = v19738;

    // 0x140a94ea6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v19447;

    // 0x140a94eb3: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t709;
    *(uint8_t*)0x7fff001fee0e = t710;
    *(uint8_t*)0x7fff001fee0d = t711;
    *(uint8_t*)0x7fff001fee0c = t712;
    *(uint8_t*)0x7fff001fee0b = t713;
    *(uint8_t*)0x7fff001fee0a = t714;
    *(uint8_t*)0x7fff001fee09 = t715;
    *(uint64_t*)0x7fff001fee08 = v19798;

    // 0x140a94ecf: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x16;
    *(uint8_t*)0x7fff001fead3 = 0x35;
    *(uint8_t*)0x7fff001fead2 = 0x38;
    *(uint8_t*)0x7fff001fead1 = 0x2c;
    *(uint64_t*)0x7fff001fead0 = v19824;

    // 0x140a94ee5: mov qword ptr [rbp - 0x358], rdx
    *(uint8_t*)0x7fff001feadf = 0xd6;
    *(uint8_t*)0x7fff001feade = 0x5a;
    *(uint8_t*)0x7fff001feadd = 0xa5;
    *(uint8_t*)0x7fff001feadc = 0xd6;
    *(uint8_t*)0x7fff001feadb = 0x35;
    *(uint8_t*)0x7fff001feada = 0x38;
    *(uint8_t*)0x7fff001fead9 = 0x2c;
    *(uint64_t*)0x7fff001fead8 = v19818;

    // 0x140a94f28: mov qword ptr [rbp - 0x340], r11
    *(uint8_t*)0x7fff001feaf7 = 0x0;
    *(uint8_t*)0x7fff001feaf6 = 0x0;
    *(uint8_t*)0x7fff001feaf5 = 0x0;
    *(uint8_t*)0x7fff001feaf4 = 0x0;
    *(uint8_t*)0x7fff001feaf3 = 0x0;
    *(uint8_t*)0x7fff001feaf2 = 0x0;
    *(uint8_t*)0x7fff001feaf1 = 0x0;
    *(uint64_t*)0x7fff001feaf0 = v19937;

    // 0x140a94f39: mov qword ptr [rbp - 0x348], rax
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x0;
    *(uint8_t*)0x7fff001feaec = 0x0;
    *(uint8_t*)0x7fff001feaeb = 0x3;
    *(uint8_t*)0x7fff001feaea = 0x59;
    *(uint8_t*)0x7fff001feae9 = 0x6a;
    *(uint64_t*)0x7fff001feae8 = v19959;

    // 0x140a94f42: cmp r12, r10
    *(bytes<0>*)<sym> = t716;

    // 0x140a94f73: cmp r13, rbx
    *(bytes<0>*)<sym> = v19912;

    // 0x140a94f7a: cmp r12, 1
    *(bytes<0>*)<sym> = 0x29cac7d3ff;

    // 0x140a94f8a: cmp rcx, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t717;

    // 0x140a94f8e: adc r15d, edi
    *(bytes<0>*)<sym> = t718;

    // 0x140a94f91: cmp r14, r10
    *(bytes<0>*)<sym> = t719;

    // 0x140a94f94: adc r15d, esi
    *(bytes<0>*)<sym> = t720;

    // 0x140a94f97: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x140a94f9b: adc r15d, -1
    *(bytes<0>*)<sym> = t721;

    // 0x140a94f9f: sub r15d, eax
    *(bytes<0>*)<sym> = t722;

    // 0x140a94fcf: mov ecx, eax
    *(bytes<0>*)<sym> = t723;

    // 0x140a94ffa: mov ecx, eax
    *(bytes<0>*)<sym> = t724;

    // 0x140a9501f: mov qword ptr [rbp - 0x350], rax
    *(uint8_t*)0x7fff001feae7 = t725;
    *(uint8_t*)0x7fff001feae6 = t726;
    *(uint8_t*)0x7fff001feae5 = t727;
    *(uint8_t*)0x7fff001feae4 = t728;
    *(uint8_t*)0x7fff001feae3 = t729;
    *(uint8_t*)0x7fff001feae2 = t730;
    *(uint8_t*)0x7fff001feae1 = t731;
    *(uint64_t*)0x7fff001feae0 = v20298;

    // 0x140a95029: mov ebx, ecx
    *(bytes<0>*)<sym> = t732;

    // 0x140a9502b: mov dword ptr [rbp - 0x264], ecx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = t733;
    *(uint32_t*)0x7fff001febcc = t732;

    // 0x140a9503b: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t734;
    *(uint8_t*)0x7fff001fed26 = t735;
    *(uint8_t*)0x7fff001fed25 = t736;
    *(uint8_t*)0x7fff001fed24 = t737;
    *(uint8_t*)0x7fff001fed23 = t738;
    *(uint8_t*)0x7fff001fed22 = t739;
    *(uint8_t*)0x7fff001fed21 = t740;
    *(uint64_t*)0x7fff001fed20 = v20159;

    // 0x140a9505c: mov ecx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x140a95068: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = t742;
    *(uint8_t*)0x7fff001fec96 = t743;
    *(uint8_t*)0x7fff001fec95 = t744;
    *(uint8_t*)0x7fff001fec94 = t745;
    *(uint8_t*)0x7fff001fec93 = t746;
    *(uint8_t*)0x7fff001fec92 = t747;
    *(uint8_t*)0x7fff001fec91 = t748;
    *(uint64_t*)0x7fff001fec90 = v20267;

    // 0x140a95081: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = t749;
    *(uint8_t*)0x7fff001feafe = t750;
    *(uint8_t*)0x7fff001feafd = t751;
    *(uint8_t*)0x7fff001feafc = t752;
    *(uint8_t*)0x7fff001feafb = t753;
    *(uint8_t*)0x7fff001feafa = t754;
    *(uint8_t*)0x7fff001feaf9 = t755;
    *(uint64_t*)0x7fff001feaf8 = v20422;

    // 0x140a9508b: mov r8d, ecx
    *(bytes<0>*)<sym> = t756;

    // 0x140a950b5: mov ecx, eax
    *(bytes<0>*)<sym> = t757;

    // 0x140a950d3: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = t758;
    *(uint8_t*)0x7fff001feb06 = t759;
    *(uint8_t*)0x7fff001feb05 = t760;
    *(uint8_t*)0x7fff001feb04 = t761;
    *(uint8_t*)0x7fff001feb03 = t762;
    *(uint8_t*)0x7fff001feb02 = t763;
    *(uint8_t*)0x7fff001feb01 = t764;
    *(uint64_t*)0x7fff001feb00 = v20519;

    // 0x140a950dd: mov esi, ecx
    *(bytes<0>*)<sym> = t765;

    // 0x140a950df: mov dword ptr [rbp - 0x260], ecx
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = t766;
    *(uint32_t*)0x7fff001febd0 = t765;

    // 0x140a9511a: mov ecx, r9d
    *(bytes<0>*)<sym> = t767;

    // 0x140a95126: mov dword ptr [rbp - 0x25c], r8d
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = t768;
    *(uint32_t*)0x7fff001febd4 = v20442;

    // 0x140a95132: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x5;
    *(uint64_t*)0x7fff001feb40 = v20622;

    // 0x140a95146: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x53;
    *(uint8_t*)0x7fff001fee0e = 0xaf;
    *(uint8_t*)0x7fff001fee0d = 0xeb;
    *(uint8_t*)0x7fff001fee0c = 0xd8;
    *(uint8_t*)0x7fff001fee0b = 0xd7;
    *(uint8_t*)0x7fff001fee0a = 0xc7;
    *(uint8_t*)0x7fff001fee09 = 0xc9;
    *(uint64_t*)0x7fff001fee08 = v20639;

    // 0x140a95161: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = t769;
    *(uint8_t*)0x7fff001feb16 = t770;
    *(uint8_t*)0x7fff001feb15 = t771;
    *(uint8_t*)0x7fff001feb14 = t772;
    *(uint8_t*)0x7fff001feb13 = t773;
    *(uint8_t*)0x7fff001feb12 = t774;
    *(uint8_t*)0x7fff001feb11 = t775;
    *(uint64_t*)0x7fff001feb10 = v20663;

    // 0x140a95176: mov qword ptr [rbp - 0x328], r13
    *(uint8_t*)0x7fff001feb0f = t776;
    *(uint8_t*)0x7fff001feb0e = t777;
    *(uint8_t*)0x7fff001feb0d = t778;
    *(uint8_t*)0x7fff001feb0c = t779;
    *(uint8_t*)0x7fff001feb0b = t780;
    *(uint8_t*)0x7fff001feb0a = t781;
    *(uint8_t*)0x7fff001feb09 = t782;
    *(uint64_t*)0x7fff001feb08 = v20692;

    // 0x140a9517d: cmp r10, rax
    *(bytes<0>*)<sym> = t783;

    // 0x140a95180: adc r13d, 0
    *(bytes<0>*)<sym> = t784;

    // 0x140a951a4: mov qword ptr [rbp - 0x250], rcx
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v20755;

    // 0x140a9525b: movzx r9d, r9b
    *(bytes<0>*)<sym> = t785;
    *(bytes<0>*)<sym> = t786;

    // 0x140a9527e: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t787;
    *(uint8_t*)0x7fff001fecbe = t788;
    *(uint8_t*)0x7fff001fecbd = t789;
    *(uint8_t*)0x7fff001fecbc = t790;
    *(uint8_t*)0x7fff001fecbb = t791;
    *(uint8_t*)0x7fff001fecba = t792;
    *(uint8_t*)0x7fff001fecb9 = t793;
    *(uint64_t*)0x7fff001fecb8 = v21026;

    // 0x140a95285: and r9d, r11d
    *(bytes<0>*)<sym> = t794;

    // 0x140a95288: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t795;
    *(uint8_t*)0x7fff001fecc6 = t796;
    *(uint8_t*)0x7fff001fecc5 = t797;
    *(uint8_t*)0x7fff001fecc4 = t798;
    *(uint8_t*)0x7fff001fecc3 = t799;
    *(uint8_t*)0x7fff001fecc2 = t800;
    *(uint8_t*)0x7fff001fecc1 = t801;
    *(uint64_t*)0x7fff001fecc0 = v21046;

    // 0x140a9529e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7318135ae43e45e5;

    // 0x140a952e3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc26e906bba3e9bd2;

    // 0x140a95328: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbe01e78011b6dc33;

    // 0x140a95342: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v21270;

    // 0x140a954e9: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x19f70cb374bf8a2d;

    // 0x140a9550e: mov qword ptr [rbp - 0x210], rax
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v21765;

    // 0x140a956ab: cmp r15, rax
    *(bytes<0>*)<sym> = 0x78e37f01c25c224;

    // 0x140a956f3: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xfb146d0c1e49d70e;

    // 0x140a9573b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x689bf4544925d5f3;

    // 0x140a95780: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x90f19533c9f5df34;

    // 0x140a957c5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4866f453530726e5;

    // 0x140a9583d: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t802;
    *(uint8_t*)0x7fff001fedde = t803;
    *(uint8_t*)0x7fff001feddd = t804;
    *(uint8_t*)0x7fff001feddc = t805;
    *(uint8_t*)0x7fff001feddb = t806;
    *(uint8_t*)0x7fff001fedda = t807;
    *(uint8_t*)0x7fff001fedd9 = t808;
    *(uint64_t*)0x7fff001fedd8 = v22692;

    // 0x140a9584c: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x53;
    *(uint8_t*)0x7fff001fed66 = 0xb0;
    *(uint8_t*)0x7fff001fed65 = 0x6b;
    *(uint8_t*)0x7fff001fed64 = 0xd7;
    *(uint8_t*)0x7fff001fed63 = 0xd7;
    *(uint8_t*)0x7fff001fed62 = 0xe7;
    *(uint8_t*)0x7fff001fed61 = 0xb9;
    *(uint64_t*)0x7fff001fed60 = v22714;

    // 0x140a95892: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xff;
    *(uint8_t*)0x7fff001fed6e = 0xff;
    *(uint8_t*)0x7fff001fed6d = 0xff;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0xff;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xfc;
    *(uint64_t*)0x7fff001fed68 = v22786;

    // 0x140a958bc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a95905: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a9594d: mov qword ptr [rcx + r12], r14
    *(uint8_t*)0x7fff001feb97 = t809;
    *(uint8_t*)0x7fff001feb96 = t810;
    *(uint8_t*)0x7fff001feb95 = t811;
    *(uint8_t*)0x7fff001feb94 = t812;
    *(uint8_t*)0x7fff001feb93 = t813;
    *(uint8_t*)0x7fff001feb92 = t814;
    *(uint8_t*)0x7fff001feb91 = t815;
    *(uint64_t*)0x7fff001feb90 = v22974;

    // 0x140a95962: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v22850;

    // 0x140a9597e: mov dword ptr [rcx + r14], ebx
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint32_t*)0x7fff001feb90 = 0x0;

    // 0x140a959b0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a959c7: mov dword ptr [rbp - 0x1c8], ebx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x1;

    // 0x140a95a3d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2dcca90cea209bf3;
```
