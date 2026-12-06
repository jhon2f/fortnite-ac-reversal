# Devirtualized pseudocode — chain bdll_1803b31a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b31a4` |
| seed | `0xd64181a9eaa3eea9` |
| insns_emulated | `3451` |
| expected_insns | `884` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x955e8c0d74228122` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 885 |
| raw mem_writes | 6237 |
| stmts after lifting | 2346 |
| constant-only writes before fold | 1144 |
| constant-only writes after fold  | 1144 |
| byte-stores coalesced | 222 |
| stmts killed by DCE | 591 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.14 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x8a9c9d4ad28fbe47
   r13 = 0x0
   rsp = 0x7fff001fef58
   rip = 0x955e8c0d74228124
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2792)
    t2 = concat(extract<63:8>(v2247), 0x0)
    t3 = concat(extract<63:8>(v2247), 0x1)
    t4 = (v2796 - v3425)
    t5 = (v3440 + v3432)
    t6 = (v3425 + v2792)
    t7 = (v3454 + v3450)
    t8 = (v3657 - v3483)
    t9 = (v3669 + v3659)
   t10 = (v3684 + v3676)
   t11 = (v3739 + v3659)
   t12 = (v3754 + v3746)
   t13 = (v3319 - v3483)
   t14 = (v3922 + v3483)
   t15 = concat(v1183, v1181, v1179, v1177, v1175, v1173, v1171, v1169)
   t16 = zext<?>(v3947)
   t17 = zext<?>(v3950)
   t18 = (v3958 >> 0x1e)
   t19 = concat(0x0, ((v3989 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3997)
   t21 = (v4006 << 0x1e)
   t22 = (v3951 | v4008)
   t23 = (v4022 >> 0x3c)
   t24 = concat(extract<63:8>(v3313), ((v4036 == 1) ? 0x1 : 0x0))
   t25 = concat(0x0, (((v3989 == 1) ? 0x1 : 0x0) & ((v4036 == 1) ? 0x1 : 0x0)))
   t26 = concat(0x0, ((((v3989 == 1) ? 0x1 : 0x0) & ((v4036 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4024)))
   t27 = (v4055 & v4015)
   t28 = zext<?>(v4065)
   t29 = (v4066 << 0x3c)
   t30 = (v4057 - v3926)
   t31 = (v4075 + v4068)
   t32 = (v4155 ^ v4153)
   t33 = (v4157 * v4153)
   t34 = (v4168 >> 0x3c)
   t35 = (v4177 >> 0x20)
   t36 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t37 = (v4186 ^ v4164)
   t38 = (v4203 * v4153)
   t39 = (v4216 ^ v4214)
   t40 = (v4218 * v4214)
   t41 = (v4229 >> 0x3c)
   t42 = (v4238 >> 0x20)
   t43 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t44 = (v4247 ^ v4225)
   t45 = (v4254 * v4214)
   t46 = (v4210 ^ v4261)
   t47 = concat(extract<63:8>(v3313), ((v4337 == 1) ? 0x1 : 0x0))
   t48 = (v4347 ^ v4345)
   t49 = (v4349 * v4345)
   t50 = (v4360 >> 0x3c)
   t51 = (v4369 >> 0x20)
   t52 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t53 = (v4378 ^ v4356)
   t54 = (v4385 * v4345)
   t55 = (v4392 ^ v4261)
   t56 = concat(0xf445290ba7396d, ((v4411 == 1) ? 0x1 : 0x0))
   t57 = (v4421 ^ v4419)
   t58 = (v4423 * v4419)
   t59 = (v4434 >> 0x3c)
   t60 = (v4443 >> 0x20)
   t61 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t62 = (v4452 ^ v4430)
   t63 = (v4459 * v4419)
   t64 = (v4466 ^ v4261)
   t65 = concat(extract<63:8>(v4470), ((v4485 == 1) ? 0x1 : 0x0))
   t66 = (v3272 ^ v4493)
   t67 = (v4495 * v4493)
   t68 = (v4506 >> 0x3c)
   t69 = (v4515 >> 0x20)
   t70 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
   t71 = (v4524 ^ v4502)
   t72 = (v4531 * v4493)
   t73 = (v4538 ^ v4261)
   t74 = (v4568 - v4560)
   t75 = (v4578 + v4570)
   t76 = zext<?>(v4588)
   t77 = concat(extract<63:8>(v4589), (((v4411 == 1) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)))
   t78 = concat(extract<63:8>(v4589), ((((v4411 == 1) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) & ((v4485 == 1) ? 0x1 : 0x0)))
   t79 = zext<?>(v4606)
   t80 = zext<?>(v4609)
   t81 = (v4580 * v4610)
   t82 = (v4632 + v4560)
   t83 = (v4766 - v4674)
   t84 = concat(extract<63:8>(v3313), 0x0)
   t85 = (v5105 - v4674)
   t86 = (v5107 - v4793)
   t87 = (v5147 + v5126)
   t88 = (v5161 ^ v5157)
   t89 = (v5163 * v5157)
   t90 = (v5174 >> 0x3c)
   t91 = (v5183 >> 0x20)
   t92 = (v5185 >> (zext<64>(extract<7:0>(v5176)) & 0x3f))
   t93 = (v5201 ^ v5199)
   t94 = (v5203 * v5199)
   t95 = (v5214 >> 0x3c)
   t96 = (v5223 >> 0x20)
   t97 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
   t98 = (v5192 ^ v5170)
   t99 = (v5239 * v5157)
  t100 = (v5232 ^ v5210)
  t101 = (v5250 * v5199)
  t102 = (v5298 + v4674)
  t103 = (v5310 - v5300)
  t104 = (v5257 ^ v5246)
  t105 = concat(0xed4b27652cc762, ((v5352 == 1) ? 0x1 : 0x0))
  t106 = (v5362 ^ v5360)
  t107 = (v5364 * v5360)
  t108 = (v5375 >> 0x3c)
  t109 = (v5384 >> 0x20)
  t110 = (v5386 >> (zext<64>(extract<7:0>(v5377)) & 0x3f))
  t111 = (v5393 ^ v5371)
  t112 = (v5400 * v5360)
  t113 = (v5407 ^ v5246)
  t114 = concat(0x0, ((v5433 == 1) ? 0x1 : 0x0))
  t115 = (v5450 ^ v5448)
  t116 = (v5452 * v5448)
  t117 = (v5463 >> 0x3c)
  t118 = (v5472 >> 0x20)
  t119 = (v5474 >> (zext<64>(extract<7:0>(v5465)) & 0x3f))
  t120 = (v5481 ^ v5459)
  t121 = (v5488 * v5448)
  t122 = zext<?>(v5499)
  t123 = concat(extract<63:8>(v5500), (((v5352 == 1) ? 0x1 : 0x0) & ((v5433 == 1) ? 0x1 : 0x0)))
  t124 = concat(extract<63:8>(v5500), ((((v5352 == 1) ? 0x1 : 0x0) & ((v5433 == 1) ? 0x1 : 0x0)) & 0x1))
  t125 = (v5495 ^ v5246)
  t126 = concat(0x0, ((v5538 == 1) ? 0x1 : 0x0))
  t127 = (v5159 ^ v5549)
  t128 = (v5551 * v5549)
  t129 = (v5562 >> 0x3c)
  t130 = (v5571 >> 0x20)
  t131 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
  t132 = (v5580 ^ v5558)
  t133 = (v5619 * v5549)
  t134 = (v5626 ^ v5246)
  t135 = (v5630 - v4674)
  t136 = (v5637 - v4793)
  t137 = (v5653 - v5333)
  t138 = (v5669 + v5661)
  t139 = (v5300 + v3259)
  t140 = (v5679 + v5333)
  t141 = (v5695 + v5687)
  t142 = zext<?>(v5706)
  t143 = zext<?>(v5709)
  t144 = (v5671 * v5710)
  t145 = (v5697 + v5717)
  t146 = (v5764 - v5766)
  t147 = concat(extract<63:8>(v5710), 0x0)
  t148 = concat(extract<63:8>(v5811), 0x1)
  t149 = concat(extract<63:8>(v5811), 0x0)
  t150 = (v5851 | v5721)
  t151 = (v5871 * v5853)
  t152 = (v5873 + v5766)
  t153 = (v5920 ^ v5928)
  t154 = (v5937 - v5930)
  t155 = (v5949 + v5930)
  t156 = (v5961 - v5953)
  t157 = (v5973 * v5977)
  t158 = (v6014 ^ v5928)
  t159 = (v6051 - v5971)
  t160 = (v6053 - v5979)
  t161 = (v6073 - v5971)
  t162 = (v6075 - v5979)
  t163 = (v5979 + v6069)
  t164 = (v6083 - v6069)
  t165 = (v6091 + v5971)
  t166 = (v5975 - v6091)
  t167 = (v6107 + v6117)
  t168 = (v6109 - v6117)
  t169 = (v6129 * v5710)
  t170 = (v6137 + v6121)
  t171 = (v6171 ^ v5928)
  t172 = (v6188 + v6199)
  t173 = (v6181 + v6215)
  t174 = (v6227 - v6219)
  t175 = (v6229 + v6195)
  t176 = (v6249 & v6245)
  t177 = (0x48 + v6247)
  t178 = (v6258 & v6245)
  t179 = (v5977 * v6237)
  t180 = (v6271 >> 0x21)
  t181 = zext<?>(v6288)
  t182 = (v6199 - v6215)
  t183 = (v6289 << 0x21)
  t184 = (v6297 - v6267)
  t185 = (v6260 + v6312)
  t186 = (v6320 + v6305)
  t187 = (v6312 + v6247)
  t188 = (v6237 - v6267)
  t189 = (v6267 + v6219)
  t190 = (v6340 - v6336)
  t191 = (v6348 - v6336)
  t192 = (v6356 + v6336)
  t193 = (v6372 - v6388)
  t194 = (v6380 + v6388)
  t195 = (v6408 + v6400)
  t196 = (v6392 * v6418)
  t197 = (v6410 + v6420)
  t198 = (v6443 - v6445)
  t199 = concat(extract<63:8>(v6424), 0x0)
  t200 = concat(extract<63:8>(v6388), 0x3c)
  t201 = concat(extract<63:8>(v6424), 0x3c)
  t202 = (v6475 * v6447)
  t203 = (v6482 + v6445)
  t204 = zext<?>(v6540)
  t205 = concat(extract<63:8>(v6541), (((v5538 == 1) ? 0x1 : 0x0) & ((v5352 == 1) ? 0x1 : 0x0)))
  t206 = concat(extract<63:8>(v6541), ((((v5538 == 1) ? 0x1 : 0x0) & ((v5352 == 1) ? 0x1 : 0x0)) & 0x1))
  t207 = zext<?>(v6579)
  t208 = concat(0xf445290ba7396d, ((v4485 == 1) ? 0x1 : 0x0))
  t209 = concat(0xf445290ba7396d, (((v4485 == 1) ? 0x1 : 0x0) & ((v4411 == 1) ? 0x1 : 0x0)))
  t210 = concat(0xf445290ba7396d, ((((v4485 == 1) ? 0x1 : 0x0) & ((v4411 == 1) ? 0x1 : 0x0)) & ((v4337 == 1) ? 0x1 : 0x0)))
  t211 = zext<?>(v6606)
  t212 = zext<?>(v6609)
  t213 = zext<?>(v6629)
  t214 = zext<?>(v6634)
  t215 = (v6665 | v6610)
  t216 = (v6679 | v6635)
  t217 = (v6764 * v6772)
  t218 = (v6774 + v6014)
  t219 = (v6797 - v6799)
  t220 = (v6801 * v6772)
  t221 = (v6809 + v6799)
  t222 = (v6919 + v6917)
  t223 = (v6929 - v6921)
  t224 = (v6941 + v6939)
  t225 = (v7041 * v4610)
  t226 = (v7031 - v7049)
  t227 = (v7061 + v7053)
  t228 = (v7053 - v7071)
  t229 = (v7083 + v7075)
  t230 = (v7105 + v7097)
  t231 = (v7097 - v7115)
  t232 = (v7129 + v7119)
  t233 = (v7131 * v5710)
  t234 = (v7143 + v7049)
  t235 = (v7151 + v7071)
  t236 = (v7167 + v7127)
  t237 = (v7175 + v7139)
  t238 = (v7191 + v7183)
  t239 = (v7193 + v5734)
  t240 = (v7432 * v7419)
  t241 = (v7438 >> 0x20)
  t242 = (v7447 >> 0x3c)
  t243 = (v7456 >> (zext<64>(extract<7:0>(v7449)) & 0x3f))
  t244 = (v7458 ^ v7434)
  t245 = (v7476 * v7419)
  t246 = (v7483 ^ v7487)
  t247 = (v7440 >> (zext<64>(extract<7:0>(v7449)) & 0x3f))
  t248 = (v7496 ^ v7434)
  t249 = (v7503 * v7419)
  t250 = (v7510 ^ v7487)
  t251 = (v7521 * v7514)
  t252 = (v7527 ^ v7487)
  t253 = (v7529 ^ v7523)
  t254 = (v7554 * v7514)
  t255 = (v7560 ^ v7487)
  t256 = (v7562 ^ v7556)
  t257 = (v7576 * v7514)
  t258 = (v7582 ^ v7578)
  t259 = (v7591 * v7514)
  t260 = (v7597 ^ v7487)
  t261 = (v7599 ^ v7593)
  t262 = (v7624 * v7489)
  t263 = (v7630 - v7626)
  t264 = (v7651 * v7489)
  t265 = (v7657 - v7653)
  t266 = (v7678 * v7489)
  t267 = (v7684 - v7680)
  t268 = (v7705 * v7489)
  t269 = (v7711 - v7707)
  t270 = (v7721 - v7680)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2050)
  t279 = extract<55:48>(v2050)
  t280 = extract<47:40>(v2050)
  t281 = extract<39:32>(v2050)
  t282 = extract<31:24>(v2050)
  t283 = extract<23:16>(v2050)
  t284 = extract<15:8>(v2050)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2048)
  t293 = extract<55:48>(v2048)
  t294 = extract<47:40>(v2048)
  t295 = extract<39:32>(v2048)
  t296 = extract<31:24>(v2048)
  t297 = extract<23:16>(v2048)
  t298 = extract<15:8>(v2048)
  t299 = extract<63:56>(v2049)
  t300 = extract<55:48>(v2049)
  t301 = extract<47:40>(v2049)
  t302 = extract<39:32>(v2049)
  t303 = extract<31:24>(v2049)
  t304 = extract<23:16>(v2049)
  t305 = extract<15:8>(v2049)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2054)
  t314 = extract<55:48>(v2054)
  t315 = extract<47:40>(v2054)
  t316 = extract<39:32>(v2054)
  t317 = extract<31:24>(v2054)
  t318 = extract<23:16>(v2054)
  t319 = extract<15:8>(v2054)
  t320 = extract<63:56>(v2051)
  t321 = extract<55:48>(v2051)
  t322 = extract<47:40>(v2051)
  t323 = extract<39:32>(v2051)
  t324 = extract<31:24>(v2051)
  t325 = extract<23:16>(v2051)
  t326 = extract<15:8>(v2051)
  t327 = extract<63:56>(v2247)
  t328 = extract<55:48>(v2247)
  t329 = extract<47:40>(v2247)
  t330 = extract<39:32>(v2247)
  t331 = extract<31:24>(v2247)
  t332 = extract<23:16>(v2247)
  t333 = extract<15:8>(v2247)
  t334 = extract<63:56>(v2058)
  t335 = extract<55:48>(v2058)
  t336 = extract<47:40>(v2058)
  t337 = extract<39:32>(v2058)
  t338 = extract<31:24>(v2058)
  t339 = extract<23:16>(v2058)
  t340 = extract<15:8>(v2058)
  t341 = extract<63:56>(v2053)
  t342 = extract<55:48>(v2053)
  t343 = extract<47:40>(v2053)
  t344 = extract<39:32>(v2053)
  t345 = extract<31:24>(v2053)
  t346 = extract<23:16>(v2053)
  t347 = extract<15:8>(v2053)
  t348 = extract<63:56>(v2057)
  t349 = extract<55:48>(v2057)
  t350 = extract<47:40>(v2057)
  t351 = extract<39:32>(v2057)
  t352 = extract<31:24>(v2057)
  t353 = extract<23:16>(v2057)
  t354 = extract<15:8>(v2057)
  t355 = extract<63:56>(v3274)
  t356 = extract<55:48>(v3274)
  t357 = extract<47:40>(v3274)
  t358 = extract<39:32>(v3274)
  t359 = extract<31:24>(v3274)
  t360 = extract<23:16>(v3274)
  t361 = extract<15:8>(v3274)
  t362 = extract<63:56>(v3287)
  t363 = extract<55:48>(v3287)
  t364 = extract<47:40>(v3287)
  t365 = extract<39:32>(v3287)
  t366 = extract<31:24>(v3287)
  t367 = extract<23:16>(v3287)
  t368 = extract<15:8>(v3287)
  t369 = extract<63:56>(v3300)
  t370 = extract<55:48>(v3300)
  t371 = extract<47:40>(v3300)
  t372 = extract<39:32>(v3300)
  t373 = extract<31:24>(v3300)
  t374 = extract<23:16>(v3300)
  t375 = extract<15:8>(v3300)
  t376 = extract<63:56>(v3319)
  t377 = extract<55:48>(v3319)
  t378 = extract<47:40>(v3319)
  t379 = extract<39:32>(v3319)
  t380 = extract<31:24>(v3319)
  t381 = extract<23:16>(v3319)
  t382 = extract<15:8>(v3319)
  t383 = extract<63:56>(v3332)
  t384 = extract<55:48>(v3332)
  t385 = extract<47:40>(v3332)
  t386 = extract<39:32>(v3332)
  t387 = extract<31:24>(v3332)
  t388 = extract<23:16>(v3332)
  t389 = extract<15:8>(v3332)
  t390 = extract<63:56>(v3371)
  t391 = extract<55:48>(v3371)
  t392 = extract<47:40>(v3371)
  t393 = extract<39:32>(v3371)
  t394 = extract<31:24>(v3371)
  t395 = extract<23:16>(v3371)
  t396 = extract<15:8>(v3371)
  t397 = extract<63:56>(v2792)
  t398 = extract<55:48>(v2792)
  t399 = extract<47:40>(v2792)
  t400 = extract<39:32>(v2792)
  t401 = extract<31:24>(v2792)
  t402 = extract<23:16>(v2792)
  t403 = extract<15:8>(v2792)
  t404 = extract<63:56>(v3313)
  t405 = extract<55:48>(v3313)
  t406 = extract<47:40>(v3313)
  t407 = extract<39:32>(v3313)
  t408 = extract<31:24>(v3313)
  t409 = extract<23:16>(v3313)
  t410 = extract<15:8>(v3313)
  t411 = extract<63:56>(v3926)
  t412 = extract<55:48>(v3926)
  t413 = extract<47:40>(v3926)
  t414 = extract<39:32>(v3926)
  t415 = extract<31:24>(v3926)
  t416 = extract<23:16>(v3926)
  t417 = extract<15:8>(v3926)
  t418 = extract<31:0>((0x8 + v3945))
  t419 = (v3947 & 0x3fffffff)
  t420 = (v3950 - 0x8)
  t421 = (extract<31:0>(v3973) + extract<31:0>(v3995))
  t422 = (v3997 & 0x3fffffff)
  t423 = ((((v3989 == 1) ? 0x1 : 0x0) & ((v4036 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4024))
  t424 = zext<?>(v4064)
  t425 = extract<63:56>(v4265)
  t426 = extract<55:48>(v4265)
  t427 = extract<47:40>(v4265)
  t428 = extract<39:32>(v4265)
  t429 = extract<31:24>(v4265)
  t430 = extract<23:16>(v4265)
  t431 = extract<15:8>(v4265)
  t432 = (v4322 - v4329)
  t433 = ((v4337 == 1) ? 0x1 : 0x0)
  t434 = (v4396 - v4403)
  t435 = ((v4411 == 1) ? 0x1 : 0x0)
  t436 = (v4470 - v4477)
  t437 = ((v4485 == 1) ? 0x1 : 0x0)
  t438 = extract<63:56>(v4542)
  t439 = extract<55:48>(v4542)
  t440 = extract<47:40>(v4542)
  t441 = extract<39:32>(v4542)
  t442 = extract<31:24>(v4542)
  t443 = extract<23:16>(v4542)
  t444 = extract<15:8>(v4542)
  t445 = extract<31:0>(v4413)
  t446 = ((((v4411 == 1) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) & ((v4485 == 1) ? 0x1 : 0x0))
  t447 = zext<?>(v4605)
  t448 = (v4606 & 0x1)
  t449 = extract<63:56>(v4610)
  t450 = extract<55:48>(v4610)
  t451 = extract<47:40>(v4610)
  t452 = extract<39:32>(v4610)
  t453 = extract<31:24>(v4609)
  t454 = extract<23:16>(v4609)
  t455 = extract<15:8>(v4609)
  t456 = extract<63:56>(v4674)
  t457 = extract<55:48>(v4674)
  t458 = extract<47:40>(v4674)
  t459 = extract<39:32>(v4674)
  t460 = extract<31:24>(v4674)
  t461 = extract<23:16>(v4674)
  t462 = extract<15:8>(v4674)
  t463 = extract<63:56>(v4793)
  t464 = extract<55:48>(v4793)
  t465 = extract<47:40>(v4793)
  t466 = extract<39:32>(v4793)
  t467 = extract<31:24>(v4793)
  t468 = extract<23:16>(v4793)
  t469 = extract<15:8>(v4793)
  t470 = (v5337 - v5344)
  t471 = ((v5352 == 1) ? 0x1 : 0x0)
  t472 = (v5411 - v5418)
  t473 = extract<31:0>(v5354)
  t474 = (v5516 - v5523)
  t475 = ((v5538 == 1) ? 0x1 : 0x0)
  t476 = extract<31:0>(v5540)
  t477 = extract<63:56>(v5587)
  t478 = extract<55:48>(v5587)
  t479 = extract<47:40>(v5587)
  t480 = extract<39:32>(v5587)
  t481 = extract<31:24>(v5587)
  t482 = extract<23:16>(v5587)
  t483 = extract<15:8>(v5587)
  t484 = ((((v5352 == 1) ? 0x1 : 0x0) & ((v5433 == 1) ? 0x1 : 0x0)) & 0x1)
  t485 = zext<?>(v5705)
  t486 = (v5706 & extract<31:0>(v5540))
  t487 = extract<63:56>(v5710)
  t488 = extract<55:48>(v5710)
  t489 = extract<47:40>(v5710)
  t490 = extract<39:32>(v5710)
  t491 = extract<31:24>(v5709)
  t492 = extract<23:16>(v5709)
  t493 = extract<15:8>(v5709)
  t494 = extract<63:56>(v5734)
  t495 = extract<55:48>(v5734)
  t496 = extract<47:40>(v5734)
  t497 = extract<39:32>(v5734)
  t498 = extract<31:24>(v5734)
  t499 = extract<23:16>(v5734)
  t500 = extract<15:8>(v5734)
  t501 = extract<63:56>(v5811)
  t502 = extract<55:48>(v5811)
  t503 = extract<47:40>(v5811)
  t504 = extract<39:32>(v5811)
  t505 = extract<31:24>(v5811)
  t506 = extract<23:16>(v5811)
  t507 = extract<15:8>(v5811)
  t508 = extract<63:56>(v5853)
  t509 = extract<55:48>(v5853)
  t510 = extract<47:40>(v5853)
  t511 = extract<39:32>(v5853)
  t512 = extract<31:24>(v5853)
  t513 = extract<23:16>(v5853)
  t514 = extract<15:8>(v5853)
  t515 = extract<63:56>(v5742)
  t516 = extract<55:48>(v5742)
  t517 = extract<47:40>(v5742)
  t518 = extract<39:32>(v5742)
  t519 = extract<31:24>(v5742)
  t520 = extract<23:16>(v5742)
  t521 = extract<15:8>(v5742)
  t522 = extract<63:56>(v5877)
  t523 = extract<55:48>(v5877)
  t524 = extract<47:40>(v5877)
  t525 = extract<39:32>(v5877)
  t526 = extract<31:24>(v5877)
  t527 = extract<23:16>(v5877)
  t528 = extract<15:8>(v5877)
  t529 = extract<63:56>(v6033)
  t530 = extract<55:48>(v6033)
  t531 = extract<47:40>(v6033)
  t532 = extract<39:32>(v6033)
  t533 = extract<31:24>(v6033)
  t534 = extract<23:16>(v6033)
  t535 = extract<15:8>(v6033)
  t536 = extract<63:56>(v6141)
  t537 = extract<55:48>(v6141)
  t538 = extract<47:40>(v6141)
  t539 = extract<39:32>(v6141)
  t540 = extract<31:24>(v6141)
  t541 = extract<23:16>(v6141)
  t542 = extract<15:8>(v6141)
  t543 = (v6260 - v6251)
  t544 = (extract<31:0>(v6273) + zext<?>(v6282))
  t545 = extract<63:56>(v6424)
  t546 = extract<55:48>(v6424)
  t547 = extract<47:40>(v6424)
  t548 = extract<39:32>(v6424)
  t549 = extract<31:24>(v6424)
  t550 = extract<23:16>(v6424)
  t551 = extract<15:8>(v6424)
  t552 = extract<63:56>(v6486)
  t553 = extract<55:48>(v6486)
  t554 = extract<47:40>(v6486)
  t555 = extract<39:32>(v6486)
  t556 = extract<31:24>(v6486)
  t557 = extract<23:16>(v6486)
  t558 = extract<15:8>(v6486)
  t559 = extract<31:0>(v6572)
  t560 = ((((v4485 == 1) ? 0x1 : 0x0) & ((v4411 == 1) ? 0x1 : 0x0)) & ((v4337 == 1) ? 0x1 : 0x0))
  t561 = zext<?>(v6605)
  t562 = (v6606 & 0x1)
  t563 = ((((v5538 == 1) ? 0x1 : 0x0) & ((v5352 == 1) ? 0x1 : 0x0)) & 0x1)
  t564 = zext<?>(v6628)
  t565 = (extract<31:0>(v6632) & v6629)
  t566 = extract<63:56>(v6778)
  t567 = extract<55:48>(v6778)
  t568 = extract<47:40>(v6778)
  t569 = extract<39:32>(v6778)
  t570 = extract<31:24>(v6778)
  t571 = extract<23:16>(v6778)
  t572 = extract<15:8>(v6778)
  t573 = extract<63:56>(v6813)
  t574 = extract<55:48>(v6813)
  t575 = extract<47:40>(v6813)
  t576 = extract<39:32>(v6813)
  t577 = extract<31:24>(v6813)
  t578 = extract<23:16>(v6813)
  t579 = extract<15:8>(v6813)
  t580 = extract<63:56>(v6957)
  t581 = extract<55:48>(v6957)
  t582 = extract<47:40>(v6957)
  t583 = extract<39:32>(v6957)
  t584 = extract<31:24>(v6957)
  t585 = extract<23:16>(v6957)
  t586 = extract<15:8>(v6957)
  t587 = extract<63:56>(v7259)
  t588 = extract<55:48>(v7259)
  t589 = extract<47:40>(v7259)
  t590 = extract<39:32>(v7259)
  t591 = extract<31:24>(v7259)
  t592 = extract<23:16>(v7259)
  t593 = extract<15:8>(v7259)
  t594 = extract<63:56>(v7263)
  t595 = extract<55:48>(v7263)
  t596 = extract<47:40>(v7263)
  t597 = extract<39:32>(v7263)
  t598 = extract<31:24>(v7263)
  t599 = extract<23:16>(v7263)
  t600 = extract<15:8>(v7263)
  t601 = extract<63:56>(v7283)
  t602 = extract<55:48>(v7283)
  t603 = extract<47:40>(v7283)
  t604 = extract<39:32>(v7283)
  t605 = extract<31:24>(v7283)
  t606 = extract<23:16>(v7283)
  t607 = extract<15:8>(v7283)
  t608 = extract<63:56>(v7279)
  t609 = extract<55:48>(v7279)
  t610 = extract<47:40>(v7279)
  t611 = extract<39:32>(v7279)
  t612 = extract<31:24>(v7279)
  t613 = extract<23:16>(v7279)
  t614 = extract<15:8>(v7279)
  t615 = extract<63:56>(v7237)
  t616 = extract<55:48>(v7237)
  t617 = extract<47:40>(v7237)
  t618 = extract<39:32>(v7237)
  t619 = extract<31:24>(v7237)
  t620 = extract<23:16>(v7237)
  t621 = extract<15:8>(v7237)
  t622 = extract<63:56>(v7293)
  t623 = extract<55:48>(v7293)
  t624 = extract<47:40>(v7293)
  t625 = extract<39:32>(v7293)
  t626 = extract<31:24>(v7293)
  t627 = extract<23:16>(v7293)
  t628 = extract<15:8>(v7293)
  t629 = extract<63:56>(v7271)
  t630 = extract<55:48>(v7271)
  t631 = extract<47:40>(v7271)
  t632 = extract<39:32>(v7271)
  t633 = extract<31:24>(v7271)
  t634 = extract<23:16>(v7271)
  t635 = extract<15:8>(v7271)
  t636 = extract<63:56>(v7251)
  t637 = extract<55:48>(v7251)
  t638 = extract<47:40>(v7251)
  t639 = extract<39:32>(v7251)
  t640 = extract<31:24>(v7251)
  t641 = extract<23:16>(v7251)
  t642 = extract<15:8>(v7251)
  t643 = extract<63:56>(v7536)
  t644 = extract<55:48>(v7536)
  t645 = extract<47:40>(v7536)
  t646 = extract<39:32>(v7536)
  t647 = extract<31:24>(v7536)
  t648 = extract<23:16>(v7536)
  t649 = extract<15:8>(v7536)
  t650 = extract<63:56>(v7606)
  t651 = extract<55:48>(v7606)
  t652 = extract<47:40>(v7606)
  t653 = extract<39:32>(v7606)
  t654 = extract<31:24>(v7606)
  t655 = extract<23:16>(v7606)
  t656 = extract<15:8>(v7606)
  t657 = extract<63:56>(v7632)
  t658 = extract<55:48>(v7632)
  t659 = extract<47:40>(v7632)
  t660 = extract<39:32>(v7632)
  t661 = extract<31:24>(v7632)
  t662 = extract<23:16>(v7632)
  t663 = extract<15:8>(v7632)
  t664 = extract<63:56>(v7659)
  t665 = extract<55:48>(v7659)
  t666 = extract<47:40>(v7659)
  t667 = extract<39:32>(v7659)
  t668 = extract<31:24>(v7659)
  t669 = extract<23:16>(v7659)
  t670 = extract<15:8>(v7659)
  t671 = extract<63:56>(v7686)
  t672 = extract<55:48>(v7686)
  t673 = extract<47:40>(v7686)
  t674 = extract<39:32>(v7686)
  t675 = extract<31:24>(v7686)
  t676 = extract<23:16>(v7686)
  t677 = extract<15:8>(v7686)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180e31367: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805ca38f: mov rbp, rsp
    rbp = v2770;

    // 0x1805ca399: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2247;

    // 0x1805ca3a8: sub rax, r11
    rax = t1;

    // 0x1805ca3ab: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1805ca3d7: mov r15, rsi
    r15 = v2837;

    // 0x1805ca3f0: mov r13, r12
    r13 = v2673;

    // 0x1805ca3f3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1805ca408: setb bl
    rbx = t2;

    // 0x1805ca418: mov rdi, rsi
    rdi = v2869;

    // 0x1805ca41b: mov r10, rsi
    r10 = v2869;

    // 0x1805ca41e: xor rdi, rdx
    rdi = v2887;

    // 0x1805ca425: mov rcx, rdi
    rcx = v2900;

    // 0x1805ca42c: mov rsi, rdi
    rsi = v2900;

    // 0x1805ca440: mov r9, r10
    r9 = v2891;

    // 0x1805ca443: mov r12, r10
    r12 = v2891;

    // 0x1805ca446: xor r9, r8
    r9 = v2929;

    // 0x1805ca44d: mov rcx, r9
    rcx = v2942;

    // 0x1805ca454: mov r10, r9
    r10 = v2942;

    // 0x1805ca486: mov r10, r12
    r10 = v2933;

    // 0x1805ca490: mov r8, r12
    r8 = v2933;

    // 0x1805ca493: xor r8, rdi
    r8 = v3009;

    // 0x1805ca49a: mov rcx, r8
    rcx = v3033;

    // 0x1805ca4a1: mov r9, r8
    r9 = v3033;

    // 0x1805ca4c2: or bl, r15b
    rbx = t3;

    // 0x1805ca4c5: mov r12, r15
    r12 = v2839;

    // 0x1805ca4d2: mov r9, rdi
    r9 = v3109;

    // 0x1805ca4d5: imul r9, rax
    r9 = v2796;

    // 0x1805ca4eb: mov r8, r10
    r8 = v3011;

    // 0x1805ca4ee: xor r8, rdx
    r8 = v3133;

    // 0x1805ca4f5: mov rcx, r8
    rcx = v3144;

    // 0x1805ca4fc: mov r10, r8
    r10 = v3144;

    // 0x1805ca543: add rcx, qword ptr [r13 + 0x50]
    rcx = v2234;

    // 0x1805ca54e: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x1805ca559: mov rdx, qword ptr [r13 + 8]
    rdx = v2059;

    // 0x1805ca55d: mov rcx, qword ptr [r13 + 0x38]
    rcx = v2050;

    // 0x1805ca565: mov rcx, qword ptr [r13 + 0x78]
    rcx = v2048;

    // 0x1805ca56d: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x1805ca57b: mov rbx, qword ptr [r13 + 0xa0]
    rbx = v2055;

    // 0x1805ca582: mov r8, qword ptr [r13 + 0xc0]
    r8 = v2398;

    // 0x1805ca590: mov r15, qword ptr [r13 + 0x120]
    r15 = v2058;

    // 0x1805ca59b: mov r10, qword ptr [r13 + 0x138]
    r10 = v2053;

    // 0x1805ca5c5: mov r10, qword ptr [r13 + 0x178]
    r10 = v2057;

    // 0x1805ca609: sub rax, r9
    rax = t4;

    // 0x1805ca616: add r10, rax
    r10 = t5;

    // 0x1805ca619: imul r10, rdi
    r10 = v3442;

    // 0x1805ca61d: add r9, r11
    r9 = t6;

    // 0x1805ca620: add r9, r10
    r9 = t7;

    // 0x1805ca647: mov r9, r13
    r9 = v3483;

    // 0x1805ca64d: mov r10, r9
    r10 = v3487;

    // 0x1805ca660: imul r11, rdi
    r11 = v3507;

    // 0x1805ca697: imul r10, rdi
    r10 = v3575;

    // 0x1805ca6d5: mov rax, rbx
    rax = v3313;

    // 0x1805ca6d8: sub rax, r13
    rax = t8;

    // 0x1805ca6e8: add rdi, rax
    rdi = t9;

    // 0x1805ca6f5: add r8, rdi
    r8 = t10;

    // 0x1805ca6f8: imul r8, r10
    r8 = v3686;

    // 0x1805ca700: mov rdi, r10
    rdi = v3655;

    // 0x1805ca703: imul rdi, rax
    rdi = v3659;

    // 0x1805ca71f: add rdi, rax
    rdi = t11;

    // 0x1805ca72c: add rax, rdi
    rax = t12;

    // 0x1805ca72f: imul rax, r10
    rax = v3756;

    // 0x1805ca792: imul rdi, r10
    rdi = v3806;

    // 0x1805ca79a: imul rcx, r10
    rcx = v3833;

    // 0x1805ca7a2: mov r11, r10
    r11 = v3655;

    // 0x1805ca7a9: sub r15, r13
    r15 = t13;

    // 0x1805ca7ac: imul r15, r12
    r15 = v3914;

    // 0x1805ca7b0: add r15, r13
    r15 = t14;

    // 0x1805ca7b7: mov rcx, qword ptr [rdi + r13]
    rcx = t15;

    // 0x1805ca7bb: lea eax, [rcx + 8]
    rax = t16;

    // 0x1805ca7be: and eax, 0x3fffffff
    rax = t17;

    // 0x1805ca7c3: mov rdi, rcx
    rdi = v3945;

    // 0x1805ca7c6: mov r10, rcx
    r10 = v3945;

    // 0x1805ca7cd: shr rdi, 0x1e
    rdi = t18;

    // 0x1805ca7d6: setb cl
    rcx = t19;

    // 0x1805ca7d9: add edi, ecx
    rdi = t20;

    // 0x1805ca7db: mov r8, rdi
    r8 = v3998;

    // 0x1805ca7de: shl r8, 0x1e
    r8 = t21;

    // 0x1805ca7e2: or rax, r8
    rax = t22;

    // 0x1805ca7e5: mov r8, r10
    r8 = v3960;

    // 0x1805ca7e8: shr r8, 0x3c
    r8 = t23;

    // 0x1805ca7f2: sete bl
    rbx = t24;

    // 0x1805ca7f5: and cl, bl
    rcx = t25;

    // 0x1805ca7f7: add cl, r8b
    rcx = t26;

    // 0x1805ca804: and rdi, rax
    rdi = t27;

    // 0x1805ca807: movzx eax, cl
    rax = t28;

    // 0x1805ca80a: shl rax, 0x3c
    rax = t29;

    // 0x1805ca80e: sub rdi, r15
    rdi = t30;

    // 0x1805ca811: add rdi, rax
    rdi = t31;

    // 0x1805ca814: mov r10, rdi
    r10 = v4083;

    // 0x1805ca821: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2933;

    // 0x1805ca828: mov r8, r13
    r8 = v4095;

    // 0x1805ca82b: xor r8, rax
    r8 = v4093;

    // 0x1805ca832: mov rcx, r8
    rcx = v4106;

    // 0x1805ca839: mov rdi, r8
    rdi = v4106;

    // 0x1805ca857: mov r9, rdx
    r9 = v3272;

    // 0x1805ca85a: xor r9, rsi
    r9 = t32;

    // 0x1805ca85d: imul r9, rsi
    r9 = t33;

    // 0x1805ca861: mov rcx, r9
    rcx = v4164;

    // 0x1805ca864: shr rcx, 0x3c
    rcx = t34;

    // 0x1805ca868: mov r8, r9
    r8 = v4164;

    // 0x1805ca86b: shr r8, 0x20
    r8 = t35;

    // 0x1805ca86f: shr r8, cl
    r8 = t36;

    // 0x1805ca87f: xor r8, r9
    r8 = t37;

    // 0x1805ca882: imul r8, rsi
    r8 = t38;

    // 0x1805ca890: mov r9, rdx
    r9 = v3272;

    // 0x1805ca893: xor r9, rsi
    r9 = t39;

    // 0x1805ca896: imul r9, rsi
    r9 = t40;

    // 0x1805ca89a: mov rcx, r9
    rcx = v4225;

    // 0x1805ca89d: shr rcx, 0x3c
    rcx = t41;

    // 0x1805ca8a1: mov rdi, r9
    rdi = v4225;

    // 0x1805ca8a4: shr rdi, 0x20
    rdi = t42;

    // 0x1805ca8a8: shr rdi, cl
    rdi = t43;

    // 0x1805ca8ab: xor rdi, r9
    rdi = t44;

    // 0x1805ca8ae: imul rdi, rsi
    rdi = t45;

    // 0x1805ca8b2: imul r10, r11
    r10 = v4091;

    // 0x1805ca8c8: mov r11, r14
    r11 = v2804;

    // 0x1805ca8e3: sub rsi, rax
    rsi = v4308;

    // 0x1805ca8e6: imul rsi, rcx
    rsi = v4310;

    // 0x1805ca8ea: xor r8, rdi
    r8 = t46;

    // 0x1805ca8fa: sete bl
    rbx = t47;

    // 0x1805ca90a: mov r9, rdx
    r9 = v3272;

    // 0x1805ca90d: xor r9, r8
    r9 = t48;

    // 0x1805ca910: imul r9, r8
    r9 = t49;

    // 0x1805ca914: mov rcx, r9
    rcx = v4356;

    // 0x1805ca917: shr rcx, 0x3c
    rcx = t50;

    // 0x1805ca91b: mov r10, r9
    r10 = v4356;

    // 0x1805ca91e: shr r10, 0x20
    r10 = t51;

    // 0x1805ca922: shr r10, cl
    r10 = t52;

    // 0x1805ca925: xor r10, r9
    r10 = t53;

    // 0x1805ca928: imul r10, r8
    r10 = t54;

    // 0x1805ca92c: xor r10, rdi
    r10 = t55;

    // 0x1805ca93c: sete r14b
    r14 = t56;

    // 0x1805ca94e: mov r9, rdx
    r9 = v3272;

    // 0x1805ca951: xor r9, r8
    r9 = t57;

    // 0x1805ca954: imul r9, r8
    r9 = t58;

    // 0x1805ca958: mov rcx, r9
    rcx = v4430;

    // 0x1805ca95b: shr rcx, 0x3c
    rcx = t59;

    // 0x1805ca95f: mov r10, r9
    r10 = v4430;

    // 0x1805ca962: shr r10, 0x20
    r10 = t60;

    // 0x1805ca966: shr r10, cl
    r10 = t61;

    // 0x1805ca969: xor r10, r9
    r10 = t62;

    // 0x1805ca96c: imul r10, r8
    r10 = t63;

    // 0x1805ca970: xor r10, rdi
    r10 = t64;

    // 0x1805ca980: sete r10b
    r10 = t65;

    // 0x1805ca992: xor rdx, r8
    rdx = t66;

    // 0x1805ca995: imul rdx, r8
    rdx = t67;

    // 0x1805ca999: mov rcx, rdx
    rcx = v4502;

    // 0x1805ca99c: shr rcx, 0x3c
    rcx = t68;

    // 0x1805ca9a0: mov r9, rdx
    r9 = v4502;

    // 0x1805ca9a3: shr r9, 0x20
    r9 = t69;

    // 0x1805ca9a7: shr r9, cl
    r9 = t70;

    // 0x1805ca9aa: xor r9, rdx
    r9 = t71;

    // 0x1805ca9ad: imul r9, r8
    r9 = t72;

    // 0x1805ca9b1: xor r9, rdi
    r9 = t73;

    // 0x1805ca9bb: add rsi, rax
    rsi = v4318;

    // 0x1805ca9be: mov rax, r9
    rax = v4542;

    // 0x1805ca9c1: sub rax, rsi
    rax = t74;

    // 0x1805ca9ce: add rcx, rax
    rcx = t75;

    // 0x1805ca9d1: mov eax, r14d
    rax = t76;

    // 0x1805ca9d4: and al, bl
    rax = t77;

    // 0x1805ca9d6: and al, r10b
    rax = t78;

    // 0x1805ca9d9: movzx eax, al
    rax = t79;

    // 0x1805ca9dc: and eax, r15d
    rax = t80;

    // 0x1805ca9e3: imul rcx, rax
    rcx = t81;

    // 0x1805ca9e7: mov r10, rcx
    r10 = v4628;

    // 0x1805ca9f4: mov rdi, r13
    rdi = v4095;

    // 0x1805ca9f7: xor rdi, rdx
    rdi = v4634;

    // 0x1805ca9fe: mov rcx, rdi
    rcx = v4645;

    // 0x1805caa05: mov rax, rdi
    rax = v4645;

    // 0x1805caa0f: add r10, rsi
    r10 = t82;

    // 0x1805caa23: mov rsi, r13
    rsi = v4095;

    // 0x1805caa26: xor rsi, rdx
    rsi = v4693;

    // 0x1805caa2d: mov rcx, rsi
    rcx = v4704;

    // 0x1805caa34: mov rdi, rsi
    rdi = v4704;

    // 0x1805caa4c: mov r8, qword ptr [rbp - 0x88]
    r8 = v2839;

    // 0x1805caa60: sub rdx, r10
    rdx = t83;

    // 0x1805caa6d: imul rdx, rcx
    rdx = v4768;

    // 0x1805caa71: mov r11, rdx
    r11 = v4789;

    // 0x1805caa90: mov r9, rcx
    r9 = v4829;

    // 0x1805caaa4: mov rsi, r13
    rsi = v4095;

    // 0x1805caaa7: xor rsi, rdx
    rsi = v4844;

    // 0x1805caaae: mov rcx, rsi
    rcx = v4855;

    // 0x1805caab5: mov rdi, rsi
    rdi = v4855;

    // 0x1805caadd: sete bl
    rbx = t84;

    // 0x1805caaed: mov rsi, r13
    rsi = v4095;

    // 0x1805caaf0: xor rsi, rdx
    rsi = v4928;

    // 0x1805caaf7: mov rcx, rsi
    rcx = v4939;

    // 0x1805caafe: mov rdi, rsi
    rdi = v4939;

    // 0x1805cab41: xor r13, rsi
    r13 = v5038;

    // 0x1805cab48: mov rcx, r13
    rcx = v5047;

    // 0x1805cab4f: mov rdx, r13
    rdx = v5047;

    // 0x1805cab6a: mov rax, rdx
    rax = v5087;

    // 0x1805cab6d: sub rax, r10
    rax = t85;

    // 0x1805cab77: sub rax, r11
    rax = t86;

    // 0x1805cab7a: mov r15, r11
    r15 = v4793;

    // 0x1805cab8e: add r12, rax
    r12 = t87;

    // 0x1805cab9b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3945;

    // 0x1805cab9f: mov rdi, r11
    rdi = v5159;

    // 0x1805caba2: xor rdi, rdx
    rdi = t88;

    // 0x1805caba5: imul rdi, rdx
    rdi = t89;

    // 0x1805caba9: mov rcx, rdi
    rcx = v5170;

    // 0x1805cabac: shr rcx, 0x3c
    rcx = t90;

    // 0x1805cabb0: mov rsi, rdi
    rsi = v5170;

    // 0x1805cabb3: shr rsi, 0x20
    rsi = t91;

    // 0x1805cabb7: shr rsi, cl
    rsi = t92;

    // 0x1805cabc4: mov rbx, r11
    rbx = v5159;

    // 0x1805cabc7: xor rbx, rax
    rbx = t93;

    // 0x1805cabca: imul rbx, rax
    rbx = t94;

    // 0x1805cabce: mov rcx, rbx
    rcx = v5210;

    // 0x1805cabd1: shr rcx, 0x3c
    rcx = t95;

    // 0x1805cabd5: mov r14, rbx
    r14 = v5210;

    // 0x1805cabd8: shr r14, 0x20
    r14 = t96;

    // 0x1805cabdc: shr r14, cl
    r14 = t97;

    // 0x1805cabdf: xor rsi, rdi
    rsi = t98;

    // 0x1805cabe2: imul rsi, rdx
    rsi = t99;

    // 0x1805cabe6: xor r14, rbx
    r14 = t100;

    // 0x1805cabe9: imul r14, rax
    r14 = t101;

    // 0x1805cabff: mov rax, qword ptr [rbp - 0x58]
    rax = v4286;

    // 0x1805cac05: mov r13, qword ptr [rbp - 0x70]
    r13 = v3655;

    // 0x1805cac0c: lea r8, [r15 + r12]
    r8 = v5134;

    // 0x1805cac10: add r8, r10
    r8 = t102;

    // 0x1805cac1d: mov r9, r10
    r9 = v5308;

    // 0x1805cac20: sub r9, r8
    r9 = t103;

    // 0x1805cac2a: imul r9, rax
    r9 = v5312;

    // 0x1805cac2e: xor r14, rsi
    r14 = t104;

    // 0x1805cac3e: sete dl
    rdx = t105;

    // 0x1805cac4e: mov rbx, r11
    rbx = v5159;

    // 0x1805cac51: xor rbx, rax
    rbx = t106;

    // 0x1805cac54: imul rbx, rax
    rbx = t107;

    // 0x1805cac58: mov rcx, rbx
    rcx = v5371;

    // 0x1805cac5b: shr rcx, 0x3c
    rcx = t108;

    // 0x1805cac5f: mov r14, rbx
    r14 = v5371;

    // 0x1805cac62: shr r14, 0x20
    r14 = t109;

    // 0x1805cac66: shr r14, cl
    r14 = t110;

    // 0x1805cac69: xor r14, rbx
    r14 = t111;

    // 0x1805cac6c: imul r14, rax
    r14 = t112;

    // 0x1805cac70: xor r14, rsi
    r14 = t113;

    // 0x1805cac82: sete al
    rax = t114;

    // 0x1805cac96: mov r14, r11
    r14 = v5159;

    // 0x1805cac99: xor r14, rdi
    r14 = t115;

    // 0x1805cac9c: imul r14, rdi
    r14 = t116;

    // 0x1805caca0: mov rcx, r14
    rcx = v5459;

    // 0x1805caca3: shr rcx, 0x3c
    rcx = t117;

    // 0x1805caca7: mov rbx, r14
    rbx = v5459;

    // 0x1805cacaa: shr rbx, 0x20
    rbx = t118;

    // 0x1805cacae: shr rbx, cl
    rbx = t119;

    // 0x1805cacb1: xor rbx, r14
    rbx = t120;

    // 0x1805cacb4: imul rbx, rdi
    rbx = t121;

    // 0x1805cacb8: mov edi, edx
    rdi = t122;

    // 0x1805cacba: and dil, al
    rdi = t123;

    // 0x1805cacbd: and dil, r13b
    rdi = t124;

    // 0x1805cacc0: xor rbx, rsi
    rbx = t125;

    // 0x1805cacd3: sete r15b
    r15 = t126;

    // 0x1805cace5: xor r11, rbx
    r11 = t127;

    // 0x1805cace8: imul r11, rbx
    r11 = t128;

    // 0x1805cacec: mov rcx, r11
    rcx = v5558;

    // 0x1805cacef: shr rcx, 0x3c
    rcx = t129;

    // 0x1805cacf3: mov rax, r11
    rax = v5558;

    // 0x1805cacf6: shr rax, 0x20
    rax = t130;

    // 0x1805cacfa: shr rax, cl
    rax = t131;

    // 0x1805cacfd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3319;

    // 0x1805cad08: mov r14, qword ptr [rbp - 0x28]
    r14 = v3871;

    // 0x1805cad10: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3852;

    // 0x1805cad14: mov r14, qword ptr [rbp - 0x38]
    r14 = v3886;

    // 0x1805cad1c: xor rax, r11
    rax = t132;

    // 0x1805cad1f: imul rax, rbx
    rax = t133;

    // 0x1805cad23: xor rax, rsi
    rax = t134;

    // 0x1805cad26: sub rax, qword ptr [rbp - 0xc8]
    rax = t135;

    // 0x1805cad2d: sub rax, qword ptr [rbp - 0xd0]
    rax = t136;

    // 0x1805cad34: sub rax, r12
    rax = v5645;

    // 0x1805cad37: sub rax, r9
    rax = t137;

    // 0x1805cad44: add rcx, rax
    rcx = t138;

    // 0x1805cad47: add r8, qword ptr [rbp - 0xc0]
    r8 = t139;

    // 0x1805cad4e: add r8, r9
    r8 = t140;

    // 0x1805cad5b: add rax, r8
    rax = t141;

    // 0x1805cad5e: movzx edx, dil
    rdx = t142;

    // 0x1805cad62: and edx, r15d
    rdx = t143;

    // 0x1805cad65: imul rcx, rdx
    rcx = t144;

    // 0x1805cad69: mov r11, rdx
    r11 = v5710;

    // 0x1805cad70: add rax, rcx
    rax = t145;

    // 0x1805cad73: mov r9, rax
    r9 = v5734;

    // 0x1805cad7a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4904;

    // 0x1805cad88: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3274;

    // 0x1805cad8c: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3332;

    // 0x1805cad93: sub rsi, rdi
    rsi = t146;

    // 0x1805cad96: mov r12, qword ptr [rbp - 0x58]
    r12 = v4286;

    // 0x1805cada2: mov dl, byte ptr [rbp - 0x50]
    rdx = t147;

    // 0x1805cadae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3926;

    // 0x1805cadb2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4265;

    // 0x1805cadb9: mov rcx, qword ptr [r8 + rcx]
    rcx = v3313;

    // 0x1805cadc1: setne cl
    rcx = t148;

    // 0x1805cadc4: or cl, dl
    rcx = t148;

    // 0x1805cadc6: and cl, al
    rcx = t149;

    // 0x1805cadc8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5320;

    // 0x1805cadd3: or rcx, r11
    rcx = t150;

    // 0x1805cadda: mov rax, rsi
    rax = v5768;

    // 0x1805caddd: imul rax, rcx
    rax = t151;

    // 0x1805cade1: add rax, rdi
    rax = t152;

    // 0x1805cade4: mov r15, qword ptr [rbp - 0x120]
    r15 = v2867;

    // 0x1805cae0c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3371;

    // 0x1805cae13: xor rcx, r9
    rcx = t153;

    // 0x1805cae16: mov rax, qword ptr [rbp - 0x20]
    rax = v3319;

    // 0x1805cae1a: sub rax, rcx
    rax = t154;

    // 0x1805cae1d: mov r11, qword ptr [rbp - 0x90]
    r11 = v4290;

    // 0x1805cae24: imul rax, r11
    rax = v5939;

    // 0x1805cae28: add rax, rcx
    rax = t155;

    // 0x1805cae2b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3287;

    // 0x1805cae2f: sub rcx, rax
    rcx = t156;

    // 0x1805cae32: mov r8, rax
    r8 = v5953;

    // 0x1805cae35: mov rax, rcx
    rax = v5963;

    // 0x1805cae38: mov rdi, rcx
    rdi = v5963;

    // 0x1805cae3b: mov r14, qword ptr [rbp - 0x80]
    r14 = v4610;

    // 0x1805cae3f: imul rax, r14
    rax = t157;

    // 0x1805cae43: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5263;

    // 0x1805cae4a: or rbx, qword ptr [rbp - 0xa8]
    rbx = v4776;

    // 0x1805cae73: xor r13, r9
    r13 = t158;

    // 0x1805cae7a: mov rcx, r13
    rcx = v6033;

    // 0x1805cae7d: sub rcx, r8
    rcx = t159;

    // 0x1805cae80: sub rcx, rax
    rcx = t160;

    // 0x1805cae83: imul rcx, rbx
    rcx = v6061;

    // 0x1805cae87: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2792;

    // 0x1805cae8e: sub rsi, r8
    rsi = t161;

    // 0x1805cae91: sub rsi, rax
    rsi = t162;

    // 0x1805cae94: add rax, rcx
    rax = t163;

    // 0x1805cae97: sub rsi, rcx
    rsi = t164;

    // 0x1805cae9a: lea rcx, [rax + r8]
    rcx = t165;

    // 0x1805cae9e: sub rdi, rax
    rdi = t166;

    // 0x1805caea1: imul rsi, rdx
    rsi = v6099;

    // 0x1805caea5: add rcx, rsi
    rcx = t167;

    // 0x1805caea8: sub rdi, rsi
    rdi = t168;

    // 0x1805caeab: imul rdi, qword ptr [rbp - 0x10]
    rdi = t169;

    // 0x1805caeb0: add rdi, rcx
    rdi = t170;

    // 0x1805caede: xor rcx, r9
    rcx = t171;

    // 0x1805caeeb: mov rsi, rax
    rsi = v6195;

    // 0x1805caef1: add rcx, rsi
    rcx = t172;

    // 0x1805caef4: imul rcx, r11
    rcx = v6207;

    // 0x1805caef8: add r8, rcx
    r8 = t173;

    // 0x1805caefb: mov r13, qword ptr [rbp - 0x138]
    r13 = v3300;

    // 0x1805caf02: sub r13, r8
    r13 = t174;

    // 0x1805caf05: add r13, rax
    r13 = t175;

    // 0x1805caf12: mov r9, qword ptr [rbp - 0x30]
    r9 = v5811;

    // 0x1805caf16: mov r12, r9
    r12 = v6247;

    // 0x1805caf19: and r12, r11
    r12 = t176;

    // 0x1805caf1c: lea rax, [r9 + 0x48]
    rax = t177;

    // 0x1805caf20: and rax, r11
    rax = t178;

    // 0x1805caf23: imul r14, r13
    r14 = t179;

    // 0x1805caf27: mov rdi, r9
    rdi = v6247;

    // 0x1805caf2a: shr rdi, 0x21
    rdi = t180;

    // 0x1805caf31: adc edi, 0
    rdi = t181;

    // 0x1805caf34: sub rsi, rcx
    rsi = t182;

    // 0x1805caf37: shl rdi, 0x21
    rdi = t183;

    // 0x1805caf3b: sub rsi, r14
    rsi = t184;

    // 0x1805caf3e: add rax, rsi
    rax = t185;

    // 0x1805caf41: add rax, rdi
    rax = t186;

    // 0x1805caf44: imul rax, rbx
    rax = v6328;

    // 0x1805caf48: add rsi, r9
    rsi = t187;

    // 0x1805caf4b: sub r13, r14
    r13 = t188;

    // 0x1805caf4e: add r14, r8
    r14 = t189;

    // 0x1805caf51: sub rsi, rax
    rsi = t190;

    // 0x1805caf54: sub r13, rax
    r13 = t191;

    // 0x1805caf57: add r14, rax
    r14 = t192;

    // 0x1805caf5a: imul rsi, rdx
    rsi = v6364;

    // 0x1805caf5e: sub r13, rsi
    r13 = t193;

    // 0x1805caf61: add r14, rsi
    r14 = t194;

    // 0x1805caf6e: add rax, r14
    rax = t195;

    // 0x1805caf71: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5710;

    // 0x1805caf75: imul r13, rdi
    r13 = t196;

    // 0x1805caf79: add rax, r13
    rax = t197;

    // 0x1805caf83: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3313;

    // 0x1805caf8a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3945;

    // 0x1805caf8e: sub rcx, rdx
    rcx = t198;

    // 0x1805caf91: mov al, byte ptr [rbp - 6]
    rax = t199;

    // 0x1805caf94: mov sil, byte ptr [rbp - 0x28]
    rsi = t200;

    // 0x1805caf98: or al, sil
    rax = t201;

    // 0x1805cafa1: or rax, rdi
    rax = v6418;

    // 0x1805cafa4: imul rax, rcx
    rax = t202;

    // 0x1805cafa8: add rax, rdx
    rax = t203;

    // 0x1805cafbc: mov r9, qword ptr [rbp - 0x140]
    r9 = v3358;

    // 0x1805cafc3: sub r9, r12
    r9 = v6509;

    // 0x1805cafcb: mov r11, qword ptr [rbp - 0x148]
    r11 = v3345;

    // 0x1805cafd2: sbb r11, r8
    r11 = v6521;

    // 0x1805cafdb: mov edi, dword ptr [rbp - 0x5c]
    rdi = t204;

    // 0x1805cafde: and dil, byte ptr [rbp - 1]
    rdi = t205;

    // 0x1805cafe2: mov rax, qword ptr [rbp - 0x88]
    rax = v2839;

    // 0x1805cafed: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4286;

    // 0x1805caff3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3655;

    // 0x1805caff7: and dil, dl
    rdi = t206;

    // 0x1805caffa: mov r13d, edi
    r13 = t207;

    // 0x1805cafff: mov cl, byte ptr [rbp - 3]
    rcx = t208;

    // 0x1805cb002: and cl, byte ptr [rbp - 4]
    rcx = t209;

    // 0x1805cb005: and cl, byte ptr [rbp - 5]
    rcx = t210;

    // 0x1805cb008: movzx edi, cl
    rdi = t211;

    // 0x1805cb00b: and edi, dword ptr [rbp - 0x14]
    rdi = t212;

    // 0x1805cb011: mov r14, qword ptr [rbp - 0x100]
    r14 = v4829;

    // 0x1805cb01b: movzx ecx, r13b
    rcx = t213;

    // 0x1805cb01f: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5435;

    // 0x1805cb026: and ebx, ecx
    rbx = t214;

    // 0x1805cb028: or sil, byte ptr [rbp - 7]
    rsi = t200;

    // 0x1805cb033: or rcx, rax
    rcx = v6563;

    // 0x1805cb039: or rcx, rdi
    rcx = t215;

    // 0x1805cb03c: or rcx, r14
    rcx = v6672;

    // 0x1805cb03f: or rcx, rbx
    rcx = t216;

    // 0x1805cb042: mov rdi, r11
    rdi = v6523;

    // 0x1805cb049: mov rax, rcx
    rax = v6686;

    // 0x1805cb04f: add rdx, rdi
    rdx = v6695;

    // 0x1805cb052: add rax, r12
    rax = v6507;

    // 0x1805cb066: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2933;

    // 0x1805cb07e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5853;

    // 0x1805cb082: imul rax, rdx
    rax = t217;

    // 0x1805cb086: add rax, qword ptr [rbp - 0x48]
    rax = t218;

    // 0x1805cb091: mov rax, qword ptr [rbp - 0xb0]
    rax = v3371;

    // 0x1805cb098: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6033;

    // 0x1805cb09c: sub rax, rsi
    rax = t219;

    // 0x1805cb09f: imul rax, rdx
    rax = t220;

    // 0x1805cb0a3: add rax, rsi
    rax = t221;

    // 0x1805cb0b7: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3397;

    // 0x1805cb0be: sub rdx, rsi
    rdx = v6836;

    // 0x1805cb0c6: mov rax, qword ptr [rbp - 0x158]
    rax = v3384;

    // 0x1805cb0cd: sbb rax, rdi
    rax = v6848;

    // 0x1805cb0d4: mov r8, rax
    r8 = v6858;

    // 0x1805cb0d7: mov rax, rcx
    rax = v6686;

    // 0x1805cb0dd: add rdx, r8
    rdx = v6862;

    // 0x1805cb0e0: add rax, rsi
    rax = v6834;

    // 0x1805cb0f4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3259;

    // 0x1805cb0fb: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4542;

    // 0x1805cb102: add rcx, rdx
    rcx = t222;

    // 0x1805cb10f: sub rax, rcx
    rax = t223;

    // 0x1805cb112: mov rsi, rcx
    rsi = v6921;

    // 0x1805cb11f: add rcx, rsi
    rcx = t224;

    // 0x1805cb122: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5263;

    // 0x1805cb12d: add rcx, rax
    rcx = v6943;

    // 0x1805cb16b: add rax, r10
    rax = v7017;

    // 0x1805cb16e: imul rax, qword ptr [rbp - 0x90]
    rax = v7019;

    // 0x1805cb186: imul rcx, qword ptr [rbp - 0x80]
    rcx = t225;

    // 0x1805cb18b: sub r10, rcx
    r10 = t226;

    // 0x1805cb198: add rdx, r10
    rdx = t227;

    // 0x1805cb19b: imul rdx, qword ptr [rbp - 0xa8]
    rdx = v7063;

    // 0x1805cb1a3: sub r10, rdx
    r10 = t228;

    // 0x1805cb1b0: add rsi, r10
    rsi = t229;

    // 0x1805cb1b7: sub r10, rsi
    r10 = v7075;

    // 0x1805cb1c4: add rdi, r10
    rdi = t230;

    // 0x1805cb1c7: imul rdi, qword ptr [rbp - 0x68]
    rdi = v7107;

    // 0x1805cb1cc: sub r10, rdi
    r10 = t231;

    // 0x1805cb1cf: mov r8, rdi
    r8 = v7115;

    // 0x1805cb1dc: add rdi, r10
    rdi = t232;

    // 0x1805cb1df: imul rdi, qword ptr [rbp - 0x10]
    rdi = t233;

    // 0x1805cb1eb: add rax, rcx
    rax = t234;

    // 0x1805cb1ee: add rax, rdx
    rax = t235;

    // 0x1805cb1f1: add rax, rsi
    rax = v7159;

    // 0x1805cb1f4: add rax, r8
    rax = t236;

    // 0x1805cb1f7: add rax, rdi
    rax = t237;

    // 0x1805cb204: add rcx, rax
    rcx = t238;

    // 0x1805cb207: add rcx, qword ptr [rbp - 0x38]
    rcx = t239;

    // 0x1805cb20b: mov r12, r15
    r12 = v5885;

    // 0x1805cb215: pop rbp
    rbp = v2057;

    // 0x1803bb9c5: mov rsp, r12
    rsp = v7209;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5877;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6141;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6424;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6486;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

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
    rax = v6778;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6813;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x180059c21: mov r10, rcx
    r10 = v7251;

    // 0x180059c24: imul r10, r9
    r10 = t240;

    // 0x180059c28: mov r8, r10
    r8 = v7434;

    // 0x180059c2b: shr r8, 0x20
    r8 = t241;

    // 0x180059c2f: mov rcx, r10
    rcx = v7434;

    // 0x180059c32: shr rcx, 0x3c
    rcx = t242;

    // 0x180059c36: mov rax, r8
    rax = v7440;

    // 0x180059c39: shr rax, cl
    rax = t243;

    // 0x180059c46: mov rdi, rdx
    rdi = v7253;

    // 0x180059c49: xor rax, r10
    rax = t244;

    // 0x180059c4c: imul rax, r9
    rax = t245;

    // 0x180059c50: mov rdx, qword ptr [rsp + 0x28]
    rdx = v7251;

    // 0x180059c55: xor rax, rdx
    rax = t246;

    // 0x180059c58: shr r8, cl
    r8 = t247;

    // 0x180059c5b: xor r8, r10
    r8 = t248;

    // 0x180059c5e: imul r8, r9
    r8 = t249;

    // 0x180059c62: xor r8, rdx
    r8 = t250;

    // 0x180059c6f: imul rcx, r8
    rcx = t251;

    // 0x180059c7d: xor r9, rdx
    r9 = t252;

    // 0x180059c80: xor r9, rcx
    r9 = t253;

    // 0x180059c92: imul rcx, r8
    rcx = t254;

    // 0x180059ca0: xor r14, rdx
    r14 = t255;

    // 0x180059ca3: xor r14, rcx
    r14 = t256;

    // 0x180059cb0: imul rcx, r8
    rcx = t257;

    // 0x180059cbe: xor r15, rcx
    r15 = t258;

    // 0x180059ccb: imul rcx, r8
    rcx = t259;

    // 0x180059cd9: xor r8, rdx
    r8 = t260;

    // 0x180059cdc: xor r8, rcx
    r8 = t261;

    // 0x180059cee: imul rcx, rax
    rcx = t262;

    // 0x180059cf9: sub rdx, rcx
    rdx = t263;

    // 0x180059d0b: imul rcx, rax
    rcx = t264;

    // 0x180059d16: sub rdx, rcx
    rdx = t265;

    // 0x180059d28: imul rcx, rax
    rcx = t266;

    // 0x180059d33: sub rdx, rcx
    rdx = t267;

    // 0x180059d45: imul rdx, rax
    rdx = t268;

    // 0x180059d50: sub r12, rdx
    r12 = t269;

    // 0x180059d5a: sub rbp, rcx
    rbp = t270;

    // 0x180059d5d: mov esi, 0x1ff
    rsi = 0x1ff;

    // 0x180059d62: mov rdx, qword ptr [rdi + 0x10]
    rdx = v3313;

    // 0x180059d66: mov rcx, qword ptr [rsp + 0x28]
    rcx = v7251;

    // 0x180059d6b: call qword ptr [rsp + 0x40]
    rsp = 0x7fff001fef58;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t271;
    *(uint8_t*)0x7fff001fee4e = t272;
    *(uint8_t*)0x7fff001fee4d = t273;
    *(uint8_t*)0x7fff001fee4c = t274;
    *(uint8_t*)0x7fff001fee4b = t275;
    *(uint8_t*)0x7fff001fee4a = t276;
    *(uint8_t*)0x7fff001fee49 = t277;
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
    *(uint8_t*)0x7fff001fee7f = t278;
    *(uint8_t*)0x7fff001fee7e = t279;
    *(uint8_t*)0x7fff001fee7d = t280;
    *(uint8_t*)0x7fff001fee7c = t281;
    *(uint8_t*)0x7fff001fee7b = t282;
    *(uint8_t*)0x7fff001fee7a = t283;
    *(uint8_t*)0x7fff001fee79 = t284;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001feebf = t292;
    *(uint8_t*)0x7fff001feebe = t293;
    *(uint8_t*)0x7fff001feebd = t294;
    *(uint8_t*)0x7fff001feebc = t295;
    *(uint8_t*)0x7fff001feebb = t296;
    *(uint8_t*)0x7fff001feeba = t297;
    *(uint8_t*)0x7fff001feeb9 = t298;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t299;
    *(uint8_t*)0x7fff001feec6 = t300;
    *(uint8_t*)0x7fff001feec5 = t301;
    *(uint8_t*)0x7fff001feec4 = t302;
    *(uint8_t*)0x7fff001feec3 = t303;
    *(uint8_t*)0x7fff001feec2 = t304;
    *(uint8_t*)0x7fff001feec1 = t305;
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
    *(uint8_t*)0x7fff001feee7 = t306;
    *(uint8_t*)0x7fff001feee6 = t307;
    *(uint8_t*)0x7fff001feee5 = t308;
    *(uint8_t*)0x7fff001feee4 = t309;
    *(uint8_t*)0x7fff001feee3 = t310;
    *(uint8_t*)0x7fff001feee2 = t311;
    *(uint8_t*)0x7fff001feee1 = t312;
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
    *(uint8_t*)0x7fff001feeff = t313;
    *(uint8_t*)0x7fff001feefe = t314;
    *(uint8_t*)0x7fff001feefd = t315;
    *(uint8_t*)0x7fff001feefc = t316;
    *(uint8_t*)0x7fff001feefb = t317;
    *(uint8_t*)0x7fff001feefa = t318;
    *(uint8_t*)0x7fff001feef9 = t319;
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
    *(uint8_t*)0x7fff001fef0f = t320;
    *(uint8_t*)0x7fff001fef0e = t321;
    *(uint8_t*)0x7fff001fef0d = t322;
    *(uint8_t*)0x7fff001fef0c = t323;
    *(uint8_t*)0x7fff001fef0b = t324;
    *(uint8_t*)0x7fff001fef0a = t325;
    *(uint8_t*)0x7fff001fef09 = t326;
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
    *(uint8_t*)0x7fff001fef37 = t327;
    *(uint8_t*)0x7fff001fef36 = t328;
    *(uint8_t*)0x7fff001fef35 = t329;
    *(uint8_t*)0x7fff001fef34 = t330;
    *(uint8_t*)0x7fff001fef33 = t331;
    *(uint8_t*)0x7fff001fef32 = t332;
    *(uint8_t*)0x7fff001fef31 = t333;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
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
    *(uint8_t*)0x7fff001fef7f = t341;
    *(uint8_t*)0x7fff001fef7e = t342;
    *(uint8_t*)0x7fff001fef7d = t343;
    *(uint8_t*)0x7fff001fef7c = t344;
    *(uint8_t*)0x7fff001fef7b = t345;
    *(uint8_t*)0x7fff001fef7a = t346;
    *(uint8_t*)0x7fff001fef79 = t347;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t348;
    *(uint8_t*)0x7fff001fefbe = t349;
    *(uint8_t*)0x7fff001fefbd = t350;
    *(uint8_t*)0x7fff001fefbc = t351;
    *(uint8_t*)0x7fff001fefbb = t352;
    *(uint8_t*)0x7fff001fefba = t353;
    *(uint8_t*)0x7fff001fefb9 = t354;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b31bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180e31378: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180e31389: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805ca38e: push rbp
    *(uint8_t*)0x7fff001fee37 = t348;
    *(uint8_t*)0x7fff001fee36 = t349;
    *(uint8_t*)0x7fff001fee35 = t350;
    *(uint8_t*)0x7fff001fee34 = t351;
    *(uint8_t*)0x7fff001fee33 = t352;
    *(uint8_t*)0x7fff001fee32 = t353;
    *(uint8_t*)0x7fff001fee31 = t354;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ca3bd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x440629453572263b;

    // 0x1805ca3d0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x440629453572263c;

    // 0x1805ca3e6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x64bbae4ad6ac88c4;

    // 0x1805ca3ed: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x1805ca405: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x64bbae4ad6ac88c3;

    // 0x1805ca40b: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x1805ca489: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2933;

    // 0x1805ca4c8: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2839;

    // 0x1805ca51a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1f0b52f02f97dd41;

    // 0x1805ca527: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3205;

    // 0x1805ca53c: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2867;

    // 0x1805ca547: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v3240;

    // 0x1805ca552: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xa1;
    *(uint8_t*)0x7fff001fed76 = 0x6b;
    *(uint8_t*)0x7fff001fed75 = 0xc9;
    *(uint8_t*)0x7fff001fed74 = 0x73;
    *(uint8_t*)0x7fff001fed73 = 0x24;
    *(uint8_t*)0x7fff001fed72 = 0x4b;
    *(uint8_t*)0x7fff001fed71 = 0xde;
    *(uint64_t*)0x7fff001fed70 = v3259;

    // 0x1805ca561: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t355;
    *(uint8_t*)0x7fff001fedf6 = t356;
    *(uint8_t*)0x7fff001fedf5 = t357;
    *(uint8_t*)0x7fff001fedf4 = t358;
    *(uint8_t*)0x7fff001fedf3 = t359;
    *(uint8_t*)0x7fff001fedf2 = t360;
    *(uint8_t*)0x7fff001fedf1 = t361;
    *(uint64_t*)0x7fff001fedf0 = v3274;

    // 0x1805ca569: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t362;
    *(uint8_t*)0x7fff001fedee = t363;
    *(uint8_t*)0x7fff001feded = t364;
    *(uint8_t*)0x7fff001fedec = t365;
    *(uint8_t*)0x7fff001fedeb = t366;
    *(uint8_t*)0x7fff001fedea = t367;
    *(uint8_t*)0x7fff001fede9 = t368;
    *(uint64_t*)0x7fff001fede8 = v3287;

    // 0x1805ca574: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t369;
    *(uint8_t*)0x7fff001fecfe = t370;
    *(uint8_t*)0x7fff001fecfd = t371;
    *(uint8_t*)0x7fff001fecfc = t372;
    *(uint8_t*)0x7fff001fecfb = t373;
    *(uint8_t*)0x7fff001fecfa = t374;
    *(uint8_t*)0x7fff001fecf9 = t375;
    *(uint64_t*)0x7fff001fecf8 = v3300;

    // 0x1805ca597: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t376;
    *(uint8_t*)0x7fff001fee16 = t377;
    *(uint8_t*)0x7fff001fee15 = t378;
    *(uint8_t*)0x7fff001fee14 = t379;
    *(uint8_t*)0x7fff001fee13 = t380;
    *(uint8_t*)0x7fff001fee12 = t381;
    *(uint8_t*)0x7fff001fee11 = t382;
    *(uint64_t*)0x7fff001fee10 = v3319;

    // 0x1805ca5a2: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t383;
    *(uint8_t*)0x7fff001fed1e = t384;
    *(uint8_t*)0x7fff001fed1d = t385;
    *(uint8_t*)0x7fff001fed1c = t386;
    *(uint8_t*)0x7fff001fed1b = t387;
    *(uint8_t*)0x7fff001fed1a = t388;
    *(uint8_t*)0x7fff001fed19 = t389;
    *(uint64_t*)0x7fff001fed18 = v3332;

    // 0x1805ca5b0: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3345;

    // 0x1805ca5be: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3358;

    // 0x1805ca5cc: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t390;
    *(uint8_t*)0x7fff001fed86 = t391;
    *(uint8_t*)0x7fff001fed85 = t392;
    *(uint8_t*)0x7fff001fed84 = t393;
    *(uint8_t*)0x7fff001fed83 = t394;
    *(uint8_t*)0x7fff001fed82 = t395;
    *(uint8_t*)0x7fff001fed81 = t396;
    *(uint64_t*)0x7fff001fed80 = v3371;

    // 0x1805ca5da: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3384;

    // 0x1805ca5e8: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3397;

    // 0x1805ca5ef: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t397;
    *(uint8_t*)0x7fff001fed0e = t398;
    *(uint8_t*)0x7fff001fed0d = t399;
    *(uint8_t*)0x7fff001fed0c = t400;
    *(uint8_t*)0x7fff001fed0b = t401;
    *(uint8_t*)0x7fff001fed0a = t402;
    *(uint8_t*)0x7fff001fed09 = t403;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x1805ca6ab: movdqu xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1805ca6ba: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1ca19c94a1be42eb;

    // 0x1805ca6bd: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x1805ca6ce: cmp r14, rax
    *(bytes<0>*)<sym> = 0x1ca19c94a1be42ec;

    // 0x1805ca6fc: mov qword ptr [r8 + r13], rbx
    *(uint8_t*)0xf = t404;
    *(uint8_t*)0xe = t405;
    *(uint8_t*)0xd = t406;
    *(uint8_t*)0xc = t407;
    *(uint8_t*)0xb = t408;
    *(uint8_t*)0xa = t409;
    *(uint8_t*)0x9 = t410;
    *(uint64_t*)0x8 = v3313;

    // 0x1805ca707: mov qword ptr [rdi + r13], rbx
    *(uint8_t*)0x7 = t404;
    *(uint8_t*)0x6 = t405;
    *(uint8_t*)0x5 = t406;
    *(uint8_t*)0x4 = t407;
    *(uint8_t*)0x3 = t408;
    *(uint8_t*)0x2 = t409;
    *(uint8_t*)0x1 = t410;
    *(uint64_t*)0x0 = v3313;

    // 0x1805ca70b: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t404;
    *(uint8_t*)0x7fff001fed06 = t405;
    *(uint8_t*)0x7fff001fed05 = t406;
    *(uint8_t*)0x7fff001fed04 = t407;
    *(uint8_t*)0x7fff001fed03 = t408;
    *(uint8_t*)0x7fff001fed02 = t409;
    *(uint8_t*)0x7fff001fed01 = t410;
    *(uint64_t*)0x7fff001fed00 = v3313;

    // 0x1805ca733: mov qword ptr [rax + r13], rbx
    *(uint8_t*)0x17 = t404;
    *(uint8_t*)0x16 = t405;
    *(uint8_t*)0x15 = t406;
    *(uint8_t*)0x14 = t407;
    *(uint8_t*)0x13 = t408;
    *(uint8_t*)0x12 = t409;
    *(uint8_t*)0x11 = t410;
    *(uint64_t*)0x10 = v3313;

    // 0x1805ca78e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3852;

    // 0x1805ca796: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xff;
    *(uint8_t*)0x7fff001fee0e = 0xff;
    *(uint8_t*)0x7fff001fee0d = 0xe0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0xe0;
    *(uint8_t*)0x7fff001fee09 = 0x17;
    *(uint64_t*)0x7fff001fee08 = v3871;

    // 0x1805ca79e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3886;

    // 0x1805ca7a5: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3655;

    // 0x1805ca7b3: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t411;
    *(uint8_t*)0x7fff001fee06 = t412;
    *(uint8_t*)0x7fff001fee05 = t413;
    *(uint8_t*)0x7fff001fee04 = t414;
    *(uint8_t*)0x7fff001fee03 = t415;
    *(uint8_t*)0x7fff001fee02 = t416;
    *(uint8_t*)0x7fff001fee01 = t417;
    *(uint64_t*)0x7fff001fee00 = v3926;

    // 0x1805ca7bb: lea eax, [rcx + 8]
    *(bytes<0>*)<sym> = t418;

    // 0x1805ca7be: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t419;

    // 0x1805ca7c9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = v1183;
    *(uint8_t*)0x7fff001fedbe = v1181;
    *(uint8_t*)0x7fff001fedbd = v1179;
    *(uint8_t*)0x7fff001fedbc = v1177;
    *(uint8_t*)0x7fff001fedbb = v1175;
    *(uint8_t*)0x7fff001fedba = v1173;
    *(uint8_t*)0x7fff001fedb9 = v1171;
    *(uint64_t*)0x7fff001fedb8 = v3945;

    // 0x1805ca7d3: cmp eax, 8
    *(bytes<0>*)<sym> = t420;

    // 0x1805ca7d9: add edi, ecx
    *(bytes<0>*)<sym> = t421;

    // 0x1805ca7ec: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t422;

    // 0x1805ca807: movzx eax, cl
    *(bytes<0>*)<sym> = t423;
    *(bytes<0>*)<sym> = t424;

    // 0x1805ca8b6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t425;
    *(uint8_t*)0x7fff001fed3e = t426;
    *(uint8_t*)0x7fff001fed3d = t427;
    *(uint8_t*)0x7fff001fed3c = t428;
    *(uint8_t*)0x7fff001fed3b = t429;
    *(uint8_t*)0x7fff001fed3a = t430;
    *(uint8_t*)0x7fff001fed39 = t431;
    *(uint64_t*)0x7fff001fed38 = v4265;

    // 0x1805ca8d2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4290;

    // 0x1805ca8f7: cmp r8, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x1805ca8fd: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t433;
    *(uint8_t*)0x7fff001fee2b = t433;

    // 0x1805ca939: cmp r10, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x1805ca940: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t435;
    *(uint8_t*)0x7fff001fee2c = t435;

    // 0x1805ca97d: cmp r10, rcx
    *(bytes<0>*)<sym> = t436;

    // 0x1805ca984: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t437;
    *(uint8_t*)0x7fff001fee2d = t437;

    // 0x1805ca9b4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t438;
    *(uint8_t*)0x7fff001fed26 = t439;
    *(uint8_t*)0x7fff001fed25 = t440;
    *(uint8_t*)0x7fff001fed24 = t441;
    *(uint8_t*)0x7fff001fed23 = t442;
    *(uint8_t*)0x7fff001fed22 = t443;
    *(uint8_t*)0x7fff001fed21 = t444;
    *(uint64_t*)0x7fff001fed20 = v4542;

    // 0x1805ca9d1: mov eax, r14d
    *(bytes<0>*)<sym> = t445;

    // 0x1805ca9d9: movzx eax, al
    *(bytes<0>*)<sym> = t446;
    *(bytes<0>*)<sym> = t447;

    // 0x1805ca9dc: and eax, r15d
    *(bytes<0>*)<sym> = t448;

    // 0x1805ca9df: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t449;
    *(uint8_t*)0x7fff001fedb6 = t450;
    *(uint8_t*)0x7fff001fedb5 = t451;
    *(uint8_t*)0x7fff001fedb4 = t452;
    *(uint8_t*)0x7fff001fedb3 = t453;
    *(uint8_t*)0x7fff001fedb2 = t454;
    *(uint8_t*)0x7fff001fedb1 = t455;
    *(uint64_t*)0x7fff001fedb0 = v4610;

    // 0x1805caa45: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0xf4;
    *(uint8_t*)0x7fff001fedde = 0x45;
    *(uint8_t*)0x7fff001feddd = 0x29;
    *(uint8_t*)0x7fff001feddc = 0xb;
    *(uint8_t*)0x7fff001feddb = 0xa7;
    *(uint8_t*)0x7fff001fedda = 0x39;
    *(uint8_t*)0x7fff001fedd9 = 0x6d;
    *(uint64_t*)0x7fff001fedd8 = v4286;

    // 0x1805caa66: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4776;

    // 0x1805caa86: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x9f;
    *(uint8_t*)0x7fff001fed4e = 0x63;
    *(uint8_t*)0x7fff001fed4d = 0xdd;
    *(uint8_t*)0x7fff001fed4c = 0xe5;
    *(uint8_t*)0x7fff001fed4b = 0xf4;
    *(uint8_t*)0x7fff001fed4a = 0x90;
    *(uint8_t*)0x7fff001fed49 = 0x27;
    *(uint64_t*)0x7fff001fed48 = v4811;

    // 0x1805caa93: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4829;

    // 0x1805caad6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x15;
    *(uint8_t*)0x7fff001fed56 = 0x14;
    *(uint8_t*)0x7fff001fed55 = 0x2b;
    *(uint8_t*)0x7fff001fed54 = 0x94;
    *(uint8_t*)0x7fff001fed53 = 0x23;
    *(uint8_t*)0x7fff001fed52 = 0x6d;
    *(uint8_t*)0x7fff001fed51 = 0x5d;
    *(uint64_t*)0x7fff001fed50 = v4904;

    // 0x1805caae0: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1805cab27: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x7f;
    *(uint8_t*)0x7fff001fed5e = 0x8d;
    *(uint8_t*)0x7fff001fed5d = 0x48;
    *(uint8_t*)0x7fff001fed5c = 0x81;
    *(uint8_t*)0x7fff001fed5b = 0xa8;
    *(uint8_t*)0x7fff001fed5a = 0x7f;
    *(uint8_t*)0x7fff001fed59 = 0xe6;
    *(uint64_t*)0x7fff001fed58 = v5009;

    // 0x1805cab34: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1805cab63: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x3f;
    *(uint8_t*)0x7fff001fed2e = 0x1f;
    *(uint8_t*)0x7fff001fed2d = 0xe5;
    *(uint8_t*)0x7fff001fed2c = 0xe8;
    *(uint8_t*)0x7fff001fed2b = 0x1d;
    *(uint8_t*)0x7fff001fed2a = 0xbf;
    *(uint8_t*)0x7fff001fed29 = 0x6;
    *(uint64_t*)0x7fff001fed28 = v5087;

    // 0x1805cab70: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t456;
    *(uint8_t*)0x7fff001fed6e = t457;
    *(uint8_t*)0x7fff001fed6d = t458;
    *(uint8_t*)0x7fff001fed6c = t459;
    *(uint8_t*)0x7fff001fed6b = t460;
    *(uint8_t*)0x7fff001fed6a = t461;
    *(uint8_t*)0x7fff001fed69 = t462;
    *(uint64_t*)0x7fff001fed68 = v4674;

    // 0x1805cab7d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t463;
    *(uint8_t*)0x7fff001fed66 = t464;
    *(uint8_t*)0x7fff001fed65 = t465;
    *(uint8_t*)0x7fff001fed64 = t466;
    *(uint8_t*)0x7fff001fed63 = t467;
    *(uint8_t*)0x7fff001fed62 = t468;
    *(uint8_t*)0x7fff001fed61 = t469;
    *(uint64_t*)0x7fff001fed60 = v4793;

    // 0x1805cabf4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5263;

    // 0x1805cac26: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5320;

    // 0x1805cac3b: cmp r14, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x1805cac41: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t471;
    *(uint8_t*)0x7fff001fee2f = t471;

    // 0x1805cac7f: cmp r14, rcx
    *(bytes<0>*)<sym> = t472;

    // 0x1805cac85: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5435;

    // 0x1805cacb8: mov edi, edx
    *(bytes<0>*)<sym> = t473;

    // 0x1805cacd0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x1805cacd7: mov dword ptr [rbp - 0x5c], r15d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t475;
    *(uint32_t*)0x7fff001fedd4 = t476;

    // 0x1805cad0c: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x60000000044f = t477;
    *(uint8_t*)0x60000000044e = t478;
    *(uint8_t*)0x60000000044d = t479;
    *(uint8_t*)0x60000000044c = t480;
    *(uint8_t*)0x60000000044b = t481;
    *(uint8_t*)0x60000000044a = t482;
    *(uint8_t*)0x600000000449 = t483;
    *(uint64_t*)0x600000000448 = v5587;

    // 0x1805cad18: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x600000000457 = 0x0;
    *(uint8_t*)0x600000000456 = 0x0;
    *(uint8_t*)0x600000000455 = 0x0;
    *(uint8_t*)0x600000000454 = 0x0;
    *(uint8_t*)0x600000000453 = 0x0;
    *(uint8_t*)0x600000000452 = 0x0;
    *(uint8_t*)0x600000000451 = 0x0;
    *(uint64_t*)0x600000000450 = v5604;

    // 0x1805cad5e: movzx edx, dil
    *(bytes<0>*)<sym> = t484;
    *(bytes<0>*)<sym> = t485;

    // 0x1805cad62: and edx, r15d
    *(bytes<0>*)<sym> = t486;

    // 0x1805cad6c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t487;
    *(uint8_t*)0x7fff001fee26 = t488;
    *(uint8_t*)0x7fff001fee25 = t489;
    *(uint8_t*)0x7fff001fee24 = t490;
    *(uint8_t*)0x7fff001fee23 = t491;
    *(uint8_t*)0x7fff001fee22 = t492;
    *(uint8_t*)0x7fff001fee21 = t493;
    *(uint64_t*)0x7fff001fee20 = v5710;

    // 0x1805cad76: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t494;
    *(uint8_t*)0x7fff001fedfe = t495;
    *(uint8_t*)0x7fff001fedfd = t496;
    *(uint8_t*)0x7fff001fedfc = t497;
    *(uint8_t*)0x7fff001fedfb = t498;
    *(uint8_t*)0x7fff001fedfa = t499;
    *(uint8_t*)0x7fff001fedf9 = t500;
    *(uint64_t*)0x7fff001fedf8 = v5734;

    // 0x1805cadbd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t501;
    *(uint8_t*)0x7fff001fee06 = t502;
    *(uint8_t*)0x7fff001fee05 = t503;
    *(uint8_t*)0x7fff001fee04 = t504;
    *(uint8_t*)0x7fff001fee03 = t505;
    *(uint8_t*)0x7fff001fee02 = t506;
    *(uint8_t*)0x7fff001fee01 = t507;
    *(uint64_t*)0x7fff001fee00 = v5811;

    // 0x1805cadd6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t508;
    *(uint8_t*)0x7fff001fede6 = t509;
    *(uint8_t*)0x7fff001fede5 = t510;
    *(uint8_t*)0x7fff001fede4 = t511;
    *(uint8_t*)0x7fff001fede3 = t512;
    *(uint8_t*)0x7fff001fede2 = t513;
    *(uint8_t*)0x7fff001fede1 = t514;
    *(uint64_t*)0x7fff001fede0 = v5853;

    // 0x1805cadeb: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = t515;
    *(uint8_t*)0x7fff001fee46 = t516;
    *(uint8_t*)0x7fff001fee45 = t517;
    *(uint8_t*)0x7fff001fee44 = t518;
    *(uint8_t*)0x7fff001fee43 = t519;
    *(uint8_t*)0x7fff001fee42 = t520;
    *(uint8_t*)0x7fff001fee41 = t521;
    *(uint64_t*)0x7fff001fee40 = v5742;

    // 0x1805cadee: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t522;
    *(uint8_t*)0x7fff001fee7e = t523;
    *(uint8_t*)0x7fff001fee7d = t524;
    *(uint8_t*)0x7fff001fee7c = t525;
    *(uint8_t*)0x7fff001fee7b = t526;
    *(uint8_t*)0x7fff001fee7a = t527;
    *(uint8_t*)0x7fff001fee79 = t528;
    *(uint64_t*)0x7fff001fee78 = v5877;

    // 0x1805cae5e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0xa;
    *(uint8_t*)0x7fff001fedf6 = 0xec;
    *(uint8_t*)0x7fff001fedf5 = 0xe3;
    *(uint8_t*)0x7fff001fedf4 = 0x12;
    *(uint8_t*)0x7fff001fedf3 = 0x73;
    *(uint8_t*)0x7fff001fedf2 = 0x2e;
    *(uint8_t*)0x7fff001fedf1 = 0xa3;
    *(uint64_t*)0x7fff001fedf0 = v5994;

    // 0x1805cae6f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0xd3;
    *(uint8_t*)0x7fff001fedee = 0x43;
    *(uint8_t*)0x7fff001feded = 0x4e;
    *(uint8_t*)0x7fff001fedec = 0x3;
    *(uint8_t*)0x7fff001fedeb = 0x97;
    *(uint8_t*)0x7fff001fedea = 0x9d;
    *(uint8_t*)0x7fff001fede9 = 0x38;
    *(uint64_t*)0x7fff001fede8 = v6014;

    // 0x1805cae76: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t529;
    *(uint8_t*)0x7fff001fee16 = t530;
    *(uint8_t*)0x7fff001fee15 = t531;
    *(uint8_t*)0x7fff001fee14 = t532;
    *(uint8_t*)0x7fff001fee13 = t533;
    *(uint8_t*)0x7fff001fee12 = t534;
    *(uint8_t*)0x7fff001fee11 = t535;
    *(uint64_t*)0x7fff001fee10 = v6033;

    // 0x1805caeb3: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t536;
    *(uint8_t*)0x7fff001feebe = t537;
    *(uint8_t*)0x7fff001feebd = t538;
    *(uint8_t*)0x7fff001feebc = t539;
    *(uint8_t*)0x7fff001feebb = t540;
    *(uint8_t*)0x7fff001feeba = t541;
    *(uint8_t*)0x7fff001feeb9 = t542;
    *(uint64_t*)0x7fff001feeb8 = v6141;

    // 0x1805caf2e: cmp rax, r12
    *(bytes<0>*)<sym> = t543;

    // 0x1805caf31: adc edi, 0
    *(bytes<0>*)<sym> = t544;

    // 0x1805caf7c: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t545;
    *(uint8_t*)0x7fff001feec6 = t546;
    *(uint8_t*)0x7fff001feec5 = t547;
    *(uint8_t*)0x7fff001feec4 = t548;
    *(uint8_t*)0x7fff001feec3 = t549;
    *(uint8_t*)0x7fff001feec2 = t550;
    *(uint8_t*)0x7fff001feec1 = t551;
    *(uint64_t*)0x7fff001feec0 = v6424;

    // 0x1805cafab: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t552;
    *(uint8_t*)0x7fff001feee6 = t553;
    *(uint8_t*)0x7fff001feee5 = t554;
    *(uint8_t*)0x7fff001feee4 = t555;
    *(uint8_t*)0x7fff001feee3 = t556;
    *(uint8_t*)0x7fff001feee2 = t557;
    *(uint8_t*)0x7fff001feee1 = t558;
    *(uint64_t*)0x7fff001feee0 = v6486;

    // 0x1805cafdb: mov edi, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t476;

    // 0x1805caffa: mov r13d, edi
    *(bytes<0>*)<sym> = t559;

    // 0x1805cb008: movzx edi, cl
    *(bytes<0>*)<sym> = t560;
    *(bytes<0>*)<sym> = t561;

    // 0x1805cb00b: and edi, dword ptr [rbp - 0x14]
    *(bytes<0>*)<sym> = t562;

    // 0x1805cb01b: movzx ecx, r13b
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1805cb026: and ebx, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x1805cb058: mov qword ptr [r15 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6714;

    // 0x1805cb05f: mov qword ptr [r15 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v6722;

    // 0x1805cb08a: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t566;
    *(uint8_t*)0x7fff001fefb6 = t567;
    *(uint8_t*)0x7fff001fefb5 = t568;
    *(uint8_t*)0x7fff001fefb4 = t569;
    *(uint8_t*)0x7fff001fefb3 = t570;
    *(uint8_t*)0x7fff001fefb2 = t571;
    *(uint8_t*)0x7fff001fefb1 = t572;
    *(uint64_t*)0x7fff001fefb0 = v6778;

    // 0x1805cb0a6: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t573;
    *(uint8_t*)0x7fff001fefbe = t574;
    *(uint8_t*)0x7fff001fefbd = t575;
    *(uint8_t*)0x7fff001fefbc = t576;
    *(uint8_t*)0x7fff001fefbb = t577;
    *(uint8_t*)0x7fff001fefba = t578;
    *(uint8_t*)0x7fff001fefb9 = t579;
    *(uint64_t*)0x7fff001fefb8 = v6813;

    // 0x1805cb0e6: mov qword ptr [r15 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v6879;

    // 0x1805cb0ed: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6887;

    // 0x1805cb130: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t580;
    *(uint8_t*)0x7fff001fefde = t581;
    *(uint8_t*)0x7fff001fefdd = t582;
    *(uint8_t*)0x7fff001fefdc = t583;
    *(uint8_t*)0x7fff001fefdb = t584;
    *(uint8_t*)0x7fff001fefda = t585;
    *(uint8_t*)0x7fff001fefd9 = t586;
    *(uint64_t*)0x7fff001fefd8 = v6957;

    // 0x1805cb14b: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6986;

    // 0x1803bb9c8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x1803bb9cd;

    // 0x1803bb9d5: call 0x180059c02
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x1803bb9da;

    // 0x180059c02: push r15
    *(uint8_t*)0x7fff001feff7 = t587;
    *(uint8_t*)0x7fff001feff6 = t588;
    *(uint8_t*)0x7fff001feff5 = t589;
    *(uint8_t*)0x7fff001feff4 = t590;
    *(uint8_t*)0x7fff001feff3 = t591;
    *(uint8_t*)0x7fff001feff2 = t592;
    *(uint8_t*)0x7fff001feff1 = t593;
    *(uint64_t*)0x7fff001feff0 = v7259;

    // 0x180059c04: push r14
    *(uint8_t*)0x7fff001fefef = t594;
    *(uint8_t*)0x7fff001fefee = t595;
    *(uint8_t*)0x7fff001fefed = t596;
    *(uint8_t*)0x7fff001fefec = t597;
    *(uint8_t*)0x7fff001fefeb = t598;
    *(uint8_t*)0x7fff001fefea = t599;
    *(uint8_t*)0x7fff001fefe9 = t600;
    *(uint64_t*)0x7fff001fefe8 = v7263;

    // 0x180059c06: push r13
    *(uint8_t*)0x7fff001fefe7 = t601;
    *(uint8_t*)0x7fff001fefe6 = t602;
    *(uint8_t*)0x7fff001fefe5 = t603;
    *(uint8_t*)0x7fff001fefe4 = t604;
    *(uint8_t*)0x7fff001fefe3 = t605;
    *(uint8_t*)0x7fff001fefe2 = t606;
    *(uint8_t*)0x7fff001fefe1 = t607;
    *(uint64_t*)0x7fff001fefe0 = v7283;

    // 0x180059c08: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7273;

    // 0x180059c0a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t608;
    *(uint8_t*)0x7fff001fefd6 = t609;
    *(uint8_t*)0x7fff001fefd5 = t610;
    *(uint8_t*)0x7fff001fefd4 = t611;
    *(uint8_t*)0x7fff001fefd3 = t612;
    *(uint8_t*)0x7fff001fefd2 = t613;
    *(uint8_t*)0x7fff001fefd1 = t614;
    *(uint64_t*)0x7fff001fefd0 = v7279;

    // 0x180059c0b: push rdi
    *(uint8_t*)0x7fff001fefcf = t615;
    *(uint8_t*)0x7fff001fefce = t616;
    *(uint8_t*)0x7fff001fefcd = t617;
    *(uint8_t*)0x7fff001fefcc = t618;
    *(uint8_t*)0x7fff001fefcb = t619;
    *(uint8_t*)0x7fff001fefca = t620;
    *(uint8_t*)0x7fff001fefc9 = t621;
    *(uint64_t*)0x7fff001fefc8 = v7237;

    // 0x180059c0c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t622;
    *(uint8_t*)0x7fff001fefc6 = t623;
    *(uint8_t*)0x7fff001fefc5 = t624;
    *(uint8_t*)0x7fff001fefc4 = t625;
    *(uint8_t*)0x7fff001fefc3 = t626;
    *(uint8_t*)0x7fff001fefc2 = t627;
    *(uint8_t*)0x7fff001fefc1 = t628;
    *(uint64_t*)0x7fff001fefc0 = v7293;

    // 0x180059c0d: push rbx
    *(uint8_t*)0x7fff001fefbf = t629;
    *(uint8_t*)0x7fff001fefbe = t630;
    *(uint8_t*)0x7fff001fefbd = t631;
    *(uint8_t*)0x7fff001fefbc = t632;
    *(uint8_t*)0x7fff001fefbb = t633;
    *(uint8_t*)0x7fff001fefba = t634;
    *(uint8_t*)0x7fff001fefb9 = t635;
    *(uint64_t*)0x7fff001fefb8 = v7271;

    // 0x180059c1c: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fef8f = t636;
    *(uint8_t*)0x7fff001fef8e = t637;
    *(uint8_t*)0x7fff001fef8d = t638;
    *(uint8_t*)0x7fff001fef8c = t639;
    *(uint8_t*)0x7fff001fef8b = t640;
    *(uint8_t*)0x7fff001fef8a = t641;
    *(uint8_t*)0x7fff001fef89 = t642;
    *(uint64_t*)0x7fff001fef88 = v7251;

    // 0x180059c3c: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x180059c83: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v7536;

    // 0x180059cdf: mov qword ptr [rsp + 0x48], r8
    *(uint8_t*)0x7fff001fefaf = t650;
    *(uint8_t*)0x7fff001fefae = t651;
    *(uint8_t*)0x7fff001fefad = t652;
    *(uint8_t*)0x7fff001fefac = t653;
    *(uint8_t*)0x7fff001fefab = t654;
    *(uint8_t*)0x7fff001fefaa = t655;
    *(uint8_t*)0x7fff001fefa9 = t656;
    *(uint64_t*)0x7fff001fefa8 = v7606;

    // 0x180059cfc: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fefa7 = t657;
    *(uint8_t*)0x7fff001fefa6 = t658;
    *(uint8_t*)0x7fff001fefa5 = t659;
    *(uint8_t*)0x7fff001fefa4 = t660;
    *(uint8_t*)0x7fff001fefa3 = t661;
    *(uint8_t*)0x7fff001fefa2 = t662;
    *(uint8_t*)0x7fff001fefa1 = t663;
    *(uint64_t*)0x7fff001fefa0 = v7632;

    // 0x180059d19: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fef9f = t664;
    *(uint8_t*)0x7fff001fef9e = t665;
    *(uint8_t*)0x7fff001fef9d = t666;
    *(uint8_t*)0x7fff001fef9c = t667;
    *(uint8_t*)0x7fff001fef9b = t668;
    *(uint8_t*)0x7fff001fef9a = t669;
    *(uint8_t*)0x7fff001fef99 = t670;
    *(uint64_t*)0x7fff001fef98 = v7659;

    // 0x180059d36: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef97 = t671;
    *(uint8_t*)0x7fff001fef96 = t672;
    *(uint8_t*)0x7fff001fef95 = t673;
    *(uint8_t*)0x7fff001fef94 = t674;
    *(uint8_t*)0x7fff001fef93 = t675;
    *(uint8_t*)0x7fff001fef92 = t676;
    *(uint8_t*)0x7fff001fef91 = t677;
    *(uint64_t*)0x7fff001fef90 = v7686;

    // 0x180059d6b: call qword ptr [rsp + 0x40]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x80;
    *(uint8_t*)0x7fff001fef5a = 0x5;
    *(uint8_t*)0x7fff001fef59 = 0x9d;
    *(uint64_t*)0x7fff001fef58 = 0x180059d6f;
```
