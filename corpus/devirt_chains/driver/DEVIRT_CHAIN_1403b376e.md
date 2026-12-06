# Devirtualized pseudocode — chain driver_1403b376e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b376e` |
| seed | `0x4292b0ed796cdc33` |
| insns_emulated | `3581` |
| expected_insns | `1075` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x897ae6a15015745a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1045 |
| raw mem_writes | 6074 |
| stmts after lifting | 2377 |
| constant-only writes before fold | 1139 |
| constant-only writes after fold  | 1139 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 597 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.84 |

## Final register state (meta.final_regs)

```
   rax = 0x897ae6a150156180
   rcx = 0xead2867f5ecece95
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x897ae6a15015745c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3065)
    t2 = (v2805 - v3063)
    t3 = (v3109 + v3634)
    t4 = (v3909 ^ v3907)
    t5 = (v3911 * v3907)
    t6 = (v3922 >> 0x3c)
    t7 = (v3948 >> 0x1a)
    t8 = zext<?>(v3959)
    t9 = (v3952 >> (zext<64>(extract<7:0>(v3924)) & 0x3f))
   t10 = (v3962 ^ v3918)
   t11 = (v3978 ^ v3976)
   t12 = (v3980 * v3976)
   t13 = (v3991 >> 0x3c)
   t14 = (v4000 >> 0x1a)
   t15 = zext<?>(v4011)
   t16 = (v4004 >> (zext<64>(extract<7:0>(v3993)) & 0x3f))
   t17 = (v3969 * v3907)
   t18 = (v4014 ^ v3987)
   t19 = (v4025 * v3976)
   t20 = (v4032 ^ v4021)
   t21 = (v4045 ^ v4043)
   t22 = (v4047 * v4043)
   t23 = (v4058 >> 0x3c)
   t24 = (v4067 >> 0x1a)
   t25 = zext<?>(v4078)
   t26 = (v4071 >> (zext<64>(extract<7:0>(v4060)) & 0x3f))
   t27 = (v4088 + v4036)
   t28 = (v4081 ^ v4054)
   t29 = (v4098 * v4043)
   t30 = (v4105 ^ v4021)
   t31 = (v4118 ^ v4116)
   t32 = (v4120 * v4116)
   t33 = (v4131 >> 0x3c)
   t34 = (v4140 >> 0x1a)
   t35 = zext<?>(v4151)
   t36 = (v4144 >> (zext<64>(extract<7:0>(v4133)) & 0x3f))
   t37 = (v4161 ^ v4109)
   t38 = (v4154 ^ v4127)
   t39 = (v4170 * v4116)
   t40 = (v4177 ^ v4021)
   t41 = (v4188 ^ v4181)
   t42 = (v4190 | v4163)
   t43 = concat(0x0, ((v4209 == 1) ? 0x1 : 0x0))
   t44 = (v3068 ^ v4213)
   t45 = (v4215 * v4213)
   t46 = (v4226 >> 0x3c)
   t47 = (v4235 >> 0x1a)
   t48 = zext<?>(v4246)
   t49 = (v4239 >> (zext<64>(extract<7:0>(v4228)) & 0x3f))
   t50 = (v4249 ^ v4222)
   t51 = (v4256 * v4213)
   t52 = (v4263 ^ v4021)
   t53 = concat(0x0, ((v4289 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4358)
   t55 = (v4090 * v4359)
   t56 = (v4573 - v4532)
   t57 = (v4583 + v4532)
   t58 = (v4763 - v4770)
   t59 = (v4786 + v4778)
   t60 = (v4804 ^ v4800)
   t61 = (v4806 * v4800)
   t62 = (v4817 >> 0x3c)
   t63 = (v4843 >> 0x20)
   t64 = zext<?>(v4854)
   t65 = (v4847 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t66 = (v4874 ^ v4872)
   t67 = (v4876 * v4872)
   t68 = (v4887 >> 0x3c)
   t69 = (v4896 >> 0x20)
   t70 = zext<?>(v4907)
   t71 = (v4900 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
   t72 = (v4857 ^ v4813)
   t73 = (v4917 * v4800)
   t74 = (v4910 ^ v4883)
   t75 = (v4928 * v4872)
   t76 = (v4924 ^ v4935)
   t77 = (v4948 ^ v4946)
   t78 = (v4950 * v4946)
   t79 = (v4961 >> 0x3c)
   t80 = (v4970 >> 0x20)
   t81 = zext<?>(v4981)
   t82 = (v4974 >> (zext<64>(extract<7:0>(v4963)) & 0x3f))
   t83 = (v4991 ^ v4939)
   t84 = (v4984 ^ v4957)
   t85 = (v5000 * v4946)
   t86 = (v5007 ^ v4935)
   t87 = (v5018 ^ v5011)
   t88 = (v5040 - v4864)
   t89 = (v5020 | v4993)
   t90 = concat(extract<63:8>(v5063), ((v5074 == 1) ? 0x1 : 0x0))
   t91 = concat(extract<63:8>(v5063), (((v5074 == 1) ? 0x1 : 0x0) & 0x1))
   t92 = (v5098 ^ v5096)
   t93 = (v5100 * v5096)
   t94 = (v5111 >> 0x3c)
   t95 = (v5120 >> 0x20)
   t96 = zext<?>(v5131)
   t97 = (v5124 >> (zext<64>(extract<7:0>(v5113)) & 0x3f))
   t98 = (v5134 ^ v5107)
   t99 = (v5141 * v5096)
  t100 = (v5148 ^ v4935)
  t101 = (v5159 ^ v5152)
  t102 = concat(0x0, ((v5166 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v5184)
  t104 = zext<?>(v5187)
  t105 = (v5208 ^ v5206)
  t106 = (v5210 * v5206)
  t107 = (v5221 >> 0x3c)
  t108 = (v5230 >> 0x20)
  t109 = zext<?>(v5241)
  t110 = (v5234 >> (zext<64>(extract<7:0>(v5223)) & 0x3f))
  t111 = (v5244 ^ v5217)
  t112 = (v5251 * v5206)
  t113 = (v5258 ^ v4935)
  t114 = (v5262 - v4864)
  t115 = (v5269 - v5067)
  t116 = (v5298 + v5277)
  t117 = (v5310 ^ v5308)
  t118 = (v5312 * v5308)
  t119 = (v5323 >> 0x3c)
  t120 = (v5362 >> 0x14)
  t121 = zext<?>(v5373)
  t122 = (v5366 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
  t123 = (v5376 ^ v5319)
  t124 = (v5392 ^ v5390)
  t125 = (v5394 * v5390)
  t126 = (v5405 >> 0x3c)
  t127 = (v5414 >> 0x14)
  t128 = zext<?>(v5425)
  t129 = (v5418 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
  t130 = (v5383 * v5308)
  t131 = (v5428 ^ v5401)
  t132 = (v5439 * v5390)
  t133 = (v5435 ^ v5446)
  t134 = (v5459 ^ v5457)
  t135 = (v5461 * v5457)
  t136 = (v5472 >> 0x3c)
  t137 = (v5481 >> 0x14)
  t138 = zext<?>(v5492)
  t139 = (v5485 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
  t140 = (v5502 ^ v5450)
  t141 = (v5495 ^ v5468)
  t142 = (v5511 * v5457)
  t143 = (v5518 ^ v5446)
  t144 = (v5529 ^ v5522)
  t145 = (v5300 * v5188)
  t146 = (v5285 + v5538)
  t147 = (v5553 + v4864)
  t148 = (v5563 - v5555)
  t149 = (v5531 | v5504)
  t150 = concat(0x960478d7d994ad, ((v5595 == 1) ? 0x1 : 0x0))
  t151 = (v5601 ^ v5599)
  t152 = (v5603 * v5599)
  t153 = (v5614 >> 0x3c)
  t154 = (v5623 >> 0x14)
  t155 = zext<?>(v5634)
  t156 = (v5627 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
  t157 = (v5637 ^ v5610)
  t158 = (v5651 * v5599)
  t159 = (v5658 ^ v5446)
  t160 = concat(0x0, ((v5684 == 1) ? 0x1 : 0x0))
  t161 = (v5692 ^ v5690)
  t162 = (v5694 * v5690)
  t163 = (v5705 >> 0x3c)
  t164 = (v5714 >> 0x14)
  t165 = zext<?>(v5725)
  t166 = (v5718 >> (zext<64>(extract<7:0>(v5707)) & 0x3f))
  t167 = (v5728 ^ v5701)
  t168 = (v5755 * v5690)
  t169 = (v5762 ^ v5446)
  t170 = (v5766 - v4864)
  t171 = (v5784 - v5067)
  t172 = (v5792 - v5538)
  t173 = (v5816 + v5808)
  t174 = (v5555 + v2883)
  t175 = (v5842 + v5834)
  t176 = zext<?>(v5875)
  t177 = zext<?>(v5880)
  t178 = zext<?>(v5888)
  t179 = zext<?>(v5897)
  t180 = zext<?>(v5904)
  t181 = (v5920 >> 0x1d)
  t182 = zext<?>(v5929)
  t183 = zext<?>(v5948)
  t184 = zext<?>(v5956)
  t185 = (v5964 >> 0x1e)
  t186 = zext<?>(v5984)
  t187 = concat(0x0, (((~(v6003) & ~(v6007)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, (((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v6028)
  t190 = zext<?>(v6039)
  t191 = zext<?>(v6047)
  t192 = zext<?>(v6056)
  t193 = zext<?>(v6065)
  t194 = (v6057 << 0x1e)
  t195 = (v5957 | v6073)
  t196 = (v6096 >> 0x3b)
  t197 = (v6112 >> 0x3c)
  t198 = concat(0x0, (((~(v6130) & ~(v6134)) == 1) ? 0x1 : 0x0))
  t199 = zext<?>(v6138)
  t200 = concat(extract<63:8>(v6139), ((v6152 == 1) ? 0x1 : 0x0))
  t201 = concat(0x0, ((((~(v6003) & ~(v6007)) == 1) ? 0x1 : 0x0) & ((v6152 == 1) ? 0x1 : 0x0)))
  t202 = concat(0x0, (((((~(v6003) & ~(v6007)) == 1) ? 0x1 : 0x0) & ((v6152 == 1) ? 0x1 : 0x0)) | (((~(v6130) & ~(v6134)) == 1) ? 0x1 : 0x0)))
  t203 = concat(extract<63:8>(v6040), (((~(v6172) & ~(v6176)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v6197)
  t205 = zext<?>(v6206)
  t206 = concat(extract<63:8>(v6207), ((v6220 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, ((((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0) & ((v6220 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0) & ((v6220 == 1) ? 0x1 : 0x0)) | (((~(v6172) & ~(v6176)) == 1) ? 0x1 : 0x0)))
  t209 = concat(0x0, extract<7:0>(v6114))
  t210 = concat(0x0, (extract<7:0>(v6114) + (((((~(v6003) & ~(v6007)) == 1) ? 0x1 : 0x0) & ((v6152 == 1) ? 0x1 : 0x0)) | (((~(v6130) & ~(v6134)) == 1) ? 0x1 : 0x0))))
  t211 = concat(0x0, ((extract<7:0>(v6114) + (((((~(v6003) & ~(v6007)) == 1) ? 0x1 : 0x0) & ((v6152 == 1) ? 0x1 : 0x0)) | (((~(v6130) & ~(v6134)) == 1) ? 0x1 : 0x0))) - (((((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0) & ((v6220 == 1) ? 0x1 : 0x0)) | (((~(v6172) & ~(v6176)) == 1) ? 0x1 : 0x0))))
  t212 = (v6270 & v6080)
  t213 = zext<?>(v6280)
  t214 = (v6281 << 0x3c)
  t215 = (v6272 | v6283)
  t216 = (v6308 - v6290)
  t217 = (v6318 + v6290)
  t218 = (v6330 - v6322)
  t219 = (v6357 | v5050)
  t220 = zext<?>(v6379)
  t221 = zext<?>(v6382)
  t222 = zext<?>(v6390)
  t223 = zext<?>(v6399)
  t224 = zext<?>(v6404)
  t225 = zext<?>(v6412)
  t226 = zext<?>(v6421)
  t227 = zext<?>(v6430)
  t228 = zext<?>(v6439)
  t229 = (v6447 >> 0x16)
  t230 = (v6456 >> 0x15)
  t231 = zext<?>(v6465)
  t232 = concat(0x0, ((v6482 == 1) ? 0x1 : 0x0))
  t233 = concat(0x0, (((~(v6499) & ~(v6503)) == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v6507)
  t235 = zext<?>(v6518)
  t236 = zext<?>(v6523)
  t237 = zext<?>(v6532)
  t238 = (v6533 << 0x16)
  t239 = (v6440 | v6543)
  t240 = zext<?>(v6559)
  t241 = zext<?>(v6567)
  t242 = (v4802 >> 0x2c)
  t243 = (v6575 >> 0x2b)
  t244 = zext<?>(v6591)
  t245 = concat(0x0, ((v6611 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v6615)
  t247 = concat(0x0, ((v6632 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v6640)
  t249 = concat(0x0, (((~(v6657) & ~(v6661)) == 1) ? 0x1 : 0x0))
  t250 = zext<?>(v6672)
  t251 = concat(0x0, ((v6678 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v6682)
  t253 = zext<?>(v6690)
  t254 = zext<?>(v6698)
  t255 = zext<?>(v6707)
  t256 = zext<?>(v6716)
  t257 = zext<?>(v6725)
  t258 = (v6726 << 0x2c)
  t259 = (v6550 & v6741)
  t260 = (v6743 - v6322)
  t261 = (v6750 + v6734)
  t262 = (v6774 * v6359)
  t263 = (v6766 + v6792)
  t264 = (v6784 - v6792)
  t265 = (v7380 * v6359)
  t266 = (v3096 + v3634)
  t267 = (v7394 - v7388)
  t268 = (v7410 + v7388)
  t269 = (v7493 | v7484)
  t270 = (v7524 * v7500)
  t271 = (v7500 | v7507)
  t272 = (v7543 - v7545)
  t273 = (v7547 * v7536)
  t274 = (v7555 + v7545)
  t275 = (v7581 | v7484)
  t276 = (v7595 - v7597)
  t277 = (v7599 * v7588)
  t278 = (v7607 + v7597)
  t279 = (v7588 * v3670)
  t280 = (v7532 + v7629)
  t281 = (v7656 - v7658)
  t282 = (v7660 - v7647)
  t283 = (v7676 + v7668)
  t284 = (v7619 + v7372)
  t285 = (v7723 | v5069)
  t286 = concat(extract<63:8>(v7637), ((v7730 == 0) ? 0x1 : 0x0))
  t287 = concat(extract<63:8>(v7637), (((v7730 == 0) ? 0x1 : 0x0) & 0xfe))
  t288 = zext<?>(v7845)
  t289 = (v7850 * v7678)
  t290 = (v7857 + v7871)
  t291 = (v7372 - v7654)
  t292 = (v7871 - v7654)
  t293 = (v7908 + v7654)
  t294 = (v7912 - v7908)
  t295 = (v7930 * v7932)
  t296 = (v7938 + v7934)
  t297 = (v7952 - v7920)
  t298 = (v7932 * v7962)
  t299 = (v7934 - v7948)
  t300 = (v7962 + v7968)
  t301 = (v7994 * v6359)
  t302 = (v8006 + v8002)
  t303 = (v8014 - v8002)
  t304 = (v8061 + v5766)
  t305 = (v8114 + v8106)
  t306 = (v8106 - v8124)
  t307 = (v8136 + v8128)
  t308 = (v8138 * v5188)
  t309 = (v8128 - v8146)
  t310 = (v8158 + v8150)
  t311 = (v8180 + v8172)
  t312 = (v7964 + v3037)
  t313 = (v8194 + v7948)
  t314 = (v8210 + v8124)
  t315 = (v8218 + v8146)
  t316 = (v8250 + v8242)
  t317 = (v8252 + v5856)
  t318 = (v8436 * v8434)
  t319 = (v8442 >> 0x20)
  t320 = (v8451 >> 0x3c)
  t321 = (v8444 >> (zext<64>(extract<7:0>(v8453)) & 0x3f))
  t322 = (v8460 ^ v8438)
  t323 = (v8467 * v8434)
  t324 = (v8474 ^ v8430)
  t325 = (v8498 * v8478)
  t326 = (v8504 ^ v8430)
  t327 = (v8506 ^ v8500)
  t328 = (v8478 * v8432)
  t329 = (v8524 - v8520)
  t330 = extract<63:56>(v2048)
  t331 = extract<55:48>(v2048)
  t332 = extract<47:40>(v2048)
  t333 = extract<39:32>(v2048)
  t334 = extract<31:24>(v2048)
  t335 = extract<23:16>(v2048)
  t336 = extract<15:8>(v2048)
  t337 = extract<63:56>(v2050)
  t338 = extract<55:48>(v2050)
  t339 = extract<47:40>(v2050)
  t340 = extract<39:32>(v2050)
  t341 = extract<31:24>(v2050)
  t342 = extract<23:16>(v2050)
  t343 = extract<15:8>(v2050)
  t344 = extract<63:56>(v2054)
  t345 = extract<55:48>(v2054)
  t346 = extract<47:40>(v2054)
  t347 = extract<39:32>(v2054)
  t348 = extract<31:24>(v2054)
  t349 = extract<23:16>(v2054)
  t350 = extract<15:8>(v2054)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2056)
  t359 = extract<55:48>(v2056)
  t360 = extract<47:40>(v2056)
  t361 = extract<39:32>(v2056)
  t362 = extract<31:24>(v2056)
  t363 = extract<23:16>(v2056)
  t364 = extract<15:8>(v2056)
  t365 = extract<63:56>(v2051)
  t366 = extract<55:48>(v2051)
  t367 = extract<47:40>(v2051)
  t368 = extract<39:32>(v2051)
  t369 = extract<31:24>(v2051)
  t370 = extract<23:16>(v2051)
  t371 = extract<15:8>(v2051)
  t372 = extract<63:56>(v2053)
  t373 = extract<55:48>(v2053)
  t374 = extract<47:40>(v2053)
  t375 = extract<39:32>(v2053)
  t376 = extract<31:24>(v2053)
  t377 = extract<23:16>(v2053)
  t378 = extract<15:8>(v2053)
  t379 = extract<63:56>(v2055)
  t380 = extract<55:48>(v2055)
  t381 = extract<47:40>(v2055)
  t382 = extract<39:32>(v2055)
  t383 = extract<31:24>(v2055)
  t384 = extract<23:16>(v2055)
  t385 = extract<15:8>(v2055)
  t386 = extract<63:56>(v2057)
  t387 = extract<55:48>(v2057)
  t388 = extract<47:40>(v2057)
  t389 = extract<39:32>(v2057)
  t390 = extract<31:24>(v2057)
  t391 = extract<23:16>(v2057)
  t392 = extract<15:8>(v2057)
  t393 = extract<63:56>(v2403)
  t394 = extract<55:48>(v2403)
  t395 = extract<47:40>(v2403)
  t396 = extract<39:32>(v2403)
  t397 = extract<31:24>(v2403)
  t398 = extract<23:16>(v2403)
  t399 = extract<15:8>(v2403)
  t400 = extract<63:56>(v2059)
  t401 = extract<55:48>(v2059)
  t402 = extract<47:40>(v2059)
  t403 = extract<39:32>(v2059)
  t404 = extract<31:24>(v2059)
  t405 = extract<23:16>(v2059)
  t406 = extract<15:8>(v2059)
  t407 = extract<63:56>(v2049)
  t408 = extract<55:48>(v2049)
  t409 = extract<47:40>(v2049)
  t410 = extract<39:32>(v2049)
  t411 = extract<31:24>(v2049)
  t412 = extract<23:16>(v2049)
  t413 = extract<15:8>(v2049)
  t414 = extract<63:56>(v2985)
  t415 = extract<55:48>(v2985)
  t416 = extract<47:40>(v2985)
  t417 = extract<39:32>(v2985)
  t418 = extract<31:24>(v2985)
  t419 = extract<23:16>(v2985)
  t420 = extract<15:8>(v2985)
  t421 = extract<63:56>(v3011)
  t422 = extract<55:48>(v3011)
  t423 = extract<47:40>(v3011)
  t424 = extract<39:32>(v3011)
  t425 = extract<31:24>(v3011)
  t426 = extract<23:16>(v3011)
  t427 = extract<15:8>(v3011)
  t428 = extract<63:56>(v3024)
  t429 = extract<55:48>(v3024)
  t430 = extract<47:40>(v3024)
  t431 = extract<39:32>(v3024)
  t432 = extract<31:24>(v3024)
  t433 = extract<23:16>(v3024)
  t434 = extract<15:8>(v3024)
  t435 = extract<31:0>(v2055)
  t436 = extract<63:56>(v3070)
  t437 = extract<55:48>(v3070)
  t438 = extract<47:40>(v3070)
  t439 = extract<39:32>(v3070)
  t440 = extract<31:24>(v3070)
  t441 = extract<23:16>(v3070)
  t442 = extract<15:8>(v3070)
  t443 = extract<63:56>(v3083)
  t444 = extract<55:48>(v3083)
  t445 = extract<47:40>(v3083)
  t446 = extract<39:32>(v3083)
  t447 = extract<31:24>(v3083)
  t448 = extract<23:16>(v3083)
  t449 = extract<15:8>(v3083)
  t450 = extract<63:56>(v3096)
  t451 = extract<55:48>(v3096)
  t452 = extract<47:40>(v3096)
  t453 = extract<39:32>(v3096)
  t454 = extract<31:24>(v3096)
  t455 = extract<23:16>(v3096)
  t456 = extract<15:8>(v3096)
  t457 = extract<63:56>((v3096 + v3634))
  t458 = extract<55:48>((v3096 + v3634))
  t459 = extract<47:40>((v3096 + v3634))
  t460 = extract<39:32>((v3096 + v3634))
  t461 = extract<31:24>((v3096 + v3634))
  t462 = extract<23:16>((v3096 + v3634))
  t463 = extract<15:8>((v3096 + v3634))
  t464 = extract<63:56>(v3670)
  t465 = extract<55:48>(v3670)
  t466 = extract<47:40>(v3670)
  t467 = extract<39:32>(v3670)
  t468 = extract<31:24>(v3670)
  t469 = extract<23:16>(v3670)
  t470 = extract<15:8>(v3670)
  t471 = extract<31:0>(v3924)
  t472 = extract<31:0>(v3993)
  t473 = extract<31:0>(v4060)
  t474 = extract<31:0>(v4133)
  t475 = extract<31:0>(v4228)
  t476 = (v4267 - v4274)
  t477 = (extract<31:0>(v4293) & extract<31:0>(v4211))
  t478 = extract<63:56>(v4359)
  t479 = extract<55:48>(v4359)
  t480 = extract<47:40>(v4359)
  t481 = extract<39:32>(v4359)
  t482 = extract<31:24>(v4358)
  t483 = extract<23:16>(v4358)
  t484 = extract<15:8>(v4358)
  t485 = extract<31:0>(v4819)
  t486 = extract<31:0>(v4889)
  t487 = extract<31:0>(v4963)
  t488 = extract<63:56>(v5069)
  t489 = extract<55:48>(v5069)
  t490 = extract<47:40>(v5069)
  t491 = extract<39:32>(v5069)
  t492 = extract<31:24>(v5069)
  t493 = extract<23:16>(v5069)
  t494 = extract<15:8>(v5069)
  t495 = extract<31:0>(v5113)
  t496 = extract<63:56>(v5161)
  t497 = extract<55:48>(v5161)
  t498 = extract<47:40>(v5161)
  t499 = extract<39:32>(v5161)
  t500 = extract<31:24>(v5161)
  t501 = extract<23:16>(v5161)
  t502 = extract<15:8>(v5161)
  t503 = (((v5074 == 1) ? 0x1 : 0x0) & 0x1)
  t504 = zext<?>(v5183)
  t505 = (extract<31:0>(v5181) & v5184)
  t506 = extract<63:56>(v5188)
  t507 = extract<55:48>(v5188)
  t508 = extract<47:40>(v5188)
  t509 = extract<39:32>(v5188)
  t510 = extract<31:24>(v5187)
  t511 = extract<23:16>(v5187)
  t512 = extract<15:8>(v5187)
  t513 = extract<31:0>(v5223)
  t514 = extract<63:56>(v5067)
  t515 = extract<55:48>(v5067)
  t516 = extract<47:40>(v5067)
  t517 = extract<39:32>(v5067)
  t518 = extract<31:24>(v5067)
  t519 = extract<23:16>(v5067)
  t520 = extract<15:8>(v5067)
  t521 = extract<31:0>(v5325)
  t522 = extract<31:0>(v5407)
  t523 = extract<31:0>(v5474)
  t524 = extract<31:0>(v5616)
  t525 = (v5662 - v5669)
  t526 = extract<31:0>(v5707)
  t527 = extract<63:56>(v5766)
  t528 = extract<55:48>(v5766)
  t529 = extract<47:40>(v5766)
  t530 = extract<39:32>(v5766)
  t531 = extract<31:24>(v5766)
  t532 = extract<23:16>(v5766)
  t533 = extract<15:8>(v5766)
  t534 = extract<63:56>(v5856)
  t535 = extract<55:48>(v5856)
  t536 = extract<47:40>(v5856)
  t537 = extract<39:32>(v5856)
  t538 = extract<31:24>(v5856)
  t539 = extract<23:16>(v5856)
  t540 = extract<15:8>(v5856)
  t541 = extract<31:0>(v4802)
  t542 = (v5875 & 0x400)
  t543 = (v5880 + v5880)
  t544 = extract<31:0>((v4802 + v5878))
  t545 = (v5897 - v5888)
  t546 = (extract<31:0>(v5922) & 0x30000)
  t547 = (v5897 & 0x3fffffff)
  t548 = (v5904 & 0x3fffffff)
  t549 = extract<31:0>((v5966 + v5977))
  t550 = (0x400 - v5948)
  t551 = (v5956 - v5948)
  t552 = (v5984 + extract<31:0>(v6009))
  t553 = (v6028 & 0x3fffffff)
  t554 = (v6028 - v5929)
  t555 = (v6047 - extract<31:0>(v6026))
  t556 = (0x3fffffff & v6056)
  t557 = (0x18000 - v6039)
  t558 = (extract<31:0>(v5966) + extract<31:0>(v6009))
  t559 = (v6138 & 0x3fffffff)
  t560 = (v6065 - v6039)
  t561 = (v5929 + extract<31:0>(v6026))
  t562 = -(v6197)
  t563 = (v6206 & 0x3fffffff)
  t564 = ((extract<7:0>(v6114) + (((((~(v6003) & ~(v6007)) == 1) ? 0x1 : 0x0) & ((v6152 == 1) ? 0x1 : 0x0)) | (((~(v6130) & ~(v6134)) == 1) ? 0x1 : 0x0))) - (((((~(v6020) & ~(v6024)) == 1) ? 0x1 : 0x0) & ((v6220 == 1) ? 0x1 : 0x0)) | (((~(v6172) & ~(v6176)) == 1) ? 0x1 : 0x0)))
  t565 = zext<?>(v6279)
  t566 = extract<63:56>(v6290)
  t567 = extract<55:48>(v6290)
  t568 = extract<47:40>(v6290)
  t569 = extract<39:32>(v6290)
  t570 = extract<31:24>(v6290)
  t571 = extract<23:16>(v6290)
  t572 = extract<15:8>(v6290)
  t573 = extract<63:56>(v6332)
  t574 = extract<55:48>(v6332)
  t575 = extract<47:40>(v6332)
  t576 = extract<39:32>(v6332)
  t577 = extract<31:24>(v6332)
  t578 = extract<23:16>(v6332)
  t579 = extract<15:8>(v6332)
  t580 = extract<63:56>(v6359)
  t581 = extract<55:48>(v6359)
  t582 = extract<47:40>(v6359)
  t583 = extract<39:32>(v6359)
  t584 = extract<31:24>(v6359)
  t585 = extract<23:16>(v6359)
  t586 = extract<15:8>(v6359)
  t587 = (v6379 & 0xe8065)
  t588 = (v6382 + v6382)
  t589 = extract<31:0>((v4802 + v6377))
  t590 = (v6399 & 0x3fffff)
  t591 = -(v6390)
  t592 = (v6412 + extract<31:0>(v4802))
  t593 = (v6421 + 0xe8065)
  t594 = (v6430 & 0x3fffff)
  t595 = (extract<31:0>(v6458) & 0x3511a)
  t596 = (v6404 - 0xe8065)
  t597 = (v6439 - v6404)
  t598 = (extract<31:0>(v6449) + extract<31:0>(v6488))
  t599 = extract<31:0>((v6508 + v6516))
  t600 = (v6518 - v6465)
  t601 = (v6523 - extract<31:0>(v6505))
  t602 = (v6518 & 0x3fffff)
  t603 = (v6532 & 0x3fffff)
  t604 = (extract<31:0>(v6584) & 0xc3047)
  t605 = (v6507 & 0x3fffff)
  t606 = (extract<31:0>(v6613) & extract<31:0>(v6488))
  t607 = (v6559 - 0x21a88d)
  t608 = (extract<31:0>(v6638) | v6615)
  t609 = (v6567 - v6559)
  t610 = (v6465 | extract<31:0>(v6505))
  t611 = (extract<31:0>(v6680) & extract<31:0>(v6505))
  t612 = (v6682 | extract<31:0>(v6663))
  t613 = (v6690 + v6591)
  t614 = (v6640 + extract<31:0>(v6577))
  t615 = (v6707 - v6698)
  t616 = (v6716 + 0x61823)
  t617 = extract<63:56>(v6836)
  t618 = extract<55:48>(v6836)
  t619 = extract<47:40>(v6836)
  t620 = extract<39:32>(v6836)
  t621 = extract<31:24>(v6836)
  t622 = extract<23:16>(v6836)
  t623 = extract<15:8>(v6836)
  t624 = extract<63:56>(v7430)
  t625 = extract<55:48>(v7430)
  t626 = extract<47:40>(v7430)
  t627 = extract<39:32>(v7430)
  t628 = extract<31:24>(v7430)
  t629 = extract<23:16>(v7430)
  t630 = extract<15:8>(v7430)
  t631 = extract<63:56>(v7734)
  t632 = extract<55:48>(v7734)
  t633 = extract<47:40>(v7734)
  t634 = extract<39:32>(v7734)
  t635 = extract<31:24>(v7734)
  t636 = extract<23:16>(v7734)
  t637 = extract<15:8>(v7734)
  t638 = extract<63:56>(v7747)
  t639 = extract<55:48>(v7747)
  t640 = extract<47:40>(v7747)
  t641 = extract<39:32>(v7747)
  t642 = extract<31:24>(v7747)
  t643 = extract<23:16>(v7747)
  t644 = extract<15:8>(v7747)
  t645 = extract<63:56>(v7760)
  t646 = extract<55:48>(v7760)
  t647 = extract<47:40>(v7760)
  t648 = extract<39:32>(v7760)
  t649 = extract<31:24>(v7760)
  t650 = extract<23:16>(v7760)
  t651 = extract<15:8>(v7760)
  t652 = extract<63:56>(v7559)
  t653 = extract<55:48>(v7559)
  t654 = extract<47:40>(v7559)
  t655 = extract<39:32>(v7559)
  t656 = extract<31:24>(v7559)
  t657 = extract<23:16>(v7559)
  t658 = extract<15:8>(v7559)
  t659 = extract<63:56>(v7611)
  t660 = extract<55:48>(v7611)
  t661 = extract<47:40>(v7611)
  t662 = extract<39:32>(v7611)
  t663 = extract<31:24>(v7611)
  t664 = extract<23:16>(v7611)
  t665 = extract<15:8>(v7611)
  t666 = extract<63:56>(v7704)
  t667 = extract<55:48>(v7704)
  t668 = extract<47:40>(v7704)
  t669 = extract<39:32>(v7704)
  t670 = extract<31:24>(v7704)
  t671 = extract<23:16>(v7704)
  t672 = extract<15:8>(v7704)
  t673 = extract<63:56>(v7637)
  t674 = extract<55:48>(v7637)
  t675 = extract<47:40>(v7637)
  t676 = extract<39:32>(v7637)
  t677 = extract<31:24>(v7637)
  t678 = extract<23:16>(v7637)
  t679 = extract<15:8>(v7637)
  t680 = (((v7730 == 0) ? 0x1 : 0x0) & 0xfe)
  t681 = zext<?>(v7844)
  t682 = extract<63:56>(v7879)
  t683 = extract<55:48>(v7879)
  t684 = extract<47:40>(v7879)
  t685 = extract<39:32>(v7879)
  t686 = extract<31:24>(v7879)
  t687 = extract<23:16>(v7879)
  t688 = extract<15:8>(v7879)
  t689 = extract<63:56>(v8042)
  t690 = extract<55:48>(v8042)
  t691 = extract<47:40>(v8042)
  t692 = extract<39:32>(v8042)
  t693 = extract<31:24>(v8042)
  t694 = extract<23:16>(v8042)
  t695 = extract<15:8>(v8042)
  t696 = extract<63:56>(v8306)
  t697 = extract<55:48>(v8306)
  t698 = extract<47:40>(v8306)
  t699 = extract<39:32>(v8306)
  t700 = extract<31:24>(v8306)
  t701 = extract<23:16>(v8306)
  t702 = extract<15:8>(v8306)
  t703 = extract<63:56>(v8314)
  t704 = extract<55:48>(v8314)
  t705 = extract<47:40>(v8314)
  t706 = extract<39:32>(v8314)
  t707 = extract<31:24>(v8314)
  t708 = extract<23:16>(v8314)
  t709 = extract<15:8>(v8314)
  t710 = extract<63:56>(v8346)
  t711 = extract<55:48>(v8346)
  t712 = extract<47:40>(v8346)
  t713 = extract<39:32>(v8346)
  t714 = extract<31:24>(v8346)
  t715 = extract<23:16>(v8346)
  t716 = extract<15:8>(v8346)
  t717 = extract<63:56>(v8344)
  t718 = extract<55:48>(v8344)
  t719 = extract<47:40>(v8344)
  t720 = extract<39:32>(v8344)
  t721 = extract<31:24>(v8344)
  t722 = extract<23:16>(v8344)
  t723 = extract<15:8>(v8344)
  t724 = extract<63:56>(v8300)
  t725 = extract<55:48>(v8300)
  t726 = extract<47:40>(v8300)
  t727 = extract<39:32>(v8300)
  t728 = extract<31:24>(v8300)
  t729 = extract<23:16>(v8300)
  t730 = extract<15:8>(v8300)
  t731 = extract<7:0>(v8526)
  t732 = (0x2 * extract<7:0>(v8526))
  t733 = (0x3 * extract<7:0>(v8526))
  t734 = (0x4 * extract<7:0>(v8526))
  t735 = (0x5 * extract<7:0>(v8526))
  t736 = (0x6 * extract<7:0>(v8526))
  t737 = (0x7 * extract<7:0>(v8526))
  t738 = (0x8 * extract<7:0>(v8526))
  t739 = (0x9 * extract<7:0>(v8526))
  t740 = (0xa * extract<7:0>(v8526))
  t741 = (0xb * extract<7:0>(v8526))
  t742 = (0xc * extract<7:0>(v8526))
  t743 = (0xd * extract<7:0>(v8526))
  t744 = (0xe * extract<7:0>(v8526))
  t745 = (0xf * extract<7:0>(v8526))
  t746 = (0x10 * extract<7:0>(v8526))
  t747 = (0x11 * extract<7:0>(v8526))
  t748 = (0x12 * extract<7:0>(v8526))
  t749 = (0x13 * extract<7:0>(v8526))
  t750 = (0x14 * extract<7:0>(v8526))
  t751 = (0x15 * extract<7:0>(v8526))
  t752 = (0x16 * extract<7:0>(v8526))
  t753 = (0x17 * extract<7:0>(v8526))
  t754 = (0x18 * extract<7:0>(v8526))
  t755 = (0x19 * extract<7:0>(v8526))
  t756 = (0x1a * extract<7:0>(v8526))
  t757 = (0x1b * extract<7:0>(v8526))
  t758 = (0x1c * extract<7:0>(v8526))
  t759 = (0x1d * extract<7:0>(v8526))
  t760 = (0x1e * extract<7:0>(v8526))
  t761 = (0x1f * extract<7:0>(v8526))
  t762 = (0x20 * extract<7:0>(v8526))
  t763 = (0x21 * extract<7:0>(v8526))
  t764 = (0x22 * extract<7:0>(v8526))
  t765 = (0x23 * extract<7:0>(v8526))
  t766 = (0x24 * extract<7:0>(v8526))
  t767 = (0x25 * extract<7:0>(v8526))
  t768 = (0x26 * extract<7:0>(v8526))
  t769 = (0x27 * extract<7:0>(v8526))
  t770 = (0x28 * extract<7:0>(v8526))
  t771 = (0x29 * extract<7:0>(v8526))
  t772 = (0x2a * extract<7:0>(v8526))
  t773 = (0x2b * extract<7:0>(v8526))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428e3d1e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421f035f: mov rbp, rsp
    rbp = v2770;

    // 0x1421f0369: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1421f0371: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1421f038d: mov rax, rcx
    rax = v2805;

    // 0x1421f0393: mov rdx, rax
    rdx = v2809;

    // 0x1421f03cb: mov r10, r8
    r10 = v2868;

    // 0x1421f03d2: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1421f0410: mov rdx, r8
    rdx = v2943;

    // 0x1421f0413: or rdx, r10
    rdx = v2870;

    // 0x1421f0416: imul rdi, rdx
    rdi = v2829;

    // 0x1421f0420: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1421f0432: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x1421f043e: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1421f044d: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1421f045c: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1421f0468: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1421f0470: mov r11d, dword ptr [r12 + 0x100]
    r11 = t1;

    // 0x1421f0478: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x1421f0480: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1421f048f: mov r14, qword ptr [r12 + 0x170]
    r14 = v2049;

    // 0x1421f049e: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1421f04a7: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1421f04ca: mov r14, rax
    r14 = v2809;

    // 0x1421f04dd: imul r15, rdx
    r15 = v3145;

    // 0x1421f051f: mov r14, rax
    r14 = v2809;

    // 0x1421f0532: imul r15, rdx
    r15 = v3234;

    // 0x1421f0557: mov r11, rax
    r11 = v2809;

    // 0x1421f056a: imul r14, rdx
    r14 = v3292;

    // 0x1421f058f: mov r11, rax
    r11 = v2809;

    // 0x1421f05a2: imul r14, rdx
    r14 = v3354;

    // 0x1421f05eb: mov r11, rax
    r11 = v2809;

    // 0x1421f05fe: imul r14, rdx
    r14 = v3454;

    // 0x1421f0619: mov rdi, qword ptr [r11 + r9]
    rdi = v3401;

    // 0x1421f0621: sub rcx, rbx
    rcx = t2;

    // 0x1421f0624: imul rcx, rdx
    rcx = v3508;

    // 0x1421f0628: mov rcx, qword ptr [rcx + rbx]
    rcx = v3401;

    // 0x1421f065d: mov r12, qword ptr [rbp - 0x18]
    r12 = v2913;

    // 0x1421f0661: imul r9, r12
    r9 = v3561;

    // 0x1421f0678: mov r11, r9
    r11 = v3575;

    // 0x1421f06b4: add r8, r9
    r8 = t3;

    // 0x1421f06be: mov r9, qword ptr [rbp - 0x10]
    r9 = v2868;

    // 0x1421f06c2: imul rdx, r9
    rdx = v3604;

    // 0x1421f06fb: add r11, rdi
    r11 = v3759;

    // 0x1421f070f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3037;

    // 0x1421f0739: imul rdi, r12
    rdi = v3819;

    // 0x1421f075d: imul rax, r9
    rax = v3858;

    // 0x1421f0772: mov r9, r10
    r9 = v3068;

    // 0x1421f0775: xor r9, rdi
    r9 = t4;

    // 0x1421f0778: imul r9, rdi
    r9 = t5;

    // 0x1421f077c: mov rdx, r9
    rdx = v3918;

    // 0x1421f077f: shr rdx, 0x3c
    rdx = t6;

    // 0x1421f0789: mov r15, r9
    r15 = v3918;

    // 0x1421f078e: shr r15, cl
    r15 = t7;

    // 0x1421f0791: mov ecx, edx
    rcx = t8;

    // 0x1421f0793: shr r15, cl
    r15 = t9;

    // 0x1421f0796: xor r15, r9
    r15 = t10;

    // 0x1421f07a3: mov r14, r10
    r14 = v3068;

    // 0x1421f07a6: xor r14, r11
    r14 = t11;

    // 0x1421f07a9: imul r14, r11
    r14 = t12;

    // 0x1421f07ad: mov rdx, r14
    rdx = v3987;

    // 0x1421f07b0: shr rdx, 0x3c
    rdx = t13;

    // 0x1421f07b4: mov r9, r14
    r9 = v3987;

    // 0x1421f07b9: shr r9, cl
    r9 = t14;

    // 0x1421f07bc: mov ecx, edx
    rcx = t15;

    // 0x1421f07be: shr r9, cl
    r9 = t16;

    // 0x1421f07c1: imul r15, rdi
    r15 = t17;

    // 0x1421f07c5: xor r9, r14
    r9 = t18;

    // 0x1421f07c8: imul r9, r11
    r9 = t19;

    // 0x1421f07cc: xor r9, r15
    r9 = t20;

    // 0x1421f07d9: mov r13, r10
    r13 = v3068;

    // 0x1421f07dc: xor r13, r14
    r13 = t21;

    // 0x1421f07df: imul r13, r14
    r13 = t22;

    // 0x1421f07e3: mov rdx, r13
    rdx = v4054;

    // 0x1421f07e6: shr rdx, 0x3c
    rdx = t23;

    // 0x1421f07ea: mov rdi, r13
    rdi = v4054;

    // 0x1421f07ef: shr rdi, cl
    rdi = t24;

    // 0x1421f07f2: mov ecx, edx
    rcx = t25;

    // 0x1421f07f4: shr rdi, cl
    rdi = t26;

    // 0x1421f0801: add r11, r9
    r11 = t27;

    // 0x1421f0804: xor rdi, r13
    rdi = t28;

    // 0x1421f0807: imul rdi, r14
    rdi = t29;

    // 0x1421f080b: xor rdi, r15
    rdi = t30;

    // 0x1421f0818: mov r14, r10
    r14 = v3068;

    // 0x1421f081b: xor r14, r9
    r14 = t31;

    // 0x1421f081e: imul r14, r9
    r14 = t32;

    // 0x1421f0822: mov rdx, r14
    rdx = v4127;

    // 0x1421f0825: shr rdx, 0x3c
    rdx = t33;

    // 0x1421f0829: mov r13, r14
    r13 = v4127;

    // 0x1421f082e: shr r13, cl
    r13 = t34;

    // 0x1421f0831: mov ecx, edx
    rcx = t35;

    // 0x1421f0833: shr r13, cl
    r13 = t36;

    // 0x1421f0840: xor rcx, rdi
    rcx = t37;

    // 0x1421f0843: xor r13, r14
    r13 = t38;

    // 0x1421f0846: imul r13, r9
    r13 = t39;

    // 0x1421f084a: xor r13, r15
    r13 = t40;

    // 0x1421f0857: xor rdx, r13
    rdx = t41;

    // 0x1421f085c: or rdx, rcx
    rdx = t42;

    // 0x1421f085f: sete dil
    rdi = t43;

    // 0x1421f086d: xor r10, r9
    r10 = t44;

    // 0x1421f0870: imul r10, r9
    r10 = t45;

    // 0x1421f0874: mov rdx, r10
    rdx = v4222;

    // 0x1421f0877: shr rdx, 0x3c
    rdx = t46;

    // 0x1421f087b: mov r14, r10
    r14 = v4222;

    // 0x1421f0880: shr r14, cl
    r14 = t47;

    // 0x1421f0883: mov ecx, edx
    rcx = t48;

    // 0x1421f0885: shr r14, cl
    r14 = t49;

    // 0x1421f0888: xor r14, r10
    r14 = t50;

    // 0x1421f088b: imul r14, r9
    r14 = t51;

    // 0x1421f088f: xor r14, r15
    r14 = t52;

    // 0x1421f08a1: sete cl
    rcx = t53;

    // 0x1421f08a4: mov r8, rcx
    r8 = v4291;

    // 0x1421f08b1: mov r10, qword ptr [rbp - 0x60]
    r10 = v3050;

    // 0x1421f08b5: mov r14, r10
    r14 = v4297;

    // 0x1421f08b8: xor r14, r15
    r14 = v4295;

    // 0x1421f08bf: mov rdx, r14
    rdx = v4308;

    // 0x1421f08cc: mov r9, r14
    r9 = v4308;

    // 0x1421f08d1: shr r9, cl
    r9 = v4338;

    // 0x1421f08d9: and r8d, edi
    r8 = t54;

    // 0x1421f08ed: mov r13, r10
    r13 = v4297;

    // 0x1421f08f0: mov rbx, r10
    rbx = v4297;

    // 0x1421f08f3: xor r13, rdi
    r13 = v4377;

    // 0x1421f08fa: mov rdx, r13
    rdx = v4390;

    // 0x1421f0901: mov r10, r13
    r10 = v4390;

    // 0x1421f0906: shr r10, cl
    r10 = v4403;

    // 0x1421f0929: mov r14, rbx
    r14 = v4381;

    // 0x1421f092c: xor r14, rdi
    r14 = v4452;

    // 0x1421f0933: mov rdx, r14
    rdx = v4463;

    // 0x1421f093a: mov r15, r14
    r15 = v4463;

    // 0x1421f093f: shr r15, cl
    r15 = v4476;

    // 0x1421f096b: imul r11, r8
    r11 = t55;

    // 0x1421f097b: mov r8, rsi
    r8 = v2794;

    // 0x1421f097e: mov rsi, r12
    rsi = v3569;

    // 0x1421f0991: sub r9, r11
    r9 = t56;

    // 0x1421f0994: imul r9, rdi
    r9 = v4575;

    // 0x1421f09a9: mov r15, rbx
    r15 = v4381;

    // 0x1421f09ac: xor r15, r14
    r15 = v4596;

    // 0x1421f09b3: mov rdx, r15
    rdx = v4607;

    // 0x1421f09ba: mov r13, r15
    r13 = v4607;

    // 0x1421f09bf: shr r13, cl
    r13 = v4620;

    // 0x1421f09d1: mov r12, rsi
    r12 = v4651;

    // 0x1421f09e9: mov rsi, rdx
    rsi = v4684;

    // 0x1421f09f6: mov r14, rbx
    r14 = v4381;

    // 0x1421f09f9: xor r14, rdi
    r14 = v4688;

    // 0x1421f0a00: mov rdx, r14
    rdx = v4699;

    // 0x1421f0a07: mov r15, r14
    r15 = v4699;

    // 0x1421f0a0c: shr r15, cl
    r15 = v4712;

    // 0x1421f0a28: add r9, r11
    r9 = t57;

    // 0x1421f0a2b: sub r15, r9
    r15 = t58;

    // 0x1421f0a38: add rbx, r15
    rbx = t59;

    // 0x1421f0a49: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3024;

    // 0x1421f0a50: mov r11, r12
    r11 = v4802;

    // 0x1421f0a53: xor r11, r10
    r11 = t60;

    // 0x1421f0a56: imul r11, r10
    r11 = t61;

    // 0x1421f0a5a: mov rdx, r11
    rdx = v4813;

    // 0x1421f0a5d: shr rdx, 0x3c
    rdx = t62;

    // 0x1421f0a68: mov rdi, r11
    rdi = v4813;

    // 0x1421f0a6d: shr rdi, cl
    rdi = t63;

    // 0x1421f0a70: mov ecx, edx
    rcx = t64;

    // 0x1421f0a72: shr rdi, cl
    rdi = t65;

    // 0x1421f0a75: add rbx, r9
    rbx = v4770;

    // 0x1421f0a82: mov r15, r12
    r15 = v4802;

    // 0x1421f0a85: xor r15, r14
    r15 = t66;

    // 0x1421f0a88: imul r15, r14
    r15 = t67;

    // 0x1421f0a8c: mov rdx, r15
    rdx = v4883;

    // 0x1421f0a8f: shr rdx, 0x3c
    rdx = t68;

    // 0x1421f0a93: mov r9, r15
    r9 = v4883;

    // 0x1421f0a98: shr r9, cl
    r9 = t69;

    // 0x1421f0a9b: mov ecx, edx
    rcx = t70;

    // 0x1421f0a9d: shr r9, cl
    r9 = t71;

    // 0x1421f0aa0: xor rdi, r11
    rdi = t72;

    // 0x1421f0aa3: imul rdi, r10
    rdi = t73;

    // 0x1421f0aa7: xor r9, r15
    r9 = t74;

    // 0x1421f0aaa: imul r9, r14
    r9 = t75;

    // 0x1421f0aae: xor rdi, r9
    rdi = t76;

    // 0x1421f0abb: mov r11, r12
    r11 = v4802;

    // 0x1421f0abe: xor r11, r10
    r11 = t77;

    // 0x1421f0ac1: imul r11, r10
    r11 = t78;

    // 0x1421f0ac5: mov rdx, r11
    rdx = v4957;

    // 0x1421f0ac8: shr rdx, 0x3c
    rdx = t79;

    // 0x1421f0acc: mov r14, r11
    r14 = v4957;

    // 0x1421f0ad1: shr r14, cl
    r14 = t80;

    // 0x1421f0ad4: mov ecx, edx
    rcx = t81;

    // 0x1421f0ad6: shr r14, cl
    r14 = t82;

    // 0x1421f0ae3: xor rcx, rdi
    rcx = t83;

    // 0x1421f0ae6: xor r14, r11
    r14 = t84;

    // 0x1421f0ae9: imul r14, r10
    r14 = t85;

    // 0x1421f0aed: xor r14, r9
    r14 = t86;

    // 0x1421f0afa: xor rsi, r14
    rsi = t87;

    // 0x1421f0b00: mov r15, r8
    r15 = v4551;

    // 0x1421f0b03: mov r8, qword ptr [rbp - 0x10]
    r8 = v2868;

    // 0x1421f0b14: sub rdi, rbx
    rdi = t88;

    // 0x1421f0b1e: imul rdi, rdx
    rdi = v5042;

    // 0x1421f0b22: mov r10, rdi
    r10 = v5063;

    // 0x1421f0b25: or rsi, rcx
    rsi = t89;

    // 0x1421f0b2f: sete dil
    rdi = t90;

    // 0x1421f0b33: and dil, r8b
    rdi = t91;

    // 0x1421f0b40: mov r11, r12
    r11 = v4802;

    // 0x1421f0b43: xor r11, rsi
    r11 = t92;

    // 0x1421f0b46: imul r11, rsi
    r11 = t93;

    // 0x1421f0b4a: mov rdx, r11
    rdx = v5107;

    // 0x1421f0b4d: shr rdx, 0x3c
    rdx = t94;

    // 0x1421f0b51: mov r14, r11
    r14 = v5107;

    // 0x1421f0b56: shr r14, cl
    r14 = t95;

    // 0x1421f0b59: mov ecx, edx
    rcx = t96;

    // 0x1421f0b5b: shr r14, cl
    r14 = t97;

    // 0x1421f0b5e: xor r14, r11
    r14 = t98;

    // 0x1421f0b61: imul r14, rsi
    r14 = t99;

    // 0x1421f0b65: xor r14, r9
    r14 = t100;

    // 0x1421f0b72: xor rcx, r14
    rcx = t101;

    // 0x1421f0b81: sete dl
    rdx = t102;

    // 0x1421f0b84: movzx ecx, dil
    rcx = t103;

    // 0x1421f0b88: and edx, ecx
    rdx = t104;

    // 0x1421f0b98: mov rdi, r12
    rdi = v4802;

    // 0x1421f0b9b: xor rdi, rsi
    rdi = t105;

    // 0x1421f0b9e: imul rdi, rsi
    rdi = t106;

    // 0x1421f0ba2: mov rdx, rdi
    rdx = v5217;

    // 0x1421f0ba5: shr rdx, 0x3c
    rdx = t107;

    // 0x1421f0ba9: mov r14, rdi
    r14 = v5217;

    // 0x1421f0bae: shr r14, cl
    r14 = t108;

    // 0x1421f0bb1: mov ecx, edx
    rcx = t109;

    // 0x1421f0bb3: shr r14, cl
    r14 = t110;

    // 0x1421f0bb6: xor r14, rdi
    r14 = t111;

    // 0x1421f0bb9: imul r14, rsi
    r14 = t112;

    // 0x1421f0bbd: xor r14, r9
    r14 = t113;

    // 0x1421f0bc0: sub r14, rbx
    r14 = t114;

    // 0x1421f0bc3: sub r14, r10
    r14 = t115;

    // 0x1421f0bc6: mov r8, r10
    r8 = v5067;

    // 0x1421f0bd7: add r11, r14
    r11 = t116;

    // 0x1421f0be4: mov r9, r12
    r9 = v4802;

    // 0x1421f0be7: xor r9, rdi
    r9 = t117;

    // 0x1421f0bea: imul r9, rdi
    r9 = t118;

    // 0x1421f0bee: mov rdx, r9
    rdx = v5319;

    // 0x1421f0bf1: shr rdx, 0x3c
    rdx = t119;

    // 0x1421f0bf8: mov r10, r15
    r10 = v5029;

    // 0x1421f0c06: mov rsi, r9
    rsi = v5319;

    // 0x1421f0c0b: shr rsi, cl
    rsi = t120;

    // 0x1421f0c0e: mov ecx, edx
    rcx = t121;

    // 0x1421f0c10: shr rsi, cl
    rsi = t122;

    // 0x1421f0c13: xor rsi, r9
    rsi = t123;

    // 0x1421f0c20: mov r15, r12
    r15 = v4802;

    // 0x1421f0c23: xor r15, r14
    r15 = t124;

    // 0x1421f0c26: imul r15, r14
    r15 = t125;

    // 0x1421f0c2a: mov rdx, r15
    rdx = v5401;

    // 0x1421f0c2d: shr rdx, 0x3c
    rdx = t126;

    // 0x1421f0c31: mov r9, r15
    r9 = v5401;

    // 0x1421f0c36: shr r9, cl
    r9 = t127;

    // 0x1421f0c39: mov ecx, edx
    rcx = t128;

    // 0x1421f0c3b: shr r9, cl
    r9 = t129;

    // 0x1421f0c3e: imul rsi, rdi
    rsi = t130;

    // 0x1421f0c42: xor r9, r15
    r9 = t131;

    // 0x1421f0c45: imul r9, r14
    r9 = t132;

    // 0x1421f0c49: xor rsi, r9
    rsi = t133;

    // 0x1421f0c56: mov r14, r12
    r14 = v4802;

    // 0x1421f0c59: xor r14, rdi
    r14 = t134;

    // 0x1421f0c5c: imul r14, rdi
    r14 = t135;

    // 0x1421f0c60: mov rdx, r14
    rdx = v5468;

    // 0x1421f0c63: shr rdx, 0x3c
    rdx = t136;

    // 0x1421f0c67: mov r15, r14
    r15 = v5468;

    // 0x1421f0c6c: shr r15, cl
    r15 = t137;

    // 0x1421f0c6f: mov ecx, edx
    rcx = t138;

    // 0x1421f0c71: shr r15, cl
    r15 = t139;

    // 0x1421f0c7e: xor rcx, rsi
    rcx = t140;

    // 0x1421f0c81: xor r15, r14
    r15 = t141;

    // 0x1421f0c84: imul r15, rdi
    r15 = t142;

    // 0x1421f0c88: xor r15, r9
    r15 = t143;

    // 0x1421f0c95: xor rdx, r15
    rdx = t144;

    // 0x1421f0c98: imul r11, qword ptr [rbp - 0x10]
    r11 = t145;

    // 0x1421f0ca0: mov r10, qword ptr [rbp - 0x20]
    r10 = v3712;

    // 0x1421f0ca7: lea rdi, [r8 + r11]
    rdi = t146;

    // 0x1421f0cab: add rdi, rbx
    rdi = t147;

    // 0x1421f0cb8: sub rsi, rdi
    rsi = t148;

    // 0x1421f0cc7: or rdx, rcx
    rdx = t149;

    // 0x1421f0cca: sete r13b
    r13 = t150;

    // 0x1421f0cd8: mov rdx, r12
    rdx = v4802;

    // 0x1421f0cdb: xor rdx, r8
    rdx = t151;

    // 0x1421f0cde: imul rdx, r8
    rdx = t152;

    // 0x1421f0ce2: mov r14, rdx
    r14 = v5610;

    // 0x1421f0ce5: shr r14, 0x3c
    r14 = t153;

    // 0x1421f0ce9: mov r15, rdx
    r15 = v5610;

    // 0x1421f0cee: shr r15, cl
    r15 = t154;

    // 0x1421f0cf1: mov ecx, r14d
    rcx = t155;

    // 0x1421f0cf4: shr r15, cl
    r15 = t156;

    // 0x1421f0cfa: xor r15, rdx
    r15 = t157;

    // 0x1421f0cfd: imul r15, r8
    r15 = t158;

    // 0x1421f0d01: xor r15, r9
    r15 = t159;

    // 0x1421f0d13: sete dl
    rdx = t160;

    // 0x1421f0d16: mov r15, rdx
    r15 = v5686;

    // 0x1421f0d23: mov r14, r12
    r14 = v4802;

    // 0x1421f0d26: xor r14, r10
    r14 = t161;

    // 0x1421f0d29: imul r14, r10
    r14 = t162;

    // 0x1421f0d2d: mov rdx, r14
    rdx = v5701;

    // 0x1421f0d30: shr rdx, 0x3c
    rdx = t163;

    // 0x1421f0d34: mov r8, r14
    r8 = v5701;

    // 0x1421f0d39: shr r8, cl
    r8 = t164;

    // 0x1421f0d3c: mov ecx, edx
    rcx = t165;

    // 0x1421f0d3e: shr r8, cl
    r8 = t166;

    // 0x1421f0d4c: xor r8, r14
    r8 = t167;

    // 0x1421f0d4f: imul r8, r10
    r8 = t168;

    // 0x1421f0d53: xor r8, r9
    r8 = t169;

    // 0x1421f0d5d: sub r8, rbx
    r8 = t170;

    // 0x1421f0d60: sub r8, qword ptr [rbp - 0x48]
    r8 = t171;

    // 0x1421f0d64: sub r8, r11
    r8 = t172;

    // 0x1421f0d67: sub r8, rsi
    r8 = v5800;

    // 0x1421f0d74: add rcx, r8
    rcx = t173;

    // 0x1421f0d77: add rdi, qword ptr [rbp - 0x90]
    rdi = t174;

    // 0x1421f0d7e: add rdi, rsi
    rdi = v5826;

    // 0x1421f0d8b: add rax, rdi
    rax = t175;

    // 0x1421f0d92: add rax, rcx
    rax = v5844;

    // 0x1421f0d99: mov ecx, r12d
    rcx = t176;

    // 0x1421f0d9c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2998;

    // 0x1421f0da0: and ecx, edx
    rcx = t177;

    // 0x1421f0da2: add ecx, ecx
    rcx = t178;

    // 0x1421f0da4: lea eax, [r12 + rdx]
    rax = t179;

    // 0x1421f0da8: mov rsi, rdx
    rsi = v5878;

    // 0x1421f0dab: mov ebx, eax
    rbx = t179;

    // 0x1421f0dad: sub eax, ecx
    rax = t180;

    // 0x1421f0db3: mov rcx, r12
    rcx = v4802;

    // 0x1421f0db6: shr rcx, 0x1d
    rcx = t181;

    // 0x1421f0dba: and ecx, edx
    rcx = t182;

    // 0x1421f0dc1: mov rdx, rsi
    rdx = v5900;

    // 0x1421f0dc6: and ebx, edi
    rbx = t183;

    // 0x1421f0dc8: and eax, edi
    rax = t184;

    // 0x1421f0dca: mov r9, r12
    r9 = v4802;

    // 0x1421f0dcd: shr r9, 0x1e
    r9 = t185;

    // 0x1421f0dd1: mov r10, rdx
    r10 = v5939;

    // 0x1421f0dd4: mov r13, rdx
    r13 = v5939;

    // 0x1421f0ddb: lea r8d, [r9 + r10]
    r8 = t186;

    // 0x1421f0de6: seta dl
    rdx = t187;

    // 0x1421f0ded: seta sil
    rsi = t188;

    // 0x1421f0df1: add r8d, edx
    r8 = t189;

    // 0x1421f0df4: mov ebx, r8d
    rbx = t189;

    // 0x1421f0df7: and ebx, edi
    rbx = t190;

    // 0x1421f0df9: sub r8d, ecx
    r8 = t191;

    // 0x1421f0dfc: sub r8d, esi
    r8 = t192;

    // 0x1421f0dff: and edi, r8d
    rdi = t193;

    // 0x1421f0e02: shl r8, 0x1e
    r8 = t194;

    // 0x1421f0e06: or rax, r8
    rax = t195;

    // 0x1421f0e09: mov r8, r13
    r8 = v5975;

    // 0x1421f0e10: mov r11, r12
    r11 = v4802;

    // 0x1421f0e13: shr r11, 0x3b
    r11 = t196;

    // 0x1421f0e1a: mov r14, r12
    r14 = v4802;

    // 0x1421f0e1d: shr r14, 0x3c
    r14 = t197;

    // 0x1421f0e28: seta r8b
    r8 = t198;

    // 0x1421f0e2c: add r9d, edx
    r9 = t199;

    // 0x1421f0e36: sete r9b
    r9 = t200;

    // 0x1421f0e3a: and dl, r9b
    rdx = t201;

    // 0x1421f0e3d: or dl, r8b
    rdx = t202;

    // 0x1421f0e42: seta bl
    rbx = t203;

    // 0x1421f0e4f: mov r8, qword ptr [rbp - 0x40]
    r8 = v3771;

    // 0x1421f0e53: mov r9, qword ptr [rbp - 0x38]
    r9 = v3888;

    // 0x1421f0e5b: add ecx, esi
    rcx = t204;

    // 0x1421f0e5d: neg ecx
    rcx = t205;

    // 0x1421f0e65: sete cl
    rcx = t206;

    // 0x1421f0e68: and sil, cl
    rsi = t207;

    // 0x1421f0e6b: or sil, bl
    rsi = t208;

    // 0x1421f0e6e: add sil, r11b
    rsi = t208;

    // 0x1421f0e71: add r13b, r14b
    r13 = t209;

    // 0x1421f0e74: add r13b, dl
    r13 = t210;

    // 0x1421f0e77: sub r13b, sil
    r13 = t211;

    // 0x1421f0e84: and rdx, rax
    rdx = t212;

    // 0x1421f0e87: movzx eax, r13b
    rax = t213;

    // 0x1421f0e8b: shl rax, 0x3c
    rax = t214;

    // 0x1421f0e8f: or rdx, rax
    rdx = t215;

    // 0x1421f0e99: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3495;

    // 0x1421f0e9d: sub rcx, rdx
    rcx = t216;

    // 0x1421f0ea0: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6310;

    // 0x1421f0ea5: add rcx, rdx
    rcx = t217;

    // 0x1421f0ea8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2985;

    // 0x1421f0eac: sub rdx, rcx
    rdx = t218;

    // 0x1421f0eb3: mov rax, qword ptr [rbp - 0x18]
    rax = v4734;

    // 0x1421f0ebb: mov r13, qword ptr [rbp - 0x10]
    r13 = v5188;

    // 0x1421f0ebf: or r13, qword ptr [rbp - 0x68]
    r13 = t219;

    // 0x1421f0ecd: mov edx, r12d
    rdx = t220;

    // 0x1421f0ed0: and edx, r8d
    rdx = t221;

    // 0x1421f0ed3: add edx, edx
    rdx = t222;

    // 0x1421f0ed5: lea r11d, [r12 + r8]
    r11 = t223;

    // 0x1421f0ede: and r11d, esi
    r11 = t224;

    // 0x1421f0ee1: neg edx
    rdx = t225;

    // 0x1421f0ee3: add edx, r12d
    rdx = t226;

    // 0x1421f0ee6: add edx, 0xe8065
    rdx = t227;

    // 0x1421f0eec: and edx, esi
    rdx = t228;

    // 0x1421f0eee: mov r10, r12
    r10 = v4802;

    // 0x1421f0ef1: shr r10, 0x16
    r10 = t229;

    // 0x1421f0ef5: mov rsi, r12
    rsi = v4802;

    // 0x1421f0ef8: shr rsi, 0x15
    rsi = t230;

    // 0x1421f0efc: and esi, 0x3511a
    rsi = t231;

    // 0x1421f0f07: setb dil
    rdi = t232;

    // 0x1421f0f11: seta r9b
    r9 = t233;

    // 0x1421f0f15: add r10d, edi
    r10 = t234;

    // 0x1421f0f1e: lea r8d, [r10 + r14]
    r8 = t235;

    // 0x1421f0f22: mov r11d, r8d
    r11 = t235;

    // 0x1421f0f25: sub r8d, esi
    r8 = t236;

    // 0x1421f0f28: sub r8d, r9d
    r8 = t237;

    // 0x1421f0f2b: mov r15d, r8d
    r15 = t237;

    // 0x1421f0f2e: shl r8, 0x16
    r8 = t238;

    // 0x1421f0f32: or rdx, r8
    rdx = t239;

    // 0x1421f0f3b: and r11d, r8d
    r11 = t240;

    // 0x1421f0f3e: and r15d, r8d
    r15 = t241;

    // 0x1421f0f41: mov rbx, r12
    rbx = v4802;

    // 0x1421f0f44: shr r12, 0x2c
    r12 = t242;

    // 0x1421f0f48: shr rbx, 0x2b
    rbx = t243;

    // 0x1421f0f4c: and ebx, 0xc3047
    rbx = t244;

    // 0x1421f0f5c: sete r8b
    r8 = t245;

    // 0x1421f0f60: and r8d, edi
    r8 = t246;

    // 0x1421f0f68: setb dil
    rdi = t247;

    // 0x1421f0f6c: or edi, r8d
    rdi = t248;

    // 0x1421f0f75: seta r8b
    r8 = t249;

    // 0x1421f0f7c: or esi, r9d
    rsi = t250;

    // 0x1421f0f7f: sete r10b
    r10 = t251;

    // 0x1421f0f83: and r10d, r9d
    r10 = t252;

    // 0x1421f0f86: or r10d, r8d
    r10 = t253;

    // 0x1421f0f89: add r10d, ebx
    r10 = t254;

    // 0x1421f0f8c: add edi, r12d
    rdi = t255;

    // 0x1421f0f8f: sub edi, r10d
    rdi = t256;

    // 0x1421f0f92: add edi, 0x61823
    rdi = t257;

    // 0x1421f0f98: shl rdi, 0x2c
    rdi = t258;

    // 0x1421f0fa6: and rdx, rsi
    rdx = t259;

    // 0x1421f0fa9: sub rdx, rcx
    rdx = t260;

    // 0x1421f0fac: add rdx, rdi
    rdx = t261;

    // 0x1421f0faf: add rcx, rax
    rcx = v6322;

    // 0x1421f0fb2: sub rdx, rax
    rdx = v6758;

    // 0x1421f0fb5: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6332;

    // 0x1421f0fb9: sub rsi, rax
    rsi = v6782;

    // 0x1421f0fbc: imul rdx, r13
    rdx = t262;

    // 0x1421f0fc0: add rcx, rdx
    rcx = t263;

    // 0x1421f0fc3: sub rsi, rdx
    rsi = t264;

    // 0x1421f0fc6: mov rax, qword ptr [rbp - 0x20]
    rax = v5737;

    // 0x1421f0fca: or rax, qword ptr [rbp - 0x58]
    rax = v5573;

    // 0x1421f0fd6: add rsi, rcx
    rsi = v6796;

    // 0x1421f0fea: or r11, qword ptr [rbp - 0xd8]
    r11 = v2943;

    // 0x1421f0ff1: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3050;

    // 0x1421f0ff5: mov rsi, rdi
    rsi = v6882;

    // 0x1421f1006: mov rax, rsi
    rax = v6886;

    // 0x1421f100c: mov rcx, rax
    rcx = v6897;

    // 0x1421f1024: mov r8, rdi
    r8 = v6882;

    // 0x1421f103c: mov r15, r11
    r15 = v6875;

    // 0x1421f103f: or r15, qword ptr [rbp - 0x18]
    r15 = v4734;

    // 0x1421f1048: add rax, rcx
    rax = v6902;

    // 0x1421f1075: mov r13, rax
    r13 = v6970;

    // 0x1421f107c: mov r8, rax
    r8 = v6970;

    // 0x1421f10c5: mov rbx, rax
    rbx = v6970;

    // 0x1421f114a: sub rcx, r15
    rcx = v7362;

    // 0x1421f114d: imul rcx, qword ptr [rbp - 0x40]
    rcx = t265;

    // 0x1421f1152: mov rdx, qword ptr [rbp - 0x28]
    rdx = t266;

    // 0x1421f1156: sub rdx, r15
    rdx = v7392;

    // 0x1421f1159: sub rdx, rcx
    rdx = t267;

    // 0x1421f115c: add r15, r14
    r15 = v7372;

    // 0x1421f115f: add r15, rcx
    r15 = t268;

    // 0x1421f1167: add r15, rdx
    r15 = v7418;

    // 0x1421f1178: mov rax, qword ptr [rbp - 0x60]
    rax = v3050;

    // 0x1421f117c: mov rdx, rax
    rdx = v7451;

    // 0x1421f1183: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3401;

    // 0x1421f118a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5573;

    // 0x1421f118e: mov rsi, rbx
    rsi = v7467;

    // 0x1421f1191: mov r9, qword ptr [rbp - 0x68]
    r9 = v5050;

    // 0x1421f1195: or rsi, r9
    rsi = v7471;

    // 0x1421f1198: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5188;

    // 0x1421f119c: mov r12, qword ptr [rbp - 0x20]
    r12 = v5737;

    // 0x1421f11a0: or rdi, r12
    rdi = v7480;

    // 0x1421f11a3: mov r8, qword ptr [rbp - 0x18]
    r8 = v4734;

    // 0x1421f11a7: or rsi, r8
    rsi = v7473;

    // 0x1421f11aa: or rsi, rdi
    rsi = t269;

    // 0x1421f11ad: mov r10, qword ptr [rbp - 0x70]
    r10 = v4555;

    // 0x1421f11b1: imul rdx, r10
    rdx = v7459;

    // 0x1421f11bf: imul rcx, rsi
    rcx = t270;

    // 0x1421f11c3: or rsi, r10
    rsi = t271;

    // 0x1421f11c6: mov r13, qword ptr [rbp - 0x78]
    r13 = v2998;

    // 0x1421f11ca: mov r15, qword ptr [rbp - 0x98]
    r15 = v6290;

    // 0x1421f11d1: sub r13, r15
    r13 = t272;

    // 0x1421f11d4: imul r13, rsi
    r13 = t273;

    // 0x1421f11d8: add r13, r15
    r13 = t274;

    // 0x1421f11db: or r11, r9
    r11 = v7471;

    // 0x1421f11de: or r11, rbx
    r11 = v7567;

    // 0x1421f11e1: or r11, r8
    r11 = v7574;

    // 0x1421f11e4: or r11, rdi
    r11 = t275;

    // 0x1421f11e7: mov r15, qword ptr [rbp - 0x110]
    r15 = v3011;

    // 0x1421f11ee: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3495;

    // 0x1421f11f2: sub r15, rsi
    r15 = t276;

    // 0x1421f11f5: imul r15, r11
    r15 = t277;

    // 0x1421f11f9: add r15, rsi
    r15 = t278;

    // 0x1421f11fc: imul r11, qword ptr [rbp - 0xf0]
    r11 = t279;

    // 0x1421f1212: add rsi, rdx
    rsi = v7509;

    // 0x1421f1215: add rcx, rsi
    rcx = t280;

    // 0x1421f1229: mov r10, qword ptr [rbp - 0x108]
    r10 = v3070;

    // 0x1421f1230: mov rdi, r10
    rdi = v7654;

    // 0x1421f1233: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2792;

    // 0x1421f123a: sub rdi, r8
    rdi = t281;

    // 0x1421f123d: sub rdi, rdx
    rdi = t282;

    // 0x1421f124a: add rsi, rdi
    rsi = t283;

    // 0x1421f125f: add rdi, r8
    rdi = v7658;

    // 0x1421f1262: add r11, r14
    r11 = t284;

    // 0x1421f1268: mov rax, qword ptr [rbp - 0x50]
    rax = v6855;

    // 0x1421f126e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v5161;

    // 0x1421f1275: or r12, qword ptr [rbp - 0xc0]
    r12 = t285;

    // 0x1421f127c: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x1421f1283: mov r9, qword ptr [rbp - 0x48]
    r9 = v5856;

    // 0x1421f128b: mov r9, qword ptr [rbp - 0x30]
    r9 = v6836;

    // 0x1421f1294: mov r9, qword ptr [rbp - 0x28]
    r9 = v7430;

    // 0x1421f12bf: setne cl
    rcx = t286;

    // 0x1421f12c2: or cl, bl
    rcx = t286;

    // 0x1421f12c4: and cl, al
    rcx = t287;

    // 0x1421f12c6: movzx edi, cl
    rdi = t288;

    // 0x1421f12c9: mov r11, qword ptr [rbp - 0x38]
    r11 = v6814;

    // 0x1421f12cd: or rdi, r11
    rdi = v7846;

    // 0x1421f12d0: imul rdi, rsi
    rdi = t289;

    // 0x1421f12e4: add rdi, rcx
    rdi = t290;

    // 0x1421f12ef: sub r14, r10
    r14 = t291;

    // 0x1421f12f2: mov r8, qword ptr [rbp - 0x70]
    r8 = v4555;

    // 0x1421f12f6: imul r14, r8
    r14 = v7898;

    // 0x1421f12fa: sub rcx, r10
    rcx = t292;

    // 0x1421f12fd: lea rdi, [r14 + r10]
    rdi = t293;

    // 0x1421f1301: sub rcx, r14
    rcx = t294;

    // 0x1421f130e: mov rax, qword ptr [rbp - 0xc8]
    rax = v4359;

    // 0x1421f1315: imul rsi, rax
    rsi = t295;

    // 0x1421f1323: add rdx, rsi
    rdx = t296;

    // 0x1421f1326: imul rdx, r8
    rdx = v7940;

    // 0x1421f132a: mov r10, qword ptr [rbp - 0x118]
    r10 = v3083;

    // 0x1421f1331: sub r10, rdi
    r10 = t297;

    // 0x1421f133e: imul rax, r8
    rax = t298;

    // 0x1421f1342: sub rsi, rdx
    rsi = t299;

    // 0x1421f1345: add r8, rsi
    r8 = t300;

    // 0x1421f1348: mov r9, qword ptr [rbp - 0x18]
    r9 = v4734;

    // 0x1421f1354: sub rcx, r9
    rcx = v7922;

    // 0x1421f1357: imul rcx, qword ptr [rbp - 0x40]
    rcx = t301;

    // 0x1421f135c: add rdi, r9
    rdi = v7920;

    // 0x1421f135f: sub r10, r9
    r10 = v7954;

    // 0x1421f1362: add rdi, rcx
    rdi = t302;

    // 0x1421f1365: sub r10, rcx
    r10 = t303;

    // 0x1421f136c: add r10, rdi
    r10 = v8022;

    // 0x1421f1381: add rcx, qword ptr [rbp - 0xb0]
    rcx = t304;

    // 0x1421f1399: mov r11, qword ptr [rbp - 0x20]
    r11 = v5737;

    // 0x1421f13a1: add rdi, rcx
    rdi = v8073;

    // 0x1421f13ac: sub rsi, r8
    rsi = v7968;

    // 0x1421f13b9: add rcx, rsi
    rcx = t305;

    // 0x1421f13bc: imul rcx, qword ptr [rbp - 0x68]
    rcx = v8116;

    // 0x1421f13c1: sub rsi, rcx
    rsi = t306;

    // 0x1421f13ce: add rdi, rsi
    rdi = t307;

    // 0x1421f13d1: imul rdi, qword ptr [rbp - 0x10]
    rdi = t308;

    // 0x1421f13d6: sub rsi, rdi
    rsi = t309;

    // 0x1421f13e3: add r9, rsi
    r9 = t310;

    // 0x1421f13eb: sub rsi, r9
    rsi = v8150;

    // 0x1421f13f8: add r10, rsi
    r10 = t311;

    // 0x1421f13ff: add rax, qword ptr [rbp - 0x88]
    rax = t312;

    // 0x1421f1406: add rax, rdx
    rax = t313;

    // 0x1421f1409: add rax, r8
    rax = v8202;

    // 0x1421f140c: add rax, rcx
    rax = t314;

    // 0x1421f140f: add rax, rdi
    rax = t315;

    // 0x1421f1412: add rax, r9
    rax = v8226;

    // 0x1421f1415: add rax, r10
    rax = v8234;

    // 0x1421f1422: add rcx, rax
    rcx = t316;

    // 0x1421f1425: add rcx, qword ptr [rbp - 0x48]
    rcx = t317;

    // 0x1421f1430: pop rbp
    rbp = v2057;

    // 0x140398754: mov rsp, r12
    rsp = v7732;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7747;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7760;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7559;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7611;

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
    r9 = v7704;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7637;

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
    rdi = v7879;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8042;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8350;

    // 0x14001603c: mov rax, rcx
    rax = v8294;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8294;

    // 0x140016056: imul r10, r9
    r10 = t318;

    // 0x14001605a: mov rbx, r10
    rbx = v8438;

    // 0x14001605d: shr rbx, 0x20
    rbx = t319;

    // 0x140016061: mov rcx, r10
    rcx = v8438;

    // 0x140016064: shr rcx, 0x3c
    rcx = t320;

    // 0x140016068: shr rbx, cl
    rbx = t321;

    // 0x14001606b: xor rbx, r10
    rbx = t322;

    // 0x14001606e: imul rbx, r9
    rbx = t323;

    // 0x140016072: xor rbx, rax
    rbx = t324;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t325;

    // 0x140016099: xor rdi, rax
    rdi = t326;

    // 0x14001609c: xor rdi, rcx
    rdi = t327;

    // 0x14001609f: imul rbx, rdx
    rbx = t328;

    // 0x1400160aa: sub rax, rbx
    rax = t329;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8513;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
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
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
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
    *(uint8_t*)0x7fff001fee97 = t344;
    *(uint8_t*)0x7fff001fee96 = t345;
    *(uint8_t*)0x7fff001fee95 = t346;
    *(uint8_t*)0x7fff001fee94 = t347;
    *(uint8_t*)0x7fff001fee93 = t348;
    *(uint8_t*)0x7fff001fee92 = t349;
    *(uint8_t*)0x7fff001fee91 = t350;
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
    *(uint8_t*)0x7fff001feecf = t351;
    *(uint8_t*)0x7fff001feece = t352;
    *(uint8_t*)0x7fff001feecd = t353;
    *(uint8_t*)0x7fff001feecc = t354;
    *(uint8_t*)0x7fff001feecb = t355;
    *(uint8_t*)0x7fff001feeca = t356;
    *(uint8_t*)0x7fff001feec9 = t357;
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
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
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
    *(uint8_t*)0x7fff001fef2f = t365;
    *(uint8_t*)0x7fff001fef2e = t366;
    *(uint8_t*)0x7fff001fef2d = t367;
    *(uint8_t*)0x7fff001fef2c = t368;
    *(uint8_t*)0x7fff001fef2b = t369;
    *(uint8_t*)0x7fff001fef2a = t370;
    *(uint8_t*)0x7fff001fef29 = t371;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t372;
    *(uint8_t*)0x7fff001fef3e = t373;
    *(uint8_t*)0x7fff001fef3d = t374;
    *(uint8_t*)0x7fff001fef3c = t375;
    *(uint8_t*)0x7fff001fef3b = t376;
    *(uint8_t*)0x7fff001fef3a = t377;
    *(uint8_t*)0x7fff001fef39 = t378;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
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
    *(uint8_t*)0x7fff001fef67 = t386;
    *(uint8_t*)0x7fff001fef66 = t387;
    *(uint8_t*)0x7fff001fef65 = t388;
    *(uint8_t*)0x7fff001fef64 = t389;
    *(uint8_t*)0x7fff001fef63 = t390;
    *(uint8_t*)0x7fff001fef62 = t391;
    *(uint8_t*)0x7fff001fef61 = t392;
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
    *(uint8_t*)0x7fff001fef97 = t393;
    *(uint8_t*)0x7fff001fef96 = t394;
    *(uint8_t*)0x7fff001fef95 = t395;
    *(uint8_t*)0x7fff001fef94 = t396;
    *(uint8_t*)0x7fff001fef93 = t397;
    *(uint8_t*)0x7fff001fef92 = t398;
    *(uint8_t*)0x7fff001fef91 = t399;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t400;
    *(uint8_t*)0x7fff001fef9e = t401;
    *(uint8_t*)0x7fff001fef9d = t402;
    *(uint8_t*)0x7fff001fef9c = t403;
    *(uint8_t*)0x7fff001fef9b = t404;
    *(uint8_t*)0x7fff001fef9a = t405;
    *(uint8_t*)0x7fff001fef99 = t406;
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
    *(uint8_t*)0x7fff001fefb7 = t407;
    *(uint8_t*)0x7fff001fefb6 = t408;
    *(uint8_t*)0x7fff001fefb5 = t409;
    *(uint8_t*)0x7fff001fefb4 = t410;
    *(uint8_t*)0x7fff001fefb3 = t411;
    *(uint8_t*)0x7fff001fefb2 = t412;
    *(uint8_t*)0x7fff001fefb1 = t413;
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

    // 0x1403b3785: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428e3d2f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428e3d40: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421f035e: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421f03b0: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1a8a48e796b1173;

    // 0x1421f03b3: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1421f03c4: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x1a8a48e796b1174;

    // 0x1421f03ce: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x1421f03d6: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xaf;
    *(uint8_t*)0x7fff001feda6 = 0x71;
    *(uint8_t*)0x7fff001feda5 = 0xaa;
    *(uint8_t*)0x7fff001feda4 = 0xc;
    *(uint8_t*)0x7fff001feda3 = 0x9d;
    *(uint8_t*)0x7fff001feda2 = 0x9;
    *(uint8_t*)0x7fff001feda1 = 0x37;
    *(uint64_t*)0x7fff001feda0 = v2883;

    // 0x1421f03ea: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x33d6b065c4c84e70;

    // 0x1421f03f1: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2913;

    // 0x1421f0402: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x33d6b065c4c84e6f;

    // 0x1421f0409: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2943;

    // 0x1421f0425: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t414;
    *(uint8_t*)0x7fff001fee06 = t415;
    *(uint8_t*)0x7fff001fee05 = t416;
    *(uint8_t*)0x7fff001fee04 = t417;
    *(uint8_t*)0x7fff001fee03 = t418;
    *(uint8_t*)0x7fff001fee02 = t419;
    *(uint8_t*)0x7fff001fee01 = t420;
    *(uint64_t*)0x7fff001fee00 = v2985;

    // 0x1421f042e: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2998;

    // 0x1421f0437: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t421;
    *(uint8_t*)0x7fff001fed26 = t422;
    *(uint8_t*)0x7fff001fed25 = t423;
    *(uint8_t*)0x7fff001fed24 = t424;
    *(uint8_t*)0x7fff001fed23 = t425;
    *(uint8_t*)0x7fff001fed22 = t426;
    *(uint8_t*)0x7fff001fed21 = t427;
    *(uint64_t*)0x7fff001fed20 = v3011;

    // 0x1421f0446: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t428;
    *(uint8_t*)0x7fff001fed96 = t429;
    *(uint8_t*)0x7fff001fed95 = t430;
    *(uint8_t*)0x7fff001fed94 = t431;
    *(uint8_t*)0x7fff001fed93 = t432;
    *(uint8_t*)0x7fff001fed92 = t433;
    *(uint8_t*)0x7fff001fed91 = t434;
    *(uint64_t*)0x7fff001fed90 = v3024;

    // 0x1421f0455: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3037;

    // 0x1421f0464: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3050;

    // 0x1421f0470: mov r11d, dword ptr [r12 + 0x100]
    *(bytes<0>*)<sym> = t435;

    // 0x1421f0488: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t436;
    *(uint8_t*)0x7fff001fed2e = t437;
    *(uint8_t*)0x7fff001fed2d = t438;
    *(uint8_t*)0x7fff001fed2c = t439;
    *(uint8_t*)0x7fff001fed2b = t440;
    *(uint8_t*)0x7fff001fed2a = t441;
    *(uint8_t*)0x7fff001fed29 = t442;
    *(uint64_t*)0x7fff001fed28 = v3070;

    // 0x1421f0497: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t443;
    *(uint8_t*)0x7fff001fed1e = t444;
    *(uint8_t*)0x7fff001fed1d = t445;
    *(uint8_t*)0x7fff001fed1c = t446;
    *(uint8_t*)0x7fff001fed1b = t447;
    *(uint8_t*)0x7fff001fed1a = t448;
    *(uint8_t*)0x7fff001fed19 = t449;
    *(uint64_t*)0x7fff001fed18 = v3083;

    // 0x1421f04a3: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t450;
    *(uint8_t*)0x7fff001fee0e = t451;
    *(uint8_t*)0x7fff001fee0d = t452;
    *(uint8_t*)0x7fff001fee0c = t453;
    *(uint8_t*)0x7fff001fee0b = t454;
    *(uint8_t*)0x7fff001fee0a = t455;
    *(uint8_t*)0x7fff001fee09 = t456;
    *(uint64_t*)0x7fff001fee08 = v3096;

    // 0x1421f04b9: mov qword ptr [r14 + r9], r15
    *(uint8_t*)0x7fff001fed17 = t421;
    *(uint8_t*)0x7fff001fed16 = t422;
    *(uint8_t*)0x7fff001fed15 = t423;
    *(uint8_t*)0x7fff001fed14 = t424;
    *(uint8_t*)0x7fff001fed13 = t425;
    *(uint8_t*)0x7fff001fed12 = t426;
    *(uint8_t*)0x7fff001fed11 = t427;
    *(uint64_t*)0x7fff001fed10 = v3011;

    // 0x1421f050e: mov qword ptr [r14 + r9], r15
    *(uint64_t*)0x7fff001fed10 = v3192;

    // 0x1421f0546: mov dword ptr [r14 + r9], r11d
    *(uint8_t*)0x7fff001fed13 = t383;
    *(uint8_t*)0x7fff001fed12 = t384;
    *(uint8_t*)0x7fff001fed11 = t385;
    *(uint32_t*)0x7fff001fed10 = v3065;

    // 0x1421f057e: mov qword ptr [r11 + r9], rdi
    *(uint8_t*)0x7fff001fed17 = t436;
    *(uint8_t*)0x7fff001fed16 = t437;
    *(uint8_t*)0x7fff001fed15 = t438;
    *(uint8_t*)0x7fff001fed14 = t439;
    *(uint8_t*)0x7fff001fed13 = t440;
    *(uint8_t*)0x7fff001fed12 = t441;
    *(uint8_t*)0x7fff001fed11 = t442;
    *(uint64_t*)0x7fff001fed10 = v3070;

    // 0x1421f05c9: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xf;
    *(uint8_t*)0x7fff001fed3e = 0x2d;
    *(uint8_t*)0x7fff001fed3d = 0x2f;
    *(uint8_t*)0x7fff001fed3c = 0x97;
    *(uint8_t*)0x7fff001fed3b = 0x6;
    *(uint8_t*)0x7fff001fed3a = 0x80;
    *(uint8_t*)0x7fff001fed39 = 0x33;
    *(uint64_t*)0x7fff001fed38 = v3401;

    // 0x1421f05da: mov qword ptr [r11 + r9], rdi
    *(uint8_t*)0x7fff001fed17 = 0xf;
    *(uint8_t*)0x7fff001fed16 = 0x2d;
    *(uint8_t*)0x7fff001fed15 = 0x2f;
    *(uint8_t*)0x7fff001fed14 = 0x97;
    *(uint8_t*)0x7fff001fed13 = 0x6;
    *(uint8_t*)0x7fff001fed12 = 0x80;
    *(uint8_t*)0x7fff001fed11 = 0x33;
    *(uint64_t*)0x7fff001fed10 = v3401;

    // 0x1421f0605: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1421f061d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xf;
    *(uint8_t*)0x7fff001fedb6 = 0x2d;
    *(uint8_t*)0x7fff001fedb5 = 0x2f;
    *(uint8_t*)0x7fff001fedb4 = 0x97;
    *(uint8_t*)0x7fff001fedb3 = 0x6;
    *(uint8_t*)0x7fff001fedb2 = 0x80;
    *(uint8_t*)0x7fff001fedb1 = 0x33;
    *(uint64_t*)0x7fff001fedb0 = v3495;

    // 0x1421f0649: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1421f0695: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0xf5;
    *(uint8_t*)0x7fff001fed56 = 0x88;
    *(uint8_t*)0x7fff001fed55 = 0xc2;
    *(uint8_t*)0x7fff001fed54 = 0xe4;
    *(uint8_t*)0x7fff001fed53 = 0xcb;
    *(uint8_t*)0x7fff001fed52 = 0x12;
    *(uint8_t*)0x7fff001fed51 = 0x5c;
    *(uint64_t*)0x7fff001fed50 = v3614;

    // 0x1421f06a9: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0xef;
    *(uint8_t*)0x7fff001fed66 = 0x33;
    *(uint8_t*)0x7fff001fed65 = 0xae;
    *(uint8_t*)0x7fff001fed64 = 0x27;
    *(uint8_t*)0x7fff001fed63 = 0xf5;
    *(uint8_t*)0x7fff001fed62 = 0x9f;
    *(uint8_t*)0x7fff001fed61 = 0xbb;
    *(uint64_t*)0x7fff001fed60 = v3634;

    // 0x1421f06b0: add qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t457;
    *(uint8_t*)0x7fff001fee0e = t458;
    *(uint8_t*)0x7fff001fee0d = t459;
    *(uint8_t*)0x7fff001fee0c = t460;
    *(uint8_t*)0x7fff001fee0b = t461;
    *(uint8_t*)0x7fff001fee0a = t462;
    *(uint8_t*)0x7fff001fee09 = t463;
    *(uint64_t*)0x7fff001fee08 = t266;

    // 0x1421f06b7: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t464;
    *(uint8_t*)0x7fff001fed46 = t465;
    *(uint8_t*)0x7fff001fed45 = t466;
    *(uint8_t*)0x7fff001fed44 = t467;
    *(uint8_t*)0x7fff001fed43 = t468;
    *(uint8_t*)0x7fff001fed42 = t469;
    *(uint8_t*)0x7fff001fed41 = t470;
    *(uint64_t*)0x7fff001fed40 = v3670;

    // 0x1421f06d3: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0xf833a9853df0f184;

    // 0x1421f06da: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3712;

    // 0x1421f06fe: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3771;

    // 0x1421f0764: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3888;

    // 0x1421f0791: mov ecx, edx
    *(bytes<0>*)<sym> = t471;

    // 0x1421f07bc: mov ecx, edx
    *(bytes<0>*)<sym> = t472;

    // 0x1421f07f2: mov ecx, edx
    *(bytes<0>*)<sym> = t473;

    // 0x1421f0831: mov ecx, edx
    *(bytes<0>*)<sym> = t474;

    // 0x1421f0883: mov ecx, edx
    *(bytes<0>*)<sym> = t475;

    // 0x1421f089e: cmp r14, rax
    *(bytes<0>*)<sym> = t476;

    // 0x1421f08d9: and r8d, edi
    *(bytes<0>*)<sym> = t477;

    // 0x1421f08dc: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t478;
    *(uint8_t*)0x7fff001fed6e = t479;
    *(uint8_t*)0x7fff001fed6d = t480;
    *(uint8_t*)0x7fff001fed6c = t481;
    *(uint8_t*)0x7fff001fed6b = t482;
    *(uint8_t*)0x7fff001fed6a = t483;
    *(uint8_t*)0x7fff001fed69 = t484;
    *(uint64_t*)0x7fff001fed68 = v4359;

    // 0x1421f0983: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4555;

    // 0x1421f09e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x47f2caa61947c14c;

    // 0x1421f0a1a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4734;

    // 0x1421f0a70: mov ecx, edx
    *(bytes<0>*)<sym> = t485;

    // 0x1421f0a9b: mov ecx, edx
    *(bytes<0>*)<sym> = t486;

    // 0x1421f0ad4: mov ecx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x1421f0b1a: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5050;

    // 0x1421f0b28: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t488;
    *(uint8_t*)0x7fff001fed76 = t489;
    *(uint8_t*)0x7fff001fed75 = t490;
    *(uint8_t*)0x7fff001fed74 = t491;
    *(uint8_t*)0x7fff001fed73 = t492;
    *(uint8_t*)0x7fff001fed72 = t493;
    *(uint8_t*)0x7fff001fed71 = t494;
    *(uint64_t*)0x7fff001fed70 = v5069;

    // 0x1421f0b59: mov ecx, edx
    *(bytes<0>*)<sym> = t495;

    // 0x1421f0b75: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t496;
    *(uint8_t*)0x7fff001fed7e = t497;
    *(uint8_t*)0x7fff001fed7d = t498;
    *(uint8_t*)0x7fff001fed7c = t499;
    *(uint8_t*)0x7fff001fed7b = t500;
    *(uint8_t*)0x7fff001fed7a = t501;
    *(uint8_t*)0x7fff001fed79 = t502;
    *(uint64_t*)0x7fff001fed78 = v5161;

    // 0x1421f0b84: movzx ecx, dil
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x1421f0b88: and edx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x1421f0b8a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t506;
    *(uint8_t*)0x7fff001fee26 = t507;
    *(uint8_t*)0x7fff001fee25 = t508;
    *(uint8_t*)0x7fff001fee24 = t509;
    *(uint8_t*)0x7fff001fee23 = t510;
    *(uint8_t*)0x7fff001fee22 = t511;
    *(uint8_t*)0x7fff001fee21 = t512;
    *(uint64_t*)0x7fff001fee20 = v5188;

    // 0x1421f0bb1: mov ecx, edx
    *(bytes<0>*)<sym> = t513;

    // 0x1421f0bc9: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t514;
    *(uint8_t*)0x7fff001fedee = t515;
    *(uint8_t*)0x7fff001feded = t516;
    *(uint8_t*)0x7fff001fedec = t517;
    *(uint8_t*)0x7fff001fedeb = t518;
    *(uint8_t*)0x7fff001fedea = t519;
    *(uint8_t*)0x7fff001fede9 = t520;
    *(uint64_t*)0x7fff001fede8 = v5067;

    // 0x1421f0bfb: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xb1;
    *(uint8_t*)0x7fff001fed8e = 0x32;
    *(uint8_t*)0x7fff001fed8d = 0xf6;
    *(uint8_t*)0x7fff001fed8c = 0x36;
    *(uint8_t*)0x7fff001fed8b = 0x8f;
    *(uint8_t*)0x7fff001fed8a = 0x48;
    *(uint8_t*)0x7fff001fed89 = 0x52;
    *(uint64_t*)0x7fff001fed88 = v5029;

    // 0x1421f0c0e: mov ecx, edx
    *(bytes<0>*)<sym> = t521;

    // 0x1421f0c39: mov ecx, edx
    *(bytes<0>*)<sym> = t522;

    // 0x1421f0c6f: mov ecx, edx
    *(bytes<0>*)<sym> = t523;

    // 0x1421f0cbf: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5573;

    // 0x1421f0cf1: mov ecx, r14d
    *(bytes<0>*)<sym> = t524;

    // 0x1421f0d10: cmp r15, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x1421f0d3c: mov ecx, edx
    *(bytes<0>*)<sym> = t526;

    // 0x1421f0d48: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5737;

    // 0x1421f0d56: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t527;
    *(uint8_t*)0x7fff001fed86 = t528;
    *(uint8_t*)0x7fff001fed85 = t529;
    *(uint8_t*)0x7fff001fed84 = t530;
    *(uint8_t*)0x7fff001fed83 = t531;
    *(uint8_t*)0x7fff001fed82 = t532;
    *(uint8_t*)0x7fff001fed81 = t533;
    *(uint64_t*)0x7fff001fed80 = v5766;

    // 0x1421f0d95: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t534;
    *(uint8_t*)0x7fff001fedee = t535;
    *(uint8_t*)0x7fff001feded = t536;
    *(uint8_t*)0x7fff001fedec = t537;
    *(uint8_t*)0x7fff001fedeb = t538;
    *(uint8_t*)0x7fff001fedea = t539;
    *(uint8_t*)0x7fff001fede9 = t540;
    *(uint64_t*)0x7fff001fede8 = v5856;

    // 0x1421f0d99: mov ecx, r12d
    *(bytes<0>*)<sym> = t541;

    // 0x1421f0da0: and ecx, edx
    *(bytes<0>*)<sym> = t542;

    // 0x1421f0da2: add ecx, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x1421f0da4: lea eax, [r12 + rdx]
    *(bytes<0>*)<sym> = t544;

    // 0x1421f0dad: sub eax, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x1421f0dba: and ecx, edx
    *(bytes<0>*)<sym> = t546;

    // 0x1421f0dc6: and ebx, edi
    *(bytes<0>*)<sym> = t547;

    // 0x1421f0dc8: and eax, edi
    *(bytes<0>*)<sym> = t548;

    // 0x1421f0ddb: lea r8d, [r9 + r10]
    *(bytes<0>*)<sym> = t549;

    // 0x1421f0de4: cmp esi, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x1421f0deb: cmp eax, ebx
    *(bytes<0>*)<sym> = t551;

    // 0x1421f0df1: add r8d, edx
    *(bytes<0>*)<sym> = t552;

    // 0x1421f0df7: and ebx, edi
    *(bytes<0>*)<sym> = t553;

    // 0x1421f0df9: sub r8d, ecx
    *(bytes<0>*)<sym> = t554;

    // 0x1421f0dfc: sub r8d, esi
    *(bytes<0>*)<sym> = t555;

    // 0x1421f0dff: and edi, r8d
    *(bytes<0>*)<sym> = t556;

    // 0x1421f0e25: cmp r10d, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x1421f0e2c: add r9d, edx
    *(bytes<0>*)<sym> = t558;

    // 0x1421f0e2f: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t559;

    // 0x1421f0e40: cmp edi, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x1421f0e57: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6184;

    // 0x1421f0e5b: add ecx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x1421f0e5d: neg ecx
    *(bytes<0>*)<sym> = t562;

    // 0x1421f0e5f: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t563;

    // 0x1421f0e87: movzx eax, r13b
    *(bytes<0>*)<sym> = t564;
    *(bytes<0>*)<sym> = t565;

    // 0x1421f0e92: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t566;
    *(uint8_t*)0x7fff001fed9e = t567;
    *(uint8_t*)0x7fff001fed9d = t568;
    *(uint8_t*)0x7fff001fed9c = t569;
    *(uint8_t*)0x7fff001fed9b = t570;
    *(uint8_t*)0x7fff001fed9a = t571;
    *(uint8_t*)0x7fff001fed99 = t572;
    *(uint64_t*)0x7fff001fed98 = v6290;

    // 0x1421f0eaf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t573;
    *(uint8_t*)0x7fff001fee06 = t574;
    *(uint8_t*)0x7fff001fee05 = t575;
    *(uint8_t*)0x7fff001fee04 = t576;
    *(uint8_t*)0x7fff001fee03 = t577;
    *(uint8_t*)0x7fff001fee02 = t578;
    *(uint8_t*)0x7fff001fee01 = t579;
    *(uint64_t*)0x7fff001fee00 = v6332;

    // 0x1421f0ec3: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t580;
    *(uint8_t*)0x7fff001fedf6 = t581;
    *(uint8_t*)0x7fff001fedf5 = t582;
    *(uint8_t*)0x7fff001fedf4 = t583;
    *(uint8_t*)0x7fff001fedf3 = t584;
    *(uint8_t*)0x7fff001fedf2 = t585;
    *(uint8_t*)0x7fff001fedf1 = t586;
    *(uint64_t*)0x7fff001fedf0 = v6359;

    // 0x1421f0ecd: mov edx, r12d
    *(bytes<0>*)<sym> = t541;

    // 0x1421f0ed0: and edx, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x1421f0ed3: add edx, edx
    *(bytes<0>*)<sym> = t588;

    // 0x1421f0ed5: lea r11d, [r12 + r8]
    *(bytes<0>*)<sym> = t589;

    // 0x1421f0ede: and r11d, esi
    *(bytes<0>*)<sym> = t590;

    // 0x1421f0ee1: neg edx
    *(bytes<0>*)<sym> = t591;

    // 0x1421f0ee3: add edx, r12d
    *(bytes<0>*)<sym> = t592;

    // 0x1421f0ee6: add edx, 0xe8065
    *(bytes<0>*)<sym> = t593;

    // 0x1421f0eec: and edx, esi
    *(bytes<0>*)<sym> = t594;

    // 0x1421f0efc: and esi, 0x3511a
    *(bytes<0>*)<sym> = t595;

    // 0x1421f0f04: cmp r11d, r8d
    *(bytes<0>*)<sym> = t596;

    // 0x1421f0f0e: cmp edx, r11d
    *(bytes<0>*)<sym> = t597;

    // 0x1421f0f15: add r10d, edi
    *(bytes<0>*)<sym> = t598;

    // 0x1421f0f1e: lea r8d, [r10 + r14]
    *(bytes<0>*)<sym> = t599;

    // 0x1421f0f25: sub r8d, esi
    *(bytes<0>*)<sym> = t600;

    // 0x1421f0f28: sub r8d, r9d
    *(bytes<0>*)<sym> = t601;

    // 0x1421f0f3b: and r11d, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x1421f0f3e: and r15d, r8d
    *(bytes<0>*)<sym> = t603;

    // 0x1421f0f4c: and ebx, 0xc3047
    *(bytes<0>*)<sym> = t604;

    // 0x1421f0f55: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = t605;

    // 0x1421f0f60: and r8d, edi
    *(bytes<0>*)<sym> = t606;

    // 0x1421f0f65: cmp r11d, r14d
    *(bytes<0>*)<sym> = t607;

    // 0x1421f0f6c: or edi, r8d
    *(bytes<0>*)<sym> = t608;

    // 0x1421f0f72: cmp r15d, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x1421f0f7c: or esi, r9d
    *(bytes<0>*)<sym> = t610;

    // 0x1421f0f83: and r10d, r9d
    *(bytes<0>*)<sym> = t611;

    // 0x1421f0f86: or r10d, r8d
    *(bytes<0>*)<sym> = t612;

    // 0x1421f0f89: add r10d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x1421f0f8c: add edi, r12d
    *(bytes<0>*)<sym> = t614;

    // 0x1421f0f8f: sub edi, r10d
    *(bytes<0>*)<sym> = t615;

    // 0x1421f0f92: add edi, 0x61823
    *(bytes<0>*)<sym> = t616;

    // 0x1421f0fce: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6814;

    // 0x1421f0fd9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t617;
    *(uint8_t*)0x7fff001fee06 = t618;
    *(uint8_t*)0x7fff001fee05 = t619;
    *(uint8_t*)0x7fff001fee04 = t620;
    *(uint8_t*)0x7fff001fee03 = t621;
    *(uint8_t*)0x7fff001fee02 = t622;
    *(uint8_t*)0x7fff001fee01 = t623;
    *(uint64_t*)0x7fff001fee00 = v6836;

    // 0x1421f0fe2: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6855;

    // 0x1421f108d: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f1097: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f10d9: test r13d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f10e9: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f10f3: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f1102: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421f116a: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t624;
    *(uint8_t*)0x7fff001fee0e = t625;
    *(uint8_t*)0x7fff001fee0d = t626;
    *(uint8_t*)0x7fff001fee0c = t627;
    *(uint8_t*)0x7fff001fee0b = t628;
    *(uint8_t*)0x7fff001fee0a = t629;
    *(uint8_t*)0x7fff001fee09 = t630;
    *(uint64_t*)0x7fff001fee08 = v7430;

    // 0x1421f1287: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t631;
    *(uint8_t*)0x7fff001fee46 = t632;
    *(uint8_t*)0x7fff001fee45 = t633;
    *(uint8_t*)0x7fff001fee44 = t634;
    *(uint8_t*)0x7fff001fee43 = t635;
    *(uint8_t*)0x7fff001fee42 = t636;
    *(uint8_t*)0x7fff001fee41 = t637;
    *(uint64_t*)0x7fff001fee40 = v7734;

    // 0x1421f128f: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t638;
    *(uint8_t*)0x7fff001fee4e = t639;
    *(uint8_t*)0x7fff001fee4d = t640;
    *(uint8_t*)0x7fff001fee4c = t641;
    *(uint8_t*)0x7fff001fee4b = t642;
    *(uint8_t*)0x7fff001fee4a = t643;
    *(uint8_t*)0x7fff001fee49 = t644;
    *(uint64_t*)0x7fff001fee48 = v7747;

    // 0x1421f1298: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t645;
    *(uint8_t*)0x7fff001fee76 = t646;
    *(uint8_t*)0x7fff001fee75 = t647;
    *(uint8_t*)0x7fff001fee74 = t648;
    *(uint8_t*)0x7fff001fee73 = t649;
    *(uint8_t*)0x7fff001fee72 = t650;
    *(uint8_t*)0x7fff001fee71 = t651;
    *(uint64_t*)0x7fff001fee70 = v7760;

    // 0x1421f129d: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t652;
    *(uint8_t*)0x7fff001fee8e = t653;
    *(uint8_t*)0x7fff001fee8d = t654;
    *(uint8_t*)0x7fff001fee8c = t655;
    *(uint8_t*)0x7fff001fee8b = t656;
    *(uint8_t*)0x7fff001fee8a = t657;
    *(uint8_t*)0x7fff001fee89 = t658;
    *(uint64_t*)0x7fff001fee88 = v7559;

    // 0x1421f12a2: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t659;
    *(uint8_t*)0x7fff001fee96 = t660;
    *(uint8_t*)0x7fff001fee95 = t661;
    *(uint8_t*)0x7fff001fee94 = t662;
    *(uint8_t*)0x7fff001fee93 = t663;
    *(uint8_t*)0x7fff001fee92 = t664;
    *(uint8_t*)0x7fff001fee91 = t665;
    *(uint64_t*)0x7fff001fee90 = v7611;

    // 0x1421f12a7: mov qword ptr [r12 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7696;

    // 0x1421f12af: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t666;
    *(uint8_t*)0x7fff001fef2e = t667;
    *(uint8_t*)0x7fff001fef2d = t668;
    *(uint8_t*)0x7fff001fef2c = t669;
    *(uint8_t*)0x7fff001fef2b = t670;
    *(uint8_t*)0x7fff001fef2a = t671;
    *(uint8_t*)0x7fff001fef29 = t672;
    *(uint64_t*)0x7fff001fef28 = v7704;

    // 0x1421f12b7: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t673;
    *(uint8_t*)0x7fff001fef36 = t674;
    *(uint8_t*)0x7fff001fef35 = t675;
    *(uint8_t*)0x7fff001fef34 = t676;
    *(uint8_t*)0x7fff001fef33 = t677;
    *(uint8_t*)0x7fff001fef32 = t678;
    *(uint8_t*)0x7fff001fef31 = t679;
    *(uint64_t*)0x7fff001fef30 = v7637;

    // 0x1421f12c6: movzx edi, cl
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x1421f12e7: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t682;
    *(uint8_t*)0x7fff001fef9e = t683;
    *(uint8_t*)0x7fff001fef9d = t684;
    *(uint8_t*)0x7fff001fef9c = t685;
    *(uint8_t*)0x7fff001fef9b = t686;
    *(uint8_t*)0x7fff001fef9a = t687;
    *(uint8_t*)0x7fff001fef99 = t688;
    *(uint64_t*)0x7fff001fef98 = v7879;

    // 0x1421f136f: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t689;
    *(uint8_t*)0x7fff001fefb6 = t690;
    *(uint8_t*)0x7fff001fefb5 = t691;
    *(uint8_t*)0x7fff001fefb4 = t692;
    *(uint8_t*)0x7fff001fefb3 = t693;
    *(uint8_t*)0x7fff001fefb2 = t694;
    *(uint8_t*)0x7fff001fefb1 = t695;
    *(uint64_t*)0x7fff001fefb0 = v8042;

    // 0x1421f13a4: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v8087;

    // 0x140398757: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x87;
    *(uint64_t*)0x7fff001fee38 = 0x14039875c;

    // 0x140398764: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x87;
    *(uint64_t*)0x7fff001feff8 = 0x140398768;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t696;
    *(uint8_t*)0x7fff001feff6 = t697;
    *(uint8_t*)0x7fff001feff5 = t698;
    *(uint8_t*)0x7fff001feff4 = t699;
    *(uint8_t*)0x7fff001feff3 = t700;
    *(uint8_t*)0x7fff001feff2 = t701;
    *(uint8_t*)0x7fff001feff1 = t702;
    *(uint64_t*)0x7fff001feff0 = v8306;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t703;
    *(uint8_t*)0x7fff001fefee = t704;
    *(uint8_t*)0x7fff001fefed = t705;
    *(uint8_t*)0x7fff001fefec = t706;
    *(uint8_t*)0x7fff001fefeb = t707;
    *(uint8_t*)0x7fff001fefea = t708;
    *(uint8_t*)0x7fff001fefe9 = t709;
    *(uint64_t*)0x7fff001fefe8 = v8314;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t710;
    *(uint8_t*)0x7fff001fefe6 = t711;
    *(uint8_t*)0x7fff001fefe5 = t712;
    *(uint8_t*)0x7fff001fefe4 = t713;
    *(uint8_t*)0x7fff001fefe3 = t714;
    *(uint8_t*)0x7fff001fefe2 = t715;
    *(uint8_t*)0x7fff001fefe1 = t716;
    *(uint64_t*)0x7fff001fefe0 = v8346;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t717;
    *(uint8_t*)0x7fff001fefde = t718;
    *(uint8_t*)0x7fff001fefdd = t719;
    *(uint8_t*)0x7fff001fefdc = t720;
    *(uint8_t*)0x7fff001fefdb = t721;
    *(uint8_t*)0x7fff001fefda = t722;
    *(uint8_t*)0x7fff001fefd9 = t723;
    *(uint64_t*)0x7fff001fefd8 = v8344;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff0c7 = t724;
    *(uint8_t*)0x7fff001ff0c6 = t725;
    *(uint8_t*)0x7fff001ff0c5 = t726;
    *(uint8_t*)0x7fff001ff0c4 = t727;
    *(uint8_t*)0x7fff001ff0c3 = t728;
    *(uint8_t*)0x7fff001ff0c2 = t729;
    *(uint8_t*)0x7fff001ff0c1 = t730;
    *(uint64_t*)0x7fff001ff0c0 = v8300;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x897ae6a150156180: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t731;
    *(uint8_t*)0x897ae6a150156180 = t731;

    // 0x897ae6a150156182: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t732;
    *(uint8_t*)0x897ae6a150156180 = t732;

    // 0x897ae6a150156184: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t733;
    *(uint8_t*)0x897ae6a150156180 = t733;

    // 0x897ae6a150156186: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t734;
    *(uint8_t*)0x897ae6a150156180 = t734;

    // 0x897ae6a150156188: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t735;
    *(uint8_t*)0x897ae6a150156180 = t735;

    // 0x897ae6a15015618a: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t736;
    *(uint8_t*)0x897ae6a150156180 = t736;

    // 0x897ae6a15015618c: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t737;
    *(uint8_t*)0x897ae6a150156180 = t737;

    // 0x897ae6a15015618e: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t738;
    *(uint8_t*)0x897ae6a150156180 = t738;

    // 0x897ae6a150156190: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t739;
    *(uint8_t*)0x897ae6a150156180 = t739;

    // 0x897ae6a150156192: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t740;
    *(uint8_t*)0x897ae6a150156180 = t740;

    // 0x897ae6a150156194: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t741;
    *(uint8_t*)0x897ae6a150156180 = t741;

    // 0x897ae6a150156196: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t742;
    *(uint8_t*)0x897ae6a150156180 = t742;

    // 0x897ae6a150156198: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t743;
    *(uint8_t*)0x897ae6a150156180 = t743;

    // 0x897ae6a15015619a: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t744;
    *(uint8_t*)0x897ae6a150156180 = t744;

    // 0x897ae6a15015619c: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t745;
    *(uint8_t*)0x897ae6a150156180 = t745;

    // 0x897ae6a15015619e: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t746;
    *(uint8_t*)0x897ae6a150156180 = t746;

    // 0x897ae6a1501561a0: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t747;
    *(uint8_t*)0x897ae6a150156180 = t747;

    // 0x897ae6a1501561a2: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t748;
    *(uint8_t*)0x897ae6a150156180 = t748;

    // 0x897ae6a1501561a4: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t749;
    *(uint8_t*)0x897ae6a150156180 = t749;

    // 0x897ae6a1501561a6: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t750;
    *(uint8_t*)0x897ae6a150156180 = t750;

    // 0x897ae6a1501561a8: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t751;
    *(uint8_t*)0x897ae6a150156180 = t751;

    // 0x897ae6a1501561aa: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t752;
    *(uint8_t*)0x897ae6a150156180 = t752;

    // 0x897ae6a1501561ac: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t753;
    *(uint8_t*)0x897ae6a150156180 = t753;

    // 0x897ae6a1501561ae: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t754;
    *(uint8_t*)0x897ae6a150156180 = t754;

    // 0x897ae6a1501561b0: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t755;
    *(uint8_t*)0x897ae6a150156180 = t755;

    // 0x897ae6a1501561b2: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t756;
    *(uint8_t*)0x897ae6a150156180 = t756;

    // 0x897ae6a1501561b4: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t757;
    *(uint8_t*)0x897ae6a150156180 = t757;

    // 0x897ae6a1501561b6: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t758;
    *(uint8_t*)0x897ae6a150156180 = t758;

    // 0x897ae6a1501561b8: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t759;
    *(uint8_t*)0x897ae6a150156180 = t759;

    // 0x897ae6a1501561ba: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t760;
    *(uint8_t*)0x897ae6a150156180 = t760;

    // 0x897ae6a1501561bc: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t761;
    *(uint8_t*)0x897ae6a150156180 = t761;

    // 0x897ae6a1501561be: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t762;
    *(uint8_t*)0x897ae6a150156180 = t762;

    // 0x897ae6a1501561c0: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t763;
    *(uint8_t*)0x897ae6a150156180 = t763;

    // 0x897ae6a1501561c2: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t764;
    *(uint8_t*)0x897ae6a150156180 = t764;

    // 0x897ae6a1501561c4: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t765;
    *(uint8_t*)0x897ae6a150156180 = t765;

    // 0x897ae6a1501561c6: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t766;
    *(uint8_t*)0x897ae6a150156180 = t766;

    // 0x897ae6a1501561c8: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t767;
    *(uint8_t*)0x897ae6a150156180 = t767;

    // 0x897ae6a1501561ca: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t768;
    *(uint8_t*)0x897ae6a150156180 = t768;

    // 0x897ae6a1501561cc: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t769;
    *(uint8_t*)0x897ae6a150156180 = t769;

    // 0x897ae6a1501561ce: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t770;
    *(uint8_t*)0x897ae6a150156180 = t770;

    // 0x897ae6a1501561d0: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t771;
    *(uint8_t*)0x897ae6a150156180 = t771;

    // 0x897ae6a1501561d2: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t772;
    *(uint8_t*)0x897ae6a150156180 = t772;

    // 0x897ae6a1501561d4: add byte ptr [rax], al
    *(uint8_t*)0x897ae6a150156180 = t773;
    *(uint8_t*)0x897ae6a150156180 = t773;
```
