# Devirtualized pseudocode — chain driver_1403bbf12

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403bbf12` |
| seed | `0x50873554cfa9cf52` |
| insns_emulated | `3680` |
| expected_insns | `1149` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x96385d79bd62ab3a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1103 |
| raw mem_writes | 6302 |
| stmts after lifting | 2625 |
| constant-only writes before fold | 1529 |
| constant-only writes after fold  | 1529 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 762 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x92d31dbc1529f612
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x96385d79bd62ab3c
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
   t81 = (v5454 + v5444)
   t82 = (v6758 - v6777)
   t83 = (v6787 + v6777)
   t84 = (v6799 - v6791)
   t85 = -(v6791)
   t86 = (v6855 + v6881)
   t87 = (v6893 - v6881)
   t88 = (v3330 + v4133)
   t89 = (v6993 + v6991)
   t90 = (v7015 - v7011)
   t91 = (v7031 + v7011)
   t92 = (v7070 + v6991)
   t93 = (v7093 - v7089)
   t94 = (v7089 + v6948)
   t95 = (v7380 - v7372)
   t96 = (v7382 + v7390)
   t97 = (v7606 - v7616)
   t98 = (v7740 - v7742)
   t99 = (v7744 - v6728)
  t100 = (v7760 + v7752)
  t101 = (v7795 + v6758)
  t102 = (v7820 * v7822)
  t103 = (v7742 - v7847)
  t104 = (v7855 + v2965)
  t105 = (v7875 * v7822)
  t106 = (v7877 - v7847)
  t107 = (v7881 - v7871)
  t108 = (v7822 - v7847)
  t109 = (v7897 - v7871)
  t110 = (v7871 + v7847)
  t111 = zext<?>(v7957)
  t112 = zext<?>(v7960)
  t113 = zext<?>(v7968)
  t114 = zext<?>(v7971)
  t115 = zext<?>(v7979)
  t116 = zext<?>(v7988)
  t117 = zext<?>(v7991)
  t118 = zext<?>(v7999)
  t119 = zext<?>(v8008)
  t120 = zext<?>(v8011)
  t121 = zext<?>(v8020)
  t122 = (v8028 >> 0x19)
  t123 = zext<?>(v8037)
  t124 = zext<?>(v8040)
  t125 = zext<?>(v8050)
  t126 = concat(0x0, (((~(v8067) & ~(v8071)) == 1) ? 0x1 : 0x0))
  t127 = zext<?>(v8100)
  t128 = zext<?>(v8111)
  t129 = zext<?>(v8120)
  t130 = (v8121 << 0x19)
  t131 = (v8021 | v8131)
  t132 = zext<?>(v8145)
  t133 = zext<?>(v8153)
  t134 = (v8161 >> 0x32)
  t135 = (v7955 >> 0x31)
  t136 = zext<?>(v8177)
  t137 = zext<?>(v8187)
  t138 = zext<?>(v8196)
  t139 = concat(0x0, ((v8219 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v8223)
  t141 = concat(0x0, (((~(v8240) & ~(v8244)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v8248)
  t143 = zext<?>(v8256)
  t144 = concat(extract<63:16>(v8163), (extract<15:0>(v8163) + zext<?>(v8267)))
  t145 = zext<?>(v8409)
  t146 = (v8418 & v8138)
  t147 = zext<?>(v8427)
  t148 = (v8428 << 0x32)
  t149 = (v8420 - v8443)
  t150 = (v8445 + v8436)
  t151 = (v8463 + v8443)
  t152 = (v8497 - v8467)
  t153 = -(v8467)
  t154 = (v8539 + v8565)
  t155 = (v8555 - v8565)
  t156 = (v8999 * v8997)
  t157 = (v9005 >> 0x20)
  t158 = (v9014 >> 0x3c)
  t159 = (v9007 >> (zext<64>(extract<7:0>(v9016)) & 0x3f))
  t160 = (v9023 ^ v9001)
  t161 = (v9032 * v8997)
  t162 = (v9039 ^ v8993)
  t163 = (v8995 << 0x30)
  t164 = (v9064 * v9043)
  t165 = -(v9066)
  t166 = (v9082 * v9043)
  t167 = (v9088 ^ v8993)
  t168 = (v9090 ^ v9084)
  t169 = (v9104 * v9043)
  t170 = (v9110 - v9106)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2050)
  t179 = extract<55:48>(v2050)
  t180 = extract<47:40>(v2050)
  t181 = extract<39:32>(v2050)
  t182 = extract<31:24>(v2050)
  t183 = extract<23:16>(v2050)
  t184 = extract<15:8>(v2050)
  t185 = extract<63:56>(v2054)
  t186 = extract<55:48>(v2054)
  t187 = extract<47:40>(v2054)
  t188 = extract<39:32>(v2054)
  t189 = extract<31:24>(v2054)
  t190 = extract<23:16>(v2054)
  t191 = extract<15:8>(v2054)
  t192 = extract<63:56>(v2058)
  t193 = extract<55:48>(v2058)
  t194 = extract<47:40>(v2058)
  t195 = extract<39:32>(v2058)
  t196 = extract<31:24>(v2058)
  t197 = extract<23:16>(v2058)
  t198 = extract<15:8>(v2058)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2051)
  t207 = extract<55:48>(v2051)
  t208 = extract<47:40>(v2051)
  t209 = extract<39:32>(v2051)
  t210 = extract<31:24>(v2051)
  t211 = extract<23:16>(v2051)
  t212 = extract<15:8>(v2051)
  t213 = extract<63:56>(v2053)
  t214 = extract<55:48>(v2053)
  t215 = extract<47:40>(v2053)
  t216 = extract<39:32>(v2053)
  t217 = extract<31:24>(v2053)
  t218 = extract<23:16>(v2053)
  t219 = extract<15:8>(v2053)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2057)
  t228 = extract<55:48>(v2057)
  t229 = extract<47:40>(v2057)
  t230 = extract<39:32>(v2057)
  t231 = extract<31:24>(v2057)
  t232 = extract<23:16>(v2057)
  t233 = extract<15:8>(v2057)
  t234 = extract<63:56>(v2403)
  t235 = extract<55:48>(v2403)
  t236 = extract<47:40>(v2403)
  t237 = extract<39:32>(v2403)
  t238 = extract<31:24>(v2403)
  t239 = extract<23:16>(v2403)
  t240 = extract<15:8>(v2403)
  t241 = extract<63:56>(v2059)
  t242 = extract<55:48>(v2059)
  t243 = extract<47:40>(v2059)
  t244 = extract<39:32>(v2059)
  t245 = extract<31:24>(v2059)
  t246 = extract<23:16>(v2059)
  t247 = extract<15:8>(v2059)
  t248 = extract<63:56>(v2049)
  t249 = extract<55:48>(v2049)
  t250 = extract<47:40>(v2049)
  t251 = extract<39:32>(v2049)
  t252 = extract<31:24>(v2049)
  t253 = extract<23:16>(v2049)
  t254 = extract<15:8>(v2049)
  t255 = extract<63:56>(v3200)
  t256 = extract<55:48>(v3200)
  t257 = extract<47:40>(v3200)
  t258 = extract<39:32>(v3200)
  t259 = extract<31:24>(v3200)
  t260 = extract<23:16>(v3200)
  t261 = extract<15:8>(v3200)
  t262 = extract<63:56>(v3213)
  t263 = extract<55:48>(v3213)
  t264 = extract<47:40>(v3213)
  t265 = extract<39:32>(v3213)
  t266 = extract<31:24>(v3213)
  t267 = extract<23:16>(v3213)
  t268 = extract<15:8>(v3213)
  t269 = extract<63:56>(v3226)
  t270 = extract<55:48>(v3226)
  t271 = extract<47:40>(v3226)
  t272 = extract<39:32>(v3226)
  t273 = extract<31:24>(v3226)
  t274 = extract<23:16>(v3226)
  t275 = extract<15:8>(v3226)
  t276 = extract<63:56>(v3278)
  t277 = extract<55:48>(v3278)
  t278 = extract<47:40>(v3278)
  t279 = extract<39:32>(v3278)
  t280 = extract<31:24>(v3278)
  t281 = extract<23:16>(v3278)
  t282 = extract<15:8>(v3278)
  t283 = extract<63:56>(v3291)
  t284 = extract<55:48>(v3291)
  t285 = extract<47:40>(v3291)
  t286 = extract<39:32>(v3291)
  t287 = extract<31:24>(v3291)
  t288 = extract<23:16>(v3291)
  t289 = extract<15:8>(v3291)
  t290 = extract<63:56>(v3304)
  t291 = extract<55:48>(v3304)
  t292 = extract<47:40>(v3304)
  t293 = extract<39:32>(v3304)
  t294 = extract<31:24>(v3304)
  t295 = extract<23:16>(v3304)
  t296 = extract<15:8>(v3304)
  t297 = extract<63:56>(v3317)
  t298 = extract<55:48>(v3317)
  t299 = extract<47:40>(v3317)
  t300 = extract<39:32>(v3317)
  t301 = extract<31:24>(v3317)
  t302 = extract<23:16>(v3317)
  t303 = extract<15:8>(v3317)
  t304 = extract<63:56>(v3330)
  t305 = extract<55:48>(v3330)
  t306 = extract<47:40>(v3330)
  t307 = extract<39:32>(v3330)
  t308 = extract<31:24>(v3330)
  t309 = extract<23:16>(v3330)
  t310 = extract<15:8>(v3330)
  t311 = extract<63:56>((v3330 + v4133))
  t312 = extract<55:48>((v3330 + v4133))
  t313 = extract<47:40>((v3330 + v4133))
  t314 = extract<39:32>((v3330 + v4133))
  t315 = extract<31:24>((v3330 + v4133))
  t316 = extract<23:16>((v3330 + v4133))
  t317 = extract<15:8>((v3330 + v4133))
  t318 = extract<31:0>(v4171)
  t319 = (v4173 & 0xffffff)
  t320 = (v4184 & 0x612b96)
  t321 = (v4187 + v4187)
  t322 = extract<31:0>((0xffffffffffe12b96 + v4171))
  t323 = (v4204 & 0xffffff)
  t324 = -(v4195)
  t325 = (v4215 + extract<31:0>(v4171))
  t326 = (v4224 + 0xffe12b96)
  t327 = (v4233 & 0xffffff)
  t328 = extract<31:0>(v4252)
  t329 = extract<63:56>(v4252)
  t330 = extract<55:48>(v4252)
  t331 = extract<47:40>(v4252)
  t332 = extract<39:32>(v4252)
  t333 = extract<31:24>(v4252)
  t334 = extract<23:16>(v4252)
  t335 = extract<15:8>(v4252)
  t336 = (v4259 & 0xffffff)
  t337 = (extract<31:0>(v4285) & 0xfffa05c5)
  t338 = (v4242 - v4207)
  t339 = (v4207 - v4176)
  t340 = extract<31:0>(v4262)
  t341 = ((v4325 + 0x7d02e2) + zext<?>(v4319))
  t342 = (v4328 - v4292)
  t343 = (v4339 - extract<31:0>(v4315))
  t344 = (v4348 & 0xffffff)
  t345 = (v4328 & 0xffffff)
  t346 = (extract<31:0>(v4400) & 0x3018)
  t347 = (v4373 - v4381)
  t348 = (v4292 + extract<31:0>(v4315))
  t349 = -(v4432)
  t350 = (v4441 & 0xffffff)
  t351 = (extract<31:0>(v4464) & extract<31:0>(v4315))
  t352 = (v4466 | extract<31:0>(v4430))
  t353 = (v4474 | v4407)
  t354 = (v4381 - v4275)
  t355 = (extract<31:0>(v4498) - v4482)
  t356 = (v4506 + 0x180c)
  t357 = extract<63:56>(v4540)
  t358 = extract<55:48>(v4540)
  t359 = extract<47:40>(v4540)
  t360 = extract<39:32>(v4540)
  t361 = extract<31:24>(v4540)
  t362 = extract<23:16>(v4540)
  t363 = extract<15:8>(v4540)
  t364 = (v4560 & 0x42b5b6b)
  t365 = (v4563 + v4563)
  t366 = extract<31:0>((v4171 + v4558))
  t367 = (v4580 & 0x7fffffff)
  t368 = -(v4571)
  t369 = extract<31:0>((v4171 + v4594))
  t370 = (v4602 + 0x42b5b6b)
  t371 = (v4605 & 0x7fffffff)
  t372 = (extract<31:0>(v4633) & 0xdb53bf4)
  t373 = (v4585 - 0x42b5b6b)
  t374 = (v4614 - v4585)
  t375 = (extract<31:0>(v4624) + extract<31:0>(v4663))
  t376 = extract<31:0>((v4683 + v4691))
  t377 = (v4693 - v4640)
  t378 = (v4698 - extract<31:0>(v4680))
  t379 = (v4693 & 0x7fffffff)
  t380 = (v4707 & 0x7fffffff)
  t381 = (v4732 - 0x46da9dfa)
  t382 = (v4682 & 0x7fffffff)
  t383 = (v4640 | extract<31:0>(v4680))
  t384 = (v4740 - v4732)
  t385 = ((((((v4657 == 1) ? 0x1 : 0x0) & ((v4772 == 1) ? 0x1 : 0x0)) | ((v4759 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4750)) - (((((~(v4809) & ~(v4813)) == 1) ? 0x1 : 0x0) | ((((~(v4674) & ~(v4678)) == 1) ? 0x1 : 0x0) & ((v4796 == 1) ? 0x1 : 0x0))) + zext<?>(v4832)))
  t386 = zext<?>(v4842)
  t387 = extract<63:56>(v4862)
  t388 = extract<55:48>(v4862)
  t389 = extract<47:40>(v4862)
  t390 = extract<39:32>(v4862)
  t391 = extract<31:24>(v4862)
  t392 = extract<23:16>(v4862)
  t393 = extract<15:8>(v4862)
  t394 = extract<63:56>(v5458)
  t395 = extract<55:48>(v5458)
  t396 = extract<47:40>(v5458)
  t397 = extract<39:32>(v5458)
  t398 = extract<31:24>(v5458)
  t399 = extract<23:16>(v5458)
  t400 = extract<15:8>(v5458)
  t401 = extract<63:56>(v6927)
  t402 = extract<55:48>(v6927)
  t403 = extract<47:40>(v6927)
  t404 = extract<39:32>(v6927)
  t405 = extract<31:24>(v6927)
  t406 = extract<23:16>(v6927)
  t407 = extract<15:8>(v6927)
  t408 = extract<63:56>(v7051)
  t409 = extract<55:48>(v7051)
  t410 = extract<47:40>(v7051)
  t411 = extract<39:32>(v7051)
  t412 = extract<31:24>(v7051)
  t413 = extract<23:16>(v7051)
  t414 = extract<15:8>(v7051)
  t415 = extract<63:56>(v7123)
  t416 = extract<55:48>(v7123)
  t417 = extract<47:40>(v7123)
  t418 = extract<39:32>(v7123)
  t419 = extract<31:24>(v7123)
  t420 = extract<23:16>(v7123)
  t421 = extract<15:8>(v7123)
  t422 = extract<63:56>(v7459)
  t423 = extract<55:48>(v7459)
  t424 = extract<47:40>(v7459)
  t425 = extract<39:32>(v7459)
  t426 = extract<31:24>(v7459)
  t427 = extract<23:16>(v7459)
  t428 = extract<15:8>(v7459)
  t429 = extract<63:56>(v7799)
  t430 = extract<55:48>(v7799)
  t431 = extract<47:40>(v7799)
  t432 = extract<39:32>(v7799)
  t433 = extract<31:24>(v7799)
  t434 = extract<23:16>(v7799)
  t435 = extract<15:8>(v7799)
  t436 = extract<31:0>(v7955)
  t437 = (v7957 & 0x1ffffff)
  t438 = (v7968 & 0x3837c7)
  t439 = (v7971 + v7971)
  t440 = extract<31:0>((0x13837c7 + v7955))
  t441 = (v7988 & 0x1ffffff)
  t442 = -(v7979)
  t443 = extract<31:0>((v7955 + v8000))
  t444 = (v8008 + 0x13837c7)
  t445 = (v8011 & 0x1ffffff)
  t446 = extract<31:0>(v8030)
  t447 = (v8037 & 0x1ffffff)
  t448 = (extract<31:0>(v8048) & 0xf04a55)
  t449 = (v8020 - v7991)
  t450 = (v7991 - v7960)
  t451 = ((extract<31:0>(v8030) + 0x178252a) + zext<?>(v8094))
  t452 = (v8100 - v8050)
  t453 = (v8111 - extract<31:0>(v8073))
  t454 = (v8120 & 0x1ffffff)
  t455 = (v8100 & 0x1ffffff)
  t456 = (extract<31:0>(v8170) & 0x2b5)
  t457 = (v8050 + extract<31:0>(v8073))
  t458 = -(v8187)
  t459 = (v8196 & 0x1ffffff)
  t460 = (extract<31:0>(v8221) & extract<31:0>(v8073))
  t461 = (v8145 - v8153)
  t462 = (extract<31:0>(v8246) | v8223)
  t463 = (v8248 + v8177)
  t464 = (v8153 - v8040)
  t465 = extract<63:56>(v8288)
  t466 = extract<55:48>(v8288)
  t467 = extract<47:40>(v8288)
  t468 = extract<39:32>(v8288)
  t469 = extract<31:24>(v8288)
  t470 = extract<23:16>(v8288)
  t471 = extract<15:8>(v8288)
  t472 = extract<63:56>(v8301)
  t473 = extract<55:48>(v8301)
  t474 = extract<47:40>(v8301)
  t475 = extract<39:32>(v8301)
  t476 = extract<31:24>(v8301)
  t477 = extract<23:16>(v8301)
  t478 = extract<15:8>(v8301)
  t479 = extract<63:56>(v8314)
  t480 = extract<55:48>(v8314)
  t481 = extract<47:40>(v8314)
  t482 = extract<39:32>(v8314)
  t483 = extract<31:24>(v8314)
  t484 = extract<23:16>(v8314)
  t485 = extract<15:8>(v8314)
  t486 = extract<63:56>(v8377)
  t487 = extract<55:48>(v8377)
  t488 = extract<47:40>(v8377)
  t489 = extract<39:32>(v8377)
  t490 = extract<31:24>(v8377)
  t491 = extract<23:16>(v8377)
  t492 = extract<15:8>(v8377)
  t493 = extract<63:56>(v7945)
  t494 = extract<55:48>(v7945)
  t495 = extract<47:40>(v7945)
  t496 = extract<39:32>(v7945)
  t497 = extract<31:24>(v7945)
  t498 = extract<23:16>(v7945)
  t499 = extract<15:8>(v7945)
  t500 = (extract<31:0>(v8390) - v8256)
  t501 = (v8409 + 0x215a)
  t502 = extract<63:56>(v8589)
  t503 = extract<55:48>(v8589)
  t504 = extract<47:40>(v8589)
  t505 = extract<39:32>(v8589)
  t506 = extract<31:24>(v8589)
  t507 = extract<23:16>(v8589)
  t508 = extract<15:8>(v8589)
  t509 = extract<63:56>(v8871)
  t510 = extract<55:48>(v8871)
  t511 = extract<47:40>(v8871)
  t512 = extract<39:32>(v8871)
  t513 = extract<31:24>(v8871)
  t514 = extract<23:16>(v8871)
  t515 = extract<15:8>(v8871)
  t516 = extract<63:56>(v8879)
  t517 = extract<55:48>(v8879)
  t518 = extract<47:40>(v8879)
  t519 = extract<39:32>(v8879)
  t520 = extract<31:24>(v8879)
  t521 = extract<23:16>(v8879)
  t522 = extract<15:8>(v8879)
  t523 = extract<63:56>(v8911)
  t524 = extract<55:48>(v8911)
  t525 = extract<47:40>(v8911)
  t526 = extract<39:32>(v8911)
  t527 = extract<31:24>(v8911)
  t528 = extract<23:16>(v8911)
  t529 = extract<15:8>(v8911)
  t530 = extract<63:56>(v8909)
  t531 = extract<55:48>(v8909)
  t532 = extract<47:40>(v8909)
  t533 = extract<39:32>(v8909)
  t534 = extract<31:24>(v8909)
  t535 = extract<23:16>(v8909)
  t536 = extract<15:8>(v8909)
  t537 = extract<7:0>(v9057)
  t538 = (0x2 * extract<7:0>(v9057))
  t539 = (0x3 * extract<7:0>(v9057))
  t540 = (0x4 * extract<7:0>(v9057))
  t541 = (0x5 * extract<7:0>(v9057))
  t542 = (0x6 * extract<7:0>(v9057))
  t543 = (0x7 * extract<7:0>(v9057))
  t544 = (0x8 * extract<7:0>(v9057))
  t545 = (0x9 * extract<7:0>(v9057))
  t546 = (0xa * extract<7:0>(v9057))
  t547 = (0xb * extract<7:0>(v9057))
  t548 = (0xc * extract<7:0>(v9057))
  t549 = (0xd * extract<7:0>(v9057))
  t550 = (0xe * extract<7:0>(v9057))
  t551 = (0xf * extract<7:0>(v9057))
  t552 = (0x10 * extract<7:0>(v9057))
  t553 = (0x11 * extract<7:0>(v9057))
  t554 = (0x12 * extract<7:0>(v9057))
  t555 = (0x13 * extract<7:0>(v9057))
  t556 = (0x14 * extract<7:0>(v9057))
  t557 = (0x15 * extract<7:0>(v9057))
  t558 = (0x16 * extract<7:0>(v9057))
  t559 = (0x17 * extract<7:0>(v9057))
  t560 = (0x18 * extract<7:0>(v9057))
  t561 = (0x19 * extract<7:0>(v9057))
  t562 = (0x1a * extract<7:0>(v9057))
  t563 = (0x1b * extract<7:0>(v9057))
  t564 = (0x1c * extract<7:0>(v9057))
  t565 = (0x1d * extract<7:0>(v9057))
  t566 = (0x1e * extract<7:0>(v9057))
  t567 = (0x1f * extract<7:0>(v9057))
  t568 = (0x20 * extract<7:0>(v9057))
  t569 = (0x21 * extract<7:0>(v9057))
  t570 = (0x22 * extract<7:0>(v9057))
  t571 = (0x23 * extract<7:0>(v9057))
  t572 = (0x24 * extract<7:0>(v9057))
  t573 = (0x25 * extract<7:0>(v9057))
  t574 = (0x26 * extract<7:0>(v9057))
  t575 = (0x27 * extract<7:0>(v9057))
  t576 = (0x28 * extract<7:0>(v9057))
  t577 = (0x29 * extract<7:0>(v9057))
  t578 = (0x2a * extract<7:0>(v9057))
  t579 = (0x2b * extract<7:0>(v9057))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141086745: mov rax, qword ptr [r12]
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

    // 0x141f87d23: imul r8, rsi
    r8 = v3026;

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

    // 0x141f87e44: imul r9, rsi
    r9 = v3160;

    // 0x141f87e6e: mov r10, r12
    r10 = v2935;

    // 0x141f87e95: add r10, r11
    r10 = v3448;

    // 0x141f87e98: imul r10, rsi
    r10 = v3460;

    // 0x141f87ec0: mov r9, r12
    r9 = v2935;

    // 0x141f87ee3: mov r13, rax
    r13 = v3007;

    // 0x141f87eea: add r9, r10
    r9 = v3546;

    // 0x141f87eed: imul r9, rsi
    r9 = v3560;

    // 0x141f87f04: mov r9, r12
    r9 = v2935;

    // 0x141f87f2b: add r9, r10
    r9 = v3630;

    // 0x141f87f2e: imul r9, rsi
    r9 = v3642;

    // 0x141f87f45: mov r9, r12
    r9 = v2935;

    // 0x141f87f6c: add rdi, r10
    rdi = v3712;

    // 0x141f87f6f: imul rdi, rsi
    rdi = v3724;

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

    // 0x141f88006: imul rdx, rsi
    rdx = v3816;

    // 0x141f88015: imul rdi, rsi
    rdi = v3902;

    // 0x141f88052: mov rdi, r12
    rdi = v2935;

    // 0x141f88070: add rcx, r8
    rcx = v4034;

    // 0x141f88073: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3982;

    // 0x141f8808e: imul rdi, rsi
    rdi = v4064;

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

    // 0x141f882cb: imul rcx, rdi
    rcx = v4908;

    // 0x141f882e6: mov r13, qword ptr [rbp - 0x20]
    r13 = v2905;

    // 0x141f882ea: imul rax, r13
    rax = v4979;

    // 0x141f88322: imul rdx, rdi
    rdx = v5056;

    // 0x141f8835a: imul rdi, r13
    rdi = v5095;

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

    // 0x141f8846f: imul r8, r13
    r8 = v5446;

    // 0x141f88473: add r8, rsi
    r8 = t81;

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

    // 0x141f8854d: mov r8, r12
    r8 = v5224;

    // 0x141f8855a: xor r8, r11
    r8 = v5734;

    // 0x141f88561: mov rdx, r8
    rdx = v5743;

    // 0x141f88568: mov rbx, r8
    rbx = v5743;

    // 0x141f88593: mov r15, qword ptr [rbp - 0x10]
    r15 = v2875;

    // 0x141f885a8: sub r8, rdi
    r8 = v5829;

    // 0x141f885ab: imul r8, rdx
    r8 = v5831;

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
    r8 = v5839;

    // 0x141f88648: mov rax, rsi
    rax = v6019;

    // 0x141f8865f: add r11, r8
    r11 = v6037;

    // 0x141f88665: mov rdi, r13
    rdi = v5003;

    // 0x141f8867f: imul r13, rax
    r13 = v6090;

    // 0x141f8869d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3942;

    // 0x141f886a1: mov r9, rbx
    r9 = v6135;

    // 0x141f886a4: xor r9, rsi
    r9 = v6133;

    // 0x141f886ab: mov rdx, r9
    rdx = v6146;

    // 0x141f886c0: mov r8, r9
    r8 = v6146;

    // 0x141f886de: mov r10, rbx
    r10 = v6135;

    // 0x141f886e1: xor r10, r9
    r10 = v6218;

    // 0x141f886e8: mov rdx, r10
    rdx = v6229;

    // 0x141f886ef: mov rsi, r10
    rsi = v6229;

    // 0x141f8870c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3554;

    // 0x141f8871a: mov r12, rcx
    r12 = v6295;

    // 0x141f88748: mov r9, rbx
    r9 = v6135;

    // 0x141f8874b: mov r14, rbx
    r14 = v6135;

    // 0x141f8874e: xor r9, r8
    r9 = v6349;

    // 0x141f88755: mov rdx, r9
    rdx = v6362;

    // 0x141f8875c: mov r10, r9
    r10 = v6362;

    // 0x141f88797: mov r10, r14
    r10 = v6353;

    // 0x141f8879a: xor r10, rdi
    r10 = v6441;

    // 0x141f887a1: mov rdx, r10
    rdx = v6452;

    // 0x141f887a8: mov r12, r10
    r12 = v6452;

    // 0x141f887e7: xor r14, rdi
    r14 = v6538;

    // 0x141f887ee: mov rdx, r14
    rdx = v6547;

    // 0x141f887f5: mov r9, r14
    r9 = v6547;

    // 0x141f88813: mov rax, r9
    rax = v6591;

    // 0x141f8881c: sub rax, r15
    rax = v6619;

    // 0x141f88836: add r11, r15
    r11 = v6653;

    // 0x141f88850: mov rdi, rdx
    rdi = v6681;

    // 0x141f8885a: add rax, rcx
    rax = v6671;

    // 0x141f8886e: mov r14, qword ptr [rbp - 0x90]
    r14 = v2796;

    // 0x141f88889: mov r10, qword ptr [rbp - 0x38]
    r10 = v2794;

    // 0x141f8889a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4540;

    // 0x141f8889e: sub rax, rcx
    rax = t82;

    // 0x141f888a1: imul rax, qword ptr [rbp - 0x70]
    rax = v6779;

    // 0x141f888a6: add rax, rcx
    rax = t83;

    // 0x141f888a9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3200;

    // 0x141f888ad: sub rsi, rax
    rsi = t84;

    // 0x141f888b3: mov r13, r14
    r13 = v6726;

    // 0x141f888bc: mov r9, qword ptr [rbp - 0x110]
    r9 = v3914;

    // 0x141f888c3: mov rdx, r9
    rdx = v6828;

    // 0x141f888c9: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5990;

    // 0x141f888cd: mov rcx, rbx
    rcx = v6839;

    // 0x141f888d4: sub rdx, rax
    rdx = t85;

    // 0x141f888d7: add rax, rcx
    rax = v6791;

    // 0x141f888da: sub rdx, rcx
    rdx = v6847;

    // 0x141f888dd: sub rsi, rcx
    rsi = v6801;

    // 0x141f888e0: mov r14, qword ptr [rbp - 0x58]
    r14 = v6098;

    // 0x141f888e4: imul rdx, r14
    rdx = v6863;

    // 0x141f888e8: add rax, rdx
    rax = t86;

    // 0x141f888eb: mov rcx, rsi
    rcx = v6871;

    // 0x141f888ee: sub rcx, rdx
    rcx = t87;

    // 0x141f888f1: or rdi, qword ptr [rbp - 0x10]
    rdi = v6295;

    // 0x141f888f9: mov r15, rdi
    r15 = v6903;

    // 0x141f88900: add rcx, rax
    rcx = v6885;

    // 0x141f88923: mov r12, qword ptr [rbp - 0x40]
    r12 = v2845;

    // 0x141f88927: or r12, r11
    r12 = v6960;

    // 0x141f8892a: or r12, rbx
    r12 = v6839;

    // 0x141f8892d: mov rbx, r12
    rbx = v6976;

    // 0x141f88930: mov rdx, qword ptr [rbp - 0x30]
    rdx = t88;

    // 0x141f88938: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4133;

    // 0x141f8893f: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4862;

    // 0x141f88946: add rdi, rsi
    rdi = t89;

    // 0x141f88949: sub rdi, rbx
    rdi = v6995;

    // 0x141f8894c: imul rdi, r14
    rdi = v7003;

    // 0x141f88950: sub rdx, rbx
    rdx = v6985;

    // 0x141f88953: sub rdx, rdi
    rdx = t90;

    // 0x141f88956: add rbx, rcx
    rbx = v6948;

    // 0x141f88959: add rbx, rdi
    rbx = t91;

    // 0x141f88960: add rbx, rdx
    rbx = v7039;

    // 0x141f88967: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3213;

    // 0x141f8896b: add rdx, rsi
    rdx = t92;

    // 0x141f8896e: mov rdi, r12
    rdi = v6976;

    // 0x141f88971: or rdi, r14
    rdi = v6879;

    // 0x141f88974: imul rdi, rdx
    rdi = v7072;

    // 0x141f88978: mov rdx, rsi
    rdx = v6991;

    // 0x141f8897b: sub rdx, rdi
    rdx = t93;

    // 0x141f8897e: add rdi, rcx
    rdi = t94;

    // 0x141f88981: add rdx, qword ptr [rbp - 0x68]
    rdx = v7095;

    // 0x141f88989: add rdi, rdx
    rdi = v7103;

    // 0x141f88990: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3265;

    // 0x141f889a8: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3252;

    // 0x141f889c2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3554;

    // 0x141f889d5: or rax, rdx
    rax = v7184;

    // 0x141f889e8: or rax, r8
    rax = v7228;

    // 0x141f889f2: or rdx, rsi
    rdx = v7242;

    // 0x141f889f5: add rax, qword ptr [rbp - 0x160]
    rax = v3067;

    // 0x141f88a0b: mov rax, r9
    rax = v6828;

    // 0x141f88a0e: mov r15, r9
    r15 = v6828;

    // 0x141f88a36: or rdi, r8
    rdi = v7336;

    // 0x141f88a4e: mov r13, qword ptr [rbp - 0x50]
    r13 = v3278;

    // 0x141f88a52: sub r13, r8
    r13 = t95;

    // 0x141f88a5f: add r13, rax
    r13 = t96;

    // 0x141f88a8e: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4092;

    // 0x141f88a95: mov r14, qword ptr [rbp - 0xf0]
    r14 = v5458;

    // 0x141f88ad4: add r8, r12
    r8 = v7372;

    // 0x141f88af0: add rdi, rax
    rdi = v7573;

    // 0x141f88af3: sub r13, r12
    r13 = v7392;

    // 0x141f88af6: mov r9, qword ptr [rbp - 0x58]
    r9 = v6098;

    // 0x141f88afa: imul rdi, r9
    rdi = v7598;

    // 0x141f88afe: sub r13, rdi
    r13 = t97;

    // 0x141f88b11: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6903;

    // 0x141f88b19: add rax, r13
    rax = v7648;

    // 0x141f88b31: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2994;

    // 0x141f88b38: mov rdx, r10
    rdx = v7680;

    // 0x141f88b4b: or r11, rcx
    r11 = v7646;

    // 0x141f88b4e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2815;

    // 0x141f88b55: or rcx, r11
    rcx = v7702;

    // 0x141f88b69: add rdi, rcx
    rdi = v7724;

    // 0x141f88b6c: mov rax, qword ptr [rbp - 0xb8]
    rax = v3291;

    // 0x141f88b73: mov r13, qword ptr [rbp - 0x38]
    r13 = v2794;

    // 0x141f88b77: sub rax, r13
    rax = t98;

    // 0x141f88b7a: sub rax, qword ptr [rbp - 0xc8]
    rax = t99;

    // 0x141f88b8b: add rdx, rax
    rdx = t100;

    // 0x141f88b8e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2845;

    // 0x141f88b92: or rcx, r9
    rcx = v7614;

    // 0x141f88b95: mov rax, qword ptr [rbp - 0x60]
    rax = v5990;

    // 0x141f88b99: or rcx, rax
    rcx = v7772;

    // 0x141f88b9c: or rcx, r11
    rcx = v7781;

    // 0x141f88b9f: imul rcx, rdx
    rcx = v7762;

    // 0x141f88ba3: add rcx, qword ptr [rbp - 0xd0]
    rcx = t101;

    // 0x141f88bbb: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3304;

    // 0x141f88bc2: imul rsi, rcx
    rsi = t102;

    // 0x141f88bc6: sub rsi, rdx
    rsi = v7824;

    // 0x141f88bc9: or rax, qword ptr [rbp - 0x70]
    rax = v5811;

    // 0x141f88bcd: imul rax, rsi
    rax = v7828;

    // 0x141f88bd1: add rax, rdx
    rax = v7843;

    // 0x141f88bd4: sub r13, rax
    r13 = t103;

    // 0x141f88bd7: add r13, qword ptr [rbp - 0x178]
    r13 = t104;

    // 0x141f88bde: imul r13, r9
    r13 = v7863;

    // 0x141f88bec: imul rdx, rcx
    rdx = t105;

    // 0x141f88bf0: sub rdx, rax
    rdx = t106;

    // 0x141f88bf3: sub rdx, r13
    rdx = t107;

    // 0x141f88bf6: sub rcx, rax
    rcx = t108;

    // 0x141f88bf9: sub rcx, r13
    rcx = t109;

    // 0x141f88bfc: add r13, rax
    r13 = t110;

    // 0x141f88c04: sub rcx, rdx
    rcx = v7905;

    // 0x141f88c07: add r13, rdx
    r13 = v7913;

    // 0x141f88c12: add r13, rcx
    r13 = v7933;

    // 0x141f88c1b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3226;

    // 0x141f88c22: mov eax, r15d
    rax = t111;

    // 0x141f88c25: and eax, r11d
    rax = t112;

    // 0x141f88c28: mov edx, r15d
    rdx = t113;

    // 0x141f88c2b: and edx, 0x3837c7
    rdx = t114;

    // 0x141f88c31: add edx, edx
    rdx = t115;

    // 0x141f88c33: lea r9d, [r15 + 0x13837c7]
    r9 = t116;

    // 0x141f88c3a: and r9d, r11d
    r9 = t117;

    // 0x141f88c3d: neg edx
    rdx = t118;

    // 0x141f88c3f: lea esi, [r15 + rdx]
    rsi = t119;

    // 0x141f88c43: add esi, 0x13837c7
    rsi = t120;

    // 0x141f88c49: and esi, r11d
    rsi = t121;

    // 0x141f88c4c: mov r8, r15
    r8 = v7955;

    // 0x141f88c4f: shr r8, 0x19
    r8 = t122;

    // 0x141f88c53: mov ebx, r8d
    rbx = t123;

    // 0x141f88c56: and ebx, r11d
    rbx = t124;

    // 0x141f88c59: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4252;

    // 0x141f88c60: and ecx, 0xf04a55
    rcx = t125;

    // 0x141f88c6c: seta r14b
    r14 = t126;

    // 0x141f88c7a: mov r12, qword ptr [rbp - 0x130]
    r12 = v5009;

    // 0x141f88c81: mov r10, qword ptr [rbp - 0x128]
    r10 = v5133;

    // 0x141f88c8f: adc r8d, 0x178252a
    r8 = t127;

    // 0x141f88c96: mov edx, r8d
    rdx = t127;

    // 0x141f88c99: sub edx, ecx
    rdx = t128;

    // 0x141f88c9b: sub edx, r14d
    rdx = t129;

    // 0x141f88c9e: mov eax, edx
    rax = t129;

    // 0x141f88ca0: shl rdx, 0x19
    rdx = t130;

    // 0x141f88ca4: or rsi, rdx
    rsi = t131;

    // 0x141f88ca7: and eax, r11d
    rax = t132;

    // 0x141f88caa: and r8d, r11d
    r8 = t133;

    // 0x141f88cad: mov r11, r15
    r11 = v7955;

    // 0x141f88cb0: shr r11, 0x32
    r11 = t134;

    // 0x141f88cb4: shr r15, 0x31
    r15 = t135;

    // 0x141f88cb8: and r15d, 0x2b5
    r15 = t136;

    // 0x141f88cbf: mov rdx, rcx
    rdx = v8051;

    // 0x141f88cc2: add edx, r14d
    rdx = t137;

    // 0x141f88cc5: neg edx
    rdx = t138;

    // 0x141f88cc7: mov r9, rdx
    r9 = v8197;

    // 0x141f88cd3: sete dl
    rdx = t139;

    // 0x141f88cd6: and edx, r14d
    rdx = t140;

    // 0x141f88cdf: seta r9b
    r9 = t141;

    // 0x141f88ce3: or r9d, edx
    r9 = t142;

    // 0x141f88ce6: add r9d, r15d
    r9 = t143;

    // 0x141f88cec: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2792;

    // 0x141f88cf3: mov r14, qword ptr [rbp - 0xd8]
    r14 = v6705;

    // 0x141f88cfe: mov rax, qword ptr [rbp - 0x78]
    rax = v6927;

    // 0x141f88d07: mov rax, qword ptr [rbp - 0x30]
    rax = v7051;

    // 0x141f88d10: mov rax, qword ptr [rbp - 0x48]
    rax = v7123;

    // 0x141f88d19: mov rax, qword ptr [rbp - 0x28]
    rax = v7258;

    // 0x141f88d25: mov rax, qword ptr [rbp - 0x20]
    rax = v7277;

    // 0x141f88d31: mov rax, qword ptr [rbp - 0x50]
    rax = v7652;

    // 0x141f88d45: mov rax, qword ptr [rbp - 0x40]
    rax = v7799;

    // 0x141f88d51: adc r11w, 0
    r11 = t144;

    // 0x141f88d5e: sub r11d, r9d
    r11 = t145;

    // 0x141f88d6b: and rax, rsi
    rax = t146;

    // 0x141f88d6e: add r11d, 0x215a
    r11 = t147;

    // 0x141f88d75: shl r11, 0x32
    r11 = t148;

    // 0x141f88d79: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3291;

    // 0x141f88d80: sub rax, rcx
    rax = t149;

    // 0x141f88d83: add rax, r11
    rax = t150;

    // 0x141f88d86: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5811;

    // 0x141f88d8a: imul rax, rsi
    rax = v8453;

    // 0x141f88d8e: add rax, rcx
    rax = t151;

    // 0x141f88d9b: mov r11, qword ptr [rbp - 0x108]
    r11 = v5569;

    // 0x141f88db0: add rdx, rcx
    rdx = v8483;

    // 0x141f88db3: imul rdx, rsi
    rdx = v8485;

    // 0x141f88db7: mov r9, qword ptr [rbp - 0x180]
    r9 = v3317;

    // 0x141f88dbe: sub r9, rax
    r9 = t152;

    // 0x141f88dd2: mov r8, qword ptr [rbp - 0x60]
    r8 = v5990;

    // 0x141f88dde: mov r10, qword ptr [rbp - 0x68]
    r10 = v3942;

    // 0x141f88de2: sub r10, rax
    r10 = t153;

    // 0x141f88de5: add rax, r8
    rax = v8467;

    // 0x141f88de8: sub r10, r8
    r10 = v8531;

    // 0x141f88deb: sub r9, r8
    r9 = v8499;

    // 0x141f88dee: mov rbx, qword ptr [rbp - 0x58]
    rbx = v6098;

    // 0x141f88df2: imul r10, rbx
    r10 = v8547;

    // 0x141f88df6: add rax, r10
    rax = t154;

    // 0x141f88df9: sub r9, r10
    r9 = t155;

    // 0x141f88e01: add r9, rax
    r9 = v8569;

    // 0x141f88e16: mov r8, qword ptr [rbp - 0x100]
    r8 = v6019;

    // 0x141f88e20: mov r10, qword ptr [rbp - 0x10]
    r10 = v6295;

    // 0x141f88e28: add rax, r8
    rax = v8610;

    // 0x141f88e2b: mov r9, qword ptr [rbp - 0xe8]
    r9 = v6591;

    // 0x141f88e56: mov r15, qword ptr [rbp - 0x98]
    r15 = v6681;

    // 0x141f88e61: add r9, r8
    r9 = v8664;

    // 0x141f88e7a: sub rcx, rsi
    rcx = v8507;

    // 0x141f88e8a: imul r8, rbx
    r8 = v8713;

    // 0x141f88ea2: sub rcx, r9
    rcx = v8725;

    // 0x141f88eac: add rax, qword ptr [rbp - 0x80]
    rax = v3239;

    // 0x141f88eb3: add rax, rsi
    rax = v8775;

    // 0x141f88eb9: add rax, r9
    rax = v8791;

    // 0x141f88ebc: add rax, rcx
    rax = v8799;

    // 0x141f88ed6: pop rbp
    rbp = v2057;

    // 0x1403d19c8: mov rsp, r12
    rsp = v8273;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8288;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8301;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8314;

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
    r9 = v8353;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7732;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8377;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7945;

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
    rdx = v8589;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8865;

    // 0x14014ff7b: mov rax, rcx
    rax = v8859;

    // 0x14014ff88: mov r10, rsi
    r10 = v8993;

    // 0x14014ff8b: imul r10, r8
    r10 = t156;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9001;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t157;

    // 0x14014ff96: mov rcx, r10
    rcx = v9001;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t158;

    // 0x14014ff9d: shr rbx, cl
    rbx = t159;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8915;

    // 0x14014ffa3: xor rbx, r10
    rbx = t160;

    // 0x14014ffa6: imul rbx, r8
    rbx = t161;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t162;

    // 0x14014ffad: shl rax, 0x30
    rax = t163;

    // 0x14014ffb1: or rax, r9
    rax = v9050;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t164;

    // 0x14014ffc9: neg rcx
    rcx = t165;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t166;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t167;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t168;

    // 0x14014fff8: imul rdx, rbx
    rdx = t169;

    // 0x140150003: sub r9, rdx
    r9 = t170;

    // 0x140150006: mov rdx, rax
    rdx = v9057;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t171;
    *(uint8_t*)0x7fff001fee4e = t172;
    *(uint8_t*)0x7fff001fee4d = t173;
    *(uint8_t*)0x7fff001fee4c = t174;
    *(uint8_t*)0x7fff001fee4b = t175;
    *(uint8_t*)0x7fff001fee4a = t176;
    *(uint8_t*)0x7fff001fee49 = t177;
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
    *(uint8_t*)0x7fff001fee77 = t178;
    *(uint8_t*)0x7fff001fee76 = t179;
    *(uint8_t*)0x7fff001fee75 = t180;
    *(uint8_t*)0x7fff001fee74 = t181;
    *(uint8_t*)0x7fff001fee73 = t182;
    *(uint8_t*)0x7fff001fee72 = t183;
    *(uint8_t*)0x7fff001fee71 = t184;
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
    *(uint8_t*)0x7fff001fee97 = t185;
    *(uint8_t*)0x7fff001fee96 = t186;
    *(uint8_t*)0x7fff001fee95 = t187;
    *(uint8_t*)0x7fff001fee94 = t188;
    *(uint8_t*)0x7fff001fee93 = t189;
    *(uint8_t*)0x7fff001fee92 = t190;
    *(uint8_t*)0x7fff001fee91 = t191;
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
    *(uint8_t*)0x7fff001feecf = t192;
    *(uint8_t*)0x7fff001feece = t193;
    *(uint8_t*)0x7fff001feecd = t194;
    *(uint8_t*)0x7fff001feecc = t195;
    *(uint8_t*)0x7fff001feecb = t196;
    *(uint8_t*)0x7fff001feeca = t197;
    *(uint8_t*)0x7fff001feec9 = t198;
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
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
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
    *(uint8_t*)0x7fff001fef2f = t206;
    *(uint8_t*)0x7fff001fef2e = t207;
    *(uint8_t*)0x7fff001fef2d = t208;
    *(uint8_t*)0x7fff001fef2c = t209;
    *(uint8_t*)0x7fff001fef2b = t210;
    *(uint8_t*)0x7fff001fef2a = t211;
    *(uint8_t*)0x7fff001fef29 = t212;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t213;
    *(uint8_t*)0x7fff001fef3e = t214;
    *(uint8_t*)0x7fff001fef3d = t215;
    *(uint8_t*)0x7fff001fef3c = t216;
    *(uint8_t*)0x7fff001fef3b = t217;
    *(uint8_t*)0x7fff001fef3a = t218;
    *(uint8_t*)0x7fff001fef39 = t219;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t220;
    *(uint8_t*)0x7fff001fef46 = t221;
    *(uint8_t*)0x7fff001fef45 = t222;
    *(uint8_t*)0x7fff001fef44 = t223;
    *(uint8_t*)0x7fff001fef43 = t224;
    *(uint8_t*)0x7fff001fef42 = t225;
    *(uint8_t*)0x7fff001fef41 = t226;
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
    *(uint8_t*)0x7fff001fef67 = t227;
    *(uint8_t*)0x7fff001fef66 = t228;
    *(uint8_t*)0x7fff001fef65 = t229;
    *(uint8_t*)0x7fff001fef64 = t230;
    *(uint8_t*)0x7fff001fef63 = t231;
    *(uint8_t*)0x7fff001fef62 = t232;
    *(uint8_t*)0x7fff001fef61 = t233;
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
    *(uint8_t*)0x7fff001fef97 = t234;
    *(uint8_t*)0x7fff001fef96 = t235;
    *(uint8_t*)0x7fff001fef95 = t236;
    *(uint8_t*)0x7fff001fef94 = t237;
    *(uint8_t*)0x7fff001fef93 = t238;
    *(uint8_t*)0x7fff001fef92 = t239;
    *(uint8_t*)0x7fff001fef91 = t240;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t241;
    *(uint8_t*)0x7fff001fef9e = t242;
    *(uint8_t*)0x7fff001fef9d = t243;
    *(uint8_t*)0x7fff001fef9c = t244;
    *(uint8_t*)0x7fff001fef9b = t245;
    *(uint8_t*)0x7fff001fef9a = t246;
    *(uint8_t*)0x7fff001fef99 = t247;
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
    *(uint8_t*)0x7fff001fefb7 = t248;
    *(uint8_t*)0x7fff001fefb6 = t249;
    *(uint8_t*)0x7fff001fefb5 = t250;
    *(uint8_t*)0x7fff001fefb4 = t251;
    *(uint8_t*)0x7fff001fefb3 = t252;
    *(uint8_t*)0x7fff001fefb2 = t253;
    *(uint8_t*)0x7fff001fefb1 = t254;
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

    // 0x1403bbf29: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141086756: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141086767: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f87c3d: push rbp
    *(uint8_t*)0x7fff001fee37 = t227;
    *(uint8_t*)0x7fff001fee36 = t228;
    *(uint8_t*)0x7fff001fee35 = t229;
    *(uint8_t*)0x7fff001fee34 = t230;
    *(uint8_t*)0x7fff001fee33 = t231;
    *(uint8_t*)0x7fff001fee32 = t232;
    *(uint8_t*)0x7fff001fee31 = t233;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f87c67: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf782720ccc56d37;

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
    *(bytes<0>*)<sym> = 0x91a272b41facd43f;

    // 0x141f87c86: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2845;

    // 0x141f87c96: cmp r14, rax
    *(bytes<0>*)<sym> = 0x91a272b41facd440;

    // 0x141f87c9c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2875;

    // 0x141f87cac: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf782720ccc56d38;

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
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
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
    *(uint8_t*)0x7fff001fecdf = 0xe5;
    *(uint8_t*)0x7fff001fecde = 0x8e;
    *(uint8_t*)0x7fff001fecdd = 0x3;
    *(uint8_t*)0x7fff001fecdc = 0xad;
    *(uint8_t*)0x7fff001fecdb = 0x23;
    *(uint8_t*)0x7fff001fecda = 0x18;
    *(uint8_t*)0x7fff001fecd9 = 0x48;
    *(uint64_t*)0x7fff001fecd8 = v3040;

    // 0x141f87d4e: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3067;

    // 0x141f87d5c: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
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
    *(uint8_t*)0x7fff001fedbf = t255;
    *(uint8_t*)0x7fff001fedbe = t256;
    *(uint8_t*)0x7fff001fedbd = t257;
    *(uint8_t*)0x7fff001fedbc = t258;
    *(uint8_t*)0x7fff001fedbb = t259;
    *(uint8_t*)0x7fff001fedba = t260;
    *(uint8_t*)0x7fff001fedb9 = t261;
    *(uint64_t*)0x7fff001fedb8 = v3200;

    // 0x141f87dc8: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t262;
    *(uint8_t*)0x7fff001fedee = t263;
    *(uint8_t*)0x7fff001feded = t264;
    *(uint8_t*)0x7fff001fedec = t265;
    *(uint8_t*)0x7fff001fedeb = t266;
    *(uint8_t*)0x7fff001fedea = t267;
    *(uint8_t*)0x7fff001fede9 = t268;
    *(uint64_t*)0x7fff001fede8 = v3213;

    // 0x141f87dd3: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t269;
    *(uint8_t*)0x7fff001fed8e = t270;
    *(uint8_t*)0x7fff001fed8d = t271;
    *(uint8_t*)0x7fff001fed8c = t272;
    *(uint8_t*)0x7fff001fed8b = t273;
    *(uint8_t*)0x7fff001fed8a = t274;
    *(uint8_t*)0x7fff001fed89 = t275;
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
    *(uint8_t*)0x7fff001fede7 = t276;
    *(uint8_t*)0x7fff001fede6 = t277;
    *(uint8_t*)0x7fff001fede5 = t278;
    *(uint8_t*)0x7fff001fede4 = t279;
    *(uint8_t*)0x7fff001fede3 = t280;
    *(uint8_t*)0x7fff001fede2 = t281;
    *(uint8_t*)0x7fff001fede1 = t282;
    *(uint64_t*)0x7fff001fede0 = v3278;

    // 0x141f87e13: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t283;
    *(uint8_t*)0x7fff001fed7e = t284;
    *(uint8_t*)0x7fff001fed7d = t285;
    *(uint8_t*)0x7fff001fed7c = t286;
    *(uint8_t*)0x7fff001fed7b = t287;
    *(uint8_t*)0x7fff001fed7a = t288;
    *(uint8_t*)0x7fff001fed79 = t289;
    *(uint64_t*)0x7fff001fed78 = v3291;

    // 0x141f87e21: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t290;
    *(uint8_t*)0x7fff001fecc6 = t291;
    *(uint8_t*)0x7fff001fecc5 = t292;
    *(uint8_t*)0x7fff001fecc4 = t293;
    *(uint8_t*)0x7fff001fecc3 = t294;
    *(uint8_t*)0x7fff001fecc2 = t295;
    *(uint8_t*)0x7fff001fecc1 = t296;
    *(uint64_t*)0x7fff001fecc0 = v3304;

    // 0x141f87e2f: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = t297;
    *(uint8_t*)0x7fff001fecb6 = t298;
    *(uint8_t*)0x7fff001fecb5 = t299;
    *(uint8_t*)0x7fff001fecb4 = t300;
    *(uint8_t*)0x7fff001fecb3 = t301;
    *(uint8_t*)0x7fff001fecb2 = t302;
    *(uint8_t*)0x7fff001fecb1 = t303;
    *(uint64_t*)0x7fff001fecb0 = v3317;

    // 0x141f87e3a: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t304;
    *(uint8_t*)0x7fff001fee06 = t305;
    *(uint8_t*)0x7fff001fee05 = t306;
    *(uint8_t*)0x7fff001fee04 = t307;
    *(uint8_t*)0x7fff001fee03 = t308;
    *(uint8_t*)0x7fff001fee02 = t309;
    *(uint8_t*)0x7fff001fee01 = t310;
    *(uint64_t*)0x7fff001fee00 = v3330;

    // 0x141f87e3e: movdqu xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint8_t*)0x7fff001ff0c8 = 0x0;
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint128_t*)0x7fff001ff0c0 = 0x0;

    // 0x141f87e48: movdqu xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint128_t*)0x7fff001ff0d0 = 0x0;

    // 0x141f87e5d: mov dword ptr [r8 + rcx], ebx
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint32_t*)0x7fff001ff0c0 = 0x30;

    // 0x141f87eab: mov dword ptr [r10 + rcx], ebx
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x2;
    *(uint8_t*)0x7fff001ff0d8 = 0x40;
    *(uint32_t*)0x7fff001ff0d8 = 0x240;

    // 0x141f87eaf: mov qword ptr [r9 + rcx], r13
    *(uint8_t*)0x7fff001ff0d7 = t283;
    *(uint8_t*)0x7fff001ff0d6 = t284;
    *(uint8_t*)0x7fff001ff0d5 = t285;
    *(uint8_t*)0x7fff001ff0d4 = t286;
    *(uint8_t*)0x7fff001ff0d3 = t287;
    *(uint8_t*)0x7fff001ff0d2 = t288;
    *(uint8_t*)0x7fff001ff0d1 = t289;
    *(uint64_t*)0x7fff001ff0d0 = v3291;

    // 0x141f87ef1: movdqu xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint8_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint128_t*)0x7fff001ff0e0 = 0x0;

    // 0x141f87f32: movdqu xmmword ptr [r9 + rcx], xmm0
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint8_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint128_t*)0x7fff001ff100 = 0x0;

    // 0x141f87f73: mov qword ptr [rdi + rcx], r15
    *(uint8_t*)0x7fff001ff127 = t262;
    *(uint8_t*)0x7fff001ff126 = t263;
    *(uint8_t*)0x7fff001ff125 = t264;
    *(uint8_t*)0x7fff001ff124 = t265;
    *(uint8_t*)0x7fff001ff123 = t266;
    *(uint8_t*)0x7fff001ff122 = t267;
    *(uint8_t*)0x7fff001ff121 = t268;
    *(uint64_t*)0x7fff001ff120 = v3213;

    // 0x141f8800e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3914;

    // 0x141f88019: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2905;

    // 0x141f88021: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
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
    *(uint8_t*)0x7fff001fecf9 = 0x73;
    *(uint64_t*)0x7fff001fecf8 = v4092;

    // 0x141f880a9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x7b;
    *(uint8_t*)0x7fff001fed1e = 0x47;
    *(uint8_t*)0x7fff001fed1d = 0x16;
    *(uint8_t*)0x7fff001fed1c = 0xc5;
    *(uint8_t*)0x7fff001fed1b = 0xdd;
    *(uint8_t*)0x7fff001fed1a = 0x63;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v4113;

    // 0x141f880bd: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x71;
    *(uint8_t*)0x7fff001fed16 = 0x14;
    *(uint8_t*)0x7fff001fed15 = 0x17;
    *(uint8_t*)0x7fff001fed14 = 0x66;
    *(uint8_t*)0x7fff001fed13 = 0x77;
    *(uint8_t*)0x7fff001fed12 = 0x2e;
    *(uint8_t*)0x7fff001fed11 = 0x5;
    *(uint64_t*)0x7fff001fed10 = v4133;

    // 0x141f880c4: add qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t311;
    *(uint8_t*)0x7fff001fee06 = t312;
    *(uint8_t*)0x7fff001fee05 = t313;
    *(uint8_t*)0x7fff001fee04 = t314;
    *(uint8_t*)0x7fff001fee03 = t315;
    *(uint8_t*)0x7fff001fee02 = t316;
    *(uint8_t*)0x7fff001fee01 = t317;
    *(uint64_t*)0x7fff001fee00 = t88;

    // 0x141f880d4: mov r9d, esi
    *(bytes<0>*)<sym> = t318;

    // 0x141f880d7: and r9d, edi
    *(bytes<0>*)<sym> = t319;

    // 0x141f880da: mov ecx, esi
    *(bytes<0>*)<sym> = t318;

    // 0x141f880dc: and ecx, 0x612b96
    *(bytes<0>*)<sym> = t320;

    // 0x141f880e2: add ecx, ecx
    *(bytes<0>*)<sym> = t321;

    // 0x141f880e4: lea r10d, [rsi - 0x1ed46a]
    *(bytes<0>*)<sym> = t322;

    // 0x141f880eb: and r10d, edi
    *(bytes<0>*)<sym> = t323;

    // 0x141f880ee: neg ecx
    *(bytes<0>*)<sym> = t324;

    // 0x141f880f0: add ecx, esi
    *(bytes<0>*)<sym> = t325;

    // 0x141f880f2: add ecx, 0xffe12b96
    *(bytes<0>*)<sym> = t326;

    // 0x141f880f8: and ecx, edi
    *(bytes<0>*)<sym> = t327;

    // 0x141f88101: mov edx, r8d
    *(bytes<0>*)<sym> = t328;

    // 0x141f88107: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t329;
    *(uint8_t*)0x7fff001fece6 = t330;
    *(uint8_t*)0x7fff001fece5 = t331;
    *(uint8_t*)0x7fff001fece4 = t332;
    *(uint8_t*)0x7fff001fece3 = t333;
    *(uint8_t*)0x7fff001fece2 = t334;
    *(uint8_t*)0x7fff001fece1 = t335;
    *(uint64_t*)0x7fff001fece0 = v4252;

    // 0x141f8810e: and edx, edi
    *(bytes<0>*)<sym> = t336;

    // 0x141f88117: and r8d, 0xfffa05c5
    *(bytes<0>*)<sym> = t337;

    // 0x141f88120: cmp ecx, r10d
    *(bytes<0>*)<sym> = t338;

    // 0x141f88126: cmp r10d, r9d
    *(bytes<0>*)<sym> = t339;

    // 0x141f88129: mov r9d, eax
    *(bytes<0>*)<sym> = t340;

    // 0x141f8812c: adc r9d, 0x7d02e2
    *(bytes<0>*)<sym> = t341;

    // 0x141f88136: sub r10d, r8d
    *(bytes<0>*)<sym> = t342;

    // 0x141f88139: sub r10d, ebx
    *(bytes<0>*)<sym> = t343;

    // 0x141f88146: and r11d, edi
    *(bytes<0>*)<sym> = t344;

    // 0x141f88149: and r9d, edi
    *(bytes<0>*)<sym> = t345;

    // 0x141f8815a: and r10d, 0x3018
    *(bytes<0>*)<sym> = t346;

    // 0x141f88164: cmp r11d, r9d
    *(bytes<0>*)<sym> = t347;

    // 0x141f8816b: add r8d, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x141f8816e: neg r8d
    *(bytes<0>*)<sym> = t349;

    // 0x141f88174: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t350;

    // 0x141f8817f: and r11d, ebx
    *(bytes<0>*)<sym> = t351;

    // 0x141f88182: or r11d, r15d
    *(bytes<0>*)<sym> = t352;

    // 0x141f88185: or r11d, r10d
    *(bytes<0>*)<sym> = t353;

    // 0x141f88188: cmp r9d, edx
    *(bytes<0>*)<sym> = t354;

    // 0x141f8818f: sub edi, r11d
    *(bytes<0>*)<sym> = t355;

    // 0x141f8819f: add edi, 0x180c
    *(bytes<0>*)<sym> = t356;

    // 0x141f881ac: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t357;
    *(uint8_t*)0x7fff001fee1e = t358;
    *(uint8_t*)0x7fff001fee1d = t359;
    *(uint8_t*)0x7fff001fee1c = t360;
    *(uint8_t*)0x7fff001fee1b = t361;
    *(uint8_t*)0x7fff001fee1a = t362;
    *(uint8_t*)0x7fff001fee19 = t363;
    *(uint64_t*)0x7fff001fee18 = v4540;

    // 0x141f881b5: mov ecx, esi
    *(bytes<0>*)<sym> = t318;

    // 0x141f881b7: and ecx, edi
    *(bytes<0>*)<sym> = t364;

    // 0x141f881b9: add ecx, ecx
    *(bytes<0>*)<sym> = t365;

    // 0x141f881bb: lea ebx, [rsi + rdi]
    *(bytes<0>*)<sym> = t366;

    // 0x141f881c3: and ebx, eax
    *(bytes<0>*)<sym> = t367;

    // 0x141f881c5: neg ecx
    *(bytes<0>*)<sym> = t368;

    // 0x141f881c7: lea r15d, [rsi + rcx]
    *(bytes<0>*)<sym> = t369;

    // 0x141f881cb: add r15d, 0x42b5b6b
    *(bytes<0>*)<sym> = t370;

    // 0x141f881d2: and r15d, eax
    *(bytes<0>*)<sym> = t371;

    // 0x141f881e3: and edx, 0xdb53bf4
    *(bytes<0>*)<sym> = t372;

    // 0x141f881eb: cmp ebx, edi
    *(bytes<0>*)<sym> = t373;

    // 0x141f881f2: cmp r15d, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x141f881f9: add r8d, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x141f88202: lea r10d, [r8 + r9]
    *(bytes<0>*)<sym> = t376;

    // 0x141f88209: sub r10d, edx
    *(bytes<0>*)<sym> = t377;

    // 0x141f8820c: sub r10d, edi
    *(bytes<0>*)<sym> = t378;

    // 0x141f88219: and ebx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x141f8821b: and r11d, eax
    *(bytes<0>*)<sym> = t380;

    // 0x141f88225: cmp ebx, r9d
    *(bytes<0>*)<sym> = t381;

    // 0x141f8822c: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t382;

    // 0x141f8823d: or edx, edi
    *(bytes<0>*)<sym> = t383;

    // 0x141f88245: cmp r11d, ebx
    *(bytes<0>*)<sym> = t384;

    // 0x141f88258: movzx ecx, cl
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x141f8826f: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t387;
    *(uint8_t*)0x7fff001fed56 = t388;
    *(uint8_t*)0x7fff001fed55 = t389;
    *(uint8_t*)0x7fff001fed54 = t390;
    *(uint8_t*)0x7fff001fed53 = t391;
    *(uint8_t*)0x7fff001fed52 = t392;
    *(uint8_t*)0x7fff001fed51 = t393;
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
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v5133;

    // 0x141f88476: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t394;
    *(uint8_t*)0x7fff001fed46 = t395;
    *(uint8_t*)0x7fff001fed45 = t396;
    *(uint8_t*)0x7fff001fed44 = t397;
    *(uint8_t*)0x7fff001fed43 = t398;
    *(uint8_t*)0x7fff001fed42 = t399;
    *(uint8_t*)0x7fff001fed41 = t400;
    *(uint64_t*)0x7fff001fed40 = v5458;

    // 0x141f884c1: cmp r11, rax
    *(bytes<0>*)<sym> = 0xaa7b5513e990384a;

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
    *(bytes<0>*)<sym> = 0x1d8237b456175f5b;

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
    *(uint8_t*)0x7fff001fed37 = 0xf0;
    *(uint8_t*)0x7fff001fed36 = 0x31;
    *(uint8_t*)0x7fff001fed35 = 0x1a;
    *(uint8_t*)0x7fff001fed34 = 0x20;
    *(uint8_t*)0x7fff001fed33 = 0xe5;
    *(uint8_t*)0x7fff001fed32 = 0xc6;
    *(uint8_t*)0x7fff001fed31 = 0x45;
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
    *(uint8_t*)0x7fff001feda7 = 0xe3;
    *(uint8_t*)0x7fff001feda6 = 0x74;
    *(uint8_t*)0x7fff001feda5 = 0xd8;
    *(uint8_t*)0x7fff001feda4 = 0x60;
    *(uint8_t*)0x7fff001feda3 = 0x1e;
    *(uint8_t*)0x7fff001feda2 = 0x5d;
    *(uint8_t*)0x7fff001feda1 = 0x65;
    *(uint64_t*)0x7fff001feda0 = v2796;

    // 0x141f88709: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x8c;

    // 0x141f8871d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6295;

    // 0x141f88730: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f88738: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x1;
    *(uint32_t*)0x7fff001feda8 = 0x1;

    // 0x141f88786: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f887ce: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f887d7: mov dword ptr [rbp - 0x84], edx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x141f8880c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xeb;
    *(uint8_t*)0x7fff001fed4e = 0x1d;
    *(uint8_t*)0x7fff001fed4d = 0x34;
    *(uint8_t*)0x7fff001fed4c = 0xa3;
    *(uint8_t*)0x7fff001fed4b = 0x9b;
    *(uint8_t*)0x7fff001fed4a = 0x45;
    *(uint8_t*)0x7fff001fed49 = 0x94;
    *(uint64_t*)0x7fff001fed48 = v6591;

    // 0x141f88853: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6681;

    // 0x141f8885d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xec;
    *(uint8_t*)0x7fff001fed5e = 0xdd;
    *(uint8_t*)0x7fff001fed5d = 0x4c;
    *(uint8_t*)0x7fff001fed5c = 0x73;
    *(uint8_t*)0x7fff001fed5b = 0x1f;
    *(uint8_t*)0x7fff001fed5a = 0xe1;
    *(uint8_t*)0x7fff001fed59 = 0x55;
    *(uint64_t*)0x7fff001fed58 = v6705;

    // 0x141f88878: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xe1;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0x78;
    *(uint8_t*)0x7fff001fed6c = 0xe;
    *(uint8_t*)0x7fff001fed6b = 0x90;
    *(uint8_t*)0x7fff001fed6a = 0x29;
    *(uint8_t*)0x7fff001fed69 = 0x82;
    *(uint64_t*)0x7fff001fed68 = v6728;

    // 0x141f88893: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x6b;
    *(uint8_t*)0x7fff001fed66 = 0x4;
    *(uint8_t*)0x7fff001fed65 = 0xb7;
    *(uint8_t*)0x7fff001fed64 = 0x26;
    *(uint8_t*)0x7fff001fed63 = 0x76;
    *(uint8_t*)0x7fff001fed62 = 0x6d;
    *(uint8_t*)0x7fff001fed61 = 0x76;
    *(uint64_t*)0x7fff001fed60 = v6758;

    // 0x141f888fc: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6903;

    // 0x141f88903: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t401;
    *(uint8_t*)0x7fff001fedbe = t402;
    *(uint8_t*)0x7fff001fedbd = t403;
    *(uint8_t*)0x7fff001fedbc = t404;
    *(uint8_t*)0x7fff001fedbb = t405;
    *(uint8_t*)0x7fff001fedba = t406;
    *(uint8_t*)0x7fff001fedb9 = t407;
    *(uint64_t*)0x7fff001fedb8 = v6927;

    // 0x141f88963: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t408;
    *(uint8_t*)0x7fff001fee06 = t409;
    *(uint8_t*)0x7fff001fee05 = t410;
    *(uint8_t*)0x7fff001fee04 = t411;
    *(uint8_t*)0x7fff001fee03 = t412;
    *(uint8_t*)0x7fff001fee02 = t413;
    *(uint8_t*)0x7fff001fee01 = t414;
    *(uint64_t*)0x7fff001fee00 = v7051;

    // 0x141f8898c: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t415;
    *(uint8_t*)0x7fff001fedee = t416;
    *(uint8_t*)0x7fff001feded = t417;
    *(uint8_t*)0x7fff001fedec = t418;
    *(uint8_t*)0x7fff001fedeb = t419;
    *(uint8_t*)0x7fff001fedea = t420;
    *(uint8_t*)0x7fff001fede9 = t421;
    *(uint64_t*)0x7fff001fede8 = v7123;

    // 0x141f889fc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7258;

    // 0x141f88a07: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7277;

    // 0x141f88a7f: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x141f88a9c: mov qword ptr [rcx + rsi], r14
    *(uint8_t*)0x7fff001ff05f = t422;
    *(uint8_t*)0x7fff001ff05e = t423;
    *(uint8_t*)0x7fff001ff05d = t424;
    *(uint8_t*)0x7fff001ff05c = t425;
    *(uint8_t*)0x7fff001ff05b = t426;
    *(uint8_t*)0x7fff001ff05a = t427;
    *(uint8_t*)0x7fff001ff059 = t428;
    *(uint64_t*)0x7fff001ff058 = v7459;

    // 0x141f88aaf: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x141f88aba: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x141f88ac2: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x1ffff;

    // 0x141f88b1c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7652;

    // 0x141f88baa: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t429;
    *(uint8_t*)0x7fff001fedf6 = t430;
    *(uint8_t*)0x7fff001fedf5 = t431;
    *(uint8_t*)0x7fff001fedf4 = t432;
    *(uint8_t*)0x7fff001fedf3 = t433;
    *(uint8_t*)0x7fff001fedf2 = t434;
    *(uint8_t*)0x7fff001fedf1 = t435;
    *(uint64_t*)0x7fff001fedf0 = v7799;

    // 0x141f88c22: mov eax, r15d
    *(bytes<0>*)<sym> = t436;

    // 0x141f88c25: and eax, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x141f88c28: mov edx, r15d
    *(bytes<0>*)<sym> = t436;

    // 0x141f88c2b: and edx, 0x3837c7
    *(bytes<0>*)<sym> = t438;

    // 0x141f88c31: add edx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x141f88c33: lea r9d, [r15 + 0x13837c7]
    *(bytes<0>*)<sym> = t440;

    // 0x141f88c3a: and r9d, r11d
    *(bytes<0>*)<sym> = t441;

    // 0x141f88c3d: neg edx
    *(bytes<0>*)<sym> = t442;

    // 0x141f88c3f: lea esi, [r15 + rdx]
    *(bytes<0>*)<sym> = t443;

    // 0x141f88c43: add esi, 0x13837c7
    *(bytes<0>*)<sym> = t444;

    // 0x141f88c49: and esi, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x141f88c53: mov ebx, r8d
    *(bytes<0>*)<sym> = t446;

    // 0x141f88c56: and ebx, r11d
    *(bytes<0>*)<sym> = t447;

    // 0x141f88c60: and ecx, 0xf04a55
    *(bytes<0>*)<sym> = t448;

    // 0x141f88c69: cmp esi, r9d
    *(bytes<0>*)<sym> = t449;

    // 0x141f88c88: mov qword ptr [rdx + r12], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8079;

    // 0x141f88c8c: cmp r9d, eax
    *(bytes<0>*)<sym> = t450;

    // 0x141f88c8f: adc r8d, 0x178252a
    *(bytes<0>*)<sym> = t451;

    // 0x141f88c99: sub edx, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x141f88c9b: sub edx, r14d
    *(bytes<0>*)<sym> = t453;

    // 0x141f88ca7: and eax, r11d
    *(bytes<0>*)<sym> = t454;

    // 0x141f88caa: and r8d, r11d
    *(bytes<0>*)<sym> = t455;

    // 0x141f88cb8: and r15d, 0x2b5
    *(bytes<0>*)<sym> = t456;

    // 0x141f88cc2: add edx, r14d
    *(bytes<0>*)<sym> = t457;

    // 0x141f88cc5: neg edx
    *(bytes<0>*)<sym> = t458;

    // 0x141f88ccc: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t459;

    // 0x141f88cd6: and edx, r14d
    *(bytes<0>*)<sym> = t460;

    // 0x141f88cdc: cmp eax, r8d
    *(bytes<0>*)<sym> = t461;

    // 0x141f88ce3: or r9d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x141f88ce6: add r9d, r15d
    *(bytes<0>*)<sym> = t463;

    // 0x141f88ce9: cmp r8d, ebx
    *(bytes<0>*)<sym> = t464;

    // 0x141f88cfa: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xec;
    *(uint8_t*)0x7fff001fee46 = 0xdd;
    *(uint8_t*)0x7fff001fee45 = 0x4c;
    *(uint8_t*)0x7fff001fee44 = 0x73;
    *(uint8_t*)0x7fff001fee43 = 0x1f;
    *(uint8_t*)0x7fff001fee42 = 0xe1;
    *(uint8_t*)0x7fff001fee41 = 0x55;
    *(uint64_t*)0x7fff001fee40 = v8275;

    // 0x141f88d02: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
    *(uint64_t*)0x7fff001fee48 = v8288;

    // 0x141f88d0b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t472;
    *(uint8_t*)0x7fff001fee76 = t473;
    *(uint8_t*)0x7fff001fee75 = t474;
    *(uint8_t*)0x7fff001fee74 = t475;
    *(uint8_t*)0x7fff001fee73 = t476;
    *(uint8_t*)0x7fff001fee72 = t477;
    *(uint8_t*)0x7fff001fee71 = t478;
    *(uint64_t*)0x7fff001fee70 = v8301;

    // 0x141f88d14: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t479;
    *(uint8_t*)0x7fff001fee96 = t480;
    *(uint8_t*)0x7fff001fee95 = t481;
    *(uint8_t*)0x7fff001fee94 = t482;
    *(uint8_t*)0x7fff001fee93 = t483;
    *(uint8_t*)0x7fff001fee92 = t484;
    *(uint8_t*)0x7fff001fee91 = t485;
    *(uint64_t*)0x7fff001fee90 = v8314;

    // 0x141f88d1d: mov qword ptr [r12 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v8327;

    // 0x141f88d29: mov qword ptr [r12 + 0xe0], rax
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v8340;

    // 0x141f88d35: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8353;

    // 0x141f88d3d: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7732;

    // 0x141f88d49: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t486;
    *(uint8_t*)0x7fff001fef3e = t487;
    *(uint8_t*)0x7fff001fef3d = t488;
    *(uint8_t*)0x7fff001fef3c = t489;
    *(uint8_t*)0x7fff001fef3b = t490;
    *(uint8_t*)0x7fff001fef3a = t491;
    *(uint8_t*)0x7fff001fef39 = t492;
    *(uint64_t*)0x7fff001fef38 = v8377;

    // 0x141f88d56: mov qword ptr [r12 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t493;
    *(uint8_t*)0x7fff001fef66 = t494;
    *(uint8_t*)0x7fff001fef65 = t495;
    *(uint8_t*)0x7fff001fef64 = t496;
    *(uint8_t*)0x7fff001fef63 = t497;
    *(uint8_t*)0x7fff001fef62 = t498;
    *(uint8_t*)0x7fff001fef61 = t499;
    *(uint64_t*)0x7fff001fef60 = v7945;

    // 0x141f88d5e: sub r11d, r9d
    *(bytes<0>*)<sym> = t500;

    // 0x141f88d6e: add r11d, 0x215a
    *(bytes<0>*)<sym> = t501;

    // 0x141f88e04: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t502;
    *(uint8_t*)0x7fff001fefb6 = t503;
    *(uint8_t*)0x7fff001fefb5 = t504;
    *(uint8_t*)0x7fff001fefb4 = t505;
    *(uint8_t*)0x7fff001fefb3 = t506;
    *(uint8_t*)0x7fff001fefb2 = t507;
    *(uint8_t*)0x7fff001fefb1 = t508;
    *(uint64_t*)0x7fff001fefb0 = v8589;

    // 0x141f88e64: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v8678;

    // 0x1403d19cb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x19;
    *(uint64_t*)0x7fff001fee38 = 0x1403d19d0;

    // 0x1403d19d8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x19;
    *(uint64_t*)0x7fff001feff8 = 0x1403d19dc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t509;
    *(uint8_t*)0x7fff001feff6 = t510;
    *(uint8_t*)0x7fff001feff5 = t511;
    *(uint8_t*)0x7fff001feff4 = t512;
    *(uint8_t*)0x7fff001feff3 = t513;
    *(uint8_t*)0x7fff001feff2 = t514;
    *(uint8_t*)0x7fff001feff1 = t515;
    *(uint64_t*)0x7fff001feff0 = v8871;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t516;
    *(uint8_t*)0x7fff001fefee = t517;
    *(uint8_t*)0x7fff001fefed = t518;
    *(uint8_t*)0x7fff001fefec = t519;
    *(uint8_t*)0x7fff001fefeb = t520;
    *(uint8_t*)0x7fff001fefea = t521;
    *(uint8_t*)0x7fff001fefe9 = t522;
    *(uint64_t*)0x7fff001fefe8 = v8879;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t523;
    *(uint8_t*)0x7fff001fefe6 = t524;
    *(uint8_t*)0x7fff001fefe5 = t525;
    *(uint8_t*)0x7fff001fefe4 = t526;
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint64_t*)0x7fff001fefe0 = v8911;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t530;
    *(uint8_t*)0x7fff001fefde = t531;
    *(uint8_t*)0x7fff001fefdd = t532;
    *(uint8_t*)0x7fff001fefdc = t533;
    *(uint8_t*)0x7fff001fefdb = t534;
    *(uint8_t*)0x7fff001fefda = t535;
    *(uint8_t*)0x7fff001fefd9 = t536;
    *(uint64_t*)0x7fff001fefd8 = v8909;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x96385d79bd62983a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x96385d79bd62983c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x96385d79bd62983e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x96385d79bd629840: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x96385d79bd629842: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x96385d79bd629844: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x96385d79bd629846: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x96385d79bd629848: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x96385d79bd62984a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x96385d79bd62984c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x96385d79bd62984e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x96385d79bd629850: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x96385d79bd629852: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x96385d79bd629854: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x96385d79bd629856: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x96385d79bd629858: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x96385d79bd62985a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x96385d79bd62985c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x96385d79bd62985e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x96385d79bd629860: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x96385d79bd629862: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x96385d79bd629864: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x96385d79bd629866: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x96385d79bd629868: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x96385d79bd62986a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x96385d79bd62986c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x96385d79bd62986e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x96385d79bd629870: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x96385d79bd629872: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x96385d79bd629874: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x96385d79bd629876: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x96385d79bd629878: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x96385d79bd62987a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x96385d79bd62987c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x96385d79bd62987e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x96385d79bd629880: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x96385d79bd629882: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x96385d79bd629884: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x96385d79bd629886: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x96385d79bd629888: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x96385d79bd62988a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x96385d79bd62988c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x96385d79bd62988e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;
```
