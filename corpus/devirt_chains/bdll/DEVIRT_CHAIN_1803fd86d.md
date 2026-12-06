# Devirtualized pseudocode — chain bdll_1803fd86d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fd86d` |
| seed | `0x4fe50bd69863a016` |
| insns_emulated | `3594` |
| expected_insns | `884` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd9594a7e9659b343` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 867 |
| raw mem_writes | 6493 |
| stmts after lifting | 2248 |
| constant-only writes before fold | 1289 |
| constant-only writes after fold  | 1289 |
| byte-stores coalesced | 128 |
| stmts killed by DCE | 603 |
| CSE duplicate RHS avoided | 77 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xeec33eb11e2423e3
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xd9594a7e9659b345
```

## CSE common sub-expressions

```
    t1 = (v2794 - v2792)
    t2 = concat(extract<63:8>(v2247), 0x1)
    t3 = (v2796 - v3425)
    t4 = (v3440 + v3432)
    t5 = (v3425 + v2792)
    t6 = (v3454 + v3450)
    t7 = (v3657 - v3483)
    t8 = (v3669 + v3659)
    t9 = (v3684 + v3676)
   t10 = (v3739 + v3659)
   t11 = (v3754 + v3746)
   t12 = (v3319 - v3483)
   t13 = zext<?>(v3947)
   t14 = zext<?>(v3950)
   t15 = (v3958 >> 0x1e)
   t16 = concat(0x0, ((v3989 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v3997)
   t18 = (v4006 << 0x1e)
   t19 = (v3951 | v4008)
   t20 = (v4022 >> 0x3c)
   t21 = concat(extract<63:8>(v3313), ((v4036 == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, (((v3989 == 1) ? 0x1 : 0x0) & ((v4036 == 1) ? 0x1 : 0x0)))
   t23 = concat(0x0, ((((v3989 == 1) ? 0x1 : 0x0) & ((v4036 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4024)))
   t24 = (v4055 & v4015)
   t25 = zext<?>(v4065)
   t26 = (v4066 << 0x3c)
   t27 = (v4057 - v3926)
   t28 = (v4075 + v4068)
   t29 = (v4155 ^ v4153)
   t30 = (v4157 * v4153)
   t31 = (v4168 >> 0x3c)
   t32 = (v4177 >> 0x20)
   t33 = (v4179 >> (zext<64>(extract<7:0>(v4170)) & 0x3f))
   t34 = (v4186 ^ v4164)
   t35 = (v4203 * v4153)
   t36 = (v4216 ^ v4214)
   t37 = (v4218 * v4214)
   t38 = (v4229 >> 0x3c)
   t39 = (v4238 >> 0x20)
   t40 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t41 = (v4247 ^ v4225)
   t42 = (v4254 * v4214)
   t43 = (v4210 ^ v4261)
   t44 = concat(extract<63:8>(v3313), ((v4337 == 1) ? 0x1 : 0x0))
   t45 = (v4347 ^ v4345)
   t46 = (v4349 * v4345)
   t47 = (v4360 >> 0x3c)
   t48 = (v4369 >> 0x20)
   t49 = (v4371 >> (zext<64>(extract<7:0>(v4362)) & 0x3f))
   t50 = (v4378 ^ v4356)
   t51 = (v4385 * v4345)
   t52 = (v4392 ^ v4261)
   t53 = concat(0x7afdeb774e80db, ((v4411 == 1) ? 0x1 : 0x0))
   t54 = (v4421 ^ v4419)
   t55 = (v4423 * v4419)
   t56 = (v4434 >> 0x3c)
   t57 = (v4443 >> 0x20)
   t58 = (v4445 >> (zext<64>(extract<7:0>(v4436)) & 0x3f))
   t59 = (v4452 ^ v4430)
   t60 = (v4459 * v4419)
   t61 = (v4466 ^ v4261)
   t62 = concat(extract<63:8>(v4470), ((v4485 == 1) ? 0x1 : 0x0))
   t63 = (v3272 ^ v4493)
   t64 = (v4495 * v4493)
   t65 = (v4506 >> 0x3c)
   t66 = (v4515 >> 0x20)
   t67 = (v4517 >> (zext<64>(extract<7:0>(v4508)) & 0x3f))
   t68 = (v4524 ^ v4502)
   t69 = (v4531 * v4493)
   t70 = (v4538 ^ v4261)
   t71 = (v4578 + v4570)
   t72 = zext<?>(v4588)
   t73 = concat(extract<63:8>(v4589), (((v4411 == 1) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)))
   t74 = concat(extract<63:8>(v4589), ((((v4411 == 1) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) & ((v4485 == 1) ? 0x1 : 0x0)))
   t75 = zext<?>(v4606)
   t76 = concat(extract<63:8>(v3313), 0x0)
   t77 = (v5160 ^ v5156)
   t78 = (v5162 * v5156)
   t79 = (v5173 >> 0x3c)
   t80 = (v5182 >> 0x20)
   t81 = (v5184 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
   t82 = (v5200 ^ v5198)
   t83 = (v5202 * v5198)
   t84 = (v5213 >> 0x3c)
   t85 = (v5222 >> 0x20)
   t86 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t87 = (v5191 ^ v5169)
   t88 = (v5238 * v5156)
   t89 = (v5231 ^ v5209)
   t90 = (v5249 * v5198)
   t91 = (v5256 ^ v5245)
   t92 = concat(0xed4b27652cc762, ((v5351 == 1) ? 0x1 : 0x0))
   t93 = (v5361 ^ v5359)
   t94 = (v5363 * v5359)
   t95 = (v5374 >> 0x3c)
   t96 = (v5383 >> 0x20)
   t97 = (v5385 >> (zext<64>(extract<7:0>(v5376)) & 0x3f))
   t98 = (v5392 ^ v5370)
   t99 = (v5399 * v5359)
  t100 = (v5406 ^ v5245)
  t101 = concat(0x0, ((v5432 == 1) ? 0x1 : 0x0))
  t102 = (v5449 ^ v5447)
  t103 = (v5451 * v5447)
  t104 = (v5462 >> 0x3c)
  t105 = (v5471 >> 0x20)
  t106 = (v5473 >> (zext<64>(extract<7:0>(v5464)) & 0x3f))
  t107 = (v5480 ^ v5458)
  t108 = (v5487 * v5447)
  t109 = zext<?>(v5498)
  t110 = concat(extract<63:8>(v5499), (((v5351 == 1) ? 0x1 : 0x0) & ((v5432 == 1) ? 0x1 : 0x0)))
  t111 = concat(extract<63:8>(v5499), 0x0)
  t112 = (v5494 ^ v5245)
  t113 = concat(0x0, ((v5537 == 1) ? 0x1 : 0x0))
  t114 = (v5158 ^ v5548)
  t115 = (v5550 * v5548)
  t116 = (v5561 >> 0x3c)
  t117 = (v5570 >> 0x20)
  t118 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
  t119 = (v5579 ^ v5557)
  t120 = (v5618 * v5548)
  t121 = (v5625 ^ v5245)
  t122 = (v5668 + v5660)
  t123 = (v5760 - v5762)
  t124 = (v5869 + v5762)
  t125 = (v5916 ^ v5924)
  t126 = (v5933 - v5926)
  t127 = (v5957 - v5949)
  t128 = (v6010 ^ v5924)
  t129 = (v6047 - v5967)
  t130 = (v6069 - v5967)
  t131 = (v6167 ^ v5924)
  t132 = (v6184 + v6195)
  t133 = (v6223 - v6215)
  t134 = (v6225 + v6191)
  t135 = (v6438 - v6440)
  t136 = (v6477 + v6440)
  t137 = zext<?>(v6535)
  t138 = concat(extract<63:8>(v6536), (((v5537 == 1) ? 0x1 : 0x0) & ((v5351 == 1) ? 0x1 : 0x0)))
  t139 = concat(extract<63:8>(v6536), 0x0)
  t140 = zext<?>(v6574)
  t141 = concat(0x7afdeb774e80db, ((v4485 == 1) ? 0x1 : 0x0))
  t142 = concat(0x7afdeb774e80db, (((v4485 == 1) ? 0x1 : 0x0) & ((v4411 == 1) ? 0x1 : 0x0)))
  t143 = concat(0x7afdeb774e80db, ((((v4485 == 1) ? 0x1 : 0x0) & ((v4411 == 1) ? 0x1 : 0x0)) & ((v4337 == 1) ? 0x1 : 0x0)))
  t144 = zext<?>(v6601)
  t145 = (v6788 - v6790)
  t146 = (v6800 + v6790)
  t147 = (v6910 + v6908)
  t148 = (v6920 - v6912)
  t149 = (v6932 + v6930)
  t150 = (v7392 * v7390)
  t151 = (v7398 >> 0x20)
  t152 = (v7407 >> 0x3c)
  t153 = (v7400 >> (zext<64>(extract<7:0>(v7409)) & 0x3f))
  t154 = (v7416 ^ v7394)
  t155 = (v7423 * v7390)
  t156 = (v7430 ^ v7388)
  t157 = (v7441 * v7434)
  t158 = -(v7443)
  t159 = (v7459 * v7434)
  t160 = -(v7461)
  t161 = (v7477 * v7434)
  t162 = -(v7479)
  t163 = (v7495 * v7434)
  t164 = -(v7497)
  t165 = (v7513 * v7434)
  t166 = (v7519 ^ v7388)
  t167 = (v7521 ^ v7515)
  t168 = (v7535 * v7434)
  t169 = (v7541 - v7537)
  t170 = extract<63:56>(v2059)
  t171 = extract<55:48>(v2059)
  t172 = extract<47:40>(v2059)
  t173 = extract<39:32>(v2059)
  t174 = extract<31:24>(v2059)
  t175 = extract<23:16>(v2059)
  t176 = extract<15:8>(v2059)
  t177 = extract<63:56>(v2050)
  t178 = extract<55:48>(v2050)
  t179 = extract<47:40>(v2050)
  t180 = extract<39:32>(v2050)
  t181 = extract<31:24>(v2050)
  t182 = extract<23:16>(v2050)
  t183 = extract<15:8>(v2050)
  t184 = extract<63:56>(v2056)
  t185 = extract<55:48>(v2056)
  t186 = extract<47:40>(v2056)
  t187 = extract<39:32>(v2056)
  t188 = extract<31:24>(v2056)
  t189 = extract<23:16>(v2056)
  t190 = extract<15:8>(v2056)
  t191 = extract<63:56>(v2048)
  t192 = extract<55:48>(v2048)
  t193 = extract<47:40>(v2048)
  t194 = extract<39:32>(v2048)
  t195 = extract<31:24>(v2048)
  t196 = extract<23:16>(v2048)
  t197 = extract<15:8>(v2048)
  t198 = extract<63:56>(v2049)
  t199 = extract<55:48>(v2049)
  t200 = extract<47:40>(v2049)
  t201 = extract<39:32>(v2049)
  t202 = extract<31:24>(v2049)
  t203 = extract<23:16>(v2049)
  t204 = extract<15:8>(v2049)
  t205 = extract<63:56>(v2055)
  t206 = extract<55:48>(v2055)
  t207 = extract<47:40>(v2055)
  t208 = extract<39:32>(v2055)
  t209 = extract<31:24>(v2055)
  t210 = extract<23:16>(v2055)
  t211 = extract<15:8>(v2055)
  t212 = extract<63:56>(v2054)
  t213 = extract<55:48>(v2054)
  t214 = extract<47:40>(v2054)
  t215 = extract<39:32>(v2054)
  t216 = extract<31:24>(v2054)
  t217 = extract<23:16>(v2054)
  t218 = extract<15:8>(v2054)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2247)
  t227 = extract<55:48>(v2247)
  t228 = extract<47:40>(v2247)
  t229 = extract<39:32>(v2247)
  t230 = extract<31:24>(v2247)
  t231 = extract<23:16>(v2247)
  t232 = extract<15:8>(v2247)
  t233 = extract<63:56>(v2058)
  t234 = extract<55:48>(v2058)
  t235 = extract<47:40>(v2058)
  t236 = extract<39:32>(v2058)
  t237 = extract<31:24>(v2058)
  t238 = extract<23:16>(v2058)
  t239 = extract<15:8>(v2058)
  t240 = extract<63:56>(v2053)
  t241 = extract<55:48>(v2053)
  t242 = extract<47:40>(v2053)
  t243 = extract<39:32>(v2053)
  t244 = extract<31:24>(v2053)
  t245 = extract<23:16>(v2053)
  t246 = extract<15:8>(v2053)
  t247 = extract<63:56>(v2057)
  t248 = extract<55:48>(v2057)
  t249 = extract<47:40>(v2057)
  t250 = extract<39:32>(v2057)
  t251 = extract<31:24>(v2057)
  t252 = extract<23:16>(v2057)
  t253 = extract<15:8>(v2057)
  t254 = extract<63:56>(v3274)
  t255 = extract<55:48>(v3274)
  t256 = extract<47:40>(v3274)
  t257 = extract<39:32>(v3274)
  t258 = extract<31:24>(v3274)
  t259 = extract<23:16>(v3274)
  t260 = extract<15:8>(v3274)
  t261 = extract<63:56>(v3287)
  t262 = extract<55:48>(v3287)
  t263 = extract<47:40>(v3287)
  t264 = extract<39:32>(v3287)
  t265 = extract<31:24>(v3287)
  t266 = extract<23:16>(v3287)
  t267 = extract<15:8>(v3287)
  t268 = extract<63:56>(v3300)
  t269 = extract<55:48>(v3300)
  t270 = extract<47:40>(v3300)
  t271 = extract<39:32>(v3300)
  t272 = extract<31:24>(v3300)
  t273 = extract<23:16>(v3300)
  t274 = extract<15:8>(v3300)
  t275 = extract<63:56>(v3319)
  t276 = extract<55:48>(v3319)
  t277 = extract<47:40>(v3319)
  t278 = extract<39:32>(v3319)
  t279 = extract<31:24>(v3319)
  t280 = extract<23:16>(v3319)
  t281 = extract<15:8>(v3319)
  t282 = extract<63:56>(v3332)
  t283 = extract<55:48>(v3332)
  t284 = extract<47:40>(v3332)
  t285 = extract<39:32>(v3332)
  t286 = extract<31:24>(v3332)
  t287 = extract<23:16>(v3332)
  t288 = extract<15:8>(v3332)
  t289 = extract<63:56>(v3371)
  t290 = extract<55:48>(v3371)
  t291 = extract<47:40>(v3371)
  t292 = extract<39:32>(v3371)
  t293 = extract<31:24>(v3371)
  t294 = extract<23:16>(v3371)
  t295 = extract<15:8>(v3371)
  t296 = extract<63:56>(v2792)
  t297 = extract<55:48>(v2792)
  t298 = extract<47:40>(v2792)
  t299 = extract<39:32>(v2792)
  t300 = extract<31:24>(v2792)
  t301 = extract<23:16>(v2792)
  t302 = extract<15:8>(v2792)
  t303 = extract<63:56>(v3313)
  t304 = extract<55:48>(v3313)
  t305 = extract<47:40>(v3313)
  t306 = extract<39:32>(v3313)
  t307 = extract<31:24>(v3313)
  t308 = extract<23:16>(v3313)
  t309 = extract<15:8>(v3313)
  t310 = extract<31:0>((0x8 + v3945))
  t311 = (v3947 & 0x3fffffff)
  t312 = extract<63:56>(v3945)
  t313 = extract<55:48>(v3945)
  t314 = extract<47:40>(v3945)
  t315 = extract<39:32>(v3945)
  t316 = extract<31:24>(v3945)
  t317 = extract<23:16>(v3945)
  t318 = extract<15:8>(v3945)
  t319 = (v3950 - 0x8)
  t320 = (extract<31:0>(v3973) + extract<31:0>(v3995))
  t321 = (v3997 & 0x3fffffff)
  t322 = ((((v3989 == 1) ? 0x1 : 0x0) & ((v4036 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4024))
  t323 = zext<?>(v4064)
  t324 = (v4322 - v4329)
  t325 = ((v4337 == 1) ? 0x1 : 0x0)
  t326 = (v4396 - v4403)
  t327 = ((v4411 == 1) ? 0x1 : 0x0)
  t328 = (v4470 - v4477)
  t329 = ((v4485 == 1) ? 0x1 : 0x0)
  t330 = extract<63:56>(v4542)
  t331 = extract<55:48>(v4542)
  t332 = extract<47:40>(v4542)
  t333 = extract<39:32>(v4542)
  t334 = extract<31:24>(v4542)
  t335 = extract<23:16>(v4542)
  t336 = extract<15:8>(v4542)
  t337 = extract<31:0>(v4413)
  t338 = ((((v4411 == 1) ? 0x1 : 0x0) & ((v4337 == 1) ? 0x1 : 0x0)) & ((v4485 == 1) ? 0x1 : 0x0))
  t339 = zext<?>(v4605)
  t340 = (v5336 - v5343)
  t341 = ((v5351 == 1) ? 0x1 : 0x0)
  t342 = (v5410 - v5417)
  t343 = extract<31:0>(v5353)
  t344 = (v5515 - v5522)
  t345 = ((v5537 == 1) ? 0x1 : 0x0)
  t346 = extract<31:0>(v5539)
  t347 = extract<63:56>(v5586)
  t348 = extract<55:48>(v5586)
  t349 = extract<47:40>(v5586)
  t350 = extract<39:32>(v5586)
  t351 = extract<31:24>(v5586)
  t352 = extract<23:16>(v5586)
  t353 = extract<15:8>(v5586)
  t354 = extract<63:56>(v5873)
  t355 = extract<55:48>(v5873)
  t356 = extract<47:40>(v5873)
  t357 = extract<39:32>(v5873)
  t358 = extract<31:24>(v5873)
  t359 = extract<23:16>(v5873)
  t360 = extract<15:8>(v5873)
  t361 = extract<63:56>(v6029)
  t362 = extract<55:48>(v6029)
  t363 = extract<47:40>(v6029)
  t364 = extract<39:32>(v6029)
  t365 = extract<31:24>(v6029)
  t366 = extract<23:16>(v6029)
  t367 = extract<15:8>(v6029)
  t368 = extract<63:56>(v6137)
  t369 = extract<55:48>(v6137)
  t370 = extract<47:40>(v6137)
  t371 = extract<39:32>(v6137)
  t372 = extract<31:24>(v6137)
  t373 = extract<23:16>(v6137)
  t374 = extract<15:8>(v6137)
  t375 = extract<63:56>(v6481)
  t376 = extract<55:48>(v6481)
  t377 = extract<47:40>(v6481)
  t378 = extract<39:32>(v6481)
  t379 = extract<31:24>(v6481)
  t380 = extract<23:16>(v6481)
  t381 = extract<15:8>(v6481)
  t382 = extract<31:0>(v6567)
  t383 = ((((v4485 == 1) ? 0x1 : 0x0) & ((v4411 == 1) ? 0x1 : 0x0)) & ((v4337 == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v6600)
  t385 = extract<63:56>(v6804)
  t386 = extract<55:48>(v6804)
  t387 = extract<47:40>(v6804)
  t388 = extract<39:32>(v6804)
  t389 = extract<31:24>(v6804)
  t390 = extract<23:16>(v6804)
  t391 = extract<15:8>(v6804)
  t392 = extract<63:56>(v6948)
  t393 = extract<55:48>(v6948)
  t394 = extract<47:40>(v6948)
  t395 = extract<39:32>(v6948)
  t396 = extract<31:24>(v6948)
  t397 = extract<23:16>(v6948)
  t398 = extract<15:8>(v6948)
  t399 = extract<63:56>(v7250)
  t400 = extract<55:48>(v7250)
  t401 = extract<47:40>(v7250)
  t402 = extract<39:32>(v7250)
  t403 = extract<31:24>(v7250)
  t404 = extract<23:16>(v7250)
  t405 = extract<15:8>(v7250)
  t406 = extract<63:56>(v7254)
  t407 = extract<55:48>(v7254)
  t408 = extract<47:40>(v7254)
  t409 = extract<39:32>(v7254)
  t410 = extract<31:24>(v7254)
  t411 = extract<23:16>(v7254)
  t412 = extract<15:8>(v7254)
  t413 = extract<63:56>(v7270)
  t414 = extract<55:48>(v7270)
  t415 = extract<47:40>(v7270)
  t416 = extract<39:32>(v7270)
  t417 = extract<31:24>(v7270)
  t418 = extract<23:16>(v7270)
  t419 = extract<15:8>(v7270)
  t420 = extract<63:56>(v7228)
  t421 = extract<55:48>(v7228)
  t422 = extract<47:40>(v7228)
  t423 = extract<39:32>(v7228)
  t424 = extract<31:24>(v7228)
  t425 = extract<23:16>(v7228)
  t426 = extract<15:8>(v7228)
  t427 = extract<63:56>(v7262)
  t428 = extract<55:48>(v7262)
  t429 = extract<47:40>(v7262)
  t430 = extract<39:32>(v7262)
  t431 = extract<31:24>(v7262)
  t432 = extract<23:16>(v7262)
  t433 = extract<15:8>(v7262)
  t434 = extract<7:0>(v7537)
  t435 = (0x2 * extract<7:0>(v7537))
  t436 = (0x3 * extract<7:0>(v7537))
  t437 = (0x4 * extract<7:0>(v7537))
  t438 = (0x5 * extract<7:0>(v7537))
  t439 = (0x6 * extract<7:0>(v7537))
  t440 = (0x7 * extract<7:0>(v7537))
  t441 = (0x8 * extract<7:0>(v7537))
  t442 = (0x9 * extract<7:0>(v7537))
  t443 = (0xa * extract<7:0>(v7537))
  t444 = (0xb * extract<7:0>(v7537))
  t445 = (0xc * extract<7:0>(v7537))
  t446 = (0xd * extract<7:0>(v7537))
  t447 = (0xe * extract<7:0>(v7537))
  t448 = (0xf * extract<7:0>(v7537))
  t449 = (0x10 * extract<7:0>(v7537))
  t450 = (0x11 * extract<7:0>(v7537))
  t451 = (0x12 * extract<7:0>(v7537))
  t452 = (0x13 * extract<7:0>(v7537))
  t453 = (0x14 * extract<7:0>(v7537))
  t454 = (0x15 * extract<7:0>(v7537))
  t455 = (0x16 * extract<7:0>(v7537))
  t456 = (0x17 * extract<7:0>(v7537))
  t457 = (0x18 * extract<7:0>(v7537))
  t458 = (0x19 * extract<7:0>(v7537))
  t459 = (0x1a * extract<7:0>(v7537))
  t460 = (0x1b * extract<7:0>(v7537))
  t461 = (0x1c * extract<7:0>(v7537))
  t462 = (0x1d * extract<7:0>(v7537))
  t463 = (0x1e * extract<7:0>(v7537))
  t464 = (0x1f * extract<7:0>(v7537))
  t465 = (0x20 * extract<7:0>(v7537))
  t466 = (0x21 * extract<7:0>(v7537))
  t467 = (0x22 * extract<7:0>(v7537))
  t468 = (0x23 * extract<7:0>(v7537))
  t469 = (0x24 * extract<7:0>(v7537))
  t470 = (0x25 * extract<7:0>(v7537))
  t471 = (0x26 * extract<7:0>(v7537))
  t472 = (0x27 * extract<7:0>(v7537))
  t473 = (0x28 * extract<7:0>(v7537))
  t474 = (0x29 * extract<7:0>(v7537))
  t475 = (0x2a * extract<7:0>(v7537))
  t476 = (0x2b * extract<7:0>(v7537))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180afbfc7: mov rax, qword ptr [r12]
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
    rbx = t2;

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
    rax = t3;

    // 0x1805ca616: add r10, rax
    r10 = t4;

    // 0x1805ca619: imul r10, rdi
    r10 = v3442;

    // 0x1805ca61d: add r9, r11
    r9 = t5;

    // 0x1805ca620: add r9, r10
    r9 = t6;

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
    rax = t7;

    // 0x1805ca6e8: add rdi, rax
    rdi = t8;

    // 0x1805ca6f5: add r8, rdi
    r8 = t9;

    // 0x1805ca700: mov rdi, r10
    rdi = v3655;

    // 0x1805ca71f: add rdi, rax
    rdi = t10;

    // 0x1805ca72c: add rax, rdi
    rax = t11;

    // 0x1805ca7a2: mov r11, r10
    r11 = v3655;

    // 0x1805ca7a9: sub r15, r13
    r15 = t12;

    // 0x1805ca7b0: add r15, r13
    r15 = v3483;

    // 0x1805ca7b7: mov rcx, qword ptr [rdi + r13]
    rcx = v3313;

    // 0x1805ca7bb: lea eax, [rcx + 8]
    rax = t13;

    // 0x1805ca7be: and eax, 0x3fffffff
    rax = t14;

    // 0x1805ca7c3: mov rdi, rcx
    rdi = v3945;

    // 0x1805ca7c6: mov r10, rcx
    r10 = v3945;

    // 0x1805ca7cd: shr rdi, 0x1e
    rdi = t15;

    // 0x1805ca7d6: setb cl
    rcx = t16;

    // 0x1805ca7d9: add edi, ecx
    rdi = t17;

    // 0x1805ca7db: mov r8, rdi
    r8 = v3998;

    // 0x1805ca7de: shl r8, 0x1e
    r8 = t18;

    // 0x1805ca7e2: or rax, r8
    rax = t19;

    // 0x1805ca7e5: mov r8, r10
    r8 = v3960;

    // 0x1805ca7e8: shr r8, 0x3c
    r8 = t20;

    // 0x1805ca7f2: sete bl
    rbx = t21;

    // 0x1805ca7f5: and cl, bl
    rcx = t22;

    // 0x1805ca7f7: add cl, r8b
    rcx = t23;

    // 0x1805ca804: and rdi, rax
    rdi = t24;

    // 0x1805ca807: movzx eax, cl
    rax = t25;

    // 0x1805ca80a: shl rax, 0x3c
    rax = t26;

    // 0x1805ca80e: sub rdi, r15
    rdi = t27;

    // 0x1805ca811: add rdi, rax
    rdi = t28;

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
    r9 = t29;

    // 0x1805ca85d: imul r9, rsi
    r9 = t30;

    // 0x1805ca861: mov rcx, r9
    rcx = v4164;

    // 0x1805ca864: shr rcx, 0x3c
    rcx = t31;

    // 0x1805ca868: mov r8, r9
    r8 = v4164;

    // 0x1805ca86b: shr r8, 0x20
    r8 = t32;

    // 0x1805ca86f: shr r8, cl
    r8 = t33;

    // 0x1805ca87f: xor r8, r9
    r8 = t34;

    // 0x1805ca882: imul r8, rsi
    r8 = t35;

    // 0x1805ca890: mov r9, rdx
    r9 = v3272;

    // 0x1805ca893: xor r9, rsi
    r9 = t36;

    // 0x1805ca896: imul r9, rsi
    r9 = t37;

    // 0x1805ca89a: mov rcx, r9
    rcx = v4225;

    // 0x1805ca89d: shr rcx, 0x3c
    rcx = t38;

    // 0x1805ca8a1: mov rdi, r9
    rdi = v4225;

    // 0x1805ca8a4: shr rdi, 0x20
    rdi = t39;

    // 0x1805ca8a8: shr rdi, cl
    rdi = t40;

    // 0x1805ca8ab: xor rdi, r9
    rdi = t41;

    // 0x1805ca8ae: imul rdi, rsi
    rdi = t42;

    // 0x1805ca8c8: mov r11, r14
    r11 = v2804;

    // 0x1805ca8e3: sub rsi, rax
    rsi = v4308;

    // 0x1805ca8ea: xor r8, rdi
    r8 = t43;

    // 0x1805ca8fa: sete bl
    rbx = t44;

    // 0x1805ca90a: mov r9, rdx
    r9 = v3272;

    // 0x1805ca90d: xor r9, r8
    r9 = t45;

    // 0x1805ca910: imul r9, r8
    r9 = t46;

    // 0x1805ca914: mov rcx, r9
    rcx = v4356;

    // 0x1805ca917: shr rcx, 0x3c
    rcx = t47;

    // 0x1805ca91b: mov r10, r9
    r10 = v4356;

    // 0x1805ca91e: shr r10, 0x20
    r10 = t48;

    // 0x1805ca922: shr r10, cl
    r10 = t49;

    // 0x1805ca925: xor r10, r9
    r10 = t50;

    // 0x1805ca928: imul r10, r8
    r10 = t51;

    // 0x1805ca92c: xor r10, rdi
    r10 = t52;

    // 0x1805ca93c: sete r14b
    r14 = t53;

    // 0x1805ca94e: mov r9, rdx
    r9 = v3272;

    // 0x1805ca951: xor r9, r8
    r9 = t54;

    // 0x1805ca954: imul r9, r8
    r9 = t55;

    // 0x1805ca958: mov rcx, r9
    rcx = v4430;

    // 0x1805ca95b: shr rcx, 0x3c
    rcx = t56;

    // 0x1805ca95f: mov r10, r9
    r10 = v4430;

    // 0x1805ca962: shr r10, 0x20
    r10 = t57;

    // 0x1805ca966: shr r10, cl
    r10 = t58;

    // 0x1805ca969: xor r10, r9
    r10 = t59;

    // 0x1805ca96c: imul r10, r8
    r10 = t60;

    // 0x1805ca970: xor r10, rdi
    r10 = t61;

    // 0x1805ca980: sete r10b
    r10 = t62;

    // 0x1805ca992: xor rdx, r8
    rdx = t63;

    // 0x1805ca995: imul rdx, r8
    rdx = t64;

    // 0x1805ca999: mov rcx, rdx
    rcx = v4502;

    // 0x1805ca99c: shr rcx, 0x3c
    rcx = t65;

    // 0x1805ca9a0: mov r9, rdx
    r9 = v4502;

    // 0x1805ca9a3: shr r9, 0x20
    r9 = t66;

    // 0x1805ca9a7: shr r9, cl
    r9 = t67;

    // 0x1805ca9aa: xor r9, rdx
    r9 = t68;

    // 0x1805ca9ad: imul r9, r8
    r9 = t69;

    // 0x1805ca9b1: xor r9, rdi
    r9 = t70;

    // 0x1805ca9bb: add rsi, rax
    rsi = v4280;

    // 0x1805ca9be: mov rax, r9
    rax = v4542;

    // 0x1805ca9c1: sub rax, rsi
    rax = v4568;

    // 0x1805ca9ce: add rcx, rax
    rcx = t71;

    // 0x1805ca9d1: mov eax, r14d
    rax = t72;

    // 0x1805ca9d4: and al, bl
    rax = t73;

    // 0x1805ca9d6: and al, r10b
    rax = t74;

    // 0x1805ca9d9: movzx eax, al
    rax = t75;

    // 0x1805ca9e7: mov r10, rcx
    r10 = v4627;

    // 0x1805ca9f4: mov rdi, r13
    rdi = v4095;

    // 0x1805ca9f7: xor rdi, rdx
    rdi = v4633;

    // 0x1805ca9fe: mov rcx, rdi
    rcx = v4644;

    // 0x1805caa05: mov rax, rdi
    rax = v4644;

    // 0x1805caa0f: add r10, rsi
    r10 = v4560;

    // 0x1805caa23: mov rsi, r13
    rsi = v4095;

    // 0x1805caa26: xor rsi, rdx
    rsi = v4692;

    // 0x1805caa2d: mov rcx, rsi
    rcx = v4703;

    // 0x1805caa34: mov rdi, rsi
    rdi = v4703;

    // 0x1805caa4c: mov r8, qword ptr [rbp - 0x88]
    r8 = v2839;

    // 0x1805caa60: sub rdx, r10
    rdx = v4765;

    // 0x1805caa71: mov r11, rdx
    r11 = v4788;

    // 0x1805caa90: mov r9, rcx
    r9 = v4828;

    // 0x1805caaa4: mov rsi, r13
    rsi = v4095;

    // 0x1805caaa7: xor rsi, rdx
    rsi = v4843;

    // 0x1805caaae: mov rcx, rsi
    rcx = v4854;

    // 0x1805caab5: mov rdi, rsi
    rdi = v4854;

    // 0x1805caadd: sete bl
    rbx = t76;

    // 0x1805caaed: mov rsi, r13
    rsi = v4095;

    // 0x1805caaf0: xor rsi, rdx
    rsi = v4927;

    // 0x1805caaf7: mov rcx, rsi
    rcx = v4938;

    // 0x1805caafe: mov rdi, rsi
    rdi = v4938;

    // 0x1805cab41: xor r13, rsi
    r13 = v5037;

    // 0x1805cab48: mov rcx, r13
    rcx = v5046;

    // 0x1805cab4f: mov rdx, r13
    rdx = v5046;

    // 0x1805cab6a: mov rax, rdx
    rax = v5086;

    // 0x1805cab6d: sub rax, r10
    rax = v5104;

    // 0x1805cab77: sub rax, r11
    rax = v5106;

    // 0x1805cab7a: mov r15, r11
    r15 = v4792;

    // 0x1805cab9b: mov r11, qword ptr [rbp - 0x78]
    r11 = v3945;

    // 0x1805cab9f: mov rdi, r11
    rdi = v5158;

    // 0x1805caba2: xor rdi, rdx
    rdi = t77;

    // 0x1805caba5: imul rdi, rdx
    rdi = t78;

    // 0x1805caba9: mov rcx, rdi
    rcx = v5169;

    // 0x1805cabac: shr rcx, 0x3c
    rcx = t79;

    // 0x1805cabb0: mov rsi, rdi
    rsi = v5169;

    // 0x1805cabb3: shr rsi, 0x20
    rsi = t80;

    // 0x1805cabb7: shr rsi, cl
    rsi = t81;

    // 0x1805cabc4: mov rbx, r11
    rbx = v5158;

    // 0x1805cabc7: xor rbx, rax
    rbx = t82;

    // 0x1805cabca: imul rbx, rax
    rbx = t83;

    // 0x1805cabce: mov rcx, rbx
    rcx = v5209;

    // 0x1805cabd1: shr rcx, 0x3c
    rcx = t84;

    // 0x1805cabd5: mov r14, rbx
    r14 = v5209;

    // 0x1805cabd8: shr r14, 0x20
    r14 = t85;

    // 0x1805cabdc: shr r14, cl
    r14 = t86;

    // 0x1805cabdf: xor rsi, rdi
    rsi = t87;

    // 0x1805cabe2: imul rsi, rdx
    rsi = t88;

    // 0x1805cabe6: xor r14, rbx
    r14 = t89;

    // 0x1805cabe9: imul r14, rax
    r14 = t90;

    // 0x1805cabff: mov rax, qword ptr [rbp - 0x58]
    rax = v4286;

    // 0x1805cac05: mov r13, qword ptr [rbp - 0x70]
    r13 = v3655;

    // 0x1805cac10: add r8, r10
    r8 = v4673;

    // 0x1805cac1d: mov r9, r10
    r9 = v5307;

    // 0x1805cac20: sub r9, r8
    r9 = v5309;

    // 0x1805cac2e: xor r14, rsi
    r14 = t91;

    // 0x1805cac3e: sete dl
    rdx = t92;

    // 0x1805cac4e: mov rbx, r11
    rbx = v5158;

    // 0x1805cac51: xor rbx, rax
    rbx = t93;

    // 0x1805cac54: imul rbx, rax
    rbx = t94;

    // 0x1805cac58: mov rcx, rbx
    rcx = v5370;

    // 0x1805cac5b: shr rcx, 0x3c
    rcx = t95;

    // 0x1805cac5f: mov r14, rbx
    r14 = v5370;

    // 0x1805cac62: shr r14, 0x20
    r14 = t96;

    // 0x1805cac66: shr r14, cl
    r14 = t97;

    // 0x1805cac69: xor r14, rbx
    r14 = t98;

    // 0x1805cac6c: imul r14, rax
    r14 = t99;

    // 0x1805cac70: xor r14, rsi
    r14 = t100;

    // 0x1805cac82: sete al
    rax = t101;

    // 0x1805cac96: mov r14, r11
    r14 = v5158;

    // 0x1805cac99: xor r14, rdi
    r14 = t102;

    // 0x1805cac9c: imul r14, rdi
    r14 = t103;

    // 0x1805caca0: mov rcx, r14
    rcx = v5458;

    // 0x1805caca3: shr rcx, 0x3c
    rcx = t104;

    // 0x1805caca7: mov rbx, r14
    rbx = v5458;

    // 0x1805cacaa: shr rbx, 0x20
    rbx = t105;

    // 0x1805cacae: shr rbx, cl
    rbx = t106;

    // 0x1805cacb1: xor rbx, r14
    rbx = t107;

    // 0x1805cacb4: imul rbx, rdi
    rbx = t108;

    // 0x1805cacb8: mov edi, edx
    rdi = t109;

    // 0x1805cacba: and dil, al
    rdi = t110;

    // 0x1805cacbd: and dil, r13b
    rdi = t111;

    // 0x1805cacc0: xor rbx, rsi
    rbx = t112;

    // 0x1805cacd3: sete r15b
    r15 = t113;

    // 0x1805cace5: xor r11, rbx
    r11 = t114;

    // 0x1805cace8: imul r11, rbx
    r11 = t115;

    // 0x1805cacec: mov rcx, r11
    rcx = v5557;

    // 0x1805cacef: shr rcx, 0x3c
    rcx = t116;

    // 0x1805cacf3: mov rax, r11
    rax = v5557;

    // 0x1805cacf6: shr rax, 0x20
    rax = t117;

    // 0x1805cacfa: shr rax, cl
    rax = t118;

    // 0x1805cacfd: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3319;

    // 0x1805cad08: mov r14, qword ptr [rbp - 0x28]
    r14 = v3871;

    // 0x1805cad10: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3852;

    // 0x1805cad14: mov r14, qword ptr [rbp - 0x38]
    r14 = v3886;

    // 0x1805cad1c: xor rax, r11
    rax = t119;

    // 0x1805cad1f: imul rax, rbx
    rax = t120;

    // 0x1805cad23: xor rax, rsi
    rax = t121;

    // 0x1805cad26: sub rax, qword ptr [rbp - 0xc8]
    rax = v5629;

    // 0x1805cad2d: sub rax, qword ptr [rbp - 0xd0]
    rax = v5636;

    // 0x1805cad34: sub rax, r12
    rax = v5644;

    // 0x1805cad37: sub rax, r9
    rax = v5652;

    // 0x1805cad44: add rcx, rax
    rcx = t122;

    // 0x1805cad47: add r8, qword ptr [rbp - 0xc0]
    r8 = v3259;

    // 0x1805cad4e: add r8, r9
    r8 = v5678;

    // 0x1805cad69: mov r11, rdx
    r11 = v5706;

    // 0x1805cad70: add rax, rcx
    rax = v5696;

    // 0x1805cad73: mov r9, rax
    r9 = v5730;

    // 0x1805cad7a: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4903;

    // 0x1805cad88: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3274;

    // 0x1805cad8c: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3332;

    // 0x1805cad93: sub rsi, rdi
    rsi = t123;

    // 0x1805cad96: mov r12, qword ptr [rbp - 0x58]
    r12 = v4286;

    // 0x1805cadae: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3926;

    // 0x1805cadb2: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4265;

    // 0x1805cadb9: mov rcx, qword ptr [r8 + rcx]
    rcx = v5603;

    // 0x1805cadc8: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5319;

    // 0x1805cadd3: or rcx, r11
    rcx = v5847;

    // 0x1805cadda: mov rax, rsi
    rax = v5764;

    // 0x1805caddd: imul rax, rcx
    rax = v5867;

    // 0x1805cade1: add rax, rdi
    rax = t124;

    // 0x1805cade4: mov r15, qword ptr [rbp - 0x120]
    r15 = v2867;

    // 0x1805cae0c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3371;

    // 0x1805cae13: xor rcx, r9
    rcx = t125;

    // 0x1805cae16: mov rax, qword ptr [rbp - 0x20]
    rax = v3319;

    // 0x1805cae1a: sub rax, rcx
    rax = t126;

    // 0x1805cae1d: mov r11, qword ptr [rbp - 0x90]
    r11 = v4290;

    // 0x1805cae28: add rax, rcx
    rax = v5926;

    // 0x1805cae2b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3287;

    // 0x1805cae2f: sub rcx, rax
    rcx = t127;

    // 0x1805cae32: mov r8, rax
    r8 = v5949;

    // 0x1805cae35: mov rax, rcx
    rax = v5959;

    // 0x1805cae38: mov rdi, rcx
    rdi = v5959;

    // 0x1805cae3b: mov r14, qword ptr [rbp - 0x80]
    r14 = v4609;

    // 0x1805cae43: mov rbx, qword ptr [rbp - 0x98]
    rbx = v5262;

    // 0x1805cae4a: or rbx, qword ptr [rbp - 0xa8]
    rbx = v4775;

    // 0x1805cae73: xor r13, r9
    r13 = t128;

    // 0x1805cae7a: mov rcx, r13
    rcx = v6029;

    // 0x1805cae7d: sub rcx, r8
    rcx = t129;

    // 0x1805cae80: sub rcx, rax
    rcx = v6049;

    // 0x1805cae87: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2792;

    // 0x1805cae8e: sub rsi, r8
    rsi = t130;

    // 0x1805cae91: sub rsi, rax
    rsi = v6071;

    // 0x1805cae94: add rax, rcx
    rax = v6065;

    // 0x1805cae97: sub rsi, rcx
    rsi = v6079;

    // 0x1805cae9a: lea rcx, [rax + r8]
    rcx = v5967;

    // 0x1805cae9e: sub rdi, rax
    rdi = v5971;

    // 0x1805caea5: add rcx, rsi
    rcx = v6103;

    // 0x1805caea8: sub rdi, rsi
    rdi = v6105;

    // 0x1805caeb0: add rdi, rcx
    rdi = v6117;

    // 0x1805caede: xor rcx, r9
    rcx = t131;

    // 0x1805caeeb: mov rsi, rax
    rsi = v6191;

    // 0x1805caef1: add rcx, rsi
    rcx = t132;

    // 0x1805caef8: add r8, rcx
    r8 = v6177;

    // 0x1805caefb: mov r13, qword ptr [rbp - 0x138]
    r13 = v3300;

    // 0x1805caf02: sub r13, r8
    r13 = t133;

    // 0x1805caf05: add r13, rax
    r13 = t134;

    // 0x1805caf12: mov r9, qword ptr [rbp - 0x30]
    r9 = v5807;

    // 0x1805caf16: mov r12, r9
    r12 = v6243;

    // 0x1805caf27: mov rdi, r9
    rdi = v6243;

    // 0x1805caf34: sub rsi, rcx
    rsi = v6195;

    // 0x1805caf3b: sub rsi, r14
    rsi = v6292;

    // 0x1805caf4b: sub r13, r14
    r13 = v6233;

    // 0x1805caf4e: add r14, r8
    r14 = v6215;

    // 0x1805caf51: sub rsi, rax
    rsi = v6335;

    // 0x1805caf54: sub r13, rax
    r13 = v6343;

    // 0x1805caf57: add r14, rax
    r14 = v6351;

    // 0x1805caf5e: sub r13, rsi
    r13 = v6367;

    // 0x1805caf61: add r14, rsi
    r14 = v6375;

    // 0x1805caf71: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5706;

    // 0x1805caf79: add rax, r13
    rax = v6405;

    // 0x1805caf83: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3313;

    // 0x1805caf8a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3945;

    // 0x1805caf8e: sub rcx, rdx
    rcx = t135;

    // 0x1805cafa1: or rax, rdi
    rax = v6463;

    // 0x1805cafa4: imul rax, rcx
    rax = v6442;

    // 0x1805cafa8: add rax, rdx
    rax = t136;

    // 0x1805cafbc: mov r9, qword ptr [rbp - 0x140]
    r9 = v3358;

    // 0x1805cafc3: sub r9, r12
    r9 = v6504;

    // 0x1805cafcb: mov r11, qword ptr [rbp - 0x148]
    r11 = v3345;

    // 0x1805cafd2: sbb r11, r8
    r11 = v6516;

    // 0x1805cafdb: mov edi, dword ptr [rbp - 0x5c]
    rdi = t137;

    // 0x1805cafde: and dil, byte ptr [rbp - 1]
    rdi = t138;

    // 0x1805cafe2: mov rax, qword ptr [rbp - 0x88]
    rax = v2839;

    // 0x1805cafed: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4286;

    // 0x1805caff3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3655;

    // 0x1805caff7: and dil, dl
    rdi = t139;

    // 0x1805caffa: mov r13d, edi
    r13 = t140;

    // 0x1805cafff: mov cl, byte ptr [rbp - 3]
    rcx = t141;

    // 0x1805cb002: and cl, byte ptr [rbp - 4]
    rcx = t142;

    // 0x1805cb005: and cl, byte ptr [rbp - 5]
    rcx = t143;

    // 0x1805cb008: movzx edi, cl
    rdi = t144;

    // 0x1805cb011: mov r14, qword ptr [rbp - 0x100]
    r14 = v4828;

    // 0x1805cb01f: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v5434;

    // 0x1805cb033: or rcx, rax
    rcx = v6642;

    // 0x1805cb036: or rcx, rdx
    rcx = v6649;

    // 0x1805cb039: or rcx, rdi
    rcx = v6656;

    // 0x1805cb03c: or rcx, r14
    rcx = v6663;

    // 0x1805cb03f: or rcx, rbx
    rcx = v6670;

    // 0x1805cb042: mov rdi, r11
    rdi = v6518;

    // 0x1805cb049: mov rax, rcx
    rax = v6677;

    // 0x1805cb04f: add rdx, rdi
    rdx = v6686;

    // 0x1805cb052: add rax, r12
    rax = v6502;

    // 0x1805cb066: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2933;

    // 0x1805cb07e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5849;

    // 0x1805cb082: imul rax, rdx
    rax = v6755;

    // 0x1805cb091: mov rax, qword ptr [rbp - 0xb0]
    rax = v3371;

    // 0x1805cb098: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6029;

    // 0x1805cb09c: sub rax, rsi
    rax = t145;

    // 0x1805cb09f: imul rax, rdx
    rax = v6792;

    // 0x1805cb0a3: add rax, rsi
    rax = t146;

    // 0x1805cb0b7: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3397;

    // 0x1805cb0be: sub rdx, rsi
    rdx = v6827;

    // 0x1805cb0c6: mov rax, qword ptr [rbp - 0x158]
    rax = v3384;

    // 0x1805cb0cd: sbb rax, rdi
    rax = v6839;

    // 0x1805cb0d4: mov r8, rax
    r8 = v6849;

    // 0x1805cb0d7: mov rax, rcx
    rax = v6677;

    // 0x1805cb0dd: add rdx, r8
    rdx = v6853;

    // 0x1805cb0e0: add rax, rsi
    rax = v6825;

    // 0x1805cb0f4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3259;

    // 0x1805cb0fb: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4542;

    // 0x1805cb102: add rcx, rdx
    rcx = t147;

    // 0x1805cb10f: sub rax, rcx
    rax = t148;

    // 0x1805cb112: mov rsi, rcx
    rsi = v6912;

    // 0x1805cb11f: add rcx, rsi
    rcx = t149;

    // 0x1805cb122: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5262;

    // 0x1805cb12d: add rcx, rax
    rcx = v6934;

    // 0x1805cb16b: add rax, r10
    rax = v7008;

    // 0x1805cb176: sub r10, rax
    r10 = v7004;

    // 0x1805cb183: add rcx, r10
    rcx = v7030;

    // 0x1805cb18b: sub r10, rcx
    r10 = v7022;

    // 0x1805cb198: add rdx, r10
    rdx = v7052;

    // 0x1805cb1a3: sub r10, rdx
    r10 = v7044;

    // 0x1805cb1b0: add rsi, r10
    rsi = v7074;

    // 0x1805cb1b7: sub r10, rsi
    r10 = v7066;

    // 0x1805cb1c4: add rdi, r10
    rdi = v7096;

    // 0x1805cb1cc: sub r10, rdi
    r10 = v7088;

    // 0x1805cb1cf: mov r8, rdi
    r8 = v7106;

    // 0x1805cb1dc: add rdi, r10
    rdi = v7120;

    // 0x1805cb1e4: add rax, qword ptr [rbp - 0x160]
    rax = v3240;

    // 0x1805cb1eb: add rax, rcx
    rax = v7134;

    // 0x1805cb1ee: add rax, rdx
    rax = v7142;

    // 0x1805cb1f1: add rax, rsi
    rax = v7150;

    // 0x1805cb1f4: add rax, r8
    rax = v7158;

    // 0x1805cb1f7: add rax, rdi
    rax = v7166;

    // 0x1805cb20b: mov r12, r15
    r12 = v5881;

    // 0x1805cb215: pop rbp
    rbp = v2057;

    // 0x1803c35b5: mov rsp, r12
    rsp = v7200;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5873;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6137;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6419;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6481;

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

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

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
    rax = v6769;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6804;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v7244;

    // 0x180185aa0: mov rbx, rcx
    rbx = v7242;

    // 0x180185aad: mov rdx, rcx
    rdx = v7242;

    // 0x180185ab0: imul rdx, rax
    rdx = t150;

    // 0x180185ab4: mov r15, rdx
    r15 = v7394;

    // 0x180185ab7: shr r15, 0x20
    r15 = t151;

    // 0x180185abb: mov rcx, rdx
    rcx = v7394;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t152;

    // 0x180185ac2: shr r15, cl
    r15 = t153;

    // 0x180185ac5: xor r15, rdx
    r15 = t154;

    // 0x180185ac8: imul r15, rax
    r15 = t155;

    // 0x180185acc: xor r15, rbx
    r15 = t156;

    // 0x180185ad9: imul rax, r15
    rax = t157;

    // 0x180185ae4: neg rax
    rax = t158;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t159;

    // 0x180185b00: neg rax
    rax = t160;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t161;

    // 0x180185b1c: neg rax
    rax = t162;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t163;

    // 0x180185b38: neg rax
    rax = t164;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t165;

    // 0x180185b57: xor r8, rbx
    r8 = t166;

    // 0x180185b5a: xor r8, rax
    r8 = t167;

    // 0x180185b67: imul rax, r15
    rax = t168;

    // 0x180185b72: sub r9, rax
    r9 = t169;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t170;
    *(uint8_t*)0x7fff001fee4e = t171;
    *(uint8_t*)0x7fff001fee4d = t172;
    *(uint8_t*)0x7fff001fee4c = t173;
    *(uint8_t*)0x7fff001fee4b = t174;
    *(uint8_t*)0x7fff001fee4a = t175;
    *(uint8_t*)0x7fff001fee49 = t176;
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
    *(uint8_t*)0x7fff001fee7f = t177;
    *(uint8_t*)0x7fff001fee7e = t178;
    *(uint8_t*)0x7fff001fee7d = t179;
    *(uint8_t*)0x7fff001fee7c = t180;
    *(uint8_t*)0x7fff001fee7b = t181;
    *(uint8_t*)0x7fff001fee7a = t182;
    *(uint8_t*)0x7fff001fee79 = t183;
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
    *(uint8_t*)0x7fff001fee27 = t184;
    *(uint8_t*)0x7fff001fee26 = t185;
    *(uint8_t*)0x7fff001fee25 = t186;
    *(uint8_t*)0x7fff001fee24 = t187;
    *(uint8_t*)0x7fff001fee23 = t188;
    *(uint8_t*)0x7fff001fee22 = t189;
    *(uint8_t*)0x7fff001fee21 = t190;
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
    *(uint8_t*)0x7fff001feebf = t191;
    *(uint8_t*)0x7fff001feebe = t192;
    *(uint8_t*)0x7fff001feebd = t193;
    *(uint8_t*)0x7fff001feebc = t194;
    *(uint8_t*)0x7fff001feebb = t195;
    *(uint8_t*)0x7fff001feeba = t196;
    *(uint8_t*)0x7fff001feeb9 = t197;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t198;
    *(uint8_t*)0x7fff001feec6 = t199;
    *(uint8_t*)0x7fff001feec5 = t200;
    *(uint8_t*)0x7fff001feec4 = t201;
    *(uint8_t*)0x7fff001feec3 = t202;
    *(uint8_t*)0x7fff001feec2 = t203;
    *(uint8_t*)0x7fff001feec1 = t204;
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
    *(uint8_t*)0x7fff001feee7 = t205;
    *(uint8_t*)0x7fff001feee6 = t206;
    *(uint8_t*)0x7fff001feee5 = t207;
    *(uint8_t*)0x7fff001feee4 = t208;
    *(uint8_t*)0x7fff001feee3 = t209;
    *(uint8_t*)0x7fff001feee2 = t210;
    *(uint8_t*)0x7fff001feee1 = t211;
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
    *(uint8_t*)0x7fff001feeff = t212;
    *(uint8_t*)0x7fff001feefe = t213;
    *(uint8_t*)0x7fff001feefd = t214;
    *(uint8_t*)0x7fff001feefc = t215;
    *(uint8_t*)0x7fff001feefb = t216;
    *(uint8_t*)0x7fff001feefa = t217;
    *(uint8_t*)0x7fff001feef9 = t218;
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
    *(uint8_t*)0x7fff001fef0f = t219;
    *(uint8_t*)0x7fff001fef0e = t220;
    *(uint8_t*)0x7fff001fef0d = t221;
    *(uint8_t*)0x7fff001fef0c = t222;
    *(uint8_t*)0x7fff001fef0b = t223;
    *(uint8_t*)0x7fff001fef0a = t224;
    *(uint8_t*)0x7fff001fef09 = t225;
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
    *(uint8_t*)0x7fff001fef37 = t226;
    *(uint8_t*)0x7fff001fef36 = t227;
    *(uint8_t*)0x7fff001fef35 = t228;
    *(uint8_t*)0x7fff001fef34 = t229;
    *(uint8_t*)0x7fff001fef33 = t230;
    *(uint8_t*)0x7fff001fef32 = t231;
    *(uint8_t*)0x7fff001fef31 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef7f = t240;
    *(uint8_t*)0x7fff001fef7e = t241;
    *(uint8_t*)0x7fff001fef7d = t242;
    *(uint8_t*)0x7fff001fef7c = t243;
    *(uint8_t*)0x7fff001fef7b = t244;
    *(uint8_t*)0x7fff001fef7a = t245;
    *(uint8_t*)0x7fff001fef79 = t246;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefbf = t247;
    *(uint8_t*)0x7fff001fefbe = t248;
    *(uint8_t*)0x7fff001fefbd = t249;
    *(uint8_t*)0x7fff001fefbc = t250;
    *(uint8_t*)0x7fff001fefbb = t251;
    *(uint8_t*)0x7fff001fefba = t252;
    *(uint8_t*)0x7fff001fefb9 = t253;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803fd884: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180afbfd8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180afbfe9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805ca38e: push rbp
    *(uint8_t*)0x7fff001fee37 = t247;
    *(uint8_t*)0x7fff001fee36 = t248;
    *(uint8_t*)0x7fff001fee35 = t249;
    *(uint8_t*)0x7fff001fee34 = t250;
    *(uint8_t*)0x7fff001fee33 = t251;
    *(uint8_t*)0x7fff001fee32 = t252;
    *(uint8_t*)0x7fff001fee31 = t253;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805ca3bd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcabeebb0dcb994ed;

    // 0x1805ca3d0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcabeebb0dcb994ee;

    // 0x1805ca3e6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb7470b67df3f776;

    // 0x1805ca3ed: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1805ca405: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeb7470b67df3f775;

    // 0x1805ca40b: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x1;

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
    *(uint8_t*)0x7fff001fedf7 = t254;
    *(uint8_t*)0x7fff001fedf6 = t255;
    *(uint8_t*)0x7fff001fedf5 = t256;
    *(uint8_t*)0x7fff001fedf4 = t257;
    *(uint8_t*)0x7fff001fedf3 = t258;
    *(uint8_t*)0x7fff001fedf2 = t259;
    *(uint8_t*)0x7fff001fedf1 = t260;
    *(uint64_t*)0x7fff001fedf0 = v3274;

    // 0x1805ca569: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t261;
    *(uint8_t*)0x7fff001fedee = t262;
    *(uint8_t*)0x7fff001feded = t263;
    *(uint8_t*)0x7fff001fedec = t264;
    *(uint8_t*)0x7fff001fedeb = t265;
    *(uint8_t*)0x7fff001fedea = t266;
    *(uint8_t*)0x7fff001fede9 = t267;
    *(uint64_t*)0x7fff001fede8 = v3287;

    // 0x1805ca574: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t268;
    *(uint8_t*)0x7fff001fecfe = t269;
    *(uint8_t*)0x7fff001fecfd = t270;
    *(uint8_t*)0x7fff001fecfc = t271;
    *(uint8_t*)0x7fff001fecfb = t272;
    *(uint8_t*)0x7fff001fecfa = t273;
    *(uint8_t*)0x7fff001fecf9 = t274;
    *(uint64_t*)0x7fff001fecf8 = v3300;

    // 0x1805ca597: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t275;
    *(uint8_t*)0x7fff001fee16 = t276;
    *(uint8_t*)0x7fff001fee15 = t277;
    *(uint8_t*)0x7fff001fee14 = t278;
    *(uint8_t*)0x7fff001fee13 = t279;
    *(uint8_t*)0x7fff001fee12 = t280;
    *(uint8_t*)0x7fff001fee11 = t281;
    *(uint64_t*)0x7fff001fee10 = v3319;

    // 0x1805ca5a2: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t282;
    *(uint8_t*)0x7fff001fed1e = t283;
    *(uint8_t*)0x7fff001fed1d = t284;
    *(uint8_t*)0x7fff001fed1c = t285;
    *(uint8_t*)0x7fff001fed1b = t286;
    *(uint8_t*)0x7fff001fed1a = t287;
    *(uint8_t*)0x7fff001fed19 = t288;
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
    *(uint8_t*)0x7fff001fed87 = t289;
    *(uint8_t*)0x7fff001fed86 = t290;
    *(uint8_t*)0x7fff001fed85 = t291;
    *(uint8_t*)0x7fff001fed84 = t292;
    *(uint8_t*)0x7fff001fed83 = t293;
    *(uint8_t*)0x7fff001fed82 = t294;
    *(uint8_t*)0x7fff001fed81 = t295;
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
    *(uint8_t*)0x7fff001fed0f = t296;
    *(uint8_t*)0x7fff001fed0e = t297;
    *(uint8_t*)0x7fff001fed0d = t298;
    *(uint8_t*)0x7fff001fed0c = t299;
    *(uint8_t*)0x7fff001fed0b = t300;
    *(uint8_t*)0x7fff001fed0a = t301;
    *(uint8_t*)0x7fff001fed09 = t302;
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
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1805ca6ba: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa35a5f004905b19d;

    // 0x1805ca6bd: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x1805ca6ce: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa35a5f004905b19e;

    // 0x1805ca6fc: mov qword ptr [r8 + r13], rbx
    *(uint8_t*)0x7fff001fecc7 = t303;
    *(uint8_t*)0x7fff001fecc6 = t304;
    *(uint8_t*)0x7fff001fecc5 = t305;
    *(uint8_t*)0x7fff001fecc4 = t306;
    *(uint8_t*)0x7fff001fecc3 = t307;
    *(uint8_t*)0x7fff001fecc2 = t308;
    *(uint8_t*)0x7fff001fecc1 = t309;
    *(uint64_t*)0x7fff001fecc0 = v3313;

    // 0x1805ca707: mov qword ptr [rdi + r13], rbx
    *(uint8_t*)0x7fff001fecc7 = t303;
    *(uint8_t*)0x7fff001fecc6 = t304;
    *(uint8_t*)0x7fff001fecc5 = t305;
    *(uint8_t*)0x7fff001fecc4 = t306;
    *(uint8_t*)0x7fff001fecc3 = t307;
    *(uint8_t*)0x7fff001fecc2 = t308;
    *(uint8_t*)0x7fff001fecc1 = t309;
    *(uint64_t*)0x7fff001fecc0 = v3313;

    // 0x1805ca70b: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = t303;
    *(uint8_t*)0x7fff001fed06 = t304;
    *(uint8_t*)0x7fff001fed05 = t305;
    *(uint8_t*)0x7fff001fed04 = t306;
    *(uint8_t*)0x7fff001fed03 = t307;
    *(uint8_t*)0x7fff001fed02 = t308;
    *(uint8_t*)0x7fff001fed01 = t309;
    *(uint64_t*)0x7fff001fed00 = v3313;

    // 0x1805ca733: mov qword ptr [rax + r13], rbx
    *(uint8_t*)0x7fff001fecc7 = t303;
    *(uint8_t*)0x7fff001fecc6 = t304;
    *(uint8_t*)0x7fff001fecc5 = t305;
    *(uint8_t*)0x7fff001fecc4 = t306;
    *(uint8_t*)0x7fff001fecc3 = t307;
    *(uint8_t*)0x7fff001fecc2 = t308;
    *(uint8_t*)0x7fff001fecc1 = t309;
    *(uint64_t*)0x7fff001fecc0 = v3313;

    // 0x1805ca78e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3852;

    // 0x1805ca796: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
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
    *(uint64_t*)0x7fff001fee00 = v3926;

    // 0x1805ca7bb: lea eax, [rcx + 8]
    *(bytes<0>*)<sym> = t310;

    // 0x1805ca7be: and eax, 0x3fffffff
    *(bytes<0>*)<sym> = t311;

    // 0x1805ca7c9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t312;
    *(uint8_t*)0x7fff001fedbe = t313;
    *(uint8_t*)0x7fff001fedbd = t314;
    *(uint8_t*)0x7fff001fedbc = t315;
    *(uint8_t*)0x7fff001fedbb = t316;
    *(uint8_t*)0x7fff001fedba = t317;
    *(uint8_t*)0x7fff001fedb9 = t318;
    *(uint64_t*)0x7fff001fedb8 = v3945;

    // 0x1805ca7d3: cmp eax, 8
    *(bytes<0>*)<sym> = t319;

    // 0x1805ca7d9: add edi, ecx
    *(bytes<0>*)<sym> = t320;

    // 0x1805ca7ec: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t321;

    // 0x1805ca807: movzx eax, cl
    *(bytes<0>*)<sym> = t322;
    *(bytes<0>*)<sym> = t323;

    // 0x1805ca8b6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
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
    *(bytes<0>*)<sym> = t324;

    // 0x1805ca8fd: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t325;
    *(uint8_t*)0x7fff001fee2b = t325;

    // 0x1805ca939: cmp r10, rcx
    *(bytes<0>*)<sym> = t326;

    // 0x1805ca940: mov byte ptr [rbp - 4], r14b
    *(uint8_t*)0x7fff001fee2c = t327;
    *(uint8_t*)0x7fff001fee2c = t327;

    // 0x1805ca97d: cmp r10, rcx
    *(bytes<0>*)<sym> = t328;

    // 0x1805ca984: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee2d = t329;
    *(uint8_t*)0x7fff001fee2d = t329;

    // 0x1805ca9b4: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t330;
    *(uint8_t*)0x7fff001fed26 = t331;
    *(uint8_t*)0x7fff001fed25 = t332;
    *(uint8_t*)0x7fff001fed24 = t333;
    *(uint8_t*)0x7fff001fed23 = t334;
    *(uint8_t*)0x7fff001fed22 = t335;
    *(uint8_t*)0x7fff001fed21 = t336;
    *(uint64_t*)0x7fff001fed20 = v4542;

    // 0x1805ca9d1: mov eax, r14d
    *(bytes<0>*)<sym> = t337;

    // 0x1805ca9d9: movzx eax, al
    *(bytes<0>*)<sym> = t338;
    *(bytes<0>*)<sym> = t339;

    // 0x1805ca9df: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4609;

    // 0x1805caa45: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x7a;
    *(uint8_t*)0x7fff001fedde = 0xfd;
    *(uint8_t*)0x7fff001feddd = 0xeb;
    *(uint8_t*)0x7fff001feddc = 0x77;
    *(uint8_t*)0x7fff001feddb = 0x4e;
    *(uint8_t*)0x7fff001fedda = 0x80;
    *(uint8_t*)0x7fff001fedd9 = 0xdb;
    *(uint64_t*)0x7fff001fedd8 = v4286;

    // 0x1805caa66: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4775;

    // 0x1805caa86: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x9f;
    *(uint8_t*)0x7fff001fed4e = 0x63;
    *(uint8_t*)0x7fff001fed4d = 0xdd;
    *(uint8_t*)0x7fff001fed4c = 0xe5;
    *(uint8_t*)0x7fff001fed4b = 0xf4;
    *(uint8_t*)0x7fff001fed4a = 0x90;
    *(uint8_t*)0x7fff001fed49 = 0x27;
    *(uint64_t*)0x7fff001fed48 = v4810;

    // 0x1805caa93: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4828;

    // 0x1805caad6: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x15;
    *(uint8_t*)0x7fff001fed56 = 0x14;
    *(uint8_t*)0x7fff001fed55 = 0x2b;
    *(uint8_t*)0x7fff001fed54 = 0x94;
    *(uint8_t*)0x7fff001fed53 = 0x23;
    *(uint8_t*)0x7fff001fed52 = 0x6d;
    *(uint8_t*)0x7fff001fed51 = 0x5d;
    *(uint64_t*)0x7fff001fed50 = v4903;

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
    *(uint64_t*)0x7fff001fed58 = v5008;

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
    *(uint64_t*)0x7fff001fed28 = v5086;

    // 0x1805cab70: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4673;

    // 0x1805cab7d: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4792;

    // 0x1805cabf4: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5262;

    // 0x1805cac26: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5319;

    // 0x1805cac3b: cmp r14, rcx
    *(bytes<0>*)<sym> = t340;

    // 0x1805cac41: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t341;
    *(uint8_t*)0x7fff001fee2f = t341;

    // 0x1805cac7f: cmp r14, rcx
    *(bytes<0>*)<sym> = t342;

    // 0x1805cac85: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5434;

    // 0x1805cacb8: mov edi, edx
    *(bytes<0>*)<sym> = t343;

    // 0x1805cacd0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t344;

    // 0x1805cacd7: mov dword ptr [rbp - 0x5c], r15d
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t345;
    *(uint32_t*)0x7fff001fedd4 = t346;

    // 0x1805cad0c: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001fecc7 = t347;
    *(uint8_t*)0x7fff001fecc6 = t348;
    *(uint8_t*)0x7fff001fecc5 = t349;
    *(uint8_t*)0x7fff001fecc4 = t350;
    *(uint8_t*)0x7fff001fecc3 = t351;
    *(uint8_t*)0x7fff001fecc2 = t352;
    *(uint8_t*)0x7fff001fecc1 = t353;
    *(uint64_t*)0x7fff001fecc0 = v5586;

    // 0x1805cad18: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x86;
    *(uint8_t*)0x7fff001fecc6 = 0xb7;
    *(uint8_t*)0x7fff001fecc5 = 0xbd;
    *(uint8_t*)0x7fff001fecc4 = 0xa3;
    *(uint8_t*)0x7fff001fecc3 = 0x18;
    *(uint8_t*)0x7fff001fecc2 = 0x78;
    *(uint8_t*)0x7fff001fecc1 = 0xa9;
    *(uint64_t*)0x7fff001fecc0 = v5603;

    // 0x1805cad6c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5706;

    // 0x1805cad76: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x2e;
    *(uint8_t*)0x7fff001fedfe = 0x13;
    *(uint8_t*)0x7fff001fedfd = 0x1d;
    *(uint8_t*)0x7fff001fedfc = 0xbb;
    *(uint8_t*)0x7fff001fedfb = 0xed;
    *(uint8_t*)0x7fff001fedfa = 0xaa;
    *(uint8_t*)0x7fff001fedf9 = 0x85;
    *(uint64_t*)0x7fff001fedf8 = v5730;

    // 0x1805cadbd: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x86;
    *(uint8_t*)0x7fff001fee06 = 0xb7;
    *(uint8_t*)0x7fff001fee05 = 0xbd;
    *(uint8_t*)0x7fff001fee04 = 0xa3;
    *(uint8_t*)0x7fff001fee03 = 0x18;
    *(uint8_t*)0x7fff001fee02 = 0x78;
    *(uint8_t*)0x7fff001fee01 = 0xa9;
    *(uint64_t*)0x7fff001fee00 = v5807;

    // 0x1805cadd6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5849;

    // 0x1805cadeb: mov qword ptr [r15], r9
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0x13;
    *(uint8_t*)0x7fff001fee45 = 0x1d;
    *(uint8_t*)0x7fff001fee44 = 0xbb;
    *(uint8_t*)0x7fff001fee43 = 0xed;
    *(uint8_t*)0x7fff001fee42 = 0xaa;
    *(uint8_t*)0x7fff001fee41 = 0x85;
    *(uint64_t*)0x7fff001fee40 = v5738;

    // 0x1805cadee: mov qword ptr [r15 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t354;
    *(uint8_t*)0x7fff001fee7e = t355;
    *(uint8_t*)0x7fff001fee7d = t356;
    *(uint8_t*)0x7fff001fee7c = t357;
    *(uint8_t*)0x7fff001fee7b = t358;
    *(uint8_t*)0x7fff001fee7a = t359;
    *(uint8_t*)0x7fff001fee79 = t360;
    *(uint64_t*)0x7fff001fee78 = v5873;

    // 0x1805cae5e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x84;
    *(uint8_t*)0x7fff001fedf6 = 0x54;
    *(uint8_t*)0x7fff001fedf5 = 0x21;
    *(uint8_t*)0x7fff001fedf4 = 0x6e;
    *(uint8_t*)0x7fff001fedf3 = 0x9a;
    *(uint8_t*)0x7fff001fedf2 = 0x97;
    *(uint8_t*)0x7fff001fedf1 = 0x15;
    *(uint64_t*)0x7fff001fedf0 = v5990;

    // 0x1805cae6f: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x4c;
    *(uint8_t*)0x7fff001fedee = 0xaa;
    *(uint8_t*)0x7fff001feded = 0x8c;
    *(uint8_t*)0x7fff001fedec = 0x5f;
    *(uint8_t*)0x7fff001fedeb = 0xbf;
    *(uint8_t*)0x7fff001fedea = 0x5;
    *(uint8_t*)0x7fff001fede9 = 0xab;
    *(uint64_t*)0x7fff001fede8 = v6010;

    // 0x1805cae76: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t361;
    *(uint8_t*)0x7fff001fee16 = t362;
    *(uint8_t*)0x7fff001fee15 = t363;
    *(uint8_t*)0x7fff001fee14 = t364;
    *(uint8_t*)0x7fff001fee13 = t365;
    *(uint8_t*)0x7fff001fee12 = t366;
    *(uint8_t*)0x7fff001fee11 = t367;
    *(uint64_t*)0x7fff001fee10 = v6029;

    // 0x1805caeb3: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t368;
    *(uint8_t*)0x7fff001feebe = t369;
    *(uint8_t*)0x7fff001feebd = t370;
    *(uint8_t*)0x7fff001feebc = t371;
    *(uint8_t*)0x7fff001feebb = t372;
    *(uint8_t*)0x7fff001feeba = t373;
    *(uint8_t*)0x7fff001feeb9 = t374;
    *(uint64_t*)0x7fff001feeb8 = v6137;

    // 0x1805caf2e: cmp rax, r12
    *(bytes<0>*)<sym> = 0x48;

    // 0x1805caf7c: mov qword ptr [r15 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v6419;

    // 0x1805cafab: mov qword ptr [r15 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t375;
    *(uint8_t*)0x7fff001feee6 = t376;
    *(uint8_t*)0x7fff001feee5 = t377;
    *(uint8_t*)0x7fff001feee4 = t378;
    *(uint8_t*)0x7fff001feee3 = t379;
    *(uint8_t*)0x7fff001feee2 = t380;
    *(uint8_t*)0x7fff001feee1 = t381;
    *(uint64_t*)0x7fff001feee0 = v6481;

    // 0x1805cafdb: mov edi, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t346;

    // 0x1805caffa: mov r13d, edi
    *(bytes<0>*)<sym> = t382;

    // 0x1805cb008: movzx edi, cl
    *(bytes<0>*)<sym> = t383;
    *(bytes<0>*)<sym> = t384;

    // 0x1805cb058: mov qword ptr [r15 + 0x140], rax
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v6705;

    // 0x1805cb05f: mov qword ptr [r15 + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v6713;

    // 0x1805cb08a: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6769;

    // 0x1805cb0a6: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t385;
    *(uint8_t*)0x7fff001fefbe = t386;
    *(uint8_t*)0x7fff001fefbd = t387;
    *(uint8_t*)0x7fff001fefbc = t388;
    *(uint8_t*)0x7fff001fefbb = t389;
    *(uint8_t*)0x7fff001fefba = t390;
    *(uint8_t*)0x7fff001fefb9 = t391;
    *(uint64_t*)0x7fff001fefb8 = v6804;

    // 0x1805cb0e6: mov qword ptr [r15 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v6870;

    // 0x1805cb0ed: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v6878;

    // 0x1805cb130: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t392;
    *(uint8_t*)0x7fff001fefde = t393;
    *(uint8_t*)0x7fff001fefdd = t394;
    *(uint8_t*)0x7fff001fefdc = t395;
    *(uint8_t*)0x7fff001fefdb = t396;
    *(uint8_t*)0x7fff001fefda = t397;
    *(uint8_t*)0x7fff001fefd9 = t398;
    *(uint64_t*)0x7fff001fefd8 = v6948;

    // 0x1805cb14b: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6977;

    // 0x1803c35b8: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1803c35bd;

    // 0x1803c35c5: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1803c35ca;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t399;
    *(uint8_t*)0x7fff001feff6 = t400;
    *(uint8_t*)0x7fff001feff5 = t401;
    *(uint8_t*)0x7fff001feff4 = t402;
    *(uint8_t*)0x7fff001feff3 = t403;
    *(uint8_t*)0x7fff001feff2 = t404;
    *(uint8_t*)0x7fff001feff1 = t405;
    *(uint64_t*)0x7fff001feff0 = v7250;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t406;
    *(uint8_t*)0x7fff001fefee = t407;
    *(uint8_t*)0x7fff001fefed = t408;
    *(uint8_t*)0x7fff001fefec = t409;
    *(uint8_t*)0x7fff001fefeb = t410;
    *(uint8_t*)0x7fff001fefea = t411;
    *(uint8_t*)0x7fff001fefe9 = t412;
    *(uint64_t*)0x7fff001fefe8 = v7254;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v7264;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t413;
    *(uint8_t*)0x7fff001fefde = t414;
    *(uint8_t*)0x7fff001fefdd = t415;
    *(uint8_t*)0x7fff001fefdc = t416;
    *(uint8_t*)0x7fff001fefdb = t417;
    *(uint8_t*)0x7fff001fefda = t418;
    *(uint8_t*)0x7fff001fefd9 = t419;
    *(uint64_t*)0x7fff001fefd8 = v7270;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t420;
    *(uint8_t*)0x7fff001fefd6 = t421;
    *(uint8_t*)0x7fff001fefd5 = t422;
    *(uint8_t*)0x7fff001fefd4 = t423;
    *(uint8_t*)0x7fff001fefd3 = t424;
    *(uint8_t*)0x7fff001fefd2 = t425;
    *(uint8_t*)0x7fff001fefd1 = t426;
    *(uint64_t*)0x7fff001fefd0 = v7228;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t427;
    *(uint8_t*)0x7fff001fefce = t428;
    *(uint8_t*)0x7fff001fefcd = t429;
    *(uint8_t*)0x7fff001fefcc = t430;
    *(uint8_t*)0x7fff001fefcb = t431;
    *(uint8_t*)0x7fff001fefca = t432;
    *(uint8_t*)0x7fff001fefc9 = t433;
    *(uint64_t*)0x7fff001fefc8 = v7262;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xd9594a7e96599ef7: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t434;
    *(uint8_t*)0xeec33eb11e2423e3 = t434;

    // 0xd9594a7e96599ef9: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t435;
    *(uint8_t*)0xeec33eb11e2423e3 = t435;

    // 0xd9594a7e96599efb: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t436;
    *(uint8_t*)0xeec33eb11e2423e3 = t436;

    // 0xd9594a7e96599efd: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t437;
    *(uint8_t*)0xeec33eb11e2423e3 = t437;

    // 0xd9594a7e96599eff: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t438;
    *(uint8_t*)0xeec33eb11e2423e3 = t438;

    // 0xd9594a7e96599f01: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t439;
    *(uint8_t*)0xeec33eb11e2423e3 = t439;

    // 0xd9594a7e96599f03: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t440;
    *(uint8_t*)0xeec33eb11e2423e3 = t440;

    // 0xd9594a7e96599f05: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t441;
    *(uint8_t*)0xeec33eb11e2423e3 = t441;

    // 0xd9594a7e96599f07: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t442;
    *(uint8_t*)0xeec33eb11e2423e3 = t442;

    // 0xd9594a7e96599f09: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t443;
    *(uint8_t*)0xeec33eb11e2423e3 = t443;

    // 0xd9594a7e96599f0b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t444;
    *(uint8_t*)0xeec33eb11e2423e3 = t444;

    // 0xd9594a7e96599f0d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t445;
    *(uint8_t*)0xeec33eb11e2423e3 = t445;

    // 0xd9594a7e96599f0f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t446;
    *(uint8_t*)0xeec33eb11e2423e3 = t446;

    // 0xd9594a7e96599f11: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t447;
    *(uint8_t*)0xeec33eb11e2423e3 = t447;

    // 0xd9594a7e96599f13: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t448;
    *(uint8_t*)0xeec33eb11e2423e3 = t448;

    // 0xd9594a7e96599f15: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t449;
    *(uint8_t*)0xeec33eb11e2423e3 = t449;

    // 0xd9594a7e96599f17: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t450;
    *(uint8_t*)0xeec33eb11e2423e3 = t450;

    // 0xd9594a7e96599f19: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t451;
    *(uint8_t*)0xeec33eb11e2423e3 = t451;

    // 0xd9594a7e96599f1b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t452;
    *(uint8_t*)0xeec33eb11e2423e3 = t452;

    // 0xd9594a7e96599f1d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t453;
    *(uint8_t*)0xeec33eb11e2423e3 = t453;

    // 0xd9594a7e96599f1f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t454;
    *(uint8_t*)0xeec33eb11e2423e3 = t454;

    // 0xd9594a7e96599f21: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t455;
    *(uint8_t*)0xeec33eb11e2423e3 = t455;

    // 0xd9594a7e96599f23: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t456;
    *(uint8_t*)0xeec33eb11e2423e3 = t456;

    // 0xd9594a7e96599f25: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t457;
    *(uint8_t*)0xeec33eb11e2423e3 = t457;

    // 0xd9594a7e96599f27: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t458;
    *(uint8_t*)0xeec33eb11e2423e3 = t458;

    // 0xd9594a7e96599f29: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t459;
    *(uint8_t*)0xeec33eb11e2423e3 = t459;

    // 0xd9594a7e96599f2b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t460;
    *(uint8_t*)0xeec33eb11e2423e3 = t460;

    // 0xd9594a7e96599f2d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t461;
    *(uint8_t*)0xeec33eb11e2423e3 = t461;

    // 0xd9594a7e96599f2f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t462;
    *(uint8_t*)0xeec33eb11e2423e3 = t462;

    // 0xd9594a7e96599f31: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t463;
    *(uint8_t*)0xeec33eb11e2423e3 = t463;

    // 0xd9594a7e96599f33: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t464;
    *(uint8_t*)0xeec33eb11e2423e3 = t464;

    // 0xd9594a7e96599f35: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t465;
    *(uint8_t*)0xeec33eb11e2423e3 = t465;

    // 0xd9594a7e96599f37: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t466;
    *(uint8_t*)0xeec33eb11e2423e3 = t466;

    // 0xd9594a7e96599f39: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t467;
    *(uint8_t*)0xeec33eb11e2423e3 = t467;

    // 0xd9594a7e96599f3b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t468;
    *(uint8_t*)0xeec33eb11e2423e3 = t468;

    // 0xd9594a7e96599f3d: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t469;
    *(uint8_t*)0xeec33eb11e2423e3 = t469;

    // 0xd9594a7e96599f3f: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t470;
    *(uint8_t*)0xeec33eb11e2423e3 = t470;

    // 0xd9594a7e96599f41: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t471;
    *(uint8_t*)0xeec33eb11e2423e3 = t471;

    // 0xd9594a7e96599f43: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t472;
    *(uint8_t*)0xeec33eb11e2423e3 = t472;

    // 0xd9594a7e96599f45: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t473;
    *(uint8_t*)0xeec33eb11e2423e3 = t473;

    // 0xd9594a7e96599f47: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t474;
    *(uint8_t*)0xeec33eb11e2423e3 = t474;

    // 0xd9594a7e96599f49: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t475;
    *(uint8_t*)0xeec33eb11e2423e3 = t475;

    // 0xd9594a7e96599f4b: add byte ptr [rax], al
    *(uint8_t*)0xeec33eb11e2423e3 = t476;
    *(uint8_t*)0xeec33eb11e2423e3 = t476;
```
