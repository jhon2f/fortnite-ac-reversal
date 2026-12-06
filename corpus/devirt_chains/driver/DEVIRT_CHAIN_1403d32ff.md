# Devirtualized pseudocode — chain driver_1403d32ff

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d32ff` |
| seed | `0xdb176111a6c45ef6` |
| insns_emulated | `3734` |
| expected_insns | `1102` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbb2475e65aa1f7c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1041 |
| raw mem_writes | 6602 |
| stmts after lifting | 2649 |
| constant-only writes before fold | 1282 |
| constant-only writes after fold  | 1282 |
| byte-stores coalesced | 152 |
| stmts killed by DCE | 635 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.63 |

## Final register state (meta.final_regs)

```
   rax = 0xbb2475e65aa1e3f2
   rcx = 0x50e930d17fc26f59
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xbb2475e65aa1f7ca
```

## CSE common sub-expressions

```
    t1 = (v3914 ^ v3912)
    t2 = (v3918 * v3912)
    t3 = (v3929 >> 0x3c)
    t4 = (v3938 >> 0x20)
    t5 = (v3940 >> (zext<64>(extract<7:0>(v3931)) & 0x3f))
    t6 = (v3947 ^ v3925)
    t7 = (v3963 ^ v3961)
    t8 = (v3965 * v3961)
    t9 = (v3976 >> 0x3c)
   t10 = (v3985 >> 0x20)
   t11 = (v3987 >> (zext<64>(extract<7:0>(v3978)) & 0x3f))
   t12 = (v3954 * v3912)
   t13 = (v3994 ^ v3972)
   t14 = (v4005 * v3961)
   t15 = (v4001 ^ v4012)
   t16 = (v4025 ^ v4023)
   t17 = (v4027 * v4023)
   t18 = (v4038 >> 0x3c)
   t19 = (v4047 >> 0x20)
   t20 = (v4049 >> (zext<64>(extract<7:0>(v4040)) & 0x3f))
   t21 = (v4063 + v4016)
   t22 = (v4056 ^ v4034)
   t23 = (v4073 * v4023)
   t24 = (v4080 ^ v4012)
   t25 = (v4091 ^ v4084)
   t26 = (v4102 ^ v4100)
   t27 = (v4104 * v4100)
   t28 = (v4115 >> 0x3c)
   t29 = (v4124 >> 0x20)
   t30 = (v4126 >> (zext<64>(extract<7:0>(v4117)) & 0x3f))
   t31 = (v4133 ^ v4111)
   t32 = (v4140 * v4100)
   t33 = (v4147 ^ v4012)
   t34 = (v4158 ^ v4151)
   t35 = (v4160 | v4093)
   t36 = concat(0x0, ((v4179 == 1) ? 0x1 : 0x0))
   t37 = (v4185 ^ v4183)
   t38 = (v4187 * v4183)
   t39 = (v4198 >> 0x3c)
   t40 = (v4207 >> 0x20)
   t41 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t42 = (v4216 ^ v4194)
   t43 = (v4223 * v4183)
   t44 = (v4230 ^ v4012)
   t45 = concat(0x0, ((v4256 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4260)
   t47 = (v4261 * v4065)
   t48 = (v4274 ^ v4272)
   t49 = (v4276 * v4272)
   t50 = (v4287 >> 0x3c)
   t51 = (v4296 >> 0x20)
   t52 = (v4298 >> (zext<64>(extract<7:0>(v4289)) & 0x3f))
   t53 = (v4314 ^ v4312)
   t54 = (v4316 * v4312)
   t55 = (v4327 >> 0x3c)
   t56 = (v4336 >> 0x20)
   t57 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
   t58 = (v4305 ^ v4283)
   t59 = (v4352 * v4272)
   t60 = (v4345 ^ v4323)
   t61 = (v4363 * v4312)
   t62 = (v4359 ^ v4370)
   t63 = (v4381 ^ v4374)
   t64 = (v4407 ^ v4403)
   t65 = (v4409 * v4403)
   t66 = (v4420 >> 0x3c)
   t67 = (v4429 >> 0x20)
   t68 = (v4431 >> (zext<64>(extract<7:0>(v4422)) & 0x3f))
   t69 = (v4438 ^ v4416)
   t70 = (v4445 * v4403)
   t71 = (v4452 ^ v4370)
   t72 = (v4463 ^ v4456)
   t73 = (v4487 ^ v4485)
   t74 = (v4489 * v4485)
   t75 = (v4500 >> 0x3c)
   t76 = (v4509 >> 0x20)
   t77 = (v4511 >> (zext<64>(extract<7:0>(v4502)) & 0x3f))
   t78 = (v4518 ^ v4496)
   t79 = (v4525 * v4485)
   t80 = (v4532 ^ v4370)
   t81 = (v4543 ^ v4536)
   t82 = (v4622 - v4268)
   t83 = (v4624 + 0x8e2fa)
   t84 = (v4644 | v4390)
   t85 = (v4646 | v4552)
   t86 = concat(0x0, ((v4665 == 1) ? 0x1 : 0x0))
   t87 = (v4671 ^ v4669)
   t88 = (v4673 * v4669)
   t89 = (v4684 >> 0x3c)
   t90 = (v4693 >> 0x20)
   t91 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
   t92 = (v4702 ^ v4680)
   t93 = (v4709 * v4669)
   t94 = (v4716 ^ v4370)
   t95 = (v4738 + v4268)
   t96 = (v4268 + v4640)
   t97 = (v4789 - v4770)
   t98 = (v4801 ^ v4799)
   t99 = (v4803 * v4799)
  t100 = (v4814 >> 0x3c)
  t101 = (v4823 >> 0x20)
  t102 = (v4825 >> (zext<64>(extract<7:0>(v4816)) & 0x3f))
  t103 = (v4839 + v4791)
  t104 = (v4832 ^ v4810)
  t105 = (v4849 * v4799)
  t106 = (v4862 ^ v4860)
  t107 = (v4864 * v4860)
  t108 = (v4875 >> 0x3c)
  t109 = (v4884 >> 0x20)
  t110 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
  t111 = (v4893 ^ v4871)
  t112 = (v4900 * v4860)
  t113 = (v4907 ^ v4856)
  t114 = (v4918 ^ v4911)
  t115 = (v4940 ^ v4938)
  t116 = (v4942 * v4938)
  t117 = (v4953 >> 0x3c)
  t118 = (v4962 >> 0x20)
  t119 = (v4964 >> (zext<64>(extract<7:0>(v4955)) & 0x3f))
  t120 = (v4971 ^ v4949)
  t121 = (v4978 * v4938)
  t122 = (v4985 ^ v4856)
  t123 = (v4998 ^ v4996)
  t124 = (v5011 * v4996)
  t125 = (v5022 >> 0x3c)
  t126 = (v5031 >> 0x20)
  t127 = (v5033 >> (zext<64>(extract<7:0>(v5024)) & 0x3f))
  t128 = (v5047 ^ v4989)
  t129 = (v5040 ^ v5018)
  t130 = (v5069 * v4996)
  t131 = (v5076 ^ v4856)
  t132 = (v5087 ^ v5080)
  t133 = zext<?>(v5109)
  t134 = (v4841 * v5110)
  t135 = (v5154 + v5128)
  t136 = (v5164 - v5156)
  t137 = (v5193 | v4920)
  t138 = (v5195 | v5096)
  t139 = concat(0x0, ((v5214 == 1) ? 0x1 : 0x0))
  t140 = (v4405 ^ v5218)
  t141 = (v5220 * v5218)
  t142 = (v5231 >> 0x3c)
  t143 = (v5240 >> 0x20)
  t144 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
  t145 = (v5249 ^ v5227)
  t146 = (v5256 * v5218)
  t147 = (v5263 ^ v4856)
  t148 = (v5267 - v5156)
  t149 = (v5290 + v5282)
  t150 = (v5343 - v5335)
  t151 = (v5914 - v5174)
  t152 = (v5964 + v5956)
  t153 = (v4640 + v4751)
  t154 = (v5974 + v5128)
  t155 = (v6006 + v5998)
  t156 = concat(extract<63:8>(v5998), 0x0)
  t157 = zext<?>(v6079)
  t158 = zext<?>(v6082)
  t159 = zext<?>(v6090)
  t160 = zext<?>(v6093)
  t161 = zext<?>(v6101)
  t162 = zext<?>(v6110)
  t163 = zext<?>(v6113)
  t164 = zext<?>(v6121)
  t165 = zext<?>(v6130)
  t166 = zext<?>(v6139)
  t167 = zext<?>(v6148)
  t168 = (v6156 >> 0x1f)
  t169 = zext<?>(v6165)
  t170 = zext<?>(v6168)
  t171 = (v6176 >> 0x1e)
  t172 = zext<?>(v6187)
  t173 = concat(0x0, (((~(v6204) & ~(v6208)) == 1) ? 0x1 : 0x0))
  t174 = zext<?>(v6220)
  t175 = zext<?>(v6231)
  t176 = zext<?>(v6240)
  t177 = (v6241 << 0x1f)
  t178 = (v6149 | v6251)
  t179 = zext<?>(v6265)
  t180 = (v6273 >> 0x3e)
  t181 = (v6282 >> 0x3d)
  t182 = concat(extract<63:8>(v6284), (extract<7:0>(v6284) & 0x2))
  t183 = zext<?>(v6298)
  t184 = zext<?>(v6306)
  t185 = zext<?>(v6315)
  t186 = concat(extract<63:8>(v6316), ((v6329 == 1) ? 0x1 : 0x0))
  t187 = concat(0x0, ((((~(v6204) & ~(v6208)) == 1) ? 0x1 : 0x0) & ((v6329 == 1) ? 0x1 : 0x0)))
  t188 = concat(extract<63:8>(v6266), (((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0))
  t189 = concat(extract<63:8>(v6266), ((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) | ((((~(v6204) & ~(v6208)) == 1) ? 0x1 : 0x0) & ((v6329 == 1) ? 0x1 : 0x0))))
  t190 = concat(extract<63:8>(v6266), (((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) | ((((~(v6204) & ~(v6208)) == 1) ? 0x1 : 0x0) & ((v6329 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6284) & 0x2)))
  t191 = concat(extract<63:8>(v6275), (extract<7:0>(v6275) + zext<?>(v6383)))
  t192 = concat(extract<63:8>(v6275), ((extract<7:0>(v6275) + zext<?>(v6383)) - (((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) | ((((~(v6204) & ~(v6208)) == 1) ? 0x1 : 0x0) & ((v6329 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6284) & 0x2))))
  t193 = concat(extract<63:8>(v6275), (((extract<7:0>(v6275) + zext<?>(v6383)) - (((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) | ((((~(v6204) & ~(v6208)) == 1) ? 0x1 : 0x0) & ((v6329 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6284) & 0x2))) + 0x1))
  t194 = zext<?>(v6413)
  t195 = (v6414 << 0x3e)
  t196 = (v6258 & v6423)
  t197 = (v6425 | v6416)
  t198 = (v6439 | v4465)
  t199 = concat(extract<63:8>(v6275), 0x0)
  t200 = (v6441 | v4383)
  t201 = concat(extract<63:8>(v6266), ((v6486 == 0) ? 0x1 : 0x0))
  t202 = (v6492 & v6490)
  t203 = zext<?>(v6501)
  t204 = zext<?>(v6504)
  t205 = (v6505 + v6505)
  t206 = (0xf71639c + v6178)
  t207 = (v6520 & v6490)
  t208 = -(v6512)
  t209 = (v6529 + v6178)
  t210 = (v6537 + 0xf71639c)
  t211 = (v6545 & v6490)
  t212 = concat(extract<63:8>(v6266), (((v6486 == 0) ? 0x1 : 0x0) & 0x28))
  t213 = zext<?>(v6575)
  t214 = (v6607 - v6432)
  t215 = (v6617 * v6589)
  t216 = (v6623 >> 0x21)
  t217 = (v6632 >> 0x20)
  t218 = zext<?>(v6641)
  t219 = concat(0x0, (((~(v6658) & ~(v6662)) == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v6666)
  t221 = zext<?>(v6682)
  t222 = zext<?>(v6691)
  t223 = zext<?>(v6700)
  t224 = (v6701 << 0x21)
  t225 = (v6709 | v6553)
  t226 = (v6716 - v6432)
  t227 = (v6432 + v6619)
  t228 = (v6723 - v6619)
  t229 = (v6747 - v6619)
  t230 = (v7342 - v7286)
  t231 = (v7344 * v7335)
  t232 = (v7352 + v7286)
  t233 = (v7385 | v7387)
  t234 = (v7377 * v7403)
  t235 = (v7410 + v7218)
  t236 = (v7435 - v7241)
  t237 = (v7437 * v7403)
  t238 = (v7445 + v7241)
  t239 = (v7457 - v7212)
  t240 = (v7459 * v7403)
  t241 = (v7467 + v7212)
  t242 = zext<?>(v7605)
  t243 = (v7508 * v7606)
  t244 = (v7606 * v7496)
  t245 = extract<127:64>((zext<?>(v7606) * 0xc9237b39e8314992))
  t246 = (v7618 + v7613)
  t247 = (v7617 + v7492)
  t248 = (v7622 + zext<?>(v7632))
  t249 = zext<?>(v7646)
  t250 = -(v7647)
  t251 = (v7651 * v7403)
  t252 = (v7659 + v7647)
  t253 = (v7671 - v7673)
  t254 = (v7675 * v7403)
  t255 = (v7683 + v7673)
  t256 = (v7695 | v4920)
  t257 = (v7704 - v7706)
  t258 = (v7697 | v5049)
  t259 = concat(extract<63:8>(v7630), ((v7741 == 0) ? 0x1 : 0x0))
  t260 = concat(extract<63:8>(v7630), (((v7741 == 0) ? 0x1 : 0x0) | 0x1))
  t261 = concat(extract<63:8>(v7630), ((((v7741 == 0) ? 0x1 : 0x0) | 0x1) & 0x29))
  t262 = zext<?>(v7901)
  t263 = (v7904 * v7708)
  t264 = (v7911 + v7706)
  t265 = (v7934 - v7936)
  t266 = (v7938 * v7403)
  t267 = (v7946 + v7936)
  t268 = (v7969 - v7971)
  t269 = (v7973 * v7403)
  t270 = (v7981 + v7971)
  t271 = (v8031 - v8013)
  t272 = (v8041 - v8013)
  t273 = (v8033 + v8053)
  t274 = (v8063 * v8055)
  t275 = (v8045 - v8065)
  t276 = (v8055 - v8065)
  t277 = (v8065 + v8023)
  t278 = (v8043 - v8106)
  t279 = (v8122 - v8118)
  t280 = (v8069 + v8053)
  t281 = (v8165 + v4720)
  t282 = (v8167 + v8177)
  t283 = (v8185 * v8201)
  t284 = (v8193 - v8203)
  t285 = (v8215 + v8207)
  t286 = (v8239 * v8201)
  t287 = (v8233 - v8241)
  t288 = (v8253 + v8245)
  t289 = (v8281 + v8273)
  t290 = (v8295 + v8237)
  t291 = (v8342 * v8149)
  t292 = (v8349 + v8130)
  t293 = (v8399 + v8203)
  t294 = (v8462 + v4751)
  t295 = (v8489 + v8241)
  t296 = (v8529 + v8521)
  t297 = (v8531 + v6056)
  t298 = zext<?>(v8603)
  t299 = (v8718 * v8716)
  t300 = (v8724 >> 0x20)
  t301 = (v8733 >> 0x3c)
  t302 = (v8726 >> (zext<64>(extract<7:0>(v8735)) & 0x3f))
  t303 = (v8742 ^ v8720)
  t304 = (v8749 * v8716)
  t305 = (v8756 ^ v8712)
  t306 = (v8780 * v8760)
  t307 = (v8786 ^ v8712)
  t308 = (v8788 ^ v8782)
  t309 = (v8760 * v8714)
  t310 = (v8806 - v8802)
  t311 = extract<63:56>(v2048)
  t312 = extract<55:48>(v2048)
  t313 = extract<47:40>(v2048)
  t314 = extract<39:32>(v2048)
  t315 = extract<31:24>(v2048)
  t316 = extract<23:16>(v2048)
  t317 = extract<15:8>(v2048)
  t318 = extract<63:56>(v2050)
  t319 = extract<55:48>(v2050)
  t320 = extract<47:40>(v2050)
  t321 = extract<39:32>(v2050)
  t322 = extract<31:24>(v2050)
  t323 = extract<23:16>(v2050)
  t324 = extract<15:8>(v2050)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2058)
  t333 = extract<55:48>(v2058)
  t334 = extract<47:40>(v2058)
  t335 = extract<39:32>(v2058)
  t336 = extract<31:24>(v2058)
  t337 = extract<23:16>(v2058)
  t338 = extract<15:8>(v2058)
  t339 = extract<63:56>(v2056)
  t340 = extract<55:48>(v2056)
  t341 = extract<47:40>(v2056)
  t342 = extract<39:32>(v2056)
  t343 = extract<31:24>(v2056)
  t344 = extract<23:16>(v2056)
  t345 = extract<15:8>(v2056)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2055)
  t361 = extract<55:48>(v2055)
  t362 = extract<47:40>(v2055)
  t363 = extract<39:32>(v2055)
  t364 = extract<31:24>(v2055)
  t365 = extract<23:16>(v2055)
  t366 = extract<15:8>(v2055)
  t367 = extract<63:56>(v2057)
  t368 = extract<55:48>(v2057)
  t369 = extract<47:40>(v2057)
  t370 = extract<39:32>(v2057)
  t371 = extract<31:24>(v2057)
  t372 = extract<23:16>(v2057)
  t373 = extract<15:8>(v2057)
  t374 = extract<63:56>(v2403)
  t375 = extract<55:48>(v2403)
  t376 = extract<47:40>(v2403)
  t377 = extract<39:32>(v2403)
  t378 = extract<31:24>(v2403)
  t379 = extract<23:16>(v2403)
  t380 = extract<15:8>(v2403)
  t381 = extract<63:56>(v2059)
  t382 = extract<55:48>(v2059)
  t383 = extract<47:40>(v2059)
  t384 = extract<39:32>(v2059)
  t385 = extract<31:24>(v2059)
  t386 = extract<23:16>(v2059)
  t387 = extract<15:8>(v2059)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = (v4234 - v4241)
  t396 = (extract<31:0>(v4258) & extract<31:0>(v4181))
  t397 = extract<63:56>(v4383)
  t398 = extract<55:48>(v4383)
  t399 = extract<47:40>(v4383)
  t400 = extract<39:32>(v4383)
  t401 = extract<31:24>(v4383)
  t402 = extract<23:16>(v4383)
  t403 = extract<15:8>(v4383)
  t404 = extract<63:56>(v4465)
  t405 = extract<55:48>(v4465)
  t406 = extract<47:40>(v4465)
  t407 = extract<39:32>(v4465)
  t408 = extract<31:24>(v4465)
  t409 = extract<23:16>(v4465)
  t410 = extract<15:8>(v4465)
  t411 = extract<63:56>(v4545)
  t412 = extract<55:48>(v4545)
  t413 = extract<47:40>(v4545)
  t414 = extract<39:32>(v4545)
  t415 = extract<31:24>(v4545)
  t416 = extract<23:16>(v4545)
  t417 = extract<15:8>(v4545)
  t418 = extract<63:56>(v4720)
  t419 = extract<55:48>(v4720)
  t420 = extract<47:40>(v4720)
  t421 = extract<39:32>(v4720)
  t422 = extract<31:24>(v4720)
  t423 = extract<23:16>(v4720)
  t424 = extract<15:8>(v4720)
  t425 = extract<63:56>(v4751)
  t426 = extract<55:48>(v4751)
  t427 = extract<47:40>(v4751)
  t428 = extract<39:32>(v4751)
  t429 = extract<31:24>(v4751)
  t430 = extract<23:16>(v4751)
  t431 = extract<15:8>(v4751)
  t432 = extract<63:56>(v4770)
  t433 = extract<55:48>(v4770)
  t434 = extract<47:40>(v4770)
  t435 = extract<39:32>(v4770)
  t436 = extract<31:24>(v4770)
  t437 = extract<23:16>(v4770)
  t438 = extract<15:8>(v4770)
  t439 = extract<63:56>(v4920)
  t440 = extract<55:48>(v4920)
  t441 = extract<47:40>(v4920)
  t442 = extract<39:32>(v4920)
  t443 = extract<31:24>(v4920)
  t444 = extract<23:16>(v4920)
  t445 = extract<15:8>(v4920)
  t446 = extract<63:56>(v4405)
  t447 = extract<55:48>(v4405)
  t448 = extract<47:40>(v4405)
  t449 = extract<39:32>(v4405)
  t450 = extract<31:24>(v4405)
  t451 = extract<23:16>(v4405)
  t452 = extract<15:8>(v4405)
  t453 = extract<63:56>(v5049)
  t454 = extract<55:48>(v5049)
  t455 = extract<47:40>(v5049)
  t456 = extract<39:32>(v5049)
  t457 = extract<31:24>(v5049)
  t458 = extract<23:16>(v5049)
  t459 = extract<15:8>(v5049)
  t460 = extract<63:56>(v5089)
  t461 = extract<55:48>(v5089)
  t462 = extract<47:40>(v5089)
  t463 = extract<39:32>(v5089)
  t464 = extract<31:24>(v5089)
  t465 = extract<23:16>(v5089)
  t466 = extract<15:8>(v5089)
  t467 = (extract<31:0>(v4667) & 0x1)
  t468 = extract<63:56>(v5110)
  t469 = extract<55:48>(v5110)
  t470 = extract<47:40>(v5110)
  t471 = extract<39:32>(v5110)
  t472 = extract<31:24>(v5109)
  t473 = extract<23:16>(v5109)
  t474 = extract<15:8>(v5109)
  t475 = extract<63:56>(v5128)
  t476 = extract<55:48>(v5128)
  t477 = extract<47:40>(v5128)
  t478 = extract<39:32>(v5128)
  t479 = extract<31:24>(v5128)
  t480 = extract<23:16>(v5128)
  t481 = extract<15:8>(v5128)
  t482 = extract<63:56>(v5709)
  t483 = extract<55:48>(v5709)
  t484 = extract<47:40>(v5709)
  t485 = extract<39:32>(v5709)
  t486 = extract<31:24>(v5709)
  t487 = extract<23:16>(v5709)
  t488 = extract<15:8>(v5709)
  t489 = extract<63:56>(v5722)
  t490 = extract<55:48>(v5722)
  t491 = extract<47:40>(v5722)
  t492 = extract<39:32>(v5722)
  t493 = extract<31:24>(v5722)
  t494 = extract<23:16>(v5722)
  t495 = extract<15:8>(v5722)
  t496 = extract<63:56>(v5735)
  t497 = extract<55:48>(v5735)
  t498 = extract<47:40>(v5735)
  t499 = extract<39:32>(v5735)
  t500 = extract<31:24>(v5735)
  t501 = extract<23:16>(v5735)
  t502 = extract<15:8>(v5735)
  t503 = extract<63:56>(v5787)
  t504 = extract<55:48>(v5787)
  t505 = extract<47:40>(v5787)
  t506 = extract<39:32>(v5787)
  t507 = extract<31:24>(v5787)
  t508 = extract<23:16>(v5787)
  t509 = extract<15:8>(v5787)
  t510 = extract<63:56>(v5800)
  t511 = extract<55:48>(v5800)
  t512 = extract<47:40>(v5800)
  t513 = extract<39:32>(v5800)
  t514 = extract<31:24>(v5800)
  t515 = extract<23:16>(v5800)
  t516 = extract<15:8>(v5800)
  t517 = extract<63:56>(v5813)
  t518 = extract<55:48>(v5813)
  t519 = extract<47:40>(v5813)
  t520 = extract<39:32>(v5813)
  t521 = extract<31:24>(v5813)
  t522 = extract<23:16>(v5813)
  t523 = extract<15:8>(v5813)
  t524 = extract<63:56>(v5826)
  t525 = extract<55:48>(v5826)
  t526 = extract<47:40>(v5826)
  t527 = extract<39:32>(v5826)
  t528 = extract<31:24>(v5826)
  t529 = extract<23:16>(v5826)
  t530 = extract<15:8>(v5826)
  t531 = extract<63:56>(v5839)
  t532 = extract<55:48>(v5839)
  t533 = extract<47:40>(v5839)
  t534 = extract<39:32>(v5839)
  t535 = extract<31:24>(v5839)
  t536 = extract<23:16>(v5839)
  t537 = extract<15:8>(v5839)
  t538 = extract<63:56>(v5852)
  t539 = extract<55:48>(v5852)
  t540 = extract<47:40>(v5852)
  t541 = extract<39:32>(v5852)
  t542 = extract<31:24>(v5852)
  t543 = extract<23:16>(v5852)
  t544 = extract<15:8>(v5852)
  t545 = extract<63:56>(v6056)
  t546 = extract<55:48>(v6056)
  t547 = extract<47:40>(v6056)
  t548 = extract<39:32>(v6056)
  t549 = extract<31:24>(v6056)
  t550 = extract<23:16>(v6056)
  t551 = extract<15:8>(v6056)
  t552 = extract<31:0>(v6077)
  t553 = (v6079 & 0x7fffffff)
  t554 = (v6090 & 0x190b5d39)
  t555 = (v6093 + v6093)
  t556 = extract<31:0>((0x590b5d39 + v6077))
  t557 = (v6110 & 0x7fffffff)
  t558 = -(v6101)
  t559 = (v6121 + extract<31:0>(v6077))
  t560 = (v6130 + 0x590b5d39)
  t561 = (v6139 & 0x7fffffff)
  t562 = extract<31:0>(v6158)
  t563 = (v6165 & 0x7fffffff)
  t564 = (extract<31:0>(v6180) & 0x2aa7d561)
  t565 = (v6148 - v6113)
  t566 = (v6113 - v6082)
  t567 = ((extract<31:0>(v6158) + 0x1553eab0) + zext<?>(v6214))
  t568 = (v6220 - v6187)
  t569 = (v6231 - extract<31:0>(v6210))
  t570 = (v6240 & 0x7fffffff)
  t571 = (v6220 & 0x7fffffff)
  t572 = (v6187 + extract<31:0>(v6210))
  t573 = -(v6306)
  t574 = (v6315 & 0x7fffffff)
  t575 = (v6265 - v6298)
  t576 = (v6298 - v6168)
  t577 = (((extract<7:0>(v6275) + zext<?>(v6383)) - (((((~(v6342) & ~(v6346)) == 1) ? 0x1 : 0x0) | ((((~(v6204) & ~(v6208)) == 1) ? 0x1 : 0x0) & ((v6329 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6284) & 0x2))) + 0x1)
  t578 = zext<?>(v6412)
  t579 = extract<31:0>(v6178)
  t580 = (v6501 & 0xf71639c)
  t581 = (((v6486 == 0) ? 0x1 : 0x0) & 0x28)
  t582 = zext<?>(v6574)
  t583 = extract<63:56>(v6576)
  t584 = extract<55:48>(v6576)
  t585 = extract<47:40>(v6576)
  t586 = extract<39:32>(v6576)
  t587 = extract<31:24>(v6575)
  t588 = extract<23:16>(v6575)
  t589 = extract<15:8>(v6575)
  t590 = extract<63:56>(v6589)
  t591 = extract<55:48>(v6589)
  t592 = extract<47:40>(v6589)
  t593 = extract<39:32>(v6589)
  t594 = (extract<31:0>(v6634) & 0x7aadfec4)
  t595 = (v6553 - v6522)
  t596 = (extract<31:0>(v6664) | v6641)
  t597 = (v6522 - v6494)
  t598 = (extract<31:0>(v6625) + zext<?>(v6676))
  t599 = (v6682 - v6666)
  t600 = (v6691 + 0x7d56ff62)
  t601 = extract<63:56>(v6783)
  t602 = extract<55:48>(v6783)
  t603 = extract<47:40>(v6783)
  t604 = extract<39:32>(v6783)
  t605 = extract<31:24>(v6783)
  t606 = extract<23:16>(v6783)
  t607 = extract<15:8>(v6783)
  t608 = extract<63:56>(v7356)
  t609 = extract<55:48>(v7356)
  t610 = extract<47:40>(v7356)
  t611 = extract<39:32>(v7356)
  t612 = extract<31:24>(v7356)
  t613 = extract<23:16>(v7356)
  t614 = extract<15:8>(v7356)
  t615 = extract<63:56>(v7414)
  t616 = extract<55:48>(v7414)
  t617 = extract<47:40>(v7414)
  t618 = extract<39:32>(v7414)
  t619 = extract<31:24>(v7414)
  t620 = extract<23:16>(v7414)
  t621 = extract<15:8>(v7414)
  t622 = extract<63:56>(v7471)
  t623 = extract<55:48>(v7471)
  t624 = extract<47:40>(v7471)
  t625 = extract<39:32>(v7471)
  t626 = extract<31:24>(v7471)
  t627 = extract<23:16>(v7471)
  t628 = extract<15:8>(v7471)
  t629 = (v5109 | 0x1)
  t630 = extract<31:0>(v7433)
  t631 = extract<63:56>(v7762)
  t632 = extract<55:48>(v7762)
  t633 = extract<47:40>(v7762)
  t634 = extract<39:32>(v7762)
  t635 = extract<31:24>(v7762)
  t636 = extract<23:16>(v7762)
  t637 = extract<15:8>(v7762)
  t638 = extract<63:56>(v7775)
  t639 = extract<55:48>(v7775)
  t640 = extract<47:40>(v7775)
  t641 = extract<39:32>(v7775)
  t642 = extract<31:24>(v7775)
  t643 = extract<23:16>(v7775)
  t644 = extract<15:8>(v7775)
  t645 = extract<63:56>(v7788)
  t646 = extract<55:48>(v7788)
  t647 = extract<47:40>(v7788)
  t648 = extract<39:32>(v7788)
  t649 = extract<31:24>(v7788)
  t650 = extract<23:16>(v7788)
  t651 = extract<15:8>(v7788)
  t652 = extract<63:56>(v7801)
  t653 = extract<55:48>(v7801)
  t654 = extract<47:40>(v7801)
  t655 = extract<39:32>(v7801)
  t656 = extract<31:24>(v7801)
  t657 = extract<23:16>(v7801)
  t658 = extract<15:8>(v7801)
  t659 = extract<63:56>(v7449)
  t660 = extract<55:48>(v7449)
  t661 = extract<47:40>(v7449)
  t662 = extract<39:32>(v7449)
  t663 = extract<31:24>(v7449)
  t664 = extract<23:16>(v7449)
  t665 = extract<15:8>(v7449)
  t666 = extract<63:56>(v7825)
  t667 = extract<55:48>(v7825)
  t668 = extract<47:40>(v7825)
  t669 = extract<39:32>(v7825)
  t670 = extract<31:24>(v7825)
  t671 = extract<23:16>(v7825)
  t672 = extract<15:8>(v7825)
  t673 = extract<63:56>(v7638)
  t674 = extract<55:48>(v7638)
  t675 = extract<47:40>(v7638)
  t676 = extract<39:32>(v7638)
  t677 = extract<31:24>(v7638)
  t678 = extract<23:16>(v7638)
  t679 = extract<15:8>(v7638)
  t680 = extract<63:56>(v7630)
  t681 = extract<55:48>(v7630)
  t682 = extract<47:40>(v7630)
  t683 = extract<39:32>(v7630)
  t684 = extract<31:24>(v7630)
  t685 = extract<23:16>(v7630)
  t686 = extract<15:8>(v7630)
  t687 = extract<63:56>(v7663)
  t688 = extract<55:48>(v7663)
  t689 = extract<47:40>(v7663)
  t690 = extract<39:32>(v7663)
  t691 = extract<31:24>(v7663)
  t692 = extract<23:16>(v7663)
  t693 = extract<15:8>(v7663)
  t694 = extract<63:56>(v7687)
  t695 = extract<55:48>(v7687)
  t696 = extract<47:40>(v7687)
  t697 = extract<39:32>(v7687)
  t698 = extract<31:24>(v7687)
  t699 = extract<23:16>(v7687)
  t700 = extract<15:8>(v7687)
  t701 = ((((v7741 == 0) ? 0x1 : 0x0) | 0x1) & 0x29)
  t702 = zext<?>(v7900)
  t703 = extract<63:56>(v7915)
  t704 = extract<55:48>(v7915)
  t705 = extract<47:40>(v7915)
  t706 = extract<39:32>(v7915)
  t707 = extract<31:24>(v7915)
  t708 = extract<23:16>(v7915)
  t709 = extract<15:8>(v7915)
  t710 = extract<63:56>(v7950)
  t711 = extract<55:48>(v7950)
  t712 = extract<47:40>(v7950)
  t713 = extract<39:32>(v7950)
  t714 = extract<31:24>(v7950)
  t715 = extract<23:16>(v7950)
  t716 = extract<15:8>(v7950)
  t717 = extract<63:56>(v7985)
  t718 = extract<55:48>(v7985)
  t719 = extract<47:40>(v7985)
  t720 = extract<39:32>(v7985)
  t721 = extract<31:24>(v7985)
  t722 = extract<23:16>(v7985)
  t723 = extract<15:8>(v7985)
  t724 = extract<63:56>(v8077)
  t725 = extract<55:48>(v8077)
  t726 = extract<47:40>(v8077)
  t727 = extract<39:32>(v8077)
  t728 = extract<31:24>(v8077)
  t729 = extract<23:16>(v8077)
  t730 = extract<15:8>(v8077)
  t731 = extract<63:56>(v8353)
  t732 = extract<55:48>(v8353)
  t733 = extract<47:40>(v8353)
  t734 = extract<39:32>(v8353)
  t735 = extract<31:24>(v8353)
  t736 = extract<23:16>(v8353)
  t737 = extract<15:8>(v8353)
  t738 = extract<63:56>(v8380)
  t739 = extract<55:48>(v8380)
  t740 = extract<47:40>(v8380)
  t741 = extract<39:32>(v8380)
  t742 = extract<31:24>(v8380)
  t743 = extract<23:16>(v8380)
  t744 = extract<15:8>(v8380)
  t745 = extract<63:56>(v8409)
  t746 = extract<55:48>(v8409)
  t747 = extract<47:40>(v8409)
  t748 = extract<39:32>(v8409)
  t749 = extract<31:24>(v8409)
  t750 = extract<23:16>(v8409)
  t751 = extract<15:8>(v8409)
  t752 = extract<63:56>(v8470)
  t753 = extract<55:48>(v8470)
  t754 = extract<47:40>(v8470)
  t755 = extract<39:32>(v8470)
  t756 = extract<31:24>(v8470)
  t757 = extract<23:16>(v8470)
  t758 = extract<15:8>(v8470)
  t759 = concat(v7839, v7840, v7841, v7842, v7843, v7844, v7845, v7846, v7850, v7851, v7852, v7853, v7854, v7855, v7856, v7857)
  t760 = extract<63:56>(v8587)
  t761 = extract<55:48>(v8587)
  t762 = extract<47:40>(v8587)
  t763 = extract<39:32>(v8587)
  t764 = extract<31:24>(v8587)
  t765 = extract<23:16>(v8587)
  t766 = extract<15:8>(v8587)
  t767 = extract<63:56>(v8595)
  t768 = extract<55:48>(v8595)
  t769 = extract<47:40>(v8595)
  t770 = extract<39:32>(v8595)
  t771 = extract<31:24>(v8595)
  t772 = extract<23:16>(v8595)
  t773 = extract<15:8>(v8595)
  t774 = extract<63:56>(v8628)
  t775 = extract<55:48>(v8628)
  t776 = extract<47:40>(v8628)
  t777 = extract<39:32>(v8628)
  t778 = extract<31:24>(v8628)
  t779 = extract<23:16>(v8628)
  t780 = extract<15:8>(v8628)
  t781 = extract<63:56>(v8626)
  t782 = extract<55:48>(v8626)
  t783 = extract<47:40>(v8626)
  t784 = extract<39:32>(v8626)
  t785 = extract<31:24>(v8626)
  t786 = extract<23:16>(v8626)
  t787 = extract<15:8>(v8626)
  t788 = extract<63:56>(v8581)
  t789 = extract<55:48>(v8581)
  t790 = extract<47:40>(v8581)
  t791 = extract<39:32>(v8581)
  t792 = extract<31:24>(v8581)
  t793 = extract<23:16>(v8581)
  t794 = extract<15:8>(v8581)
  t795 = extract<7:0>(v8808)
  t796 = (0x2 * extract<7:0>(v8808))
  t797 = (0x3 * extract<7:0>(v8808))
  t798 = (0x4 * extract<7:0>(v8808))
  t799 = (0x5 * extract<7:0>(v8808))
  t800 = (0x6 * extract<7:0>(v8808))
  t801 = (0x7 * extract<7:0>(v8808))
  t802 = (0x8 * extract<7:0>(v8808))
  t803 = (0x9 * extract<7:0>(v8808))
  t804 = (0xa * extract<7:0>(v8808))
  t805 = (0xb * extract<7:0>(v8808))
  t806 = (0xc * extract<7:0>(v8808))
  t807 = (0xd * extract<7:0>(v8808))
  t808 = (0xe * extract<7:0>(v8808))
  t809 = (0xf * extract<7:0>(v8808))
  t810 = (0x10 * extract<7:0>(v8808))
  t811 = (0x11 * extract<7:0>(v8808))
  t812 = (0x12 * extract<7:0>(v8808))
  t813 = (0x13 * extract<7:0>(v8808))
  t814 = (0x14 * extract<7:0>(v8808))
  t815 = (0x15 * extract<7:0>(v8808))
  t816 = (0x16 * extract<7:0>(v8808))
  t817 = (0x17 * extract<7:0>(v8808))
  t818 = (0x18 * extract<7:0>(v8808))
  t819 = (0x19 * extract<7:0>(v8808))
  t820 = (0x1a * extract<7:0>(v8808))
  t821 = (0x1b * extract<7:0>(v8808))
  t822 = (0x1c * extract<7:0>(v8808))
  t823 = (0x1d * extract<7:0>(v8808))
  t824 = (0x1e * extract<7:0>(v8808))
  t825 = (0x1f * extract<7:0>(v8808))
  t826 = (0x20 * extract<7:0>(v8808))
  t827 = (0x21 * extract<7:0>(v8808))
  t828 = (0x22 * extract<7:0>(v8808))
  t829 = (0x23 * extract<7:0>(v8808))
  t830 = (0x24 * extract<7:0>(v8808))
  t831 = (0x25 * extract<7:0>(v8808))
  t832 = (0x26 * extract<7:0>(v8808))
  t833 = (0x27 * extract<7:0>(v8808))
  t834 = (0x28 * extract<7:0>(v8808))
  t835 = (0x29 * extract<7:0>(v8808))
  t836 = (0x2a * extract<7:0>(v8808))
  t837 = (0x2b * extract<7:0>(v8808))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1414eddd3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140ad424c: mov rbp, rsp
    rbp = v2783;

    // 0x140ad4256: mov r14, r12
    r14 = v2673;

    // 0x140ad4259: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x140ad4291: mov r9, rdx
    r9 = v2849;

    // 0x140ad4294: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140ad42a6: mov rcx, rax
    rcx = v2857;

    // 0x140ad42b9: imul rdx, r9
    rdx = v2877;

    // 0x140ad42d4: mov rcx, rax
    rcx = v2857;

    // 0x140ad42e7: imul rdx, r9
    rdx = v2937;

    // 0x140ad430f: mov r15, rdx
    r15 = v2987;

    // 0x140ad4340: imul r11, r9
    r11 = v3036;

    // 0x140ad4372: mov rdx, rax
    rdx = v2857;

    // 0x140ad439c: mov r10, rdi
    r10 = v3141;

    // 0x140ad43af: sub rdx, rsi
    rdx = v3154;

    // 0x140ad43c2: add r11, rsi
    r11 = v3180;

    // 0x140ad43d0: add r11, rdi
    r11 = v3188;

    // 0x140ad43d7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140ad4416: imul rsi, r9
    rsi = v3270;

    // 0x140ad4431: add rsi, rdx
    rsi = v3321;

    // 0x140ad4448: mov rcx, rax
    rcx = v2857;

    // 0x140ad445b: imul rdx, r9
    rdx = v3369;

    // 0x140ad4476: mov rcx, rax
    rcx = v2857;

    // 0x140ad4489: imul rdx, r9
    rdx = v3429;

    // 0x140ad44a4: mov rcx, rax
    rcx = v2857;

    // 0x140ad44b7: imul rdx, r9
    rdx = v3489;

    // 0x140ad44d2: mov rcx, rax
    rcx = v2857;

    // 0x140ad44e5: imul rdx, r9
    rdx = v3549;

    // 0x140ad4503: mov rcx, rax
    rcx = v2857;

    // 0x140ad4516: imul rdx, r9
    rdx = v3609;

    // 0x140ad4534: mov rcx, rax
    rcx = v2857;

    // 0x140ad4547: imul rdx, r9
    rdx = v3669;

    // 0x140ad4565: mov rcx, rax
    rcx = v2857;

    // 0x140ad4578: imul rdx, r9
    rdx = v3729;

    // 0x140ad4596: mov rcx, rax
    rcx = v2857;

    // 0x140ad45a9: imul rdx, r9
    rdx = v3789;

    // 0x140ad45de: imul rcx, r9
    rcx = v3858;

    // 0x140ad45e2: mov r15, r9
    r15 = v2851;

    // 0x140ad45f2: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140ad460b: mov rax, rcx
    rax = v3899;

    // 0x140ad460e: mov r9, rcx
    r9 = v3899;

    // 0x140ad4611: xor rax, rdx
    rax = t1;

    // 0x140ad4614: imul rax, rdx
    rax = t2;

    // 0x140ad4618: mov rcx, rax
    rcx = v3925;

    // 0x140ad461b: shr rcx, 0x3c
    rcx = t3;

    // 0x140ad461f: mov rsi, rax
    rsi = v3925;

    // 0x140ad4622: shr rsi, 0x20
    rsi = t4;

    // 0x140ad4626: shr rsi, cl
    rsi = t5;

    // 0x140ad4629: xor rsi, rax
    rsi = t6;

    // 0x140ad4636: mov r8, r9
    r8 = v3916;

    // 0x140ad4639: xor r8, rdi
    r8 = t7;

    // 0x140ad463c: imul r8, rdi
    r8 = t8;

    // 0x140ad4640: mov rcx, r8
    rcx = v3972;

    // 0x140ad4643: shr rcx, 0x3c
    rcx = t9;

    // 0x140ad4647: mov rax, r8
    rax = v3972;

    // 0x140ad464a: shr rax, 0x20
    rax = t10;

    // 0x140ad464e: shr rax, cl
    rax = t11;

    // 0x140ad4651: imul rsi, rdx
    rsi = t12;

    // 0x140ad4655: xor rax, r8
    rax = t13;

    // 0x140ad4658: imul rax, rdi
    rax = t14;

    // 0x140ad465c: xor rsi, rax
    rsi = t15;

    // 0x140ad4669: mov r8, r9
    r8 = v3916;

    // 0x140ad466c: xor r8, rdi
    r8 = t16;

    // 0x140ad466f: imul r8, rdi
    r8 = t17;

    // 0x140ad4673: mov rcx, r8
    rcx = v4034;

    // 0x140ad4676: shr rcx, 0x3c
    rcx = t18;

    // 0x140ad467a: mov r10, r8
    r10 = v4034;

    // 0x140ad467d: shr r10, 0x20
    r10 = t19;

    // 0x140ad4681: shr r10, cl
    r10 = t20;

    // 0x140ad468e: add rdx, rsi
    rdx = t21;

    // 0x140ad4691: xor r10, r8
    r10 = t22;

    // 0x140ad4694: imul r10, rdi
    r10 = t23;

    // 0x140ad4698: xor r10, rax
    r10 = t24;

    // 0x140ad46a5: xor rdi, r10
    rdi = t25;

    // 0x140ad46b2: mov r8, r9
    r8 = v3916;

    // 0x140ad46b5: xor r8, rsi
    r8 = t26;

    // 0x140ad46b8: imul r8, rsi
    r8 = t27;

    // 0x140ad46bc: mov rcx, r8
    rcx = v4111;

    // 0x140ad46bf: shr rcx, 0x3c
    rcx = t28;

    // 0x140ad46c3: mov r10, r8
    r10 = v4111;

    // 0x140ad46c6: shr r10, 0x20
    r10 = t29;

    // 0x140ad46ca: shr r10, cl
    r10 = t30;

    // 0x140ad46cd: xor r10, r8
    r10 = t31;

    // 0x140ad46d0: imul r10, rsi
    r10 = t32;

    // 0x140ad46d4: xor r10, rax
    r10 = t33;

    // 0x140ad46e1: xor rcx, r10
    rcx = t34;

    // 0x140ad46e6: or rcx, rdi
    rcx = t35;

    // 0x140ad46e9: sete sil
    rsi = t36;

    // 0x140ad46f7: mov r8, r9
    r8 = v3916;

    // 0x140ad46fa: xor r8, rdi
    r8 = t37;

    // 0x140ad46fd: imul r8, rdi
    r8 = t38;

    // 0x140ad4701: mov rcx, r8
    rcx = v4194;

    // 0x140ad4704: shr rcx, 0x3c
    rcx = t39;

    // 0x140ad4708: mov r10, r8
    r10 = v4194;

    // 0x140ad470b: shr r10, 0x20
    r10 = t40;

    // 0x140ad470f: shr r10, cl
    r10 = t41;

    // 0x140ad4712: xor r10, r8
    r10 = t42;

    // 0x140ad4715: imul r10, rdi
    r10 = t43;

    // 0x140ad4719: xor r10, rax
    r10 = t44;

    // 0x140ad472b: sete dil
    rdi = t45;

    // 0x140ad472f: and edi, esi
    rdi = t46;

    // 0x140ad4731: imul rdi, rdx
    rdi = t47;

    // 0x140ad473f: mov r8, r9
    r8 = v3916;

    // 0x140ad4742: xor r8, rsi
    r8 = t48;

    // 0x140ad4745: imul r8, rsi
    r8 = t49;

    // 0x140ad4749: mov rcx, r8
    rcx = v4283;

    // 0x140ad474c: shr rcx, 0x3c
    rcx = t50;

    // 0x140ad4750: mov rax, r8
    rax = v4283;

    // 0x140ad4753: shr rax, 0x20
    rax = t51;

    // 0x140ad4757: shr rax, cl
    rax = t52;

    // 0x140ad4764: mov r11, r9
    r11 = v3916;

    // 0x140ad4767: xor r11, r10
    r11 = t53;

    // 0x140ad476a: imul r11, r10
    r11 = t54;

    // 0x140ad476e: mov rcx, r11
    rcx = v4323;

    // 0x140ad4771: shr rcx, 0x3c
    rcx = t55;

    // 0x140ad4775: mov rdx, r11
    rdx = v4323;

    // 0x140ad4778: shr rdx, 0x20
    rdx = t56;

    // 0x140ad477c: shr rdx, cl
    rdx = t57;

    // 0x140ad477f: xor rax, r8
    rax = t58;

    // 0x140ad4782: imul rax, rsi
    rax = t59;

    // 0x140ad4786: xor rdx, r11
    rdx = t60;

    // 0x140ad4789: imul rdx, r10
    rdx = t61;

    // 0x140ad478d: xor rax, rdx
    rax = t62;

    // 0x140ad479a: xor rcx, rax
    rcx = t63;

    // 0x140ad479d: mov r10, rcx
    r10 = v4383;

    // 0x140ad47b1: mov r11, r9
    r11 = v3916;

    // 0x140ad47b4: mov rsi, r9
    rsi = v3916;

    // 0x140ad47b7: xor rsi, rax
    rsi = t64;

    // 0x140ad47ba: imul rsi, rax
    rsi = t65;

    // 0x140ad47be: mov rcx, rsi
    rcx = v4416;

    // 0x140ad47c1: shr rcx, 0x3c
    rcx = t66;

    // 0x140ad47c5: mov r8, rsi
    r8 = v4416;

    // 0x140ad47c8: shr r8, 0x20
    r8 = t67;

    // 0x140ad47cc: shr r8, cl
    r8 = t68;

    // 0x140ad47cf: xor r8, rsi
    r8 = t69;

    // 0x140ad47d2: imul r8, rax
    r8 = t70;

    // 0x140ad47d6: xor r8, rdx
    r8 = t71;

    // 0x140ad47e3: xor rax, r8
    rax = t72;

    // 0x140ad47e6: mov r13, rax
    r13 = v4465;

    // 0x140ad47fa: mov rsi, r9
    rsi = v3916;

    // 0x140ad47fd: xor rsi, rax
    rsi = t73;

    // 0x140ad4800: imul rsi, rax
    rsi = t74;

    // 0x140ad4804: mov rcx, rsi
    rcx = v4496;

    // 0x140ad4807: shr rcx, 0x3c
    rcx = t75;

    // 0x140ad480b: mov r8, rsi
    r8 = v4496;

    // 0x140ad480e: shr r8, 0x20
    r8 = t76;

    // 0x140ad4812: shr r8, cl
    r8 = t77;

    // 0x140ad4815: xor r8, rsi
    r8 = t78;

    // 0x140ad4818: imul r8, rax
    r8 = t79;

    // 0x140ad481c: xor r8, rdx
    r8 = t80;

    // 0x140ad4829: xor rax, r8
    rax = t81;

    // 0x140ad482c: mov rsi, rax
    rsi = v4545;

    // 0x140ad4836: mov r12, rbx
    r12 = v2807;

    // 0x140ad4863: sub rax, rdi
    rax = t82;

    // 0x140ad4866: add rax, 0x8e2fa
    rax = t83;

    // 0x140ad486c: imul rax, rcx
    rax = v4632;

    // 0x140ad4870: mov rcx, r13
    rcx = v4472;

    // 0x140ad4873: or rcx, r10
    rcx = t84;

    // 0x140ad4879: or rcx, rsi
    rcx = t85;

    // 0x140ad487c: sete r13b
    r13 = t86;

    // 0x140ad488a: mov r8, r9
    r8 = v3916;

    // 0x140ad488d: xor r8, rsi
    r8 = t87;

    // 0x140ad4890: imul r8, rsi
    r8 = t88;

    // 0x140ad4894: mov rcx, r8
    rcx = v4680;

    // 0x140ad4897: shr rcx, 0x3c
    rcx = t89;

    // 0x140ad489b: mov r10, r8
    r10 = v4680;

    // 0x140ad489e: shr r10, 0x20
    r10 = t90;

    // 0x140ad48a2: shr r10, cl
    r10 = t91;

    // 0x140ad48a5: xor r10, r8
    r10 = t92;

    // 0x140ad48a8: imul r10, rsi
    r10 = t93;

    // 0x140ad48ac: xor r10, rdx
    r10 = t94;

    // 0x140ad48b6: mov rcx, qword ptr [r14]
    rcx = v2710;

    // 0x140ad48c0: add rcx, rdi
    rcx = t95;

    // 0x140ad48ca: add rdi, rax
    rdi = t96;

    // 0x140ad48d1: mov rsi, r10
    rsi = v4720;

    // 0x140ad48d4: sub rsi, rdi
    rsi = t97;

    // 0x140ad48e1: mov r10, r9
    r10 = v3916;

    // 0x140ad48e4: xor r10, r8
    r10 = t98;

    // 0x140ad48e7: imul r10, r8
    r10 = t99;

    // 0x140ad48eb: mov rcx, r10
    rcx = v4810;

    // 0x140ad48ee: shr rcx, 0x3c
    rcx = t100;

    // 0x140ad48f2: mov rdx, r10
    rdx = v4810;

    // 0x140ad48f5: shr rdx, 0x20
    rdx = t101;

    // 0x140ad48f9: shr rdx, cl
    rdx = t102;

    // 0x140ad4906: add rdi, rsi
    rdi = t103;

    // 0x140ad4909: xor rdx, r10
    rdx = t104;

    // 0x140ad490c: imul rdx, r8
    rdx = t105;

    // 0x140ad491a: mov r8, r9
    r8 = v3916;

    // 0x140ad491d: xor r8, rsi
    r8 = t106;

    // 0x140ad4920: imul r8, rsi
    r8 = t107;

    // 0x140ad4924: mov rcx, r8
    rcx = v4871;

    // 0x140ad4927: shr rcx, 0x3c
    rcx = t108;

    // 0x140ad492b: mov r10, r8
    r10 = v4871;

    // 0x140ad492e: shr r10, 0x20
    r10 = t109;

    // 0x140ad4932: shr r10, cl
    r10 = t110;

    // 0x140ad4935: xor r10, r8
    r10 = t111;

    // 0x140ad4938: imul r10, rsi
    r10 = t112;

    // 0x140ad493c: xor r10, rdx
    r10 = t113;

    // 0x140ad4949: xor r9, r10
    r9 = t114;

    // 0x140ad495d: mov r10, r11
    r10 = v4405;

    // 0x140ad4960: xor r10, r8
    r10 = t115;

    // 0x140ad4963: imul r10, r8
    r10 = t116;

    // 0x140ad4967: mov rcx, r10
    rcx = v4949;

    // 0x140ad496a: shr rcx, 0x3c
    rcx = t117;

    // 0x140ad496e: mov rsi, r10
    rsi = v4949;

    // 0x140ad4971: shr rsi, 0x20
    rsi = t118;

    // 0x140ad4975: shr rsi, cl
    rsi = t119;

    // 0x140ad4978: xor rsi, r10
    rsi = t120;

    // 0x140ad497b: imul rsi, r8
    rsi = t121;

    // 0x140ad497f: xor rsi, rdx
    rsi = t122;

    // 0x140ad498c: mov r10, r11
    r10 = v4405;

    // 0x140ad4993: xor r10, r8
    r10 = t123;

    // 0x140ad4996: imul r10, r8
    r10 = t124;

    // 0x140ad499a: mov rcx, r10
    rcx = v5018;

    // 0x140ad499d: shr rcx, 0x3c
    rcx = t125;

    // 0x140ad49a1: mov rbx, r10
    rbx = v5018;

    // 0x140ad49a4: shr rbx, 0x20
    rbx = t126;

    // 0x140ad49a8: shr rbx, cl
    rbx = t127;

    // 0x140ad49b5: xor rcx, rsi
    rcx = t128;

    // 0x140ad49b8: mov rsi, rcx
    rsi = v5049;

    // 0x140ad49c2: xor rbx, r10
    rbx = t129;

    // 0x140ad49c5: imul rbx, r8
    rbx = t130;

    // 0x140ad49c9: xor rbx, rdx
    rbx = t131;

    // 0x140ad49d6: xor rcx, rbx
    rcx = t132;

    // 0x140ad49d9: mov r10, rcx
    r10 = v5089;

    // 0x140ad49e3: and r13d, r15d
    r13 = t133;

    // 0x140ad49ed: imul rdi, r13
    rdi = t134;

    // 0x140ad49f5: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3079;

    // 0x140ad4a02: mov r12, qword ptr [rbp - 0x20]
    r12 = v4770;

    // 0x140ad4a06: add r12, rdi
    r12 = t135;

    // 0x140ad4a13: sub r8, r12
    r8 = t136;

    // 0x140ad4a16: mov rdi, r12
    rdi = v5156;

    // 0x140ad4a24: mov rcx, rsi
    rcx = v5056;

    // 0x140ad4a27: or rcx, r9
    rcx = t137;

    // 0x140ad4a2d: or rcx, r10
    rcx = t138;

    // 0x140ad4a30: sete r9b
    r9 = t139;

    // 0x140ad4a3e: xor r11, rsi
    r11 = t140;

    // 0x140ad4a41: imul r11, rsi
    r11 = t141;

    // 0x140ad4a45: mov rcx, r11
    rcx = v5227;

    // 0x140ad4a48: shr rcx, 0x3c
    rcx = t142;

    // 0x140ad4a4c: mov rbx, r11
    rbx = v5227;

    // 0x140ad4a4f: shr rbx, 0x20
    rbx = t143;

    // 0x140ad4a53: shr rbx, cl
    rbx = t144;

    // 0x140ad4a56: xor rbx, r11
    rbx = t145;

    // 0x140ad4a59: imul rbx, rsi
    rbx = t146;

    // 0x140ad4a5d: xor rbx, rdx
    rbx = t147;

    // 0x140ad4a60: sub rbx, r12
    rbx = t148;

    // 0x140ad4a63: sub rbx, r8
    rbx = v5274;

    // 0x140ad4a70: add rdx, rbx
    rdx = t149;

    // 0x140ad4a8c: add rcx, r12
    rcx = v5156;

    // 0x140ad4a99: sub rsi, rcx
    rsi = t150;

    // 0x140ad4a9c: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x140ad4ab1: mov r15, rcx
    r15 = v5355;

    // 0x140ad4ab4: mov r9, rcx
    r9 = v5355;

    // 0x140ad4abe: mov rcx, r15
    rcx = v5370;

    // 0x140ad4ac5: mov rbx, r15
    rbx = v5370;

    // 0x140ad4ad9: mov r13, r9
    r13 = v5361;

    // 0x140ad4ae3: mov rcx, r13
    rcx = v5410;

    // 0x140ad4aea: mov r14, r13
    r14 = v5410;

    // 0x140ad4b02: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3143;

    // 0x140ad4b38: mov r14, r9
    r14 = v5361;

    // 0x140ad4b42: mov rcx, r14
    rcx = v5521;

    // 0x140ad4b49: mov r15, r14
    r15 = v5521;

    // 0x140ad4b78: mov r14, r9
    r14 = v5361;

    // 0x140ad4b89: mov rcx, r14
    rcx = v5604;

    // 0x140ad4b90: mov r15, r14
    r15 = v5604;

    // 0x140ad4bcb: mov r14, r9
    r14 = v5361;

    // 0x140ad4bd5: mov rcx, r14
    rcx = v5680;

    // 0x140ad4bdc: mov r9, r14
    r9 = v5680;

    // 0x140ad4be6: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x140ad4bee: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x140ad4bf9: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x140ad4c20: mov rcx, qword ptr [r11 + 0xf0]
    rcx = v2406;

    // 0x140ad4c2e: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x140ad4c3c: mov rcx, qword ptr [r11 + 0x100]
    rcx = v2055;

    // 0x140ad4c4a: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x140ad4c58: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x140ad4c66: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x140ad4c74: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x140ad4c82: mov rcx, qword ptr [r11 + 0x198]
    rcx = v2729;

    // 0x140ad4c9a: mov r10, qword ptr [rbp - 0x18]
    r10 = v2897;

    // 0x140ad4ca3: mov rcx, r9
    rcx = v5702;

    // 0x140ad4cb7: sub rcx, rdi
    rcx = t151;

    // 0x140ad4cba: sub rcx, r8
    rcx = v5932;

    // 0x140ad4cbd: sub rcx, rdx
    rcx = v5940;

    // 0x140ad4cc0: sub rcx, rsi
    rcx = v5948;

    // 0x140ad4ccd: add rdx, rcx
    rdx = t152;

    // 0x140ad4cd0: add rax, qword ptr [rbp - 0xd8]
    rax = t153;

    // 0x140ad4cd7: add rax, qword ptr [rbp - 0x30]
    rax = t154;

    // 0x140ad4cdb: add rax, qword ptr [rbp - 0xe0]
    rax = v5982;

    // 0x140ad4ce2: add rax, rsi
    rax = v5990;

    // 0x140ad4cef: add rcx, rax
    rcx = t155;

    // 0x140ad4cf2: mov al, byte ptr [rbp - 1]
    rax = t156;

    // 0x140ad4cf5: and al, byte ptr [rbp - 2]
    rax = t156;

    // 0x140ad4cf8: and al, r12b
    rax = t156;

    // 0x140ad4d09: add rcx, rdx
    rcx = v6008;

    // 0x140ad4d16: mov r9, qword ptr [rbp - 0x10]
    r9 = v4405;

    // 0x140ad4d1a: mov ebx, r9d
    rbx = t157;

    // 0x140ad4d1d: and ebx, r10d
    rbx = t158;

    // 0x140ad4d20: mov eax, r9d
    rax = t159;

    // 0x140ad4d23: and eax, 0x190b5d39
    rax = t160;

    // 0x140ad4d28: add eax, eax
    rax = t161;

    // 0x140ad4d2a: lea r8d, [r9 + 0x590b5d39]
    r8 = t162;

    // 0x140ad4d31: and r8d, r10d
    r8 = t163;

    // 0x140ad4d34: neg eax
    rax = t164;

    // 0x140ad4d36: add eax, r9d
    rax = t165;

    // 0x140ad4d39: add eax, 0x590b5d39
    rax = t166;

    // 0x140ad4d3e: and eax, r10d
    rax = t167;

    // 0x140ad4d41: mov rcx, r9
    rcx = v6077;

    // 0x140ad4d44: shr rcx, 0x1f
    rcx = t168;

    // 0x140ad4d48: mov edx, ecx
    rdx = t169;

    // 0x140ad4d4a: and edx, r10d
    rdx = t170;

    // 0x140ad4d4d: mov rdi, r9
    rdi = v6077;

    // 0x140ad4d50: mov r15, r9
    r15 = v6077;

    // 0x140ad4d53: shr rdi, 0x1e
    rdi = t171;

    // 0x140ad4d57: and edi, 0x2aa7d561
    rdi = t172;

    // 0x140ad4d62: seta sil
    rsi = t173;

    // 0x140ad4d69: adc ecx, 0x1553eab0
    rcx = t174;

    // 0x140ad4d6f: mov r8d, ecx
    r8 = t174;

    // 0x140ad4d72: sub r8d, edi
    r8 = t175;

    // 0x140ad4d75: sub r8d, esi
    r8 = t176;

    // 0x140ad4d78: mov ebx, r8d
    rbx = t176;

    // 0x140ad4d7b: shl r8, 0x1f
    r8 = t177;

    // 0x140ad4d7f: or rax, r8
    rax = t178;

    // 0x140ad4d82: and ebx, r10d
    rbx = t179;

    // 0x140ad4d85: mov r8, r9
    r8 = v6077;

    // 0x140ad4d88: shr r8, 0x3e
    r8 = t180;

    // 0x140ad4d8c: mov r14, r9
    r14 = v6077;

    // 0x140ad4d8f: shr r14, 0x3d
    r14 = t181;

    // 0x140ad4d93: and r14b, 2
    r14 = t182;

    // 0x140ad4d97: and ecx, r10d
    rcx = t183;

    // 0x140ad4d9a: add edi, esi
    rdi = t184;

    // 0x140ad4d9c: neg edi
    rdi = t185;

    // 0x140ad4da4: sete dil
    rdi = t186;

    // 0x140ad4da8: and sil, dil
    rsi = t187;

    // 0x140ad4dad: seta bl
    rbx = t188;

    // 0x140ad4dba: mov r10, qword ptr [rbp - 0x48]
    r10 = v2957;

    // 0x140ad4dbe: mov r11, qword ptr [rbp - 0x40]
    r11 = v2987;

    // 0x140ad4dc6: or bl, sil
    rbx = t189;

    // 0x140ad4dc9: or bl, r14b
    rbx = t190;

    // 0x140ad4dce: adc r8b, 0
    r8 = t191;

    // 0x140ad4dd2: sub r8b, bl
    r8 = t192;

    // 0x140ad4dd5: inc r8b
    r8 = t193;

    // 0x140ad4dd8: movzx ecx, r8b
    rcx = t194;

    // 0x140ad4ddc: shl rcx, 0x3e
    rcx = t195;

    // 0x140ad4dea: and rax, rdx
    rax = t196;

    // 0x140ad4ded: or rax, rcx
    rax = t197;

    // 0x140ad4df0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4545;

    // 0x140ad4df7: or rdx, qword ptr [rbp - 0x108]
    rdx = t198;

    // 0x140ad4dfe: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5300;

    // 0x140ad4e05: or rcx, qword ptr [rbp - 0x20]
    rcx = v5176;

    // 0x140ad4e09: mov r9, rcx
    r9 = v6450;

    // 0x140ad4e13: mov r8b, byte ptr [rbp - 0x50]
    r8 = t199;

    // 0x140ad4e1a: or rdx, qword ptr [rbp - 0x110]
    rdx = t200;

    // 0x140ad4e21: setne bl
    rbx = t201;

    // 0x140ad4e2e: mov rdx, r15
    rdx = v6178;

    // 0x140ad4e31: and rdx, rdi
    rdx = t202;

    // 0x140ad4e34: mov esi, r15d
    rsi = t203;

    // 0x140ad4e37: and esi, 0xf71639c
    rsi = t204;

    // 0x140ad4e3d: add rsi, rsi
    rsi = t205;

    // 0x140ad4e40: lea r12, [r15 + 0xf71639c]
    r12 = t206;

    // 0x140ad4e47: and r12, rdi
    r12 = t207;

    // 0x140ad4e4a: neg rsi
    rsi = t208;

    // 0x140ad4e4d: add rsi, r15
    rsi = t209;

    // 0x140ad4e50: add rsi, 0xf71639c
    rsi = t210;

    // 0x140ad4e57: and rsi, rdi
    rsi = t211;

    // 0x140ad4e5a: or bl, r8b
    rbx = t201;

    // 0x140ad4e5d: and bl, cl
    rbx = t212;

    // 0x140ad4e5f: movzx ecx, bl
    rcx = t213;

    // 0x140ad4e66: or rcx, r9
    rcx = v6576;

    // 0x140ad4e6d: mov r8, qword ptr [rbp - 0x78]
    r8 = v5709;

    // 0x140ad4e71: sub r8, rax
    r8 = t214;

    // 0x140ad4e74: mov rdi, r8
    rdi = v6609;

    // 0x140ad4e77: imul rdi, rcx
    rdi = t215;

    // 0x140ad4e7b: mov rcx, r15
    rcx = v6178;

    // 0x140ad4e7e: shr rcx, 0x21
    rcx = t216;

    // 0x140ad4e82: mov rbx, r15
    rbx = v6178;

    // 0x140ad4e85: shr rbx, 0x20
    rbx = t217;

    // 0x140ad4e89: and ebx, 0x7aadfec4
    rbx = t218;

    // 0x140ad4e95: seta r14b
    r14 = t219;

    // 0x140ad4e99: or r14d, ebx
    r14 = t220;

    // 0x140ad4e9f: adc ecx, 0
    rcx = t221;

    // 0x140ad4ea2: sub ecx, r14d
    rcx = t222;

    // 0x140ad4ea5: add ecx, 0x7d56ff62
    rcx = t223;

    // 0x140ad4eab: shl rcx, 0x21
    rcx = t224;

    // 0x140ad4eaf: or rcx, rsi
    rcx = t225;

    // 0x140ad4eb2: sub rcx, rax
    rcx = t226;

    // 0x140ad4eb5: add rax, rdi
    rax = t227;

    // 0x140ad4eb8: sub rcx, rdi
    rcx = t228;

    // 0x140ad4ebb: mov rdx, r8
    rdx = v6609;

    // 0x140ad4ebe: sub rdx, rdi
    rdx = t229;

    // 0x140ad4ec1: mov r9, qword ptr [rbp - 0x80]
    r9 = v5472;

    // 0x140ad4ec9: add rax, rcx
    rax = v6731;

    // 0x140ad4ecc: sub rdx, rcx
    rdx = v6749;

    // 0x140ad4ed4: add rdx, rax
    rdx = v6763;

    // 0x140ad4edb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5774;

    // 0x140ad4ee2: mov rcx, rsi
    rcx = v6802;

    // 0x140ad4ef3: mov rax, rcx
    rax = v6806;

    // 0x140ad4ef9: mov rbx, rax
    rbx = v6817;

    // 0x140ad4efc: mov rdi, rdx
    rdi = v6818;

    // 0x140ad4f1d: mov rsi, rax
    rsi = v6841;

    // 0x140ad4f20: add rcx, rdi
    rcx = v6824;

    // 0x140ad4f23: add rsi, rbx
    rsi = v6822;

    // 0x140ad4f54: mov rcx, rsi
    rcx = v6856;

    // 0x140ad4f67: mov rax, rsi
    rax = v6856;

    // 0x140ad4f86: mov r11, qword ptr [rbp - 0x70]
    r11 = v3211;

    // 0x140ad4f8a: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3329;

    // 0x140ad4fb8: mov r11, rsi
    r11 = v6856;

    // 0x140ad4fe3: mov r14, qword ptr [rbp - 0x68]
    r14 = v3389;

    // 0x140ad5003: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3449;

    // 0x140ad5007: mov rax, qword ptr [rax + rcx]
    rax = v6354;

    // 0x140ad5019: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3509;

    // 0x140ad501d: mov rax, qword ptr [rax + rcx]
    rax = v6354;

    // 0x140ad502f: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3569;

    // 0x140ad5036: mov rax, qword ptr [rax + rcx]
    rax = v6354;

    // 0x140ad5048: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3629;

    // 0x140ad504f: mov rax, qword ptr [rax + rcx]
    rax = v6354;

    // 0x140ad505d: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3689;

    // 0x140ad5064: mov rcx, qword ptr [rcx + rsi]
    rcx = v6354;

    // 0x140ad5072: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3749;

    // 0x140ad5079: mov rsi, qword ptr [rsi + rdi]
    rsi = v6354;

    // 0x140ad508b: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3820;

    // 0x140ad5092: mov rsi, qword ptr [rsi + rdi]
    rsi = v6354;

    // 0x140ad50b9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5176;

    // 0x140ad50bd: or rdi, r9
    rdi = v6757;

    // 0x140ad50c0: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5300;

    // 0x140ad50c7: or rdi, r12
    rdi = v7302;

    // 0x140ad50ca: mov rdx, rdi
    rdx = v7304;

    // 0x140ad50cd: mov r8, rdi
    r8 = v7304;

    // 0x140ad50d4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6034;

    // 0x140ad50d8: or rdx, rdi
    rdx = v7326;

    // 0x140ad50db: or rdx, qword ptr [rbp - 0x40]
    rdx = v6576;

    // 0x140ad50df: mov r9, qword ptr [rbp - 0x88]
    r9 = v5722;

    // 0x140ad50e6: sub r9, rbx
    r9 = t230;

    // 0x140ad50e9: imul r9, rdx
    r9 = t231;

    // 0x140ad50ed: add r9, rbx
    r9 = t232;

    // 0x140ad50f7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5361;

    // 0x140ad5101: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4604;

    // 0x140ad5108: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5110;

    // 0x140ad510f: or rbx, r13
    rbx = t233;

    // 0x140ad5112: or rbx, r8
    rbx = v7389;

    // 0x140ad5115: or rbx, rdi
    rbx = v7396;

    // 0x140ad5118: imul rdx, rbx
    rdx = t234;

    // 0x140ad511c: add rdx, rcx
    rdx = t235;

    // 0x140ad5126: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5735;

    // 0x140ad512d: mov r9, rcx
    r9 = v7433;

    // 0x140ad5130: sub r9, rsi
    r9 = t236;

    // 0x140ad5133: imul r9, rbx
    r9 = t237;

    // 0x140ad5137: add r9, rsi
    r9 = t238;

    // 0x140ad513a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4405;

    // 0x140ad513e: sub rdx, rax
    rdx = t239;

    // 0x140ad5141: imul rdx, rbx
    rdx = t240;

    // 0x140ad5145: add rdx, rax
    rdx = t241;

    // 0x140ad5156: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5748;

    // 0x140ad5165: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5761;

    // 0x140ad5178: mov r15, qword ptr [rbp - 0x38]
    r15 = v2807;

    // 0x140ad5182: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3079;

    // 0x140ad518f: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3143;

    // 0x140ad51ab: or eax, r13d
    rax = t133;

    // 0x140ad51ae: or eax, edx
    rax = t242;

    // 0x140ad51b0: imul r8, rax
    r8 = t243;

    // 0x140ad51b4: mul r10
    rax = t244;
    rdx = t245;

    // 0x140ad51b7: add rdx, r8
    rdx = t246;

    // 0x140ad51ba: add rax, rdi
    rax = t247;

    // 0x140ad51bd: adc rdx, rsi
    rdx = t248;

    // 0x140ad51c0: mov esi, ecx
    rsi = t249;

    // 0x140ad51c2: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5774;

    // 0x140ad51c9: sub r13, rsi
    r13 = t250;

    // 0x140ad51cc: imul r13, rbx
    r13 = t251;

    // 0x140ad51d0: add r13, rsi
    r13 = t252;

    // 0x140ad51d3: mov r15, qword ptr [rbp - 0x118]
    r15 = v5787;

    // 0x140ad51da: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7224;

    // 0x140ad51de: sub r15, rsi
    r15 = t253;

    // 0x140ad51e1: imul r15, rbx
    r15 = t254;

    // 0x140ad51e5: add r15, rsi
    r15 = t255;

    // 0x140ad51e8: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5089;

    // 0x140ad51ef: or rdi, qword ptr [rbp - 0x160]
    rdi = t256;

    // 0x140ad51f6: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5800;

    // 0x140ad51fd: mov r10, qword ptr [rbp - 0x120]
    r10 = v5865;

    // 0x140ad5204: sub rcx, r10
    rcx = t257;

    // 0x140ad5207: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6034;

    // 0x140ad520b: or rsi, qword ptr [rbp - 0x80]
    rsi = v5472;

    // 0x140ad521a: or rdi, qword ptr [rbp - 0x168]
    rdi = t258;

    // 0x140ad522b: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v3880;

    // 0x140ad5232: mov rdi, qword ptr [rdi + r11]
    rdi = v6354;

    // 0x140ad523a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2673;

    // 0x140ad5241: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6056;

    // 0x140ad5248: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6783;

    // 0x140ad5250: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7356;

    // 0x140ad525b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7414;

    // 0x140ad526a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7471;

    // 0x140ad5291: mov r13, r8
    r13 = v7760;

    // 0x140ad5294: setne al
    rax = t259;

    // 0x140ad5297: or al, r14b
    rax = t260;

    // 0x140ad529a: and al, r12b
    rax = t261;

    // 0x140ad529d: movzx eax, al
    rax = t262;

    // 0x140ad52a0: or rax, rsi
    rax = v7902;

    // 0x140ad52a3: imul rax, rcx
    rax = t263;

    // 0x140ad52a7: add rax, r10
    rax = t264;

    // 0x140ad52b1: mov rax, qword ptr [rbp - 0x130]
    rax = v5813;

    // 0x140ad52b8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7178;

    // 0x140ad52bc: sub rax, rcx
    rax = t265;

    // 0x140ad52bf: imul rax, rbx
    rax = t266;

    // 0x140ad52c3: add rax, rcx
    rax = t267;

    // 0x140ad52cd: mov rax, qword ptr [rbp - 0x138]
    rax = v5826;

    // 0x140ad52d4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7161;

    // 0x140ad52d8: sub rax, rcx
    rax = t268;

    // 0x140ad52db: imul rax, rbx
    rax = t269;

    // 0x140ad52df: add rax, rcx
    rax = t270;

    // 0x140ad530b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5852;

    // 0x140ad5312: sub rsi, rdx
    rsi = t271;

    // 0x140ad5315: mov r8, qword ptr [rbp - 0x140]
    r8 = v5839;

    // 0x140ad531c: mov r12, r8
    r12 = v8041;

    // 0x140ad531f: sub r8, rdx
    r8 = t272;

    // 0x140ad532c: add rsi, rdx
    rsi = t273;

    // 0x140ad532f: mov r11, qword ptr [rbp - 0x50]
    r11 = v6589;

    // 0x140ad5333: imul r11, rsi
    r11 = t274;

    // 0x140ad5337: sub r8, r11
    r8 = t275;

    // 0x140ad533a: sub rsi, r11
    rsi = t276;

    // 0x140ad5344: add r11, rcx
    r11 = t277;

    // 0x140ad5347: mov rsi, rcx
    rsi = v8023;

    // 0x140ad534a: mov rax, qword ptr [rbp - 0x70]
    rax = v7195;

    // 0x140ad5351: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4604;

    // 0x140ad5358: imul rsi, r15
    rsi = v8108;

    // 0x140ad535c: sub r12, rax
    r12 = t278;

    // 0x140ad5366: sub r12, rsi
    r12 = t279;

    // 0x140ad5369: add r8, rdx
    r8 = t280;

    // 0x140ad5376: add rdx, qword ptr [rbp - 0x170]
    rdx = t281;

    // 0x140ad537d: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4738;

    // 0x140ad5388: add rdx, rsi
    rdx = t282;

    // 0x140ad5392: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5110;

    // 0x140ad5399: imul rdx, rcx
    rdx = t283;

    // 0x140ad539d: sub rsi, rdx
    rsi = t284;

    // 0x140ad53aa: add rdi, rsi
    rdi = t285;

    // 0x140ad53b7: imul rsi, r15
    rsi = v8225;

    // 0x140ad53c5: imul r15, r9
    r15 = v8231;

    // 0x140ad53d7: imul r9, rcx
    r9 = t286;

    // 0x140ad53db: sub r15, r9
    r15 = t287;

    // 0x140ad53e8: add r10, r15
    r10 = t288;

    // 0x140ad53f0: mov rax, qword ptr [rbp - 0x80]
    rax = v5472;

    // 0x140ad53f8: sub r15, r10
    r15 = v8245;

    // 0x140ad5405: add rbx, r15
    rbx = t289;

    // 0x140ad540c: sub r15, rbx
    r15 = v8273;

    // 0x140ad540f: add r15, r14
    r15 = t290;

    // 0x140ad5412: mov rax, qword ptr [rbp - 0x98]
    rax = v8077;

    // 0x140ad5419: sub rax, r8
    rax = v8311;

    // 0x140ad541c: mov r14, qword ptr [rbp - 0x18]
    r14 = v6034;

    // 0x140ad542c: or r14, rcx
    r14 = v8201;

    // 0x140ad542f: or r14, qword ptr [rbp - 0x20]
    r14 = v8335;

    // 0x140ad5433: imul r14, r12
    r14 = t291;

    // 0x140ad5437: add r14, qword ptr [rbp - 0x10]
    r14 = t292;

    // 0x140ad5442: add r11, r8
    r11 = v8096;

    // 0x140ad5445: add r11, rax
    r11 = v8372;

    // 0x140ad544f: mov rax, qword ptr [rbp - 0x28]
    rax = v7747;

    // 0x140ad5453: add rax, rdx
    rax = t293;

    // 0x140ad5456: add rdi, rax
    rdi = v8401;

    // 0x140ad548c: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3230;

    // 0x140ad5496: add rax, qword ptr [rbp - 0xd8]
    rax = t294;

    // 0x140ad54a7: add rsi, r9
    rsi = t295;

    // 0x140ad54aa: add rsi, r10
    rsi = v8497;

    // 0x140ad54ad: add rsi, rbx
    rsi = v8505;

    // 0x140ad54b0: add rsi, r15
    rsi = v8513;

    // 0x140ad54bd: add rax, rsi
    rax = t296;

    // 0x140ad54c0: add rax, qword ptr [rbp - 0x30]
    rax = t297;

    // 0x140ad54c4: mov r12, r13
    r12 = v7882;

    // 0x140ad54ce: pop rbp
    rbp = v2057;

    // 0x14041b93d: mov rsp, r12
    rsp = v8547;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7775;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7788;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7801;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7449;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7825;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t298;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7663;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7687;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7915;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7950;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7985;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8353;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8380;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v8632;

    // 0x14001603c: mov rax, rcx
    rax = v8575;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v8575;

    // 0x140016056: imul r10, r9
    r10 = t299;

    // 0x14001605a: mov rbx, r10
    rbx = v8720;

    // 0x14001605d: shr rbx, 0x20
    rbx = t300;

    // 0x140016061: mov rcx, r10
    rcx = v8720;

    // 0x140016064: shr rcx, 0x3c
    rcx = t301;

    // 0x140016068: shr rbx, cl
    rbx = t302;

    // 0x14001606b: xor rbx, r10
    rbx = t303;

    // 0x14001606e: imul rbx, r9
    rbx = t304;

    // 0x140016072: xor rbx, rax
    rbx = t305;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t306;

    // 0x140016099: xor rdi, rax
    rdi = t307;

    // 0x14001609c: xor rdi, rcx
    rdi = t308;

    // 0x14001609f: imul rbx, rdx
    rbx = t309;

    // 0x1400160aa: sub rax, rbx
    rax = t310;

    // 0x1400160ad: mov rcx, rdi
    rcx = v8795;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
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
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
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
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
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
    *(uint8_t*)0x7fff001feecf = t332;
    *(uint8_t*)0x7fff001feece = t333;
    *(uint8_t*)0x7fff001feecd = t334;
    *(uint8_t*)0x7fff001feecc = t335;
    *(uint8_t*)0x7fff001feecb = t336;
    *(uint8_t*)0x7fff001feeca = t337;
    *(uint8_t*)0x7fff001feec9 = t338;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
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
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t353;
    *(uint8_t*)0x7fff001fef3e = t354;
    *(uint8_t*)0x7fff001fef3d = t355;
    *(uint8_t*)0x7fff001fef3c = t356;
    *(uint8_t*)0x7fff001fef3b = t357;
    *(uint8_t*)0x7fff001fef3a = t358;
    *(uint8_t*)0x7fff001fef39 = t359;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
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
    *(uint8_t*)0x7fff001fef97 = t374;
    *(uint8_t*)0x7fff001fef96 = t375;
    *(uint8_t*)0x7fff001fef95 = t376;
    *(uint8_t*)0x7fff001fef94 = t377;
    *(uint8_t*)0x7fff001fef93 = t378;
    *(uint8_t*)0x7fff001fef92 = t379;
    *(uint8_t*)0x7fff001fef91 = t380;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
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
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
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

    // 0x1403d3316: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1414edde4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1414eddf2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1414ede07: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140ad424b: push rbp
    *(uint8_t*)0x7fff001fee37 = t367;
    *(uint8_t*)0x7fff001fee36 = t368;
    *(uint8_t*)0x7fff001fee35 = t369;
    *(uint8_t*)0x7fff001fee34 = t370;
    *(uint8_t*)0x7fff001fee33 = t371;
    *(uint8_t*)0x7fff001fee32 = t372;
    *(uint8_t*)0x7fff001fee31 = t373;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ad4278: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x18b075e179c0b5a5;

    // 0x140ad428b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x18b075e179c0b5a6;

    // 0x140ad42c3: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x140ad42f1: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2957;

    // 0x140ad4312: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2987;

    // 0x140ad434e: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xb41b37d47e1140ed;

    // 0x140ad4351: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140ad4361: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xb41b37d47e1140ee;

    // 0x140ad4368: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3079;

    // 0x140ad4395: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x986c510fecc3a256;

    // 0x140ad43c5: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3143;

    // 0x140ad43d3: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3211;

    // 0x140ad43df: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x1;
    *(uint8_t*)0x7fff001fec73 = 0x40;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x3d;
    *(uint64_t*)0x7fff001fec70 = v3230;

    // 0x140ad4434: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x1;
    *(uint8_t*)0x7fff001fec8b = 0x40;
    *(uint8_t*)0x7fff001fec8a = 0x1;
    *(uint8_t*)0x7fff001fec89 = 0x60;
    *(uint64_t*)0x7fff001fec88 = v3329;

    // 0x140ad4465: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3389;

    // 0x140ad4493: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3449;

    // 0x140ad44c1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3509;

    // 0x140ad44ef: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0xbe;
    *(uint8_t*)0x7fff001fec96 = 0xa9;
    *(uint8_t*)0x7fff001fec95 = 0x26;
    *(uint8_t*)0x7fff001fec94 = 0x6;
    *(uint8_t*)0x7fff001fec93 = 0x99;
    *(uint8_t*)0x7fff001fec92 = 0xb6;
    *(uint8_t*)0x7fff001fec91 = 0xdf;
    *(uint64_t*)0x7fff001fec90 = v3569;

    // 0x140ad4520: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x7b;
    *(uint8_t*)0x7fff001fec9e = 0x20;
    *(uint8_t*)0x7fff001fec9d = 0xc4;
    *(uint8_t*)0x7fff001fec9c = 0xd4;
    *(uint8_t*)0x7fff001fec9b = 0xf4;
    *(uint8_t*)0x7fff001fec9a = 0x48;
    *(uint8_t*)0x7fff001fec99 = 0x9a;
    *(uint64_t*)0x7fff001fec98 = v3629;

    // 0x140ad4551: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x71;
    *(uint8_t*)0x7fff001feca6 = 0x67;
    *(uint8_t*)0x7fff001feca5 = 0xc1;
    *(uint8_t*)0x7fff001feca4 = 0x83;
    *(uint8_t*)0x7fff001feca3 = 0x61;
    *(uint8_t*)0x7fff001feca2 = 0x17;
    *(uint8_t*)0x7fff001feca1 = 0x96;
    *(uint64_t*)0x7fff001feca0 = v3689;

    // 0x140ad4582: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0xaa;
    *(uint8_t*)0x7fff001fecae = 0x84;
    *(uint8_t*)0x7fff001fecad = 0xb7;
    *(uint8_t*)0x7fff001fecac = 0xd3;
    *(uint8_t*)0x7fff001fecab = 0x4d;
    *(uint8_t*)0x7fff001fecaa = 0x28;
    *(uint8_t*)0x7fff001feca9 = 0xdb;
    *(uint64_t*)0x7fff001feca8 = v3749;

    // 0x140ad45b0: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xf0;
    *(uint64_t*)0x7fff001fec78 = v2853;

    // 0x140ad45ba: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x9e;
    *(uint8_t*)0x7fff001fecb6 = 0xc0;
    *(uint8_t*)0x7fff001fecb5 = 0xb2;
    *(uint8_t*)0x7fff001fecb4 = 0x62;
    *(uint8_t*)0x7fff001fecb3 = 0x22;
    *(uint8_t*)0x7fff001fecb2 = 0xaa;
    *(uint8_t*)0x7fff001fecb1 = 0x15;
    *(uint64_t*)0x7fff001fecb0 = v3820;

    // 0x140ad45eb: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x4;
    *(uint8_t*)0x7fff001fec86 = 0x8a;
    *(uint8_t*)0x7fff001fec85 = 0x44;
    *(uint8_t*)0x7fff001fec84 = 0x52;
    *(uint8_t*)0x7fff001fec83 = 0x88;
    *(uint8_t*)0x7fff001fec82 = 0x52;
    *(uint8_t*)0x7fff001fec81 = 0xe9;
    *(uint64_t*)0x7fff001fec80 = v3880;

    // 0x140ad45fa: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140ad4728: cmp r10, rax
    *(bytes<0>*)<sym> = t395;

    // 0x140ad472f: and edi, esi
    *(bytes<0>*)<sym> = t396;

    // 0x140ad47a0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t397;
    *(uint8_t*)0x7fff001fed26 = t398;
    *(uint8_t*)0x7fff001fed25 = t399;
    *(uint8_t*)0x7fff001fed24 = t400;
    *(uint8_t*)0x7fff001fed23 = t401;
    *(uint8_t*)0x7fff001fed22 = t402;
    *(uint8_t*)0x7fff001fed21 = t403;
    *(uint64_t*)0x7fff001fed20 = v4383;

    // 0x140ad47e9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t404;
    *(uint8_t*)0x7fff001fed2e = t405;
    *(uint8_t*)0x7fff001fed2d = t406;
    *(uint8_t*)0x7fff001fed2c = t407;
    *(uint8_t*)0x7fff001fed2b = t408;
    *(uint8_t*)0x7fff001fed2a = t409;
    *(uint8_t*)0x7fff001fed29 = t410;
    *(uint64_t*)0x7fff001fed28 = v4465;

    // 0x140ad482f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t411;
    *(uint8_t*)0x7fff001fed36 = t412;
    *(uint8_t*)0x7fff001fed35 = t413;
    *(uint8_t*)0x7fff001fed34 = t414;
    *(uint8_t*)0x7fff001fed33 = t415;
    *(uint8_t*)0x7fff001fed32 = t416;
    *(uint8_t*)0x7fff001fed31 = t417;
    *(uint64_t*)0x7fff001fed30 = v4545;

    // 0x140ad4844: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x74;
    *(uint8_t*)0x7fff001fedfe = 0x7a;
    *(uint8_t*)0x7fff001fedfd = 0xcc;
    *(uint8_t*)0x7fff001fedfc = 0xb1;
    *(uint8_t*)0x7fff001fedfb = 0x15;
    *(uint8_t*)0x7fff001fedfa = 0xd5;
    *(uint8_t*)0x7fff001fedf9 = 0x3c;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140ad4848: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3870;

    // 0x140ad4852: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4604;

    // 0x140ad48af: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t418;
    *(uint8_t*)0x7fff001fecc6 = t419;
    *(uint8_t*)0x7fff001fecc5 = t420;
    *(uint8_t*)0x7fff001fecc4 = t421;
    *(uint8_t*)0x7fff001fecc3 = t422;
    *(uint8_t*)0x7fff001fecc2 = t423;
    *(uint8_t*)0x7fff001fecc1 = t424;
    *(uint64_t*)0x7fff001fecc0 = v4720;

    // 0x140ad48b9: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x3c;
    *(uint8_t*)0x7fff001fecbe = 0x39;
    *(uint8_t*)0x7fff001fecbd = 0x3b;
    *(uint8_t*)0x7fff001fecbc = 0xfe;
    *(uint8_t*)0x7fff001fecbb = 0x50;
    *(uint8_t*)0x7fff001fecba = 0x95;
    *(uint8_t*)0x7fff001fecb9 = 0xf1;
    *(uint64_t*)0x7fff001fecb8 = v4738;

    // 0x140ad48c3: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t425;
    *(uint8_t*)0x7fff001fed5e = t426;
    *(uint8_t*)0x7fff001fed5d = t427;
    *(uint8_t*)0x7fff001fed5c = t428;
    *(uint8_t*)0x7fff001fed5b = t429;
    *(uint8_t*)0x7fff001fed5a = t430;
    *(uint8_t*)0x7fff001fed59 = t431;
    *(uint64_t*)0x7fff001fed58 = v4751;

    // 0x140ad48cd: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t432;
    *(uint8_t*)0x7fff001fee16 = t433;
    *(uint8_t*)0x7fff001fee15 = t434;
    *(uint8_t*)0x7fff001fee14 = t435;
    *(uint8_t*)0x7fff001fee13 = t436;
    *(uint8_t*)0x7fff001fee12 = t437;
    *(uint8_t*)0x7fff001fee11 = t438;
    *(uint64_t*)0x7fff001fee10 = v4770;

    // 0x140ad494c: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t439;
    *(uint8_t*)0x7fff001fecd6 = t440;
    *(uint8_t*)0x7fff001fecd5 = t441;
    *(uint8_t*)0x7fff001fecd4 = t442;
    *(uint8_t*)0x7fff001fecd3 = t443;
    *(uint8_t*)0x7fff001fecd2 = t444;
    *(uint8_t*)0x7fff001fecd1 = t445;
    *(uint64_t*)0x7fff001fecd0 = v4920;

    // 0x140ad498f: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t446;
    *(uint8_t*)0x7fff001fee26 = t447;
    *(uint8_t*)0x7fff001fee25 = t448;
    *(uint8_t*)0x7fff001fee24 = t449;
    *(uint8_t*)0x7fff001fee23 = t450;
    *(uint8_t*)0x7fff001fee22 = t451;
    *(uint8_t*)0x7fff001fee21 = t452;
    *(uint64_t*)0x7fff001fee20 = v4405;

    // 0x140ad49bb: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t453;
    *(uint8_t*)0x7fff001fecce = t454;
    *(uint8_t*)0x7fff001feccd = t455;
    *(uint8_t*)0x7fff001feccc = t456;
    *(uint8_t*)0x7fff001feccb = t457;
    *(uint8_t*)0x7fff001fecca = t458;
    *(uint8_t*)0x7fff001fecc9 = t459;
    *(uint64_t*)0x7fff001fecc8 = v5049;

    // 0x140ad49dc: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t460;
    *(uint8_t*)0x7fff001fecde = t461;
    *(uint8_t*)0x7fff001fecdd = t462;
    *(uint8_t*)0x7fff001fecdc = t463;
    *(uint8_t*)0x7fff001fecdb = t464;
    *(uint8_t*)0x7fff001fecda = t465;
    *(uint8_t*)0x7fff001fecd9 = t466;
    *(uint64_t*)0x7fff001fecd8 = v5089;

    // 0x140ad49e3: and r13d, r15d
    *(bytes<0>*)<sym> = t467;

    // 0x140ad49e6: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t468;
    *(uint8_t*)0x7fff001fed7e = t469;
    *(uint8_t*)0x7fff001fed7d = t470;
    *(uint8_t*)0x7fff001fed7c = t471;
    *(uint8_t*)0x7fff001fed7b = t472;
    *(uint8_t*)0x7fff001fed7a = t473;
    *(uint8_t*)0x7fff001fed79 = t474;
    *(uint64_t*)0x7fff001fed78 = v5110;

    // 0x140ad49f1: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t475;
    *(uint8_t*)0x7fff001fee06 = t476;
    *(uint8_t*)0x7fff001fee05 = t477;
    *(uint8_t*)0x7fff001fee04 = t478;
    *(uint8_t*)0x7fff001fee03 = t479;
    *(uint8_t*)0x7fff001fee02 = t480;
    *(uint8_t*)0x7fff001fee01 = t481;
    *(uint64_t*)0x7fff001fee00 = v5128;

    // 0x140ad4a1c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5176;

    // 0x140ad4a76: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5300;

    // 0x140ad4a85: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5322;

    // 0x140ad4b12: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5472;

    // 0x140ad4b27: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x63552562ffc89878;

    // 0x140ad4b2a: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140ad4b67: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x511e081275779168;

    // 0x140ad4b6a: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140ad4b7b: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5361;

    // 0x140ad4bae: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaff73820f2fdbbbd;

    // 0x140ad4bbd: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140ad4bea: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t482;
    *(uint8_t*)0x7fff001fedbe = t483;
    *(uint8_t*)0x7fff001fedbd = t484;
    *(uint8_t*)0x7fff001fedbc = t485;
    *(uint8_t*)0x7fff001fedbb = t486;
    *(uint8_t*)0x7fff001fedba = t487;
    *(uint8_t*)0x7fff001fedb9 = t488;
    *(uint64_t*)0x7fff001fedb8 = v5709;

    // 0x140ad4bf2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t489;
    *(uint8_t*)0x7fff001fedae = t490;
    *(uint8_t*)0x7fff001fedad = t491;
    *(uint8_t*)0x7fff001fedac = t492;
    *(uint8_t*)0x7fff001fedab = t493;
    *(uint8_t*)0x7fff001fedaa = t494;
    *(uint8_t*)0x7fff001feda9 = t495;
    *(uint64_t*)0x7fff001feda8 = v5722;

    // 0x140ad4bfd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t496;
    *(uint8_t*)0x7fff001fed4e = t497;
    *(uint8_t*)0x7fff001fed4d = t498;
    *(uint8_t*)0x7fff001fed4c = t499;
    *(uint8_t*)0x7fff001fed4b = t500;
    *(uint8_t*)0x7fff001fed4a = t501;
    *(uint8_t*)0x7fff001fed49 = t502;
    *(uint64_t*)0x7fff001fed48 = v5735;

    // 0x140ad4c0b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5748;

    // 0x140ad4c19: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5761;

    // 0x140ad4c27: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5774;

    // 0x140ad4c35: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t503;
    *(uint8_t*)0x7fff001fed1e = t504;
    *(uint8_t*)0x7fff001fed1d = t505;
    *(uint8_t*)0x7fff001fed1c = t506;
    *(uint8_t*)0x7fff001fed1b = t507;
    *(uint8_t*)0x7fff001fed1a = t508;
    *(uint8_t*)0x7fff001fed19 = t509;
    *(uint64_t*)0x7fff001fed18 = v5787;

    // 0x140ad4c43: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t510;
    *(uint8_t*)0x7fff001fed0e = t511;
    *(uint8_t*)0x7fff001fed0d = t512;
    *(uint8_t*)0x7fff001fed0c = t513;
    *(uint8_t*)0x7fff001fed0b = t514;
    *(uint8_t*)0x7fff001fed0a = t515;
    *(uint8_t*)0x7fff001fed09 = t516;
    *(uint64_t*)0x7fff001fed08 = v5800;

    // 0x140ad4c51: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t517;
    *(uint8_t*)0x7fff001fed06 = t518;
    *(uint8_t*)0x7fff001fed05 = t519;
    *(uint8_t*)0x7fff001fed04 = t520;
    *(uint8_t*)0x7fff001fed03 = t521;
    *(uint8_t*)0x7fff001fed02 = t522;
    *(uint8_t*)0x7fff001fed01 = t523;
    *(uint64_t*)0x7fff001fed00 = v5813;

    // 0x140ad4c5f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t524;
    *(uint8_t*)0x7fff001fecfe = t525;
    *(uint8_t*)0x7fff001fecfd = t526;
    *(uint8_t*)0x7fff001fecfc = t527;
    *(uint8_t*)0x7fff001fecfb = t528;
    *(uint8_t*)0x7fff001fecfa = t529;
    *(uint8_t*)0x7fff001fecf9 = t530;
    *(uint64_t*)0x7fff001fecf8 = v5826;

    // 0x140ad4c6d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t531;
    *(uint8_t*)0x7fff001fecf6 = t532;
    *(uint8_t*)0x7fff001fecf5 = t533;
    *(uint8_t*)0x7fff001fecf4 = t534;
    *(uint8_t*)0x7fff001fecf3 = t535;
    *(uint8_t*)0x7fff001fecf2 = t536;
    *(uint8_t*)0x7fff001fecf1 = t537;
    *(uint64_t*)0x7fff001fecf0 = v5839;

    // 0x140ad4c7b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t538;
    *(uint8_t*)0x7fff001fed9e = t539;
    *(uint8_t*)0x7fff001fed9d = t540;
    *(uint8_t*)0x7fff001fed9c = t541;
    *(uint8_t*)0x7fff001fed9b = t542;
    *(uint8_t*)0x7fff001fed9a = t543;
    *(uint8_t*)0x7fff001fed99 = t544;
    *(uint64_t*)0x7fff001fed98 = v5852;

    // 0x140ad4c89: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x13;
    *(uint8_t*)0x7fff001fed16 = 0x13;
    *(uint8_t*)0x7fff001fed15 = 0xa1;
    *(uint8_t*)0x7fff001fed14 = 0xcc;
    *(uint8_t*)0x7fff001fed13 = 0x58;
    *(uint8_t*)0x7fff001fed12 = 0x89;
    *(uint8_t*)0x7fff001fed11 = 0xed;
    *(uint64_t*)0x7fff001fed10 = v5865;

    // 0x140ad4c9e: movups xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint128_t*)0x7fff001fec60 = 0x0;

    // 0x140ad4cb0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xc3;
    *(uint8_t*)0x7fff001fecee = 0x27;
    *(uint8_t*)0x7fff001feced = 0xdf;
    *(uint8_t*)0x7fff001fecec = 0x7c;
    *(uint8_t*)0x7fff001feceb = 0xd1;
    *(uint8_t*)0x7fff001fecea = 0x51;
    *(uint8_t*)0x7fff001fece9 = 0x6e;
    *(uint64_t*)0x7fff001fece8 = v5914;

    // 0x140ad4d01: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6034;

    // 0x140ad4d0c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t545;
    *(uint8_t*)0x7fff001fee06 = t546;
    *(uint8_t*)0x7fff001fee05 = t547;
    *(uint8_t*)0x7fff001fee04 = t548;
    *(uint8_t*)0x7fff001fee03 = t549;
    *(uint8_t*)0x7fff001fee02 = t550;
    *(uint8_t*)0x7fff001fee01 = t551;
    *(uint64_t*)0x7fff001fee00 = v6056;

    // 0x140ad4d1a: mov ebx, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x140ad4d1d: and ebx, r10d
    *(bytes<0>*)<sym> = t553;

    // 0x140ad4d20: mov eax, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x140ad4d23: and eax, 0x190b5d39
    *(bytes<0>*)<sym> = t554;

    // 0x140ad4d28: add eax, eax
    *(bytes<0>*)<sym> = t555;

    // 0x140ad4d2a: lea r8d, [r9 + 0x590b5d39]
    *(bytes<0>*)<sym> = t556;

    // 0x140ad4d31: and r8d, r10d
    *(bytes<0>*)<sym> = t557;

    // 0x140ad4d34: neg eax
    *(bytes<0>*)<sym> = t558;

    // 0x140ad4d36: add eax, r9d
    *(bytes<0>*)<sym> = t559;

    // 0x140ad4d39: add eax, 0x590b5d39
    *(bytes<0>*)<sym> = t560;

    // 0x140ad4d3e: and eax, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x140ad4d48: mov edx, ecx
    *(bytes<0>*)<sym> = t562;

    // 0x140ad4d4a: and edx, r10d
    *(bytes<0>*)<sym> = t563;

    // 0x140ad4d57: and edi, 0x2aa7d561
    *(bytes<0>*)<sym> = t564;

    // 0x140ad4d5f: cmp eax, r8d
    *(bytes<0>*)<sym> = t565;

    // 0x140ad4d66: cmp r8d, ebx
    *(bytes<0>*)<sym> = t566;

    // 0x140ad4d69: adc ecx, 0x1553eab0
    *(bytes<0>*)<sym> = t567;

    // 0x140ad4d72: sub r8d, edi
    *(bytes<0>*)<sym> = t568;

    // 0x140ad4d75: sub r8d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x140ad4d82: and ebx, r10d
    *(bytes<0>*)<sym> = t570;

    // 0x140ad4d97: and ecx, r10d
    *(bytes<0>*)<sym> = t571;

    // 0x140ad4d9a: add edi, esi
    *(bytes<0>*)<sym> = t572;

    // 0x140ad4d9c: neg edi
    *(bytes<0>*)<sym> = t573;

    // 0x140ad4d9e: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t574;

    // 0x140ad4dab: cmp ebx, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x140ad4dc2: mov qword ptr [rdi + r10], r11
    *(uint8_t*)0x7fff001fec67 = 0x36;
    *(uint8_t*)0x7fff001fec66 = 0xdc;
    *(uint8_t*)0x7fff001fec65 = 0x84;
    *(uint8_t*)0x7fff001fec64 = 0xc6;
    *(uint8_t*)0x7fff001fec63 = 0x17;
    *(uint8_t*)0x7fff001fec62 = 0xce;
    *(uint8_t*)0x7fff001fec61 = 0xb6;
    *(uint64_t*)0x7fff001fec60 = v6354;

    // 0x140ad4dcc: cmp ecx, edx
    *(bytes<0>*)<sym> = t576;

    // 0x140ad4dd8: movzx ecx, r8b
    *(bytes<0>*)<sym> = t577;
    *(bytes<0>*)<sym> = t578;

    // 0x140ad4e0c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6450;

    // 0x140ad4e34: mov esi, r15d
    *(bytes<0>*)<sym> = t579;

    // 0x140ad4e37: and esi, 0xf71639c
    *(bytes<0>*)<sym> = t580;

    // 0x140ad4e5f: movzx ecx, bl
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x140ad4e62: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t583;
    *(uint8_t*)0x7fff001fedf6 = t584;
    *(uint8_t*)0x7fff001fedf5 = t585;
    *(uint8_t*)0x7fff001fedf4 = t586;
    *(uint8_t*)0x7fff001fedf3 = t587;
    *(uint8_t*)0x7fff001fedf2 = t588;
    *(uint8_t*)0x7fff001fedf1 = t589;
    *(uint64_t*)0x7fff001fedf0 = v6576;

    // 0x140ad4e69: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t590;
    *(uint8_t*)0x7fff001fede6 = t591;
    *(uint8_t*)0x7fff001fede5 = t592;
    *(uint8_t*)0x7fff001fede4 = t593;
    *(uint8_t*)0x7fff001fede3 = t587;
    *(uint8_t*)0x7fff001fede2 = t588;
    *(uint8_t*)0x7fff001fede1 = t589;
    *(uint64_t*)0x7fff001fede0 = v6589;

    // 0x140ad4e89: and ebx, 0x7aadfec4
    *(bytes<0>*)<sym> = t594;

    // 0x140ad4e92: cmp rsi, r12
    *(bytes<0>*)<sym> = t595;

    // 0x140ad4e99: or r14d, ebx
    *(bytes<0>*)<sym> = t596;

    // 0x140ad4e9c: cmp r12, rdx
    *(bytes<0>*)<sym> = t597;

    // 0x140ad4e9f: adc ecx, 0
    *(bytes<0>*)<sym> = t598;

    // 0x140ad4ea2: sub ecx, r14d
    *(bytes<0>*)<sym> = t599;

    // 0x140ad4ea5: add ecx, 0x7d56ff62
    *(bytes<0>*)<sym> = t600;

    // 0x140ad4ed7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t601;
    *(uint8_t*)0x7fff001fedbe = t602;
    *(uint8_t*)0x7fff001fedbd = t603;
    *(uint8_t*)0x7fff001fedbc = t604;
    *(uint8_t*)0x7fff001fedbb = t605;
    *(uint8_t*)0x7fff001fedba = t606;
    *(uint8_t*)0x7fff001fedb9 = t607;
    *(uint64_t*)0x7fff001fedb8 = v6783;

    // 0x140ad4f75: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad4f91: mov qword ptr [r13 + r11], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v6991;

    // 0x140ad4f96: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x72efe44c;

    // 0x140ad4fc7: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad4fd2: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad4ff6: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x62c2896b;

    // 0x140ad500b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x36;
    *(uint8_t*)0x7fff001fedce = 0xdc;
    *(uint8_t*)0x7fff001fedcd = 0x84;
    *(uint8_t*)0x7fff001fedcc = 0xc6;
    *(uint8_t*)0x7fff001fedcb = 0x17;
    *(uint8_t*)0x7fff001fedca = 0xce;
    *(uint8_t*)0x7fff001fedc9 = 0xb6;
    *(uint64_t*)0x7fff001fedc8 = v7161;

    // 0x140ad5021: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x36;
    *(uint8_t*)0x7fff001fedd6 = 0xdc;
    *(uint8_t*)0x7fff001fedd5 = 0x84;
    *(uint8_t*)0x7fff001fedd4 = 0xc6;
    *(uint8_t*)0x7fff001fedd3 = 0x17;
    *(uint8_t*)0x7fff001fedd2 = 0xce;
    *(uint8_t*)0x7fff001fedd1 = 0xb6;
    *(uint64_t*)0x7fff001fedd0 = v7178;

    // 0x140ad503a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x36;
    *(uint8_t*)0x7fff001fedc6 = 0xdc;
    *(uint8_t*)0x7fff001fedc5 = 0x84;
    *(uint8_t*)0x7fff001fedc4 = 0xc6;
    *(uint8_t*)0x7fff001fedc3 = 0x17;
    *(uint8_t*)0x7fff001fedc2 = 0xce;
    *(uint8_t*)0x7fff001fedc1 = 0xb6;
    *(uint64_t*)0x7fff001fedc0 = v7195;

    // 0x140ad507d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x36;
    *(uint8_t*)0x7fff001fedde = 0xdc;
    *(uint8_t*)0x7fff001feddd = 0x84;
    *(uint8_t*)0x7fff001feddc = 0xc6;
    *(uint8_t*)0x7fff001feddb = 0x17;
    *(uint8_t*)0x7fff001fedda = 0xce;
    *(uint8_t*)0x7fff001fedd9 = 0xb6;
    *(uint64_t*)0x7fff001fedd8 = v7224;

    // 0x140ad50d0: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7304;

    // 0x140ad50f0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t608;
    *(uint8_t*)0x7fff001fedae = t609;
    *(uint8_t*)0x7fff001fedad = t610;
    *(uint8_t*)0x7fff001fedac = t611;
    *(uint8_t*)0x7fff001fedab = t612;
    *(uint8_t*)0x7fff001fedaa = t613;
    *(uint8_t*)0x7fff001feda9 = t614;
    *(uint64_t*)0x7fff001feda8 = v7356;

    // 0x140ad511f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t615;
    *(uint8_t*)0x7fff001feda6 = t616;
    *(uint8_t*)0x7fff001feda5 = t617;
    *(uint8_t*)0x7fff001feda4 = t618;
    *(uint8_t*)0x7fff001feda3 = t619;
    *(uint8_t*)0x7fff001feda2 = t620;
    *(uint8_t*)0x7fff001feda1 = t621;
    *(uint64_t*)0x7fff001feda0 = v7414;

    // 0x140ad5148: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t622;
    *(uint8_t*)0x7fff001fee26 = t623;
    *(uint8_t*)0x7fff001fee25 = t624;
    *(uint8_t*)0x7fff001fee24 = t625;
    *(uint8_t*)0x7fff001fee23 = t626;
    *(uint8_t*)0x7fff001fee22 = t627;
    *(uint8_t*)0x7fff001fee21 = t628;
    *(uint64_t*)0x7fff001fee20 = v7471;

    // 0x140ad51ae: or eax, edx
    *(bytes<0>*)<sym> = t629;

    // 0x140ad51c0: mov esi, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x140ad5236: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x36;
    *(uint8_t*)0x7fff001fee0e = 0xdc;
    *(uint8_t*)0x7fff001fee0d = 0x84;
    *(uint8_t*)0x7fff001fee0c = 0xc6;
    *(uint8_t*)0x7fff001fee0b = 0x17;
    *(uint8_t*)0x7fff001fee0a = 0xce;
    *(uint8_t*)0x7fff001fee09 = 0xb6;
    *(uint64_t*)0x7fff001fee08 = v7747;

    // 0x140ad5245: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t631;
    *(uint8_t*)0x7fff001fee46 = t632;
    *(uint8_t*)0x7fff001fee45 = t633;
    *(uint8_t*)0x7fff001fee44 = t634;
    *(uint8_t*)0x7fff001fee43 = t635;
    *(uint8_t*)0x7fff001fee42 = t636;
    *(uint8_t*)0x7fff001fee41 = t637;
    *(uint64_t*)0x7fff001fee40 = v7762;

    // 0x140ad524c: mov qword ptr [r8 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t638;
    *(uint8_t*)0x7fff001fee4e = t639;
    *(uint8_t*)0x7fff001fee4d = t640;
    *(uint8_t*)0x7fff001fee4c = t641;
    *(uint8_t*)0x7fff001fee4b = t642;
    *(uint8_t*)0x7fff001fee4a = t643;
    *(uint8_t*)0x7fff001fee49 = t644;
    *(uint64_t*)0x7fff001fee48 = v7775;

    // 0x140ad5257: mov qword ptr [r8 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t645;
    *(uint8_t*)0x7fff001fee76 = t646;
    *(uint8_t*)0x7fff001fee75 = t647;
    *(uint8_t*)0x7fff001fee74 = t648;
    *(uint8_t*)0x7fff001fee73 = t649;
    *(uint8_t*)0x7fff001fee72 = t650;
    *(uint8_t*)0x7fff001fee71 = t651;
    *(uint64_t*)0x7fff001fee70 = v7788;

    // 0x140ad5262: mov qword ptr [r8 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t652;
    *(uint8_t*)0x7fff001fee8e = t653;
    *(uint8_t*)0x7fff001fee8d = t654;
    *(uint8_t*)0x7fff001fee8c = t655;
    *(uint8_t*)0x7fff001fee8b = t656;
    *(uint8_t*)0x7fff001fee8a = t657;
    *(uint8_t*)0x7fff001fee89 = t658;
    *(uint64_t*)0x7fff001fee88 = v7801;

    // 0x140ad5266: mov qword ptr [r8 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t659;
    *(uint8_t*)0x7fff001fee96 = t660;
    *(uint8_t*)0x7fff001fee95 = t661;
    *(uint8_t*)0x7fff001fee94 = t662;
    *(uint8_t*)0x7fff001fee93 = t663;
    *(uint8_t*)0x7fff001fee92 = t664;
    *(uint8_t*)0x7fff001fee91 = t665;
    *(uint64_t*)0x7fff001fee90 = v7449;

    // 0x140ad526e: mov qword ptr [r8 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t666;
    *(uint8_t*)0x7fff001feece = t667;
    *(uint8_t*)0x7fff001feecd = t668;
    *(uint8_t*)0x7fff001feecc = t669;
    *(uint8_t*)0x7fff001feecb = t670;
    *(uint8_t*)0x7fff001feeca = t671;
    *(uint8_t*)0x7fff001feec9 = t672;
    *(uint64_t*)0x7fff001feec8 = v7825;

    // 0x140ad5275: mov qword ptr [r8 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t673;
    *(uint8_t*)0x7fff001fef26 = t674;
    *(uint8_t*)0x7fff001fef25 = t675;
    *(uint8_t*)0x7fff001fef24 = t676;
    *(uint8_t*)0x7fff001fef23 = t677;
    *(uint8_t*)0x7fff001fef22 = t678;
    *(uint8_t*)0x7fff001fef21 = t679;
    *(uint64_t*)0x7fff001fef20 = v7638;

    // 0x140ad527c: mov qword ptr [r8 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t680;
    *(uint8_t*)0x7fff001fef1e = t681;
    *(uint8_t*)0x7fff001fef1d = t682;
    *(uint8_t*)0x7fff001fef1c = t683;
    *(uint8_t*)0x7fff001fef1b = t684;
    *(uint8_t*)0x7fff001fef1a = t685;
    *(uint8_t*)0x7fff001fef19 = t686;
    *(uint64_t*)0x7fff001fef18 = v7630;

    // 0x140ad5283: mov qword ptr [r8 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t687;
    *(uint8_t*)0x7fff001fef36 = t688;
    *(uint8_t*)0x7fff001fef35 = t689;
    *(uint8_t*)0x7fff001fef34 = t690;
    *(uint8_t*)0x7fff001fef33 = t691;
    *(uint8_t*)0x7fff001fef32 = t692;
    *(uint8_t*)0x7fff001fef31 = t693;
    *(uint64_t*)0x7fff001fef30 = v7663;

    // 0x140ad528a: mov qword ptr [r8 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t694;
    *(uint8_t*)0x7fff001fef3e = t695;
    *(uint8_t*)0x7fff001fef3d = t696;
    *(uint8_t*)0x7fff001fef3c = t697;
    *(uint8_t*)0x7fff001fef3b = t698;
    *(uint8_t*)0x7fff001fef3a = t699;
    *(uint8_t*)0x7fff001fef39 = t700;
    *(uint64_t*)0x7fff001fef38 = v7687;

    // 0x140ad529d: movzx eax, al
    *(bytes<0>*)<sym> = t701;
    *(bytes<0>*)<sym> = t702;

    // 0x140ad52aa: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t703;
    *(uint8_t*)0x7fff001fef46 = t704;
    *(uint8_t*)0x7fff001fef45 = t705;
    *(uint8_t*)0x7fff001fef44 = t706;
    *(uint8_t*)0x7fff001fef43 = t707;
    *(uint8_t*)0x7fff001fef42 = t708;
    *(uint8_t*)0x7fff001fef41 = t709;
    *(uint64_t*)0x7fff001fef40 = v7915;

    // 0x140ad52c6: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t710;
    *(uint8_t*)0x7fff001fef66 = t711;
    *(uint8_t*)0x7fff001fef65 = t712;
    *(uint8_t*)0x7fff001fef64 = t713;
    *(uint8_t*)0x7fff001fef63 = t714;
    *(uint8_t*)0x7fff001fef62 = t715;
    *(uint8_t*)0x7fff001fef61 = t716;
    *(uint64_t*)0x7fff001fef60 = v7950;

    // 0x140ad52e2: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t717;
    *(uint8_t*)0x7fff001fef96 = t718;
    *(uint8_t*)0x7fff001fef95 = t719;
    *(uint8_t*)0x7fff001fef94 = t720;
    *(uint8_t*)0x7fff001fef93 = t721;
    *(uint8_t*)0x7fff001fef92 = t722;
    *(uint8_t*)0x7fff001fef91 = t723;
    *(uint64_t*)0x7fff001fef90 = v7985;

    // 0x140ad533d: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t724;
    *(uint8_t*)0x7fff001fed9e = t725;
    *(uint8_t*)0x7fff001fed9d = t726;
    *(uint8_t*)0x7fff001fed9c = t727;
    *(uint8_t*)0x7fff001fed9b = t728;
    *(uint8_t*)0x7fff001fed9a = t729;
    *(uint8_t*)0x7fff001fed99 = t730;
    *(uint64_t*)0x7fff001fed98 = v8077;

    // 0x140ad5362: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xf0;
    *(uint64_t*)0x7fff001fee20 = v8130;

    // 0x140ad543b: mov qword ptr [r13 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t731;
    *(uint8_t*)0x7fff001fef9e = t732;
    *(uint8_t*)0x7fff001fef9d = t733;
    *(uint8_t*)0x7fff001fef9c = t734;
    *(uint8_t*)0x7fff001fef9b = t735;
    *(uint8_t*)0x7fff001fef9a = t736;
    *(uint8_t*)0x7fff001fef99 = t737;
    *(uint64_t*)0x7fff001fef98 = v8353;

    // 0x140ad5448: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t738;
    *(uint8_t*)0x7fff001fefb6 = t739;
    *(uint8_t*)0x7fff001fefb5 = t740;
    *(uint8_t*)0x7fff001fefb4 = t741;
    *(uint8_t*)0x7fff001fefb3 = t742;
    *(uint8_t*)0x7fff001fefb2 = t743;
    *(uint8_t*)0x7fff001fefb1 = t744;
    *(uint64_t*)0x7fff001fefb0 = v8380;

    // 0x140ad5459: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t745;
    *(uint8_t*)0x7fff001fefde = t746;
    *(uint8_t*)0x7fff001fefdd = t747;
    *(uint8_t*)0x7fff001fefdc = t748;
    *(uint8_t*)0x7fff001fefdb = t749;
    *(uint8_t*)0x7fff001fefda = t750;
    *(uint8_t*)0x7fff001fefd9 = t751;
    *(uint64_t*)0x7fff001fefd8 = v8409;

    // 0x140ad547b: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8439;

    // 0x140ad549d: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t752;
    *(uint8_t*)0x7fff001fefee = t753;
    *(uint8_t*)0x7fff001fefed = t754;
    *(uint8_t*)0x7fff001fefec = t755;
    *(uint8_t*)0x7fff001fefeb = t756;
    *(uint8_t*)0x7fff001fefea = t757;
    *(uint8_t*)0x7fff001fefe9 = t758;
    *(uint64_t*)0x7fff001fefe8 = v8470;

    // 0x14041b940: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x14041b945;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t759;

    // 0x14041b94d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x14041b951;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t760;
    *(uint8_t*)0x7fff001feff6 = t761;
    *(uint8_t*)0x7fff001feff5 = t762;
    *(uint8_t*)0x7fff001feff4 = t763;
    *(uint8_t*)0x7fff001feff3 = t764;
    *(uint8_t*)0x7fff001feff2 = t765;
    *(uint8_t*)0x7fff001feff1 = t766;
    *(uint64_t*)0x7fff001feff0 = v8587;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t767;
    *(uint8_t*)0x7fff001fefee = t768;
    *(uint8_t*)0x7fff001fefed = t769;
    *(uint8_t*)0x7fff001fefec = t770;
    *(uint8_t*)0x7fff001fefeb = t771;
    *(uint8_t*)0x7fff001fefea = t772;
    *(uint8_t*)0x7fff001fefe9 = t773;
    *(uint64_t*)0x7fff001fefe8 = v8595;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t774;
    *(uint8_t*)0x7fff001fefe6 = t775;
    *(uint8_t*)0x7fff001fefe5 = t776;
    *(uint8_t*)0x7fff001fefe4 = t777;
    *(uint8_t*)0x7fff001fefe3 = t778;
    *(uint8_t*)0x7fff001fefe2 = t779;
    *(uint8_t*)0x7fff001fefe1 = t780;
    *(uint64_t*)0x7fff001fefe0 = v8628;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t781;
    *(uint8_t*)0x7fff001fefde = t782;
    *(uint8_t*)0x7fff001fefdd = t783;
    *(uint8_t*)0x7fff001fefdc = t784;
    *(uint8_t*)0x7fff001fefdb = t785;
    *(uint8_t*)0x7fff001fefda = t786;
    *(uint8_t*)0x7fff001fefd9 = t787;
    *(uint64_t*)0x7fff001fefd8 = v8626;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff03f = t788;
    *(uint8_t*)0x7fff001ff03e = t789;
    *(uint8_t*)0x7fff001ff03d = t790;
    *(uint8_t*)0x7fff001ff03c = t791;
    *(uint8_t*)0x7fff001ff03b = t792;
    *(uint8_t*)0x7fff001ff03a = t793;
    *(uint8_t*)0x7fff001ff039 = t794;
    *(uint64_t*)0x7fff001ff038 = v8581;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0xbb2475e65aa1e3f2: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t795;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t795;

    // 0xbb2475e65aa1e3f4: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t796;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t796;

    // 0xbb2475e65aa1e3f6: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t797;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t797;

    // 0xbb2475e65aa1e3f8: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t798;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t798;

    // 0xbb2475e65aa1e3fa: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t799;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t799;

    // 0xbb2475e65aa1e3fc: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t800;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t800;

    // 0xbb2475e65aa1e3fe: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t801;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t801;

    // 0xbb2475e65aa1e400: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t802;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t802;

    // 0xbb2475e65aa1e402: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t803;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t803;

    // 0xbb2475e65aa1e404: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t804;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t804;

    // 0xbb2475e65aa1e406: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t805;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t805;

    // 0xbb2475e65aa1e408: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t806;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t806;

    // 0xbb2475e65aa1e40a: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t807;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t807;

    // 0xbb2475e65aa1e40c: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t808;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t808;

    // 0xbb2475e65aa1e40e: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t809;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t809;

    // 0xbb2475e65aa1e410: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t810;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t810;

    // 0xbb2475e65aa1e412: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t811;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t811;

    // 0xbb2475e65aa1e414: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t812;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t812;

    // 0xbb2475e65aa1e416: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t813;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t813;

    // 0xbb2475e65aa1e418: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t814;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t814;

    // 0xbb2475e65aa1e41a: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t815;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t815;

    // 0xbb2475e65aa1e41c: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t816;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t816;

    // 0xbb2475e65aa1e41e: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t817;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t817;

    // 0xbb2475e65aa1e420: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t818;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t818;

    // 0xbb2475e65aa1e422: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t819;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t819;

    // 0xbb2475e65aa1e424: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t820;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t820;

    // 0xbb2475e65aa1e426: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t821;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t821;

    // 0xbb2475e65aa1e428: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t822;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t822;

    // 0xbb2475e65aa1e42a: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t823;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t823;

    // 0xbb2475e65aa1e42c: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t824;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t824;

    // 0xbb2475e65aa1e42e: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t825;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t825;

    // 0xbb2475e65aa1e430: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t826;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t826;

    // 0xbb2475e65aa1e432: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t827;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t827;

    // 0xbb2475e65aa1e434: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t828;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t828;

    // 0xbb2475e65aa1e436: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t829;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t829;

    // 0xbb2475e65aa1e438: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t830;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t830;

    // 0xbb2475e65aa1e43a: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t831;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t831;

    // 0xbb2475e65aa1e43c: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t832;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t832;

    // 0xbb2475e65aa1e43e: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t833;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t833;

    // 0xbb2475e65aa1e440: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t834;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t834;

    // 0xbb2475e65aa1e442: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t835;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t835;

    // 0xbb2475e65aa1e444: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t836;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t836;

    // 0xbb2475e65aa1e446: add byte ptr [rax], al
    *(uint8_t*)0xbb2475e65aa1e3f2 = t837;
    *(uint8_t*)0xbb2475e65aa1e3f2 = t837;
```
