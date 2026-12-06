# Devirtualized pseudocode — chain driver_140451b2e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140451b2e` |
| seed | `0x3f2a6c921f36f958` |
| insns_emulated | `3804` |
| expected_insns | `1102` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xede0d4d4bbf51e7e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6725 |
| stmts after lifting | 2621 |
| constant-only writes before fold | 1235 |
| constant-only writes after fold  | 1235 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 613 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.59 |

## Final register state (meta.final_regs)

```
   rax = 0xd45a0a898d826bcc
   rcx = 0x5cf3eac31fa40b7f
   rdx = 0xede0d4d4bbf50a14
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xede0d4d4bbf51e80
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
  t149 = (v5274 - v5189)
  t150 = (v5290 + v5282)
  t151 = zext<?>(v5300)
  t152 = (v5292 * v5301)
  t153 = (v5189 + v5319)
  t154 = (v5323 + v5156)
  t155 = (v5344 - v5336)
  t156 = (v5915 - v5174)
  t157 = (v5933 - v5189)
  t158 = (v5941 - v5319)
  t159 = (v5949 - v5486)
  t160 = (v5965 + v5957)
  t161 = (v4640 + v4751)
  t162 = (v5975 + v5128)
  t163 = (v5983 + v5323)
  t164 = (v5991 + v5486)
  t165 = (v6007 + v5999)
  t166 = concat(extract<63:8>(v5999), 0x0)
  t167 = zext<?>(v6080)
  t168 = zext<?>(v6083)
  t169 = zext<?>(v6091)
  t170 = zext<?>(v6094)
  t171 = zext<?>(v6102)
  t172 = zext<?>(v6111)
  t173 = zext<?>(v6114)
  t174 = zext<?>(v6122)
  t175 = zext<?>(v6131)
  t176 = zext<?>(v6140)
  t177 = zext<?>(v6149)
  t178 = (v6157 >> 0x1f)
  t179 = zext<?>(v6166)
  t180 = zext<?>(v6169)
  t181 = (v6177 >> 0x1e)
  t182 = zext<?>(v6188)
  t183 = concat(0x0, (((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0))
  t184 = zext<?>(v6221)
  t185 = zext<?>(v6232)
  t186 = zext<?>(v6241)
  t187 = (v6242 << 0x1f)
  t188 = (v6150 | v6252)
  t189 = zext<?>(v6266)
  t190 = (v6274 >> 0x3e)
  t191 = (v6283 >> 0x3d)
  t192 = concat(extract<63:8>(v6285), (extract<7:0>(v6285) & 0x2))
  t193 = zext<?>(v6299)
  t194 = zext<?>(v6307)
  t195 = zext<?>(v6316)
  t196 = concat(extract<63:8>(v6317), ((v6330 == 1) ? 0x1 : 0x0))
  t197 = concat(0x0, ((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0)))
  t198 = concat(extract<63:8>(v6267), (((~(v6343) & ~(v6347)) == 1) ? 0x1 : 0x0))
  t199 = concat(extract<63:8>(v6267), ((((~(v6343) & ~(v6347)) == 1) ? 0x1 : 0x0) | ((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0))))
  t200 = concat(extract<63:8>(v6267), (((((~(v6343) & ~(v6347)) == 1) ? 0x1 : 0x0) | ((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6285) & 0x2)))
  t201 = concat(extract<63:8>(v6276), (extract<7:0>(v6276) + zext<?>(v6384)))
  t202 = concat(extract<63:8>(v6276), ((extract<7:0>(v6276) + zext<?>(v6384)) - (((((~(v6343) & ~(v6347)) == 1) ? 0x1 : 0x0) | ((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6285) & 0x2))))
  t203 = concat(extract<63:8>(v6276), (((extract<7:0>(v6276) + zext<?>(v6384)) - (((((~(v6343) & ~(v6347)) == 1) ? 0x1 : 0x0) | ((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6285) & 0x2))) + 0x1))
  t204 = zext<?>(v6414)
  t205 = (v6415 << 0x3e)
  t206 = (v6259 & v6424)
  t207 = (v6426 | v6417)
  t208 = (v6440 | v4465)
  t209 = (v6449 | v5176)
  t210 = concat(extract<63:8>(v6451), 0x2)
  t211 = concat(extract<63:8>(v6276), 0x0)
  t212 = (v6442 | v4383)
  t213 = concat(extract<63:8>(v6267), ((v6487 == 0) ? 0x1 : 0x0))
  t214 = (v6493 & v6491)
  t215 = zext<?>(v6502)
  t216 = zext<?>(v6505)
  t217 = (v6506 + v6506)
  t218 = (0xf71639c + v6179)
  t219 = (v6521 & v6491)
  t220 = -(v6513)
  t221 = (v6530 + v6179)
  t222 = (v6538 + 0xf71639c)
  t223 = (v6546 & v6491)
  t224 = concat(extract<63:8>(v6267), (((v6487 == 0) ? 0x1 : 0x0) & 0x2))
  t225 = zext<?>(v6576)
  t226 = (v6577 | v6458)
  t227 = (v6608 - v6433)
  t228 = (v6618 * v6590)
  t229 = (v6624 >> 0x21)
  t230 = (v6633 >> 0x20)
  t231 = zext<?>(v6642)
  t232 = concat(0x0, (((~(v6659) & ~(v6663)) == 1) ? 0x1 : 0x0))
  t233 = zext<?>(v6667)
  t234 = zext<?>(v6683)
  t235 = zext<?>(v6692)
  t236 = zext<?>(v6701)
  t237 = (v6702 << 0x21)
  t238 = (v6710 | v6554)
  t239 = (v6717 - v6433)
  t240 = (v6433 + v6620)
  t241 = (v6724 - v6620)
  t242 = (v6748 - v6620)
  t243 = (v6732 + v6760)
  t244 = (v6750 - v6760)
  t245 = (v7296 | v7303)
  t246 = (v7329 | v6577)
  t247 = (v7343 - v7287)
  t248 = (v7345 * v7336)
  t249 = (v7353 + v7287)
  t250 = (v7386 | v7388)
  t251 = (v7390 | v7314)
  t252 = (v7378 * v7404)
  t253 = (v7411 + v7219)
  t254 = (v7436 - v7242)
  t255 = (v7438 * v7404)
  t256 = (v7446 + v7242)
  t257 = (v7458 - v7213)
  t258 = (v7460 * v7404)
  t259 = (v7468 + v7213)
  t260 = zext<?>(v7592)
  t261 = zext<?>(v7607)
  t262 = (v7509 * v7608)
  t263 = (v7608 * v7497)
  t264 = extract<127:64>((zext<?>(v7608) * 0x591ee8cad7668a68))
  t265 = (v7620 + v7615)
  t266 = (v7619 + v7493)
  t267 = (v7624 + zext<?>(v7634))
  t268 = zext<?>(v7648)
  t269 = -(v7649)
  t270 = (v7653 * v7404)
  t271 = (v7661 + v7649)
  t272 = (v7673 - v7675)
  t273 = (v7677 * v7404)
  t274 = (v7685 + v7675)
  t275 = (v7697 | v4920)
  t276 = (v7706 - v7708)
  t277 = concat(extract<63:8>(v7303), 0x2)
  t278 = (v7699 | v5049)
  t279 = concat(extract<63:8>(v7632), ((v7743 == 0) ? 0x1 : 0x0))
  t280 = concat(extract<63:8>(v7632), (((v7743 == 0) ? 0x1 : 0x0) & 0x2))
  t281 = zext<?>(v7903)
  t282 = (v7904 | v7720)
  t283 = (v7906 * v7710)
  t284 = (v7913 + v7708)
  t285 = (v7936 - v7938)
  t286 = (v7940 * v7404)
  t287 = (v7948 + v7938)
  t288 = (v7971 - v7973)
  t289 = (v7975 * v7404)
  t290 = (v7983 + v7973)
  t291 = (v8033 - v8015)
  t292 = (v8043 - v8015)
  t293 = (v8035 + v8055)
  t294 = (v8065 * v8057)
  t295 = (v8047 - v8067)
  t296 = (v8057 - v8067)
  t297 = (v8067 + v8025)
  t298 = (v8045 - v8108)
  t299 = (v8124 - v8120)
  t300 = (v8071 + v8055)
  t301 = (v8167 + v4720)
  t302 = (v8169 + v8179)
  t303 = (v8187 * v8203)
  t304 = (v8195 - v8205)
  t305 = (v8217 + v8209)
  t306 = (v8241 * v8203)
  t307 = (v8235 - v8243)
  t308 = (v8255 + v8247)
  t309 = (v8257 * v6451)
  t310 = (v8247 - v8265)
  t311 = (v8283 + v8275)
  t312 = (v8275 - v8293)
  t313 = (v8297 + v8239)
  t314 = (v8313 - v8271)
  t315 = (v8337 | v7305)
  t316 = (v8344 * v8151)
  t317 = (v8351 + v8132)
  t318 = (v8098 + v8271)
  t319 = (v8401 + v8205)
  t320 = (v8464 + v4751)
  t321 = (v8491 + v8243)
  t322 = (v8499 + v8265)
  t323 = (v8507 + v8293)
  t324 = (v8531 + v8523)
  t325 = (v8533 + v6057)
  t326 = zext<?>(v8605)
  t327 = (v8692 * v8690)
  t328 = (v8698 >> 0x20)
  t329 = (v8707 >> 0x3c)
  t330 = (v8700 >> (zext<64>(extract<7:0>(v8709)) & 0x3f))
  t331 = (v8716 ^ v8694)
  t332 = (v8723 * v8690)
  t333 = (v8730 ^ v8688)
  t334 = concat(extract<63:8>(v8628), 0x0)
  t335 = (v8745 * v8734)
  t336 = (v8751 ^ v8688)
  t337 = (v8753 ^ v8747)
  t338 = (v8767 * v8734)
  t339 = (v8773 - v8769)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2050)
  t348 = extract<55:48>(v2050)
  t349 = extract<47:40>(v2050)
  t350 = extract<39:32>(v2050)
  t351 = extract<31:24>(v2050)
  t352 = extract<23:16>(v2050)
  t353 = extract<15:8>(v2050)
  t354 = extract<63:56>(v2054)
  t355 = extract<55:48>(v2054)
  t356 = extract<47:40>(v2054)
  t357 = extract<39:32>(v2054)
  t358 = extract<31:24>(v2054)
  t359 = extract<23:16>(v2054)
  t360 = extract<15:8>(v2054)
  t361 = extract<63:56>(v2058)
  t362 = extract<55:48>(v2058)
  t363 = extract<47:40>(v2058)
  t364 = extract<39:32>(v2058)
  t365 = extract<31:24>(v2058)
  t366 = extract<23:16>(v2058)
  t367 = extract<15:8>(v2058)
  t368 = extract<63:56>(v2056)
  t369 = extract<55:48>(v2056)
  t370 = extract<47:40>(v2056)
  t371 = extract<39:32>(v2056)
  t372 = extract<31:24>(v2056)
  t373 = extract<23:16>(v2056)
  t374 = extract<15:8>(v2056)
  t375 = extract<63:56>(v2051)
  t376 = extract<55:48>(v2051)
  t377 = extract<47:40>(v2051)
  t378 = extract<39:32>(v2051)
  t379 = extract<31:24>(v2051)
  t380 = extract<23:16>(v2051)
  t381 = extract<15:8>(v2051)
  t382 = extract<63:56>(v2053)
  t383 = extract<55:48>(v2053)
  t384 = extract<47:40>(v2053)
  t385 = extract<39:32>(v2053)
  t386 = extract<31:24>(v2053)
  t387 = extract<23:16>(v2053)
  t388 = extract<15:8>(v2053)
  t389 = extract<63:56>(v2055)
  t390 = extract<55:48>(v2055)
  t391 = extract<47:40>(v2055)
  t392 = extract<39:32>(v2055)
  t393 = extract<31:24>(v2055)
  t394 = extract<23:16>(v2055)
  t395 = extract<15:8>(v2055)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v2403)
  t404 = extract<55:48>(v2403)
  t405 = extract<47:40>(v2403)
  t406 = extract<39:32>(v2403)
  t407 = extract<31:24>(v2403)
  t408 = extract<23:16>(v2403)
  t409 = extract<15:8>(v2403)
  t410 = extract<63:56>(v2059)
  t411 = extract<55:48>(v2059)
  t412 = extract<47:40>(v2059)
  t413 = extract<39:32>(v2059)
  t414 = extract<31:24>(v2059)
  t415 = extract<23:16>(v2059)
  t416 = extract<15:8>(v2059)
  t417 = extract<63:56>(v2049)
  t418 = extract<55:48>(v2049)
  t419 = extract<47:40>(v2049)
  t420 = extract<39:32>(v2049)
  t421 = extract<31:24>(v2049)
  t422 = extract<23:16>(v2049)
  t423 = extract<15:8>(v2049)
  t424 = (v4234 - v4241)
  t425 = (extract<31:0>(v4258) & extract<31:0>(v4181))
  t426 = extract<63:56>(v4383)
  t427 = extract<55:48>(v4383)
  t428 = extract<47:40>(v4383)
  t429 = extract<39:32>(v4383)
  t430 = extract<31:24>(v4383)
  t431 = extract<23:16>(v4383)
  t432 = extract<15:8>(v4383)
  t433 = extract<63:56>(v4465)
  t434 = extract<55:48>(v4465)
  t435 = extract<47:40>(v4465)
  t436 = extract<39:32>(v4465)
  t437 = extract<31:24>(v4465)
  t438 = extract<23:16>(v4465)
  t439 = extract<15:8>(v4465)
  t440 = extract<63:56>(v4545)
  t441 = extract<55:48>(v4545)
  t442 = extract<47:40>(v4545)
  t443 = extract<39:32>(v4545)
  t444 = extract<31:24>(v4545)
  t445 = extract<23:16>(v4545)
  t446 = extract<15:8>(v4545)
  t447 = extract<63:56>(v4720)
  t448 = extract<55:48>(v4720)
  t449 = extract<47:40>(v4720)
  t450 = extract<39:32>(v4720)
  t451 = extract<31:24>(v4720)
  t452 = extract<23:16>(v4720)
  t453 = extract<15:8>(v4720)
  t454 = extract<63:56>(v4751)
  t455 = extract<55:48>(v4751)
  t456 = extract<47:40>(v4751)
  t457 = extract<39:32>(v4751)
  t458 = extract<31:24>(v4751)
  t459 = extract<23:16>(v4751)
  t460 = extract<15:8>(v4751)
  t461 = extract<63:56>(v4770)
  t462 = extract<55:48>(v4770)
  t463 = extract<47:40>(v4770)
  t464 = extract<39:32>(v4770)
  t465 = extract<31:24>(v4770)
  t466 = extract<23:16>(v4770)
  t467 = extract<15:8>(v4770)
  t468 = extract<63:56>(v4920)
  t469 = extract<55:48>(v4920)
  t470 = extract<47:40>(v4920)
  t471 = extract<39:32>(v4920)
  t472 = extract<31:24>(v4920)
  t473 = extract<23:16>(v4920)
  t474 = extract<15:8>(v4920)
  t475 = extract<63:56>(v4405)
  t476 = extract<55:48>(v4405)
  t477 = extract<47:40>(v4405)
  t478 = extract<39:32>(v4405)
  t479 = extract<31:24>(v4405)
  t480 = extract<23:16>(v4405)
  t481 = extract<15:8>(v4405)
  t482 = extract<63:56>(v5049)
  t483 = extract<55:48>(v5049)
  t484 = extract<47:40>(v5049)
  t485 = extract<39:32>(v5049)
  t486 = extract<31:24>(v5049)
  t487 = extract<23:16>(v5049)
  t488 = extract<15:8>(v5049)
  t489 = extract<63:56>(v5089)
  t490 = extract<55:48>(v5089)
  t491 = extract<47:40>(v5089)
  t492 = extract<39:32>(v5089)
  t493 = extract<31:24>(v5089)
  t494 = extract<23:16>(v5089)
  t495 = extract<15:8>(v5089)
  t496 = (extract<31:0>(v4667) & 0x1)
  t497 = extract<63:56>(v5110)
  t498 = extract<55:48>(v5110)
  t499 = extract<47:40>(v5110)
  t500 = extract<39:32>(v5110)
  t501 = extract<31:24>(v5109)
  t502 = extract<23:16>(v5109)
  t503 = extract<15:8>(v5109)
  t504 = extract<63:56>(v5128)
  t505 = extract<55:48>(v5128)
  t506 = extract<47:40>(v5128)
  t507 = extract<39:32>(v5128)
  t508 = extract<31:24>(v5128)
  t509 = extract<23:16>(v5128)
  t510 = extract<15:8>(v5128)
  t511 = (extract<31:0>(v5216) & 0x1)
  t512 = extract<63:56>(v5301)
  t513 = extract<55:48>(v5301)
  t514 = extract<47:40>(v5301)
  t515 = extract<39:32>(v5301)
  t516 = extract<31:24>(v5300)
  t517 = extract<23:16>(v5300)
  t518 = extract<15:8>(v5300)
  t519 = extract<63:56>(v5323)
  t520 = extract<55:48>(v5323)
  t521 = extract<47:40>(v5323)
  t522 = extract<39:32>(v5323)
  t523 = extract<31:24>(v5323)
  t524 = extract<23:16>(v5323)
  t525 = extract<15:8>(v5323)
  t526 = extract<63:56>(v5710)
  t527 = extract<55:48>(v5710)
  t528 = extract<47:40>(v5710)
  t529 = extract<39:32>(v5710)
  t530 = extract<31:24>(v5710)
  t531 = extract<23:16>(v5710)
  t532 = extract<15:8>(v5710)
  t533 = extract<63:56>(v5723)
  t534 = extract<55:48>(v5723)
  t535 = extract<47:40>(v5723)
  t536 = extract<39:32>(v5723)
  t537 = extract<31:24>(v5723)
  t538 = extract<23:16>(v5723)
  t539 = extract<15:8>(v5723)
  t540 = extract<63:56>(v5736)
  t541 = extract<55:48>(v5736)
  t542 = extract<47:40>(v5736)
  t543 = extract<39:32>(v5736)
  t544 = extract<31:24>(v5736)
  t545 = extract<23:16>(v5736)
  t546 = extract<15:8>(v5736)
  t547 = extract<63:56>(v5788)
  t548 = extract<55:48>(v5788)
  t549 = extract<47:40>(v5788)
  t550 = extract<39:32>(v5788)
  t551 = extract<31:24>(v5788)
  t552 = extract<23:16>(v5788)
  t553 = extract<15:8>(v5788)
  t554 = extract<63:56>(v5801)
  t555 = extract<55:48>(v5801)
  t556 = extract<47:40>(v5801)
  t557 = extract<39:32>(v5801)
  t558 = extract<31:24>(v5801)
  t559 = extract<23:16>(v5801)
  t560 = extract<15:8>(v5801)
  t561 = extract<63:56>(v5814)
  t562 = extract<55:48>(v5814)
  t563 = extract<47:40>(v5814)
  t564 = extract<39:32>(v5814)
  t565 = extract<31:24>(v5814)
  t566 = extract<23:16>(v5814)
  t567 = extract<15:8>(v5814)
  t568 = extract<63:56>(v5827)
  t569 = extract<55:48>(v5827)
  t570 = extract<47:40>(v5827)
  t571 = extract<39:32>(v5827)
  t572 = extract<31:24>(v5827)
  t573 = extract<23:16>(v5827)
  t574 = extract<15:8>(v5827)
  t575 = extract<63:56>(v5840)
  t576 = extract<55:48>(v5840)
  t577 = extract<47:40>(v5840)
  t578 = extract<39:32>(v5840)
  t579 = extract<31:24>(v5840)
  t580 = extract<23:16>(v5840)
  t581 = extract<15:8>(v5840)
  t582 = extract<63:56>(v5853)
  t583 = extract<55:48>(v5853)
  t584 = extract<47:40>(v5853)
  t585 = extract<39:32>(v5853)
  t586 = extract<31:24>(v5853)
  t587 = extract<23:16>(v5853)
  t588 = extract<15:8>(v5853)
  t589 = extract<63:56>(v6057)
  t590 = extract<55:48>(v6057)
  t591 = extract<47:40>(v6057)
  t592 = extract<39:32>(v6057)
  t593 = extract<31:24>(v6057)
  t594 = extract<23:16>(v6057)
  t595 = extract<15:8>(v6057)
  t596 = extract<31:0>(v6078)
  t597 = (v6080 & 0x7fffffff)
  t598 = (v6091 & 0x190b5d39)
  t599 = (v6094 + v6094)
  t600 = extract<31:0>((0x590b5d39 + v6078))
  t601 = (v6111 & 0x7fffffff)
  t602 = -(v6102)
  t603 = (v6122 + extract<31:0>(v6078))
  t604 = (v6131 + 0x590b5d39)
  t605 = (v6140 & 0x7fffffff)
  t606 = extract<31:0>(v6159)
  t607 = (v6166 & 0x7fffffff)
  t608 = (extract<31:0>(v6181) & 0x2aa7d561)
  t609 = (v6149 - v6114)
  t610 = (v6114 - v6083)
  t611 = ((extract<31:0>(v6159) + 0x1553eab0) + zext<?>(v6215))
  t612 = (v6221 - v6188)
  t613 = (v6232 - extract<31:0>(v6211))
  t614 = (v6241 & 0x7fffffff)
  t615 = (v6221 & 0x7fffffff)
  t616 = (v6188 + extract<31:0>(v6211))
  t617 = -(v6307)
  t618 = (v6316 & 0x7fffffff)
  t619 = (v6266 - v6299)
  t620 = (v6299 - v6169)
  t621 = (((extract<7:0>(v6276) + zext<?>(v6384)) - (((((~(v6343) & ~(v6347)) == 1) ? 0x1 : 0x0) | ((((~(v6205) & ~(v6209)) == 1) ? 0x1 : 0x0) & ((v6330 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v6285) & 0x2))) + 0x1)
  t622 = zext<?>(v6413)
  t623 = extract<63:56>(v6451)
  t624 = extract<55:48>(v6451)
  t625 = extract<47:40>(v6451)
  t626 = extract<39:32>(v6451)
  t627 = extract<31:24>(v6451)
  t628 = extract<23:16>(v6451)
  t629 = extract<15:8>(v6451)
  t630 = extract<31:0>(v6179)
  t631 = (v6502 & 0xf71639c)
  t632 = (((v6487 == 0) ? 0x1 : 0x0) & 0x2)
  t633 = zext<?>(v6575)
  t634 = extract<63:56>(v6577)
  t635 = extract<55:48>(v6577)
  t636 = extract<47:40>(v6577)
  t637 = extract<39:32>(v6577)
  t638 = extract<31:24>(v6576)
  t639 = extract<23:16>(v6576)
  t640 = extract<15:8>(v6576)
  t641 = extract<63:56>(v6590)
  t642 = extract<55:48>(v6590)
  t643 = extract<47:40>(v6590)
  t644 = extract<39:32>(v6590)
  t645 = extract<31:24>(v6590)
  t646 = extract<23:16>(v6590)
  t647 = extract<15:8>(v6590)
  t648 = (extract<31:0>(v6635) & 0x7aadfec4)
  t649 = (v6554 - v6523)
  t650 = (extract<31:0>(v6665) | v6642)
  t651 = (v6523 - v6495)
  t652 = (extract<31:0>(v6626) + zext<?>(v6677))
  t653 = (v6683 - v6667)
  t654 = (v6692 + 0x7d56ff62)
  t655 = extract<63:56>(v6784)
  t656 = extract<55:48>(v6784)
  t657 = extract<47:40>(v6784)
  t658 = extract<39:32>(v6784)
  t659 = extract<31:24>(v6784)
  t660 = extract<23:16>(v6784)
  t661 = extract<15:8>(v6784)
  t662 = extract<63:56>(v7305)
  t663 = extract<55:48>(v7305)
  t664 = extract<47:40>(v7305)
  t665 = extract<39:32>(v7305)
  t666 = extract<31:24>(v7305)
  t667 = extract<23:16>(v7305)
  t668 = extract<15:8>(v7305)
  t669 = extract<63:56>(v7357)
  t670 = extract<55:48>(v7357)
  t671 = extract<47:40>(v7357)
  t672 = extract<39:32>(v7357)
  t673 = extract<31:24>(v7357)
  t674 = extract<23:16>(v7357)
  t675 = extract<15:8>(v7357)
  t676 = extract<63:56>(v7415)
  t677 = extract<55:48>(v7415)
  t678 = extract<47:40>(v7415)
  t679 = extract<39:32>(v7415)
  t680 = extract<31:24>(v7415)
  t681 = extract<23:16>(v7415)
  t682 = extract<15:8>(v7415)
  t683 = extract<63:56>(v7472)
  t684 = extract<55:48>(v7472)
  t685 = extract<47:40>(v7472)
  t686 = extract<39:32>(v7472)
  t687 = extract<31:24>(v7472)
  t688 = extract<23:16>(v7472)
  t689 = extract<15:8>(v7472)
  t690 = (0x1 | v5300)
  t691 = (v5109 | v7592)
  t692 = extract<31:0>(v7434)
  t693 = extract<63:56>(v7764)
  t694 = extract<55:48>(v7764)
  t695 = extract<47:40>(v7764)
  t696 = extract<39:32>(v7764)
  t697 = extract<31:24>(v7764)
  t698 = extract<23:16>(v7764)
  t699 = extract<15:8>(v7764)
  t700 = extract<63:56>(v7777)
  t701 = extract<55:48>(v7777)
  t702 = extract<47:40>(v7777)
  t703 = extract<39:32>(v7777)
  t704 = extract<31:24>(v7777)
  t705 = extract<23:16>(v7777)
  t706 = extract<15:8>(v7777)
  t707 = extract<63:56>(v7790)
  t708 = extract<55:48>(v7790)
  t709 = extract<47:40>(v7790)
  t710 = extract<39:32>(v7790)
  t711 = extract<31:24>(v7790)
  t712 = extract<23:16>(v7790)
  t713 = extract<15:8>(v7790)
  t714 = extract<63:56>(v7803)
  t715 = extract<55:48>(v7803)
  t716 = extract<47:40>(v7803)
  t717 = extract<39:32>(v7803)
  t718 = extract<31:24>(v7803)
  t719 = extract<23:16>(v7803)
  t720 = extract<15:8>(v7803)
  t721 = extract<63:56>(v7450)
  t722 = extract<55:48>(v7450)
  t723 = extract<47:40>(v7450)
  t724 = extract<39:32>(v7450)
  t725 = extract<31:24>(v7450)
  t726 = extract<23:16>(v7450)
  t727 = extract<15:8>(v7450)
  t728 = extract<63:56>(v7827)
  t729 = extract<55:48>(v7827)
  t730 = extract<47:40>(v7827)
  t731 = extract<39:32>(v7827)
  t732 = extract<31:24>(v7827)
  t733 = extract<23:16>(v7827)
  t734 = extract<15:8>(v7827)
  t735 = extract<63:56>(v7640)
  t736 = extract<55:48>(v7640)
  t737 = extract<47:40>(v7640)
  t738 = extract<39:32>(v7640)
  t739 = extract<31:24>(v7640)
  t740 = extract<23:16>(v7640)
  t741 = extract<15:8>(v7640)
  t742 = extract<63:56>(v7632)
  t743 = extract<55:48>(v7632)
  t744 = extract<47:40>(v7632)
  t745 = extract<39:32>(v7632)
  t746 = extract<31:24>(v7632)
  t747 = extract<23:16>(v7632)
  t748 = extract<15:8>(v7632)
  t749 = extract<63:56>(v7665)
  t750 = extract<55:48>(v7665)
  t751 = extract<47:40>(v7665)
  t752 = extract<39:32>(v7665)
  t753 = extract<31:24>(v7665)
  t754 = extract<23:16>(v7665)
  t755 = extract<15:8>(v7665)
  t756 = extract<63:56>(v7689)
  t757 = extract<55:48>(v7689)
  t758 = extract<47:40>(v7689)
  t759 = extract<39:32>(v7689)
  t760 = extract<31:24>(v7689)
  t761 = extract<23:16>(v7689)
  t762 = extract<15:8>(v7689)
  t763 = (((v7743 == 0) ? 0x1 : 0x0) & 0x2)
  t764 = zext<?>(v7902)
  t765 = extract<63:56>(v7917)
  t766 = extract<55:48>(v7917)
  t767 = extract<47:40>(v7917)
  t768 = extract<39:32>(v7917)
  t769 = extract<31:24>(v7917)
  t770 = extract<23:16>(v7917)
  t771 = extract<15:8>(v7917)
  t772 = extract<63:56>(v7952)
  t773 = extract<55:48>(v7952)
  t774 = extract<47:40>(v7952)
  t775 = extract<39:32>(v7952)
  t776 = extract<31:24>(v7952)
  t777 = extract<23:16>(v7952)
  t778 = extract<15:8>(v7952)
  t779 = extract<63:56>(v7987)
  t780 = extract<55:48>(v7987)
  t781 = extract<47:40>(v7987)
  t782 = extract<39:32>(v7987)
  t783 = extract<31:24>(v7987)
  t784 = extract<23:16>(v7987)
  t785 = extract<15:8>(v7987)
  t786 = extract<63:56>(v8079)
  t787 = extract<55:48>(v8079)
  t788 = extract<47:40>(v8079)
  t789 = extract<39:32>(v8079)
  t790 = extract<31:24>(v8079)
  t791 = extract<23:16>(v8079)
  t792 = extract<15:8>(v8079)
  t793 = extract<63:56>(v8355)
  t794 = extract<55:48>(v8355)
  t795 = extract<47:40>(v8355)
  t796 = extract<39:32>(v8355)
  t797 = extract<31:24>(v8355)
  t798 = extract<23:16>(v8355)
  t799 = extract<15:8>(v8355)
  t800 = extract<63:56>(v8382)
  t801 = extract<55:48>(v8382)
  t802 = extract<47:40>(v8382)
  t803 = extract<39:32>(v8382)
  t804 = extract<31:24>(v8382)
  t805 = extract<23:16>(v8382)
  t806 = extract<15:8>(v8382)
  t807 = extract<63:56>(v8411)
  t808 = extract<55:48>(v8411)
  t809 = extract<47:40>(v8411)
  t810 = extract<39:32>(v8411)
  t811 = extract<31:24>(v8411)
  t812 = extract<23:16>(v8411)
  t813 = extract<15:8>(v8411)
  t814 = extract<63:56>(v8472)
  t815 = extract<55:48>(v8472)
  t816 = extract<47:40>(v8472)
  t817 = extract<39:32>(v8472)
  t818 = extract<31:24>(v8472)
  t819 = extract<23:16>(v8472)
  t820 = extract<15:8>(v8472)
  t821 = concat(v7841, v7842, v7843, v7844, v7845, v7846, v7847, v7848, v7852, v7853, v7854, v7855, v7856, v7857, v7858, v7859)
  t822 = extract<63:56>(v8597)
  t823 = extract<55:48>(v8597)
  t824 = extract<47:40>(v8597)
  t825 = extract<39:32>(v8597)
  t826 = extract<31:24>(v8597)
  t827 = extract<23:16>(v8597)
  t828 = extract<15:8>(v8597)
  t829 = extract<63:56>(v8628)
  t830 = extract<55:48>(v8628)
  t831 = extract<47:40>(v8628)
  t832 = extract<39:32>(v8628)
  t833 = extract<31:24>(v8628)
  t834 = extract<23:16>(v8628)
  t835 = extract<15:8>(v8628)
  t836 = extract<7:0>(v8769)
  t837 = (0x2 * extract<7:0>(v8769))
  t838 = (0x3 * extract<7:0>(v8769))
  t839 = (0x4 * extract<7:0>(v8769))
  t840 = (0x5 * extract<7:0>(v8769))
  t841 = (0x6 * extract<7:0>(v8769))
  t842 = (0x7 * extract<7:0>(v8769))
  t843 = (0x8 * extract<7:0>(v8769))
  t844 = (0x9 * extract<7:0>(v8769))
  t845 = (0xa * extract<7:0>(v8769))
  t846 = (0xb * extract<7:0>(v8769))
  t847 = (0xc * extract<7:0>(v8769))
  t848 = (0xd * extract<7:0>(v8769))
  t849 = (0xe * extract<7:0>(v8769))
  t850 = (0xf * extract<7:0>(v8769))
  t851 = (0x10 * extract<7:0>(v8769))
  t852 = (0x11 * extract<7:0>(v8769))
  t853 = (0x12 * extract<7:0>(v8769))
  t854 = (0x13 * extract<7:0>(v8769))
  t855 = (0x14 * extract<7:0>(v8769))
  t856 = (0x15 * extract<7:0>(v8769))
  t857 = (0x16 * extract<7:0>(v8769))
  t858 = (0x17 * extract<7:0>(v8769))
  t859 = (0x18 * extract<7:0>(v8769))
  t860 = (0x19 * extract<7:0>(v8769))
  t861 = (0x1a * extract<7:0>(v8769))
  t862 = (0x1b * extract<7:0>(v8769))
  t863 = (0x1c * extract<7:0>(v8769))
  t864 = (0x1d * extract<7:0>(v8769))
  t865 = (0x1e * extract<7:0>(v8769))
  t866 = (0x1f * extract<7:0>(v8769))
  t867 = (0x20 * extract<7:0>(v8769))
  t868 = (0x21 * extract<7:0>(v8769))
  t869 = (0x22 * extract<7:0>(v8769))
  t870 = (0x23 * extract<7:0>(v8769))
  t871 = (0x24 * extract<7:0>(v8769))
  t872 = (0x25 * extract<7:0>(v8769))
  t873 = (0x26 * extract<7:0>(v8769))
  t874 = (0x27 * extract<7:0>(v8769))
  t875 = (0x28 * extract<7:0>(v8769))
  t876 = (0x29 * extract<7:0>(v8769))
  t877 = (0x2a * extract<7:0>(v8769))
  t878 = (0x2b * extract<7:0>(v8769))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401e2e0b: mov rax, qword ptr [r12]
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

    // 0x140ad4385: imul rsi, rdi
    rsi = v3112;

    // 0x140ad439c: mov r10, rdi
    r10 = v3141;

    // 0x140ad43cc: imul rdi, r10
    rdi = v3172;

    // 0x140ad43d7: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140ad4416: imul rsi, r9
    rsi = v3270;

    // 0x140ad442a: imul rdx, r10
    rdx = v3309;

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

    // 0x140ad4a20: imul r8, rcx
    r8 = v5166;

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
    rbx = t149;

    // 0x140ad4a70: add rdx, rbx
    rdx = t150;

    // 0x140ad4a73: and r9d, r14d
    r9 = t151;

    // 0x140ad4a7d: imul rdx, r9
    rdx = t152;

    // 0x140ad4a81: lea rcx, [r8 + rdx]
    rcx = t153;

    // 0x140ad4a8c: add rcx, r12
    rcx = t154;

    // 0x140ad4a99: sub rsi, rcx
    rsi = t155;

    // 0x140ad4a9c: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x140ad4ab1: mov r15, rcx
    r15 = v5356;

    // 0x140ad4ab4: mov r9, rcx
    r9 = v5356;

    // 0x140ad4abe: mov rcx, r15
    rcx = v5371;

    // 0x140ad4ac5: mov rbx, r15
    rbx = v5371;

    // 0x140ad4ad9: mov r13, r9
    r13 = v5362;

    // 0x140ad4ae3: mov rcx, r13
    rcx = v5411;

    // 0x140ad4aea: mov r14, r13
    r14 = v5411;

    // 0x140ad4b02: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3143;

    // 0x140ad4b16: imul rsi, rcx
    rsi = v5346;

    // 0x140ad4b38: mov r14, r9
    r14 = v5362;

    // 0x140ad4b42: mov rcx, r14
    rcx = v5522;

    // 0x140ad4b49: mov r15, r14
    r15 = v5522;

    // 0x140ad4b78: mov r14, r9
    r14 = v5362;

    // 0x140ad4b89: mov rcx, r14
    rcx = v5605;

    // 0x140ad4b90: mov r15, r14
    r15 = v5605;

    // 0x140ad4bcb: mov r14, r9
    r14 = v5362;

    // 0x140ad4bd5: mov rcx, r14
    rcx = v5681;

    // 0x140ad4bdc: mov r9, r14
    r9 = v5681;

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
    rcx = v5703;

    // 0x140ad4cb7: sub rcx, rdi
    rcx = t156;

    // 0x140ad4cba: sub rcx, r8
    rcx = t157;

    // 0x140ad4cbd: sub rcx, rdx
    rcx = t158;

    // 0x140ad4cc0: sub rcx, rsi
    rcx = t159;

    // 0x140ad4ccd: add rdx, rcx
    rdx = t160;

    // 0x140ad4cd0: add rax, qword ptr [rbp - 0xd8]
    rax = t161;

    // 0x140ad4cd7: add rax, qword ptr [rbp - 0x30]
    rax = t162;

    // 0x140ad4cdb: add rax, qword ptr [rbp - 0xe0]
    rax = t163;

    // 0x140ad4ce2: add rax, rsi
    rax = t164;

    // 0x140ad4cef: add rcx, rax
    rcx = t165;

    // 0x140ad4cf2: mov al, byte ptr [rbp - 1]
    rax = t166;

    // 0x140ad4cf5: and al, byte ptr [rbp - 2]
    rax = t166;

    // 0x140ad4cf8: and al, r12b
    rax = t166;

    // 0x140ad4d09: add rcx, rdx
    rcx = v6009;

    // 0x140ad4d16: mov r9, qword ptr [rbp - 0x10]
    r9 = v4405;

    // 0x140ad4d1a: mov ebx, r9d
    rbx = t167;

    // 0x140ad4d1d: and ebx, r10d
    rbx = t168;

    // 0x140ad4d20: mov eax, r9d
    rax = t169;

    // 0x140ad4d23: and eax, 0x190b5d39
    rax = t170;

    // 0x140ad4d28: add eax, eax
    rax = t171;

    // 0x140ad4d2a: lea r8d, [r9 + 0x590b5d39]
    r8 = t172;

    // 0x140ad4d31: and r8d, r10d
    r8 = t173;

    // 0x140ad4d34: neg eax
    rax = t174;

    // 0x140ad4d36: add eax, r9d
    rax = t175;

    // 0x140ad4d39: add eax, 0x590b5d39
    rax = t176;

    // 0x140ad4d3e: and eax, r10d
    rax = t177;

    // 0x140ad4d41: mov rcx, r9
    rcx = v6078;

    // 0x140ad4d44: shr rcx, 0x1f
    rcx = t178;

    // 0x140ad4d48: mov edx, ecx
    rdx = t179;

    // 0x140ad4d4a: and edx, r10d
    rdx = t180;

    // 0x140ad4d4d: mov rdi, r9
    rdi = v6078;

    // 0x140ad4d50: mov r15, r9
    r15 = v6078;

    // 0x140ad4d53: shr rdi, 0x1e
    rdi = t181;

    // 0x140ad4d57: and edi, 0x2aa7d561
    rdi = t182;

    // 0x140ad4d62: seta sil
    rsi = t183;

    // 0x140ad4d69: adc ecx, 0x1553eab0
    rcx = t184;

    // 0x140ad4d6f: mov r8d, ecx
    r8 = t184;

    // 0x140ad4d72: sub r8d, edi
    r8 = t185;

    // 0x140ad4d75: sub r8d, esi
    r8 = t186;

    // 0x140ad4d78: mov ebx, r8d
    rbx = t186;

    // 0x140ad4d7b: shl r8, 0x1f
    r8 = t187;

    // 0x140ad4d7f: or rax, r8
    rax = t188;

    // 0x140ad4d82: and ebx, r10d
    rbx = t189;

    // 0x140ad4d85: mov r8, r9
    r8 = v6078;

    // 0x140ad4d88: shr r8, 0x3e
    r8 = t190;

    // 0x140ad4d8c: mov r14, r9
    r14 = v6078;

    // 0x140ad4d8f: shr r14, 0x3d
    r14 = t191;

    // 0x140ad4d93: and r14b, 2
    r14 = t192;

    // 0x140ad4d97: and ecx, r10d
    rcx = t193;

    // 0x140ad4d9a: add edi, esi
    rdi = t194;

    // 0x140ad4d9c: neg edi
    rdi = t195;

    // 0x140ad4da4: sete dil
    rdi = t196;

    // 0x140ad4da8: and sil, dil
    rsi = t197;

    // 0x140ad4dad: seta bl
    rbx = t198;

    // 0x140ad4dba: mov r10, qword ptr [rbp - 0x48]
    r10 = v2957;

    // 0x140ad4dbe: mov r11, qword ptr [rbp - 0x40]
    r11 = v2987;

    // 0x140ad4dc6: or bl, sil
    rbx = t199;

    // 0x140ad4dc9: or bl, r14b
    rbx = t200;

    // 0x140ad4dce: adc r8b, 0
    r8 = t201;

    // 0x140ad4dd2: sub r8b, bl
    r8 = t202;

    // 0x140ad4dd5: inc r8b
    r8 = t203;

    // 0x140ad4dd8: movzx ecx, r8b
    rcx = t204;

    // 0x140ad4ddc: shl rcx, 0x3e
    rcx = t205;

    // 0x140ad4dea: and rax, rdx
    rax = t206;

    // 0x140ad4ded: or rax, rcx
    rax = t207;

    // 0x140ad4df0: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4545;

    // 0x140ad4df7: or rdx, qword ptr [rbp - 0x108]
    rdx = t208;

    // 0x140ad4dfe: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5301;

    // 0x140ad4e05: or rcx, qword ptr [rbp - 0x20]
    rcx = t209;

    // 0x140ad4e09: mov r9, rcx
    r9 = v6451;

    // 0x140ad4e10: mov cl, byte ptr [rbp - 0x28]
    rcx = t210;

    // 0x140ad4e13: mov r8b, byte ptr [rbp - 0x50]
    r8 = t211;

    // 0x140ad4e17: or cl, r8b
    rcx = t210;

    // 0x140ad4e1a: or rdx, qword ptr [rbp - 0x110]
    rdx = t212;

    // 0x140ad4e21: setne bl
    rbx = t213;

    // 0x140ad4e2e: mov rdx, r15
    rdx = v6179;

    // 0x140ad4e31: and rdx, rdi
    rdx = t214;

    // 0x140ad4e34: mov esi, r15d
    rsi = t215;

    // 0x140ad4e37: and esi, 0xf71639c
    rsi = t216;

    // 0x140ad4e3d: add rsi, rsi
    rsi = t217;

    // 0x140ad4e40: lea r12, [r15 + 0xf71639c]
    r12 = t218;

    // 0x140ad4e47: and r12, rdi
    r12 = t219;

    // 0x140ad4e4a: neg rsi
    rsi = t220;

    // 0x140ad4e4d: add rsi, r15
    rsi = t221;

    // 0x140ad4e50: add rsi, 0xf71639c
    rsi = t222;

    // 0x140ad4e57: and rsi, rdi
    rsi = t223;

    // 0x140ad4e5a: or bl, r8b
    rbx = t213;

    // 0x140ad4e5d: and bl, cl
    rbx = t224;

    // 0x140ad4e5f: movzx ecx, bl
    rcx = t225;

    // 0x140ad4e66: or rcx, r9
    rcx = t226;

    // 0x140ad4e6d: mov r8, qword ptr [rbp - 0x78]
    r8 = v5710;

    // 0x140ad4e71: sub r8, rax
    r8 = t227;

    // 0x140ad4e74: mov rdi, r8
    rdi = v6610;

    // 0x140ad4e77: imul rdi, rcx
    rdi = t228;

    // 0x140ad4e7b: mov rcx, r15
    rcx = v6179;

    // 0x140ad4e7e: shr rcx, 0x21
    rcx = t229;

    // 0x140ad4e82: mov rbx, r15
    rbx = v6179;

    // 0x140ad4e85: shr rbx, 0x20
    rbx = t230;

    // 0x140ad4e89: and ebx, 0x7aadfec4
    rbx = t231;

    // 0x140ad4e95: seta r14b
    r14 = t232;

    // 0x140ad4e99: or r14d, ebx
    r14 = t233;

    // 0x140ad4e9f: adc ecx, 0
    rcx = t234;

    // 0x140ad4ea2: sub ecx, r14d
    rcx = t235;

    // 0x140ad4ea5: add ecx, 0x7d56ff62
    rcx = t236;

    // 0x140ad4eab: shl rcx, 0x21
    rcx = t237;

    // 0x140ad4eaf: or rcx, rsi
    rcx = t238;

    // 0x140ad4eb2: sub rcx, rax
    rcx = t239;

    // 0x140ad4eb5: add rax, rdi
    rax = t240;

    // 0x140ad4eb8: sub rcx, rdi
    rcx = t241;

    // 0x140ad4ebb: mov rdx, r8
    rdx = v6610;

    // 0x140ad4ebe: sub rdx, rdi
    rdx = t242;

    // 0x140ad4ec1: mov r9, qword ptr [rbp - 0x80]
    r9 = v5473;

    // 0x140ad4ec5: imul rcx, r9
    rcx = v6740;

    // 0x140ad4ec9: add rax, rcx
    rax = t243;

    // 0x140ad4ecc: sub rdx, rcx
    rdx = t244;

    // 0x140ad4ed4: add rdx, rax
    rdx = v6764;

    // 0x140ad4edb: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5775;

    // 0x140ad4ee2: mov rcx, rsi
    rcx = v6803;

    // 0x140ad4ef3: mov rax, rcx
    rax = v6807;

    // 0x140ad4ef9: mov rbx, rax
    rbx = v6818;

    // 0x140ad4efc: mov rdi, rdx
    rdi = v6819;

    // 0x140ad4f1d: mov rsi, rax
    rsi = v6842;

    // 0x140ad4f20: add rcx, rdi
    rcx = v6825;

    // 0x140ad4f23: add rsi, rbx
    rsi = v6823;

    // 0x140ad4f54: mov rcx, rsi
    rcx = v6857;

    // 0x140ad4f67: mov rax, rsi
    rax = v6857;

    // 0x140ad4f86: mov r11, qword ptr [rbp - 0x70]
    r11 = v3211;

    // 0x140ad4f8a: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3329;

    // 0x140ad4fb8: mov r11, rsi
    r11 = v6857;

    // 0x140ad4fe3: mov r14, qword ptr [rbp - 0x68]
    r14 = v3389;

    // 0x140ad5003: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3449;

    // 0x140ad5007: mov rax, qword ptr [rax + rcx]
    rax = v6355;

    // 0x140ad5019: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3509;

    // 0x140ad501d: mov rax, qword ptr [rax + rcx]
    rax = v6355;

    // 0x140ad502f: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3569;

    // 0x140ad5036: mov rax, qword ptr [rax + rcx]
    rax = v6355;

    // 0x140ad5048: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3629;

    // 0x140ad504f: mov rax, qword ptr [rax + rcx]
    rax = v6355;

    // 0x140ad505d: mov rsi, qword ptr [rbp - 0x190]
    rsi = v3689;

    // 0x140ad5064: mov rcx, qword ptr [rcx + rsi]
    rcx = v6355;

    // 0x140ad5072: mov rdi, qword ptr [rbp - 0x188]
    rdi = v3749;

    // 0x140ad5079: mov rsi, qword ptr [rsi + rdi]
    rsi = v6355;

    // 0x140ad508b: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3820;

    // 0x140ad5092: mov rsi, qword ptr [rsi + rdi]
    rsi = v6355;

    // 0x140ad50b9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5176;

    // 0x140ad50bd: or rdi, r9
    rdi = v7294;

    // 0x140ad50c0: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5301;

    // 0x140ad50c7: or rdi, r12
    rdi = t245;

    // 0x140ad50ca: mov rdx, rdi
    rdx = v7305;

    // 0x140ad50cd: mov r8, rdi
    r8 = v7305;

    // 0x140ad50d4: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6035;

    // 0x140ad50d8: or rdx, rdi
    rdx = v7312;

    // 0x140ad50db: or rdx, qword ptr [rbp - 0x40]
    rdx = t246;

    // 0x140ad50df: mov r9, qword ptr [rbp - 0x88]
    r9 = v5723;

    // 0x140ad50e6: sub r9, rbx
    r9 = t247;

    // 0x140ad50e9: imul r9, rdx
    r9 = t248;

    // 0x140ad50ed: add r9, rbx
    r9 = t249;

    // 0x140ad50f7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5362;

    // 0x140ad5101: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4604;

    // 0x140ad5108: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5110;

    // 0x140ad510f: or rbx, r13
    rbx = t250;

    // 0x140ad5112: or rbx, r8
    rbx = t251;

    // 0x140ad5115: or rbx, rdi
    rbx = v7397;

    // 0x140ad5118: imul rdx, rbx
    rdx = t252;

    // 0x140ad511c: add rdx, rcx
    rdx = t253;

    // 0x140ad5126: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5736;

    // 0x140ad512d: mov r9, rcx
    r9 = v7434;

    // 0x140ad5130: sub r9, rsi
    r9 = t254;

    // 0x140ad5133: imul r9, rbx
    r9 = t255;

    // 0x140ad5137: add r9, rsi
    r9 = t256;

    // 0x140ad513a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4405;

    // 0x140ad513e: sub rdx, rax
    rdx = t257;

    // 0x140ad5141: imul rdx, rbx
    rdx = t258;

    // 0x140ad5145: add rdx, rax
    rdx = t259;

    // 0x140ad5156: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5749;

    // 0x140ad5165: mov r8, qword ptr [rbp - 0xf8]
    r8 = v5762;

    // 0x140ad5178: mov r15, qword ptr [rbp - 0x38]
    r15 = v2807;

    // 0x140ad5182: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3079;

    // 0x140ad518f: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3143;

    // 0x140ad51a8: or edx, r12d
    rdx = t260;

    // 0x140ad51ab: or eax, r13d
    rax = t133;

    // 0x140ad51ae: or eax, edx
    rax = t261;

    // 0x140ad51b0: imul r8, rax
    r8 = t262;

    // 0x140ad51b4: mul r10
    rax = t263;
    rdx = t264;

    // 0x140ad51b7: add rdx, r8
    rdx = t265;

    // 0x140ad51ba: add rax, rdi
    rax = t266;

    // 0x140ad51bd: adc rdx, rsi
    rdx = t267;

    // 0x140ad51c0: mov esi, ecx
    rsi = t268;

    // 0x140ad51c2: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5775;

    // 0x140ad51c9: sub r13, rsi
    r13 = t269;

    // 0x140ad51cc: imul r13, rbx
    r13 = t270;

    // 0x140ad51d0: add r13, rsi
    r13 = t271;

    // 0x140ad51d3: mov r15, qword ptr [rbp - 0x118]
    r15 = v5788;

    // 0x140ad51da: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7225;

    // 0x140ad51de: sub r15, rsi
    r15 = t272;

    // 0x140ad51e1: imul r15, rbx
    r15 = t273;

    // 0x140ad51e5: add r15, rsi
    r15 = t274;

    // 0x140ad51e8: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5089;

    // 0x140ad51ef: or rdi, qword ptr [rbp - 0x160]
    rdi = t275;

    // 0x140ad51f6: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5801;

    // 0x140ad51fd: mov r10, qword ptr [rbp - 0x120]
    r10 = v5866;

    // 0x140ad5204: sub rcx, r10
    rcx = t276;

    // 0x140ad5207: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6035;

    // 0x140ad520b: or rsi, qword ptr [rbp - 0x80]
    rsi = v5473;

    // 0x140ad5213: mov r12b, byte ptr [rbp - 0x28]
    r12 = t277;

    // 0x140ad5217: or r12b, r14b
    r12 = t277;

    // 0x140ad521a: or rdi, qword ptr [rbp - 0x168]
    rdi = t278;

    // 0x140ad522b: mov r11, qword ptr [rbp - 0x1b0]
    r11 = v3880;

    // 0x140ad5232: mov rdi, qword ptr [rdi + r11]
    rdi = v6355;

    // 0x140ad523a: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2673;

    // 0x140ad5241: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6057;

    // 0x140ad5248: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6784;

    // 0x140ad5250: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7357;

    // 0x140ad525b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7415;

    // 0x140ad526a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7472;

    // 0x140ad5291: mov r13, r8
    r13 = v7762;

    // 0x140ad5294: setne al
    rax = t279;

    // 0x140ad5297: or al, r14b
    rax = t279;

    // 0x140ad529a: and al, r12b
    rax = t280;

    // 0x140ad529d: movzx eax, al
    rax = t281;

    // 0x140ad52a0: or rax, rsi
    rax = t282;

    // 0x140ad52a3: imul rax, rcx
    rax = t283;

    // 0x140ad52a7: add rax, r10
    rax = t284;

    // 0x140ad52b1: mov rax, qword ptr [rbp - 0x130]
    rax = v5814;

    // 0x140ad52b8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7179;

    // 0x140ad52bc: sub rax, rcx
    rax = t285;

    // 0x140ad52bf: imul rax, rbx
    rax = t286;

    // 0x140ad52c3: add rax, rcx
    rax = t287;

    // 0x140ad52cd: mov rax, qword ptr [rbp - 0x138]
    rax = v5827;

    // 0x140ad52d4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7162;

    // 0x140ad52d8: sub rax, rcx
    rax = t288;

    // 0x140ad52db: imul rax, rbx
    rax = t289;

    // 0x140ad52df: add rax, rcx
    rax = t290;

    // 0x140ad530b: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5853;

    // 0x140ad5312: sub rsi, rdx
    rsi = t291;

    // 0x140ad5315: mov r8, qword ptr [rbp - 0x140]
    r8 = v5840;

    // 0x140ad531c: mov r12, r8
    r12 = v8043;

    // 0x140ad531f: sub r8, rdx
    r8 = t292;

    // 0x140ad532c: add rsi, rdx
    rsi = t293;

    // 0x140ad532f: mov r11, qword ptr [rbp - 0x50]
    r11 = v6590;

    // 0x140ad5333: imul r11, rsi
    r11 = t294;

    // 0x140ad5337: sub r8, r11
    r8 = t295;

    // 0x140ad533a: sub rsi, r11
    rsi = t296;

    // 0x140ad5344: add r11, rcx
    r11 = t297;

    // 0x140ad5347: mov rsi, rcx
    rsi = v8025;

    // 0x140ad534a: mov rax, qword ptr [rbp - 0x70]
    rax = v7196;

    // 0x140ad5351: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4604;

    // 0x140ad5358: imul rsi, r15
    rsi = v8110;

    // 0x140ad535c: sub r12, rax
    r12 = t298;

    // 0x140ad5366: sub r12, rsi
    r12 = t299;

    // 0x140ad5369: add r8, rdx
    r8 = t300;

    // 0x140ad5376: add rdx, qword ptr [rbp - 0x170]
    rdx = t301;

    // 0x140ad537d: mov rsi, qword ptr [rbp - 0x178]
    rsi = v4738;

    // 0x140ad5388: add rdx, rsi
    rdx = t302;

    // 0x140ad5392: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5110;

    // 0x140ad5399: imul rdx, rcx
    rdx = t303;

    // 0x140ad539d: sub rsi, rdx
    rsi = t304;

    // 0x140ad53aa: add rdi, rsi
    rdi = t305;

    // 0x140ad53b7: imul rsi, r15
    rsi = v8227;

    // 0x140ad53c5: imul r15, r9
    r15 = v8233;

    // 0x140ad53d7: imul r9, rcx
    r9 = t306;

    // 0x140ad53db: sub r15, r9
    r15 = t307;

    // 0x140ad53e8: add r10, r15
    r10 = t308;

    // 0x140ad53eb: imul r10, qword ptr [rbp - 0x48]
    r10 = t309;

    // 0x140ad53f0: mov rax, qword ptr [rbp - 0x80]
    rax = v5473;

    // 0x140ad53f4: imul r8, rax
    r8 = v8159;

    // 0x140ad53f8: sub r15, r10
    r15 = t310;

    // 0x140ad5405: add rbx, r15
    rbx = t311;

    // 0x140ad5408: imul rbx, rax
    rbx = v8285;

    // 0x140ad540c: sub r15, rbx
    r15 = t312;

    // 0x140ad540f: add r15, r14
    r15 = t313;

    // 0x140ad5412: mov rax, qword ptr [rbp - 0x98]
    rax = v8079;

    // 0x140ad5419: sub rax, r8
    rax = t314;

    // 0x140ad541c: mov r14, qword ptr [rbp - 0x18]
    r14 = v6035;

    // 0x140ad542c: or r14, rcx
    r14 = v8203;

    // 0x140ad542f: or r14, qword ptr [rbp - 0x20]
    r14 = t315;

    // 0x140ad5433: imul r14, r12
    r14 = t316;

    // 0x140ad5437: add r14, qword ptr [rbp - 0x10]
    r14 = t317;

    // 0x140ad5442: add r11, r8
    r11 = t318;

    // 0x140ad5445: add r11, rax
    r11 = v8374;

    // 0x140ad544f: mov rax, qword ptr [rbp - 0x28]
    rax = v7749;

    // 0x140ad5453: add rax, rdx
    rax = t319;

    // 0x140ad5456: add rdi, rax
    rdi = v8403;

    // 0x140ad548c: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3230;

    // 0x140ad5496: add rax, qword ptr [rbp - 0xd8]
    rax = t320;

    // 0x140ad54a7: add rsi, r9
    rsi = t321;

    // 0x140ad54aa: add rsi, r10
    rsi = t322;

    // 0x140ad54ad: add rsi, rbx
    rsi = t323;

    // 0x140ad54b0: add rsi, r15
    rsi = v8515;

    // 0x140ad54bd: add rax, rsi
    rax = t324;

    // 0x140ad54c0: add rax, qword ptr [rbp - 0x30]
    rax = t325;

    // 0x140ad54c4: mov r12, r13
    r12 = v7884;

    // 0x140ad54ce: pop rbp
    rbp = v2057;

    // 0x14042d8dc: mov rsp, r12
    rsp = v8549;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7777;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7790;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7803;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7450;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7827;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t326;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7665;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7689;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7917;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7952;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7987;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8355;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8382;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016102: mov rax, rcx
    rax = v8577;

    // 0x140016105: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14001610f: mov r9, rcx
    r9 = v8577;

    // 0x140016112: imul r9, r8
    r9 = t327;

    // 0x140016116: mov r10, r9
    r10 = v8694;

    // 0x140016119: shr r10, 0x20
    r10 = t328;

    // 0x14001611d: mov rcx, r9
    rcx = v8694;

    // 0x140016120: shr rcx, 0x3c
    rcx = t329;

    // 0x140016124: shr r10, cl
    r10 = t330;

    // 0x140016127: xor r10, r9
    r10 = t331;

    // 0x14001612a: imul r10, r8
    r10 = t332;

    // 0x14001612e: xor r10, rax
    r10 = t333;

    // 0x140016131: mov bl, byte ptr [rdx + 8]
    rbx = t334;

    // 0x140016134: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x140016147: imul rdx, r10
    rdx = t335;

    // 0x140016155: xor rcx, rax
    rcx = t336;

    // 0x140016158: xor rcx, rdx
    rcx = t337;

    // 0x140016165: imul rax, r10
    rax = t338;

    // 0x140016170: sub rdx, rax
    rdx = t339;

    // 0x140016173: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t340;
    *(uint8_t*)0x7fff001fee4e = t341;
    *(uint8_t*)0x7fff001fee4d = t342;
    *(uint8_t*)0x7fff001fee4c = t343;
    *(uint8_t*)0x7fff001fee4b = t344;
    *(uint8_t*)0x7fff001fee4a = t345;
    *(uint8_t*)0x7fff001fee49 = t346;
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
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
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
    *(uint8_t*)0x7fff001fee97 = t354;
    *(uint8_t*)0x7fff001fee96 = t355;
    *(uint8_t*)0x7fff001fee95 = t356;
    *(uint8_t*)0x7fff001fee94 = t357;
    *(uint8_t*)0x7fff001fee93 = t358;
    *(uint8_t*)0x7fff001fee92 = t359;
    *(uint8_t*)0x7fff001fee91 = t360;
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
    *(uint8_t*)0x7fff001feecf = t361;
    *(uint8_t*)0x7fff001feece = t362;
    *(uint8_t*)0x7fff001feecd = t363;
    *(uint8_t*)0x7fff001feecc = t364;
    *(uint8_t*)0x7fff001feecb = t365;
    *(uint8_t*)0x7fff001feeca = t366;
    *(uint8_t*)0x7fff001feec9 = t367;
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
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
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
    *(uint8_t*)0x7fff001fef2f = t375;
    *(uint8_t*)0x7fff001fef2e = t376;
    *(uint8_t*)0x7fff001fef2d = t377;
    *(uint8_t*)0x7fff001fef2c = t378;
    *(uint8_t*)0x7fff001fef2b = t379;
    *(uint8_t*)0x7fff001fef2a = t380;
    *(uint8_t*)0x7fff001fef29 = t381;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t382;
    *(uint8_t*)0x7fff001fef3e = t383;
    *(uint8_t*)0x7fff001fef3d = t384;
    *(uint8_t*)0x7fff001fef3c = t385;
    *(uint8_t*)0x7fff001fef3b = t386;
    *(uint8_t*)0x7fff001fef3a = t387;
    *(uint8_t*)0x7fff001fef39 = t388;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t389;
    *(uint8_t*)0x7fff001fef46 = t390;
    *(uint8_t*)0x7fff001fef45 = t391;
    *(uint8_t*)0x7fff001fef44 = t392;
    *(uint8_t*)0x7fff001fef43 = t393;
    *(uint8_t*)0x7fff001fef42 = t394;
    *(uint8_t*)0x7fff001fef41 = t395;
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
    *(uint8_t*)0x7fff001fef67 = t396;
    *(uint8_t*)0x7fff001fef66 = t397;
    *(uint8_t*)0x7fff001fef65 = t398;
    *(uint8_t*)0x7fff001fef64 = t399;
    *(uint8_t*)0x7fff001fef63 = t400;
    *(uint8_t*)0x7fff001fef62 = t401;
    *(uint8_t*)0x7fff001fef61 = t402;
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
    *(uint8_t*)0x7fff001fef97 = t403;
    *(uint8_t*)0x7fff001fef96 = t404;
    *(uint8_t*)0x7fff001fef95 = t405;
    *(uint8_t*)0x7fff001fef94 = t406;
    *(uint8_t*)0x7fff001fef93 = t407;
    *(uint8_t*)0x7fff001fef92 = t408;
    *(uint8_t*)0x7fff001fef91 = t409;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t410;
    *(uint8_t*)0x7fff001fef9e = t411;
    *(uint8_t*)0x7fff001fef9d = t412;
    *(uint8_t*)0x7fff001fef9c = t413;
    *(uint8_t*)0x7fff001fef9b = t414;
    *(uint8_t*)0x7fff001fef9a = t415;
    *(uint8_t*)0x7fff001fef99 = t416;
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
    *(uint8_t*)0x7fff001fefb7 = t417;
    *(uint8_t*)0x7fff001fefb6 = t418;
    *(uint8_t*)0x7fff001fefb5 = t419;
    *(uint8_t*)0x7fff001fefb4 = t420;
    *(uint8_t*)0x7fff001fefb3 = t421;
    *(uint8_t*)0x7fff001fefb2 = t422;
    *(uint8_t*)0x7fff001fefb1 = t423;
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

    // 0x140451b45: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401e2e1c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401e2e2a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1401e2e3f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140ad424b: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140ad4278: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x88ad075067ec767f;

    // 0x140ad428b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x88ad075067ec7680;

    // 0x140ad42c3: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2897;

    // 0x140ad42f1: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2957;

    // 0x140ad4312: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2987;

    // 0x140ad434e: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x2417c9436c3d01c7;

    // 0x140ad4351: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x140ad4361: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x2417c9436c3d01c8;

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
    *(bytes<0>*)<sym> = 0x868e27edaef6330;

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
    *(bytes<0>*)<sym> = t424;

    // 0x140ad472f: and edi, esi
    *(bytes<0>*)<sym> = t425;

    // 0x140ad47a0: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t426;
    *(uint8_t*)0x7fff001fed26 = t427;
    *(uint8_t*)0x7fff001fed25 = t428;
    *(uint8_t*)0x7fff001fed24 = t429;
    *(uint8_t*)0x7fff001fed23 = t430;
    *(uint8_t*)0x7fff001fed22 = t431;
    *(uint8_t*)0x7fff001fed21 = t432;
    *(uint64_t*)0x7fff001fed20 = v4383;

    // 0x140ad47e9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t433;
    *(uint8_t*)0x7fff001fed2e = t434;
    *(uint8_t*)0x7fff001fed2d = t435;
    *(uint8_t*)0x7fff001fed2c = t436;
    *(uint8_t*)0x7fff001fed2b = t437;
    *(uint8_t*)0x7fff001fed2a = t438;
    *(uint8_t*)0x7fff001fed29 = t439;
    *(uint64_t*)0x7fff001fed28 = v4465;

    // 0x140ad482f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t440;
    *(uint8_t*)0x7fff001fed36 = t441;
    *(uint8_t*)0x7fff001fed35 = t442;
    *(uint8_t*)0x7fff001fed34 = t443;
    *(uint8_t*)0x7fff001fed33 = t444;
    *(uint8_t*)0x7fff001fed32 = t445;
    *(uint8_t*)0x7fff001fed31 = t446;
    *(uint64_t*)0x7fff001fed30 = v4545;

    // 0x140ad4844: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0xe4;
    *(uint8_t*)0x7fff001fedfe = 0x77;
    *(uint8_t*)0x7fff001fedfd = 0x5e;
    *(uint8_t*)0x7fff001fedfc = 0x20;
    *(uint8_t*)0x7fff001fedfb = 0x4;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0xfd;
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
    *(uint8_t*)0x7fff001fecc7 = t447;
    *(uint8_t*)0x7fff001fecc6 = t448;
    *(uint8_t*)0x7fff001fecc5 = t449;
    *(uint8_t*)0x7fff001fecc4 = t450;
    *(uint8_t*)0x7fff001fecc3 = t451;
    *(uint8_t*)0x7fff001fecc2 = t452;
    *(uint8_t*)0x7fff001fecc1 = t453;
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
    *(uint8_t*)0x7fff001fed5f = t454;
    *(uint8_t*)0x7fff001fed5e = t455;
    *(uint8_t*)0x7fff001fed5d = t456;
    *(uint8_t*)0x7fff001fed5c = t457;
    *(uint8_t*)0x7fff001fed5b = t458;
    *(uint8_t*)0x7fff001fed5a = t459;
    *(uint8_t*)0x7fff001fed59 = t460;
    *(uint64_t*)0x7fff001fed58 = v4751;

    // 0x140ad48cd: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t461;
    *(uint8_t*)0x7fff001fee16 = t462;
    *(uint8_t*)0x7fff001fee15 = t463;
    *(uint8_t*)0x7fff001fee14 = t464;
    *(uint8_t*)0x7fff001fee13 = t465;
    *(uint8_t*)0x7fff001fee12 = t466;
    *(uint8_t*)0x7fff001fee11 = t467;
    *(uint64_t*)0x7fff001fee10 = v4770;

    // 0x140ad494c: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t468;
    *(uint8_t*)0x7fff001fecd6 = t469;
    *(uint8_t*)0x7fff001fecd5 = t470;
    *(uint8_t*)0x7fff001fecd4 = t471;
    *(uint8_t*)0x7fff001fecd3 = t472;
    *(uint8_t*)0x7fff001fecd2 = t473;
    *(uint8_t*)0x7fff001fecd1 = t474;
    *(uint64_t*)0x7fff001fecd0 = v4920;

    // 0x140ad498f: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t475;
    *(uint8_t*)0x7fff001fee26 = t476;
    *(uint8_t*)0x7fff001fee25 = t477;
    *(uint8_t*)0x7fff001fee24 = t478;
    *(uint8_t*)0x7fff001fee23 = t479;
    *(uint8_t*)0x7fff001fee22 = t480;
    *(uint8_t*)0x7fff001fee21 = t481;
    *(uint64_t*)0x7fff001fee20 = v4405;

    // 0x140ad49bb: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t482;
    *(uint8_t*)0x7fff001fecce = t483;
    *(uint8_t*)0x7fff001feccd = t484;
    *(uint8_t*)0x7fff001feccc = t485;
    *(uint8_t*)0x7fff001feccb = t486;
    *(uint8_t*)0x7fff001fecca = t487;
    *(uint8_t*)0x7fff001fecc9 = t488;
    *(uint64_t*)0x7fff001fecc8 = v5049;

    // 0x140ad49dc: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t489;
    *(uint8_t*)0x7fff001fecde = t490;
    *(uint8_t*)0x7fff001fecdd = t491;
    *(uint8_t*)0x7fff001fecdc = t492;
    *(uint8_t*)0x7fff001fecdb = t493;
    *(uint8_t*)0x7fff001fecda = t494;
    *(uint8_t*)0x7fff001fecd9 = t495;
    *(uint64_t*)0x7fff001fecd8 = v5089;

    // 0x140ad49e3: and r13d, r15d
    *(bytes<0>*)<sym> = t496;

    // 0x140ad49e6: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t497;
    *(uint8_t*)0x7fff001fed7e = t498;
    *(uint8_t*)0x7fff001fed7d = t499;
    *(uint8_t*)0x7fff001fed7c = t500;
    *(uint8_t*)0x7fff001fed7b = t501;
    *(uint8_t*)0x7fff001fed7a = t502;
    *(uint8_t*)0x7fff001fed79 = t503;
    *(uint64_t*)0x7fff001fed78 = v5110;

    // 0x140ad49f1: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t504;
    *(uint8_t*)0x7fff001fee06 = t505;
    *(uint8_t*)0x7fff001fee05 = t506;
    *(uint8_t*)0x7fff001fee04 = t507;
    *(uint8_t*)0x7fff001fee03 = t508;
    *(uint8_t*)0x7fff001fee02 = t509;
    *(uint8_t*)0x7fff001fee01 = t510;
    *(uint64_t*)0x7fff001fee00 = v5128;

    // 0x140ad4a1c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5176;

    // 0x140ad4a73: and r9d, r14d
    *(bytes<0>*)<sym> = t511;

    // 0x140ad4a76: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t512;
    *(uint8_t*)0x7fff001fed86 = t513;
    *(uint8_t*)0x7fff001fed85 = t514;
    *(uint8_t*)0x7fff001fed84 = t515;
    *(uint8_t*)0x7fff001fed83 = t516;
    *(uint8_t*)0x7fff001fed82 = t517;
    *(uint8_t*)0x7fff001fed81 = t518;
    *(uint64_t*)0x7fff001fed80 = v5301;

    // 0x140ad4a85: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t519;
    *(uint8_t*)0x7fff001fed56 = t520;
    *(uint8_t*)0x7fff001fed55 = t521;
    *(uint8_t*)0x7fff001fed54 = t522;
    *(uint8_t*)0x7fff001fed53 = t523;
    *(uint8_t*)0x7fff001fed52 = t524;
    *(uint8_t*)0x7fff001fed51 = t525;
    *(uint64_t*)0x7fff001fed50 = v5323;

    // 0x140ad4b12: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5473;

    // 0x140ad4b27: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x63552562ffc89878;

    // 0x140ad4b2a: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140ad4b67: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x511e081275779168;

    // 0x140ad4b6a: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140ad4b7b: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5362;

    // 0x140ad4bae: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaff73820f2fdbbbd;

    // 0x140ad4bbd: mov byte ptr [rbp - 3], r12b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140ad4bea: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t526;
    *(uint8_t*)0x7fff001fedbe = t527;
    *(uint8_t*)0x7fff001fedbd = t528;
    *(uint8_t*)0x7fff001fedbc = t529;
    *(uint8_t*)0x7fff001fedbb = t530;
    *(uint8_t*)0x7fff001fedba = t531;
    *(uint8_t*)0x7fff001fedb9 = t532;
    *(uint64_t*)0x7fff001fedb8 = v5710;

    // 0x140ad4bf2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t533;
    *(uint8_t*)0x7fff001fedae = t534;
    *(uint8_t*)0x7fff001fedad = t535;
    *(uint8_t*)0x7fff001fedac = t536;
    *(uint8_t*)0x7fff001fedab = t537;
    *(uint8_t*)0x7fff001fedaa = t538;
    *(uint8_t*)0x7fff001feda9 = t539;
    *(uint64_t*)0x7fff001feda8 = v5723;

    // 0x140ad4bfd: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t540;
    *(uint8_t*)0x7fff001fed4e = t541;
    *(uint8_t*)0x7fff001fed4d = t542;
    *(uint8_t*)0x7fff001fed4c = t543;
    *(uint8_t*)0x7fff001fed4b = t544;
    *(uint8_t*)0x7fff001fed4a = t545;
    *(uint8_t*)0x7fff001fed49 = t546;
    *(uint64_t*)0x7fff001fed48 = v5736;

    // 0x140ad4c0b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5749;

    // 0x140ad4c19: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5762;

    // 0x140ad4c27: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5775;

    // 0x140ad4c35: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t547;
    *(uint8_t*)0x7fff001fed1e = t548;
    *(uint8_t*)0x7fff001fed1d = t549;
    *(uint8_t*)0x7fff001fed1c = t550;
    *(uint8_t*)0x7fff001fed1b = t551;
    *(uint8_t*)0x7fff001fed1a = t552;
    *(uint8_t*)0x7fff001fed19 = t553;
    *(uint64_t*)0x7fff001fed18 = v5788;

    // 0x140ad4c43: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t554;
    *(uint8_t*)0x7fff001fed0e = t555;
    *(uint8_t*)0x7fff001fed0d = t556;
    *(uint8_t*)0x7fff001fed0c = t557;
    *(uint8_t*)0x7fff001fed0b = t558;
    *(uint8_t*)0x7fff001fed0a = t559;
    *(uint8_t*)0x7fff001fed09 = t560;
    *(uint64_t*)0x7fff001fed08 = v5801;

    // 0x140ad4c51: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t561;
    *(uint8_t*)0x7fff001fed06 = t562;
    *(uint8_t*)0x7fff001fed05 = t563;
    *(uint8_t*)0x7fff001fed04 = t564;
    *(uint8_t*)0x7fff001fed03 = t565;
    *(uint8_t*)0x7fff001fed02 = t566;
    *(uint8_t*)0x7fff001fed01 = t567;
    *(uint64_t*)0x7fff001fed00 = v5814;

    // 0x140ad4c5f: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t568;
    *(uint8_t*)0x7fff001fecfe = t569;
    *(uint8_t*)0x7fff001fecfd = t570;
    *(uint8_t*)0x7fff001fecfc = t571;
    *(uint8_t*)0x7fff001fecfb = t572;
    *(uint8_t*)0x7fff001fecfa = t573;
    *(uint8_t*)0x7fff001fecf9 = t574;
    *(uint64_t*)0x7fff001fecf8 = v5827;

    // 0x140ad4c6d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t575;
    *(uint8_t*)0x7fff001fecf6 = t576;
    *(uint8_t*)0x7fff001fecf5 = t577;
    *(uint8_t*)0x7fff001fecf4 = t578;
    *(uint8_t*)0x7fff001fecf3 = t579;
    *(uint8_t*)0x7fff001fecf2 = t580;
    *(uint8_t*)0x7fff001fecf1 = t581;
    *(uint64_t*)0x7fff001fecf0 = v5840;

    // 0x140ad4c7b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t582;
    *(uint8_t*)0x7fff001fed9e = t583;
    *(uint8_t*)0x7fff001fed9d = t584;
    *(uint8_t*)0x7fff001fed9c = t585;
    *(uint8_t*)0x7fff001fed9b = t586;
    *(uint8_t*)0x7fff001fed9a = t587;
    *(uint8_t*)0x7fff001fed99 = t588;
    *(uint64_t*)0x7fff001fed98 = v5853;

    // 0x140ad4c89: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x96;
    *(uint8_t*)0x7fff001fed16 = 0xf7;
    *(uint8_t*)0x7fff001fed15 = 0x76;
    *(uint8_t*)0x7fff001fed14 = 0x44;
    *(uint8_t*)0x7fff001fed13 = 0xe6;
    *(uint8_t*)0x7fff001fed12 = 0x89;
    *(uint8_t*)0x7fff001fed11 = 0x8a;
    *(uint64_t*)0x7fff001fed10 = v5866;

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
    *(uint64_t*)0x7fff001fece8 = v5915;

    // 0x140ad4d01: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6035;

    // 0x140ad4d0c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t589;
    *(uint8_t*)0x7fff001fee06 = t590;
    *(uint8_t*)0x7fff001fee05 = t591;
    *(uint8_t*)0x7fff001fee04 = t592;
    *(uint8_t*)0x7fff001fee03 = t593;
    *(uint8_t*)0x7fff001fee02 = t594;
    *(uint8_t*)0x7fff001fee01 = t595;
    *(uint64_t*)0x7fff001fee00 = v6057;

    // 0x140ad4d1a: mov ebx, r9d
    *(bytes<0>*)<sym> = t596;

    // 0x140ad4d1d: and ebx, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x140ad4d20: mov eax, r9d
    *(bytes<0>*)<sym> = t596;

    // 0x140ad4d23: and eax, 0x190b5d39
    *(bytes<0>*)<sym> = t598;

    // 0x140ad4d28: add eax, eax
    *(bytes<0>*)<sym> = t599;

    // 0x140ad4d2a: lea r8d, [r9 + 0x590b5d39]
    *(bytes<0>*)<sym> = t600;

    // 0x140ad4d31: and r8d, r10d
    *(bytes<0>*)<sym> = t601;

    // 0x140ad4d34: neg eax
    *(bytes<0>*)<sym> = t602;

    // 0x140ad4d36: add eax, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x140ad4d39: add eax, 0x590b5d39
    *(bytes<0>*)<sym> = t604;

    // 0x140ad4d3e: and eax, r10d
    *(bytes<0>*)<sym> = t605;

    // 0x140ad4d48: mov edx, ecx
    *(bytes<0>*)<sym> = t606;

    // 0x140ad4d4a: and edx, r10d
    *(bytes<0>*)<sym> = t607;

    // 0x140ad4d57: and edi, 0x2aa7d561
    *(bytes<0>*)<sym> = t608;

    // 0x140ad4d5f: cmp eax, r8d
    *(bytes<0>*)<sym> = t609;

    // 0x140ad4d66: cmp r8d, ebx
    *(bytes<0>*)<sym> = t610;

    // 0x140ad4d69: adc ecx, 0x1553eab0
    *(bytes<0>*)<sym> = t611;

    // 0x140ad4d72: sub r8d, edi
    *(bytes<0>*)<sym> = t612;

    // 0x140ad4d75: sub r8d, esi
    *(bytes<0>*)<sym> = t613;

    // 0x140ad4d82: and ebx, r10d
    *(bytes<0>*)<sym> = t614;

    // 0x140ad4d97: and ecx, r10d
    *(bytes<0>*)<sym> = t615;

    // 0x140ad4d9a: add edi, esi
    *(bytes<0>*)<sym> = t616;

    // 0x140ad4d9c: neg edi
    *(bytes<0>*)<sym> = t617;

    // 0x140ad4d9e: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = t618;

    // 0x140ad4dab: cmp ebx, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x140ad4dc2: mov qword ptr [rdi + r10], r11
    *(uint8_t*)0x7fff001fec67 = 0xa6;
    *(uint8_t*)0x7fff001fec66 = 0xe1;
    *(uint8_t*)0x7fff001fec65 = 0x17;
    *(uint8_t*)0x7fff001fec64 = 0x35;
    *(uint8_t*)0x7fff001fec63 = 0x28;
    *(uint8_t*)0x7fff001fec62 = 0x99;
    *(uint8_t*)0x7fff001fec61 = 0x75;
    *(uint64_t*)0x7fff001fec60 = v6355;

    // 0x140ad4dcc: cmp ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x140ad4dd8: movzx ecx, r8b
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x140ad4e0c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t623;
    *(uint8_t*)0x7fff001fedee = t624;
    *(uint8_t*)0x7fff001feded = t625;
    *(uint8_t*)0x7fff001fedec = t626;
    *(uint8_t*)0x7fff001fedeb = t627;
    *(uint8_t*)0x7fff001fedea = t628;
    *(uint8_t*)0x7fff001fede9 = t629;
    *(uint64_t*)0x7fff001fede8 = v6451;

    // 0x140ad4e34: mov esi, r15d
    *(bytes<0>*)<sym> = t630;

    // 0x140ad4e37: and esi, 0xf71639c
    *(bytes<0>*)<sym> = t631;

    // 0x140ad4e5f: movzx ecx, bl
    *(bytes<0>*)<sym> = t632;
    *(bytes<0>*)<sym> = t633;

    // 0x140ad4e62: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t634;
    *(uint8_t*)0x7fff001fedf6 = t635;
    *(uint8_t*)0x7fff001fedf5 = t636;
    *(uint8_t*)0x7fff001fedf4 = t637;
    *(uint8_t*)0x7fff001fedf3 = t638;
    *(uint8_t*)0x7fff001fedf2 = t639;
    *(uint8_t*)0x7fff001fedf1 = t640;
    *(uint64_t*)0x7fff001fedf0 = v6577;

    // 0x140ad4e69: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t641;
    *(uint8_t*)0x7fff001fede6 = t642;
    *(uint8_t*)0x7fff001fede5 = t643;
    *(uint8_t*)0x7fff001fede4 = t644;
    *(uint8_t*)0x7fff001fede3 = t645;
    *(uint8_t*)0x7fff001fede2 = t646;
    *(uint8_t*)0x7fff001fede1 = t647;
    *(uint64_t*)0x7fff001fede0 = v6590;

    // 0x140ad4e89: and ebx, 0x7aadfec4
    *(bytes<0>*)<sym> = t648;

    // 0x140ad4e92: cmp rsi, r12
    *(bytes<0>*)<sym> = t649;

    // 0x140ad4e99: or r14d, ebx
    *(bytes<0>*)<sym> = t650;

    // 0x140ad4e9c: cmp r12, rdx
    *(bytes<0>*)<sym> = t651;

    // 0x140ad4e9f: adc ecx, 0
    *(bytes<0>*)<sym> = t652;

    // 0x140ad4ea2: sub ecx, r14d
    *(bytes<0>*)<sym> = t653;

    // 0x140ad4ea5: add ecx, 0x7d56ff62
    *(bytes<0>*)<sym> = t654;

    // 0x140ad4ed7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t655;
    *(uint8_t*)0x7fff001fedbe = t656;
    *(uint8_t*)0x7fff001fedbd = t657;
    *(uint8_t*)0x7fff001fedbc = t658;
    *(uint8_t*)0x7fff001fedbb = t659;
    *(uint8_t*)0x7fff001fedba = t660;
    *(uint8_t*)0x7fff001fedb9 = t661;
    *(uint64_t*)0x7fff001fedb8 = v6784;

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
    *(uint64_t*)0x7fff001ff008 = v6992;

    // 0x140ad4f96: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x72efe44c;

    // 0x140ad4fc7: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad4fd2: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad4ff6: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x62c2896b;

    // 0x140ad500b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xa6;
    *(uint8_t*)0x7fff001fedce = 0xe1;
    *(uint8_t*)0x7fff001fedcd = 0x17;
    *(uint8_t*)0x7fff001fedcc = 0x35;
    *(uint8_t*)0x7fff001fedcb = 0x28;
    *(uint8_t*)0x7fff001fedca = 0x99;
    *(uint8_t*)0x7fff001fedc9 = 0x75;
    *(uint64_t*)0x7fff001fedc8 = v7162;

    // 0x140ad5021: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa6;
    *(uint8_t*)0x7fff001fedd6 = 0xe1;
    *(uint8_t*)0x7fff001fedd5 = 0x17;
    *(uint8_t*)0x7fff001fedd4 = 0x35;
    *(uint8_t*)0x7fff001fedd3 = 0x28;
    *(uint8_t*)0x7fff001fedd2 = 0x99;
    *(uint8_t*)0x7fff001fedd1 = 0x75;
    *(uint64_t*)0x7fff001fedd0 = v7179;

    // 0x140ad503a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xa6;
    *(uint8_t*)0x7fff001fedc6 = 0xe1;
    *(uint8_t*)0x7fff001fedc5 = 0x17;
    *(uint8_t*)0x7fff001fedc4 = 0x35;
    *(uint8_t*)0x7fff001fedc3 = 0x28;
    *(uint8_t*)0x7fff001fedc2 = 0x99;
    *(uint8_t*)0x7fff001fedc1 = 0x75;
    *(uint64_t*)0x7fff001fedc0 = v7196;

    // 0x140ad507d: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xa6;
    *(uint8_t*)0x7fff001fedde = 0xe1;
    *(uint8_t*)0x7fff001feddd = 0x17;
    *(uint8_t*)0x7fff001feddc = 0x35;
    *(uint8_t*)0x7fff001feddb = 0x28;
    *(uint8_t*)0x7fff001fedda = 0x99;
    *(uint8_t*)0x7fff001fedd9 = 0x75;
    *(uint64_t*)0x7fff001fedd8 = v7225;

    // 0x140ad50d0: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t662;
    *(uint8_t*)0x7fff001fee16 = t663;
    *(uint8_t*)0x7fff001fee15 = t664;
    *(uint8_t*)0x7fff001fee14 = t665;
    *(uint8_t*)0x7fff001fee13 = t666;
    *(uint8_t*)0x7fff001fee12 = t667;
    *(uint8_t*)0x7fff001fee11 = t668;
    *(uint64_t*)0x7fff001fee10 = v7305;

    // 0x140ad50f0: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t669;
    *(uint8_t*)0x7fff001fedae = t670;
    *(uint8_t*)0x7fff001fedad = t671;
    *(uint8_t*)0x7fff001fedac = t672;
    *(uint8_t*)0x7fff001fedab = t673;
    *(uint8_t*)0x7fff001fedaa = t674;
    *(uint8_t*)0x7fff001feda9 = t675;
    *(uint64_t*)0x7fff001feda8 = v7357;

    // 0x140ad511f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t676;
    *(uint8_t*)0x7fff001feda6 = t677;
    *(uint8_t*)0x7fff001feda5 = t678;
    *(uint8_t*)0x7fff001feda4 = t679;
    *(uint8_t*)0x7fff001feda3 = t680;
    *(uint8_t*)0x7fff001feda2 = t681;
    *(uint8_t*)0x7fff001feda1 = t682;
    *(uint64_t*)0x7fff001feda0 = v7415;

    // 0x140ad5148: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t683;
    *(uint8_t*)0x7fff001fee26 = t684;
    *(uint8_t*)0x7fff001fee25 = t685;
    *(uint8_t*)0x7fff001fee24 = t686;
    *(uint8_t*)0x7fff001fee23 = t687;
    *(uint8_t*)0x7fff001fee22 = t688;
    *(uint8_t*)0x7fff001fee21 = t689;
    *(uint64_t*)0x7fff001fee20 = v7472;

    // 0x140ad51a8: or edx, r12d
    *(bytes<0>*)<sym> = t690;

    // 0x140ad51ae: or eax, edx
    *(bytes<0>*)<sym> = t691;

    // 0x140ad51c0: mov esi, ecx
    *(bytes<0>*)<sym> = t692;

    // 0x140ad5236: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0xa6;
    *(uint8_t*)0x7fff001fee0e = 0xe1;
    *(uint8_t*)0x7fff001fee0d = 0x17;
    *(uint8_t*)0x7fff001fee0c = 0x35;
    *(uint8_t*)0x7fff001fee0b = 0x28;
    *(uint8_t*)0x7fff001fee0a = 0x99;
    *(uint8_t*)0x7fff001fee09 = 0x75;
    *(uint64_t*)0x7fff001fee08 = v7749;

    // 0x140ad5245: mov qword ptr [r8], rdi
    *(uint8_t*)0x7fff001fee47 = t693;
    *(uint8_t*)0x7fff001fee46 = t694;
    *(uint8_t*)0x7fff001fee45 = t695;
    *(uint8_t*)0x7fff001fee44 = t696;
    *(uint8_t*)0x7fff001fee43 = t697;
    *(uint8_t*)0x7fff001fee42 = t698;
    *(uint8_t*)0x7fff001fee41 = t699;
    *(uint64_t*)0x7fff001fee40 = v7764;

    // 0x140ad524c: mov qword ptr [r8 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t700;
    *(uint8_t*)0x7fff001fee4e = t701;
    *(uint8_t*)0x7fff001fee4d = t702;
    *(uint8_t*)0x7fff001fee4c = t703;
    *(uint8_t*)0x7fff001fee4b = t704;
    *(uint8_t*)0x7fff001fee4a = t705;
    *(uint8_t*)0x7fff001fee49 = t706;
    *(uint64_t*)0x7fff001fee48 = v7777;

    // 0x140ad5257: mov qword ptr [r8 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t707;
    *(uint8_t*)0x7fff001fee76 = t708;
    *(uint8_t*)0x7fff001fee75 = t709;
    *(uint8_t*)0x7fff001fee74 = t710;
    *(uint8_t*)0x7fff001fee73 = t711;
    *(uint8_t*)0x7fff001fee72 = t712;
    *(uint8_t*)0x7fff001fee71 = t713;
    *(uint64_t*)0x7fff001fee70 = v7790;

    // 0x140ad5262: mov qword ptr [r8 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t714;
    *(uint8_t*)0x7fff001fee8e = t715;
    *(uint8_t*)0x7fff001fee8d = t716;
    *(uint8_t*)0x7fff001fee8c = t717;
    *(uint8_t*)0x7fff001fee8b = t718;
    *(uint8_t*)0x7fff001fee8a = t719;
    *(uint8_t*)0x7fff001fee89 = t720;
    *(uint64_t*)0x7fff001fee88 = v7803;

    // 0x140ad5266: mov qword ptr [r8 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t721;
    *(uint8_t*)0x7fff001fee96 = t722;
    *(uint8_t*)0x7fff001fee95 = t723;
    *(uint8_t*)0x7fff001fee94 = t724;
    *(uint8_t*)0x7fff001fee93 = t725;
    *(uint8_t*)0x7fff001fee92 = t726;
    *(uint8_t*)0x7fff001fee91 = t727;
    *(uint64_t*)0x7fff001fee90 = v7450;

    // 0x140ad526e: mov qword ptr [r8 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t728;
    *(uint8_t*)0x7fff001feece = t729;
    *(uint8_t*)0x7fff001feecd = t730;
    *(uint8_t*)0x7fff001feecc = t731;
    *(uint8_t*)0x7fff001feecb = t732;
    *(uint8_t*)0x7fff001feeca = t733;
    *(uint8_t*)0x7fff001feec9 = t734;
    *(uint64_t*)0x7fff001feec8 = v7827;

    // 0x140ad5275: mov qword ptr [r8 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t735;
    *(uint8_t*)0x7fff001fef26 = t736;
    *(uint8_t*)0x7fff001fef25 = t737;
    *(uint8_t*)0x7fff001fef24 = t738;
    *(uint8_t*)0x7fff001fef23 = t739;
    *(uint8_t*)0x7fff001fef22 = t740;
    *(uint8_t*)0x7fff001fef21 = t741;
    *(uint64_t*)0x7fff001fef20 = v7640;

    // 0x140ad527c: mov qword ptr [r8 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t742;
    *(uint8_t*)0x7fff001fef1e = t743;
    *(uint8_t*)0x7fff001fef1d = t744;
    *(uint8_t*)0x7fff001fef1c = t745;
    *(uint8_t*)0x7fff001fef1b = t746;
    *(uint8_t*)0x7fff001fef1a = t747;
    *(uint8_t*)0x7fff001fef19 = t748;
    *(uint64_t*)0x7fff001fef18 = v7632;

    // 0x140ad5283: mov qword ptr [r8 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t749;
    *(uint8_t*)0x7fff001fef36 = t750;
    *(uint8_t*)0x7fff001fef35 = t751;
    *(uint8_t*)0x7fff001fef34 = t752;
    *(uint8_t*)0x7fff001fef33 = t753;
    *(uint8_t*)0x7fff001fef32 = t754;
    *(uint8_t*)0x7fff001fef31 = t755;
    *(uint64_t*)0x7fff001fef30 = v7665;

    // 0x140ad528a: mov qword ptr [r8 + 0xf8], r15
    *(uint8_t*)0x7fff001fef3f = t756;
    *(uint8_t*)0x7fff001fef3e = t757;
    *(uint8_t*)0x7fff001fef3d = t758;
    *(uint8_t*)0x7fff001fef3c = t759;
    *(uint8_t*)0x7fff001fef3b = t760;
    *(uint8_t*)0x7fff001fef3a = t761;
    *(uint8_t*)0x7fff001fef39 = t762;
    *(uint64_t*)0x7fff001fef38 = v7689;

    // 0x140ad529d: movzx eax, al
    *(bytes<0>*)<sym> = t763;
    *(bytes<0>*)<sym> = t764;

    // 0x140ad52aa: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t765;
    *(uint8_t*)0x7fff001fef46 = t766;
    *(uint8_t*)0x7fff001fef45 = t767;
    *(uint8_t*)0x7fff001fef44 = t768;
    *(uint8_t*)0x7fff001fef43 = t769;
    *(uint8_t*)0x7fff001fef42 = t770;
    *(uint8_t*)0x7fff001fef41 = t771;
    *(uint64_t*)0x7fff001fef40 = v7917;

    // 0x140ad52c6: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t772;
    *(uint8_t*)0x7fff001fef66 = t773;
    *(uint8_t*)0x7fff001fef65 = t774;
    *(uint8_t*)0x7fff001fef64 = t775;
    *(uint8_t*)0x7fff001fef63 = t776;
    *(uint8_t*)0x7fff001fef62 = t777;
    *(uint8_t*)0x7fff001fef61 = t778;
    *(uint64_t*)0x7fff001fef60 = v7952;

    // 0x140ad52e2: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t779;
    *(uint8_t*)0x7fff001fef96 = t780;
    *(uint8_t*)0x7fff001fef95 = t781;
    *(uint8_t*)0x7fff001fef94 = t782;
    *(uint8_t*)0x7fff001fef93 = t783;
    *(uint8_t*)0x7fff001fef92 = t784;
    *(uint8_t*)0x7fff001fef91 = t785;
    *(uint64_t*)0x7fff001fef90 = v7987;

    // 0x140ad533d: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t786;
    *(uint8_t*)0x7fff001fed9e = t787;
    *(uint8_t*)0x7fff001fed9d = t788;
    *(uint8_t*)0x7fff001fed9c = t789;
    *(uint8_t*)0x7fff001fed9b = t790;
    *(uint8_t*)0x7fff001fed9a = t791;
    *(uint8_t*)0x7fff001fed99 = t792;
    *(uint64_t*)0x7fff001fed98 = v8079;

    // 0x140ad5362: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x8f;
    *(uint8_t*)0x7fff001fee26 = 0xf5;
    *(uint8_t*)0x7fff001fee25 = 0xf1;
    *(uint8_t*)0x7fff001fee24 = 0x6f;
    *(uint8_t*)0x7fff001fee23 = 0xf0;
    *(uint8_t*)0x7fff001fee22 = 0xf4;
    *(uint8_t*)0x7fff001fee21 = 0x2f;
    *(uint64_t*)0x7fff001fee20 = v8132;

    // 0x140ad543b: mov qword ptr [r13 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t793;
    *(uint8_t*)0x7fff001fef9e = t794;
    *(uint8_t*)0x7fff001fef9d = t795;
    *(uint8_t*)0x7fff001fef9c = t796;
    *(uint8_t*)0x7fff001fef9b = t797;
    *(uint8_t*)0x7fff001fef9a = t798;
    *(uint8_t*)0x7fff001fef99 = t799;
    *(uint64_t*)0x7fff001fef98 = v8355;

    // 0x140ad5448: mov qword ptr [r13 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t800;
    *(uint8_t*)0x7fff001fefb6 = t801;
    *(uint8_t*)0x7fff001fefb5 = t802;
    *(uint8_t*)0x7fff001fefb4 = t803;
    *(uint8_t*)0x7fff001fefb3 = t804;
    *(uint8_t*)0x7fff001fefb2 = t805;
    *(uint8_t*)0x7fff001fefb1 = t806;
    *(uint64_t*)0x7fff001fefb0 = v8382;

    // 0x140ad5459: mov qword ptr [r13 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t807;
    *(uint8_t*)0x7fff001fefde = t808;
    *(uint8_t*)0x7fff001fefdd = t809;
    *(uint8_t*)0x7fff001fefdc = t810;
    *(uint8_t*)0x7fff001fefdb = t811;
    *(uint8_t*)0x7fff001fefda = t812;
    *(uint8_t*)0x7fff001fefd9 = t813;
    *(uint64_t*)0x7fff001fefd8 = v8411;

    // 0x140ad547b: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xa9;
    *(uint8_t*)0x7fff001fefe6 = 0xe1;
    *(uint8_t*)0x7fff001fefe5 = 0x18;
    *(uint8_t*)0x7fff001fefe4 = 0xd0;
    *(uint8_t*)0x7fff001fefe3 = 0xd6;
    *(uint8_t*)0x7fff001fefe2 = 0xd9;
    *(uint8_t*)0x7fff001fefe1 = 0x7b;
    *(uint64_t*)0x7fff001fefe0 = v8441;

    // 0x140ad549d: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t814;
    *(uint8_t*)0x7fff001fefee = t815;
    *(uint8_t*)0x7fff001fefed = t816;
    *(uint8_t*)0x7fff001fefec = t817;
    *(uint8_t*)0x7fff001fefeb = t818;
    *(uint8_t*)0x7fff001fefea = t819;
    *(uint8_t*)0x7fff001fefe9 = t820;
    *(uint64_t*)0x7fff001fefe8 = v8472;

    // 0x14042d8df: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xd8;
    *(uint64_t*)0x7fff001fee38 = 0x14042d8e4;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t821;

    // 0x14042d8ec: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xd8;
    *(uint64_t*)0x7fff001feff8 = 0x14042d8f0;

    // 0x1400160fc: push rsi
    *(uint8_t*)0x7fff001feff7 = t822;
    *(uint8_t*)0x7fff001feff6 = t823;
    *(uint8_t*)0x7fff001feff5 = t824;
    *(uint8_t*)0x7fff001feff4 = t825;
    *(uint8_t*)0x7fff001feff3 = t826;
    *(uint8_t*)0x7fff001feff2 = t827;
    *(uint8_t*)0x7fff001feff1 = t828;
    *(uint64_t*)0x7fff001feff0 = v8597;

    // 0x1400160fd: push rbx
    *(uint8_t*)0x7fff001fefef = t829;
    *(uint8_t*)0x7fff001fefee = t830;
    *(uint8_t*)0x7fff001fefed = t831;
    *(uint8_t*)0x7fff001fefec = t832;
    *(uint8_t*)0x7fff001fefeb = t833;
    *(uint8_t*)0x7fff001fefea = t834;
    *(uint8_t*)0x7fff001fefe9 = t835;
    *(uint64_t*)0x7fff001fefe8 = v8628;

    // 0x140016173: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1;
    *(uint8_t*)0x7fff001fefb9 = 0x61;
    *(uint64_t*)0x7fff001fefb8 = 0x140016175;

    // 0xede0d4d4bbf50a14: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t836;
    *(uint8_t*)0xd45a0a898d826bcc = t836;

    // 0xede0d4d4bbf50a16: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t837;
    *(uint8_t*)0xd45a0a898d826bcc = t837;

    // 0xede0d4d4bbf50a18: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t838;
    *(uint8_t*)0xd45a0a898d826bcc = t838;

    // 0xede0d4d4bbf50a1a: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t839;
    *(uint8_t*)0xd45a0a898d826bcc = t839;

    // 0xede0d4d4bbf50a1c: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t840;
    *(uint8_t*)0xd45a0a898d826bcc = t840;

    // 0xede0d4d4bbf50a1e: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t841;
    *(uint8_t*)0xd45a0a898d826bcc = t841;

    // 0xede0d4d4bbf50a20: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t842;
    *(uint8_t*)0xd45a0a898d826bcc = t842;

    // 0xede0d4d4bbf50a22: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t843;
    *(uint8_t*)0xd45a0a898d826bcc = t843;

    // 0xede0d4d4bbf50a24: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t844;
    *(uint8_t*)0xd45a0a898d826bcc = t844;

    // 0xede0d4d4bbf50a26: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t845;
    *(uint8_t*)0xd45a0a898d826bcc = t845;

    // 0xede0d4d4bbf50a28: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t846;
    *(uint8_t*)0xd45a0a898d826bcc = t846;

    // 0xede0d4d4bbf50a2a: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t847;
    *(uint8_t*)0xd45a0a898d826bcc = t847;

    // 0xede0d4d4bbf50a2c: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t848;
    *(uint8_t*)0xd45a0a898d826bcc = t848;

    // 0xede0d4d4bbf50a2e: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t849;
    *(uint8_t*)0xd45a0a898d826bcc = t849;

    // 0xede0d4d4bbf50a30: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t850;
    *(uint8_t*)0xd45a0a898d826bcc = t850;

    // 0xede0d4d4bbf50a32: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t851;
    *(uint8_t*)0xd45a0a898d826bcc = t851;

    // 0xede0d4d4bbf50a34: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t852;
    *(uint8_t*)0xd45a0a898d826bcc = t852;

    // 0xede0d4d4bbf50a36: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t853;
    *(uint8_t*)0xd45a0a898d826bcc = t853;

    // 0xede0d4d4bbf50a38: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t854;
    *(uint8_t*)0xd45a0a898d826bcc = t854;

    // 0xede0d4d4bbf50a3a: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t855;
    *(uint8_t*)0xd45a0a898d826bcc = t855;

    // 0xede0d4d4bbf50a3c: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t856;
    *(uint8_t*)0xd45a0a898d826bcc = t856;

    // 0xede0d4d4bbf50a3e: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t857;
    *(uint8_t*)0xd45a0a898d826bcc = t857;

    // 0xede0d4d4bbf50a40: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t858;
    *(uint8_t*)0xd45a0a898d826bcc = t858;

    // 0xede0d4d4bbf50a42: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t859;
    *(uint8_t*)0xd45a0a898d826bcc = t859;

    // 0xede0d4d4bbf50a44: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t860;
    *(uint8_t*)0xd45a0a898d826bcc = t860;

    // 0xede0d4d4bbf50a46: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t861;
    *(uint8_t*)0xd45a0a898d826bcc = t861;

    // 0xede0d4d4bbf50a48: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t862;
    *(uint8_t*)0xd45a0a898d826bcc = t862;

    // 0xede0d4d4bbf50a4a: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t863;
    *(uint8_t*)0xd45a0a898d826bcc = t863;

    // 0xede0d4d4bbf50a4c: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t864;
    *(uint8_t*)0xd45a0a898d826bcc = t864;

    // 0xede0d4d4bbf50a4e: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t865;
    *(uint8_t*)0xd45a0a898d826bcc = t865;

    // 0xede0d4d4bbf50a50: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t866;
    *(uint8_t*)0xd45a0a898d826bcc = t866;

    // 0xede0d4d4bbf50a52: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t867;
    *(uint8_t*)0xd45a0a898d826bcc = t867;

    // 0xede0d4d4bbf50a54: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t868;
    *(uint8_t*)0xd45a0a898d826bcc = t868;

    // 0xede0d4d4bbf50a56: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t869;
    *(uint8_t*)0xd45a0a898d826bcc = t869;

    // 0xede0d4d4bbf50a58: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t870;
    *(uint8_t*)0xd45a0a898d826bcc = t870;

    // 0xede0d4d4bbf50a5a: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t871;
    *(uint8_t*)0xd45a0a898d826bcc = t871;

    // 0xede0d4d4bbf50a5c: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t872;
    *(uint8_t*)0xd45a0a898d826bcc = t872;

    // 0xede0d4d4bbf50a5e: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t873;
    *(uint8_t*)0xd45a0a898d826bcc = t873;

    // 0xede0d4d4bbf50a60: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t874;
    *(uint8_t*)0xd45a0a898d826bcc = t874;

    // 0xede0d4d4bbf50a62: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t875;
    *(uint8_t*)0xd45a0a898d826bcc = t875;

    // 0xede0d4d4bbf50a64: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t876;
    *(uint8_t*)0xd45a0a898d826bcc = t876;

    // 0xede0d4d4bbf50a66: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t877;
    *(uint8_t*)0xd45a0a898d826bcc = t877;

    // 0xede0d4d4bbf50a68: add byte ptr [rax], al
    *(uint8_t*)0xd45a0a898d826bcc = t878;
    *(uint8_t*)0xd45a0a898d826bcc = t878;
```
