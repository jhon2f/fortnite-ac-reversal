# Devirtualized pseudocode — chain driver_1404127e8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404127e8` |
| seed | `0xcfd4459cb44461c8` |
| insns_emulated | `3833` |
| expected_insns | `1149` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5ee6ba95df322842` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1093 |
| raw mem_writes | 6637 |
| stmts after lifting | 2624 |
| constant-only writes before fold | 1396 |
| constant-only writes after fold  | 1396 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 715 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.37 |

## Final register state (meta.final_regs)

```
   rax = 0x9578587662af08ce
   rcx = 0xb841450d47f9c5b5
   rdx = 0x5ee6ba95df3213fc
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5ee6ba95df322844
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4173)
    t2 = zext<?>(v4176)
    t3 = zext<?>(v4184)
    t4 = zext<?>(v4187)
    t5 = zext<?>(v4195)
    t6 = zext<?>(v4204)
    t7 = zext<?>(v4207)
    t8 = zext<?>(v4215)
    t9 = zext<?>(v4224)
   t10 = zext<?>(v4233)
   t11 = zext<?>(v4242)
   t12 = (v4250 >> 0x18)
   t13 = zext<?>(v4259)
   t14 = zext<?>(v4275)
   t15 = (v4283 >> 0x17)
   t16 = zext<?>(v4292)
   t17 = concat(0x0, (((~(v4309) & ~(v4313)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v4325)
   t19 = zext<?>(v4328)
   t20 = zext<?>(v4339)
   t21 = zext<?>(v4348)
   t22 = (v4349 << 0x18)
   t23 = (v4243 | v4359)
   t24 = zext<?>(v4373)
   t25 = zext<?>(v4381)
   t26 = (v4389 >> 0x30)
   t27 = (v4398 >> 0x2f)
   t28 = zext<?>(v4407)
   t29 = concat(0x0, (((~(v4424) & ~(v4428)) == 1) ? 0x1 : 0x0))
   t30 = zext<?>(v4432)
   t31 = zext<?>(v4441)
   t32 = concat(0x0, ((v4462 == 1) ? 0x1 : 0x0))
   t33 = zext<?>(v4466)
   t34 = zext<?>(v4474)
   t35 = zext<?>(v4482)
   t36 = concat(extract<63:16>(v4391), (extract<15:0>(v4391) + zext<?>(v4492)))
   t37 = zext<?>(v4506)
   t38 = (v4515 & v4366)
   t39 = zext<?>(v4524)
   t40 = (v4525 << 0x30)
   t41 = (v4517 | v4533)
   t42 = zext<?>(v4560)
   t43 = zext<?>(v4563)
   t44 = zext<?>(v4571)
   t45 = zext<?>(v4580)
   t46 = zext<?>(v4585)
   t47 = zext<?>(v4593)
   t48 = zext<?>(v4602)
   t49 = zext<?>(v4605)
   t50 = zext<?>(v4614)
   t51 = (v4622 >> 0x1f)
   t52 = (v4631 >> 0x1e)
   t53 = zext<?>(v4640)
   t54 = concat(0x0, ((v4657 == 1) ? 0x1 : 0x0))
   t55 = concat(0x0, (((~(v4674) & ~(v4678)) == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4682)
   t57 = zext<?>(v4693)
   t58 = zext<?>(v4698)
   t59 = zext<?>(v4707)
   t60 = (v4708 << 0x1f)
   t61 = (v4615 | v4718)
   t62 = zext<?>(v4732)
   t63 = zext<?>(v4740)
   t64 = (v4748 >> 0x3e)
   t65 = concat(0x46da9d, ((v4759 == 1) ? 0x1 : 0x0))
   t66 = concat(extract<63:8>(v4683), ((v4772 == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, (((v4657 == 1) ? 0x1 : 0x0) & ((v4772 == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, ((((v4657 == 1) ? 0x1 : 0x0) & ((v4772 == 1) ? 0x1 : 0x0)) | ((v4759 == 1) ? 0x1 : 0x0)))
   t69 = zext<?>(v4790)
   t70 = concat(extract<63:8>(v4791), ((v4796 == 1) ? 0x1 : 0x0))
   t71 = concat(0x0, ((((~(v4674) & ~(v4678)) == 1) ? 0x1 : 0x0) & ((v4796 == 1) ? 0x1 : 0x0)))
   t72 = concat(extract<63:8>(v4791), (((~(v4809) & ~(v4813)) == 1) ? 0x1 : 0x0))
   t73 = concat(extract<63:8>(v4791), ((((~(v4809) & ~(v4813)) == 1) ? 0x1 : 0x0) | ((((~(v4674) & ~(v4678)) == 1) ? 0x1 : 0x0) & ((v4796 == 1) ? 0x1 : 0x0))))
   t74 = concat(0x0, (((((v4657 == 1) ? 0x1 : 0x0) & ((v4772 == 1) ? 0x1 : 0x0)) | ((v4759 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4750)))
   t75 = concat(0x0, ((((((v4657 == 1) ? 0x1 : 0x0) & ((v4772 == 1) ? 0x1 : 0x0)) | ((v4759 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4750)) - (((((~(v4809) & ~(v4813)) == 1) ? 0x1 : 0x0) | ((((~(v4674) & ~(v4678)) == 1) ? 0x1 : 0x0) & ((v4796 == 1) ? 0x1 : 0x0))) + zext<?>(v4832))))
   t76 = zext<?>(v4843)
   t77 = (v4844 << 0x3e)
   t78 = (v4725 & v4853)
   t79 = (v4855 | v4846)
   t80 = (v5442 - v5444)
   t81 = (v6137 ^ v6133)
   t82 = (v6139 * v6133)
   t83 = (v6150 >> 0x3c)
   t84 = (v6187 >> 0x30)
   t85 = zext<?>(v6198)
   t86 = (v6191 >> (zext<64>(extract<7:0>(v6152)) & 0x3f))
   t87 = (v6201 ^ v6146)
   t88 = (v6208 * v6133)
   t89 = (v6221 ^ v6219)
   t90 = (v6223 * v6219)
   t91 = (v6234 >> 0x3c)
   t92 = (v6243 >> 0x30)
   t93 = zext<?>(v6254)
   t94 = (v6247 >> (zext<64>(extract<7:0>(v6236)) & 0x3f))
   t95 = (v6257 ^ v6230)
   t96 = (v6264 * v6219)
   t97 = (v6215 ^ v6271)
   t98 = concat(0x0, ((v6338 == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v6342)
  t100 = (v6354 ^ v6352)
  t101 = (v6358 * v6352)
  t102 = (v6369 >> 0x3c)
  t103 = (v6378 >> 0x30)
  t104 = zext<?>(v6389)
  t105 = (v6382 >> (zext<64>(extract<7:0>(v6371)) & 0x3f))
  t106 = (v6392 ^ v6365)
  t107 = (v6399 * v6352)
  t108 = (v6406 ^ v6271)
  t109 = concat(0x0, ((v6441 == 1) ? 0x1 : 0x0))
  t110 = (v6447 ^ v6445)
  t111 = (v6449 * v6445)
  t112 = (v6460 >> 0x3c)
  t113 = (v6469 >> 0x30)
  t114 = zext<?>(v6480)
  t115 = (v6473 >> (zext<64>(extract<7:0>(v6462)) & 0x3f))
  t116 = (v6483 ^ v6456)
  t117 = (v6490 * v6445)
  t118 = (v6497 ^ v6271)
  t119 = concat(0x0, ((v6530 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v6534)
  t121 = (v6356 ^ v6544)
  t122 = (v6546 * v6544)
  t123 = (v6557 >> 0x3c)
  t124 = (v6566 >> 0x30)
  t125 = zext<?>(v6577)
  t126 = (v6570 >> (zext<64>(extract<7:0>(v6559)) & 0x3f))
  t127 = (v6580 ^ v6553)
  t128 = (v6587 * v6544)
  t129 = (v6594 ^ v6271)
  t130 = (v6642 + v6634)
  t131 = (v6765 - v6784)
  t132 = (v6806 - v6798)
  t133 = (v6837 >> 0x20)
  t134 = (v6839 - v6798)
  t135 = (v3330 + v4133)
  t136 = (v7000 + v6998)
  t137 = (v7002 - v6994)
  t138 = (v6992 - v6994)
  t139 = (v6994 + v6955)
  t140 = (v7077 + v6998)
  t141 = (v7100 - v7096)
  t142 = (v7096 + v6955)
  t143 = (v7102 + v3942)
  t144 = zext<?>(v7228)
  t145 = (v7306 >> 0x1f)
  t146 = zext<?>(v7317)
  t147 = zext<?>(v7320)
  t148 = zext<?>(v7328)
  t149 = zext<?>(v7337)
  t150 = (v7338 << 0x1f)
  t151 = zext<?>(v7355)
  t152 = zext<?>(v7358)
  t153 = (v7359 | v7348)
  t154 = zext<?>(v7373)
  t155 = zext<?>(v7376)
  t156 = (v7396 - v7388)
  t157 = (v7398 + v7406)
  t158 = zext<?>(v7422)
  t159 = zext<?>(v7430)
  t160 = zext<?>(v7433)
  t161 = zext<?>(v7441)
  t162 = zext<?>(v7449)
  t163 = concat(0x0, (((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v7493)
  t165 = zext<?>(v7496)
  t166 = zext<?>(v7505)
  t167 = zext<?>(v7513)
  t168 = concat(extract<63:8>(v7514), ((v7527 == 1) ? 0x1 : 0x0))
  t169 = concat(0x0, ((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7527 == 1) ? 0x1 : 0x0)))
  t170 = concat(extract<63:8>(v7514), (((~(v7540) & ~(v7544)) == 1) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v7514), ((((~(v7540) & ~(v7544)) == 1) ? 0x1 : 0x0) | ((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7527 == 1) ? 0x1 : 0x0))))
  t172 = concat(extract<63:8>(v7514), (((((~(v7540) & ~(v7544)) == 1) ? 0x1 : 0x0) | ((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7527 == 1) ? 0x1 : 0x0))) - zext<?>(v7557)))
  t173 = (v7366 & v7571)
  t174 = (v7388 + v7416)
  t175 = (v7573 - v7580)
  t176 = (v7588 + v7596)
  t177 = concat(extract<63:8>(v7514), -((((((~(v7540) & ~(v7544)) == 1) ? 0x1 : 0x0) | ((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7527 == 1) ? 0x1 : 0x0))) - zext<?>(v7557))))
  t178 = zext<?>(v7615)
  t179 = (v7616 << 0x3e)
  t180 = (v7598 + v7618)
  t181 = (v7408 - v7416)
  t182 = (v7663 + v7655)
  t183 = (v7767 - v7769)
  t184 = (v7771 - v6735)
  t185 = (v7787 + v7779)
  t186 = (v7822 + v6765)
  t187 = (v7847 * v7849)
  t188 = (v7902 * v7849)
  t189 = zext<?>(v7984)
  t190 = zext<?>(v7987)
  t191 = zext<?>(v7995)
  t192 = zext<?>(v7998)
  t193 = zext<?>(v8006)
  t194 = zext<?>(v8015)
  t195 = zext<?>(v8018)
  t196 = zext<?>(v8026)
  t197 = zext<?>(v8035)
  t198 = zext<?>(v8038)
  t199 = zext<?>(v8047)
  t200 = (v8055 >> 0x19)
  t201 = zext<?>(v8064)
  t202 = zext<?>(v8067)
  t203 = zext<?>(v8077)
  t204 = concat(0x0, (((~(v8094) & ~(v8098)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v8127)
  t206 = zext<?>(v8138)
  t207 = zext<?>(v8147)
  t208 = (v8148 << 0x19)
  t209 = (v8048 | v8158)
  t210 = zext<?>(v8172)
  t211 = zext<?>(v8180)
  t212 = (v8188 >> 0x32)
  t213 = (v7982 >> 0x31)
  t214 = zext<?>(v8204)
  t215 = zext<?>(v8214)
  t216 = zext<?>(v8223)
  t217 = concat(0x0, ((v8246 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8250)
  t219 = concat(0x0, (((~(v8267) & ~(v8271)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v8275)
  t221 = zext<?>(v8283)
  t222 = concat(extract<63:16>(v8190), (extract<15:0>(v8190) + zext<?>(v8294)))
  t223 = zext<?>(v8436)
  t224 = (v8445 & v8165)
  t225 = zext<?>(v8454)
  t226 = (v8455 << 0x32)
  t227 = (v8447 - v8470)
  t228 = (v8472 + v8463)
  t229 = (v8524 - v8494)
  t230 = (v8556 - v8494)
  t231 = (v8661 - v8653)
  t232 = (v8671 + v8663)
  t233 = (v9000 * v8998)
  t234 = (v9006 >> 0x20)
  t235 = (v9015 >> 0x3c)
  t236 = (v9008 >> (zext<64>(extract<7:0>(v9017)) & 0x3f))
  t237 = (v9024 ^ v9002)
  t238 = (v9031 * v8998)
  t239 = (v9038 ^ v8996)
  t240 = concat(extract<63:8>(v8936), 0x0)
  t241 = (v9053 * v9042)
  t242 = (v9059 ^ v8996)
  t243 = (v9061 ^ v9055)
  t244 = (v9075 * v9042)
  t245 = (v9081 - v9077)
  t246 = extract<63:56>(v2048)
  t247 = extract<55:48>(v2048)
  t248 = extract<47:40>(v2048)
  t249 = extract<39:32>(v2048)
  t250 = extract<31:24>(v2048)
  t251 = extract<23:16>(v2048)
  t252 = extract<15:8>(v2048)
  t253 = extract<63:56>(v2050)
  t254 = extract<55:48>(v2050)
  t255 = extract<47:40>(v2050)
  t256 = extract<39:32>(v2050)
  t257 = extract<31:24>(v2050)
  t258 = extract<23:16>(v2050)
  t259 = extract<15:8>(v2050)
  t260 = extract<63:56>(v2054)
  t261 = extract<55:48>(v2054)
  t262 = extract<47:40>(v2054)
  t263 = extract<39:32>(v2054)
  t264 = extract<31:24>(v2054)
  t265 = extract<23:16>(v2054)
  t266 = extract<15:8>(v2054)
  t267 = extract<63:56>(v2058)
  t268 = extract<55:48>(v2058)
  t269 = extract<47:40>(v2058)
  t270 = extract<39:32>(v2058)
  t271 = extract<31:24>(v2058)
  t272 = extract<23:16>(v2058)
  t273 = extract<15:8>(v2058)
  t274 = extract<63:56>(v2056)
  t275 = extract<55:48>(v2056)
  t276 = extract<47:40>(v2056)
  t277 = extract<39:32>(v2056)
  t278 = extract<31:24>(v2056)
  t279 = extract<23:16>(v2056)
  t280 = extract<15:8>(v2056)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2053)
  t289 = extract<55:48>(v2053)
  t290 = extract<47:40>(v2053)
  t291 = extract<39:32>(v2053)
  t292 = extract<31:24>(v2053)
  t293 = extract<23:16>(v2053)
  t294 = extract<15:8>(v2053)
  t295 = extract<63:56>(v2055)
  t296 = extract<55:48>(v2055)
  t297 = extract<47:40>(v2055)
  t298 = extract<39:32>(v2055)
  t299 = extract<31:24>(v2055)
  t300 = extract<23:16>(v2055)
  t301 = extract<15:8>(v2055)
  t302 = extract<63:56>(v2057)
  t303 = extract<55:48>(v2057)
  t304 = extract<47:40>(v2057)
  t305 = extract<39:32>(v2057)
  t306 = extract<31:24>(v2057)
  t307 = extract<23:16>(v2057)
  t308 = extract<15:8>(v2057)
  t309 = extract<63:56>(v2403)
  t310 = extract<55:48>(v2403)
  t311 = extract<47:40>(v2403)
  t312 = extract<39:32>(v2403)
  t313 = extract<31:24>(v2403)
  t314 = extract<23:16>(v2403)
  t315 = extract<15:8>(v2403)
  t316 = extract<63:56>(v2059)
  t317 = extract<55:48>(v2059)
  t318 = extract<47:40>(v2059)
  t319 = extract<39:32>(v2059)
  t320 = extract<31:24>(v2059)
  t321 = extract<23:16>(v2059)
  t322 = extract<15:8>(v2059)
  t323 = extract<63:56>(v2049)
  t324 = extract<55:48>(v2049)
  t325 = extract<47:40>(v2049)
  t326 = extract<39:32>(v2049)
  t327 = extract<31:24>(v2049)
  t328 = extract<23:16>(v2049)
  t329 = extract<15:8>(v2049)
  t330 = extract<63:56>(v3200)
  t331 = extract<55:48>(v3200)
  t332 = extract<47:40>(v3200)
  t333 = extract<39:32>(v3200)
  t334 = extract<31:24>(v3200)
  t335 = extract<23:16>(v3200)
  t336 = extract<15:8>(v3200)
  t337 = extract<63:56>(v3213)
  t338 = extract<55:48>(v3213)
  t339 = extract<47:40>(v3213)
  t340 = extract<39:32>(v3213)
  t341 = extract<31:24>(v3213)
  t342 = extract<23:16>(v3213)
  t343 = extract<15:8>(v3213)
  t344 = extract<63:56>(v3226)
  t345 = extract<55:48>(v3226)
  t346 = extract<47:40>(v3226)
  t347 = extract<39:32>(v3226)
  t348 = extract<31:24>(v3226)
  t349 = extract<23:16>(v3226)
  t350 = extract<15:8>(v3226)
  t351 = extract<63:56>(v3278)
  t352 = extract<55:48>(v3278)
  t353 = extract<47:40>(v3278)
  t354 = extract<39:32>(v3278)
  t355 = extract<31:24>(v3278)
  t356 = extract<23:16>(v3278)
  t357 = extract<15:8>(v3278)
  t358 = extract<63:56>(v3291)
  t359 = extract<55:48>(v3291)
  t360 = extract<47:40>(v3291)
  t361 = extract<39:32>(v3291)
  t362 = extract<31:24>(v3291)
  t363 = extract<23:16>(v3291)
  t364 = extract<15:8>(v3291)
  t365 = extract<63:56>(v3304)
  t366 = extract<55:48>(v3304)
  t367 = extract<47:40>(v3304)
  t368 = extract<39:32>(v3304)
  t369 = extract<31:24>(v3304)
  t370 = extract<23:16>(v3304)
  t371 = extract<15:8>(v3304)
  t372 = extract<63:56>(v3317)
  t373 = extract<55:48>(v3317)
  t374 = extract<47:40>(v3317)
  t375 = extract<39:32>(v3317)
  t376 = extract<31:24>(v3317)
  t377 = extract<23:16>(v3317)
  t378 = extract<15:8>(v3317)
  t379 = extract<63:56>(v3330)
  t380 = extract<55:48>(v3330)
  t381 = extract<47:40>(v3330)
  t382 = extract<39:32>(v3330)
  t383 = extract<31:24>(v3330)
  t384 = extract<23:16>(v3330)
  t385 = extract<15:8>(v3330)
  t386 = extract<63:56>(v3914)
  t387 = extract<55:48>(v3914)
  t388 = extract<47:40>(v3914)
  t389 = extract<39:32>(v3914)
  t390 = extract<31:24>(v3914)
  t391 = extract<23:16>(v3914)
  t392 = extract<15:8>(v3914)
  t393 = extract<63:56>(v3942)
  t394 = extract<55:48>(v3942)
  t395 = extract<47:40>(v3942)
  t396 = extract<39:32>(v3942)
  t397 = extract<31:24>(v3942)
  t398 = extract<23:16>(v3942)
  t399 = extract<15:8>(v3942)
  t400 = extract<63:56>((v3330 + v4133))
  t401 = extract<55:48>((v3330 + v4133))
  t402 = extract<47:40>((v3330 + v4133))
  t403 = extract<39:32>((v3330 + v4133))
  t404 = extract<31:24>((v3330 + v4133))
  t405 = extract<23:16>((v3330 + v4133))
  t406 = extract<15:8>((v3330 + v4133))
  t407 = extract<31:0>(v4171)
  t408 = (v4173 & 0xffffff)
  t409 = (v4184 & 0x612b96)
  t410 = (v4187 + v4187)
  t411 = extract<31:0>((0xffffffffffe12b96 + v4171))
  t412 = (v4204 & 0xffffff)
  t413 = -(v4195)
  t414 = (v4215 + extract<31:0>(v4171))
  t415 = (v4224 + 0xffe12b96)
  t416 = (v4233 & 0xffffff)
  t417 = extract<31:0>(v4252)
  t418 = extract<63:56>(v4252)
  t419 = extract<55:48>(v4252)
  t420 = extract<47:40>(v4252)
  t421 = extract<39:32>(v4252)
  t422 = extract<31:24>(v4252)
  t423 = extract<23:16>(v4252)
  t424 = extract<15:8>(v4252)
  t425 = (v4259 & 0xffffff)
  t426 = (extract<31:0>(v4285) & 0xfffa05c5)
  t427 = (v4242 - v4207)
  t428 = (v4207 - v4176)
  t429 = extract<31:0>(v4262)
  t430 = ((v4325 + 0x7d02e2) + zext<?>(v4319))
  t431 = (v4328 - v4292)
  t432 = (v4339 - extract<31:0>(v4315))
  t433 = (v4348 & 0xffffff)
  t434 = (v4328 & 0xffffff)
  t435 = (extract<31:0>(v4400) & 0x3018)
  t436 = (v4373 - v4381)
  t437 = (v4292 + extract<31:0>(v4315))
  t438 = -(v4432)
  t439 = (v4441 & 0xffffff)
  t440 = (extract<31:0>(v4464) & extract<31:0>(v4315))
  t441 = (v4466 | extract<31:0>(v4430))
  t442 = (v4474 | v4407)
  t443 = (v4381 - v4275)
  t444 = (extract<31:0>(v4498) - v4482)
  t445 = (v4506 + 0x180c)
  t446 = extract<63:56>(v4540)
  t447 = extract<55:48>(v4540)
  t448 = extract<47:40>(v4540)
  t449 = extract<39:32>(v4540)
  t450 = extract<31:24>(v4540)
  t451 = extract<23:16>(v4540)
  t452 = extract<15:8>(v4540)
  t453 = (v4560 & 0x42b5b6b)
  t454 = (v4563 + v4563)
  t455 = extract<31:0>((v4171 + v4558))
  t456 = (v4580 & 0x7fffffff)
  t457 = -(v4571)
  t458 = extract<31:0>((v4171 + v4594))
  t459 = (v4602 + 0x42b5b6b)
  t460 = (v4605 & 0x7fffffff)
  t461 = (extract<31:0>(v4633) & 0xdb53bf4)
  t462 = (v4585 - 0x42b5b6b)
  t463 = (v4614 - v4585)
  t464 = (extract<31:0>(v4624) + extract<31:0>(v4663))
  t465 = extract<31:0>((v4683 + v4691))
  t466 = (v4693 - v4640)
  t467 = (v4698 - extract<31:0>(v4680))
  t468 = (v4693 & 0x7fffffff)
  t469 = (v4707 & 0x7fffffff)
  t470 = (v4732 - 0x46da9dfa)
  t471 = (v4682 & 0x7fffffff)
  t472 = (v4640 | extract<31:0>(v4680))
  t473 = (v4740 - v4732)
  t474 = ((((((v4657 == 1) ? 0x1 : 0x0) & ((v4772 == 1) ? 0x1 : 0x0)) | ((v4759 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4750)) - (((((~(v4809) & ~(v4813)) == 1) ? 0x1 : 0x0) | ((((~(v4674) & ~(v4678)) == 1) ? 0x1 : 0x0) & ((v4796 == 1) ? 0x1 : 0x0))) + zext<?>(v4832)))
  t475 = zext<?>(v4842)
  t476 = extract<63:56>(v4862)
  t477 = extract<55:48>(v4862)
  t478 = extract<47:40>(v4862)
  t479 = extract<39:32>(v4862)
  t480 = extract<31:24>(v4862)
  t481 = extract<23:16>(v4862)
  t482 = extract<15:8>(v4862)
  t483 = extract<63:56>(v5458)
  t484 = extract<55:48>(v5458)
  t485 = extract<47:40>(v5458)
  t486 = extract<39:32>(v5458)
  t487 = extract<31:24>(v5458)
  t488 = extract<23:16>(v5458)
  t489 = extract<15:8>(v5458)
  t490 = extract<31:0>(v6152)
  t491 = extract<31:0>(v6236)
  t492 = (v6316 - v6323)
  t493 = extract<31:0>(v6340)
  t494 = ((v6338 == 1) ? 0x1 : 0x0)
  t495 = extract<31:0>(v6371)
  t496 = (v6419 - v6426)
  t497 = extract<31:0>(v6462)
  t498 = (v6508 - v6515)
  t499 = extract<31:0>(v6532)
  t500 = ((v6530 == 1) ? 0x1 : 0x0)
  t501 = extract<31:0>(v6559)
  t502 = extract<63:56>(v6598)
  t503 = extract<55:48>(v6598)
  t504 = extract<47:40>(v6598)
  t505 = extract<39:32>(v6598)
  t506 = extract<31:24>(v6598)
  t507 = extract<23:16>(v6598)
  t508 = extract<15:8>(v6598)
  t509 = extract<63:56>(v6934)
  t510 = extract<55:48>(v6934)
  t511 = extract<47:40>(v6934)
  t512 = extract<39:32>(v6934)
  t513 = extract<31:24>(v6934)
  t514 = extract<23:16>(v6934)
  t515 = extract<15:8>(v6934)
  t516 = extract<63:56>(v7058)
  t517 = extract<55:48>(v7058)
  t518 = extract<47:40>(v7058)
  t519 = extract<39:32>(v7058)
  t520 = extract<31:24>(v7058)
  t521 = extract<23:16>(v7058)
  t522 = extract<15:8>(v7058)
  t523 = extract<63:56>(v7130)
  t524 = extract<55:48>(v7130)
  t525 = extract<47:40>(v7130)
  t526 = extract<39:32>(v7130)
  t527 = extract<31:24>(v7130)
  t528 = extract<23:16>(v7130)
  t529 = extract<15:8>(v7130)
  t530 = (extract<31:0>(v6443) & extract<31:0>(v6340))
  t531 = extract<31:0>(v7308)
  t532 = (v7317 | 0x1ffff)
  t533 = (0x1ffff + extract<31:0>(v7308))
  t534 = (v7328 - v7320)
  t535 = extract<31:0>(v7304)
  t536 = (v7355 & 0x7fffffff)
  t537 = extract<31:0>((0xffffffffffffffff + v7304))
  t538 = (v7373 & 0x7fffffff)
  t539 = (v7430 & 0x7fffffff)
  t540 = (v7337 & 0x7fffffff)
  t541 = (v7376 & 0x7fffffff)
  t542 = (v7422 - v7449)
  t543 = extract<63:56>(v7480)
  t544 = extract<55:48>(v7480)
  t545 = extract<47:40>(v7480)
  t546 = extract<39:32>(v7480)
  t547 = extract<31:24>(v7480)
  t548 = extract<23:16>(v7480)
  t549 = extract<15:8>(v7480)
  t550 = extract<31:0>((v7308 + v7474))
  t551 = (v7493 + 0x1ffff)
  t552 = (v7496 & 0x7fffffff)
  t553 = (v7320 + extract<31:0>(v7474))
  t554 = (v7513 & 0x7fffffff)
  t555 = (v7441 - v7505)
  t556 = (v7505 - v7433)
  t557 = -((((((~(v7540) & ~(v7544)) == 1) ? 0x1 : 0x0) | ((((~(v7468) & ~(v7472)) == 1) ? 0x1 : 0x0) & ((v7527 == 1) ? 0x1 : 0x0))) - zext<?>(v7557)))
  t558 = zext<?>(v7614)
  t559 = extract<63:56>(v7679)
  t560 = extract<55:48>(v7679)
  t561 = extract<47:40>(v7679)
  t562 = extract<39:32>(v7679)
  t563 = extract<31:24>(v7679)
  t564 = extract<23:16>(v7679)
  t565 = extract<15:8>(v7679)
  t566 = extract<63:56>(v7826)
  t567 = extract<55:48>(v7826)
  t568 = extract<47:40>(v7826)
  t569 = extract<39:32>(v7826)
  t570 = extract<31:24>(v7826)
  t571 = extract<23:16>(v7826)
  t572 = extract<15:8>(v7826)
  t573 = extract<31:0>(v7982)
  t574 = (v7984 & 0x1ffffff)
  t575 = (v7995 & 0x3837c7)
  t576 = (v7998 + v7998)
  t577 = extract<31:0>((0x13837c7 + v7982))
  t578 = (v8015 & 0x1ffffff)
  t579 = -(v8006)
  t580 = extract<31:0>((v7982 + v8027))
  t581 = (v8035 + 0x13837c7)
  t582 = (v8038 & 0x1ffffff)
  t583 = extract<31:0>(v8057)
  t584 = (v8064 & 0x1ffffff)
  t585 = (extract<31:0>(v8075) & 0xf04a55)
  t586 = (v8047 - v8018)
  t587 = (v8018 - v7987)
  t588 = ((extract<31:0>(v8057) + 0x178252a) + zext<?>(v8121))
  t589 = (v8127 - v8077)
  t590 = (v8138 - extract<31:0>(v8100))
  t591 = (v8147 & 0x1ffffff)
  t592 = (v8127 & 0x1ffffff)
  t593 = (extract<31:0>(v8197) & 0x2b5)
  t594 = (v8077 + extract<31:0>(v8100))
  t595 = -(v8214)
  t596 = (v8223 & 0x1ffffff)
  t597 = (extract<31:0>(v8248) & extract<31:0>(v8100))
  t598 = (v8172 - v8180)
  t599 = (extract<31:0>(v8273) | v8250)
  t600 = (v8275 + v8204)
  t601 = (v8180 - v8067)
  t602 = extract<63:56>(v8315)
  t603 = extract<55:48>(v8315)
  t604 = extract<47:40>(v8315)
  t605 = extract<39:32>(v8315)
  t606 = extract<31:24>(v8315)
  t607 = extract<23:16>(v8315)
  t608 = extract<15:8>(v8315)
  t609 = extract<63:56>(v8328)
  t610 = extract<55:48>(v8328)
  t611 = extract<47:40>(v8328)
  t612 = extract<39:32>(v8328)
  t613 = extract<31:24>(v8328)
  t614 = extract<23:16>(v8328)
  t615 = extract<15:8>(v8328)
  t616 = extract<63:56>(v8341)
  t617 = extract<55:48>(v8341)
  t618 = extract<47:40>(v8341)
  t619 = extract<39:32>(v8341)
  t620 = extract<31:24>(v8341)
  t621 = extract<23:16>(v8341)
  t622 = extract<15:8>(v8341)
  t623 = extract<63:56>(v8380)
  t624 = extract<55:48>(v8380)
  t625 = extract<47:40>(v8380)
  t626 = extract<39:32>(v8380)
  t627 = extract<31:24>(v8380)
  t628 = extract<23:16>(v8380)
  t629 = extract<15:8>(v8380)
  t630 = extract<63:56>(v8404)
  t631 = extract<55:48>(v8404)
  t632 = extract<47:40>(v8404)
  t633 = extract<39:32>(v8404)
  t634 = extract<31:24>(v8404)
  t635 = extract<23:16>(v8404)
  t636 = extract<15:8>(v8404)
  t637 = (extract<31:0>(v8417) - v8283)
  t638 = (v8436 + 0x215a)
  t639 = extract<63:56>(v8616)
  t640 = extract<55:48>(v8616)
  t641 = extract<47:40>(v8616)
  t642 = extract<39:32>(v8616)
  t643 = extract<31:24>(v8616)
  t644 = extract<23:16>(v8616)
  t645 = extract<15:8>(v8616)
  t646 = extract<63:56>(v8906)
  t647 = extract<55:48>(v8906)
  t648 = extract<47:40>(v8906)
  t649 = extract<39:32>(v8906)
  t650 = extract<31:24>(v8906)
  t651 = extract<23:16>(v8906)
  t652 = extract<15:8>(v8906)
  t653 = extract<63:56>(v8936)
  t654 = extract<55:48>(v8936)
  t655 = extract<47:40>(v8936)
  t656 = extract<39:32>(v8936)
  t657 = extract<31:24>(v8936)
  t658 = extract<23:16>(v8936)
  t659 = extract<15:8>(v8936)
  t660 = extract<7:0>(v9077)
  t661 = (0x2 * extract<7:0>(v9077))
  t662 = (0x3 * extract<7:0>(v9077))
  t663 = (0x4 * extract<7:0>(v9077))
  t664 = (0x5 * extract<7:0>(v9077))
  t665 = (0x6 * extract<7:0>(v9077))
  t666 = (0x7 * extract<7:0>(v9077))
  t667 = (0x8 * extract<7:0>(v9077))
  t668 = (0x9 * extract<7:0>(v9077))
  t669 = (0xa * extract<7:0>(v9077))
  t670 = (0xb * extract<7:0>(v9077))
  t671 = (0xc * extract<7:0>(v9077))
  t672 = (0xd * extract<7:0>(v9077))
  t673 = (0xe * extract<7:0>(v9077))
  t674 = (0xf * extract<7:0>(v9077))
  t675 = (0x10 * extract<7:0>(v9077))
  t676 = (0x11 * extract<7:0>(v9077))
  t677 = (0x12 * extract<7:0>(v9077))
  t678 = (0x13 * extract<7:0>(v9077))
  t679 = (0x14 * extract<7:0>(v9077))
  t680 = (0x15 * extract<7:0>(v9077))
  t681 = (0x16 * extract<7:0>(v9077))
  t682 = (0x17 * extract<7:0>(v9077))
  t683 = (0x18 * extract<7:0>(v9077))
  t684 = (0x19 * extract<7:0>(v9077))
  t685 = (0x1a * extract<7:0>(v9077))
  t686 = (0x1b * extract<7:0>(v9077))
  t687 = (0x1c * extract<7:0>(v9077))
  t688 = (0x1d * extract<7:0>(v9077))
  t689 = (0x1e * extract<7:0>(v9077))
  t690 = (0x1f * extract<7:0>(v9077))
  t691 = (0x20 * extract<7:0>(v9077))
  t692 = (0x21 * extract<7:0>(v9077))
  t693 = (0x22 * extract<7:0>(v9077))
  t694 = (0x23 * extract<7:0>(v9077))
  t695 = (0x24 * extract<7:0>(v9077))
  t696 = (0x25 * extract<7:0>(v9077))
  t697 = (0x26 * extract<7:0>(v9077))
  t698 = (0x27 * extract<7:0>(v9077))
  t699 = (0x28 * extract<7:0>(v9077))
  t700 = (0x29 * extract<7:0>(v9077))
  t701 = (0x2a * extract<7:0>(v9077))
  t702 = (0x2b * extract<7:0>(v9077))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140131aa7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f87c3e: mov rbp, rsp
    rbp = v2770;

    // 0x141f87c48: mov r15, r12
    r15 = v2673;

    // 0x141f87c4b: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141f87c53: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141f87cce: mov r12, rdx
    r12 = v2918;

    // 0x141f87cd1: mov rax, r8
    rax = v2794;

    // 0x141f87cdb: mov r9, r12
    r9 = v2935;

    // 0x141f87d02: mov rdi, rax
    rdi = v2922;

    // 0x141f87d08: mov rax, qword ptr [r15 + 0xf0]
    rax = v2406;

    // 0x141f87d20: add r8, r9
    r8 = v3018;

    // 0x141f87d4b: mov rbx, r10
    rbx = v3067;

    // 0x141f87d59: mov r13, r9
    r13 = v3088;

    // 0x141f87d70: mov r9, r12
    r9 = v2935;

    // 0x141f87d97: add r9, r11
    r9 = v3148;

    // 0x141f87da8: mov r11, r15
    r11 = v2792;

    // 0x141f87db2: mov r10, qword ptr [r15]
    r10 = v2710;

    // 0x141f87dbc: mov r10, qword ptr [r15 + 8]
    r10 = v2048;

    // 0x141f87dc4: mov r15, qword ptr [r15 + 0x50]
    r15 = v2054;

    // 0x141f87dcc: mov r10, qword ptr [r11 + 0x88]
    r10 = v2058;

    // 0x141f87dda: mov r10, qword ptr [r11 + 0xc0]
    r10 = v2390;

    // 0x141f87e01: mov r10, qword ptr [r11 + 0xe8]
    r10 = v2051;

    // 0x141f87e0c: mov r13, qword ptr [r11 + 0xf8]
    r13 = v2053;

    // 0x141f87e1a: mov r10, qword ptr [r11 + 0x120]
    r10 = v2057;

    // 0x141f87e28: mov r10, qword ptr [r11 + 0x170]
    r10 = v2049;

    // 0x141f87e36: mov r10, qword ptr [r11 + 0x30]
    r10 = v2050;

    // 0x141f87e6e: mov r10, r12
    r10 = v2935;

    // 0x141f87e95: add r10, r11
    r10 = v3448;

    // 0x141f87ec0: mov r9, r12
    r9 = v2935;

    // 0x141f87ee3: mov r13, rax
    r13 = v3007;

    // 0x141f87eea: add r9, r10
    r9 = v3546;

    // 0x141f87f04: mov r9, r12
    r9 = v2935;

    // 0x141f87f2b: add r9, r10
    r9 = v3630;

    // 0x141f87f45: mov r9, r12
    r9 = v2935;

    // 0x141f87f6c: add rdi, r10
    rdi = v3712;

    // 0x141f87f84: mov r10, qword ptr [rbp - 0x80]
    r10 = v3239;

    // 0x141f87f9b: mov rdi, r10
    rdi = v3756;

    // 0x141f87fb5: add rdx, r9
    rdx = v3804;

    // 0x141f87fc5: mov r11, qword ptr [rbp - 0x38]
    r11 = v2794;

    // 0x141f87fc9: mov r9, r11
    r9 = v3833;

    // 0x141f88003: add rdi, r10
    rdi = v3890;

    // 0x141f8800a: mov rax, qword ptr [rdx + rcx]
    rax = v3213;

    // 0x141f8801d: mov rax, qword ptr [rdi + rcx]
    rax = v3213;

    // 0x141f88052: mov rdi, r12
    rdi = v2935;

    // 0x141f88070: add rcx, r8
    rcx = v4034;

    // 0x141f88078: sub rcx, rdx
    rcx = v4042;

    // 0x141f8808b: add rax, rdx
    rax = v4072;

    // 0x141f88092: add rax, rdi
    rax = v4080;

    // 0x141f880cd: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3226;

    // 0x141f880d4: mov r9d, esi
    r9 = t1;

    // 0x141f880d7: and r9d, edi
    r9 = t2;

    // 0x141f880da: mov ecx, esi
    rcx = t3;

    // 0x141f880dc: and ecx, 0x612b96
    rcx = t4;

    // 0x141f880e2: add ecx, ecx
    rcx = t5;

    // 0x141f880e4: lea r10d, [rsi - 0x1ed46a]
    r10 = t6;

    // 0x141f880eb: and r10d, edi
    r10 = t7;

    // 0x141f880ee: neg ecx
    rcx = t8;

    // 0x141f880f0: add ecx, esi
    rcx = t9;

    // 0x141f880f2: add ecx, 0xffe12b96
    rcx = t10;

    // 0x141f880f8: and ecx, edi
    rcx = t11;

    // 0x141f880fa: mov r8, rsi
    r8 = v4171;

    // 0x141f880fd: shr r8, 0x18
    r8 = t12;

    // 0x141f88101: mov edx, r8d
    rdx = t13;

    // 0x141f88104: mov rax, r8
    rax = v4252;

    // 0x141f8810e: and edx, edi
    rdx = t14;

    // 0x141f88110: mov r8, rsi
    r8 = v4171;

    // 0x141f88113: shr r8, 0x17
    r8 = t15;

    // 0x141f88117: and r8d, 0xfffa05c5
    r8 = t16;

    // 0x141f88123: seta bl
    rbx = t17;

    // 0x141f88129: mov r9d, eax
    r9 = t18;

    // 0x141f8812c: adc r9d, 0x7d02e2
    r9 = t19;

    // 0x141f88133: mov r10d, r9d
    r10 = t19;

    // 0x141f88136: sub r10d, r8d
    r10 = t20;

    // 0x141f88139: sub r10d, ebx
    r10 = t21;

    // 0x141f8813c: mov r11d, r10d
    r11 = t21;

    // 0x141f8813f: shl r10, 0x18
    r10 = t22;

    // 0x141f88143: or rcx, r10
    rcx = t23;

    // 0x141f88146: and r11d, edi
    r11 = t24;

    // 0x141f88149: and r9d, edi
    r9 = t25;

    // 0x141f8814c: mov rdi, rsi
    rdi = v4171;

    // 0x141f8814f: shr rdi, 0x30
    rdi = t26;

    // 0x141f88153: mov r10, rsi
    r10 = v4171;

    // 0x141f88156: shr r10, 0x2f
    r10 = t27;

    // 0x141f8815a: and r10d, 0x3018
    r10 = t28;

    // 0x141f88167: seta r15b
    r15 = t29;

    // 0x141f8816b: add r8d, ebx
    r8 = t30;

    // 0x141f8816e: neg r8d
    r8 = t31;

    // 0x141f8817b: sete r11b
    r11 = t32;

    // 0x141f8817f: and r11d, ebx
    r11 = t33;

    // 0x141f88182: or r11d, r15d
    r11 = t34;

    // 0x141f88185: or r11d, r10d
    r11 = t35;

    // 0x141f8818b: adc di, 0
    rdi = t36;

    // 0x141f8818f: sub edi, r11d
    rdi = t37;

    // 0x141f8819c: and rax, rcx
    rax = t38;

    // 0x141f8819f: add edi, 0x180c
    rdi = t39;

    // 0x141f881a5: shl rdi, 0x30
    rdi = t40;

    // 0x141f881a9: or rax, rdi
    rax = t41;

    // 0x141f881b5: mov ecx, esi
    rcx = t42;

    // 0x141f881b7: and ecx, edi
    rcx = t43;

    // 0x141f881b9: add ecx, ecx
    rcx = t44;

    // 0x141f881bb: lea ebx, [rsi + rdi]
    rbx = t45;

    // 0x141f881c3: and ebx, eax
    rbx = t46;

    // 0x141f881c5: neg ecx
    rcx = t47;

    // 0x141f881c7: lea r15d, [rsi + rcx]
    r15 = t48;

    // 0x141f881cb: add r15d, 0x42b5b6b
    r15 = t49;

    // 0x141f881d2: and r15d, eax
    r15 = t50;

    // 0x141f881d5: mov r8, rsi
    r8 = v4171;

    // 0x141f881d8: shr r8, 0x1f
    r8 = t51;

    // 0x141f881dc: mov rdx, rsi
    rdx = v4171;

    // 0x141f881df: shr rdx, 0x1e
    rdx = t52;

    // 0x141f881e3: and edx, 0xdb53bf4
    rdx = t53;

    // 0x141f881ed: setb cl
    rcx = t54;

    // 0x141f881f5: seta dil
    rdi = t55;

    // 0x141f881f9: add r8d, ecx
    r8 = t56;

    // 0x141f88202: lea r10d, [r8 + r9]
    r10 = t57;

    // 0x141f88206: mov ebx, r10d
    rbx = t57;

    // 0x141f88209: sub r10d, edx
    r10 = t58;

    // 0x141f8820c: sub r10d, edi
    r10 = t59;

    // 0x141f8820f: mov r11d, r10d
    r11 = t59;

    // 0x141f88212: shl r10, 0x1f
    r10 = t60;

    // 0x141f88216: or r15, r10
    r15 = t61;

    // 0x141f88219: and ebx, eax
    rbx = t62;

    // 0x141f8821b: and r11d, eax
    r11 = t63;

    // 0x141f8821e: mov r10, rsi
    r10 = v4171;

    // 0x141f88221: shr r10, 0x3e
    r10 = t64;

    // 0x141f88228: setb r9b
    r9 = t65;

    // 0x141f88233: sete r8b
    r8 = t66;

    // 0x141f88237: and cl, r8b
    rcx = t67;

    // 0x141f8823a: or cl, r9b
    rcx = t68;

    // 0x141f8823d: or edx, edi
    rdx = t69;

    // 0x141f8823f: sete dl
    rdx = t70;

    // 0x141f88242: and dil, dl
    rdi = t71;

    // 0x141f88248: seta dl
    rdx = t72;

    // 0x141f8824b: or dl, dil
    rdx = t73;

    // 0x141f8824e: add cl, r10b
    rcx = t74;

    // 0x141f88256: sbb cl, dl
    rcx = t75;

    // 0x141f88258: movzx ecx, cl
    rcx = t76;

    // 0x141f8825b: shl rcx, 0x3e
    rcx = t77;

    // 0x141f88269: and r15, rax
    r15 = t78;

    // 0x141f8826c: or r15, rcx
    r15 = t79;

    // 0x141f882c4: add rdx, rdi
    rdx = v4947;

    // 0x141f882c7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2875;

    // 0x141f882cf: sub rdx, rcx
    rdx = v4955;

    // 0x141f882e3: add rsi, rcx
    rsi = v4987;

    // 0x141f882e6: mov r13, qword ptr [rbp - 0x20]
    r13 = v2905;

    // 0x141f882ee: add rsi, rax
    rsi = v4995;

    // 0x141f88336: sub rcx, rdx
    rcx = v5077;

    // 0x141f8834a: add rax, rdx
    rax = v5103;

    // 0x141f8835e: add rcx, rdi
    rcx = v5121;

    // 0x141f88368: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v2994;

    // 0x141f8836f: mov r8, rsi
    r8 = v5152;

    // 0x141f8837c: xor r8, rdi
    r8 = v5156;

    // 0x141f88383: mov rdx, r8
    rdx = v5165;

    // 0x141f88391: mov r10, r8
    r10 = v5165;

    // 0x141f883a1: mov r8, rsi
    r8 = v5152;

    // 0x141f883a4: mov r12, rsi
    r12 = v5152;

    // 0x141f883b1: xor r8, r11
    r8 = v5226;

    // 0x141f883b8: mov rdx, r8
    rdx = v5235;

    // 0x141f883bf: mov r9, r8
    r9 = v5235;

    // 0x141f883da: mov r11, rsi
    r11 = v5152;

    // 0x141f883e7: xor r11, rbx
    r11 = v5292;

    // 0x141f883ee: mov rdx, r11
    rdx = v5301;

    // 0x141f883f5: mov r8, r11
    r8 = v5301;

    // 0x141f88419: mov r9, rsi
    r9 = v5152;

    // 0x141f88426: xor r9, r11
    r9 = v5364;

    // 0x141f8842d: mov rdx, r9
    rdx = v5373;

    // 0x141f88434: mov rbx, r9
    rbx = v5373;

    // 0x141f88465: mov r8, r15
    r8 = v4862;

    // 0x141f88468: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4540;

    // 0x141f8846c: sub r8, rsi
    r8 = t80;

    // 0x141f88473: add r8, rsi
    r8 = v5444;

    // 0x141f88485: mov r8, r12
    r8 = v5224;

    // 0x141f88492: xor r8, r9
    r8 = v5495;

    // 0x141f88499: mov rdx, r8
    rdx = v5504;

    // 0x141f884a0: mov r11, r8
    r11 = v5504;

    // 0x141f884ce: mov rsi, rax
    rsi = v5569;

    // 0x141f884d8: mov r8, r12
    r8 = v5224;

    // 0x141f884e5: xor r8, r9
    r8 = v5591;

    // 0x141f884ec: mov rdx, r8
    rdx = v5600;

    // 0x141f884fa: mov r10, r8
    r10 = v5600;

    // 0x141f8850e: mov r8, r12
    r8 = v5224;

    // 0x141f8851b: xor r8, r9
    r8 = v5663;

    // 0x141f88522: mov rdx, r8
    rdx = v5672;

    // 0x141f88529: mov r11, r8
    r11 = v5672;

    // 0x141f88536: xor r11, r8
    r11 = v5672;

    // 0x141f8854d: mov r8, r12
    r8 = v5224;

    // 0x141f8855a: xor r8, r11
    r8 = v5734;

    // 0x141f88561: mov rdx, r8
    rdx = v5743;

    // 0x141f88568: mov rbx, r8
    rbx = v5743;

    // 0x141f88575: xor rbx, r8
    rbx = v5743;

    // 0x141f88593: mov r15, qword ptr [rbp - 0x10]
    r15 = v2875;

    // 0x141f885a8: sub r8, rdi
    r8 = v5829;

    // 0x141f885b5: mov r9, r12
    r9 = v5224;

    // 0x141f885b8: mov rsi, r12
    rsi = v5224;

    // 0x141f885c5: xor r9, r11
    r9 = v5856;

    // 0x141f885cc: mov rdx, r9
    rdx = v5865;

    // 0x141f885d3: mov r12, r9
    r12 = v5865;

    // 0x141f885ff: mov rbx, rdx
    rbx = v5940;

    // 0x141f88602: mov r9, rsi
    r9 = v5854;

    // 0x141f8860f: xor r9, r11
    r9 = v5946;

    // 0x141f88616: mov rdx, r9
    rdx = v5955;

    // 0x141f8861d: mov rsi, r9
    rsi = v5955;

    // 0x141f88645: add r8, rdi
    r8 = v5803;

    // 0x141f88648: mov rax, rsi
    rax = v6019;

    // 0x141f8864b: sub rax, r8
    rax = v6045;

    // 0x141f8865f: add r11, r8
    r11 = v6037;

    // 0x141f88665: mov rdi, r13
    rdi = v5003;

    // 0x141f88675: sub r13, r11
    r13 = v6088;

    // 0x141f8868d: sub r15, r11
    r15 = v6115;

    // 0x141f88690: sub r15, r13
    r15 = v6117;

    // 0x141f8869d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3942;

    // 0x141f886a1: mov r9, rbx
    r9 = v6135;

    // 0x141f886a4: xor r9, rsi
    r9 = t81;

    // 0x141f886a7: imul r9, rsi
    r9 = t82;

    // 0x141f886ab: mov rdx, r9
    rdx = v6146;

    // 0x141f886ae: shr rdx, 0x3c
    rdx = t83;

    // 0x141f886c0: mov r8, r9
    r8 = v6146;

    // 0x141f886c5: shr r8, cl
    r8 = t84;

    // 0x141f886c8: mov ecx, edx
    rcx = t85;

    // 0x141f886ca: shr r8, cl
    r8 = t86;

    // 0x141f886cd: xor r8, r9
    r8 = t87;

    // 0x141f886d0: imul r8, rsi
    r8 = t88;

    // 0x141f886de: mov r10, rbx
    r10 = v6135;

    // 0x141f886e1: xor r10, r9
    r10 = t89;

    // 0x141f886e4: imul r10, r9
    r10 = t90;

    // 0x141f886e8: mov rdx, r10
    rdx = v6230;

    // 0x141f886eb: shr rdx, 0x3c
    rdx = t91;

    // 0x141f886ef: mov rsi, r10
    rsi = v6230;

    // 0x141f886f4: shr rsi, cl
    rsi = t92;

    // 0x141f886f7: mov ecx, edx
    rcx = t93;

    // 0x141f886f9: shr rsi, cl
    rsi = t94;

    // 0x141f886fc: xor rsi, r10
    rsi = t95;

    // 0x141f886ff: imul rsi, r9
    rsi = t96;

    // 0x141f8870c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3554;

    // 0x141f8871a: mov r12, rcx
    r12 = v6297;

    // 0x141f88721: xor r8, rsi
    r8 = t97;

    // 0x141f88733: sete dl
    rdx = t98;

    // 0x141f88736: mov edi, edx
    rdi = t99;

    // 0x141f88748: mov r9, rbx
    r9 = v6135;

    // 0x141f8874b: mov r14, rbx
    r14 = v6135;

    // 0x141f8874e: xor r9, r8
    r9 = t100;

    // 0x141f88751: imul r9, r8
    r9 = t101;

    // 0x141f88755: mov rdx, r9
    rdx = v6365;

    // 0x141f88758: shr rdx, 0x3c
    rdx = t102;

    // 0x141f8875c: mov r10, r9
    r10 = v6365;

    // 0x141f88761: shr r10, cl
    r10 = t103;

    // 0x141f88764: mov ecx, edx
    rcx = t104;

    // 0x141f88766: shr r10, cl
    r10 = t105;

    // 0x141f88769: xor r10, r9
    r10 = t106;

    // 0x141f8876c: imul r10, r8
    r10 = t107;

    // 0x141f88776: xor r10, rsi
    r10 = t108;

    // 0x141f88789: sete r8b
    r8 = t109;

    // 0x141f88797: mov r10, r14
    r10 = v6356;

    // 0x141f8879a: xor r10, rdi
    r10 = t110;

    // 0x141f8879d: imul r10, rdi
    r10 = t111;

    // 0x141f887a1: mov rdx, r10
    rdx = v6456;

    // 0x141f887a4: shr rdx, 0x3c
    rdx = t112;

    // 0x141f887a8: mov r12, r10
    r12 = v6456;

    // 0x141f887ad: shr r12, cl
    r12 = t113;

    // 0x141f887b0: mov ecx, edx
    rcx = t114;

    // 0x141f887b2: shr r12, cl
    r12 = t115;

    // 0x141f887b5: xor r12, r10
    r12 = t116;

    // 0x141f887b8: imul r12, rdi
    r12 = t117;

    // 0x141f887bf: xor r12, rsi
    r12 = t118;

    // 0x141f887d1: sete dl
    rdx = t119;

    // 0x141f887d4: mov r12d, edx
    r12 = t120;

    // 0x141f887e7: xor r14, rdi
    r14 = t121;

    // 0x141f887ea: imul r14, rdi
    r14 = t122;

    // 0x141f887ee: mov rdx, r14
    rdx = v6553;

    // 0x141f887f1: shr rdx, 0x3c
    rdx = t123;

    // 0x141f887f5: mov r9, r14
    r9 = v6553;

    // 0x141f887fa: shr r9, cl
    r9 = t124;

    // 0x141f887fd: mov ecx, edx
    rcx = t125;

    // 0x141f887ff: shr r9, cl
    r9 = t126;

    // 0x141f88802: xor r9, r14
    r9 = t127;

    // 0x141f88805: imul r9, rdi
    r9 = t128;

    // 0x141f88809: xor r9, rsi
    r9 = t129;

    // 0x141f88813: mov rax, r9
    rax = v6598;

    // 0x141f88816: sub rax, r11
    rax = v6616;

    // 0x141f88819: sub rax, r13
    rax = v6618;

    // 0x141f8881c: sub rax, r15
    rax = v6626;

    // 0x141f88829: add rcx, rax
    rcx = t130;

    // 0x141f8882c: add r11, qword ptr [rbp - 0xc0]
    r11 = v3187;

    // 0x141f88833: add r11, r13
    r11 = v6652;

    // 0x141f88836: add r11, r15
    r11 = v6660;

    // 0x141f88850: mov rdi, rdx
    rdi = v6688;

    // 0x141f8885a: add rax, rcx
    rax = v6678;

    // 0x141f8886e: mov r14, qword ptr [rbp - 0x90]
    r14 = v2796;

    // 0x141f88889: mov r10, qword ptr [rbp - 0x38]
    r10 = v2794;

    // 0x141f8889a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4540;

    // 0x141f8889e: sub rax, rcx
    rax = t131;

    // 0x141f888a6: add rax, rcx
    rax = v6784;

    // 0x141f888a9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3200;

    // 0x141f888ad: sub rsi, rax
    rsi = t132;

    // 0x141f888b3: mov r13, r14
    r13 = v6733;

    // 0x141f888bc: mov r9, qword ptr [rbp - 0x110]
    r9 = v3914;

    // 0x141f888c3: mov rdx, r9
    rdx = v6835;

    // 0x141f888c6: shr rdx, cl
    rdx = t133;

    // 0x141f888c9: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5990;

    // 0x141f888cd: mov rcx, rbx
    rcx = v6846;

    // 0x141f888d4: sub rdx, rax
    rdx = t134;

    // 0x141f888d7: add rax, rcx
    rax = v6798;

    // 0x141f888da: sub rdx, rcx
    rdx = v6854;

    // 0x141f888dd: sub rsi, rcx
    rsi = v6808;

    // 0x141f888e0: mov r14, qword ptr [rbp - 0x58]
    r14 = v6098;

    // 0x141f888e8: add rax, rdx
    rax = v6862;

    // 0x141f888eb: mov rcx, rsi
    rcx = v6878;

    // 0x141f888ee: sub rcx, rdx
    rcx = v6900;

    // 0x141f888f1: or rdi, qword ptr [rbp - 0x10]
    rdi = v6297;

    // 0x141f888f9: mov r15, rdi
    r15 = v6910;

    // 0x141f88900: add rcx, rax
    rcx = v6892;

    // 0x141f88923: mov r12, qword ptr [rbp - 0x40]
    r12 = v2845;

    // 0x141f88927: or r12, r11
    r12 = v6974;

    // 0x141f8892a: or r12, rbx
    r12 = v6976;

    // 0x141f8892d: mov rbx, r12
    rbx = v6983;

    // 0x141f88930: mov rdx, qword ptr [rbp - 0x30]
    rdx = t135;

    // 0x141f88934: imul rbx, rdx
    rbx = v6992;

    // 0x141f88938: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4133;

    // 0x141f8893f: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4862;

    // 0x141f88946: add rdi, rsi
    rdi = t136;

    // 0x141f88949: sub rdi, rbx
    rdi = t137;

    // 0x141f88950: sub rdx, rbx
    rdx = t138;

    // 0x141f88953: sub rdx, rdi
    rdx = v7022;

    // 0x141f88956: add rbx, rcx
    rbx = t139;

    // 0x141f88959: add rbx, rdi
    rbx = v7038;

    // 0x141f88960: add rbx, rdx
    rbx = v7046;

    // 0x141f88967: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3213;

    // 0x141f8896b: add rdx, rsi
    rdx = t140;

    // 0x141f8896e: mov rdi, r12
    rdi = v6983;

    // 0x141f88971: or rdi, r14
    rdi = v7087;

    // 0x141f88974: imul rdi, rdx
    rdi = v7079;

    // 0x141f88978: mov rdx, rsi
    rdx = v6998;

    // 0x141f8897b: sub rdx, rdi
    rdx = t141;

    // 0x141f8897e: add rdi, rcx
    rdi = t142;

    // 0x141f88981: add rdx, qword ptr [rbp - 0x68]
    rdx = t143;

    // 0x141f88989: add rdi, rdx
    rdi = v7110;

    // 0x141f88990: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3265;

    // 0x141f889a8: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3252;

    // 0x141f889c2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3554;

    // 0x141f889d5: or rax, rdx
    rax = v7207;

    // 0x141f889de: and r8d, dword ptr [rbp - 0x88]
    r8 = t144;

    // 0x141f889e8: or rax, r8
    rax = v7214;

    // 0x141f889ef: mul rcx
    rax = v7173;

    // 0x141f889f2: or rdx, rsi
    rdx = v7250;

    // 0x141f88a0b: mov rax, r9
    rax = v6835;

    // 0x141f88a0e: mov r15, r9
    r15 = v6835;

    // 0x141f88a11: shr r15, 0x1f
    r15 = t145;

    // 0x141f88a1b: mov edx, r15d
    rdx = t146;

    // 0x141f88a1e: or edx, r8d
    rdx = t147;

    // 0x141f88a21: add r8d, r15d
    r8 = t148;

    // 0x141f88a24: sub r8d, edx
    r8 = t149;

    // 0x141f88a27: mov r9d, r8d
    r9 = t149;

    // 0x141f88a2a: shl r8, 0x1f
    r8 = t150;

    // 0x141f88a2e: mov edi, eax
    rdi = t151;

    // 0x141f88a30: and edi, 0x7fffffff
    rdi = t152;

    // 0x141f88a36: or rdi, r8
    rdi = t153;

    // 0x141f88a39: mov esi, eax
    rsi = t154;

    // 0x141f88a3b: lea ecx, [rax - 1]
    rcx = t155;

    // 0x141f88a4e: mov r13, qword ptr [rbp - 0x50]
    r13 = v3278;

    // 0x141f88a52: sub r13, r8
    r13 = t156;

    // 0x141f88a5f: add r13, rax
    r13 = t157;

    // 0x141f88a62: imul r12, r13
    r12 = v7408;

    // 0x141f88a6b: and esi, eax
    rsi = t158;

    // 0x141f88a6d: mov ebx, r15d
    rbx = t159;

    // 0x141f88a70: and ebx, eax
    rbx = t160;

    // 0x141f88a72: and r9d, eax
    r9 = t161;

    // 0x141f88a75: and ecx, eax
    rcx = t162;

    // 0x141f88a81: seta al
    rax = t163;

    // 0x141f88a8e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4092;

    // 0x141f88a95: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5458;

    // 0x141f88aa0: lea ecx, [r15 + rax]
    rcx = t164;

    // 0x141f88aa4: add ecx, 0x1ffff
    rcx = t165;

    // 0x141f88aaa: and ecx, r10d
    rcx = t166;

    // 0x141f88aad: add edx, eax
    rdx = t167;

    // 0x141f88ab5: sete dl
    rdx = t168;

    // 0x141f88ab8: and al, dl
    rax = t169;

    // 0x141f88abd: seta dl
    rdx = t170;

    // 0x141f88ac0: or dl, al
    rdx = t171;

    // 0x141f88ac4: sbb dl, 0
    rdx = t172;

    // 0x141f88ad1: and rdi, rax
    rdi = t173;

    // 0x141f88ad4: add r8, r12
    r8 = t174;

    // 0x141f88ad7: sub rdi, r8
    rdi = t175;

    // 0x141f88ae4: add rdi, rax
    rdi = t176;

    // 0x141f88ae7: neg dl
    rdx = t177;

    // 0x141f88ae9: movzx eax, dl
    rax = t178;

    // 0x141f88aec: shl rax, 0x3e
    rax = t179;

    // 0x141f88af0: add rdi, rax
    rdi = t180;

    // 0x141f88af3: sub r13, r12
    r13 = t181;

    // 0x141f88af6: mov r9, qword ptr [rbp - 0x58]
    r9 = v6098;

    // 0x141f88afe: sub r13, rdi
    r13 = v7633;

    // 0x141f88b01: add rdi, r8
    rdi = v7580;

    // 0x141f88b0e: add rax, rdi
    rax = t182;

    // 0x141f88b11: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6910;

    // 0x141f88b19: add rax, r13
    rax = v7665;

    // 0x141f88b31: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2994;

    // 0x141f88b38: mov rdx, r10
    rdx = v7707;

    // 0x141f88b4b: or r11, rcx
    r11 = v7673;

    // 0x141f88b4e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2815;

    // 0x141f88b55: or rcx, r11
    rcx = v7736;

    // 0x141f88b58: imul rcx, rsi
    rcx = v7721;

    // 0x141f88b6c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3291;

    // 0x141f88b73: mov r13, qword ptr [rbp - 0x38]
    r13 = v2794;

    // 0x141f88b77: sub rax, r13
    rax = t183;

    // 0x141f88b7a: sub rax, qword ptr [rbp - 0xc8]
    rax = t184;

    // 0x141f88b8b: add rdx, rax
    rdx = t185;

    // 0x141f88b8e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2845;

    // 0x141f88b92: or rcx, r9
    rcx = v7797;

    // 0x141f88b95: mov rax, qword ptr [rbp - 0x60]
    rax = v5990;

    // 0x141f88b99: or rcx, rax
    rcx = v7799;

    // 0x141f88b9c: or rcx, r11
    rcx = v7808;

    // 0x141f88b9f: imul rcx, rdx
    rcx = v7789;

    // 0x141f88ba3: add rcx, qword ptr [rbp - 0xd0]
    rcx = t186;

    // 0x141f88bbb: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3304;

    // 0x141f88bc2: imul rsi, rcx
    rsi = t187;

    // 0x141f88bc6: sub rsi, rdx
    rsi = v7851;

    // 0x141f88bc9: or rax, qword ptr [rbp - 0x70]
    rax = v5811;

    // 0x141f88bd1: add rax, rdx
    rax = v7845;

    // 0x141f88bd4: sub r13, rax
    r13 = v7769;

    // 0x141f88bec: imul rdx, rcx
    rdx = t188;

    // 0x141f88bf0: sub rdx, rax
    rdx = v7904;

    // 0x141f88bf3: sub rdx, r13
    rdx = v7908;

    // 0x141f88bf6: sub rcx, rax
    rcx = v7849;

    // 0x141f88bf9: sub rcx, r13
    rcx = v7924;

    // 0x141f88bfc: add r13, rax
    r13 = v7874;

    // 0x141f88c04: sub rcx, rdx
    rcx = v7932;

    // 0x141f88c07: add r13, rdx
    r13 = v7948;

    // 0x141f88c12: add r13, rcx
    r13 = v7968;

    // 0x141f88c1b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3226;

    // 0x141f88c22: mov eax, r15d
    rax = t189;

    // 0x141f88c25: and eax, r11d
    rax = t190;

    // 0x141f88c28: mov edx, r15d
    rdx = t191;

    // 0x141f88c2b: and edx, 0x3837c7
    rdx = t192;

    // 0x141f88c31: add edx, edx
    rdx = t193;

    // 0x141f88c33: lea r9d, [r15 + 0x13837c7]
    r9 = t194;

    // 0x141f88c3a: and r9d, r11d
    r9 = t195;

    // 0x141f88c3d: neg edx
    rdx = t196;

    // 0x141f88c3f: lea esi, [r15 + rdx]
    rsi = t197;

    // 0x141f88c43: add esi, 0x13837c7
    rsi = t198;

    // 0x141f88c49: and esi, r11d
    rsi = t199;

    // 0x141f88c4c: mov r8, r15
    r8 = v7982;

    // 0x141f88c4f: shr r8, 0x19
    r8 = t200;

    // 0x141f88c53: mov ebx, r8d
    rbx = t201;

    // 0x141f88c56: and ebx, r11d
    rbx = t202;

    // 0x141f88c59: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4252;

    // 0x141f88c60: and ecx, 0xf04a55
    rcx = t203;

    // 0x141f88c6c: seta r14b
    r14 = t204;

    // 0x141f88c7a: mov r12, qword ptr [rbp - 0x130]
    r12 = v5009;

    // 0x141f88c81: mov r10, qword ptr [rbp - 0x128]
    r10 = v5133;

    // 0x141f88c8f: adc r8d, 0x178252a
    r8 = t205;

    // 0x141f88c96: mov edx, r8d
    rdx = t205;

    // 0x141f88c99: sub edx, ecx
    rdx = t206;

    // 0x141f88c9b: sub edx, r14d
    rdx = t207;

    // 0x141f88c9e: mov eax, edx
    rax = t207;

    // 0x141f88ca0: shl rdx, 0x19
    rdx = t208;

    // 0x141f88ca4: or rsi, rdx
    rsi = t209;

    // 0x141f88ca7: and eax, r11d
    rax = t210;

    // 0x141f88caa: and r8d, r11d
    r8 = t211;

    // 0x141f88cad: mov r11, r15
    r11 = v7982;

    // 0x141f88cb0: shr r11, 0x32
    r11 = t212;

    // 0x141f88cb4: shr r15, 0x31
    r15 = t213;

    // 0x141f88cb8: and r15d, 0x2b5
    r15 = t214;

    // 0x141f88cbf: mov rdx, rcx
    rdx = v8078;

    // 0x141f88cc2: add edx, r14d
    rdx = t215;

    // 0x141f88cc5: neg edx
    rdx = t216;

    // 0x141f88cc7: mov r9, rdx
    r9 = v8224;

    // 0x141f88cd3: sete dl
    rdx = t217;

    // 0x141f88cd6: and edx, r14d
    rdx = t218;

    // 0x141f88cdf: seta r9b
    r9 = t219;

    // 0x141f88ce3: or r9d, edx
    r9 = t220;

    // 0x141f88ce6: add r9d, r15d
    r9 = t221;

    // 0x141f88cec: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2792;

    // 0x141f88cf3: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6712;

    // 0x141f88cfe: mov rax, qword ptr [rbp - 0x78]
    rax = v6934;

    // 0x141f88d07: mov rax, qword ptr [rbp - 0x30]
    rax = v7058;

    // 0x141f88d10: mov rax, qword ptr [rbp - 0x48]
    rax = v7130;

    // 0x141f88d19: mov rax, qword ptr [rbp - 0x28]
    rax = v7266;

    // 0x141f88d25: mov rax, qword ptr [rbp - 0x20]
    rax = v7285;

    // 0x141f88d31: mov rax, qword ptr [rbp - 0x50]
    rax = v7679;

    // 0x141f88d45: mov rax, qword ptr [rbp - 0x40]
    rax = v7826;

    // 0x141f88d51: adc r11w, 0
    r11 = t222;

    // 0x141f88d5e: sub r11d, r9d
    r11 = t223;

    // 0x141f88d6b: and rax, rsi
    rax = t224;

    // 0x141f88d6e: add r11d, 0x215a
    r11 = t225;

    // 0x141f88d75: shl r11, 0x32
    r11 = t226;

    // 0x141f88d79: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3291;

    // 0x141f88d80: sub rax, rcx
    rax = t227;

    // 0x141f88d83: add rax, r11
    rax = t228;

    // 0x141f88d86: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5811;

    // 0x141f88d8e: add rax, rcx
    rax = v8470;

    // 0x141f88d9b: mov r11, qword ptr [rbp - 0x108]
    r11 = v5569;

    // 0x141f88db0: add rdx, rcx
    rdx = v8510;

    // 0x141f88db7: mov r9, qword ptr [rbp - 0x180]
    r9 = v3317;

    // 0x141f88dbe: sub r9, rax
    r9 = t229;

    // 0x141f88dc1: sub rcx, rdx
    rcx = v8506;

    // 0x141f88dce: lea rsi, [rcx + rdi]
    rsi = v8542;

    // 0x141f88dd2: mov r8, qword ptr [rbp - 0x60]
    r8 = v5990;

    // 0x141f88dde: mov r10, qword ptr [rbp - 0x68]
    r10 = v3942;

    // 0x141f88de2: sub r10, rax
    r10 = t230;

    // 0x141f88de5: add rax, r8
    rax = v8494;

    // 0x141f88de8: sub r10, r8
    r10 = v8558;

    // 0x141f88deb: sub r9, r8
    r9 = v8526;

    // 0x141f88dee: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6098;

    // 0x141f88df6: add rax, r10
    rax = v8566;

    // 0x141f88df9: sub r9, r10
    r9 = v8582;

    // 0x141f88e01: add r9, rax
    r9 = v8596;

    // 0x141f88e16: mov r8, qword ptr [rbp - 0x100]
    r8 = v6019;

    // 0x141f88e20: mov r10, qword ptr [rbp - 0x10]
    r10 = v6297;

    // 0x141f88e28: add rax, r8
    rax = v8637;

    // 0x141f88e2b: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6598;

    // 0x141f88e32: sub r9, rax
    r9 = t231;

    // 0x141f88e3f: add r8, r9
    r8 = t232;

    // 0x141f88e56: mov r15, qword ptr [rbp - 0x98]
    r15 = v6688;

    // 0x141f88e61: add r9, r8
    r9 = v8691;

    // 0x141f88e7a: sub rcx, rsi
    rcx = v8534;

    // 0x141f88e87: add r8, rcx
    r8 = v8738;

    // 0x141f88e8e: sub rcx, r8
    rcx = v8730;

    // 0x141f88e9b: add r9, rcx
    r9 = v8760;

    // 0x141f88ea2: sub rcx, r9
    rcx = v8752;

    // 0x141f88ea5: add rcx, rdi
    rcx = v8542;

    // 0x141f88eac: add rax, qword ptr [rbp - 0x80]
    rax = v3239;

    // 0x141f88eb0: add rax, rdx
    rax = v8794;

    // 0x141f88eb3: add rax, rsi
    rax = v8802;

    // 0x141f88eb6: add rax, r8
    rax = v8810;

    // 0x141f88eb9: add rax, r9
    rax = v8818;

    // 0x141f88ebc: add rax, rcx
    rax = v8826;

    // 0x141f88ed6: pop rbp
    rbp = v2057;

    // 0x1403aa67a: mov rsp, r12
    rsp = v8300;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8315;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8328;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8341;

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
    r9 = v8380;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7759;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8404;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7972;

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
    rdx = v8616;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023dfc: mov rax, rcx
    rax = v8886;

    // 0x140023dff: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023e09: mov r9, rcx
    r9 = v8886;

    // 0x140023e0c: imul r9, r8
    r9 = t233;

    // 0x140023e10: mov r10, r9
    r10 = v9002;

    // 0x140023e13: shr r10, 0x20
    r10 = t234;

    // 0x140023e17: mov rcx, r9
    rcx = v9002;

    // 0x140023e1a: shr rcx, 0x3c
    rcx = t235;

    // 0x140023e1e: shr r10, cl
    r10 = t236;

    // 0x140023e21: xor r10, r9
    r10 = t237;

    // 0x140023e24: imul r10, r8
    r10 = t238;

    // 0x140023e28: xor r10, rax
    r10 = t239;

    // 0x140023e2b: mov bl, byte ptr [rdx + 8]
    rbx = t240;

    // 0x140023e2e: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140023e41: imul rdx, r10
    rdx = t241;

    // 0x140023e4f: xor rcx, rax
    rcx = t242;

    // 0x140023e52: xor rcx, rdx
    rcx = t243;

    // 0x140023e5f: imul rax, r10
    rax = t244;

    // 0x140023e6a: sub rdx, rax
    rdx = t245;

    // 0x140023e6d: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t246;
    *(uint8_t*)0x7fff001fee4e = t247;
    *(uint8_t*)0x7fff001fee4d = t248;
    *(uint8_t*)0x7fff001fee4c = t249;
    *(uint8_t*)0x7fff001fee4b = t250;
    *(uint8_t*)0x7fff001fee4a = t251;
    *(uint8_t*)0x7fff001fee49 = t252;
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
    *(uint8_t*)0x7fff001fee77 = t253;
    *(uint8_t*)0x7fff001fee76 = t254;
    *(uint8_t*)0x7fff001fee75 = t255;
    *(uint8_t*)0x7fff001fee74 = t256;
    *(uint8_t*)0x7fff001fee73 = t257;
    *(uint8_t*)0x7fff001fee72 = t258;
    *(uint8_t*)0x7fff001fee71 = t259;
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
    *(uint8_t*)0x7fff001fee97 = t260;
    *(uint8_t*)0x7fff001fee96 = t261;
    *(uint8_t*)0x7fff001fee95 = t262;
    *(uint8_t*)0x7fff001fee94 = t263;
    *(uint8_t*)0x7fff001fee93 = t264;
    *(uint8_t*)0x7fff001fee92 = t265;
    *(uint8_t*)0x7fff001fee91 = t266;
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
    *(uint8_t*)0x7fff001feecf = t267;
    *(uint8_t*)0x7fff001feece = t268;
    *(uint8_t*)0x7fff001feecd = t269;
    *(uint8_t*)0x7fff001feecc = t270;
    *(uint8_t*)0x7fff001feecb = t271;
    *(uint8_t*)0x7fff001feeca = t272;
    *(uint8_t*)0x7fff001feec9 = t273;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t274;
    *(uint8_t*)0x7fff001fee26 = t275;
    *(uint8_t*)0x7fff001fee25 = t276;
    *(uint8_t*)0x7fff001fee24 = t277;
    *(uint8_t*)0x7fff001fee23 = t278;
    *(uint8_t*)0x7fff001fee22 = t279;
    *(uint8_t*)0x7fff001fee21 = t280;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t281;
    *(uint8_t*)0x7fff001fef2e = t282;
    *(uint8_t*)0x7fff001fef2d = t283;
    *(uint8_t*)0x7fff001fef2c = t284;
    *(uint8_t*)0x7fff001fef2b = t285;
    *(uint8_t*)0x7fff001fef2a = t286;
    *(uint8_t*)0x7fff001fef29 = t287;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t288;
    *(uint8_t*)0x7fff001fef3e = t289;
    *(uint8_t*)0x7fff001fef3d = t290;
    *(uint8_t*)0x7fff001fef3c = t291;
    *(uint8_t*)0x7fff001fef3b = t292;
    *(uint8_t*)0x7fff001fef3a = t293;
    *(uint8_t*)0x7fff001fef39 = t294;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t295;
    *(uint8_t*)0x7fff001fef46 = t296;
    *(uint8_t*)0x7fff001fef45 = t297;
    *(uint8_t*)0x7fff001fef44 = t298;
    *(uint8_t*)0x7fff001fef43 = t299;
    *(uint8_t*)0x7fff001fef42 = t300;
    *(uint8_t*)0x7fff001fef41 = t301;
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
    *(uint8_t*)0x7fff001fef67 = t302;
    *(uint8_t*)0x7fff001fef66 = t303;
    *(uint8_t*)0x7fff001fef65 = t304;
    *(uint8_t*)0x7fff001fef64 = t305;
    *(uint8_t*)0x7fff001fef63 = t306;
    *(uint8_t*)0x7fff001fef62 = t307;
    *(uint8_t*)0x7fff001fef61 = t308;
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
    *(uint8_t*)0x7fff001fef97 = t309;
    *(uint8_t*)0x7fff001fef96 = t310;
    *(uint8_t*)0x7fff001fef95 = t311;
    *(uint8_t*)0x7fff001fef94 = t312;
    *(uint8_t*)0x7fff001fef93 = t313;
    *(uint8_t*)0x7fff001fef92 = t314;
    *(uint8_t*)0x7fff001fef91 = t315;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t316;
    *(uint8_t*)0x7fff001fef9e = t317;
    *(uint8_t*)0x7fff001fef9d = t318;
    *(uint8_t*)0x7fff001fef9c = t319;
    *(uint8_t*)0x7fff001fef9b = t320;
    *(uint8_t*)0x7fff001fef9a = t321;
    *(uint8_t*)0x7fff001fef99 = t322;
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
    *(uint8_t*)0x7fff001fefb7 = t323;
    *(uint8_t*)0x7fff001fefb6 = t324;
    *(uint8_t*)0x7fff001fefb5 = t325;
    *(uint8_t*)0x7fff001fefb4 = t326;
    *(uint8_t*)0x7fff001fefb3 = t327;
    *(uint8_t*)0x7fff001fefb2 = t328;
    *(uint8_t*)0x7fff001fefb1 = t329;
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

    // 0x1404127ff: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140131ab8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140131ac9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f87c3d: push rbp
    *(uint8_t*)0x7fff001fee37 = t302;
    *(uint8_t*)0x7fff001fee36 = t303;
    *(uint8_t*)0x7fff001fee35 = t304;
    *(uint8_t*)0x7fff001fee34 = t305;
    *(uint8_t*)0x7fff001fee33 = t306;
    *(uint8_t*)0x7fff001fee32 = t307;
    *(uint8_t*)0x7fff001fee31 = t308;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f87c67: cmp r14, rax
    *(bytes<0>*)<sym> = 0x784d6ae95122a4a7;

    // 0x141f87c6d: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2815;

    // 0x141f87c80: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfa77b67ca40a0baf;

    // 0x141f87c86: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2845;

    // 0x141f87c96: cmp r14, rax
    *(bytes<0>*)<sym> = 0xfa77b67ca40a0bb0;

    // 0x141f87c9c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x141f87cac: cmp r14, rax
    *(bytes<0>*)<sym> = 0x784d6ae95122a4a8;

    // 0x141f87cd4: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x141f87cfb: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0xaf;
    *(uint8_t*)0x7fff001fecbe = 0x9;
    *(uint8_t*)0x7fff001fecbd = 0xbc;
    *(uint8_t*)0x7fff001fecbc = 0x47;
    *(uint8_t*)0x7fff001fecbb = 0x63;
    *(uint8_t*)0x7fff001fecba = 0x5b;
    *(uint8_t*)0x7fff001fecb9 = 0x59;
    *(uint64_t*)0x7fff001fecb8 = v2965;

    // 0x141f87d0f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2994;

    // 0x141f87d34: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x4a;
    *(uint8_t*)0x7fff001fecde = 0xb0;
    *(uint8_t*)0x7fff001fecdd = 0xc7;
    *(uint8_t*)0x7fff001fecdc = 0xe5;
    *(uint8_t*)0x7fff001fecdb = 0x9f;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xb1;
    *(uint64_t*)0x7fff001fecd8 = v3040;

    // 0x141f87d4e: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x65;
    *(uint8_t*)0x7fff001fecd6 = 0x22;
    *(uint8_t*)0x7fff001fecd5 = 0xc4;
    *(uint8_t*)0x7fff001fecd4 = 0x38;
    *(uint8_t*)0x7fff001fecd3 = 0x7c;
    *(uint8_t*)0x7fff001fecd2 = 0xe7;
    *(uint8_t*)0x7fff001fecd1 = 0x69;
    *(uint64_t*)0x7fff001fecd0 = v3067;

    // 0x141f87d5c: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0xff;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xff;
    *(uint64_t*)0x7fff001fecc8 = v3088;

    // 0x141f87dab: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x141f87db5: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x5e;
    *(uint8_t*)0x7fff001fed76 = 0xb7;
    *(uint8_t*)0x7fff001fed75 = 0x81;
    *(uint8_t*)0x7fff001fed74 = 0x2b;
    *(uint8_t*)0x7fff001fed73 = 0xb9;
    *(uint8_t*)0x7fff001fed72 = 0x45;
    *(uint8_t*)0x7fff001fed71 = 0xaa;
    *(uint64_t*)0x7fff001fed70 = v3187;

    // 0x141f87dc0: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t330;
    *(uint8_t*)0x7fff001fedbe = t331;
    *(uint8_t*)0x7fff001fedbd = t332;
    *(uint8_t*)0x7fff001fedbc = t333;
    *(uint8_t*)0x7fff001fedbb = t334;
    *(uint8_t*)0x7fff001fedba = t335;
    *(uint8_t*)0x7fff001fedb9 = t336;
    *(uint64_t*)0x7fff001fedb8 = v3200;

    // 0x141f87dc8: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t337;
    *(uint8_t*)0x7fff001fedee = t338;
    *(uint8_t*)0x7fff001feded = t339;
    *(uint8_t*)0x7fff001fedec = t340;
    *(uint8_t*)0x7fff001fedeb = t341;
    *(uint8_t*)0x7fff001fedea = t342;
    *(uint8_t*)0x7fff001fede9 = t343;
    *(uint64_t*)0x7fff001fede8 = v3213;

    // 0x141f87dd3: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t344;
    *(uint8_t*)0x7fff001fed8e = t345;
    *(uint8_t*)0x7fff001fed8d = t346;
    *(uint8_t*)0x7fff001fed8c = t347;
    *(uint8_t*)0x7fff001fed8b = t348;
    *(uint8_t*)0x7fff001fed8a = t349;
    *(uint8_t*)0x7fff001fed89 = t350;
    *(uint64_t*)0x7fff001fed88 = v3226;

    // 0x141f87de1: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3239;

    // 0x141f87dec: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3252;

    // 0x141f87dfa: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3265;

    // 0x141f87e08: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t351;
    *(uint8_t*)0x7fff001fede6 = t352;
    *(uint8_t*)0x7fff001fede5 = t353;
    *(uint8_t*)0x7fff001fede4 = t354;
    *(uint8_t*)0x7fff001fede3 = t355;
    *(uint8_t*)0x7fff001fede2 = t356;
    *(uint8_t*)0x7fff001fede1 = t357;
    *(uint64_t*)0x7fff001fede0 = v3278;

    // 0x141f87e13: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t358;
    *(uint8_t*)0x7fff001fed7e = t359;
    *(uint8_t*)0x7fff001fed7d = t360;
    *(uint8_t*)0x7fff001fed7c = t361;
    *(uint8_t*)0x7fff001fed7b = t362;
    *(uint8_t*)0x7fff001fed7a = t363;
    *(uint8_t*)0x7fff001fed79 = t364;
    *(uint64_t*)0x7fff001fed78 = v3291;

    // 0x141f87e21: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t365;
    *(uint8_t*)0x7fff001fecc6 = t366;
    *(uint8_t*)0x7fff001fecc5 = t367;
    *(uint8_t*)0x7fff001fecc4 = t368;
    *(uint8_t*)0x7fff001fecc3 = t369;
    *(uint8_t*)0x7fff001fecc2 = t370;
    *(uint8_t*)0x7fff001fecc1 = t371;
    *(uint64_t*)0x7fff001fecc0 = v3304;

    // 0x141f87e2f: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t372;
    *(uint8_t*)0x7fff001fecb6 = t373;
    *(uint8_t*)0x7fff001fecb5 = t374;
    *(uint8_t*)0x7fff001fecb4 = t375;
    *(uint8_t*)0x7fff001fecb3 = t376;
    *(uint8_t*)0x7fff001fecb2 = t377;
    *(uint8_t*)0x7fff001fecb1 = t378;
    *(uint64_t*)0x7fff001fecb0 = v3317;

    // 0x141f87e3a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t379;
    *(uint8_t*)0x7fff001fee06 = t380;
    *(uint8_t*)0x7fff001fee05 = t381;
    *(uint8_t*)0x7fff001fee04 = t382;
    *(uint8_t*)0x7fff001fee03 = t383;
    *(uint8_t*)0x7fff001fee02 = t384;
    *(uint8_t*)0x7fff001fee01 = t385;
    *(uint64_t*)0x7fff001fee00 = v3330;

    // 0x141f87eab: mov dword ptr [r10 + rcx], ebx
    *(uint32_t*)0x7fff001fec90 = 0x93194b90;

    // 0x141f87eaf: mov qword ptr [r9 + rcx], r13
    *(uint8_t*)0x7fff001fec97 = t358;
    *(uint8_t*)0x7fff001fec96 = t359;
    *(uint8_t*)0x7fff001fec95 = t360;
    *(uint8_t*)0x7fff001fec94 = t361;
    *(uint8_t*)0x7fff001fec93 = t362;
    *(uint8_t*)0x7fff001fec92 = t363;
    *(uint8_t*)0x7fff001fec91 = t364;
    *(uint64_t*)0x7fff001fec90 = v3291;

    // 0x141f87f32: movdqu xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x7fff001fec9f = 0xff;
    *(uint8_t*)0x7fff001fec9e = 0xff;
    *(uint8_t*)0x7fff001fec9d = 0xff;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0xff;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xff;
    *(uint8_t*)0x7fff001fec98 = 0xff;
    *(uint128_t*)0x7fff001fec90 = 0xffffffffffffffff6522c4387ce76910;

    // 0x141f87f73: mov qword ptr [rdi + rcx], r15
    *(uint8_t*)0x7fff001fec97 = t337;
    *(uint8_t*)0x7fff001fec96 = t338;
    *(uint8_t*)0x7fff001fec95 = t339;
    *(uint8_t*)0x7fff001fec94 = t340;
    *(uint8_t*)0x7fff001fec93 = t341;
    *(uint8_t*)0x7fff001fec92 = t342;
    *(uint8_t*)0x7fff001fec91 = t343;
    *(uint64_t*)0x7fff001fec90 = v3213;

    // 0x141f8800e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t386;
    *(uint8_t*)0x7fff001fed26 = t387;
    *(uint8_t*)0x7fff001fed25 = t388;
    *(uint8_t*)0x7fff001fed24 = t389;
    *(uint8_t*)0x7fff001fed23 = t390;
    *(uint8_t*)0x7fff001fed22 = t391;
    *(uint8_t*)0x7fff001fed21 = t392;
    *(uint64_t*)0x7fff001fed20 = v3914;

    // 0x141f88019: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2905;

    // 0x141f88021: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t393;
    *(uint8_t*)0x7fff001fedce = t394;
    *(uint8_t*)0x7fff001fedcd = t395;
    *(uint8_t*)0x7fff001fedcc = t396;
    *(uint8_t*)0x7fff001fedcb = t397;
    *(uint8_t*)0x7fff001fedca = t398;
    *(uint8_t*)0x7fff001fedc9 = t399;
    *(uint64_t*)0x7fff001fedc8 = v3942;

    // 0x141f88069: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3554;

    // 0x141f88095: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xa;
    *(uint8_t*)0x7fff001fecfe = 0xb5;
    *(uint8_t*)0x7fff001fecfd = 0xdc;
    *(uint8_t*)0x7fff001fecfc = 0xdc;
    *(uint8_t*)0x7fff001fecfb = 0x60;
    *(uint8_t*)0x7fff001fecfa = 0x6e;
    *(uint8_t*)0x7fff001fecf9 = 0x74;
    *(uint64_t*)0x7fff001fecf8 = v4092;

    // 0x141f880a9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0xd4;
    *(uint8_t*)0x7fff001fed1e = 0x79;
    *(uint8_t*)0x7fff001fed1d = 0xd2;
    *(uint8_t*)0x7fff001fed1c = 0x8d;
    *(uint8_t*)0x7fff001fed1b = 0x61;
    *(uint8_t*)0x7fff001fed1a = 0x84;
    *(uint8_t*)0x7fff001fed19 = 0xc4;
    *(uint64_t*)0x7fff001fed18 = v4113;

    // 0x141f880bd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x17;
    *(uint8_t*)0x7fff001fed16 = 0xe1;
    *(uint8_t*)0x7fff001fed15 = 0x5b;
    *(uint8_t*)0x7fff001fed14 = 0x9e;
    *(uint8_t*)0x7fff001fed13 = 0xf3;
    *(uint8_t*)0x7fff001fed12 = 0xc;
    *(uint8_t*)0x7fff001fed11 = 0x7e;
    *(uint64_t*)0x7fff001fed10 = v4133;

    // 0x141f880c4: add qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t400;
    *(uint8_t*)0x7fff001fee06 = t401;
    *(uint8_t*)0x7fff001fee05 = t402;
    *(uint8_t*)0x7fff001fee04 = t403;
    *(uint8_t*)0x7fff001fee03 = t404;
    *(uint8_t*)0x7fff001fee02 = t405;
    *(uint8_t*)0x7fff001fee01 = t406;
    *(uint64_t*)0x7fff001fee00 = t135;

    // 0x141f880d4: mov r9d, esi
    *(bytes<0>*)<sym> = t407;

    // 0x141f880d7: and r9d, edi
    *(bytes<0>*)<sym> = t408;

    // 0x141f880da: mov ecx, esi
    *(bytes<0>*)<sym> = t407;

    // 0x141f880dc: and ecx, 0x612b96
    *(bytes<0>*)<sym> = t409;

    // 0x141f880e2: add ecx, ecx
    *(bytes<0>*)<sym> = t410;

    // 0x141f880e4: lea r10d, [rsi - 0x1ed46a]
    *(bytes<0>*)<sym> = t411;

    // 0x141f880eb: and r10d, edi
    *(bytes<0>*)<sym> = t412;

    // 0x141f880ee: neg ecx
    *(bytes<0>*)<sym> = t413;

    // 0x141f880f0: add ecx, esi
    *(bytes<0>*)<sym> = t414;

    // 0x141f880f2: add ecx, 0xffe12b96
    *(bytes<0>*)<sym> = t415;

    // 0x141f880f8: and ecx, edi
    *(bytes<0>*)<sym> = t416;

    // 0x141f88101: mov edx, r8d
    *(bytes<0>*)<sym> = t417;

    // 0x141f88107: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t418;
    *(uint8_t*)0x7fff001fece6 = t419;
    *(uint8_t*)0x7fff001fece5 = t420;
    *(uint8_t*)0x7fff001fece4 = t421;
    *(uint8_t*)0x7fff001fece3 = t422;
    *(uint8_t*)0x7fff001fece2 = t423;
    *(uint8_t*)0x7fff001fece1 = t424;
    *(uint64_t*)0x7fff001fece0 = v4252;

    // 0x141f8810e: and edx, edi
    *(bytes<0>*)<sym> = t425;

    // 0x141f88117: and r8d, 0xfffa05c5
    *(bytes<0>*)<sym> = t426;

    // 0x141f88120: cmp ecx, r10d
    *(bytes<0>*)<sym> = t427;

    // 0x141f88126: cmp r10d, r9d
    *(bytes<0>*)<sym> = t428;

    // 0x141f88129: mov r9d, eax
    *(bytes<0>*)<sym> = t429;

    // 0x141f8812c: adc r9d, 0x7d02e2
    *(bytes<0>*)<sym> = t430;

    // 0x141f88136: sub r10d, r8d
    *(bytes<0>*)<sym> = t431;

    // 0x141f88139: sub r10d, ebx
    *(bytes<0>*)<sym> = t432;

    // 0x141f88146: and r11d, edi
    *(bytes<0>*)<sym> = t433;

    // 0x141f88149: and r9d, edi
    *(bytes<0>*)<sym> = t434;

    // 0x141f8815a: and r10d, 0x3018
    *(bytes<0>*)<sym> = t435;

    // 0x141f88164: cmp r11d, r9d
    *(bytes<0>*)<sym> = t436;

    // 0x141f8816b: add r8d, ebx
    *(bytes<0>*)<sym> = t437;

    // 0x141f8816e: neg r8d
    *(bytes<0>*)<sym> = t438;

    // 0x141f88174: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t439;

    // 0x141f8817f: and r11d, ebx
    *(bytes<0>*)<sym> = t440;

    // 0x141f88182: or r11d, r15d
    *(bytes<0>*)<sym> = t441;

    // 0x141f88185: or r11d, r10d
    *(bytes<0>*)<sym> = t442;

    // 0x141f88188: cmp r9d, edx
    *(bytes<0>*)<sym> = t443;

    // 0x141f8818f: sub edi, r11d
    *(bytes<0>*)<sym> = t444;

    // 0x141f8819f: add edi, 0x180c
    *(bytes<0>*)<sym> = t445;

    // 0x141f881ac: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t446;
    *(uint8_t*)0x7fff001fee1e = t447;
    *(uint8_t*)0x7fff001fee1d = t448;
    *(uint8_t*)0x7fff001fee1c = t449;
    *(uint8_t*)0x7fff001fee1b = t450;
    *(uint8_t*)0x7fff001fee1a = t451;
    *(uint8_t*)0x7fff001fee19 = t452;
    *(uint64_t*)0x7fff001fee18 = v4540;

    // 0x141f881b5: mov ecx, esi
    *(bytes<0>*)<sym> = t407;

    // 0x141f881b7: and ecx, edi
    *(bytes<0>*)<sym> = t453;

    // 0x141f881b9: add ecx, ecx
    *(bytes<0>*)<sym> = t454;

    // 0x141f881bb: lea ebx, [rsi + rdi]
    *(bytes<0>*)<sym> = t455;

    // 0x141f881c3: and ebx, eax
    *(bytes<0>*)<sym> = t456;

    // 0x141f881c5: neg ecx
    *(bytes<0>*)<sym> = t457;

    // 0x141f881c7: lea r15d, [rsi + rcx]
    *(bytes<0>*)<sym> = t458;

    // 0x141f881cb: add r15d, 0x42b5b6b
    *(bytes<0>*)<sym> = t459;

    // 0x141f881d2: and r15d, eax
    *(bytes<0>*)<sym> = t460;

    // 0x141f881e3: and edx, 0xdb53bf4
    *(bytes<0>*)<sym> = t461;

    // 0x141f881eb: cmp ebx, edi
    *(bytes<0>*)<sym> = t462;

    // 0x141f881f2: cmp r15d, ebx
    *(bytes<0>*)<sym> = t463;

    // 0x141f881f9: add r8d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x141f88202: lea r10d, [r8 + r9]
    *(bytes<0>*)<sym> = t465;

    // 0x141f88209: sub r10d, edx
    *(bytes<0>*)<sym> = t466;

    // 0x141f8820c: sub r10d, edi
    *(bytes<0>*)<sym> = t467;

    // 0x141f88219: and ebx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x141f8821b: and r11d, eax
    *(bytes<0>*)<sym> = t469;

    // 0x141f88225: cmp ebx, r9d
    *(bytes<0>*)<sym> = t470;

    // 0x141f8822c: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t471;

    // 0x141f8823d: or edx, edi
    *(bytes<0>*)<sym> = t472;

    // 0x141f88245: cmp r11d, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x141f88258: movzx ecx, cl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x141f8826f: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t476;
    *(uint8_t*)0x7fff001fed56 = t477;
    *(uint8_t*)0x7fff001fed55 = t478;
    *(uint8_t*)0x7fff001fed54 = t479;
    *(uint8_t*)0x7fff001fed53 = t480;
    *(uint8_t*)0x7fff001fed52 = t481;
    *(uint8_t*)0x7fff001fed51 = t482;
    *(uint64_t*)0x7fff001fed50 = v4862;

    // 0x141f882f1: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x82;
    *(uint8_t*)0x7fff001fed06 = 0xc2;
    *(uint8_t*)0x7fff001fed05 = 0x24;
    *(uint8_t*)0x7fff001fed04 = 0xb3;
    *(uint8_t*)0x7fff001fed03 = 0xd8;
    *(uint8_t*)0x7fff001fed02 = 0xfb;
    *(uint8_t*)0x7fff001fed01 = 0x7c;
    *(uint64_t*)0x7fff001fed00 = v5009;

    // 0x141f88361: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x2;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v5133;

    // 0x141f88476: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t483;
    *(uint8_t*)0x7fff001fed46 = t484;
    *(uint8_t*)0x7fff001fed45 = t485;
    *(uint8_t*)0x7fff001fed44 = t486;
    *(uint8_t*)0x7fff001fed43 = t487;
    *(uint8_t*)0x7fff001fed42 = t488;
    *(uint8_t*)0x7fff001fed41 = t489;
    *(uint64_t*)0x7fff001fed40 = v5458;

    // 0x141f884c1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6d0cb6283fb74386;

    // 0x141f884d1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5569;

    // 0x141f8859a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5811;

    // 0x141f885f9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb7f5ad276e293c50;

    // 0x141f88630: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5990;

    // 0x141f8863e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xfe;
    *(uint8_t*)0x7fff001fed36 = 0xdc;
    *(uint8_t*)0x7fff001fed35 = 0xf6;
    *(uint8_t*)0x7fff001fed34 = 0xfc;
    *(uint8_t*)0x7fff001fed33 = 0xc9;
    *(uint8_t*)0x7fff001fed32 = 0xdb;
    *(uint8_t*)0x7fff001fed31 = 0xd3;
    *(uint64_t*)0x7fff001fed30 = v6019;

    // 0x141f8867b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6098;

    // 0x141f886b5: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x4c;
    *(uint8_t*)0x7fff001feda6 = 0x4a;
    *(uint8_t*)0x7fff001feda5 = 0x1c;
    *(uint8_t*)0x7fff001feda4 = 0x28;
    *(uint8_t*)0x7fff001feda3 = 0xa2;
    *(uint8_t*)0x7fff001feda2 = 0xba;
    *(uint8_t*)0x7fff001feda1 = 0x9c;
    *(uint64_t*)0x7fff001feda0 = v2796;

    // 0x141f886c8: mov ecx, edx
    *(bytes<0>*)<sym> = t490;

    // 0x141f886f7: mov ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x141f88709: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xfc;

    // 0x141f8871d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6297;

    // 0x141f88730: cmp r8, rcx
    *(bytes<0>*)<sym> = t492;

    // 0x141f88736: mov edi, edx
    *(bytes<0>*)<sym> = t493;

    // 0x141f88738: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = t494;
    *(uint32_t*)0x7fff001feda8 = t493;

    // 0x141f88764: mov ecx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x141f88786: cmp r10, rcx
    *(bytes<0>*)<sym> = t496;

    // 0x141f887b0: mov ecx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x141f887ce: cmp r12, rcx
    *(bytes<0>*)<sym> = t498;

    // 0x141f887d4: mov r12d, edx
    *(bytes<0>*)<sym> = t499;

    // 0x141f887d7: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t500;
    *(uint32_t*)0x7fff001fedac = t499;

    // 0x141f887fd: mov ecx, edx
    *(bytes<0>*)<sym> = t501;

    // 0x141f8880c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t502;
    *(uint8_t*)0x7fff001fed4e = t503;
    *(uint8_t*)0x7fff001fed4d = t504;
    *(uint8_t*)0x7fff001fed4c = t505;
    *(uint8_t*)0x7fff001fed4b = t506;
    *(uint8_t*)0x7fff001fed4a = t507;
    *(uint8_t*)0x7fff001fed49 = t508;
    *(uint64_t*)0x7fff001fed48 = v6598;

    // 0x141f88853: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6688;

    // 0x141f8885d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x97;
    *(uint8_t*)0x7fff001fed5e = 0x2c;
    *(uint8_t*)0x7fff001fed5d = 0xcd;
    *(uint8_t*)0x7fff001fed5c = 0x15;
    *(uint8_t*)0x7fff001fed5b = 0x21;
    *(uint8_t*)0x7fff001fed5a = 0xb1;
    *(uint8_t*)0x7fff001fed59 = 0x42;
    *(uint64_t*)0x7fff001fed58 = v6712;

    // 0x141f88878: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x4e;
    *(uint8_t*)0x7fff001fed6e = 0x4d;
    *(uint8_t*)0x7fff001fed6d = 0xbc;
    *(uint8_t*)0x7fff001fed6c = 0x46;
    *(uint8_t*)0x7fff001fed6b = 0x2c;
    *(uint8_t*)0x7fff001fed6a = 0xce;
    *(uint8_t*)0x7fff001fed69 = 0x7b;
    *(uint64_t*)0x7fff001fed68 = v6735;

    // 0x141f88893: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xd7;
    *(uint8_t*)0x7fff001fed66 = 0xde;
    *(uint8_t*)0x7fff001fed65 = 0xfb;
    *(uint8_t*)0x7fff001fed64 = 0x5e;
    *(uint8_t*)0x7fff001fed63 = 0x13;
    *(uint8_t*)0x7fff001fed62 = 0x12;
    *(uint8_t*)0x7fff001fed61 = 0x6f;
    *(uint64_t*)0x7fff001fed60 = v6765;

    // 0x141f888fc: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6910;

    // 0x141f88903: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t509;
    *(uint8_t*)0x7fff001fedbe = t510;
    *(uint8_t*)0x7fff001fedbd = t511;
    *(uint8_t*)0x7fff001fedbc = t512;
    *(uint8_t*)0x7fff001fedbb = t513;
    *(uint8_t*)0x7fff001fedba = t514;
    *(uint8_t*)0x7fff001fedb9 = t515;
    *(uint64_t*)0x7fff001fedb8 = v6934;

    // 0x141f88963: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t516;
    *(uint8_t*)0x7fff001fee06 = t517;
    *(uint8_t*)0x7fff001fee05 = t518;
    *(uint8_t*)0x7fff001fee04 = t519;
    *(uint8_t*)0x7fff001fee03 = t520;
    *(uint8_t*)0x7fff001fee02 = t521;
    *(uint8_t*)0x7fff001fee01 = t522;
    *(uint64_t*)0x7fff001fee00 = v7058;

    // 0x141f8898c: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t523;
    *(uint8_t*)0x7fff001fedee = t524;
    *(uint8_t*)0x7fff001feded = t525;
    *(uint8_t*)0x7fff001fedec = t526;
    *(uint8_t*)0x7fff001fedeb = t527;
    *(uint8_t*)0x7fff001fedea = t528;
    *(uint8_t*)0x7fff001fede9 = t529;
    *(uint64_t*)0x7fff001fede8 = v7130;

    // 0x141f889de: and r8d, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t530;

    // 0x141f889fc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7266;

    // 0x141f88a07: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7285;

    // 0x141f88a1b: mov edx, r15d
    *(bytes<0>*)<sym> = t531;

    // 0x141f88a1e: or edx, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x141f88a21: add r8d, r15d
    *(bytes<0>*)<sym> = t533;

    // 0x141f88a24: sub r8d, edx
    *(bytes<0>*)<sym> = t534;

    // 0x141f88a2e: mov edi, eax
    *(bytes<0>*)<sym> = t535;

    // 0x141f88a30: and edi, 0x7fffffff
    *(bytes<0>*)<sym> = t536;

    // 0x141f88a39: mov esi, eax
    *(bytes<0>*)<sym> = t535;

    // 0x141f88a3b: lea ecx, [rax - 1]
    *(bytes<0>*)<sym> = t537;

    // 0x141f88a6b: and esi, eax
    *(bytes<0>*)<sym> = t538;

    // 0x141f88a6d: mov ebx, r15d
    *(bytes<0>*)<sym> = t531;

    // 0x141f88a70: and ebx, eax
    *(bytes<0>*)<sym> = t539;

    // 0x141f88a72: and r9d, eax
    *(bytes<0>*)<sym> = t540;

    // 0x141f88a75: and ecx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x141f88a7f: cmp esi, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x141f88a9c: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001ff117 = t543;
    *(uint8_t*)0x7fff001ff116 = t544;
    *(uint8_t*)0x7fff001ff115 = t545;
    *(uint8_t*)0x7fff001ff114 = t546;
    *(uint8_t*)0x7fff001ff113 = t547;
    *(uint8_t*)0x7fff001ff112 = t548;
    *(uint8_t*)0x7fff001ff111 = t549;
    *(uint64_t*)0x7fff001ff110 = v7480;

    // 0x141f88aa0: lea ecx, [r15 + rax]
    *(bytes<0>*)<sym> = t550;

    // 0x141f88aa4: add ecx, 0x1ffff
    *(bytes<0>*)<sym> = t551;

    // 0x141f88aaa: and ecx, r10d
    *(bytes<0>*)<sym> = t552;

    // 0x141f88aad: add edx, eax
    *(bytes<0>*)<sym> = t553;

    // 0x141f88aaf: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t554;

    // 0x141f88aba: cmp r9d, ecx
    *(bytes<0>*)<sym> = t555;

    // 0x141f88ac2: cmp ecx, ebx
    *(bytes<0>*)<sym> = t556;

    // 0x141f88ae9: movzx eax, dl
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x141f88b1c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t559;
    *(uint8_t*)0x7fff001fede6 = t560;
    *(uint8_t*)0x7fff001fede5 = t561;
    *(uint8_t*)0x7fff001fede4 = t562;
    *(uint8_t*)0x7fff001fede3 = t563;
    *(uint8_t*)0x7fff001fede2 = t564;
    *(uint8_t*)0x7fff001fede1 = t565;
    *(uint64_t*)0x7fff001fede0 = v7679;

    // 0x141f88baa: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t566;
    *(uint8_t*)0x7fff001fedf6 = t567;
    *(uint8_t*)0x7fff001fedf5 = t568;
    *(uint8_t*)0x7fff001fedf4 = t569;
    *(uint8_t*)0x7fff001fedf3 = t570;
    *(uint8_t*)0x7fff001fedf2 = t571;
    *(uint8_t*)0x7fff001fedf1 = t572;
    *(uint64_t*)0x7fff001fedf0 = v7826;

    // 0x141f88c22: mov eax, r15d
    *(bytes<0>*)<sym> = t573;

    // 0x141f88c25: and eax, r11d
    *(bytes<0>*)<sym> = t574;

    // 0x141f88c28: mov edx, r15d
    *(bytes<0>*)<sym> = t573;

    // 0x141f88c2b: and edx, 0x3837c7
    *(bytes<0>*)<sym> = t575;

    // 0x141f88c31: add edx, edx
    *(bytes<0>*)<sym> = t576;

    // 0x141f88c33: lea r9d, [r15 + 0x13837c7]
    *(bytes<0>*)<sym> = t577;

    // 0x141f88c3a: and r9d, r11d
    *(bytes<0>*)<sym> = t578;

    // 0x141f88c3d: neg edx
    *(bytes<0>*)<sym> = t579;

    // 0x141f88c3f: lea esi, [r15 + rdx]
    *(bytes<0>*)<sym> = t580;

    // 0x141f88c43: add esi, 0x13837c7
    *(bytes<0>*)<sym> = t581;

    // 0x141f88c49: and esi, r11d
    *(bytes<0>*)<sym> = t582;

    // 0x141f88c53: mov ebx, r8d
    *(bytes<0>*)<sym> = t583;

    // 0x141f88c56: and ebx, r11d
    *(bytes<0>*)<sym> = t584;

    // 0x141f88c60: and ecx, 0xf04a55
    *(bytes<0>*)<sym> = t585;

    // 0x141f88c69: cmp esi, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x141f88c88: mov qword ptr [rdx + r12], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x3d;
    *(uint64_t*)0x7fff001ff008 = v8106;

    // 0x141f88c8c: cmp r9d, eax
    *(bytes<0>*)<sym> = t587;

    // 0x141f88c8f: adc r8d, 0x178252a
    *(bytes<0>*)<sym> = t588;

    // 0x141f88c99: sub edx, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x141f88c9b: sub edx, r14d
    *(bytes<0>*)<sym> = t590;

    // 0x141f88ca7: and eax, r11d
    *(bytes<0>*)<sym> = t591;

    // 0x141f88caa: and r8d, r11d
    *(bytes<0>*)<sym> = t592;

    // 0x141f88cb8: and r15d, 0x2b5
    *(bytes<0>*)<sym> = t593;

    // 0x141f88cc2: add edx, r14d
    *(bytes<0>*)<sym> = t594;

    // 0x141f88cc5: neg edx
    *(bytes<0>*)<sym> = t595;

    // 0x141f88ccc: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t596;

    // 0x141f88cd6: and edx, r14d
    *(bytes<0>*)<sym> = t597;

    // 0x141f88cdc: cmp eax, r8d
    *(bytes<0>*)<sym> = t598;

    // 0x141f88ce3: or r9d, edx
    *(bytes<0>*)<sym> = t599;

    // 0x141f88ce6: add r9d, r15d
    *(bytes<0>*)<sym> = t600;

    // 0x141f88ce9: cmp r8d, ebx
    *(bytes<0>*)<sym> = t601;

    // 0x141f88cfa: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0x97;
    *(uint8_t*)0x7fff001fee46 = 0x2c;
    *(uint8_t*)0x7fff001fee45 = 0xcd;
    *(uint8_t*)0x7fff001fee44 = 0x15;
    *(uint8_t*)0x7fff001fee43 = 0x21;
    *(uint8_t*)0x7fff001fee42 = 0xb1;
    *(uint8_t*)0x7fff001fee41 = 0x42;
    *(uint64_t*)0x7fff001fee40 = v8302;

    // 0x141f88d02: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t602;
    *(uint8_t*)0x7fff001fee4e = t603;
    *(uint8_t*)0x7fff001fee4d = t604;
    *(uint8_t*)0x7fff001fee4c = t605;
    *(uint8_t*)0x7fff001fee4b = t606;
    *(uint8_t*)0x7fff001fee4a = t607;
    *(uint8_t*)0x7fff001fee49 = t608;
    *(uint64_t*)0x7fff001fee48 = v8315;

    // 0x141f88d0b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t609;
    *(uint8_t*)0x7fff001fee76 = t610;
    *(uint8_t*)0x7fff001fee75 = t611;
    *(uint8_t*)0x7fff001fee74 = t612;
    *(uint8_t*)0x7fff001fee73 = t613;
    *(uint8_t*)0x7fff001fee72 = t614;
    *(uint8_t*)0x7fff001fee71 = t615;
    *(uint64_t*)0x7fff001fee70 = v8328;

    // 0x141f88d14: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t616;
    *(uint8_t*)0x7fff001fee96 = t617;
    *(uint8_t*)0x7fff001fee95 = t618;
    *(uint8_t*)0x7fff001fee94 = t619;
    *(uint8_t*)0x7fff001fee93 = t620;
    *(uint8_t*)0x7fff001fee92 = t621;
    *(uint8_t*)0x7fff001fee91 = t622;
    *(uint64_t*)0x7fff001fee90 = v8341;

    // 0x141f88d1d: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8354;

    // 0x141f88d29: mov qword ptr [r12 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8367;

    // 0x141f88d35: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t623;
    *(uint8_t*)0x7fff001fef2e = t624;
    *(uint8_t*)0x7fff001fef2d = t625;
    *(uint8_t*)0x7fff001fef2c = t626;
    *(uint8_t*)0x7fff001fef2b = t627;
    *(uint8_t*)0x7fff001fef2a = t628;
    *(uint8_t*)0x7fff001fef29 = t629;
    *(uint64_t*)0x7fff001fef28 = v8380;

    // 0x141f88d3d: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7759;

    // 0x141f88d49: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t630;
    *(uint8_t*)0x7fff001fef3e = t631;
    *(uint8_t*)0x7fff001fef3d = t632;
    *(uint8_t*)0x7fff001fef3c = t633;
    *(uint8_t*)0x7fff001fef3b = t634;
    *(uint8_t*)0x7fff001fef3a = t635;
    *(uint8_t*)0x7fff001fef39 = t636;
    *(uint64_t*)0x7fff001fef38 = v8404;

    // 0x141f88d56: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7972;

    // 0x141f88d5e: sub r11d, r9d
    *(bytes<0>*)<sym> = t637;

    // 0x141f88d6e: add r11d, 0x215a
    *(bytes<0>*)<sym> = t638;

    // 0x141f88e04: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t639;
    *(uint8_t*)0x7fff001fefb6 = t640;
    *(uint8_t*)0x7fff001fefb5 = t641;
    *(uint8_t*)0x7fff001fefb4 = t642;
    *(uint8_t*)0x7fff001fefb3 = t643;
    *(uint8_t*)0x7fff001fefb2 = t644;
    *(uint8_t*)0x7fff001fefb1 = t645;
    *(uint64_t*)0x7fff001fefb0 = v8616;

    // 0x141f88e64: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = 0x9;
    *(uint8_t*)0x7fff001fefde = 0xea;
    *(uint8_t*)0x7fff001fefdd = 0x99;
    *(uint8_t*)0x7fff001fefdc = 0xe;
    *(uint8_t*)0x7fff001fefdb = 0xf7;
    *(uint8_t*)0x7fff001fefda = 0x90;
    *(uint8_t*)0x7fff001fefd9 = 0xd0;
    *(uint64_t*)0x7fff001fefd8 = v8705;

    // 0x1403aa67d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa6;
    *(uint64_t*)0x7fff001fee38 = 0x1403aa682;

    // 0x1403aa68a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa6;
    *(uint64_t*)0x7fff001feff8 = 0x1403aa68e;

    // 0x140023df6: push rsi
    *(uint8_t*)0x7fff001feff7 = t646;
    *(uint8_t*)0x7fff001feff6 = t647;
    *(uint8_t*)0x7fff001feff5 = t648;
    *(uint8_t*)0x7fff001feff4 = t649;
    *(uint8_t*)0x7fff001feff3 = t650;
    *(uint8_t*)0x7fff001feff2 = t651;
    *(uint8_t*)0x7fff001feff1 = t652;
    *(uint64_t*)0x7fff001feff0 = v8906;

    // 0x140023df7: push rbx
    *(uint8_t*)0x7fff001fefef = t653;
    *(uint8_t*)0x7fff001fefee = t654;
    *(uint8_t*)0x7fff001fefed = t655;
    *(uint8_t*)0x7fff001fefec = t656;
    *(uint8_t*)0x7fff001fefeb = t657;
    *(uint8_t*)0x7fff001fefea = t658;
    *(uint8_t*)0x7fff001fefe9 = t659;
    *(uint64_t*)0x7fff001fefe8 = v8936;

    // 0x140023e6d: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x3e;
    *(uint64_t*)0x7fff001fefb8 = 0x140023e6f;

    // 0x5ee6ba95df3213fc: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t660;
    *(uint8_t*)0x9578587662af08ce = t660;

    // 0x5ee6ba95df3213fe: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t661;
    *(uint8_t*)0x9578587662af08ce = t661;

    // 0x5ee6ba95df321400: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t662;
    *(uint8_t*)0x9578587662af08ce = t662;

    // 0x5ee6ba95df321402: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t663;
    *(uint8_t*)0x9578587662af08ce = t663;

    // 0x5ee6ba95df321404: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t664;
    *(uint8_t*)0x9578587662af08ce = t664;

    // 0x5ee6ba95df321406: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t665;
    *(uint8_t*)0x9578587662af08ce = t665;

    // 0x5ee6ba95df321408: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t666;
    *(uint8_t*)0x9578587662af08ce = t666;

    // 0x5ee6ba95df32140a: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t667;
    *(uint8_t*)0x9578587662af08ce = t667;

    // 0x5ee6ba95df32140c: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t668;
    *(uint8_t*)0x9578587662af08ce = t668;

    // 0x5ee6ba95df32140e: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t669;
    *(uint8_t*)0x9578587662af08ce = t669;

    // 0x5ee6ba95df321410: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t670;
    *(uint8_t*)0x9578587662af08ce = t670;

    // 0x5ee6ba95df321412: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t671;
    *(uint8_t*)0x9578587662af08ce = t671;

    // 0x5ee6ba95df321414: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t672;
    *(uint8_t*)0x9578587662af08ce = t672;

    // 0x5ee6ba95df321416: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t673;
    *(uint8_t*)0x9578587662af08ce = t673;

    // 0x5ee6ba95df321418: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t674;
    *(uint8_t*)0x9578587662af08ce = t674;

    // 0x5ee6ba95df32141a: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t675;
    *(uint8_t*)0x9578587662af08ce = t675;

    // 0x5ee6ba95df32141c: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t676;
    *(uint8_t*)0x9578587662af08ce = t676;

    // 0x5ee6ba95df32141e: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t677;
    *(uint8_t*)0x9578587662af08ce = t677;

    // 0x5ee6ba95df321420: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t678;
    *(uint8_t*)0x9578587662af08ce = t678;

    // 0x5ee6ba95df321422: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t679;
    *(uint8_t*)0x9578587662af08ce = t679;

    // 0x5ee6ba95df321424: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t680;
    *(uint8_t*)0x9578587662af08ce = t680;

    // 0x5ee6ba95df321426: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t681;
    *(uint8_t*)0x9578587662af08ce = t681;

    // 0x5ee6ba95df321428: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t682;
    *(uint8_t*)0x9578587662af08ce = t682;

    // 0x5ee6ba95df32142a: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t683;
    *(uint8_t*)0x9578587662af08ce = t683;

    // 0x5ee6ba95df32142c: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t684;
    *(uint8_t*)0x9578587662af08ce = t684;

    // 0x5ee6ba95df32142e: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t685;
    *(uint8_t*)0x9578587662af08ce = t685;

    // 0x5ee6ba95df321430: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t686;
    *(uint8_t*)0x9578587662af08ce = t686;

    // 0x5ee6ba95df321432: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t687;
    *(uint8_t*)0x9578587662af08ce = t687;

    // 0x5ee6ba95df321434: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t688;
    *(uint8_t*)0x9578587662af08ce = t688;

    // 0x5ee6ba95df321436: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t689;
    *(uint8_t*)0x9578587662af08ce = t689;

    // 0x5ee6ba95df321438: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t690;
    *(uint8_t*)0x9578587662af08ce = t690;

    // 0x5ee6ba95df32143a: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t691;
    *(uint8_t*)0x9578587662af08ce = t691;

    // 0x5ee6ba95df32143c: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t692;
    *(uint8_t*)0x9578587662af08ce = t692;

    // 0x5ee6ba95df32143e: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t693;
    *(uint8_t*)0x9578587662af08ce = t693;

    // 0x5ee6ba95df321440: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t694;
    *(uint8_t*)0x9578587662af08ce = t694;

    // 0x5ee6ba95df321442: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t695;
    *(uint8_t*)0x9578587662af08ce = t695;

    // 0x5ee6ba95df321444: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t696;
    *(uint8_t*)0x9578587662af08ce = t696;

    // 0x5ee6ba95df321446: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t697;
    *(uint8_t*)0x9578587662af08ce = t697;

    // 0x5ee6ba95df321448: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t698;
    *(uint8_t*)0x9578587662af08ce = t698;

    // 0x5ee6ba95df32144a: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t699;
    *(uint8_t*)0x9578587662af08ce = t699;

    // 0x5ee6ba95df32144c: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t700;
    *(uint8_t*)0x9578587662af08ce = t700;

    // 0x5ee6ba95df32144e: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t701;
    *(uint8_t*)0x9578587662af08ce = t701;

    // 0x5ee6ba95df321450: add byte ptr [rax], al
    *(uint8_t*)0x9578587662af08ce = t702;
    *(uint8_t*)0x9578587662af08ce = t702;
```
