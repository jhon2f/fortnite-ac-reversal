# Devirtualized pseudocode — chain driver_1404336ba

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404336ba` |
| seed | `0x59e0e01ee945b3b8` |
| insns_emulated | `3694` |
| expected_insns | `1086` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd0538ad9d7bf703a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1054 |
| raw mem_writes | 6247 |
| stmts after lifting | 2355 |
| constant-only writes before fold | 1187 |
| constant-only writes after fold  | 1187 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 605 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.72 |

## Final register state (meta.final_regs)

```
   rax = 0xd0538ad9d7bf5c94
   rcx = 0xf84e3accea1c4ddf
   rdx = 0x13ca3615de5c98b6
   r12 = 0x7fff001ff028
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xd0538ad9d7bf703c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3593 - v3595)
    t3 = (v3970 ^ v3966)
    t4 = (v3972 * v3966)
    t5 = (v3983 >> 0x3c)
    t6 = (v3992 >> 0x20)
    t7 = (v3994 >> (zext<64>(extract<7:0>(v3985)) & 0x3f))
    t8 = (v4010 ^ v4008)
    t9 = (v4012 * v4008)
   t10 = (v4023 >> 0x3c)
   t11 = (v4032 >> 0x20)
   t12 = (v4034 >> (zext<64>(extract<7:0>(v4025)) & 0x3f))
   t13 = (v4001 ^ v3979)
   t14 = (v4048 * v3966)
   t15 = (v4041 ^ v4019)
   t16 = (v4059 * v4008)
   t17 = (v4072 ^ v4070)
   t18 = (v4074 * v4070)
   t19 = (v4085 >> 0x3c)
   t20 = (v4094 >> 0x20)
   t21 = (v4096 >> (zext<64>(extract<7:0>(v4087)) & 0x3f))
   t22 = (v4103 ^ v4081)
   t23 = (v4110 * v4070)
   t24 = (v4117 ^ v4055)
   t25 = (v4130 ^ v4128)
   t26 = (v4132 * v4128)
   t27 = (v4143 >> 0x3c)
   t28 = (v4152 >> 0x20)
   t29 = (v4154 >> (zext<64>(extract<7:0>(v4145)) & 0x3f))
   t30 = (v4168 ^ v4121)
   t31 = (v4161 ^ v4139)
   t32 = (v4177 * v4128)
   t33 = (v4184 ^ v4055)
   t34 = (v4195 ^ v4188)
   t35 = (v4066 ^ v4055)
   t36 = (v4222 + v4204)
   t37 = (v4197 | v4170)
   t38 = concat(0x0, ((v4244 == 1) ? 0x1 : 0x0))
   t39 = (v4250 ^ v4248)
   t40 = (v4252 * v4248)
   t41 = (v4263 >> 0x3c)
   t42 = (v4272 >> 0x20)
   t43 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t44 = (v4281 ^ v4259)
   t45 = (v4288 * v4248)
   t46 = (v4295 ^ v4055)
   t47 = concat(0x0, ((v4314 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4320)
   t49 = (v4343 ^ v4341)
   t50 = (v4345 * v4341)
   t51 = (v4356 >> 0x3c)
   t52 = (v4365 >> 0x20)
   t53 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t54 = (v4383 ^ v4381)
   t55 = (v4385 * v4381)
   t56 = (v4396 >> 0x3c)
   t57 = (v4405 >> 0x20)
   t58 = (v4407 >> (zext<64>(extract<7:0>(v4398)) & 0x3f))
   t59 = (v4374 ^ v4352)
   t60 = (v4421 * v4341)
   t61 = (v4414 ^ v4392)
   t62 = (v4432 * v4381)
   t63 = (v4428 ^ v4439)
   t64 = (v4450 ^ v4443)
   t65 = (v4461 ^ v4459)
   t66 = (v4463 * v4459)
   t67 = (v4474 >> 0x3c)
   t68 = (v4483 >> 0x20)
   t69 = (v4485 >> (zext<64>(extract<7:0>(v4476)) & 0x3f))
   t70 = (v4492 ^ v4470)
   t71 = (v4499 * v4459)
   t72 = (v4506 ^ v4439)
   t73 = (v4517 ^ v4510)
   t74 = (v4224 * v4328)
   t75 = (v4552 - v4526)
   t76 = (v4519 | v4452)
   t77 = concat(extract<63:8>(v4452), ((v4571 == 1) ? 0x1 : 0x0))
   t78 = (v4577 ^ v4575)
   t79 = (v4579 * v4575)
   t80 = (v4590 >> 0x3c)
   t81 = (v4599 >> 0x20)
   t82 = (v4601 >> (zext<64>(extract<7:0>(v4592)) & 0x3f))
   t83 = (v4608 ^ v4586)
   t84 = (v4615 * v4575)
   t85 = (v4622 ^ v4439)
   t86 = concat(0x0, ((v4655 == 1) ? 0x1 : 0x0))
   t87 = (v3037 ^ v4659)
   t88 = (v4661 * v4659)
   t89 = (v4672 >> 0x3c)
   t90 = (v4681 >> 0x20)
   t91 = (v4683 >> (zext<64>(extract<7:0>(v4674)) & 0x3f))
   t92 = (v4690 ^ v4668)
   t93 = (v4717 * v4659)
   t94 = (v4724 ^ v4439)
   t95 = (v4728 - v4735)
   t96 = (v4751 + v4743)
   t97 = (v4777 ^ v4773)
   t98 = (v4779 * v4773)
   t99 = (v4790 >> 0x3c)
  t100 = (v4799 >> 0x20)
  t101 = (v4801 >> (zext<64>(extract<7:0>(v4792)) & 0x3f))
  t102 = (v4808 ^ v4786)
  t103 = (v4824 ^ v4822)
  t104 = (v4826 * v4822)
  t105 = (v4837 >> 0x3c)
  t106 = (v4846 >> 0x20)
  t107 = (v4848 >> (zext<64>(extract<7:0>(v4839)) & 0x3f))
  t108 = (v4815 * v4773)
  t109 = (v4855 ^ v4833)
  t110 = (v4866 * v4822)
  t111 = (v4873 ^ v4862)
  t112 = (v4886 ^ v4884)
  t113 = (v4888 * v4884)
  t114 = (v4899 >> 0x3c)
  t115 = (v4908 >> 0x20)
  t116 = (v4910 >> (zext<64>(extract<7:0>(v4901)) & 0x3f))
  t117 = (v4924 ^ v4877)
  t118 = (v4917 ^ v4895)
  t119 = (v4933 * v4884)
  t120 = (v4940 ^ v4862)
  t121 = (v4951 ^ v4944)
  t122 = (v4953 | v4926)
  t123 = (v4969 ^ v4967)
  t124 = (v4973 * v4967)
  t125 = (v4984 >> 0x3c)
  t126 = (v4993 >> 0x20)
  t127 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
  t128 = (v5002 ^ v4980)
  t129 = (v5009 * v4967)
  t130 = (v5016 ^ v4862)
  t131 = (v5027 ^ v5020)
  t132 = (v5049 - v4765)
  t133 = (v5029 | v4960)
  t134 = concat(0x0, ((v5081 == 1) ? 0x1 : 0x0))
  t135 = (v5096 ^ v5094)
  t136 = (v5098 * v5094)
  t137 = (v5109 >> 0x3c)
  t138 = (v5118 >> 0x20)
  t139 = (v5120 >> (zext<64>(extract<7:0>(v5111)) & 0x3f))
  t140 = (v5127 ^ v5105)
  t141 = (v5134 * v5094)
  t142 = (v5141 ^ v4862)
  t143 = (v5145 - v4765)
  t144 = (v5170 ^ v5168)
  t145 = (v5172 * v5168)
  t146 = (v5183 >> 0x3c)
  t147 = (v5192 >> 0x20)
  t148 = (v5194 >> (zext<64>(extract<7:0>(v5185)) & 0x3f))
  t149 = (v5208 + v5160)
  t150 = (v5201 ^ v5179)
  t151 = (v5218 * v5168)
  t152 = (v5231 ^ v5229)
  t153 = (v5233 * v5229)
  t154 = (v5244 >> 0x3c)
  t155 = (v5253 >> 0x20)
  t156 = (v5255 >> (zext<64>(extract<7:0>(v5246)) & 0x3f))
  t157 = (v5262 ^ v5240)
  t158 = (v5269 * v5229)
  t159 = (v5225 ^ v5276)
  t160 = (v5289 ^ v5287)
  t161 = (v5291 * v5287)
  t162 = (v5302 >> 0x3c)
  t163 = (v5311 >> 0x20)
  t164 = (v5313 >> (zext<64>(extract<7:0>(v5304)) & 0x3f))
  t165 = (v5327 ^ v5280)
  t166 = (v5320 ^ v5298)
  t167 = (v5336 * v5287)
  t168 = (v5343 ^ v5276)
  t169 = (v5354 ^ v5347)
  t170 = (v5356 | v5329)
  t171 = (v5372 ^ v5370)
  t172 = (v5374 * v5370)
  t173 = (v5385 >> 0x3c)
  t174 = (v5394 >> 0x20)
  t175 = (v5396 >> (zext<64>(extract<7:0>(v5387)) & 0x3f))
  t176 = (v5403 ^ v5381)
  t177 = (v5410 * v5370)
  t178 = (v5417 ^ v5276)
  t179 = (v5428 ^ v5421)
  t180 = (v5473 - v5465)
  t181 = (v5430 | v5363)
  t182 = concat(0x0, ((v5512 == 1) ? 0x1 : 0x0))
  t183 = (v3968 ^ v5518)
  t184 = (v5520 * v5518)
  t185 = (v5531 >> 0x3c)
  t186 = (v5540 >> 0x20)
  t187 = (v5542 >> (zext<64>(extract<7:0>(v5533)) & 0x3f))
  t188 = (v5549 ^ v5527)
  t189 = (v5563 * v5518)
  t190 = (v5570 ^ v5276)
  t191 = (v5592 - v4765)
  t192 = (v5626 + v5618)
  t193 = (v5465 + v2792)
  t194 = (v5652 + v5644)
  t195 = (v5965 - v5918)
  t196 = (v6042 - v6004)
  t197 = (v6146 + v6154)
  t198 = zext<?>(v6175)
  t199 = zext<?>(v6178)
  t200 = zext<?>(v6186)
  t201 = zext<?>(v6197)
  t202 = zext<?>(v6202)
  t203 = zext<?>(v6210)
  t204 = zext<?>(v6219)
  t205 = zext<?>(v6228)
  t206 = zext<?>(v6237)
  t207 = (v6245 >> 0x1f)
  t208 = (v6254 >> 0x1e)
  t209 = zext<?>(v6263)
  t210 = concat(0x0, ((v6280 == 1) ? 0x1 : 0x0))
  t211 = concat(0x0, (((~(v6297) & ~(v6301)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6305)
  t213 = zext<?>(v6316)
  t214 = zext<?>(v6321)
  t215 = zext<?>(v6330)
  t216 = (v6331 << 0x1f)
  t217 = (v6238 | v6341)
  t218 = zext<?>(v6357)
  t219 = zext<?>(v6365)
  t220 = (v6373 >> 0x3e)
  t221 = concat(extract<63:8>(v6306), ((v6387 == 1) ? 0x1 : 0x0))
  t222 = concat(0x0, (((v6280 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0)))
  t223 = concat(extract<63:8>(v6306), ((v6400 == 1) ? 0x1 : 0x0))
  t224 = concat(extract<63:8>(v6306), (((v6400 == 1) ? 0x1 : 0x0) | (((v6280 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0))))
  t225 = concat(extract<63:8>(v6358), (((~(v6417) & ~(v6421)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v6425)
  t227 = zext<?>(v6434)
  t228 = concat(extract<63:8>(v6366), ((v6448 == 1) ? 0x1 : 0x0))
  t229 = concat(extract<63:8>(v6306), ((((v6400 == 1) ? 0x1 : 0x0) | (((v6280 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6375)))
  t230 = concat(0x0, ((((~(v6297) & ~(v6301)) == 1) ? 0x1 : 0x0) & ((v6448 == 1) ? 0x1 : 0x0)))
  t231 = concat(0x0, (((((~(v6297) & ~(v6301)) == 1) ? 0x1 : 0x0) & ((v6448 == 1) ? 0x1 : 0x0)) | (((~(v6417) & ~(v6421)) == 1) ? 0x1 : 0x0)))
  t232 = concat(extract<63:8>(v6306), (((((v6400 == 1) ? 0x1 : 0x0) | (((v6280 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6375)) - ((((((~(v6297) & ~(v6301)) == 1) ? 0x1 : 0x0) & ((v6448 == 1) ? 0x1 : 0x0)) | (((~(v6417) & ~(v6421)) == 1) ? 0x1 : 0x0)) + zext<?>(v6474))))
  t233 = zext<?>(v6504)
  t234 = (v6505 << 0x3e)
  t235 = (v6348 & v6514)
  t236 = (v6516 + v6146)
  t237 = (v6523 + v6507)
  t238 = (v6709 - v6707)
  t239 = (v5948 - v6707)
  t240 = (v6707 + v6737)
  t241 = (v6741 - v6737)
  t242 = (v6711 - v6737)
  t243 = (v6903 - v6905)
  t244 = (v6915 + v6905)
  t245 = zext<?>(v6942)
  t246 = zext<?>(v6947)
  t247 = (v6955 >> 0x1d)
  t248 = concat(0x0, ((v6973 == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v6981)
  t250 = zext<?>(v6990)
  t251 = (v6999 << 0x1d)
  t252 = (v6948 | v7001)
  t253 = (v6940 >> 0x3a)
  t254 = concat(extract<63:8>(v7001), ((v7027 == 1) ? 0x1 : 0x0))
  t255 = concat(0x0, (((v6973 == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0)))
  t256 = zext<?>(v7038)
  t257 = concat(extract<63:8>(v7039), ((v7046 == 0) ? 0x1 : 0x0))
  t258 = concat(extract<63:8>(v7039), (((v7046 == 0) ? 0x1 : 0x0) | (((v6973 == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0))))
  t259 = concat(extract<63:8>(v7039), ((((v7046 == 0) ? 0x1 : 0x0) | (((v6973 == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7015)))
  t260 = (v7065 & v7008)
  t261 = concat(extract<63:8>(v7039), (((((v7046 == 0) ? 0x1 : 0x0) | (((v6973 == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7015)) - 0x1))
  t262 = zext<?>(v7082)
  t263 = (v7083 << 0x3a)
  t264 = (v7067 | v7085)
  t265 = (v7099 * v7092)
  t266 = (v7105 * v7092)
  t267 = (v7121 + v7101)
  t268 = (v7133 & v6476)
  t269 = (v7137 + v7137)
  t270 = (v7152 + v6476)
  t271 = (v7154 - v7144)
  t272 = (v7156 & v7166)
  t273 = (v7175 >> 0x2a)
  t274 = (v7135 >> 0x29)
  t275 = zext<?>(v7191)
  t276 = zext<?>(v7207)
  t277 = (v7158 & v7166)
  t278 = zext<?>(v7231)
  t279 = zext<?>(v7240)
  t280 = (v7241 << 0x2a)
  t281 = (v7249 | v7216)
  t282 = (v7290 - v7256)
  t283 = (v7915 - v7328)
  t284 = (v7947 + v7940)
  t285 = (v7967 - v7328)
  t286 = (v8060 + v8058)
  t287 = (v8070 - v8062)
  t288 = (v8094 - v8086)
  t289 = (v8104 + v8086)
  t290 = (v8137 + v5574)
  t291 = (v8180 * v8182)
  t292 = (v8188 * v8182)
  t293 = (v8190 + v8194)
  t294 = (v8210 + v8202)
  t295 = (v8232 + v8224)
  t296 = (v8254 + v8246)
  t297 = (v8276 + v8268)
  t298 = (v8290 + v8194)
  t299 = (v8184 + v3024)
  t300 = (v8366 + v8358)
  t301 = (v8368 + v7794)
  t302 = (v8552 * v8550)
  t303 = (v8558 >> 0x20)
  t304 = (v8567 >> 0x3c)
  t305 = (v8560 >> (zext<64>(extract<7:0>(v8569)) & 0x3f))
  t306 = (v8576 ^ v8554)
  t307 = (v8583 * v8550)
  t308 = (v8590 ^ v8466)
  t309 = (v8614 * v8594)
  t310 = (v8620 ^ v8466)
  t311 = (v8622 ^ v8616)
  t312 = (v8594 * v8548)
  t313 = (v8640 - v8636)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2403)
  t378 = extract<55:48>(v2403)
  t379 = extract<47:40>(v2403)
  t380 = extract<39:32>(v2403)
  t381 = extract<31:24>(v2403)
  t382 = extract<23:16>(v2403)
  t383 = extract<15:8>(v2403)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<63:56>(v2912)
  t399 = extract<55:48>(v2912)
  t400 = extract<47:40>(v2912)
  t401 = extract<39:32>(v2912)
  t402 = extract<31:24>(v2912)
  t403 = extract<23:16>(v2912)
  t404 = extract<15:8>(v2912)
  t405 = extract<63:56>(v2972)
  t406 = extract<55:48>(v2972)
  t407 = extract<47:40>(v2972)
  t408 = extract<39:32>(v2972)
  t409 = extract<31:24>(v2972)
  t410 = extract<23:16>(v2972)
  t411 = extract<15:8>(v2972)
  t412 = extract<63:56>(v2998)
  t413 = extract<55:48>(v2998)
  t414 = extract<47:40>(v2998)
  t415 = extract<39:32>(v2998)
  t416 = extract<31:24>(v2998)
  t417 = extract<23:16>(v2998)
  t418 = extract<15:8>(v2998)
  t419 = extract<63:56>(v3011)
  t420 = extract<55:48>(v3011)
  t421 = extract<47:40>(v3011)
  t422 = extract<39:32>(v3011)
  t423 = extract<31:24>(v3011)
  t424 = extract<23:16>(v3011)
  t425 = extract<15:8>(v3011)
  t426 = extract<63:56>(v3052)
  t427 = extract<55:48>(v3052)
  t428 = extract<47:40>(v3052)
  t429 = extract<39:32>(v3052)
  t430 = extract<31:24>(v3052)
  t431 = extract<23:16>(v3052)
  t432 = extract<15:8>(v3052)
  t433 = extract<63:56>(v3067)
  t434 = extract<55:48>(v3067)
  t435 = extract<47:40>(v3067)
  t436 = extract<39:32>(v3067)
  t437 = extract<31:24>(v3067)
  t438 = extract<23:16>(v3067)
  t439 = extract<15:8>(v3067)
  t440 = extract<63:56>(v3082)
  t441 = extract<55:48>(v3082)
  t442 = extract<47:40>(v3082)
  t443 = extract<39:32>(v3082)
  t444 = extract<31:24>(v3082)
  t445 = extract<23:16>(v3082)
  t446 = extract<15:8>(v3082)
  t447 = extract<63:56>(v3080)
  t448 = extract<55:48>(v3080)
  t449 = extract<47:40>(v3080)
  t450 = extract<39:32>(v3080)
  t451 = extract<31:24>(v3080)
  t452 = extract<23:16>(v3080)
  t453 = extract<15:8>(v3080)
  t454 = extract<63:56>(v3065)
  t455 = extract<55:48>(v3065)
  t456 = extract<47:40>(v3065)
  t457 = extract<39:32>(v3065)
  t458 = extract<31:24>(v3065)
  t459 = extract<23:16>(v3065)
  t460 = extract<15:8>(v3065)
  t461 = extract<63:56>(v3480)
  t462 = extract<55:48>(v3480)
  t463 = extract<47:40>(v3480)
  t464 = extract<39:32>(v3480)
  t465 = extract<31:24>(v3480)
  t466 = extract<23:16>(v3480)
  t467 = extract<15:8>(v3480)
  t468 = extract<63:56>(v4204)
  t469 = extract<55:48>(v4204)
  t470 = extract<47:40>(v4204)
  t471 = extract<39:32>(v4204)
  t472 = extract<31:24>(v4204)
  t473 = extract<23:16>(v4204)
  t474 = extract<15:8>(v4204)
  t475 = (v4299 - v4306)
  t476 = (extract<31:0>(v4318) & extract<31:0>(v4246))
  t477 = extract<63:56>(v4321)
  t478 = extract<55:48>(v4321)
  t479 = extract<47:40>(v4321)
  t480 = extract<39:32>(v4321)
  t481 = extract<31:24>(v4320)
  t482 = extract<23:16>(v4320)
  t483 = extract<15:8>(v4320)
  t484 = (v4633 - v4640)
  t485 = extract<63:56>(v5574)
  t486 = extract<55:48>(v5574)
  t487 = extract<47:40>(v5574)
  t488 = extract<39:32>(v5574)
  t489 = extract<31:24>(v5574)
  t490 = extract<23:16>(v5574)
  t491 = extract<15:8>(v5574)
  t492 = extract<63:56>(v5677)
  t493 = extract<55:48>(v5677)
  t494 = extract<47:40>(v5677)
  t495 = extract<39:32>(v5677)
  t496 = extract<31:24>(v5677)
  t497 = extract<23:16>(v5677)
  t498 = extract<15:8>(v5677)
  t499 = extract<31:0>(v6173)
  t500 = (v6175 & 0xe69043d)
  t501 = (v6178 + v6178)
  t502 = extract<31:0>((v6173 + v6195))
  t503 = (v6197 & 0x7fffffff)
  t504 = -(v6186)
  t505 = (v6210 + extract<31:0>(v6173))
  t506 = (v6219 + 0x4e69043d)
  t507 = (v6228 & 0x7fffffff)
  t508 = (extract<31:0>(v6256) & 0x4eaab945)
  t509 = (v6202 - 0x4e69043d)
  t510 = (v6237 - v6202)
  t511 = (extract<31:0>(v6247) + extract<31:0>(v6286))
  t512 = extract<31:0>((v6306 + v6314))
  t513 = (v6316 - v6263)
  t514 = (v6321 - extract<31:0>(v6303))
  t515 = (v6316 & 0x7fffffff)
  t516 = (v6330 & 0x7fffffff)
  t517 = (v6305 & 0x7fffffff)
  t518 = (v6357 - 0x67555ca2)
  t519 = (v6365 - v6357)
  t520 = (v6263 + extract<31:0>(v6303))
  t521 = -(v6425)
  t522 = (v6434 & 0x7fffffff)
  t523 = (((((v6400 == 1) ? 0x1 : 0x0) | (((v6280 == 1) ? 0x1 : 0x0) & ((v6387 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6375)) - ((((((~(v6297) & ~(v6301)) == 1) ? 0x1 : 0x0) & ((v6448 == 1) ? 0x1 : 0x0)) | (((~(v6417) & ~(v6421)) == 1) ? 0x1 : 0x0)) + zext<?>(v6474)))
  t524 = zext<?>(v6503)
  t525 = extract<63:56>(v6799)
  t526 = extract<55:48>(v6799)
  t527 = extract<47:40>(v6799)
  t528 = extract<39:32>(v6799)
  t529 = extract<31:24>(v6799)
  t530 = extract<23:16>(v6799)
  t531 = extract<15:8>(v6799)
  t532 = extract<63:56>(v6919)
  t533 = extract<55:48>(v6919)
  t534 = extract<47:40>(v6919)
  t535 = extract<39:32>(v6919)
  t536 = extract<31:24>(v6919)
  t537 = extract<23:16>(v6919)
  t538 = extract<15:8>(v6919)
  t539 = extract<31:0>((v6940 + v6938))
  t540 = (v6942 & 0x1fffffff)
  t541 = (v6947 - 0x1ffffffe)
  t542 = (extract<31:0>(v6957) + extract<31:0>(v6979))
  t543 = (0x1fffffff + v6981)
  t544 = (v6981 & 0x1fffffff)
  t545 = ~(v6990)
  t546 = (v7038 & 0x1fffffff)
  t547 = (((((v7046 == 0) ? 0x1 : 0x0) | (((v6973 == 1) ? 0x1 : 0x0) & ((v7027 == 1) ? 0x1 : 0x0))) + extract<7:0>(v7015)) - 0x1)
  t548 = zext<?>(v7081)
  t549 = (extract<31:0>(v7184) & 0x9e51b)
  t550 = (v7168 - v7152)
  t551 = (extract<31:0>(v7177) + zext<?>(v7201))
  t552 = (v7168 - v7216)
  t553 = (v7207 - (v7191 + zext<?>(v7225)))
  t554 = (v7231 + 0x4f28d)
  t555 = extract<63:56>(v7292)
  t556 = extract<55:48>(v7292)
  t557 = extract<47:40>(v7292)
  t558 = extract<39:32>(v7292)
  t559 = extract<31:24>(v7292)
  t560 = extract<23:16>(v7292)
  t561 = extract<15:8>(v7292)
  t562 = extract<63:56>(v7794)
  t563 = extract<55:48>(v7794)
  t564 = extract<47:40>(v7794)
  t565 = extract<39:32>(v7794)
  t566 = extract<31:24>(v7794)
  t567 = extract<23:16>(v7794)
  t568 = extract<15:8>(v7794)
  t569 = extract<63:56>(v7846)
  t570 = extract<55:48>(v7846)
  t571 = extract<47:40>(v7846)
  t572 = extract<39:32>(v7846)
  t573 = extract<31:24>(v7846)
  t574 = extract<23:16>(v7846)
  t575 = extract<15:8>(v7846)
  t576 = extract<63:56>(v7859)
  t577 = extract<55:48>(v7859)
  t578 = extract<47:40>(v7859)
  t579 = extract<39:32>(v7859)
  t580 = extract<31:24>(v7859)
  t581 = extract<23:16>(v7859)
  t582 = extract<15:8>(v7859)
  t583 = extract<63:56>(v7125)
  t584 = extract<55:48>(v7125)
  t585 = extract<47:40>(v7125)
  t586 = extract<39:32>(v7125)
  t587 = extract<31:24>(v7125)
  t588 = extract<23:16>(v7125)
  t589 = extract<15:8>(v7125)
  t590 = extract<63:56>(v8039)
  t591 = extract<55:48>(v8039)
  t592 = extract<47:40>(v8039)
  t593 = extract<39:32>(v8039)
  t594 = extract<31:24>(v8039)
  t595 = extract<23:16>(v8039)
  t596 = extract<15:8>(v8039)
  t597 = extract<63:56>(v8118)
  t598 = extract<55:48>(v8118)
  t599 = extract<47:40>(v8118)
  t600 = extract<39:32>(v8118)
  t601 = extract<31:24>(v8118)
  t602 = extract<23:16>(v8118)
  t603 = extract<15:8>(v8118)
  t604 = extract<63:56>(v8422)
  t605 = extract<55:48>(v8422)
  t606 = extract<47:40>(v8422)
  t607 = extract<39:32>(v8422)
  t608 = extract<31:24>(v8422)
  t609 = extract<23:16>(v8422)
  t610 = extract<15:8>(v8422)
  t611 = extract<63:56>(v8430)
  t612 = extract<55:48>(v8430)
  t613 = extract<47:40>(v8430)
  t614 = extract<39:32>(v8430)
  t615 = extract<31:24>(v8430)
  t616 = extract<23:16>(v8430)
  t617 = extract<15:8>(v8430)
  t618 = extract<63:56>(v8462)
  t619 = extract<55:48>(v8462)
  t620 = extract<47:40>(v8462)
  t621 = extract<39:32>(v8462)
  t622 = extract<31:24>(v8462)
  t623 = extract<23:16>(v8462)
  t624 = extract<15:8>(v8462)
  t625 = extract<63:56>(v8460)
  t626 = extract<55:48>(v8460)
  t627 = extract<47:40>(v8460)
  t628 = extract<39:32>(v8460)
  t629 = extract<31:24>(v8460)
  t630 = extract<23:16>(v8460)
  t631 = extract<15:8>(v8460)
  t632 = extract<7:0>(v8642)
  t633 = (0x2 * extract<7:0>(v8642))
  t634 = (0x3 * extract<7:0>(v8642))
  t635 = (0x4 * extract<7:0>(v8642))
  t636 = (0x5 * extract<7:0>(v8642))
  t637 = (0x6 * extract<7:0>(v8642))
  t638 = (0x7 * extract<7:0>(v8642))
  t639 = (0x8 * extract<7:0>(v8642))
  t640 = (0x9 * extract<7:0>(v8642))
  t641 = (0xa * extract<7:0>(v8642))
  t642 = (0xb * extract<7:0>(v8642))
  t643 = (0xc * extract<7:0>(v8642))
  t644 = (0xd * extract<7:0>(v8642))
  t645 = (0xe * extract<7:0>(v8642))
  t646 = (0xf * extract<7:0>(v8642))
  t647 = (0x10 * extract<7:0>(v8642))
  t648 = (0x11 * extract<7:0>(v8642))
  t649 = (0x12 * extract<7:0>(v8642))
  t650 = (0x13 * extract<7:0>(v8642))
  t651 = (0x14 * extract<7:0>(v8642))
  t652 = (0x15 * extract<7:0>(v8642))
  t653 = (0x16 * extract<7:0>(v8642))
  t654 = (0x17 * extract<7:0>(v8642))
  t655 = (0x18 * extract<7:0>(v8642))
  t656 = (0x19 * extract<7:0>(v8642))
  t657 = (0x1a * extract<7:0>(v8642))
  t658 = (0x1b * extract<7:0>(v8642))
  t659 = (0x1c * extract<7:0>(v8642))
  t660 = (0x1d * extract<7:0>(v8642))
  t661 = (0x1e * extract<7:0>(v8642))
  t662 = (0x1f * extract<7:0>(v8642))
  t663 = (0x20 * extract<7:0>(v8642))
  t664 = (0x21 * extract<7:0>(v8642))
  t665 = (0x22 * extract<7:0>(v8642))
  t666 = (0x23 * extract<7:0>(v8642))
  t667 = (0x24 * extract<7:0>(v8642))
  t668 = (0x25 * extract<7:0>(v8642))
  t669 = (0x26 * extract<7:0>(v8642))
  t670 = (0x27 * extract<7:0>(v8642))
  t671 = (0x28 * extract<7:0>(v8642))
  t672 = (0x29 * extract<7:0>(v8642))
  t673 = (0x2a * extract<7:0>(v8642))
  t674 = (0x2b * extract<7:0>(v8642))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425df58b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a1084c: mov rbp, rsp
    rbp = v2770;

    // 0x140a10856: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140a10861: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140a10869: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140a10888: mov rdx, rsi
    rdx = v2820;

    // 0x140a108a8: mov rdx, rdi
    rdx = v2807;

    // 0x140a108b2: mov rax, r9
    rax = v2867;

    // 0x140a108cf: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x140a108e5: mov r9, rdx
    r9 = v2857;

    // 0x140a108e8: setb bl
    rbx = t1;

    // 0x140a108ee: or bl, al
    rbx = t1;

    // 0x140a108f3: imul r8, rdi
    r8 = v2840;

    // 0x140a108fd: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140a10912: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140a1091b: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x140a10927: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140a10936: mov r14, qword ptr [r12 + 0xe8]
    r14 = v2051;

    // 0x140a1093e: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140a1094d: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140a10959: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x140a10961: mov rbx, qword ptr [r12 + 0x150]
    rbx = v2403;

    // 0x140a1096d: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x140a10975: mov r13, qword ptr [r12 + 0x170]
    r13 = v2049;

    // 0x140a109a3: mov r12, rsi
    r12 = v2820;

    // 0x140a109b6: imul r13, rdi
    r13 = v3140;

    // 0x140a109db: mov r12, rsi
    r12 = v2820;

    // 0x140a109ee: imul r13, rdi
    r13 = v3202;

    // 0x140a10a13: mov r12, rsi
    r12 = v2820;

    // 0x140a10a26: imul r13, rdi
    r13 = v3264;

    // 0x140a10a4b: mov r12, rsi
    r12 = v2820;

    // 0x140a10a5e: imul r13, rdi
    r13 = v3326;

    // 0x140a10a83: mov r15, rsi
    r15 = v2820;

    // 0x140a10a96: imul r12, rdi
    r12 = v3388;

    // 0x140a10abb: mov rbx, rsi
    rbx = v2820;

    // 0x140a10ace: imul r15, rdi
    r15 = v3450;

    // 0x140a10ae2: mov rax, qword ptr [rbp - 0x30]
    rax = v3067;

    // 0x140a10b07: imul r11, rdi
    r11 = v3512;

    // 0x140a10b25: mov rax, r10
    rax = v2805;

    // 0x140a10b4e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2998;

    // 0x140a10b59: sub rdi, rsi
    rdi = t2;

    // 0x140a10b60: mov rdx, rcx
    rdx = v3578;

    // 0x140a10b63: mov rcx, qword ptr [rdi + rsi]
    rcx = v3535;

    // 0x140a10b74: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3024;

    // 0x140a10b7b: mov r11, r10
    r11 = v3622;

    // 0x140a10b98: mov rsi, r9
    rsi = v2935;

    // 0x140a10bab: mov r12, qword ptr [rbp - 0x38]
    r12 = v2899;

    // 0x140a10bb3: add r15, rdi
    r15 = v3655;

    // 0x140a10bd3: mov r9, qword ptr [rbp - 0x10]
    r9 = v2867;

    // 0x140a10beb: sub rdi, r11
    rdi = v3738;

    // 0x140a10bfe: add r15, r11
    r15 = v3764;

    // 0x140a10c09: add r15, rbx
    r15 = v3772;

    // 0x140a10c38: mov r15, r12
    r15 = v3682;

    // 0x140a10c4c: add r11, rdi
    r11 = v3816;

    // 0x140a10c5f: add rdi, rbx
    rdi = v3823;

    // 0x140a10c66: add rdi, r11
    rdi = v3895;

    // 0x140a10c8a: add rax, r8
    rax = v3935;

    // 0x140a10c9b: mov r10, qword ptr [rbp - 0x70]
    r10 = v3011;

    // 0x140a10c9f: mov r11, r10
    r11 = v3968;

    // 0x140a10ca2: xor r11, rdi
    r11 = t3;

    // 0x140a10ca5: imul r11, rdi
    r11 = t4;

    // 0x140a10ca9: mov rcx, r11
    rcx = v3979;

    // 0x140a10cac: shr rcx, 0x3c
    rcx = t5;

    // 0x140a10cb0: mov r8, r11
    r8 = v3979;

    // 0x140a10cb3: shr r8, 0x20
    r8 = t6;

    // 0x140a10cb7: shr r8, cl
    r8 = t7;

    // 0x140a10cc4: mov r12, r10
    r12 = v3968;

    // 0x140a10cc7: xor r12, rbx
    r12 = t8;

    // 0x140a10cca: imul r12, rbx
    r12 = t9;

    // 0x140a10cce: mov rcx, r12
    rcx = v4019;

    // 0x140a10cd1: shr rcx, 0x3c
    rcx = t10;

    // 0x140a10cd5: mov rax, r12
    rax = v4019;

    // 0x140a10cd8: shr rax, 0x20
    rax = t11;

    // 0x140a10cdc: shr rax, cl
    rax = t12;

    // 0x140a10cdf: xor r8, r11
    r8 = t13;

    // 0x140a10ce2: imul r8, rdi
    r8 = t14;

    // 0x140a10ce6: xor rax, r12
    rax = t15;

    // 0x140a10ce9: imul rax, rbx
    rax = t16;

    // 0x140a10cf7: mov rbx, r10
    rbx = v3968;

    // 0x140a10cfa: xor rbx, r11
    rbx = t17;

    // 0x140a10cfd: imul rbx, r11
    rbx = t18;

    // 0x140a10d01: mov rcx, rbx
    rcx = v4081;

    // 0x140a10d04: shr rcx, 0x3c
    rcx = t19;

    // 0x140a10d08: mov rdi, rbx
    rdi = v4081;

    // 0x140a10d0b: shr rdi, 0x20
    rdi = t20;

    // 0x140a10d0f: shr rdi, cl
    rdi = t21;

    // 0x140a10d12: xor rdi, rbx
    rdi = t22;

    // 0x140a10d15: imul rdi, r11
    rdi = t23;

    // 0x140a10d19: xor rdi, r8
    rdi = t24;

    // 0x140a10d26: mov rbx, r10
    rbx = v3968;

    // 0x140a10d29: xor rbx, r11
    rbx = t25;

    // 0x140a10d2c: imul rbx, r11
    rbx = t26;

    // 0x140a10d30: mov rcx, rbx
    rcx = v4139;

    // 0x140a10d33: shr rcx, 0x3c
    rcx = t27;

    // 0x140a10d37: mov r12, rbx
    r12 = v4139;

    // 0x140a10d3a: shr r12, 0x20
    r12 = t28;

    // 0x140a10d3e: shr r12, cl
    r12 = t29;

    // 0x140a10d4b: xor rcx, rdi
    rcx = t30;

    // 0x140a10d4e: xor r12, rbx
    r12 = t31;

    // 0x140a10d51: imul r12, r11
    r12 = t32;

    // 0x140a10d55: xor r12, r8
    r12 = t33;

    // 0x140a10d62: xor r11, r12
    r11 = t34;

    // 0x140a10d65: xor rax, r8
    rax = t35;

    // 0x140a10d79: add rdi, rax
    rdi = t36;

    // 0x140a10d7e: or r11, rcx
    r11 = t37;

    // 0x140a10d81: sete bl
    rbx = t38;

    // 0x140a10d8e: mov r12, r10
    r12 = v3968;

    // 0x140a10d91: xor r12, r11
    r12 = t39;

    // 0x140a10d94: imul r12, r11
    r12 = t40;

    // 0x140a10d98: mov rcx, r12
    rcx = v4259;

    // 0x140a10d9b: shr rcx, 0x3c
    rcx = t41;

    // 0x140a10d9f: mov r13, r12
    r13 = v4259;

    // 0x140a10da2: shr r13, 0x20
    r13 = t42;

    // 0x140a10da6: shr r13, cl
    r13 = t43;

    // 0x140a10da9: xor r13, r12
    r13 = t44;

    // 0x140a10dac: imul r13, r11
    r13 = t45;

    // 0x140a10db0: xor r13, r8
    r13 = t46;

    // 0x140a10dc5: sete al
    rax = t47;

    // 0x140a10dc8: and eax, ebx
    rax = t48;

    // 0x140a10dca: mov rdx, rax
    rdx = v4321;

    // 0x140a10dde: mov r12, r14
    r12 = v3037;

    // 0x140a10de1: xor r12, rbx
    r12 = t49;

    // 0x140a10de4: imul r12, rbx
    r12 = t50;

    // 0x140a10de8: mov rcx, r12
    rcx = v4352;

    // 0x140a10deb: shr rcx, 0x3c
    rcx = t51;

    // 0x140a10def: mov r11, r12
    r11 = v4352;

    // 0x140a10df2: shr r11, 0x20
    r11 = t52;

    // 0x140a10df6: shr r11, cl
    r11 = t53;

    // 0x140a10e03: mov r8, r14
    r8 = v3037;

    // 0x140a10e06: xor r8, r13
    r8 = t54;

    // 0x140a10e09: imul r8, r13
    r8 = t55;

    // 0x140a10e0d: mov rcx, r8
    rcx = v4392;

    // 0x140a10e10: shr rcx, 0x3c
    rcx = t56;

    // 0x140a10e14: mov rax, r8
    rax = v4392;

    // 0x140a10e17: shr rax, 0x20
    rax = t57;

    // 0x140a10e1b: shr rax, cl
    rax = t58;

    // 0x140a10e1e: xor r11, r12
    r11 = t59;

    // 0x140a10e21: imul r11, rbx
    r11 = t60;

    // 0x140a10e25: xor rax, r8
    rax = t61;

    // 0x140a10e28: imul rax, r13
    rax = t62;

    // 0x140a10e2c: xor r11, rax
    r11 = t63;

    // 0x140a10e39: xor rbx, r11
    rbx = t64;

    // 0x140a10e46: mov r11, r14
    r11 = v3037;

    // 0x140a10e49: xor r11, r8
    r11 = t65;

    // 0x140a10e4c: imul r11, r8
    r11 = t66;

    // 0x140a10e50: mov rcx, r11
    rcx = v4470;

    // 0x140a10e53: shr rcx, 0x3c
    rcx = t67;

    // 0x140a10e57: mov r12, r11
    r12 = v4470;

    // 0x140a10e5a: shr r12, 0x20
    r12 = t68;

    // 0x140a10e5e: shr r12, cl
    r12 = t69;

    // 0x140a10e61: xor r12, r11
    r12 = t70;

    // 0x140a10e64: imul r12, r8
    r12 = t71;

    // 0x140a10e68: xor r12, rax
    r12 = t72;

    // 0x140a10e75: xor rcx, r12
    rcx = t73;

    // 0x140a10e78: imul rdi, rdx
    rdi = t74;

    // 0x140a10e7e: mov rsi, r15
    rsi = v3847;

    // 0x140a10e91: sub r11, rdi
    r11 = t75;

    // 0x140a10e98: or rcx, rbx
    rcx = t76;

    // 0x140a10e9b: sete bl
    rbx = t77;

    // 0x140a10ea8: mov r12, r14
    r12 = v3037;

    // 0x140a10eab: xor r12, r8
    r12 = t78;

    // 0x140a10eae: imul r12, r8
    r12 = t79;

    // 0x140a10eb2: mov rcx, r12
    rcx = v4586;

    // 0x140a10eb5: shr rcx, 0x3c
    rcx = t80;

    // 0x140a10eb9: mov r13, r12
    r13 = v4586;

    // 0x140a10ebc: shr r13, 0x20
    r13 = t81;

    // 0x140a10ec0: shr r13, cl
    r13 = t82;

    // 0x140a10ec3: xor r13, r12
    r13 = t83;

    // 0x140a10ec6: imul r13, r8
    r13 = t84;

    // 0x140a10ecd: xor r13, rax
    r13 = t85;

    // 0x140a10edf: sete dl
    rdx = t86;

    // 0x140a10eec: xor r14, r8
    r14 = t87;

    // 0x140a10eef: imul r14, r8
    r14 = t88;

    // 0x140a10ef3: mov rcx, r14
    rcx = v4668;

    // 0x140a10ef6: shr rcx, 0x3c
    rcx = t89;

    // 0x140a10efa: mov rbx, r14
    rbx = v4668;

    // 0x140a10efd: shr rbx, 0x20
    rbx = t90;

    // 0x140a10f01: shr rbx, cl
    rbx = t91;

    // 0x140a10f0e: xor rbx, r14
    rbx = t92;

    // 0x140a10f11: imul rbx, r8
    rbx = t93;

    // 0x140a10f15: xor rbx, rax
    rbx = t94;

    // 0x140a10f18: add r11, rdi
    r11 = v4526;

    // 0x140a10f1b: sub rbx, r11
    rbx = t95;

    // 0x140a10f28: add r15, rbx
    r15 = t96;

    // 0x140a10f2f: add r15, r11
    r15 = v4735;

    // 0x140a10f3c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2998;

    // 0x140a10f40: mov rax, rdx
    rax = v4775;

    // 0x140a10f43: xor rax, rdi
    rax = t97;

    // 0x140a10f46: imul rax, rdi
    rax = t98;

    // 0x140a10f4a: mov rcx, rax
    rcx = v4786;

    // 0x140a10f4d: shr rcx, 0x3c
    rcx = t99;

    // 0x140a10f51: mov r9, rax
    r9 = v4786;

    // 0x140a10f54: shr r9, 0x20
    r9 = t100;

    // 0x140a10f58: shr r9, cl
    r9 = t101;

    // 0x140a10f5b: xor r9, rax
    r9 = t102;

    // 0x140a10f68: mov r11, rdx
    r11 = v4775;

    // 0x140a10f6b: xor r11, rax
    r11 = t103;

    // 0x140a10f6e: imul r11, rax
    r11 = t104;

    // 0x140a10f72: mov rcx, r11
    rcx = v4833;

    // 0x140a10f75: shr rcx, 0x3c
    rcx = t105;

    // 0x140a10f79: mov r8, r11
    r8 = v4833;

    // 0x140a10f7c: shr r8, 0x20
    r8 = t106;

    // 0x140a10f80: shr r8, cl
    r8 = t107;

    // 0x140a10f83: imul r9, rdi
    r9 = t108;

    // 0x140a10f87: xor r8, r11
    r8 = t109;

    // 0x140a10f8a: imul r8, rax
    r8 = t110;

    // 0x140a10f8e: xor r8, r9
    r8 = t111;

    // 0x140a10f9b: mov rdi, rdx
    rdi = v4775;

    // 0x140a10f9e: xor rdi, rax
    rdi = t112;

    // 0x140a10fa1: imul rdi, rax
    rdi = t113;

    // 0x140a10fa5: mov rcx, rdi
    rcx = v4895;

    // 0x140a10fa8: shr rcx, 0x3c
    rcx = t114;

    // 0x140a10fac: mov r11, rdi
    r11 = v4895;

    // 0x140a10faf: shr r11, 0x20
    r11 = t115;

    // 0x140a10fb3: shr r11, cl
    r11 = t116;

    // 0x140a10fc0: xor rcx, r8
    rcx = t117;

    // 0x140a10fc3: xor r11, rdi
    r11 = t118;

    // 0x140a10fc6: imul r11, rax
    r11 = t119;

    // 0x140a10fca: xor r11, r9
    r11 = t120;

    // 0x140a10fd7: xor r8, r11
    r8 = t121;

    // 0x140a10fda: or r8, rcx
    r8 = t122;

    // 0x140a10fe7: mov rdi, rdx
    rdi = v4775;

    // 0x140a10fea: mov rsi, rdx
    rsi = v4775;

    // 0x140a10fed: xor rdi, rax
    rdi = t123;

    // 0x140a10ff0: imul rdi, rax
    rdi = t124;

    // 0x140a10ff4: mov rcx, rdi
    rcx = v4980;

    // 0x140a10ff7: shr rcx, 0x3c
    rcx = t125;

    // 0x140a10ffb: mov r11, rdi
    r11 = v4980;

    // 0x140a10ffe: shr r11, 0x20
    r11 = t126;

    // 0x140a11002: shr r11, cl
    r11 = t127;

    // 0x140a11005: xor r11, rdi
    r11 = t128;

    // 0x140a11008: imul r11, rax
    r11 = t129;

    // 0x140a1100c: xor r11, r9
    r11 = t130;

    // 0x140a11019: xor rax, r11
    rax = t131;

    // 0x140a1101c: mov r14, qword ptr [rbp - 0x18]
    r14 = v3662;

    // 0x140a11023: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2867;

    // 0x140a11033: sub rdi, r15
    rdi = t132;

    // 0x140a11041: or rax, r8
    rax = t133;

    // 0x140a1104a: sete r13b
    r13 = t134;

    // 0x140a1105b: mov rdx, rsi
    rdx = v4971;

    // 0x140a1105e: xor rdx, rax
    rdx = t135;

    // 0x140a11061: imul rdx, rax
    rdx = t136;

    // 0x140a11065: mov rcx, rdx
    rcx = v5105;

    // 0x140a11068: shr rcx, 0x3c
    rcx = t137;

    // 0x140a1106c: mov r8, rdx
    r8 = v5105;

    // 0x140a1106f: shr r8, 0x20
    r8 = t138;

    // 0x140a11073: shr r8, cl
    r8 = t139;

    // 0x140a11076: xor r8, rdx
    r8 = t140;

    // 0x140a11079: imul r8, rax
    r8 = t141;

    // 0x140a1107d: xor r8, r9
    r8 = t142;

    // 0x140a11080: sub r8, r15
    r8 = t143;

    // 0x140a11083: sub r8, rdi
    r8 = v5152;

    // 0x140a11090: mov r11, r10
    r11 = v3968;

    // 0x140a11093: xor r11, rax
    r11 = t144;

    // 0x140a11096: imul r11, rax
    r11 = t145;

    // 0x140a1109a: mov rcx, r11
    rcx = v5179;

    // 0x140a1109d: shr rcx, 0x3c
    rcx = t146;

    // 0x140a110a1: mov r9, r11
    r9 = v5179;

    // 0x140a110a4: shr r9, 0x20
    r9 = t147;

    // 0x140a110a8: shr r9, cl
    r9 = t148;

    // 0x140a110b5: add rsi, r8
    rsi = t149;

    // 0x140a110b8: xor r9, r11
    r9 = t150;

    // 0x140a110bb: imul r9, rax
    r9 = t151;

    // 0x140a110c9: mov r11, r10
    r11 = v3968;

    // 0x140a110cc: xor r11, rax
    r11 = t152;

    // 0x140a110cf: imul r11, rax
    r11 = t153;

    // 0x140a110d3: mov rcx, r11
    rcx = v5240;

    // 0x140a110d6: shr rcx, 0x3c
    rcx = t154;

    // 0x140a110da: mov r8, r11
    r8 = v5240;

    // 0x140a110dd: shr r8, 0x20
    r8 = t155;

    // 0x140a110e1: shr r8, cl
    r8 = t156;

    // 0x140a110e4: xor r8, r11
    r8 = t157;

    // 0x140a110e7: imul r8, rax
    r8 = t158;

    // 0x140a110eb: xor r9, r8
    r9 = t159;

    // 0x140a110f8: mov r11, r10
    r11 = v3968;

    // 0x140a110fb: xor r11, rax
    r11 = t160;

    // 0x140a110fe: imul r11, rax
    r11 = t161;

    // 0x140a11102: mov rcx, r11
    rcx = v5298;

    // 0x140a11105: shr rcx, 0x3c
    rcx = t162;

    // 0x140a11109: mov r12, r11
    r12 = v5298;

    // 0x140a1110c: shr r12, 0x20
    r12 = t163;

    // 0x140a11110: shr r12, cl
    r12 = t164;

    // 0x140a1111d: xor rcx, r9
    rcx = t165;

    // 0x140a11120: xor r12, r11
    r12 = t166;

    // 0x140a11123: imul r12, rax
    r12 = t167;

    // 0x140a11127: xor r12, r8
    r12 = t168;

    // 0x140a11134: xor rbx, r12
    rbx = t169;

    // 0x140a11137: or rbx, rcx
    rbx = t170;

    // 0x140a11144: mov r9, r10
    r9 = v3968;

    // 0x140a11147: xor r9, rax
    r9 = t171;

    // 0x140a1114a: imul r9, rax
    r9 = t172;

    // 0x140a1114e: mov rcx, r9
    rcx = v5381;

    // 0x140a11151: shr rcx, 0x3c
    rcx = t173;

    // 0x140a11155: mov r11, r9
    r11 = v5381;

    // 0x140a11158: shr r11, 0x20
    r11 = t174;

    // 0x140a1115c: shr r11, cl
    r11 = t175;

    // 0x140a1115f: xor r11, r9
    r11 = t176;

    // 0x140a11162: imul r11, rax
    r11 = t177;

    // 0x140a11166: xor r11, r8
    r11 = t178;

    // 0x140a11173: xor rax, r11
    rax = t179;

    // 0x140a1117e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3609;

    // 0x140a1118b: add r9, r15
    r9 = v4765;

    // 0x140a11198: sub r11, r9
    r11 = t180;

    // 0x140a111a8: or rax, rbx
    rax = t181;

    // 0x140a111ab: sete cl
    rcx = t182;

    // 0x140a111ae: mov r12, rcx
    r12 = v5514;

    // 0x140a111bb: xor r10, rax
    r10 = t183;

    // 0x140a111be: imul r10, rax
    r10 = t184;

    // 0x140a111c2: mov rcx, r10
    rcx = v5527;

    // 0x140a111c5: shr rcx, 0x3c
    rcx = t185;

    // 0x140a111c9: mov r14, r10
    r14 = v5527;

    // 0x140a111cc: shr r14, 0x20
    r14 = t186;

    // 0x140a111d0: shr r14, cl
    r14 = t187;

    // 0x140a111d6: xor r14, r10
    r14 = t188;

    // 0x140a111d9: imul r14, rax
    r14 = t189;

    // 0x140a111dd: xor r14, r8
    r14 = t190;

    // 0x140a111e7: mov rax, r14
    rax = v5574;

    // 0x140a111ea: sub rax, r15
    rax = t191;

    // 0x140a111ed: sub rax, rdi
    rax = v5594;

    // 0x140a111f0: sub rax, rsi
    rax = v5602;

    // 0x140a111f3: sub rax, r11
    rax = v5610;

    // 0x140a11200: add rcx, rax
    rcx = t192;

    // 0x140a11203: add r9, qword ptr [rbp - 0xb0]
    r9 = t193;

    // 0x140a1120a: add r9, r11
    r9 = v5636;

    // 0x140a11217: add rax, r9
    rax = t194;

    // 0x140a11225: add rax, rcx
    rax = v5654;

    // 0x140a1122f: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3039;

    // 0x140a11236: mov rsi, rdi
    rsi = v5696;

    // 0x140a11247: mov rax, rsi
    rax = v5700;

    // 0x140a1124d: mov rcx, rax
    rcx = v5711;

    // 0x140a11262: mov rdx, rdi
    rdx = v5696;

    // 0x140a1127c: add rax, rcx
    rax = v5716;

    // 0x140a1128e: add rsi, rsi
    rsi = v5789;

    // 0x140a1129b: lea rcx, [rax + rdi]
    rcx = v5804;

    // 0x140a1129f: mov r8, rcx
    r8 = v5806;

    // 0x140a112a2: sub rcx, rsi
    rcx = v5806;

    // 0x140a112a8: mov rsi, rax
    rsi = v5771;

    // 0x140a112ec: mov r10, qword ptr [rbp - 0x18]
    r10 = v3662;

    // 0x140a112fd: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3543;

    // 0x140a1130a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4699;

    // 0x140a1130e: or rdx, qword ptr [rbp - 0x30]
    rdx = v4534;

    // 0x140a11312: mov r9, qword ptr [rbp - 0x48]
    r9 = v2912;

    // 0x140a11316: sub r9, rsi
    r9 = t195;

    // 0x140a11319: mov rax, r9
    rax = v5967;

    // 0x140a11320: mov r15, rdx
    r15 = v5958;

    // 0x140a11327: mov rdx, rdi
    rdx = v5948;

    // 0x140a1132d: add rsi, rax
    rsi = v5918;

    // 0x140a11330: or r13, qword ptr [rbp - 0x60]
    r13 = v5059;

    // 0x140a11338: sub rdx, rax
    rdx = v5996;

    // 0x140a1133f: mov r8, qword ptr [rbp - 0x28]
    r8 = v3052;

    // 0x140a11343: sub r8, rsi
    r8 = t196;

    // 0x140a11346: add rsi, rdx
    rsi = v6004;

    // 0x140a11349: sub r8, rdx
    r8 = v6044;

    // 0x140a1134c: add rdx, rax
    rdx = v5977;

    // 0x140a1134f: sub r9, rdx
    r9 = v5967;

    // 0x140a11357: add rsi, r8
    rsi = v6052;

    // 0x140a1135a: sub r9, r8
    r9 = v6076;

    // 0x140a11361: add r9, rsi
    r9 = v6088;

    // 0x140a11388: mov rax, qword ptr [rbp - 0x50]
    rax = v2972;

    // 0x140a1138c: lea rsi, [r10 + rax]
    rsi = t197;

    // 0x140a11398: mov r15, qword ptr [rbp - 0x70]
    r15 = v3011;

    // 0x140a1139c: mov eax, r15d
    rax = t198;

    // 0x140a1139f: and eax, 0xe69043d
    rax = t199;

    // 0x140a113a4: add eax, eax
    rax = t200;

    // 0x140a113ac: lea r12d, [r15 + r8]
    r12 = t201;

    // 0x140a113b5: and r12d, edx
    r12 = t202;

    // 0x140a113b8: neg eax
    rax = t203;

    // 0x140a113ba: add eax, r15d
    rax = t204;

    // 0x140a113bd: add eax, 0x4e69043d
    rax = t205;

    // 0x140a113c2: and eax, edx
    rax = t206;

    // 0x140a113c4: mov r11, r15
    r11 = v6173;

    // 0x140a113c7: shr r11, 0x1f
    r11 = t207;

    // 0x140a113cb: mov r9, r15
    r9 = v6173;

    // 0x140a113ce: shr r9, 0x1e
    r9 = t208;

    // 0x140a113d2: and r9d, 0x4eaab945
    r9 = t209;

    // 0x140a113de: setb bl
    rbx = t210;

    // 0x140a113e7: seta r8b
    r8 = t211;

    // 0x140a113eb: add r11d, ebx
    r11 = t212;

    // 0x140a113f4: lea r13d, [r11 + r12]
    r13 = t213;

    // 0x140a113f8: mov ecx, r13d
    rcx = t213;

    // 0x140a113fb: sub r13d, r9d
    r13 = t214;

    // 0x140a113fe: sub r13d, r8d
    r13 = t215;

    // 0x140a11401: mov edx, r13d
    rdx = t215;

    // 0x140a11404: shl r13, 0x1f
    r13 = t216;

    // 0x140a11408: or rax, r13
    rax = t217;

    // 0x140a11411: and ecx, r13d
    rcx = t218;

    // 0x140a11414: and edx, r13d
    rdx = t219;

    // 0x140a11417: mov r13, r15
    r13 = v6173;

    // 0x140a1141a: shr r13, 0x3e
    r13 = t220;

    // 0x140a11425: sete r11b
    r11 = t221;

    // 0x140a11429: and bl, r11b
    rbx = t222;

    // 0x140a1142f: setb r11b
    r11 = t223;

    // 0x140a11433: or r11b, bl
    r11 = t224;

    // 0x140a11438: seta cl
    rcx = t225;

    // 0x140a1143b: add r9d, r8d
    r9 = t226;

    // 0x140a1143e: neg r9d
    r9 = t227;

    // 0x140a11448: sete dl
    rdx = t228;

    // 0x140a1144b: add r11b, r13b
    r11 = t229;

    // 0x140a1144e: and r8b, dl
    r8 = t230;

    // 0x140a11451: or r8b, cl
    r8 = t231;

    // 0x140a11459: mov r13, r15
    r13 = v6173;

    // 0x140a1145c: sbb r11b, r8b
    r11 = t232;

    // 0x140a11469: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3947;

    // 0x140a1146d: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3795;

    // 0x140a11478: movzx ecx, r11b
    rcx = t233;

    // 0x140a1147c: shl rcx, 0x3e
    rcx = t234;

    // 0x140a1148a: and rax, rdx
    rax = t235;

    // 0x140a1148d: add rax, r10
    rax = t236;

    // 0x140a11490: add rax, rcx
    rax = t237;

    // 0x140a114a0: mov r15, qword ptr [rbp - 0x28]
    r15 = v6158;

    // 0x140a114a4: sub rax, r15
    rax = v6531;

    // 0x140a114a7: mov r12, qword ptr [rbp - 0x78]
    r12 = v6012;

    // 0x140a114af: sub rsi, r15
    rsi = v6156;

    // 0x140a114b2: sub rsi, rax
    rsi = v6565;

    // 0x140a114b5: add r15, r9
    r15 = v6541;

    // 0x140a114b8: add r15, rax
    r15 = v6581;

    // 0x140a114bb: mov r8, qword ptr [rbp - 0x88]
    r8 = v5556;

    // 0x140a114c2: or r8, qword ptr [rbp - 0x10]
    r8 = v5483;

    // 0x140a114ca: add r15, rsi
    r15 = v6589;

    // 0x140a114d8: mov rax, qword ptr [rbp - 0x30]
    rax = v4534;

    // 0x140a114dc: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5059;

    // 0x140a114e0: or rax, rbx
    rax = v6639;

    // 0x140a114e3: mov r14, qword ptr [rbp - 0x80]
    r14 = v5087;

    // 0x140a114e7: or rax, r14
    rax = v6648;

    // 0x140a114ea: or rax, r8
    rax = v6599;

    // 0x140a114ed: mov r11, qword ptr [rbp - 0x38]
    r11 = v4699;

    // 0x140a114f1: or rax, r11
    rax = v6664;

    // 0x140a114f8: add rax, r9
    rax = v6541;

    // 0x140a114ff: mov rax, qword ptr [rbp - 0x18]
    rax = v3662;

    // 0x140a11508: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2912;

    // 0x140a1150c: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2998;

    // 0x140a11510: sub rsi, rdx
    rsi = t238;

    // 0x140a11519: mov rcx, r11
    rcx = v6664;

    // 0x140a1151c: or rcx, rax
    rcx = v6721;

    // 0x140a1151f: imul rcx, rsi
    rcx = v6711;

    // 0x140a11523: sub rdi, rdx
    rdi = t239;

    // 0x140a11526: add rdx, rcx
    rdx = t240;

    // 0x140a11529: sub rdi, rcx
    rdi = t241;

    // 0x140a1152c: sub rsi, rcx
    rsi = t242;

    // 0x140a11533: add rdx, rdi
    rdx = v6749;

    // 0x140a11536: mov rcx, rsi
    rcx = v6765;

    // 0x140a11539: sub rcx, rdi
    rcx = v6785;

    // 0x140a11540: add rcx, rdx
    rcx = v6777;

    // 0x140a11547: or rax, rbx
    rax = v6721;

    // 0x140a1154a: or rax, r14
    rax = v6818;

    // 0x140a1154d: or rax, r8
    rax = v6825;

    // 0x140a1155a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3543;

    // 0x140a1158d: or rax, r11
    rax = v6832;

    // 0x140a11590: imul rsi, rax
    rsi = v6855;

    // 0x140a1159b: mov rcx, r13
    rcx = v6476;

    // 0x140a1159e: mov r8, qword ptr [rbp - 0x68]
    r8 = v3082;

    // 0x140a115a2: sub rcx, r8
    rcx = t243;

    // 0x140a115a5: imul rcx, rax
    rcx = v6907;

    // 0x140a115a9: add rcx, r8
    rcx = t244;

    // 0x140a115b5: mov r9, qword ptr [rbp - 0x50]
    r9 = v2972;

    // 0x140a115b9: lea ecx, [r9 + rsi]
    rcx = t245;

    // 0x140a115c2: and ecx, edx
    rcx = t246;

    // 0x140a115c4: mov rdi, r9
    rdi = v6940;

    // 0x140a115c7: shr rdi, 0x1d
    rdi = t247;

    // 0x140a115cf: setb bl
    rbx = t248;

    // 0x140a115d2: add edi, ebx
    rdi = t249;

    // 0x140a115d4: add edx, edi
    rdx = t250;

    // 0x140a115d6: mov rsi, rdx
    rsi = v6991;

    // 0x140a115d9: shl rsi, 0x1d
    rsi = t251;

    // 0x140a115dd: or rcx, rsi
    rcx = t252;

    // 0x140a115e0: shr r9, 0x3a
    r9 = t253;

    // 0x140a115ea: sete sil
    rsi = t254;

    // 0x140a115ee: and bl, sil
    rbx = t255;

    // 0x140a115f1: not edx
    rdx = t256;

    // 0x140a115f9: setne dl
    rdx = t257;

    // 0x140a115fc: or dl, bl
    rdx = t258;

    // 0x140a115fe: add dl, r9b
    rdx = t259;

    // 0x140a1160b: and rsi, rcx
    rsi = t260;

    // 0x140a1160e: dec dl
    rdx = t261;

    // 0x140a11610: movzx ecx, dl
    rcx = t262;

    // 0x140a11613: shl rcx, 0x3a
    rcx = t263;

    // 0x140a11617: or rsi, rcx
    rsi = t264;

    // 0x140a11624: imul rcx, rsi
    rcx = t265;

    // 0x140a11632: imul r15, rsi
    r15 = t266;

    // 0x140a11636: mov r11, qword ptr [rbp - 0x98]
    r11 = v3039;

    // 0x140a1163d: add r15, r11
    r15 = v7107;

    // 0x140a11640: imul r15, rax
    r15 = v7113;

    // 0x140a11644: add r15, rcx
    r15 = t267;

    // 0x140a11651: mov r9, r13
    r9 = v6476;

    // 0x140a11654: and rax, r13
    rax = t268;

    // 0x140a11657: add rax, rax
    rax = t269;

    // 0x140a11664: lea rsi, [rdx + r13]
    rsi = t270;

    // 0x140a11668: mov rdi, rsi
    rdi = v7154;

    // 0x140a1166b: sub rsi, rax
    rsi = t271;

    // 0x140a11678: and rdi, rax
    rdi = t272;

    // 0x140a1167b: mov rcx, r13
    rcx = v6476;

    // 0x140a1167e: shr rcx, 0x2a
    rcx = t273;

    // 0x140a11682: shr r9, 0x29
    r9 = t274;

    // 0x140a11686: and r9d, 0x9e51b
    r9 = t275;

    // 0x140a11690: adc ecx, 0
    rcx = t276;

    // 0x140a11693: and rsi, rax
    rsi = t277;

    // 0x140a11699: sbb ecx, r9d
    rcx = t278;

    // 0x140a1169c: add ecx, 0x4f28d
    rcx = t279;

    // 0x140a116a2: shl rcx, 0x2a
    rcx = t280;

    // 0x140a116a6: or rcx, rsi
    rcx = t281;

    // 0x140a116ae: mov rdi, r11
    rdi = v7111;

    // 0x140a116b4: mov rax, r11
    rax = v7111;

    // 0x140a116be: mov rdx, r8
    rdx = v6905;

    // 0x140a116c1: sub rdx, rcx
    rdx = t282;

    // 0x140a116c8: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5958;

    // 0x140a116d4: add rcx, rsi
    rcx = v7256;

    // 0x140a116de: mov r8, rdx
    r8 = v7336;

    // 0x140a116f0: add r8, rsi
    r8 = v7349;

    // 0x140a116fa: mov r10, r13
    r10 = v7372;

    // 0x140a11701: add r10, r8
    r10 = v7364;

    // 0x140a1177b: mov rdx, rsi
    rdx = v7402;

    // 0x140a11800: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x140a11807: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5677;

    // 0x140a11812: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v6108;

    // 0x140a1181e: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6610;

    // 0x140a11827: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6677;

    // 0x140a11830: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6799;

    // 0x140a11839: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6919;

    // 0x140a11845: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6884;

    // 0x140a1187a: sub r14, rcx
    r14 = t283;

    // 0x140a1187d: add r14, rax
    r14 = t284;

    // 0x140a11885: mov rax, qword ptr [rbp - 0xa8]
    rax = v2985;

    // 0x140a1188c: sub rax, rcx
    rax = t285;

    // 0x140a1188f: add rcx, r14
    rcx = v7328;

    // 0x140a11892: sub rax, r14
    rax = v7969;

    // 0x140a11895: add r14, qword ptr [rbp - 0x20]
    r14 = v7313;

    // 0x140a11899: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7292;

    // 0x140a1189d: sub rdx, r14
    rdx = v8001;

    // 0x140a118a0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5483;

    // 0x140a118a8: add rcx, rax
    rcx = v7977;

    // 0x140a118ab: sub rdx, rax
    rdx = v8003;

    // 0x140a118ae: mov r11, qword ptr [rbp - 0x88]
    r11 = v5556;

    // 0x140a118b9: add rdx, rcx
    rdx = v8017;

    // 0x140a118c4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x140a118cb: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4204;

    // 0x140a118d2: add rcx, rsi
    rcx = t286;

    // 0x140a118df: sub rax, rcx
    rax = t287;

    // 0x140a118e2: mov r8, qword ptr [rbp - 0x30]
    r8 = v4534;

    // 0x140a118ea: add rax, rcx
    rax = v8062;

    // 0x140a118f7: sub rcx, rax
    rcx = t288;

    // 0x140a11904: add rdx, rax
    rdx = t289;

    // 0x140a1190b: add rdx, rcx
    rdx = v8106;

    // 0x140a11920: add rax, qword ptr [rbp - 0xd0]
    rax = t290;

    // 0x140a11938: add rcx, rax
    rcx = v8153;

    // 0x140a1194d: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4321;

    // 0x140a11954: imul rax, rdx
    rax = t291;

    // 0x140a11962: imul rcx, rdx
    rcx = t292;

    // 0x140a11970: lea rdx, [rcx + rdi]
    rdx = t293;

    // 0x140a11978: sub rcx, rdx
    rcx = v8190;

    // 0x140a11985: add rsi, rcx
    rsi = t294;

    // 0x140a1198d: sub rcx, rsi
    rcx = v8202;

    // 0x140a1199a: add r8, rcx
    r8 = t295;

    // 0x140a119a2: sub rcx, r8
    rcx = v8224;

    // 0x140a119af: add r9, rcx
    r9 = t296;

    // 0x140a119b7: sub rcx, r9
    rcx = v8246;

    // 0x140a119c4: add r10, rcx
    r10 = t297;

    // 0x140a119cb: sub rcx, r10
    rcx = v8268;

    // 0x140a119ce: add rcx, rdi
    rcx = t298;

    // 0x140a119d5: add rax, qword ptr [rbp - 0xa0]
    rax = t299;

    // 0x140a119dc: add rax, rdx
    rax = v8310;

    // 0x140a119df: add rax, rsi
    rax = v8318;

    // 0x140a119e2: add rax, r8
    rax = v8326;

    // 0x140a119e5: add rax, r9
    rax = v8334;

    // 0x140a119e8: add rax, r10
    rax = v8342;

    // 0x140a119eb: add rax, rcx
    rax = v8350;

    // 0x140a119f8: add rcx, rax
    rcx = t300;

    // 0x140a119fb: add rcx, r13
    rcx = t301;

    // 0x140a11a05: pop rbp
    rbp = v2057;

    // 0x14040c97c: mov rsp, r12
    rsp = v7792;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7807;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7820;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7833;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7846;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7859;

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
    rax = v7125;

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
    rdx = v8039;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fa95: mov rsi, r8
    rsi = v8416;

    // 0x14008fa98: mov rax, rcx
    rax = v8410;

    // 0x14008fa9b: movabs r8, 0x34bbb8017659093c
    r8 = 0x34bbb8017659093c;

    // 0x14008faa5: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008faaf: mov r10, rdx
    r10 = v8466;

    // 0x14008fab2: imul r10, r9
    r10 = t302;

    // 0x14008fab6: mov rbx, r10
    rbx = v8554;

    // 0x14008fab9: shr rbx, 0x20
    rbx = t303;

    // 0x14008fabd: mov rcx, r10
    rcx = v8554;

    // 0x14008fac0: shr rcx, 0x3c
    rcx = t304;

    // 0x14008fac4: shr rbx, cl
    rbx = t305;

    // 0x14008fac7: xor rbx, r10
    rbx = t306;

    // 0x14008faca: imul rbx, r9
    rbx = t307;

    // 0x14008face: xor rbx, rdx
    rbx = t308;

    // 0x14008fad4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fae7: imul rax, rbx
    rax = t309;

    // 0x14008faf5: xor rdi, rdx
    rdi = t310;

    // 0x14008faf8: xor rdi, rax
    rdi = t311;

    // 0x14008fafb: imul rbx, r8
    rbx = t312;

    // 0x14008fb06: sub rax, rbx
    rax = t313;

    // 0x14008fb09: mov rcx, rdi
    rcx = v8629;

    // 0x14008fb0c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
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
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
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
    *(uint8_t*)0x7fff001fee97 = t328;
    *(uint8_t*)0x7fff001fee96 = t329;
    *(uint8_t*)0x7fff001fee95 = t330;
    *(uint8_t*)0x7fff001fee94 = t331;
    *(uint8_t*)0x7fff001fee93 = t332;
    *(uint8_t*)0x7fff001fee92 = t333;
    *(uint8_t*)0x7fff001fee91 = t334;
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
    *(uint8_t*)0x7fff001feecf = t335;
    *(uint8_t*)0x7fff001feece = t336;
    *(uint8_t*)0x7fff001feecd = t337;
    *(uint8_t*)0x7fff001feecc = t338;
    *(uint8_t*)0x7fff001feecb = t339;
    *(uint8_t*)0x7fff001feeca = t340;
    *(uint8_t*)0x7fff001feec9 = t341;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t363;
    *(uint8_t*)0x7fff001fef46 = t364;
    *(uint8_t*)0x7fff001fef45 = t365;
    *(uint8_t*)0x7fff001fef44 = t366;
    *(uint8_t*)0x7fff001fef43 = t367;
    *(uint8_t*)0x7fff001fef42 = t368;
    *(uint8_t*)0x7fff001fef41 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef97 = t377;
    *(uint8_t*)0x7fff001fef96 = t378;
    *(uint8_t*)0x7fff001fef95 = t379;
    *(uint8_t*)0x7fff001fef94 = t380;
    *(uint8_t*)0x7fff001fef93 = t381;
    *(uint8_t*)0x7fff001fef92 = t382;
    *(uint8_t*)0x7fff001fef91 = t383;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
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
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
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

    // 0x1404336d1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425df59c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425df5ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a1084b: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a1085a: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xfc;
    *(uint8_t*)0x7fff001fed86 = 0x4f;
    *(uint8_t*)0x7fff001fed85 = 0x39;
    *(uint8_t*)0x7fff001fed84 = 0xaa;
    *(uint8_t*)0x7fff001fed83 = 0x2f;
    *(uint8_t*)0x7fff001fed82 = 0x93;
    *(uint8_t*)0x7fff001fed81 = 0xbc;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x140a108ab: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8a19573846a345b6;

    // 0x140a108b5: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2867;

    // 0x140a108c5: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xd6d9c2a83dfa0da4;

    // 0x140a108cb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2899;

    // 0x140a108d4: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t398;
    *(uint8_t*)0x7fff001fedee = t399;
    *(uint8_t*)0x7fff001feded = t400;
    *(uint8_t*)0x7fff001fedec = t401;
    *(uint8_t*)0x7fff001fedeb = t402;
    *(uint8_t*)0x7fff001fedea = t403;
    *(uint8_t*)0x7fff001fede9 = t404;
    *(uint64_t*)0x7fff001fede8 = v2912;

    // 0x140a108e2: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0xd6d9c2a83dfa0da3;

    // 0x140a108eb: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140a10902: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t405;
    *(uint8_t*)0x7fff001fede6 = t406;
    *(uint8_t*)0x7fff001fede5 = t407;
    *(uint8_t*)0x7fff001fede4 = t408;
    *(uint8_t*)0x7fff001fede3 = t409;
    *(uint8_t*)0x7fff001fede2 = t410;
    *(uint8_t*)0x7fff001fede1 = t411;
    *(uint64_t*)0x7fff001fede0 = v2972;

    // 0x140a1090b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v2985;

    // 0x140a10917: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t412;
    *(uint8_t*)0x7fff001fedf6 = t413;
    *(uint8_t*)0x7fff001fedf5 = t414;
    *(uint8_t*)0x7fff001fedf4 = t415;
    *(uint8_t*)0x7fff001fedf3 = t416;
    *(uint8_t*)0x7fff001fedf2 = t417;
    *(uint8_t*)0x7fff001fedf1 = t418;
    *(uint64_t*)0x7fff001fedf0 = v2998;

    // 0x140a10923: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t419;
    *(uint8_t*)0x7fff001fedc6 = t420;
    *(uint8_t*)0x7fff001fedc5 = t421;
    *(uint8_t*)0x7fff001fedc4 = t422;
    *(uint8_t*)0x7fff001fedc3 = t423;
    *(uint8_t*)0x7fff001fedc2 = t424;
    *(uint8_t*)0x7fff001fedc1 = t425;
    *(uint64_t*)0x7fff001fedc0 = v3011;

    // 0x140a1092f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3024;

    // 0x140a10946: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3039;

    // 0x140a10955: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t426;
    *(uint8_t*)0x7fff001fee0e = t427;
    *(uint8_t*)0x7fff001fee0d = t428;
    *(uint8_t*)0x7fff001fee0c = t429;
    *(uint8_t*)0x7fff001fee0b = t430;
    *(uint8_t*)0x7fff001fee0a = t431;
    *(uint8_t*)0x7fff001fee09 = t432;
    *(uint64_t*)0x7fff001fee08 = v3052;

    // 0x140a10969: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t433;
    *(uint8_t*)0x7fff001fee06 = t434;
    *(uint8_t*)0x7fff001fee05 = t435;
    *(uint8_t*)0x7fff001fee04 = t436;
    *(uint8_t*)0x7fff001fee03 = t437;
    *(uint8_t*)0x7fff001fee02 = t438;
    *(uint8_t*)0x7fff001fee01 = t439;
    *(uint64_t*)0x7fff001fee00 = v3067;

    // 0x140a1097d: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t440;
    *(uint8_t*)0x7fff001fedce = t441;
    *(uint8_t*)0x7fff001fedcd = t442;
    *(uint8_t*)0x7fff001fedcc = t443;
    *(uint8_t*)0x7fff001fedcb = t444;
    *(uint8_t*)0x7fff001fedca = t445;
    *(uint8_t*)0x7fff001fedc9 = t446;
    *(uint64_t*)0x7fff001fedc8 = v3082;

    // 0x140a10981: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x140a10992: mov qword ptr [r12 + r15], rax
    *(uint8_t*)0x7fff001fed47 = t426;
    *(uint8_t*)0x7fff001fed46 = t427;
    *(uint8_t*)0x7fff001fed45 = t428;
    *(uint8_t*)0x7fff001fed44 = t429;
    *(uint8_t*)0x7fff001fed43 = t430;
    *(uint8_t*)0x7fff001fed42 = t431;
    *(uint8_t*)0x7fff001fed41 = t432;
    *(uint64_t*)0x7fff001fed40 = v3052;

    // 0x140a109ca: mov qword ptr [r12 + r15], rcx
    *(uint8_t*)0x7fff001fed47 = t412;
    *(uint8_t*)0x7fff001fed46 = t413;
    *(uint8_t*)0x7fff001fed45 = t414;
    *(uint8_t*)0x7fff001fed44 = t415;
    *(uint8_t*)0x7fff001fed43 = t416;
    *(uint8_t*)0x7fff001fed42 = t417;
    *(uint8_t*)0x7fff001fed41 = t418;
    *(uint64_t*)0x7fff001fed40 = v2998;

    // 0x140a10a02: mov qword ptr [r12 + r15], rdx
    *(uint64_t*)0x7fff001fed40 = v2985;

    // 0x140a10a3a: mov qword ptr [r12 + r15], r8
    *(uint8_t*)0x7fff001fed47 = t419;
    *(uint8_t*)0x7fff001fed46 = t420;
    *(uint8_t*)0x7fff001fed45 = t421;
    *(uint8_t*)0x7fff001fed44 = t422;
    *(uint8_t*)0x7fff001fed43 = t423;
    *(uint8_t*)0x7fff001fed42 = t424;
    *(uint8_t*)0x7fff001fed41 = t425;
    *(uint64_t*)0x7fff001fed40 = v3011;

    // 0x140a10a72: mov qword ptr [r12 + r15], rbx
    *(uint8_t*)0x7fff001fed47 = t447;
    *(uint8_t*)0x7fff001fed46 = t448;
    *(uint8_t*)0x7fff001fed45 = t449;
    *(uint8_t*)0x7fff001fed44 = t450;
    *(uint8_t*)0x7fff001fed43 = t451;
    *(uint8_t*)0x7fff001fed42 = t452;
    *(uint8_t*)0x7fff001fed41 = t453;
    *(uint64_t*)0x7fff001fed40 = v3080;

    // 0x140a10aaa: mov qword ptr [r15 + rbx], r11
    *(uint8_t*)0x7fff001fed47 = t454;
    *(uint8_t*)0x7fff001fed46 = t455;
    *(uint8_t*)0x7fff001fed45 = t456;
    *(uint8_t*)0x7fff001fed44 = t457;
    *(uint8_t*)0x7fff001fed43 = t458;
    *(uint8_t*)0x7fff001fed42 = t459;
    *(uint8_t*)0x7fff001fed41 = t460;
    *(uint64_t*)0x7fff001fed40 = v3065;

    // 0x140a10ae6: mov qword ptr [rbx + r11], rax
    *(uint8_t*)0x7fff001fed47 = t461;
    *(uint8_t*)0x7fff001fed46 = t462;
    *(uint8_t*)0x7fff001fed45 = t463;
    *(uint8_t*)0x7fff001fed44 = t464;
    *(uint8_t*)0x7fff001fed43 = t465;
    *(uint8_t*)0x7fff001fed42 = t466;
    *(uint8_t*)0x7fff001fed41 = t467;
    *(uint64_t*)0x7fff001fed40 = v3480;

    // 0x140a10b3a: cmp r9, rbx
    *(bytes<0>*)<sym> = 0x7156214280f6402a;

    // 0x140a10b4a: mov qword ptr [rbx + r11], rdi
    *(uint8_t*)0x7fff001fed47 = 0xa3;
    *(uint8_t*)0x7fff001fed46 = 0x6b;
    *(uint8_t*)0x7fff001fed45 = 0x3a;
    *(uint8_t*)0x7fff001fed44 = 0x2a;
    *(uint8_t*)0x7fff001fed43 = 0xfe;
    *(uint8_t*)0x7fff001fed42 = 0x41;
    *(uint8_t*)0x7fff001fed41 = 0xe1;
    *(uint64_t*)0x7fff001fed40 = v3535;

    // 0x140a10b81: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3543;

    // 0x140a10c01: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3609;

    // 0x140a10c0c: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x97;
    *(uint8_t*)0x7fff001fed76 = 0x9a;
    *(uint8_t*)0x7fff001fed75 = 0x71;
    *(uint8_t*)0x7fff001fed74 = 0xc4;
    *(uint8_t*)0x7fff001fed73 = 0xe5;
    *(uint8_t*)0x7fff001fed72 = 0x3e;
    *(uint8_t*)0x7fff001fed71 = 0x58;
    *(uint64_t*)0x7fff001fed70 = v3795;

    // 0x140a10c48: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3662;

    // 0x140a10c8d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3947;

    // 0x140a10d68: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t468;
    *(uint8_t*)0x7fff001fed56 = t469;
    *(uint8_t*)0x7fff001fed55 = t470;
    *(uint8_t*)0x7fff001fed54 = t471;
    *(uint8_t*)0x7fff001fed53 = t472;
    *(uint8_t*)0x7fff001fed52 = t473;
    *(uint8_t*)0x7fff001fed51 = t474;
    *(uint64_t*)0x7fff001fed50 = v4204;

    // 0x140a10dbd: cmp r13, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x140a10dc8: and eax, ebx
    *(bytes<0>*)<sym> = t476;

    // 0x140a10dcd: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t477;
    *(uint8_t*)0x7fff001fed5e = t478;
    *(uint8_t*)0x7fff001fed5d = t479;
    *(uint8_t*)0x7fff001fed5c = t480;
    *(uint8_t*)0x7fff001fed5b = t481;
    *(uint8_t*)0x7fff001fed5a = t482;
    *(uint8_t*)0x7fff001fed59 = t483;
    *(uint64_t*)0x7fff001fed58 = v4321;

    // 0x140a10e83: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4534;

    // 0x140a10edc: cmp r13, rcx
    *(bytes<0>*)<sym> = t484;

    // 0x140a10f0a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4699;

    // 0x140a11039: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5059;

    // 0x140a11176: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5087;

    // 0x140a1119e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5483;

    // 0x140a111e0: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t485;
    *(uint8_t*)0x7fff001fed66 = t486;
    *(uint8_t*)0x7fff001fed65 = t487;
    *(uint8_t*)0x7fff001fed64 = t488;
    *(uint8_t*)0x7fff001fed63 = t489;
    *(uint8_t*)0x7fff001fed62 = t490;
    *(uint8_t*)0x7fff001fed61 = t491;
    *(uint64_t*)0x7fff001fed60 = v5574;

    // 0x140a1121e: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5556;

    // 0x140a11228: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t492;
    *(uint8_t*)0x7fff001fed6e = t493;
    *(uint8_t*)0x7fff001fed6d = t494;
    *(uint8_t*)0x7fff001fed6c = t495;
    *(uint8_t*)0x7fff001fed6b = t496;
    *(uint8_t*)0x7fff001fed6a = t497;
    *(uint8_t*)0x7fff001fed69 = t498;
    *(uint64_t*)0x7fff001fed68 = v5677;

    // 0x140a112c7: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a112d0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a11323: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5958;

    // 0x140a11334: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6012;

    // 0x140a11364: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x6a;
    *(uint8_t*)0x7fff001fed7e = 0x18;
    *(uint8_t*)0x7fff001fed7d = 0x2f;
    *(uint8_t*)0x7fff001fed7c = 0xa9;
    *(uint8_t*)0x7fff001fed7b = 0x8d;
    *(uint8_t*)0x7fff001fed7a = 0x35;
    *(uint8_t*)0x7fff001fed79 = 0x5c;
    *(uint64_t*)0x7fff001fed78 = v6108;

    // 0x140a11394: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6158;

    // 0x140a1139c: mov eax, r15d
    *(bytes<0>*)<sym> = t499;

    // 0x140a1139f: and eax, 0xe69043d
    *(bytes<0>*)<sym> = t500;

    // 0x140a113a4: add eax, eax
    *(bytes<0>*)<sym> = t501;

    // 0x140a113ac: lea r12d, [r15 + r8]
    *(bytes<0>*)<sym> = t502;

    // 0x140a113b5: and r12d, edx
    *(bytes<0>*)<sym> = t503;

    // 0x140a113b8: neg eax
    *(bytes<0>*)<sym> = t504;

    // 0x140a113ba: add eax, r15d
    *(bytes<0>*)<sym> = t505;

    // 0x140a113bd: add eax, 0x4e69043d
    *(bytes<0>*)<sym> = t506;

    // 0x140a113c2: and eax, edx
    *(bytes<0>*)<sym> = t507;

    // 0x140a113d2: and r9d, 0x4eaab945
    *(bytes<0>*)<sym> = t508;

    // 0x140a113db: cmp r12d, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x140a113e4: cmp eax, r12d
    *(bytes<0>*)<sym> = t510;

    // 0x140a113eb: add r11d, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x140a113f4: lea r13d, [r11 + r12]
    *(bytes<0>*)<sym> = t512;

    // 0x140a113fb: sub r13d, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x140a113fe: sub r13d, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x140a11411: and ecx, r13d
    *(bytes<0>*)<sym> = t515;

    // 0x140a11414: and edx, r13d
    *(bytes<0>*)<sym> = t516;

    // 0x140a1141e: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = t517;

    // 0x140a1142c: cmp ecx, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x140a11436: cmp edx, ecx
    *(bytes<0>*)<sym> = t519;

    // 0x140a1143b: add r9d, r8d
    *(bytes<0>*)<sym> = t520;

    // 0x140a1143e: neg r9d
    *(bytes<0>*)<sym> = t521;

    // 0x140a11441: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t522;

    // 0x140a11474: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfa;
    *(uint64_t*)0x7fff001ff008 = v6488;

    // 0x140a11478: movzx ecx, r11b
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x140a114cd: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v6610;

    // 0x140a114fb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v6677;

    // 0x140a11543: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t525;
    *(uint8_t*)0x7fff001fedf6 = t526;
    *(uint8_t*)0x7fff001fedf5 = t527;
    *(uint8_t*)0x7fff001fedf4 = t528;
    *(uint8_t*)0x7fff001fedf3 = t529;
    *(uint8_t*)0x7fff001fedf2 = t530;
    *(uint8_t*)0x7fff001fedf1 = t531;
    *(uint64_t*)0x7fff001fedf0 = v6799;

    // 0x140a11597: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v6884;

    // 0x140a115ac: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t532;
    *(uint8_t*)0x7fff001fedee = t533;
    *(uint8_t*)0x7fff001feded = t534;
    *(uint8_t*)0x7fff001fedec = t535;
    *(uint8_t*)0x7fff001fedeb = t536;
    *(uint8_t*)0x7fff001fedea = t537;
    *(uint8_t*)0x7fff001fede9 = t538;
    *(uint64_t*)0x7fff001fede8 = v6919;

    // 0x140a115b9: lea ecx, [r9 + rsi]
    *(bytes<0>*)<sym> = t539;

    // 0x140a115c2: and ecx, edx
    *(bytes<0>*)<sym> = t540;

    // 0x140a115cd: cmp ecx, esi
    *(bytes<0>*)<sym> = t541;

    // 0x140a115d2: add edi, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x140a115d4: add edx, edi
    *(bytes<0>*)<sym> = t543;

    // 0x140a115e4: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t544;

    // 0x140a115f1: not edx
    *(bytes<0>*)<sym> = t545;

    // 0x140a115f3: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t546;

    // 0x140a11610: movzx ecx, dl
    *(bytes<0>*)<sym> = t547;
    *(bytes<0>*)<sym> = t548;

    // 0x140a11686: and r9d, 0x9e51b
    *(bytes<0>*)<sym> = t549;

    // 0x140a1168d: cmp rdi, rdx
    *(bytes<0>*)<sym> = t550;

    // 0x140a11690: adc ecx, 0
    *(bytes<0>*)<sym> = t551;

    // 0x140a11696: cmp rdi, rsi
    *(bytes<0>*)<sym> = t552;

    // 0x140a11699: sbb ecx, r9d
    *(bytes<0>*)<sym> = t553;

    // 0x140a1169c: add ecx, 0x4f28d
    *(bytes<0>*)<sym> = t554;

    // 0x140a116c4: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t555;
    *(uint8_t*)0x7fff001fedce = t556;
    *(uint8_t*)0x7fff001fedcd = t557;
    *(uint8_t*)0x7fff001fedcc = t558;
    *(uint8_t*)0x7fff001fedcb = t559;
    *(uint8_t*)0x7fff001fedca = t560;
    *(uint8_t*)0x7fff001fedc9 = t561;
    *(uint64_t*)0x7fff001fedc8 = v7292;

    // 0x140a116d0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7313;

    // 0x140a116ec: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7349;

    // 0x140a1174b: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a11784: cmp qword ptr [rbp - 0x50], r8
    *(bytes<0>*)<sym> = v7349;

    // 0x140a1178b: cmp rsi, r8
    *(bytes<0>*)<sym> = v7402;

    // 0x140a1179e: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a117d7: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a117e3: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a117f1: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a117fd: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a1180e: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t562;
    *(uint8_t*)0x7fff001fee46 = t563;
    *(uint8_t*)0x7fff001fee45 = t564;
    *(uint8_t*)0x7fff001fee44 = t565;
    *(uint8_t*)0x7fff001fee43 = t566;
    *(uint8_t*)0x7fff001fee42 = t567;
    *(uint8_t*)0x7fff001fee41 = t568;
    *(uint64_t*)0x7fff001fee40 = v7794;

    // 0x140a11819: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x6a;
    *(uint8_t*)0x7fff001fee4e = 0x18;
    *(uint8_t*)0x7fff001fee4d = 0x2f;
    *(uint8_t*)0x7fff001fee4c = 0xa9;
    *(uint8_t*)0x7fff001fee4b = 0x8d;
    *(uint8_t*)0x7fff001fee4a = 0x35;
    *(uint8_t*)0x7fff001fee49 = 0x5c;
    *(uint64_t*)0x7fff001fee48 = v7807;

    // 0x140a11822: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v7820;

    // 0x140a1182b: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v7833;

    // 0x140a11834: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t569;
    *(uint8_t*)0x7fff001fee96 = t570;
    *(uint8_t*)0x7fff001fee95 = t571;
    *(uint8_t*)0x7fff001fee94 = t572;
    *(uint8_t*)0x7fff001fee93 = t573;
    *(uint8_t*)0x7fff001fee92 = t574;
    *(uint8_t*)0x7fff001fee91 = t575;
    *(uint64_t*)0x7fff001fee90 = v7846;

    // 0x140a1183d: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t576;
    *(uint8_t*)0x7fff001feece = t577;
    *(uint8_t*)0x7fff001feecd = t578;
    *(uint8_t*)0x7fff001feecc = t579;
    *(uint8_t*)0x7fff001feecb = t580;
    *(uint8_t*)0x7fff001feeca = t581;
    *(uint8_t*)0x7fff001feec9 = t582;
    *(uint64_t*)0x7fff001feec8 = v7859;

    // 0x140a11849: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7872;

    // 0x140a11851: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t583;
    *(uint8_t*)0x7fff001fef36 = t584;
    *(uint8_t*)0x7fff001fef35 = t585;
    *(uint8_t*)0x7fff001fef34 = t586;
    *(uint8_t*)0x7fff001fef33 = t587;
    *(uint8_t*)0x7fff001fef32 = t588;
    *(uint8_t*)0x7fff001fef31 = t589;
    *(uint64_t*)0x7fff001fef30 = v7125;

    // 0x140a118bc: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t590;
    *(uint8_t*)0x7fff001fefb6 = t591;
    *(uint8_t*)0x7fff001fefb5 = t592;
    *(uint8_t*)0x7fff001fefb4 = t593;
    *(uint8_t*)0x7fff001fefb3 = t594;
    *(uint8_t*)0x7fff001fefb2 = t595;
    *(uint8_t*)0x7fff001fefb1 = t596;
    *(uint64_t*)0x7fff001fefb0 = v8039;

    // 0x140a1190e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint8_t*)0x7fff001fefdb = t601;
    *(uint8_t*)0x7fff001fefda = t602;
    *(uint8_t*)0x7fff001fefd9 = t603;
    *(uint64_t*)0x7fff001fefd8 = v8118;

    // 0x140a1193b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8161;

    // 0x14040c97f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x14040c984;

    // 0x14040c98c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x14040c990;

    // 0x14008fa8c: push r14
    *(uint8_t*)0x7fff001feff7 = t604;
    *(uint8_t*)0x7fff001feff6 = t605;
    *(uint8_t*)0x7fff001feff5 = t606;
    *(uint8_t*)0x7fff001feff4 = t607;
    *(uint8_t*)0x7fff001feff3 = t608;
    *(uint8_t*)0x7fff001feff2 = t609;
    *(uint8_t*)0x7fff001feff1 = t610;
    *(uint64_t*)0x7fff001feff0 = v8422;

    // 0x14008fa8e: push rsi
    *(uint8_t*)0x7fff001fefef = t611;
    *(uint8_t*)0x7fff001fefee = t612;
    *(uint8_t*)0x7fff001fefed = t613;
    *(uint8_t*)0x7fff001fefec = t614;
    *(uint8_t*)0x7fff001fefeb = t615;
    *(uint8_t*)0x7fff001fefea = t616;
    *(uint8_t*)0x7fff001fefe9 = t617;
    *(uint64_t*)0x7fff001fefe8 = v8430;

    // 0x14008fa8f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t618;
    *(uint8_t*)0x7fff001fefe6 = t619;
    *(uint8_t*)0x7fff001fefe5 = t620;
    *(uint8_t*)0x7fff001fefe4 = t621;
    *(uint8_t*)0x7fff001fefe3 = t622;
    *(uint8_t*)0x7fff001fefe2 = t623;
    *(uint8_t*)0x7fff001fefe1 = t624;
    *(uint64_t*)0x7fff001fefe0 = v8462;

    // 0x14008fa90: push rbx
    *(uint8_t*)0x7fff001fefdf = t625;
    *(uint8_t*)0x7fff001fefde = t626;
    *(uint8_t*)0x7fff001fefdd = t627;
    *(uint8_t*)0x7fff001fefdc = t628;
    *(uint8_t*)0x7fff001fefdb = t629;
    *(uint8_t*)0x7fff001fefda = t630;
    *(uint8_t*)0x7fff001fefd9 = t631;
    *(uint64_t*)0x7fff001fefd8 = v8460;

    // 0x14008fad1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff02f = 0x6a;
    *(uint8_t*)0x7fff001ff02e = 0x18;
    *(uint8_t*)0x7fff001ff02d = 0x2f;
    *(uint8_t*)0x7fff001ff02c = 0xa9;
    *(uint8_t*)0x7fff001ff02b = 0x8d;
    *(uint8_t*)0x7fff001ff02a = 0x35;
    *(uint8_t*)0x7fff001ff029 = 0x5c;
    *(uint64_t*)0x7fff001ff028 = v8546;

    // 0x14008fb0c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fb0e;

    // 0xd0538ad9d7bf5c94: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t632;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t632;

    // 0xd0538ad9d7bf5c96: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t633;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t633;

    // 0xd0538ad9d7bf5c98: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t634;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t634;

    // 0xd0538ad9d7bf5c9a: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t635;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t635;

    // 0xd0538ad9d7bf5c9c: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t636;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t636;

    // 0xd0538ad9d7bf5c9e: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t637;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t637;

    // 0xd0538ad9d7bf5ca0: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t638;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t638;

    // 0xd0538ad9d7bf5ca2: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t639;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t639;

    // 0xd0538ad9d7bf5ca4: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t640;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t640;

    // 0xd0538ad9d7bf5ca6: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t641;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t641;

    // 0xd0538ad9d7bf5ca8: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t642;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t642;

    // 0xd0538ad9d7bf5caa: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t643;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t643;

    // 0xd0538ad9d7bf5cac: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t644;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t644;

    // 0xd0538ad9d7bf5cae: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t645;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t645;

    // 0xd0538ad9d7bf5cb0: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t646;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t646;

    // 0xd0538ad9d7bf5cb2: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t647;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t647;

    // 0xd0538ad9d7bf5cb4: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t648;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t648;

    // 0xd0538ad9d7bf5cb6: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t649;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t649;

    // 0xd0538ad9d7bf5cb8: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t650;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t650;

    // 0xd0538ad9d7bf5cba: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t651;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t651;

    // 0xd0538ad9d7bf5cbc: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t652;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t652;

    // 0xd0538ad9d7bf5cbe: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t653;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t653;

    // 0xd0538ad9d7bf5cc0: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t654;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t654;

    // 0xd0538ad9d7bf5cc2: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t655;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t655;

    // 0xd0538ad9d7bf5cc4: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t656;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t656;

    // 0xd0538ad9d7bf5cc6: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t657;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t657;

    // 0xd0538ad9d7bf5cc8: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t658;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t658;

    // 0xd0538ad9d7bf5cca: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t659;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t659;

    // 0xd0538ad9d7bf5ccc: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t660;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t660;

    // 0xd0538ad9d7bf5cce: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t661;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t661;

    // 0xd0538ad9d7bf5cd0: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t662;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t662;

    // 0xd0538ad9d7bf5cd2: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t663;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t663;

    // 0xd0538ad9d7bf5cd4: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t664;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t664;

    // 0xd0538ad9d7bf5cd6: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t665;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t665;

    // 0xd0538ad9d7bf5cd8: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t666;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t666;

    // 0xd0538ad9d7bf5cda: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t667;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t667;

    // 0xd0538ad9d7bf5cdc: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t668;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t668;

    // 0xd0538ad9d7bf5cde: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t669;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t669;

    // 0xd0538ad9d7bf5ce0: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t670;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t670;

    // 0xd0538ad9d7bf5ce2: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t671;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t671;

    // 0xd0538ad9d7bf5ce4: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t672;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t672;

    // 0xd0538ad9d7bf5ce6: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t673;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t673;

    // 0xd0538ad9d7bf5ce8: add byte ptr [rax], al
    *(uint8_t*)0xd0538ad9d7bf5c94 = t674;
    *(uint8_t*)0xd0538ad9d7bf5c94 = t674;
```
