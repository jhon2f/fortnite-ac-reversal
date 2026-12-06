# Devirtualized pseudocode — chain driver_1403a7977

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a7977` |
| seed | `0xf31996ad74f34ad1` |
| insns_emulated | `10000` |
| expected_insns | `989` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x45ea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 925 |
| raw mem_writes | 19097 |
| stmts after lifting | 20022 |
| constant-only writes before fold | 18943 |
| constant-only writes after fold  | 18943 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 18409 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff040
   rdx = 0x4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x45ec
```

## CSE common sub-expressions

```
    t1 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
    t2 = (v4068 - v4066)
    t3 = (v4078 + v4070)
    t4 = (v4059 + v4088)
    t5 = (v4094 - v4101)
    t6 = (v4117 + v4109)
    t7 = (v4129 - v4101)
    t8 = (v4156 + v4148)
    t9 = (v4088 + v4066)
   t10 = (v4182 + v4174)
   t11 = (v4219 ^ v4215)
   t12 = (v4221 * v4215)
   t13 = (v4232 >> 0x3c)
   t14 = (v4241 >> 0x20)
   t15 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
   t16 = (v4259 ^ v4257)
   t17 = (v4261 * v4257)
   t18 = (v4272 >> 0x3c)
   t19 = (v4281 >> 0x20)
   t20 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t21 = (v4250 ^ v4228)
   t22 = (v4297 * v4215)
   t23 = (v4290 ^ v4268)
   t24 = (v4308 * v4257)
   t25 = (v4321 ^ v4319)
   t26 = (v4323 * v4319)
   t27 = (v4334 >> 0x3c)
   t28 = (v4343 >> 0x20)
   t29 = (v4345 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t30 = (v4352 ^ v4330)
   t31 = (v4359 * v4319)
   t32 = (v4366 ^ v4315)
   t33 = (v4379 ^ v4377)
   t34 = (v4381 * v4377)
   t35 = (v4392 >> 0x3c)
   t36 = (v4401 >> 0x20)
   t37 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t38 = (v4417 ^ v4370)
   t39 = (v4410 ^ v4388)
   t40 = (v4426 * v4377)
   t41 = (v4433 ^ v4315)
   t42 = (v4444 ^ v4437)
   t43 = (v4304 ^ v4315)
   t44 = (v4471 + v4453)
   t45 = (v4446 | v4419)
   t46 = concat(0x0, ((v4493 == 1) ? 0x1 : 0x0))
   t47 = (v4499 ^ v4497)
   t48 = (v4501 * v4497)
   t49 = (v4512 >> 0x3c)
   t50 = (v4521 >> 0x20)
   t51 = (v4523 >> (zext<64>(extract<7:0>(v4514)) & 0x3f))
   t52 = (v4530 ^ v4508)
   t53 = (v4537 * v4497)
   t54 = (v4544 ^ v4315)
   t55 = concat(0x0, ((v4563 == 1) ? 0x1 : 0x0))
   t56 = zext<?>(v4569)
   t57 = (v4594 ^ v4590)
   t58 = (v4596 * v4590)
   t59 = (v4607 >> 0x3c)
   t60 = (v4616 >> 0x20)
   t61 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
   t62 = (v4645 ^ v4632)
   t63 = (v4647 * v4632)
   t64 = (v4658 >> 0x3c)
   t65 = (v4667 >> 0x20)
   t66 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t67 = (v4625 ^ v4603)
   t68 = (v4683 * v4590)
   t69 = (v4676 ^ v4654)
   t70 = (v4694 * v4632)
   t71 = (v4690 ^ v4701)
   t72 = (v4712 ^ v4705)
   t73 = (v4723 ^ v4721)
   t74 = (v4725 * v4721)
   t75 = (v4736 >> 0x3c)
   t76 = (v4745 >> 0x20)
   t77 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
   t78 = (v4754 ^ v4732)
   t79 = (v4761 * v4721)
   t80 = (v4768 ^ v4701)
   t81 = (v4779 ^ v4772)
   t82 = (v4473 * v4577)
   t83 = (v4814 - v4788)
   t84 = (v4781 | v4714)
   t85 = concat(extract<63:8>(v4714), ((v4833 == 1) ? 0x1 : 0x0))
   t86 = (v4850 ^ v4848)
   t87 = (v4852 * v4848)
   t88 = (v4863 >> 0x3c)
   t89 = (v4872 >> 0x20)
   t90 = (v4874 >> (zext<64>(extract<7:0>(v4865)) & 0x3f))
   t91 = (v4881 ^ v4859)
   t92 = (v4888 * v4848)
   t93 = concat(0x0, (0x1 & ((v4833 == 1) ? 0x1 : 0x0)))
   t94 = (v4895 ^ v4701)
   t95 = (v4913 ^ v4906)
   t96 = concat(0x0, ((v4927 == 1) ? 0x1 : 0x0))
   t97 = (v4944 ^ v4942)
   t98 = (v4946 * v4942)
   t99 = (v4957 >> 0x3c)
  t100 = (v4966 >> 0x20)
  t101 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
  t102 = zext<?>(v4983)
  t103 = zext<?>(v4986)
  t104 = (v4975 ^ v4953)
  t105 = (v4994 * v4942)
  t106 = (v5001 ^ v4701)
  t107 = (v4824 + v4788)
  t108 = (v5031 - v5023)
  t109 = (v5041 + v5033)
  t110 = (v5043 * v4987)
  t111 = (v5051 + v5023)
  t112 = (v5270 - v5066)
  t113 = (v5465 - v5066)
  t114 = (v5483 + v5475)
  t115 = (v5527 - v5519)
  t116 = (v5551 - v5543)
  t117 = (v5066 + v2792)
  t118 = (v5593 + v5585)
  t119 = zext<?>(v5643)
  t120 = zext<?>(v5646)
  t121 = zext<?>(v5656)
  t122 = zext<?>(v5659)
  t123 = zext<?>(v5667)
  t124 = zext<?>(v5676)
  t125 = zext<?>(v5685)
  t126 = zext<?>(v5693)
  t127 = zext<?>(v5702)
  t128 = zext<?>(v5711)
  t129 = zext<?>(v5720)
  t130 = (v5728 >> 0x1e)
  t131 = zext<?>(v5737)
  t132 = zext<?>(v5740)
  t133 = (v5748 >> 0x1d)
  t134 = zext<?>(v5757)
  t135 = concat(0x0, (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5790)
  t137 = zext<?>(v5801)
  t138 = zext<?>(v5810)
  t139 = (v5811 << 0x1e)
  t140 = (v5721 | v5821)
  t141 = zext<?>(v5835)
  t142 = zext<?>(v5843)
  t143 = (v5851 >> 0x3c)
  t144 = (v5860 >> 0x3b)
  t145 = concat(extract<63:8>(v5862), (extract<7:0>(v5862) & 0x8))
  t146 = concat(extract<63:8>(v5836), (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v5886)
  t148 = zext<?>(v5894)
  t149 = concat(extract<63:8>(v5895), ((v5908 == 1) ? 0x1 : 0x0))
  t150 = concat(0x0, ((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, (((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)))
  t152 = concat(0x0, ((((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5862) & 0x8)))
  t153 = concat(extract<63:8>(v5853), (extract<7:0>(v5853) + zext<?>(v5935)))
  t154 = concat(extract<63:8>(v5853), ((extract<7:0>(v5853) + zext<?>(v5935)) - ((((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5862) & 0x8))))
  t155 = (v5972 & v5828)
  t156 = concat(extract<63:8>(v5853), (((extract<7:0>(v5853) + zext<?>(v5935)) - ((((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5862) & 0x8))) + 0x4))
  t157 = zext<?>(v5990)
  t158 = (v5991 << 0x3c)
  t159 = (v5974 | v5993)
  t160 = (v6016 - v6000)
  t161 = (v6032 + v6024)
  t162 = (v4987 | v4796)
  t163 = (v6034 * v6042)
  t164 = (v6049 + v6000)
  t165 = zext<?>(v6061)
  t166 = zext<?>(v6064)
  t167 = (v6065 + v6065)
  t168 = (v5641 + v6080)
  t169 = (v6082 - v6072)
  t170 = (v6084 & v6094)
  t171 = (v6103 >> 0x21)
  t172 = (v5641 >> 0x20)
  t173 = zext<?>(v6119)
  t174 = zext<?>(v6135)
  t175 = (v6086 & v6094)
  t176 = zext<?>(v6159)
  t177 = zext<?>(v6168)
  t178 = (v6169 << 0x21)
  t179 = (v6144 - v6053)
  t180 = (v6184 + v6177)
  t181 = (v6206 - v6053)
  t182 = -(v6053)
  t183 = (v6366 - v6368)
  t184 = (v6407 | v4828)
  t185 = concat(extract<63:8>(v6409), ((v6414 == 0) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v6409), (((v6414 == 0) ? 0x1 : 0x0) & 0x7e))
  t187 = zext<?>(v6433)
  t188 = (v6449 * v6370)
  t189 = (v6462 - v6460)
  t190 = (v6464 - v6456)
  t191 = (v6370 - v6456)
  t192 = (v6456 + v6460)
  t193 = (v6559 * v6561)
  t194 = zext<?>(v6583)
  t195 = zext<?>(v6591)
  t196 = zext<?>(v6604)
  t197 = zext<?>(v6609)
  t198 = zext<?>(v6617)
  t199 = (v6643 >> 0x1b)
  t200 = zext<?>(v6652)
  t201 = zext<?>(v6655)
  t202 = zext<?>(v6663)
  t203 = zext<?>(v6666)
  t204 = concat(0x0, (((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v6718)
  t206 = zext<?>(v6734)
  t207 = zext<?>(v6743)
  t208 = (v6735 << 0x1b)
  t209 = (v6581 >> 0x36)
  t210 = zext<?>(v6781)
  t211 = concat(0x0, (((~(v6853) & ~(v6857)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6913)
  t213 = zext<?>(v6922)
  t214 = concat(0x0, ((v6943 == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v6947)
  t216 = zext<?>(v6955)
  t217 = zext<?>(v6963)
  t218 = zext<?>(v6972)
  t219 = zext<?>(v6989)
  t220 = (v6998 & v6758)
  t221 = (v6990 << 0x36)
  t222 = (v7000 | v7007)
  t223 = (v7032 * v4570)
  t224 = (v7038 + v7034)
  t225 = (v7118 * v7106)
  t226 = (v7085 + v7125)
  t227 = (v7148 - v7129)
  t228 = (v7150 + v7092)
  t229 = (v7096 + v3839)
  t230 = (v7189 - v7187)
  t231 = (v7199 + v7191)
  t232 = (v7201 * v7209)
  t233 = (v7187 + v2792)
  t234 = (v7215 + v7211)
  t235 = (v7076 | v7209)
  t236 = (v7034 - v7054)
  t237 = (v7246 + v7238)
  t238 = (v7248 * v7209)
  t239 = (v7238 - v7256)
  t240 = (v7279 + v7271)
  t241 = concat(extract<63:8>(v7209), 0x1)
  t242 = concat(extract<63:8>(v7209), 0x7f)
  t243 = (v7333 - v7223)
  t244 = (v7347 + v7355)
  t245 = (v7378 - v7125)
  t246 = -(v7414)
  t247 = (v7463 + v7455)
  t248 = (v7488 + v7355)
  t249 = (v7406 - v7414)
  t250 = (v7577 - v7394)
  t251 = (v7616 - v7618)
  t252 = (v7637 + v7618)
  t253 = (v7537 * v7699)
  t254 = (v7730 - v7618)
  t255 = (v7740 + v7618)
  t256 = (v7779 + v7771)
  t257 = (v7808 + v7394)
  t258 = (v7876 * v4570)
  t259 = (v7878 + v2972)
  t260 = (v7882 + v7050)
  t261 = (v7890 + v7256)
  t262 = (v7938 + v7930)
  t263 = (v7940 + v5620)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v2403)
  t328 = extract<55:48>(v2403)
  t329 = extract<47:40>(v2403)
  t330 = extract<39:32>(v2403)
  t331 = extract<31:24>(v2403)
  t332 = extract<23:16>(v2403)
  t333 = extract<15:8>(v2403)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v2805)
  t349 = extract<55:48>(v2805)
  t350 = extract<47:40>(v2805)
  t351 = extract<39:32>(v2805)
  t352 = extract<31:24>(v2805)
  t353 = extract<23:16>(v2805)
  t354 = extract<15:8>(v2805)
  t355 = extract<63:56>(v2818)
  t356 = extract<55:48>(v2818)
  t357 = extract<47:40>(v2818)
  t358 = extract<39:32>(v2818)
  t359 = extract<31:24>(v2818)
  t360 = extract<23:16>(v2818)
  t361 = extract<15:8>(v2818)
  t362 = extract<63:56>(v2844)
  t363 = extract<55:48>(v2844)
  t364 = extract<47:40>(v2844)
  t365 = extract<39:32>(v2844)
  t366 = extract<31:24>(v2844)
  t367 = extract<23:16>(v2844)
  t368 = extract<15:8>(v2844)
  t369 = extract<63:56>(v2955)
  t370 = extract<55:48>(v2955)
  t371 = extract<47:40>(v2955)
  t372 = extract<39:32>(v2955)
  t373 = extract<31:24>(v2955)
  t374 = extract<23:16>(v2955)
  t375 = extract<15:8>(v2955)
  t376 = extract<63:56>(v2974)
  t377 = extract<55:48>(v2974)
  t378 = extract<47:40>(v2974)
  t379 = extract<39:32>(v2974)
  t380 = extract<31:24>(v2974)
  t381 = extract<23:16>(v2974)
  t382 = extract<15:8>(v2974)
  t383 = extract<63:56>(v3000)
  t384 = extract<55:48>(v3000)
  t385 = extract<47:40>(v3000)
  t386 = extract<39:32>(v3000)
  t387 = extract<31:24>(v3000)
  t388 = extract<23:16>(v3000)
  t389 = extract<15:8>(v3000)
  t390 = extract<63:56>(v3013)
  t391 = extract<55:48>(v3013)
  t392 = extract<47:40>(v3013)
  t393 = extract<39:32>(v3013)
  t394 = extract<31:24>(v3013)
  t395 = extract<23:16>(v3013)
  t396 = extract<15:8>(v3013)
  t397 = extract<63:56>(v3026)
  t398 = extract<55:48>(v3026)
  t399 = extract<47:40>(v3026)
  t400 = extract<39:32>(v3026)
  t401 = extract<31:24>(v3026)
  t402 = extract<23:16>(v3026)
  t403 = extract<15:8>(v3026)
  t404 = extract<63:56>(v3039)
  t405 = extract<55:48>(v3039)
  t406 = extract<47:40>(v3039)
  t407 = extract<39:32>(v3039)
  t408 = extract<31:24>(v3039)
  t409 = extract<23:16>(v3039)
  t410 = extract<15:8>(v3039)
  t411 = extract<63:56>(v3052)
  t412 = extract<55:48>(v3052)
  t413 = extract<47:40>(v3052)
  t414 = extract<39:32>(v3052)
  t415 = extract<31:24>(v3052)
  t416 = extract<23:16>(v3052)
  t417 = extract<15:8>(v3052)
  t418 = extract<63:56>(v4196)
  t419 = extract<55:48>(v4196)
  t420 = extract<47:40>(v4196)
  t421 = extract<39:32>(v4196)
  t422 = extract<31:24>(v4196)
  t423 = extract<23:16>(v4196)
  t424 = extract<15:8>(v4196)
  t425 = extract<63:56>(v4453)
  t426 = extract<55:48>(v4453)
  t427 = extract<47:40>(v4453)
  t428 = extract<39:32>(v4453)
  t429 = extract<31:24>(v4453)
  t430 = extract<23:16>(v4453)
  t431 = extract<15:8>(v4453)
  t432 = (v4548 - v4555)
  t433 = (extract<31:0>(v4567) & extract<31:0>(v4495))
  t434 = extract<63:56>(v4570)
  t435 = extract<55:48>(v4570)
  t436 = extract<47:40>(v4570)
  t437 = extract<39:32>(v4570)
  t438 = extract<31:24>(v4569)
  t439 = extract<23:16>(v4569)
  t440 = extract<15:8>(v4569)
  t441 = extract<63:56>(v4828)
  t442 = extract<55:48>(v4828)
  t443 = extract<47:40>(v4828)
  t444 = extract<39:32>(v4828)
  t445 = extract<31:24>(v4828)
  t446 = extract<23:16>(v4828)
  t447 = extract<15:8>(v4828)
  t448 = extract<63:56>(v4922)
  t449 = extract<55:48>(v4922)
  t450 = extract<47:40>(v4922)
  t451 = extract<39:32>(v4922)
  t452 = extract<31:24>(v4922)
  t453 = extract<23:16>(v4922)
  t454 = extract<15:8>(v4922)
  t455 = (0x1 & ((v4833 == 1) ? 0x1 : 0x0))
  t456 = zext<?>(v4982)
  t457 = (extract<31:0>(v4940) & v4983)
  t458 = extract<63:56>(v5005)
  t459 = extract<55:48>(v5005)
  t460 = extract<47:40>(v5005)
  t461 = extract<39:32>(v5005)
  t462 = extract<31:24>(v5005)
  t463 = extract<23:16>(v5005)
  t464 = extract<15:8>(v5005)
  t465 = extract<63:56>(v4987)
  t466 = extract<55:48>(v4987)
  t467 = extract<47:40>(v4987)
  t468 = extract<39:32>(v4987)
  t469 = extract<31:24>(v4986)
  t470 = extract<23:16>(v4986)
  t471 = extract<15:8>(v4986)
  t472 = extract<63:56>(v5620)
  t473 = extract<55:48>(v5620)
  t474 = extract<47:40>(v5620)
  t475 = extract<39:32>(v5620)
  t476 = extract<31:24>(v5620)
  t477 = extract<23:16>(v5620)
  t478 = extract<15:8>(v5620)
  t479 = extract<31:0>(v5641)
  t480 = (v5643 & 0x3fffffff)
  t481 = (v5656 & 0x1f394648)
  t482 = (v5659 + v5659)
  t483 = (0x1f394648 + extract<31:0>(v5641))
  t484 = (v5676 & 0x3fffffff)
  t485 = -(v5667)
  t486 = (v5693 + extract<31:0>(v5641))
  t487 = (v5702 + 0x1f394648)
  t488 = (v5711 & 0x3fffffff)
  t489 = extract<31:0>(v5730)
  t490 = (v5737 & 0x3fffffff)
  t491 = (extract<31:0>(v5750) & 0x38576234)
  t492 = (v5720 - v5685)
  t493 = (v5685 - v5646)
  t494 = ((extract<31:0>(v5730) + 0x1c2bb11a) + zext<?>(v5784))
  t495 = (v5790 - v5757)
  t496 = (v5801 - extract<31:0>(v5780))
  t497 = (v5810 & 0x3fffffff)
  t498 = (v5790 & 0x3fffffff)
  t499 = (v5835 - v5843)
  t500 = (v5757 | extract<31:0>(v5780))
  t501 = -(v5886)
  t502 = (v5894 & 0x3fffffff)
  t503 = (v5843 - v5740)
  t504 = extract<63:56>(v5951)
  t505 = extract<55:48>(v5951)
  t506 = extract<47:40>(v5951)
  t507 = extract<39:32>(v5951)
  t508 = extract<31:24>(v5951)
  t509 = extract<23:16>(v5951)
  t510 = extract<15:8>(v5951)
  t511 = (((extract<7:0>(v5853) + zext<?>(v5935)) - ((((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5862) & 0x8))) + 0x4)
  t512 = zext<?>(v5989)
  t513 = (v6061 & 0x9d2c36fb)
  t514 = (extract<31:0>(v6112) & 0x731f7d0b)
  t515 = (v6096 - v6080)
  t516 = (extract<31:0>(v6105) + zext<?>(v6129))
  t517 = (v6096 - v6144)
  t518 = (v6135 - (v6119 + zext<?>(v6153)))
  t519 = (v6159 + 0x798fbe85)
  t520 = extract<63:56>(v6347)
  t521 = extract<55:48>(v6347)
  t522 = extract<47:40>(v6347)
  t523 = extract<39:32>(v6347)
  t524 = extract<31:24>(v6347)
  t525 = extract<23:16>(v6347)
  t526 = extract<15:8>(v6347)
  t527 = (((v6414 == 0) ? 0x1 : 0x0) & 0x7e)
  t528 = zext<?>(v6432)
  t529 = extract<63:56>(v6434)
  t530 = extract<55:48>(v6434)
  t531 = extract<47:40>(v6434)
  t532 = extract<39:32>(v6434)
  t533 = extract<31:24>(v6433)
  t534 = extract<23:16>(v6433)
  t535 = extract<15:8>(v6433)
  t536 = extract<63:56>(v6531)
  t537 = extract<55:48>(v6531)
  t538 = extract<47:40>(v6531)
  t539 = extract<39:32>(v6531)
  t540 = extract<31:24>(v6531)
  t541 = extract<23:16>(v6531)
  t542 = extract<15:8>(v6531)
  t543 = extract<31:0>(v6581)
  t544 = (v6604 & 0x7ffffff)
  t545 = (v6591 & 0x7ffffff)
  t546 = extract<31:0>(v6645)
  t547 = (v6652 & 0x7ffffff)
  t548 = -(v6617)
  t549 = (v6663 & 0x7ffffff)
  t550 = -(extract<31:0>(v6706))
  t551 = (0x7ffffff & v6734)
  t552 = extract<31:0>(v6772)
  t553 = (v6743 - v6718)
  t554 = extract<63:56>(v6861)
  t555 = extract<55:48>(v6861)
  t556 = extract<47:40>(v6861)
  t557 = extract<39:32>(v6861)
  t558 = extract<31:24>(v6861)
  t559 = extract<23:16>(v6861)
  t560 = extract<15:8>(v6861)
  t561 = extract<63:56>(v6874)
  t562 = extract<55:48>(v6874)
  t563 = extract<47:40>(v6874)
  t564 = extract<39:32>(v6874)
  t565 = extract<31:24>(v6874)
  t566 = extract<23:16>(v6874)
  t567 = extract<15:8>(v6874)
  t568 = extract<63:56>(v6887)
  t569 = extract<55:48>(v6887)
  t570 = extract<47:40>(v6887)
  t571 = extract<39:32>(v6887)
  t572 = extract<31:24>(v6887)
  t573 = extract<23:16>(v6887)
  t574 = extract<15:8>(v6887)
  t575 = extract<63:56>(v6571)
  t576 = extract<55:48>(v6571)
  t577 = extract<47:40>(v6571)
  t578 = extract<39:32>(v6571)
  t579 = extract<31:24>(v6571)
  t580 = extract<23:16>(v6571)
  t581 = extract<15:8>(v6571)
  t582 = (v6666 + extract<31:0>(v6706))
  t583 = -(v6913)
  t584 = (v6922 & 0x7ffffff)
  t585 = (extract<31:0>(v6945) & extract<31:0>(v6706))
  t586 = (v6947 | extract<31:0>(v6911))
  t587 = (v6955 + v6781)
  t588 = (v6972 - v6963)
  t589 = extract<63:56>(v7014)
  t590 = extract<55:48>(v7014)
  t591 = extract<47:40>(v7014)
  t592 = extract<39:32>(v7014)
  t593 = extract<31:24>(v7014)
  t594 = extract<23:16>(v7014)
  t595 = extract<15:8>(v7014)
  t596 = extract<63:56>(v7050)
  t597 = extract<55:48>(v7050)
  t598 = extract<47:40>(v7050)
  t599 = extract<39:32>(v7050)
  t600 = extract<31:24>(v7050)
  t601 = extract<23:16>(v7050)
  t602 = extract<15:8>(v7050)
  t603 = extract<63:56>(v7129)
  t604 = extract<55:48>(v7129)
  t605 = extract<47:40>(v7129)
  t606 = extract<39:32>(v7129)
  t607 = extract<31:24>(v7129)
  t608 = extract<23:16>(v7129)
  t609 = extract<15:8>(v7129)
  t610 = extract<63:56>(v7158)
  t611 = extract<55:48>(v7158)
  t612 = extract<47:40>(v7158)
  t613 = extract<39:32>(v7158)
  t614 = extract<31:24>(v7158)
  t615 = extract<23:16>(v7158)
  t616 = extract<15:8>(v7158)
  t617 = extract<63:56>(v7256)
  t618 = extract<55:48>(v7256)
  t619 = extract<47:40>(v7256)
  t620 = extract<39:32>(v7256)
  t621 = extract<31:24>(v7256)
  t622 = extract<23:16>(v7256)
  t623 = extract<15:8>(v7256)
  t624 = extract<63:56>(v7641)
  t625 = extract<55:48>(v7641)
  t626 = extract<47:40>(v7641)
  t627 = extract<39:32>(v7641)
  t628 = extract<31:24>(v7641)
  t629 = extract<23:16>(v7641)
  t630 = extract<15:8>(v7641)
  t631 = extract<63:56>(v7678)
  t632 = extract<55:48>(v7678)
  t633 = extract<47:40>(v7678)
  t634 = extract<39:32>(v7678)
  t635 = extract<31:24>(v7678)
  t636 = extract<23:16>(v7678)
  t637 = extract<15:8>(v7678)
  t638 = extract<63:56>(v7711)
  t639 = extract<55:48>(v7711)
  t640 = extract<47:40>(v7711)
  t641 = extract<39:32>(v7711)
  t642 = extract<31:24>(v7711)
  t643 = extract<23:16>(v7711)
  t644 = extract<15:8>(v7711)
  t645 = extract<63:56>(v7744)
  t646 = extract<55:48>(v7744)
  t647 = extract<47:40>(v7744)
  t648 = extract<39:32>(v7744)
  t649 = extract<31:24>(v7744)
  t650 = extract<23:16>(v7744)
  t651 = extract<15:8>(v7744)
  t652 = extract<63:56>(v7789)
  t653 = extract<55:48>(v7789)
  t654 = extract<47:40>(v7789)
  t655 = extract<39:32>(v7789)
  t656 = extract<31:24>(v7789)
  t657 = extract<23:16>(v7789)
  t658 = extract<15:8>(v7789)
  t659 = extract<63:56>(v7818)
  t660 = extract<55:48>(v7818)
  t661 = extract<47:40>(v7818)
  t662 = extract<39:32>(v7818)
  t663 = extract<31:24>(v7818)
  t664 = extract<23:16>(v7818)
  t665 = extract<15:8>(v7818)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412bf284: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14195f271: mov rbp, rsp
    rbp = v2770;

    // 0x14195f27b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14195f283: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14195f28c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14195f29e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14195f2a7: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14195f2b3: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14195f2de: mov rax, rcx
    rax = v2903;

    // 0x14195f30c: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14195f31c: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x14195f324: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x14195f333: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14195f342: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14195f34e: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x14195f35d: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14195f36c: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14195f378: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14195f39f: mov r10, r13
    r10 = v3078;

    // 0x14195f3af: mov rbx, rax
    rbx = v3065;

    // 0x14195f3b2: xor rbx, r11
    rbx = v3096;

    // 0x14195f3b9: mov rcx, rbx
    rcx = v3107;

    // 0x14195f3c0: mov rsi, rbx
    rsi = v3107;

    // 0x14195f3e8: mov rbx, rax
    rbx = v3065;

    // 0x14195f3eb: xor rbx, r11
    rbx = v3157;

    // 0x14195f3f2: mov rcx, rbx
    rcx = v3168;

    // 0x14195f3f9: mov r10, rbx
    r10 = v3168;

    // 0x14195f417: mov rbx, rax
    rbx = v3065;

    // 0x14195f41a: xor rbx, r11
    rbx = v3215;

    // 0x14195f421: mov rcx, rbx
    rcx = v3226;

    // 0x14195f428: mov r14, rbx
    r14 = v3226;

    // 0x14195f463: mov rbx, rax
    rbx = v3065;

    // 0x14195f466: xor rbx, r11
    rbx = v3298;

    // 0x14195f46d: mov rcx, rbx
    rcx = v3309;

    // 0x14195f474: mov r14, rbx
    r14 = v3309;

    // 0x14195f49c: mov rsi, rax
    rsi = v3065;

    // 0x14195f4a3: mov r10, rax
    r10 = v3065;

    // 0x14195f4f0: mov rsi, r15
    rsi = v2972;

    // 0x14195f51d: mov r14, rax
    r14 = v3589;

    // 0x14195f520: add rdx, r8
    rdx = v3546;

    // 0x14195f52a: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2903;

    // 0x14195f53d: mov r11, qword ptr [rbp - 0x58]
    r11 = v2831;

    // 0x14195f5b7: mov rsi, r15
    rsi = v2972;

    // 0x14195f5c7: sub rsi, rcx
    rsi = v3776;

    // 0x14195f5df: add rax, rdx
    rax = v3794;

    // 0x14195f5e2: add rcx, r11
    rcx = v3637;

    // 0x14195f5e9: mov r13, rbx
    r13 = v3618;

    // 0x14195f5ec: mov r9, qword ptr [rax + rcx]
    r9 = t1;

    // 0x14195f621: imul rsi, r10
    rsi = v3880;

    // 0x14195f652: mov rbx, rdi
    rbx = v2870;

    // 0x14195f65c: mov r11, qword ptr [rbp - 0x10]
    r11 = v2857;

    // 0x14195f685: sub rcx, rax
    rcx = v3991;

    // 0x14195f699: add rdx, rdi
    rdx = v4009;

    // 0x14195f69f: add rsi, rax
    rsi = v4029;

    // 0x14195f6a6: add rsi, rdx
    rsi = v4037;

    // 0x14195f6ba: mov rdi, r9
    rdi = v3839;

    // 0x14195f6bd: sub rdi, rcx
    rdi = t2;

    // 0x14195f6ca: add rax, rdi
    rax = t3;

    // 0x14195f6cd: imul rax, r10
    rax = v4080;

    // 0x14195f6de: add rdx, rax
    rdx = t4;

    // 0x14195f6e1: sub rdi, rdx
    rdi = t5;

    // 0x14195f6ee: add r11, rdi
    r11 = t6;

    // 0x14195f6fe: sub rdi, rdx
    rdi = t7;

    // 0x14195f705: sub rdi, r11
    rdi = v4136;

    // 0x14195f712: add rdx, rdi
    rdx = t8;

    // 0x14195f715: add rax, rcx
    rax = t9;

    // 0x14195f718: add rax, r11
    rax = v4166;

    // 0x14195f725: add rcx, rax
    rcx = t10;

    // 0x14195f72c: add rcx, rdx
    rcx = v4184;

    // 0x14195f740: mov r9, qword ptr [rbp - 0x38]
    r9 = v2955;

    // 0x14195f744: mov rdi, r9
    rdi = v4217;

    // 0x14195f747: xor rdi, rax
    rdi = t11;

    // 0x14195f74a: imul rdi, rax
    rdi = t12;

    // 0x14195f74e: mov rcx, rdi
    rcx = v4228;

    // 0x14195f751: shr rcx, 0x3c
    rcx = t13;

    // 0x14195f755: mov rbx, rdi
    rbx = v4228;

    // 0x14195f758: shr rbx, 0x20
    rbx = t14;

    // 0x14195f75c: shr rbx, cl
    rbx = t15;

    // 0x14195f769: mov r14, r9
    r14 = v4217;

    // 0x14195f76c: xor r14, r11
    r14 = t16;

    // 0x14195f76f: imul r14, r11
    r14 = t17;

    // 0x14195f773: mov rcx, r14
    rcx = v4268;

    // 0x14195f776: shr rcx, 0x3c
    rcx = t18;

    // 0x14195f77a: mov rdx, r14
    rdx = v4268;

    // 0x14195f77d: shr rdx, 0x20
    rdx = t19;

    // 0x14195f781: shr rdx, cl
    rdx = t20;

    // 0x14195f784: xor rbx, rdi
    rbx = t21;

    // 0x14195f787: imul rbx, rax
    rbx = t22;

    // 0x14195f78b: xor rdx, r14
    rdx = t23;

    // 0x14195f78e: imul rdx, r11
    rdx = t24;

    // 0x14195f79c: mov r11, r9
    r11 = v4217;

    // 0x14195f79f: xor r11, rdi
    r11 = t25;

    // 0x14195f7a2: imul r11, rdi
    r11 = t26;

    // 0x14195f7a6: mov rcx, r11
    rcx = v4330;

    // 0x14195f7a9: shr rcx, 0x3c
    rcx = t27;

    // 0x14195f7ad: mov rax, r11
    rax = v4330;

    // 0x14195f7b0: shr rax, 0x20
    rax = t28;

    // 0x14195f7b4: shr rax, cl
    rax = t29;

    // 0x14195f7b7: xor rax, r11
    rax = t30;

    // 0x14195f7ba: imul rax, rdi
    rax = t31;

    // 0x14195f7be: xor rax, rdx
    rax = t32;

    // 0x14195f7cb: mov r11, r9
    r11 = v4217;

    // 0x14195f7ce: xor r11, rdi
    r11 = t33;

    // 0x14195f7d1: imul r11, rdi
    r11 = t34;

    // 0x14195f7d5: mov rcx, r11
    rcx = v4388;

    // 0x14195f7d8: shr rcx, 0x3c
    rcx = t35;

    // 0x14195f7dc: mov r14, r11
    r14 = v4388;

    // 0x14195f7df: shr r14, 0x20
    r14 = t36;

    // 0x14195f7e3: shr r14, cl
    r14 = t37;

    // 0x14195f7f0: xor rcx, rax
    rcx = t38;

    // 0x14195f7f3: xor r14, r11
    r14 = t39;

    // 0x14195f7f6: imul r14, rdi
    r14 = t40;

    // 0x14195f7fa: xor r14, rdx
    r14 = t41;

    // 0x14195f807: xor r11, r14
    r11 = t42;

    // 0x14195f80a: xor rbx, rdx
    rbx = t43;

    // 0x14195f81e: add rax, rbx
    rax = t44;

    // 0x14195f823: or r11, rcx
    r11 = t45;

    // 0x14195f826: sete dil
    rdi = t46;

    // 0x14195f834: mov r14, r9
    r14 = v4217;

    // 0x14195f837: xor r14, r11
    r14 = t47;

    // 0x14195f83a: imul r14, r11
    r14 = t48;

    // 0x14195f83e: mov rcx, r14
    rcx = v4508;

    // 0x14195f841: shr rcx, 0x3c
    rcx = t49;

    // 0x14195f845: mov r15, r14
    r15 = v4508;

    // 0x14195f848: shr r15, 0x20
    r15 = t50;

    // 0x14195f84c: shr r15, cl
    r15 = t51;

    // 0x14195f84f: xor r15, r14
    r15 = t52;

    // 0x14195f852: imul r15, r11
    r15 = t53;

    // 0x14195f856: xor r15, rdx
    r15 = t54;

    // 0x14195f86b: sete cl
    rcx = t55;

    // 0x14195f86e: and ecx, edi
    rcx = t56;

    // 0x14195f870: mov r13, rcx
    r13 = v4570;

    // 0x14195f884: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3039;

    // 0x14195f888: mov r14, rbx
    r14 = v4592;

    // 0x14195f88b: xor r14, r11
    r14 = t57;

    // 0x14195f88e: imul r14, r11
    r14 = t58;

    // 0x14195f892: mov rcx, r14
    rcx = v4603;

    // 0x14195f895: shr rcx, 0x3c
    rcx = t59;

    // 0x14195f899: mov rdi, r14
    rdi = v4603;

    // 0x14195f89c: shr rdi, 0x20
    rdi = t60;

    // 0x14195f8a0: shr rdi, cl
    rdi = t61;

    // 0x14195f8b4: mov r12, rbx
    r12 = v4592;

    // 0x14195f8b7: xor r12, r15
    r12 = t62;

    // 0x14195f8ba: imul r12, r15
    r12 = t63;

    // 0x14195f8be: mov rcx, r12
    rcx = v4654;

    // 0x14195f8c1: shr rcx, 0x3c
    rcx = t64;

    // 0x14195f8c5: mov rdx, r12
    rdx = v4654;

    // 0x14195f8c8: shr rdx, 0x20
    rdx = t65;

    // 0x14195f8cc: shr rdx, cl
    rdx = t66;

    // 0x14195f8cf: xor rdi, r14
    rdi = t67;

    // 0x14195f8d2: imul rdi, r11
    rdi = t68;

    // 0x14195f8d6: xor rdx, r12
    rdx = t69;

    // 0x14195f8d9: imul rdx, r15
    rdx = t70;

    // 0x14195f8dd: xor rdi, rdx
    rdi = t71;

    // 0x14195f8ea: xor r11, rdi
    r11 = t72;

    // 0x14195f8f7: mov r14, rbx
    r14 = v4592;

    // 0x14195f8fa: xor r14, rdi
    r14 = t73;

    // 0x14195f8fd: imul r14, rdi
    r14 = t74;

    // 0x14195f901: mov rcx, r14
    rcx = v4732;

    // 0x14195f904: shr rcx, 0x3c
    rcx = t75;

    // 0x14195f908: mov r15, r14
    r15 = v4732;

    // 0x14195f90b: shr r15, 0x20
    r15 = t76;

    // 0x14195f90f: shr r15, cl
    r15 = t77;

    // 0x14195f912: xor r15, r14
    r15 = t78;

    // 0x14195f915: imul r15, rdi
    r15 = t79;

    // 0x14195f919: xor r15, rdx
    r15 = t80;

    // 0x14195f926: xor r14, r15
    r14 = t81;

    // 0x14195f929: imul rax, r13
    rax = t82;

    // 0x14195f92d: mov r9, qword ptr [rbp - 0x88]
    r9 = v2870;

    // 0x14195f948: sub rdi, rax
    rdi = t83;

    // 0x14195f94b: imul rdi, rcx
    rdi = v4816;

    // 0x14195f94f: or r14, r11
    r14 = t84;

    // 0x14195f959: sete r11b
    r11 = t85;

    // 0x14195f967: mov r15, rbx
    r15 = v4592;

    // 0x14195f96a: xor r15, r14
    r15 = t86;

    // 0x14195f96d: imul r15, r14
    r15 = t87;

    // 0x14195f971: mov rcx, r15
    rcx = v4859;

    // 0x14195f974: shr rcx, 0x3c
    rcx = t88;

    // 0x14195f978: mov r12, r15
    r12 = v4859;

    // 0x14195f97b: shr r12, 0x20
    r12 = t89;

    // 0x14195f97f: shr r12, cl
    r12 = t90;

    // 0x14195f982: xor r12, r15
    r12 = t91;

    // 0x14195f985: imul r12, r14
    r12 = t92;

    // 0x14195f989: and r10b, r11b
    r10 = t93;

    // 0x14195f98c: xor r12, rdx
    r12 = t94;

    // 0x14195f99c: xor r11, r12
    r11 = t95;

    // 0x14195f9a6: sete r13b
    r13 = t96;

    // 0x14195f9b4: mov r15, rbx
    r15 = v4592;

    // 0x14195f9b7: xor r15, r14
    r15 = t97;

    // 0x14195f9ba: imul r15, r14
    r15 = t98;

    // 0x14195f9be: mov rcx, r15
    rcx = v4953;

    // 0x14195f9c1: shr rcx, 0x3c
    rcx = t99;

    // 0x14195f9c5: mov r12, r15
    r12 = v4953;

    // 0x14195f9c8: shr r12, 0x20
    r12 = t100;

    // 0x14195f9cc: shr r12, cl
    r12 = t101;

    // 0x14195f9cf: movzx ecx, r10b
    rcx = t102;

    // 0x14195f9d3: and r13d, ecx
    r13 = t103;

    // 0x14195f9d6: xor r12, r15
    r12 = t104;

    // 0x14195f9d9: imul r12, r14
    r12 = t105;

    // 0x14195f9dd: xor r12, rdx
    r12 = t106;

    // 0x14195f9e7: add rdi, rax
    rdi = t107;

    // 0x14195f9ea: mov rax, r12
    rax = v5005;

    // 0x14195f9ed: sub rax, rdi
    rax = t108;

    // 0x14195f9fa: add rdx, rax
    rdx = t109;

    // 0x14195f9fd: imul rdx, r13
    rdx = t110;

    // 0x14195fa08: add rdx, rdi
    rdx = t111;

    // 0x14195fa15: mov r11, qword ptr [rbp - 0x98]
    r11 = v2987;

    // 0x14195fa1c: mov r10, r11
    r10 = v5076;

    // 0x14195fa1f: xor r10, rdi
    r10 = v5074;

    // 0x14195fa26: mov rcx, r10
    rcx = v5087;

    // 0x14195fa2d: mov rax, r10
    rax = v5087;

    // 0x14195fa37: mov r14, r11
    r14 = v5076;

    // 0x14195fa44: xor r14, r15
    r14 = v5118;

    // 0x14195fa4b: mov rcx, r14
    rcx = v5127;

    // 0x14195fa52: mov r12, r14
    r12 = v5127;

    // 0x14195fa7a: mov r10, r11
    r10 = v5076;

    // 0x14195fa87: xor r10, r14
    r10 = v5196;

    // 0x14195fa8e: mov rcx, r10
    rcx = v5205;

    // 0x14195fa95: mov r15, r10
    r15 = v5205;

    // 0x14195fac6: sub r10, rdx
    r10 = t112;

    // 0x14195fadc: mov r14, r11
    r14 = v5076;

    // 0x14195fae9: xor r14, r15
    r14 = v5308;

    // 0x14195faf0: mov rcx, r14
    rcx = v5317;

    // 0x14195faf7: mov r12, r14
    r12 = v5317;

    // 0x14195fb2c: mov r12, r8
    r12 = v5387;

    // 0x14195fb2f: mov rdi, r11
    rdi = v5076;

    // 0x14195fb3c: xor rdi, r8
    rdi = v5398;

    // 0x14195fb43: mov rcx, rdi
    rcx = v5407;

    // 0x14195fb4a: mov r11, rdi
    r11 = v5407;

    // 0x14195fb65: mov rcx, r11
    rcx = v5447;

    // 0x14195fb68: sub rcx, rdx
    rcx = t113;

    // 0x14195fb6b: sub rcx, r10
    rcx = v5467;

    // 0x14195fb78: add rax, rcx
    rax = t114;

    // 0x14195fb7e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2903;

    // 0x14195fb85: mov r11, qword ptr [rbp - 0x40]
    r11 = v3595;

    // 0x14195fb90: lea rdi, [rdx + r10]
    rdi = v5066;

    // 0x14195fb94: add rdi, rax
    rdi = v5517;

    // 0x14195fba1: sub r8, rdi
    r8 = t115;

    // 0x14195fbab: add rdi, r8
    rdi = v5519;

    // 0x14195fbb8: sub rcx, rdi
    rcx = t116;

    // 0x14195fbbb: add rdx, qword ptr [rbp - 0x78]
    rdx = t117;

    // 0x14195fbbf: add rdx, r10
    rdx = v5561;

    // 0x14195fbc2: add rdx, rax
    rdx = v5569;

    // 0x14195fbc5: add rdx, r8
    rdx = v5577;

    // 0x14195fbd2: add rax, rdx
    rax = t118;

    // 0x14195fbe1: add rax, rcx
    rax = v5595;

    // 0x14195fbed: mov r11, qword ptr [rbp - 0x38]
    r11 = v2955;

    // 0x14195fbf1: mov r14d, r11d
    r14 = t119;

    // 0x14195fbf4: and r14d, edx
    r14 = t120;

    // 0x14195fbfd: mov eax, r11d
    rax = t121;

    // 0x14195fc00: and eax, r15d
    rax = t122;

    // 0x14195fc03: add eax, eax
    rax = t123;

    // 0x14195fc05: add r15d, r11d
    r15 = t124;

    // 0x14195fc08: and r15d, edx
    r15 = t125;

    // 0x14195fc0b: neg eax
    rax = t126;

    // 0x14195fc0d: add eax, r11d
    rax = t127;

    // 0x14195fc10: add eax, 0x1f394648
    rax = t128;

    // 0x14195fc15: and eax, edx
    rax = t129;

    // 0x14195fc17: mov rcx, r11
    rcx = v5641;

    // 0x14195fc1a: shr rcx, 0x1e
    rcx = t130;

    // 0x14195fc1e: mov edi, ecx
    rdi = t131;

    // 0x14195fc20: and edi, edx
    rdi = t132;

    // 0x14195fc22: mov r10, r11
    r10 = v5641;

    // 0x14195fc25: shr r10, 0x1d
    r10 = t133;

    // 0x14195fc29: and r10d, 0x38576234
    r10 = t134;

    // 0x14195fc36: seta r8b
    r8 = t135;

    // 0x14195fc3d: adc ecx, 0x1c2bb11a
    rcx = t136;

    // 0x14195fc43: mov r14d, ecx
    r14 = t136;

    // 0x14195fc46: sub r14d, r10d
    r14 = t137;

    // 0x14195fc49: sub r14d, r8d
    r14 = t138;

    // 0x14195fc4c: mov r15d, r14d
    r15 = t138;

    // 0x14195fc4f: shl r14, 0x1e
    r14 = t139;

    // 0x14195fc53: or rax, r14
    rax = t140;

    // 0x14195fc56: and r15d, edx
    r15 = t141;

    // 0x14195fc59: and ecx, edx
    rcx = t142;

    // 0x14195fc5b: mov rdx, r11
    rdx = v5641;

    // 0x14195fc5e: shr rdx, 0x3c
    rdx = t143;

    // 0x14195fc62: mov r14, r11
    r14 = v5641;

    // 0x14195fc65: shr r14, 0x3b
    r14 = t144;

    // 0x14195fc69: and r14b, 8
    r14 = t145;

    // 0x14195fc70: seta r15b
    r15 = t146;

    // 0x14195fc74: or r10d, r8d
    r10 = t147;

    // 0x14195fc77: neg r10d
    r10 = t148;

    // 0x14195fc81: sete r10b
    r10 = t149;

    // 0x14195fc85: and r8b, r10b
    r8 = t150;

    // 0x14195fc88: or r8b, r15b
    r8 = t151;

    // 0x14195fc8b: or r8b, r14b
    r8 = t152;

    // 0x14195fc90: adc dl, 0
    rdx = t153;

    // 0x14195fc9d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4196;

    // 0x14195fca8: sub dl, r8b
    rdx = t154;

    // 0x14195fcb5: and rcx, rax
    rcx = t155;

    // 0x14195fcb8: add dl, 4
    rdx = t156;

    // 0x14195fcbb: movzx eax, dl
    rax = t157;

    // 0x14195fcbe: shl rax, 0x3c
    rax = t158;

    // 0x14195fcc2: or rcx, rax
    rcx = t159;

    // 0x14195fcd6: sub rdx, rcx
    rdx = t160;

    // 0x14195fce3: add rax, rdx
    rax = t161;

    // 0x14195fce6: or r13, qword ptr [rbp - 0x48]
    r13 = t162;

    // 0x14195fcea: imul rax, r13
    rax = t163;

    // 0x14195fcee: add rax, rcx
    rax = t164;

    // 0x14195fcf1: mov ecx, r11d
    rcx = t165;

    // 0x14195fcf4: and ecx, 0x9d2c36fb
    rcx = t166;

    // 0x14195fcfa: add rcx, rcx
    rcx = t167;

    // 0x14195fd07: lea rdx, [r11 + rsi]
    rdx = t168;

    // 0x14195fd0b: mov rdi, rdx
    rdi = v6082;

    // 0x14195fd0e: sub rdx, rcx
    rdx = t169;

    // 0x14195fd1b: and rdi, rcx
    rdi = t170;

    // 0x14195fd1e: mov r8, r11
    r8 = v5641;

    // 0x14195fd21: shr r8, 0x21
    r8 = t171;

    // 0x14195fd25: shr r11, 0x20
    r11 = t172;

    // 0x14195fd29: and r11d, 0x731f7d0b
    r11 = t173;

    // 0x14195fd33: adc r8d, 0
    r8 = t174;

    // 0x14195fd37: and rdx, rcx
    rdx = t175;

    // 0x14195fd3d: sbb r8d, r11d
    r8 = t176;

    // 0x14195fd40: add r8d, 0x798fbe85
    r8 = t177;

    // 0x14195fd47: shl r8, 0x21
    r8 = t178;

    // 0x14195fd4b: sub rdx, rax
    rdx = t179;

    // 0x14195fd4e: add rdx, r8
    rdx = t180;

    // 0x14195fd51: mov r8, qword ptr [rbp - 0x80]
    r8 = v5280;

    // 0x14195fd59: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x14195fd5d: sub rdi, rax
    rdi = t181;

    // 0x14195fd69: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3624;

    // 0x14195fd70: mov rsi, r11
    rsi = v6233;

    // 0x14195fd76: sub rsi, rax
    rsi = t182;

    // 0x14195fd79: add rax, rdx
    rax = v6053;

    // 0x14195fd7c: mov rcx, rdi
    rcx = v6208;

    // 0x14195fd7f: sub rcx, rdx
    rcx = v6260;

    // 0x14195fd82: sub rsi, rdx
    rsi = v6244;

    // 0x14195fd85: mov rdx, rcx
    rdx = v6262;

    // 0x14195fd93: add rax, rcx
    rax = v6252;

    // 0x14195fd96: sub rsi, rcx
    rsi = v6270;

    // 0x14195fd99: sub rdx, rcx
    rdx = v6278;

    // 0x14195fda0: add rax, rsi
    rax = v6295;

    // 0x14195fda3: mov rcx, rdx
    rcx = v6311;

    // 0x14195fda6: sub rcx, rsi
    rcx = v6331;

    // 0x14195fda9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5603;

    // 0x14195fdb1: add rcx, rax
    rcx = v6323;

    // 0x14195fdb8: mov r9, qword ptr [rbp - 0x28]
    r9 = v2818;

    // 0x14195fdbc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3000;

    // 0x14195fdc0: sub r9, rdx
    r9 = t183;

    // 0x14195fdc3: or r12, r8
    r12 = v6200;

    // 0x14195fdd3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4922;

    // 0x14195fdda: or rcx, qword ptr [rbp - 0xd0]
    rcx = t184;

    // 0x14195fde1: setne cl
    rcx = t185;

    // 0x14195fde4: or cl, sil
    rcx = t185;

    // 0x14195fde7: and cl, al
    rcx = t186;

    // 0x14195fde9: movzx ecx, cl
    rcx = t187;

    // 0x14195fdf0: mov rax, r12
    rax = v6378;

    // 0x14195fdf3: or rax, rcx
    rax = v6434;

    // 0x14195fdf6: imul rax, r9
    rax = t188;

    // 0x14195fdfa: mov rcx, rdx
    rcx = v6368;

    // 0x14195fdfd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3026;

    // 0x14195fe04: sub rdx, rcx
    rdx = t189;

    // 0x14195fe07: sub rdx, rax
    rdx = t190;

    // 0x14195fe0a: sub r9, rax
    r9 = t191;

    // 0x14195fe0d: add rax, rcx
    rax = t192;

    // 0x14195fe1b: add rax, rdx
    rax = v6488;

    // 0x14195fe1e: sub r9, rdx
    r9 = v6480;

    // 0x14195fe25: add r9, rax
    r9 = v6511;

    // 0x14195fe2c: mov rax, rdi
    rax = v6341;

    // 0x14195fe2f: or rax, rbx
    rax = v5537;

    // 0x14195fe3c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2844;

    // 0x14195fe40: imul r10, rcx
    r10 = t193;

    // 0x14195fe48: add r10, rcx
    r10 = v6561;

    // 0x14195fe4e: mov r13, qword ptr [rbp - 0x68]
    r13 = v3039;

    // 0x14195fe52: or eax, r13d
    rax = t194;

    // 0x14195fe55: lea edi, [r11 + r13]
    rdi = t195;

    // 0x14195fe59: mov r14d, edi
    r14 = t195;

    // 0x14195fe5e: mov eax, r13d
    rax = t196;

    // 0x14195fe66: and eax, ecx
    rax = t197;

    // 0x14195fe68: and r14d, ecx
    r14 = t198;

    // 0x14195fe73: mov rcx, r11
    rcx = v6233;

    // 0x14195fe7a: mov rdx, r13
    rdx = v6581;

    // 0x14195fe7d: shr rdx, 0x1b
    rdx = t199;

    // 0x14195fe81: mov r15d, edx
    r15 = t200;

    // 0x14195fe84: and r15d, r9d
    r15 = t201;

    // 0x14195fe87: lea r12d, [rcx + rdx]
    r12 = t202;

    // 0x14195fe8b: or edx, ecx
    rdx = t203;

    // 0x14195fe9c: seta bl
    rbx = t204;

    // 0x14195fe9f: add r12d, r8d
    r12 = t202;

    // 0x14195fea2: mov esi, r12d
    rsi = t202;

    // 0x14195fea5: and esi, r9d
    rsi = t205;

    // 0x14195feab: sub r12d, ebx
    r12 = t206;

    // 0x14195feae: and r9d, r12d
    r9 = t207;

    // 0x14195feb1: shl r12, 0x1b
    r12 = t208;

    // 0x14195feb5: or rdi, r12
    rdi = v6751;

    // 0x14195febc: shr r13, 0x36
    r13 = t209;

    // 0x14195fec3: or r12d, r13d
    r12 = t210;

    // 0x14195fee9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x14195fef0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5620;

    // 0x14195fef7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6347;

    // 0x14195feff: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6531;

    // 0x14195ff0b: seta al
    rax = t211;

    // 0x14195ff0e: add edx, ebx
    rdx = t212;

    // 0x14195ff10: neg edx
    rdx = t213;

    // 0x14195ff1a: sete cl
    rcx = t214;

    // 0x14195ff1d: and ecx, ebx
    rcx = t215;

    // 0x14195ff1f: or ecx, eax
    rcx = t216;

    // 0x14195ff21: add ecx, r12d
    rcx = t217;

    // 0x14195ff24: add r11d, r13d
    r11 = t218;

    // 0x14195ff27: add r11d, r15d
    r11 = t218;

    // 0x14195ff2a: sub r11d, ecx
    r11 = t219;

    // 0x14195ff37: and rcx, rdi
    rcx = t220;

    // 0x14195ff3a: shl r11, 0x36
    r11 = t221;

    // 0x14195ff3e: or rcx, r11
    rcx = t222;

    // 0x14195ff4f: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t223;

    // 0x14195ff61: add rax, rsi
    rax = t224;

    // 0x14195ff64: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4796;

    // 0x14195ff68: imul rax, rdi
    rax = v7040;

    // 0x14195ff6c: mov r10, rax
    r10 = v7050;

    // 0x14195ff73: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5537;

    // 0x14195ff7a: or rdi, r11
    rdi = v7048;

    // 0x14195ff7d: or rdi, qword ptr [rbp - 0x38]
    rdi = v7069;

    // 0x14195ff9c: mov r13, rax
    r13 = v7092;

    // 0x14195ffa2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2831;

    // 0x14195ffa9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5280;

    // 0x14195ffad: mov r9, qword ptr [rbp - 0x10]
    r9 = v6434;

    // 0x14195ffb1: or r9, rdx
    r9 = v7116;

    // 0x14195ffb4: imul r9, rcx
    r9 = t225;

    // 0x14195ffb8: add r8, r9
    r8 = t226;

    // 0x14195ffbf: mov r14, qword ptr [rbp - 0x30]
    r14 = v3052;

    // 0x14195ffc3: sub r14, r8
    r14 = t227;

    // 0x14195ffc6: add r14, rax
    r14 = t228;

    // 0x14195ffc9: mov r12, r14
    r12 = v7158;

    // 0x14195ffd0: add r13, qword ptr [rbp - 0x100]
    r13 = t229;

    // 0x14195ffd7: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4453;

    // 0x14195ffde: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5005;

    // 0x14195ffe5: sub rcx, r8
    rcx = t230;

    // 0x14195fff2: add rax, rcx
    rax = t231;

    // 0x14195fff5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4987;

    // 0x14195fffc: imul rax, rcx
    rax = t232;

    // 0x141960000: add r8, qword ptr [rbp - 0x78]
    r8 = t233;

    // 0x141960004: add r8, rax
    r8 = t234;

    // 0x141960007: or rdi, rcx
    rdi = t235;

    // 0x14196000a: sub rsi, r10
    rsi = t236;

    // 0x141960017: add rax, rsi
    rax = t237;

    // 0x14196001a: imul rax, rcx
    rax = t238;

    // 0x141960022: sub rsi, rax
    rsi = t239;

    // 0x14196002f: add rax, rsi
    rax = t240;

    // 0x14196003e: mov cl, byte ptr [rbp - 3]
    rcx = t241;

    // 0x141960041: or cl, r15b
    rcx = t242;

    // 0x14196004a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5394;

    // 0x141960051: or rcx, rdx
    rcx = v7317;

    // 0x14196005e: sub r14, r8
    r14 = t243;

    // 0x141960065: sub rsi, rax
    rsi = v7271;

    // 0x141960072: lea r10, [rsi + rbx]
    r10 = t244;

    // 0x141960082: sub r13, rdx
    r13 = v7179;

    // 0x141960085: sub r13, r9
    r13 = t245;

    // 0x141960088: add r14, r8
    r14 = v7223;

    // 0x141960092: mov r8, qword ptr [rbp - 0x50]
    r8 = v3000;

    // 0x141960096: sub r8, r12
    r8 = v7404;

    // 0x141960099: imul rcx, r8
    rcx = v7406;

    // 0x14196009d: mov rax, qword ptr [rbp - 0x70]
    rax = v3065;

    // 0x1419600a1: sub rax, r12
    rax = v7418;

    // 0x1419600a4: sub rax, rcx
    rax = t246;

    // 0x1419600b3: sub rsi, r10
    rsi = v7347;

    // 0x1419600c0: add r9, rsi
    r9 = t247;

    // 0x1419600cb: sub rsi, r9
    rsi = v7455;

    // 0x1419600ce: add rsi, rbx
    rsi = t248;

    // 0x1419600d7: sub r8, rcx
    r8 = t249;

    // 0x1419600da: sub r8, rax
    r8 = v7513;

    // 0x1419600dd: mov rax, qword ptr [rbp - 0x40]
    rax = v5603;

    // 0x1419600e5: mov r11, r8
    r11 = v7531;

    // 0x1419600e8: or rdi, rax
    rdi = v7231;

    // 0x1419600eb: mov r8, qword ptr [rbp - 0x30]
    r8 = v7158;

    // 0x1419600ef: sub r8, rdx
    r8 = v7544;

    // 0x1419600f2: sub r8, r13
    r8 = v7546;

    // 0x141960107: sub r9, r14
    r9 = t250;

    // 0x141960129: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2974;

    // 0x141960130: mov r15, qword ptr [rbp - 0x60]
    r15 = v7014;

    // 0x141960134: sub rbx, r15
    rbx = t251;

    // 0x14196013d: imul rbx, rax
    rbx = v7620;

    // 0x141960141: add rbx, r15
    rbx = t252;

    // 0x141960144: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x141960152: add rcx, r12
    rcx = v7414;

    // 0x141960155: add rcx, qword ptr [rbp - 0x70]
    rcx = v7662;

    // 0x141960159: add r11, rcx
    r11 = v7670;

    // 0x141960163: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3013;

    // 0x14196016a: sub rcx, r12
    rcx = v7697;

    // 0x14196016d: imul rdi, rcx
    rdi = t253;

    // 0x141960171: add rdi, r12
    rdi = v7707;

    // 0x14196017b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3039;

    // 0x14196017f: sub rcx, r15
    rcx = t254;

    // 0x141960182: imul rcx, rax
    rcx = v7732;

    // 0x141960186: add rcx, r15
    rcx = t255;

    // 0x141960190: add rdx, qword ptr [rbp - 0x58]
    rdx = v7129;

    // 0x141960194: add rdx, r13
    rdx = v7763;

    // 0x1419601a1: add rax, rdx
    rax = t256;

    // 0x1419601a4: add rax, qword ptr [rbp - 0x30]
    rax = v7781;

    // 0x1419601b9: add rax, r14
    rax = t257;

    // 0x1419601bc: add rax, r9
    rax = v7810;

    // 0x1419601c6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5447;

    // 0x1419601de: add rax, r10
    rax = v7849;

    // 0x1419601f2: imul rax, qword ptr [rbp - 0xa8]
    rax = t258;

    // 0x1419601fa: add rax, qword ptr [rbp - 0x108]
    rax = t259;

    // 0x141960201: add rax, qword ptr [rbp - 0x28]
    rax = t260;

    // 0x141960205: add rax, qword ptr [rbp - 0x20]
    rax = t261;

    // 0x141960209: add rax, qword ptr [rbp - 0x48]
    rax = v7898;

    // 0x14196020d: add rax, qword ptr [rbp - 0x10]
    rax = v7906;

    // 0x141960211: add rax, qword ptr [rbp - 0x50]
    rax = v7914;

    // 0x141960215: add rax, rsi
    rax = v7922;

    // 0x141960222: add rcx, rax
    rcx = t262;

    // 0x141960225: add rcx, qword ptr [rbp - 0x18]
    rcx = t263;

    // 0x141960229: mov r12, r8
    r12 = v7649;

    // 0x141960233: pop rbp
    rbp = v2057;

    // 0x1403a15af: mov rsp, r12
    rsp = v7956;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6874;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6887;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6571;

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
    r9 = v7641;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7678;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7711;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7744;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7789;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a15bf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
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
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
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
    *(uint8_t*)0x7fff001fee97 = t278;
    *(uint8_t*)0x7fff001fee96 = t279;
    *(uint8_t*)0x7fff001fee95 = t280;
    *(uint8_t*)0x7fff001fee94 = t281;
    *(uint8_t*)0x7fff001fee93 = t282;
    *(uint8_t*)0x7fff001fee92 = t283;
    *(uint8_t*)0x7fff001fee91 = t284;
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
    *(uint8_t*)0x7fff001feecf = t285;
    *(uint8_t*)0x7fff001feece = t286;
    *(uint8_t*)0x7fff001feecd = t287;
    *(uint8_t*)0x7fff001feecc = t288;
    *(uint8_t*)0x7fff001feecb = t289;
    *(uint8_t*)0x7fff001feeca = t290;
    *(uint8_t*)0x7fff001feec9 = t291;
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
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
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
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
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
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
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
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t334;
    *(uint8_t*)0x7fff001fef9e = t335;
    *(uint8_t*)0x7fff001fef9d = t336;
    *(uint8_t*)0x7fff001fef9c = t337;
    *(uint8_t*)0x7fff001fef9b = t338;
    *(uint8_t*)0x7fff001fef9a = t339;
    *(uint8_t*)0x7fff001fef99 = t340;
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
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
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

    // 0x1403a798e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412bf295: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412bf2a6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14195f270: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14195f27f: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x2b;
    *(uint8_t*)0x7fff001fedbe = 0x76;
    *(uint8_t*)0x7fff001fedbd = 0x5c;
    *(uint8_t*)0x7fff001fedbc = 0x6d;
    *(uint8_t*)0x7fff001fedbb = 0xcb;
    *(uint8_t*)0x7fff001fedba = 0x44;
    *(uint8_t*)0x7fff001fedb9 = 0xce;
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x14195f288: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t348;
    *(uint8_t*)0x7fff001fee16 = t349;
    *(uint8_t*)0x7fff001fee15 = t350;
    *(uint8_t*)0x7fff001fee14 = t351;
    *(uint8_t*)0x7fff001fee13 = t352;
    *(uint8_t*)0x7fff001fee12 = t353;
    *(uint8_t*)0x7fff001fee11 = t354;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14195f291: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t355;
    *(uint8_t*)0x7fff001fee0e = t356;
    *(uint8_t*)0x7fff001fee0d = t357;
    *(uint8_t*)0x7fff001fee0c = t358;
    *(uint8_t*)0x7fff001fee0b = t359;
    *(uint8_t*)0x7fff001fee0a = t360;
    *(uint8_t*)0x7fff001fee09 = t361;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x14195f29a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x14195f2a3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t362;
    *(uint8_t*)0x7fff001fedd6 = t363;
    *(uint8_t*)0x7fff001fedd5 = t364;
    *(uint8_t*)0x7fff001fedd4 = t365;
    *(uint8_t*)0x7fff001fedd3 = t366;
    *(uint8_t*)0x7fff001fedd2 = t367;
    *(uint8_t*)0x7fff001fedd1 = t368;
    *(uint64_t*)0x7fff001fedd0 = v2844;

    // 0x14195f2af: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x14195f2c5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x76777874e541f837;

    // 0x14195f2c8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14195f2d8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x76777874e541f838;

    // 0x14195f2e1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x14195f314: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t369;
    *(uint8_t*)0x7fff001fedfe = t370;
    *(uint8_t*)0x7fff001fedfd = t371;
    *(uint8_t*)0x7fff001fedfc = t372;
    *(uint8_t*)0x7fff001fedfb = t373;
    *(uint8_t*)0x7fff001fedfa = t374;
    *(uint8_t*)0x7fff001fedf9 = t375;
    *(uint64_t*)0x7fff001fedf8 = v2955;

    // 0x14195f32c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t376;
    *(uint8_t*)0x7fff001fed26 = t377;
    *(uint8_t*)0x7fff001fed25 = t378;
    *(uint8_t*)0x7fff001fed24 = t379;
    *(uint8_t*)0x7fff001fed23 = t380;
    *(uint8_t*)0x7fff001fed22 = t381;
    *(uint8_t*)0x7fff001fed21 = t382;
    *(uint64_t*)0x7fff001fed20 = v2974;

    // 0x14195f33b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v2987;

    // 0x14195f34a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t383;
    *(uint8_t*)0x7fff001fede6 = t384;
    *(uint8_t*)0x7fff001fede5 = t385;
    *(uint8_t*)0x7fff001fede4 = t386;
    *(uint8_t*)0x7fff001fede3 = t387;
    *(uint8_t*)0x7fff001fede2 = t388;
    *(uint8_t*)0x7fff001fede1 = t389;
    *(uint64_t*)0x7fff001fede0 = v3000;

    // 0x14195f356: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t390;
    *(uint8_t*)0x7fff001fed1e = t391;
    *(uint8_t*)0x7fff001fed1d = t392;
    *(uint8_t*)0x7fff001fed1c = t393;
    *(uint8_t*)0x7fff001fed1b = t394;
    *(uint8_t*)0x7fff001fed1a = t395;
    *(uint8_t*)0x7fff001fed19 = t396;
    *(uint64_t*)0x7fff001fed18 = v3013;

    // 0x14195f365: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t397;
    *(uint8_t*)0x7fff001fed3e = t398;
    *(uint8_t*)0x7fff001fed3d = t399;
    *(uint8_t*)0x7fff001fed3c = t400;
    *(uint8_t*)0x7fff001fed3b = t401;
    *(uint8_t*)0x7fff001fed3a = t402;
    *(uint8_t*)0x7fff001fed39 = t403;
    *(uint64_t*)0x7fff001fed38 = v3026;

    // 0x14195f374: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t404;
    *(uint8_t*)0x7fff001fedce = t405;
    *(uint8_t*)0x7fff001fedcd = t406;
    *(uint8_t*)0x7fff001fedcc = t407;
    *(uint8_t*)0x7fff001fedcb = t408;
    *(uint8_t*)0x7fff001fedca = t409;
    *(uint8_t*)0x7fff001fedc9 = t410;
    *(uint64_t*)0x7fff001fedc8 = v3039;

    // 0x14195f380: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t411;
    *(uint8_t*)0x7fff001fee06 = t412;
    *(uint8_t*)0x7fff001fee05 = t413;
    *(uint8_t*)0x7fff001fee04 = t414;
    *(uint8_t*)0x7fff001fee03 = t415;
    *(uint8_t*)0x7fff001fee02 = t416;
    *(uint8_t*)0x7fff001fee01 = t417;
    *(uint64_t*)0x7fff001fee00 = v3052;

    // 0x14195f4be: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3065;

    // 0x14195f4c5: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x3;

    // 0x14195f4cf: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195f527: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x7e;

    // 0x14195f536: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3624;

    // 0x14195f54e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcda706fe7018a579;

    // 0x14195f551: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14195f562: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcda706fe7018a57a;

    // 0x14195f576: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x197292b2699282a;

    // 0x14195f587: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x197292b26992829;

    // 0x14195f58d: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14195f5ba: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2972;

    // 0x14195f5d7: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3595;

    // 0x14195f5f0: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = v1039;
    *(uint8_t*)0x7fff001fed36 = v1037;
    *(uint8_t*)0x7fff001fed35 = v1035;
    *(uint8_t*)0x7fff001fed34 = v1033;
    *(uint8_t*)0x7fff001fed33 = v1031;
    *(uint8_t*)0x7fff001fed32 = v1029;
    *(uint8_t*)0x7fff001fed31 = v1027;
    *(uint64_t*)0x7fff001fed30 = v3839;

    // 0x14195f655: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x67;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x3e;
    *(uint8_t*)0x7fff001fedac = 0x36;
    *(uint8_t*)0x7fff001fedab = 0x4c;
    *(uint8_t*)0x7fff001fedaa = 0xb3;
    *(uint8_t*)0x7fff001feda9 = 0xd8;
    *(uint64_t*)0x7fff001feda8 = v2870;

    // 0x14195f72f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t418;
    *(uint8_t*)0x7fff001fed5e = t419;
    *(uint8_t*)0x7fff001fed5d = t420;
    *(uint8_t*)0x7fff001fed5c = t421;
    *(uint8_t*)0x7fff001fed5b = t422;
    *(uint8_t*)0x7fff001fed5a = t423;
    *(uint8_t*)0x7fff001fed59 = t424;
    *(uint64_t*)0x7fff001fed58 = v4196;

    // 0x14195f80d: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t425;
    *(uint8_t*)0x7fff001fed46 = t426;
    *(uint8_t*)0x7fff001fed45 = t427;
    *(uint8_t*)0x7fff001fed44 = t428;
    *(uint8_t*)0x7fff001fed43 = t429;
    *(uint8_t*)0x7fff001fed42 = t430;
    *(uint8_t*)0x7fff001fed41 = t431;
    *(uint64_t*)0x7fff001fed40 = v4453;

    // 0x14195f863: cmp r15, rcx
    *(bytes<0>*)<sym> = t432;

    // 0x14195f86e: and ecx, edi
    *(bytes<0>*)<sym> = t433;

    // 0x14195f873: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t434;
    *(uint8_t*)0x7fff001fed8e = t435;
    *(uint8_t*)0x7fff001fed8d = t436;
    *(uint8_t*)0x7fff001fed8c = t437;
    *(uint8_t*)0x7fff001fed8b = t438;
    *(uint8_t*)0x7fff001fed8a = t439;
    *(uint8_t*)0x7fff001fed89 = t440;
    *(uint64_t*)0x7fff001fed88 = v4570;

    // 0x14195f8ad: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x14195f93a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4796;

    // 0x14195f952: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t441;
    *(uint8_t*)0x7fff001fed66 = t442;
    *(uint8_t*)0x7fff001fed65 = t443;
    *(uint8_t*)0x7fff001fed64 = t444;
    *(uint8_t*)0x7fff001fed63 = t445;
    *(uint8_t*)0x7fff001fed62 = t446;
    *(uint8_t*)0x7fff001fed61 = t447;
    *(uint64_t*)0x7fff001fed60 = v4828;

    // 0x14195f99f: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t448;
    *(uint8_t*)0x7fff001fed76 = t449;
    *(uint8_t*)0x7fff001fed75 = t450;
    *(uint8_t*)0x7fff001fed74 = t451;
    *(uint8_t*)0x7fff001fed73 = t452;
    *(uint8_t*)0x7fff001fed72 = t453;
    *(uint8_t*)0x7fff001fed71 = t454;
    *(uint64_t*)0x7fff001fed70 = v4922;

    // 0x14195f9cf: movzx ecx, r10b
    *(bytes<0>*)<sym> = t455;
    *(bytes<0>*)<sym> = t456;

    // 0x14195f9d3: and r13d, ecx
    *(bytes<0>*)<sym> = t457;

    // 0x14195f9e0: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t458;
    *(uint8_t*)0x7fff001fed56 = t459;
    *(uint8_t*)0x7fff001fed55 = t460;
    *(uint8_t*)0x7fff001fed54 = t461;
    *(uint8_t*)0x7fff001fed53 = t462;
    *(uint8_t*)0x7fff001fed52 = t463;
    *(uint8_t*)0x7fff001fed51 = t464;
    *(uint64_t*)0x7fff001fed50 = v5005;

    // 0x14195fa01: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t465;
    *(uint8_t*)0x7fff001fed6e = t466;
    *(uint8_t*)0x7fff001fed6d = t467;
    *(uint8_t*)0x7fff001fed6c = t468;
    *(uint8_t*)0x7fff001fed6b = t469;
    *(uint8_t*)0x7fff001fed6a = t470;
    *(uint8_t*)0x7fff001fed69 = t471;
    *(uint64_t*)0x7fff001fed68 = v4987;

    // 0x14195facd: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5280;

    // 0x14195fb18: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xf27e10031237245;

    // 0x14195fb5e: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x58;
    *(uint8_t*)0x7fff001fed96 = 0x87;
    *(uint8_t*)0x7fff001fed95 = 0xce;
    *(uint8_t*)0x7fff001fed94 = 0xc3;
    *(uint8_t*)0x7fff001fed93 = 0xd3;
    *(uint8_t*)0x7fff001fed92 = 0x77;
    *(uint8_t*)0x7fff001fed91 = 0x28;
    *(uint64_t*)0x7fff001fed90 = v5447;

    // 0x14195fbd9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5603;

    // 0x14195fbe4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t472;
    *(uint8_t*)0x7fff001fee1e = t473;
    *(uint8_t*)0x7fff001fee1d = t474;
    *(uint8_t*)0x7fff001fee1c = t475;
    *(uint8_t*)0x7fff001fee1b = t476;
    *(uint8_t*)0x7fff001fee1a = t477;
    *(uint8_t*)0x7fff001fee19 = t478;
    *(uint64_t*)0x7fff001fee18 = v5620;

    // 0x14195fbf1: mov r14d, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x14195fbf4: and r14d, edx
    *(bytes<0>*)<sym> = t480;

    // 0x14195fbfd: mov eax, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x14195fc00: and eax, r15d
    *(bytes<0>*)<sym> = t481;

    // 0x14195fc03: add eax, eax
    *(bytes<0>*)<sym> = t482;

    // 0x14195fc05: add r15d, r11d
    *(bytes<0>*)<sym> = t483;

    // 0x14195fc08: and r15d, edx
    *(bytes<0>*)<sym> = t484;

    // 0x14195fc0b: neg eax
    *(bytes<0>*)<sym> = t485;

    // 0x14195fc0d: add eax, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x14195fc10: add eax, 0x1f394648
    *(bytes<0>*)<sym> = t487;

    // 0x14195fc15: and eax, edx
    *(bytes<0>*)<sym> = t488;

    // 0x14195fc1e: mov edi, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x14195fc20: and edi, edx
    *(bytes<0>*)<sym> = t490;

    // 0x14195fc29: and r10d, 0x38576234
    *(bytes<0>*)<sym> = t491;

    // 0x14195fc33: cmp eax, r15d
    *(bytes<0>*)<sym> = t492;

    // 0x14195fc3a: cmp r15d, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x14195fc3d: adc ecx, 0x1c2bb11a
    *(bytes<0>*)<sym> = t494;

    // 0x14195fc46: sub r14d, r10d
    *(bytes<0>*)<sym> = t495;

    // 0x14195fc49: sub r14d, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x14195fc56: and r15d, edx
    *(bytes<0>*)<sym> = t497;

    // 0x14195fc59: and ecx, edx
    *(bytes<0>*)<sym> = t498;

    // 0x14195fc6d: cmp r15d, ecx
    *(bytes<0>*)<sym> = t499;

    // 0x14195fc74: or r10d, r8d
    *(bytes<0>*)<sym> = t500;

    // 0x14195fc77: neg r10d
    *(bytes<0>*)<sym> = t501;

    // 0x14195fc7a: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t502;

    // 0x14195fc8e: cmp ecx, edi
    *(bytes<0>*)<sym> = t503;

    // 0x14195fca4: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = t504;
    *(uint8_t*)0x7fff001ff00e = t505;
    *(uint8_t*)0x7fff001ff00d = t506;
    *(uint8_t*)0x7fff001ff00c = t507;
    *(uint8_t*)0x7fff001ff00b = t508;
    *(uint8_t*)0x7fff001ff00a = t509;
    *(uint8_t*)0x7fff001ff009 = t510;
    *(uint64_t*)0x7fff001ff008 = v5951;

    // 0x14195fcbb: movzx eax, dl
    *(bytes<0>*)<sym> = t511;
    *(bytes<0>*)<sym> = t512;

    // 0x14195fcf1: mov ecx, r11d
    *(bytes<0>*)<sym> = t479;

    // 0x14195fcf4: and ecx, 0x9d2c36fb
    *(bytes<0>*)<sym> = t513;

    // 0x14195fd29: and r11d, 0x731f7d0b
    *(bytes<0>*)<sym> = t514;

    // 0x14195fd30: cmp rdi, rsi
    *(bytes<0>*)<sym> = t515;

    // 0x14195fd33: adc r8d, 0
    *(bytes<0>*)<sym> = t516;

    // 0x14195fd3a: cmp rdi, rdx
    *(bytes<0>*)<sym> = t517;

    // 0x14195fd3d: sbb r8d, r11d
    *(bytes<0>*)<sym> = t518;

    // 0x14195fd40: add r8d, 0x798fbe85
    *(bytes<0>*)<sym> = t519;

    // 0x14195fd88: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5394;

    // 0x14195fdb4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t520;
    *(uint8_t*)0x7fff001fee16 = t521;
    *(uint8_t*)0x7fff001fee15 = t522;
    *(uint8_t*)0x7fff001fee14 = t523;
    *(uint8_t*)0x7fff001fee13 = t524;
    *(uint8_t*)0x7fff001fee12 = t525;
    *(uint8_t*)0x7fff001fee11 = t526;
    *(uint64_t*)0x7fff001fee10 = v6347;

    // 0x14195fdc6: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6378;

    // 0x14195fde9: movzx ecx, cl
    *(bytes<0>*)<sym> = t527;
    *(bytes<0>*)<sym> = t528;

    // 0x14195fdec: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t529;
    *(uint8_t*)0x7fff001fee26 = t530;
    *(uint8_t*)0x7fff001fee25 = t531;
    *(uint8_t*)0x7fff001fee24 = t532;
    *(uint8_t*)0x7fff001fee23 = t533;
    *(uint8_t*)0x7fff001fee22 = t534;
    *(uint8_t*)0x7fff001fee21 = t535;
    *(uint64_t*)0x7fff001fee20 = v6434;

    // 0x14195fe10: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5537;

    // 0x14195fe28: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t536;
    *(uint8_t*)0x7fff001fee0e = t537;
    *(uint8_t*)0x7fff001fee0d = t538;
    *(uint8_t*)0x7fff001fee0c = t539;
    *(uint8_t*)0x7fff001fee0b = t540;
    *(uint8_t*)0x7fff001fee0a = t541;
    *(uint8_t*)0x7fff001fee09 = t542;
    *(uint64_t*)0x7fff001fee08 = v6531;

    // 0x14195fe52: or eax, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x14195fe55: lea edi, [r11 + r13]
    *(bytes<0>*)<sym> = t543;

    // 0x14195fe5e: mov eax, r13d
    *(bytes<0>*)<sym> = t543;

    // 0x14195fe66: and eax, ecx
    *(bytes<0>*)<sym> = t544;

    // 0x14195fe68: and r14d, ecx
    *(bytes<0>*)<sym> = t545;

    // 0x14195fe81: mov r15d, edx
    *(bytes<0>*)<sym> = t546;

    // 0x14195fe84: and r15d, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x14195fe87: lea r12d, [rcx + rdx]
    *(bytes<0>*)<sym> = t546;

    // 0x14195fe8b: or edx, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x14195fe90: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195fe99: cmp edi, r14d
    *(bytes<0>*)<sym> = t548;

    // 0x14195fea5: and esi, r9d
    *(bytes<0>*)<sym> = t549;

    // 0x14195feab: sub r12d, ebx
    *(bytes<0>*)<sym> = t550;

    // 0x14195feae: and r9d, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x14195fec3: or r12d, r13d
    *(bytes<0>*)<sym> = t552;

    // 0x14195fec8: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195fed4: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195fee6: cmp r9d, esi
    *(bytes<0>*)<sym> = t553;

    // 0x14195fef4: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t554;
    *(uint8_t*)0x7fff001fee46 = t555;
    *(uint8_t*)0x7fff001fee45 = t556;
    *(uint8_t*)0x7fff001fee44 = t557;
    *(uint8_t*)0x7fff001fee43 = t558;
    *(uint8_t*)0x7fff001fee42 = t559;
    *(uint8_t*)0x7fff001fee41 = t560;
    *(uint64_t*)0x7fff001fee40 = v6861;

    // 0x14195fefb: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t561;
    *(uint8_t*)0x7fff001fee4e = t562;
    *(uint8_t*)0x7fff001fee4d = t563;
    *(uint8_t*)0x7fff001fee4c = t564;
    *(uint8_t*)0x7fff001fee4b = t565;
    *(uint8_t*)0x7fff001fee4a = t566;
    *(uint8_t*)0x7fff001fee49 = t567;
    *(uint64_t*)0x7fff001fee48 = v6874;

    // 0x14195ff03: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t568;
    *(uint8_t*)0x7fff001fee76 = t569;
    *(uint8_t*)0x7fff001fee75 = t570;
    *(uint8_t*)0x7fff001fee74 = t571;
    *(uint8_t*)0x7fff001fee73 = t572;
    *(uint8_t*)0x7fff001fee72 = t573;
    *(uint8_t*)0x7fff001fee71 = t574;
    *(uint64_t*)0x7fff001fee70 = v6887;

    // 0x14195ff07: mov qword ptr [rcx + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t575;
    *(uint8_t*)0x7fff001fee96 = t576;
    *(uint8_t*)0x7fff001fee95 = t577;
    *(uint8_t*)0x7fff001fee94 = t578;
    *(uint8_t*)0x7fff001fee93 = t579;
    *(uint8_t*)0x7fff001fee92 = t580;
    *(uint8_t*)0x7fff001fee91 = t581;
    *(uint64_t*)0x7fff001fee90 = v6571;

    // 0x14195ff0e: add edx, ebx
    *(bytes<0>*)<sym> = t582;

    // 0x14195ff10: neg edx
    *(bytes<0>*)<sym> = t583;

    // 0x14195ff14: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t584;

    // 0x14195ff1d: and ecx, ebx
    *(bytes<0>*)<sym> = t585;

    // 0x14195ff1f: or ecx, eax
    *(bytes<0>*)<sym> = t586;

    // 0x14195ff21: add ecx, r12d
    *(bytes<0>*)<sym> = t587;

    // 0x14195ff24: add r11d, r13d
    *(bytes<0>*)<sym> = t552;

    // 0x14195ff2a: sub r11d, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x14195ff41: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t589;
    *(uint8_t*)0x7fff001fedd6 = t590;
    *(uint8_t*)0x7fff001fedd5 = t591;
    *(uint8_t*)0x7fff001fedd4 = t592;
    *(uint8_t*)0x7fff001fedd3 = t593;
    *(uint8_t*)0x7fff001fedd2 = t594;
    *(uint8_t*)0x7fff001fedd1 = t595;
    *(uint64_t*)0x7fff001fedd0 = v7014;

    // 0x14195ff6f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t596;
    *(uint8_t*)0x7fff001fee0e = t597;
    *(uint8_t*)0x7fff001fee0d = t598;
    *(uint8_t*)0x7fff001fee0c = t599;
    *(uint8_t*)0x7fff001fee0b = t600;
    *(uint8_t*)0x7fff001fee0a = t601;
    *(uint8_t*)0x7fff001fee09 = t602;
    *(uint64_t*)0x7fff001fee08 = v7050;

    // 0x14195ffbb: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t603;
    *(uint8_t*)0x7fff001fedde = t604;
    *(uint8_t*)0x7fff001feddd = t605;
    *(uint8_t*)0x7fff001feddc = t606;
    *(uint8_t*)0x7fff001feddb = t607;
    *(uint8_t*)0x7fff001fedda = t608;
    *(uint8_t*)0x7fff001fedd9 = t609;
    *(uint64_t*)0x7fff001fedd8 = v7129;

    // 0x14195ffcc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t610;
    *(uint8_t*)0x7fff001fee06 = t611;
    *(uint8_t*)0x7fff001fee05 = t612;
    *(uint8_t*)0x7fff001fee04 = t613;
    *(uint8_t*)0x7fff001fee03 = t614;
    *(uint8_t*)0x7fff001fee02 = t615;
    *(uint8_t*)0x7fff001fee01 = t616;
    *(uint64_t*)0x7fff001fee00 = v7158;

    // 0x14196001e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t617;
    *(uint8_t*)0x7fff001fee16 = t618;
    *(uint8_t*)0x7fff001fee15 = t619;
    *(uint8_t*)0x7fff001fee14 = t620;
    *(uint8_t*)0x7fff001fee13 = t621;
    *(uint8_t*)0x7fff001fee12 = t622;
    *(uint8_t*)0x7fff001fee11 = t623;
    *(uint64_t*)0x7fff001fee10 = v7256;

    // 0x141960036: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7289;

    // 0x14196007a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7359;

    // 0x1419600ab: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7436;

    // 0x1419600c7: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7473;

    // 0x1419600f9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7562;

    // 0x14196014b: mov qword ptr [r8 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t624;
    *(uint8_t*)0x7fff001fef2e = t625;
    *(uint8_t*)0x7fff001fef2d = t626;
    *(uint8_t*)0x7fff001fef2c = t627;
    *(uint8_t*)0x7fff001fef2b = t628;
    *(uint8_t*)0x7fff001fef2a = t629;
    *(uint8_t*)0x7fff001fef29 = t630;
    *(uint64_t*)0x7fff001fef28 = v7641;

    // 0x14196015c: mov qword ptr [r8 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t631;
    *(uint8_t*)0x7fff001fef46 = t632;
    *(uint8_t*)0x7fff001fef45 = t633;
    *(uint8_t*)0x7fff001fef44 = t634;
    *(uint8_t*)0x7fff001fef43 = t635;
    *(uint8_t*)0x7fff001fef42 = t636;
    *(uint8_t*)0x7fff001fef41 = t637;
    *(uint64_t*)0x7fff001fef40 = v7678;

    // 0x141960174: mov qword ptr [r8 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t638;
    *(uint8_t*)0x7fff001fef66 = t639;
    *(uint8_t*)0x7fff001fef65 = t640;
    *(uint8_t*)0x7fff001fef64 = t641;
    *(uint8_t*)0x7fff001fef63 = t642;
    *(uint8_t*)0x7fff001fef62 = t643;
    *(uint8_t*)0x7fff001fef61 = t644;
    *(uint64_t*)0x7fff001fef60 = v7711;

    // 0x141960189: mov qword ptr [r8 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t645;
    *(uint8_t*)0x7fff001fef9e = t646;
    *(uint8_t*)0x7fff001fef9d = t647;
    *(uint8_t*)0x7fff001fef9c = t648;
    *(uint8_t*)0x7fff001fef9b = t649;
    *(uint8_t*)0x7fff001fef9a = t650;
    *(uint8_t*)0x7fff001fef99 = t651;
    *(uint64_t*)0x7fff001fef98 = v7744;

    // 0x1419601a8: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t652;
    *(uint8_t*)0x7fff001fefb6 = t653;
    *(uint8_t*)0x7fff001fefb5 = t654;
    *(uint8_t*)0x7fff001fefb4 = t655;
    *(uint8_t*)0x7fff001fefb3 = t656;
    *(uint8_t*)0x7fff001fefb2 = t657;
    *(uint8_t*)0x7fff001fefb1 = t658;
    *(uint64_t*)0x7fff001fefb0 = v7789;

    // 0x1419601bf: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t659;
    *(uint8_t*)0x7fff001fefde = t660;
    *(uint8_t*)0x7fff001fefdd = t661;
    *(uint8_t*)0x7fff001fefdc = t662;
    *(uint8_t*)0x7fff001fefdb = t663;
    *(uint8_t*)0x7fff001fefda = t664;
    *(uint8_t*)0x7fff001fefd9 = t665;
    *(uint64_t*)0x7fff001fefd8 = v7818;

    // 0x1419601e1: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x95;
    *(uint8_t*)0x7fff001fefe6 = 0xb4;
    *(uint8_t*)0x7fff001fefe5 = 0x4a;
    *(uint8_t*)0x7fff001fefe4 = 0x51;
    *(uint8_t*)0x7fff001fefe3 = 0xf0;
    *(uint8_t*)0x7fff001fefe2 = 0xa8;
    *(uint8_t*)0x7fff001fefe1 = 0x59;
    *(uint64_t*)0x7fff001fefe0 = v7857;

    // 0x1403a15b2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x15;
    *(uint64_t*)0x7fff001fee38 = 0x1403a15b7;

    // 0x1403a15bf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1403a15c3;

    // 0x45ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
