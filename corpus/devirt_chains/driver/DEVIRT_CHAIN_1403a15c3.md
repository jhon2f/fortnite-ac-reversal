# Devirtualized pseudocode — chain driver_1403a15c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a15c3` |
| seed | `0x1130bd5e78a6861a` |
| insns_emulated | `3402` |
| expected_insns | `989` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xbeecab46ccdceb88` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 5874 |
| stmts after lifting | 2262 |
| constant-only writes before fold | 1097 |
| constant-only writes after fold  | 1097 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 538 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 4.36 |

## Final register state (meta.final_regs)

```
   rax = 0x7bd9150c5abd0462
   rcx = 0x5a0786ca7c9deb47
   rdx = 0xbeecab46ccdcd960
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xbeecab46ccdceb8a
```

## CSE common sub-expressions

```
    t1 = (v4219 ^ v4215)
    t2 = (v4221 * v4215)
    t3 = (v4232 >> 0x3c)
    t4 = (v4241 >> 0x20)
    t5 = (v4243 >> (zext<64>(extract<7:0>(v4234)) & 0x3f))
    t6 = (v4259 ^ v4257)
    t7 = (v4261 * v4257)
    t8 = (v4272 >> 0x3c)
    t9 = (v4281 >> 0x20)
   t10 = (v4283 >> (zext<64>(extract<7:0>(v4274)) & 0x3f))
   t11 = (v4250 ^ v4228)
   t12 = (v4297 * v4215)
   t13 = (v4290 ^ v4268)
   t14 = (v4308 * v4257)
   t15 = (v4321 ^ v4319)
   t16 = (v4323 * v4319)
   t17 = (v4334 >> 0x3c)
   t18 = (v4343 >> 0x20)
   t19 = (v4345 >> (zext<64>(extract<7:0>(v4336)) & 0x3f))
   t20 = (v4352 ^ v4330)
   t21 = (v4359 * v4319)
   t22 = (v4366 ^ v4315)
   t23 = (v4379 ^ v4377)
   t24 = (v4381 * v4377)
   t25 = (v4392 >> 0x3c)
   t26 = (v4401 >> 0x20)
   t27 = (v4403 >> (zext<64>(extract<7:0>(v4394)) & 0x3f))
   t28 = (v4417 ^ v4370)
   t29 = (v4410 ^ v4388)
   t30 = (v4426 * v4377)
   t31 = (v4433 ^ v4315)
   t32 = (v4444 ^ v4437)
   t33 = (v4304 ^ v4315)
   t34 = (v4471 + v4453)
   t35 = (v4446 | v4419)
   t36 = concat(0x0, ((v4493 == 1) ? 0x1 : 0x0))
   t37 = (v4499 ^ v4497)
   t38 = (v4501 * v4497)
   t39 = (v4512 >> 0x3c)
   t40 = (v4521 >> 0x20)
   t41 = (v4523 >> (zext<64>(extract<7:0>(v4514)) & 0x3f))
   t42 = (v4530 ^ v4508)
   t43 = (v4537 * v4497)
   t44 = (v4544 ^ v4315)
   t45 = concat(0x0, ((v4563 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4569)
   t47 = (v4594 ^ v4590)
   t48 = (v4596 * v4590)
   t49 = (v4607 >> 0x3c)
   t50 = (v4616 >> 0x20)
   t51 = (v4618 >> (zext<64>(extract<7:0>(v4609)) & 0x3f))
   t52 = (v4645 ^ v4632)
   t53 = (v4647 * v4632)
   t54 = (v4658 >> 0x3c)
   t55 = (v4667 >> 0x20)
   t56 = (v4669 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t57 = (v4625 ^ v4603)
   t58 = (v4683 * v4590)
   t59 = (v4676 ^ v4654)
   t60 = (v4694 * v4632)
   t61 = (v4690 ^ v4701)
   t62 = (v4712 ^ v4705)
   t63 = (v4723 ^ v4721)
   t64 = (v4725 * v4721)
   t65 = (v4736 >> 0x3c)
   t66 = (v4745 >> 0x20)
   t67 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
   t68 = (v4754 ^ v4732)
   t69 = (v4761 * v4721)
   t70 = (v4768 ^ v4701)
   t71 = (v4779 ^ v4772)
   t72 = (v4473 * v4577)
   t73 = (v4814 - v4788)
   t74 = (v4781 | v4714)
   t75 = concat(extract<63:8>(v4714), ((v4833 == 1) ? 0x1 : 0x0))
   t76 = (v4850 ^ v4848)
   t77 = (v4852 * v4848)
   t78 = (v4863 >> 0x3c)
   t79 = (v4872 >> 0x20)
   t80 = (v4874 >> (zext<64>(extract<7:0>(v4865)) & 0x3f))
   t81 = (v4881 ^ v4859)
   t82 = (v4888 * v4848)
   t83 = concat(0x0, (0x1 & ((v4833 == 1) ? 0x1 : 0x0)))
   t84 = (v4895 ^ v4701)
   t85 = (v4913 ^ v4906)
   t86 = concat(0x0, ((v4927 == 1) ? 0x1 : 0x0))
   t87 = (v4944 ^ v4942)
   t88 = (v4946 * v4942)
   t89 = (v4957 >> 0x3c)
   t90 = (v4966 >> 0x20)
   t91 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t92 = zext<?>(v4983)
   t93 = zext<?>(v4986)
   t94 = (v4975 ^ v4953)
   t95 = (v4994 * v4942)
   t96 = (v5001 ^ v4701)
   t97 = (v4824 + v4788)
   t98 = (v5031 - v5023)
   t99 = (v5041 + v5033)
  t100 = (v5043 * v4987)
  t101 = (v5051 + v5023)
  t102 = (v5270 - v5066)
  t103 = (v5465 - v5066)
  t104 = (v5467 - v5293)
  t105 = (v5483 + v5475)
  t106 = (v5066 + v5293)
  t107 = (v5527 - v5519)
  t108 = (v5551 - v5543)
  t109 = (v5066 + v2792)
  t110 = (v5561 + v5293)
  t111 = (v5593 + v5585)
  t112 = zext<?>(v5643)
  t113 = zext<?>(v5646)
  t114 = zext<?>(v5656)
  t115 = zext<?>(v5659)
  t116 = zext<?>(v5667)
  t117 = zext<?>(v5676)
  t118 = zext<?>(v5685)
  t119 = zext<?>(v5693)
  t120 = zext<?>(v5702)
  t121 = zext<?>(v5711)
  t122 = zext<?>(v5720)
  t123 = (v5728 >> 0x1e)
  t124 = zext<?>(v5737)
  t125 = zext<?>(v5740)
  t126 = (v5748 >> 0x1d)
  t127 = zext<?>(v5757)
  t128 = concat(0x0, (((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5790)
  t130 = zext<?>(v5801)
  t131 = zext<?>(v5810)
  t132 = (v5811 << 0x1e)
  t133 = (v5721 | v5821)
  t134 = zext<?>(v5835)
  t135 = zext<?>(v5843)
  t136 = (v5851 >> 0x3c)
  t137 = (v5860 >> 0x3b)
  t138 = concat(extract<63:8>(v5862), (extract<7:0>(v5862) & 0x8))
  t139 = concat(extract<63:8>(v5836), (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v5886)
  t141 = zext<?>(v5894)
  t142 = concat(extract<63:8>(v5895), ((v5908 == 1) ? 0x1 : 0x0))
  t143 = concat(0x0, ((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, (((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)))
  t145 = concat(0x0, ((((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5862) & 0x8)))
  t146 = concat(extract<63:8>(v5853), (extract<7:0>(v5853) + zext<?>(v5935)))
  t147 = concat(extract<63:8>(v5853), ((extract<7:0>(v5853) + zext<?>(v5935)) - ((((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5862) & 0x8))))
  t148 = (v5972 & v5828)
  t149 = concat(extract<63:8>(v5853), (((extract<7:0>(v5853) + zext<?>(v5935)) - ((((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5862) & 0x8))) + 0x4))
  t150 = zext<?>(v5990)
  t151 = (v5991 << 0x3c)
  t152 = (v5974 | v5993)
  t153 = (v6016 - v6000)
  t154 = (v6032 + v6024)
  t155 = (v4987 | v4796)
  t156 = (v6034 * v6042)
  t157 = (v6049 + v6000)
  t158 = zext<?>(v6061)
  t159 = zext<?>(v6064)
  t160 = (v6065 + v6065)
  t161 = (v5641 + v6080)
  t162 = (v6082 - v6072)
  t163 = (v6084 & v6094)
  t164 = (v6103 >> 0x21)
  t165 = (v5641 >> 0x20)
  t166 = zext<?>(v6119)
  t167 = zext<?>(v6135)
  t168 = (v6086 & v6094)
  t169 = zext<?>(v6159)
  t170 = zext<?>(v6168)
  t171 = (v6169 << 0x21)
  t172 = (v6144 - v6053)
  t173 = (v6184 + v6177)
  t174 = (v6206 - v6053)
  t175 = -(v6053)
  t176 = (v6053 + v6202)
  t177 = (v6260 - v6202)
  t178 = (v6244 - v6202)
  t179 = (v6366 - v6368)
  t180 = (v6407 | v4828)
  t181 = concat(extract<63:8>(v6409), ((v6414 == 0) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v6409), (((v6414 == 0) ? 0x1 : 0x0) & 0x94))
  t183 = zext<?>(v6433)
  t184 = (v6447 | v6434)
  t185 = (v6449 * v6370)
  t186 = (v6462 - v6460)
  t187 = (v6464 - v6456)
  t188 = (v6370 - v6456)
  t189 = (v6456 + v6460)
  t190 = (v6559 * v6561)
  t191 = zext<?>(v6583)
  t192 = zext<?>(v6591)
  t193 = zext<?>(v6604)
  t194 = zext<?>(v6609)
  t195 = zext<?>(v6617)
  t196 = (v6643 >> 0x1b)
  t197 = zext<?>(v6652)
  t198 = zext<?>(v6655)
  t199 = zext<?>(v6663)
  t200 = zext<?>(v6666)
  t201 = concat(0x0, (((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v6718)
  t203 = zext<?>(v6734)
  t204 = zext<?>(v6743)
  t205 = (v6735 << 0x1b)
  t206 = (v6581 >> 0x36)
  t207 = zext<?>(v6781)
  t208 = concat(0x0, (((~(v6853) & ~(v6857)) == 1) ? 0x1 : 0x0))
  t209 = zext<?>(v6913)
  t210 = zext<?>(v6922)
  t211 = concat(0x0, ((v6943 == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v6947)
  t213 = zext<?>(v6955)
  t214 = zext<?>(v6963)
  t215 = zext<?>(v6972)
  t216 = zext<?>(v6989)
  t217 = (v6998 & v6758)
  t218 = (v6990 << 0x36)
  t219 = (v7000 | v7007)
  t220 = (v7032 * v4570)
  t221 = (v7038 + v7034)
  t222 = (v7116 | v7114)
  t223 = (v7118 * v7106)
  t224 = (v7085 + v7125)
  t225 = (v7148 - v7129)
  t226 = (v7150 + v7092)
  t227 = (v7189 - v7187)
  t228 = (v7199 + v7191)
  t229 = (v7201 * v7209)
  t230 = (v7187 + v2792)
  t231 = (v7215 + v7211)
  t232 = (v7076 | v7209)
  t233 = (v7034 - v7054)
  t234 = (v7246 + v7238)
  t235 = (v7248 * v7209)
  t236 = (v7238 - v7256)
  t237 = (v7279 + v7271)
  t238 = concat(extract<63:8>(v7209), 0x0)
  t239 = concat(extract<63:8>(v7209), 0x94)
  t240 = (v7333 - v7223)
  t241 = (v7271 - v7289)
  t242 = (v7347 + v7355)
  t243 = (v7378 - v7125)
  t244 = (v7463 + v7455)
  t245 = (v7488 + v7355)
  t246 = (v7577 - v7394)
  t247 = (v7616 - v7618)
  t248 = (v7637 + v7618)
  t249 = (v7537 * v7699)
  t250 = (v7730 - v7618)
  t251 = (v7740 + v7618)
  t252 = (v7779 + v7771)
  t253 = (v7808 + v7394)
  t254 = (v7876 * v4570)
  t255 = (v7878 + v2972)
  t256 = (v7882 + v7050)
  t257 = (v7890 + v7256)
  t258 = (v7898 + v7289)
  t259 = (v7938 + v7930)
  t260 = (v7940 + v5620)
  t261 = (v8098 * v8096)
  t262 = (v8104 >> 0x20)
  t263 = (v8113 >> 0x3c)
  t264 = (v8106 >> (zext<64>(extract<7:0>(v8115)) & 0x3f))
  t265 = (v8122 ^ v8100)
  t266 = (v8129 * v8096)
  t267 = (v8136 ^ v8094)
  t268 = concat(extract<63:8>(v8034), vip_ctx_208)
  t269 = (v8151 * v8140)
  t270 = (v8157 ^ v8094)
  t271 = (v8159 ^ v8153)
  t272 = (v8173 * v8140)
  t273 = (v8179 - v8175)
  t274 = extract<63:56>(v2048)
  t275 = extract<55:48>(v2048)
  t276 = extract<47:40>(v2048)
  t277 = extract<39:32>(v2048)
  t278 = extract<31:24>(v2048)
  t279 = extract<23:16>(v2048)
  t280 = extract<15:8>(v2048)
  t281 = extract<63:56>(v2050)
  t282 = extract<55:48>(v2050)
  t283 = extract<47:40>(v2050)
  t284 = extract<39:32>(v2050)
  t285 = extract<31:24>(v2050)
  t286 = extract<23:16>(v2050)
  t287 = extract<15:8>(v2050)
  t288 = extract<63:56>(v2054)
  t289 = extract<55:48>(v2054)
  t290 = extract<47:40>(v2054)
  t291 = extract<39:32>(v2054)
  t292 = extract<31:24>(v2054)
  t293 = extract<23:16>(v2054)
  t294 = extract<15:8>(v2054)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2056)
  t303 = extract<55:48>(v2056)
  t304 = extract<47:40>(v2056)
  t305 = extract<39:32>(v2056)
  t306 = extract<31:24>(v2056)
  t307 = extract<23:16>(v2056)
  t308 = extract<15:8>(v2056)
  t309 = extract<63:56>(v2051)
  t310 = extract<55:48>(v2051)
  t311 = extract<47:40>(v2051)
  t312 = extract<39:32>(v2051)
  t313 = extract<31:24>(v2051)
  t314 = extract<23:16>(v2051)
  t315 = extract<15:8>(v2051)
  t316 = extract<63:56>(v2053)
  t317 = extract<55:48>(v2053)
  t318 = extract<47:40>(v2053)
  t319 = extract<39:32>(v2053)
  t320 = extract<31:24>(v2053)
  t321 = extract<23:16>(v2053)
  t322 = extract<15:8>(v2053)
  t323 = extract<63:56>(v2055)
  t324 = extract<55:48>(v2055)
  t325 = extract<47:40>(v2055)
  t326 = extract<39:32>(v2055)
  t327 = extract<31:24>(v2055)
  t328 = extract<23:16>(v2055)
  t329 = extract<15:8>(v2055)
  t330 = extract<63:56>(v2057)
  t331 = extract<55:48>(v2057)
  t332 = extract<47:40>(v2057)
  t333 = extract<39:32>(v2057)
  t334 = extract<31:24>(v2057)
  t335 = extract<23:16>(v2057)
  t336 = extract<15:8>(v2057)
  t337 = extract<63:56>(v2403)
  t338 = extract<55:48>(v2403)
  t339 = extract<47:40>(v2403)
  t340 = extract<39:32>(v2403)
  t341 = extract<31:24>(v2403)
  t342 = extract<23:16>(v2403)
  t343 = extract<15:8>(v2403)
  t344 = extract<63:56>(v2059)
  t345 = extract<55:48>(v2059)
  t346 = extract<47:40>(v2059)
  t347 = extract<39:32>(v2059)
  t348 = extract<31:24>(v2059)
  t349 = extract<23:16>(v2059)
  t350 = extract<15:8>(v2059)
  t351 = extract<63:56>(v2049)
  t352 = extract<55:48>(v2049)
  t353 = extract<47:40>(v2049)
  t354 = extract<39:32>(v2049)
  t355 = extract<31:24>(v2049)
  t356 = extract<23:16>(v2049)
  t357 = extract<15:8>(v2049)
  t358 = extract<63:56>(v2805)
  t359 = extract<55:48>(v2805)
  t360 = extract<47:40>(v2805)
  t361 = extract<39:32>(v2805)
  t362 = extract<31:24>(v2805)
  t363 = extract<23:16>(v2805)
  t364 = extract<15:8>(v2805)
  t365 = extract<63:56>(v2818)
  t366 = extract<55:48>(v2818)
  t367 = extract<47:40>(v2818)
  t368 = extract<39:32>(v2818)
  t369 = extract<31:24>(v2818)
  t370 = extract<23:16>(v2818)
  t371 = extract<15:8>(v2818)
  t372 = extract<63:56>(v2844)
  t373 = extract<55:48>(v2844)
  t374 = extract<47:40>(v2844)
  t375 = extract<39:32>(v2844)
  t376 = extract<31:24>(v2844)
  t377 = extract<23:16>(v2844)
  t378 = extract<15:8>(v2844)
  t379 = extract<63:56>(v2955)
  t380 = extract<55:48>(v2955)
  t381 = extract<47:40>(v2955)
  t382 = extract<39:32>(v2955)
  t383 = extract<31:24>(v2955)
  t384 = extract<23:16>(v2955)
  t385 = extract<15:8>(v2955)
  t386 = extract<63:56>(v2974)
  t387 = extract<55:48>(v2974)
  t388 = extract<47:40>(v2974)
  t389 = extract<39:32>(v2974)
  t390 = extract<31:24>(v2974)
  t391 = extract<23:16>(v2974)
  t392 = extract<15:8>(v2974)
  t393 = extract<63:56>(v3000)
  t394 = extract<55:48>(v3000)
  t395 = extract<47:40>(v3000)
  t396 = extract<39:32>(v3000)
  t397 = extract<31:24>(v3000)
  t398 = extract<23:16>(v3000)
  t399 = extract<15:8>(v3000)
  t400 = extract<63:56>(v3013)
  t401 = extract<55:48>(v3013)
  t402 = extract<47:40>(v3013)
  t403 = extract<39:32>(v3013)
  t404 = extract<31:24>(v3013)
  t405 = extract<23:16>(v3013)
  t406 = extract<15:8>(v3013)
  t407 = extract<63:56>(v3026)
  t408 = extract<55:48>(v3026)
  t409 = extract<47:40>(v3026)
  t410 = extract<39:32>(v3026)
  t411 = extract<31:24>(v3026)
  t412 = extract<23:16>(v3026)
  t413 = extract<15:8>(v3026)
  t414 = extract<63:56>(v3039)
  t415 = extract<55:48>(v3039)
  t416 = extract<47:40>(v3039)
  t417 = extract<39:32>(v3039)
  t418 = extract<31:24>(v3039)
  t419 = extract<23:16>(v3039)
  t420 = extract<15:8>(v3039)
  t421 = extract<63:56>(v3052)
  t422 = extract<55:48>(v3052)
  t423 = extract<47:40>(v3052)
  t424 = extract<39:32>(v3052)
  t425 = extract<31:24>(v3052)
  t426 = extract<23:16>(v3052)
  t427 = extract<15:8>(v3052)
  t428 = extract<63:56>(v4453)
  t429 = extract<55:48>(v4453)
  t430 = extract<47:40>(v4453)
  t431 = extract<39:32>(v4453)
  t432 = extract<31:24>(v4453)
  t433 = extract<23:16>(v4453)
  t434 = extract<15:8>(v4453)
  t435 = (v4548 - v4555)
  t436 = (extract<31:0>(v4567) & extract<31:0>(v4495))
  t437 = extract<63:56>(v4570)
  t438 = extract<55:48>(v4570)
  t439 = extract<47:40>(v4570)
  t440 = extract<39:32>(v4570)
  t441 = extract<31:24>(v4569)
  t442 = extract<23:16>(v4569)
  t443 = extract<15:8>(v4569)
  t444 = extract<63:56>(v4828)
  t445 = extract<55:48>(v4828)
  t446 = extract<47:40>(v4828)
  t447 = extract<39:32>(v4828)
  t448 = extract<31:24>(v4828)
  t449 = extract<23:16>(v4828)
  t450 = extract<15:8>(v4828)
  t451 = extract<63:56>(v4922)
  t452 = extract<55:48>(v4922)
  t453 = extract<47:40>(v4922)
  t454 = extract<39:32>(v4922)
  t455 = extract<31:24>(v4922)
  t456 = extract<23:16>(v4922)
  t457 = extract<15:8>(v4922)
  t458 = (0x1 & ((v4833 == 1) ? 0x1 : 0x0))
  t459 = zext<?>(v4982)
  t460 = (extract<31:0>(v4940) & v4983)
  t461 = extract<63:56>(v5005)
  t462 = extract<55:48>(v5005)
  t463 = extract<47:40>(v5005)
  t464 = extract<39:32>(v5005)
  t465 = extract<31:24>(v5005)
  t466 = extract<23:16>(v5005)
  t467 = extract<15:8>(v5005)
  t468 = extract<63:56>(v4987)
  t469 = extract<55:48>(v4987)
  t470 = extract<47:40>(v4987)
  t471 = extract<39:32>(v4987)
  t472 = extract<31:24>(v4986)
  t473 = extract<23:16>(v4986)
  t474 = extract<15:8>(v4986)
  t475 = extract<63:56>(v5620)
  t476 = extract<55:48>(v5620)
  t477 = extract<47:40>(v5620)
  t478 = extract<39:32>(v5620)
  t479 = extract<31:24>(v5620)
  t480 = extract<23:16>(v5620)
  t481 = extract<15:8>(v5620)
  t482 = extract<31:0>(v5641)
  t483 = (v5643 & 0x3fffffff)
  t484 = (v5656 & 0x1f394648)
  t485 = (v5659 + v5659)
  t486 = (0x1f394648 + extract<31:0>(v5641))
  t487 = (v5676 & 0x3fffffff)
  t488 = -(v5667)
  t489 = (v5693 + extract<31:0>(v5641))
  t490 = (v5702 + 0x1f394648)
  t491 = (v5711 & 0x3fffffff)
  t492 = extract<31:0>(v5730)
  t493 = (v5737 & 0x3fffffff)
  t494 = (extract<31:0>(v5750) & 0x38576234)
  t495 = (v5720 - v5685)
  t496 = (v5685 - v5646)
  t497 = ((extract<31:0>(v5730) + 0x1c2bb11a) + zext<?>(v5784))
  t498 = (v5790 - v5757)
  t499 = (v5801 - extract<31:0>(v5780))
  t500 = (v5810 & 0x3fffffff)
  t501 = (v5790 & 0x3fffffff)
  t502 = (v5835 - v5843)
  t503 = (v5757 | extract<31:0>(v5780))
  t504 = -(v5886)
  t505 = (v5894 & 0x3fffffff)
  t506 = (v5843 - v5740)
  t507 = (((extract<7:0>(v5853) + zext<?>(v5935)) - ((((((~(v5774) & ~(v5778)) == 1) ? 0x1 : 0x0) & ((v5908 == 1) ? 0x1 : 0x0)) | (((~(v5878) & ~(v5882)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5862) & 0x8))) + 0x4)
  t508 = zext<?>(v5989)
  t509 = (v6061 & 0x9d2c36fb)
  t510 = (extract<31:0>(v6112) & 0x731f7d0b)
  t511 = (v6096 - v6080)
  t512 = (extract<31:0>(v6105) + zext<?>(v6129))
  t513 = (v6096 - v6144)
  t514 = (v6135 - (v6119 + zext<?>(v6153)))
  t515 = (v6159 + 0x798fbe85)
  t516 = extract<63:56>(v6347)
  t517 = extract<55:48>(v6347)
  t518 = extract<47:40>(v6347)
  t519 = extract<39:32>(v6347)
  t520 = extract<31:24>(v6347)
  t521 = extract<23:16>(v6347)
  t522 = extract<15:8>(v6347)
  t523 = (((v6414 == 0) ? 0x1 : 0x0) & 0x94)
  t524 = zext<?>(v6432)
  t525 = extract<63:56>(v6434)
  t526 = extract<55:48>(v6434)
  t527 = extract<47:40>(v6434)
  t528 = extract<39:32>(v6434)
  t529 = extract<31:24>(v6433)
  t530 = extract<23:16>(v6433)
  t531 = extract<15:8>(v6433)
  t532 = extract<63:56>(v6531)
  t533 = extract<55:48>(v6531)
  t534 = extract<47:40>(v6531)
  t535 = extract<39:32>(v6531)
  t536 = extract<31:24>(v6531)
  t537 = extract<23:16>(v6531)
  t538 = extract<15:8>(v6531)
  t539 = extract<31:0>(v6581)
  t540 = (v6604 & 0x7ffffff)
  t541 = (v6591 & 0x7ffffff)
  t542 = extract<31:0>(v6645)
  t543 = (v6652 & 0x7ffffff)
  t544 = -(v6617)
  t545 = (v6663 & 0x7ffffff)
  t546 = -(extract<31:0>(v6706))
  t547 = (0x7ffffff & v6734)
  t548 = extract<31:0>(v6772)
  t549 = (v6743 - v6718)
  t550 = extract<63:56>(v6861)
  t551 = extract<55:48>(v6861)
  t552 = extract<47:40>(v6861)
  t553 = extract<39:32>(v6861)
  t554 = extract<31:24>(v6861)
  t555 = extract<23:16>(v6861)
  t556 = extract<15:8>(v6861)
  t557 = extract<63:56>(v6874)
  t558 = extract<55:48>(v6874)
  t559 = extract<47:40>(v6874)
  t560 = extract<39:32>(v6874)
  t561 = extract<31:24>(v6874)
  t562 = extract<23:16>(v6874)
  t563 = extract<15:8>(v6874)
  t564 = extract<63:56>(v6887)
  t565 = extract<55:48>(v6887)
  t566 = extract<47:40>(v6887)
  t567 = extract<39:32>(v6887)
  t568 = extract<31:24>(v6887)
  t569 = extract<23:16>(v6887)
  t570 = extract<15:8>(v6887)
  t571 = extract<63:56>(v6571)
  t572 = extract<55:48>(v6571)
  t573 = extract<47:40>(v6571)
  t574 = extract<39:32>(v6571)
  t575 = extract<31:24>(v6571)
  t576 = extract<23:16>(v6571)
  t577 = extract<15:8>(v6571)
  t578 = (v6666 + extract<31:0>(v6706))
  t579 = -(v6913)
  t580 = (v6922 & 0x7ffffff)
  t581 = (extract<31:0>(v6945) & extract<31:0>(v6706))
  t582 = (v6947 | extract<31:0>(v6911))
  t583 = (v6955 + v6781)
  t584 = (v6972 - v6963)
  t585 = extract<63:56>(v7014)
  t586 = extract<55:48>(v7014)
  t587 = extract<47:40>(v7014)
  t588 = extract<39:32>(v7014)
  t589 = extract<31:24>(v7014)
  t590 = extract<23:16>(v7014)
  t591 = extract<15:8>(v7014)
  t592 = extract<63:56>(v7050)
  t593 = extract<55:48>(v7050)
  t594 = extract<47:40>(v7050)
  t595 = extract<39:32>(v7050)
  t596 = extract<31:24>(v7050)
  t597 = extract<23:16>(v7050)
  t598 = extract<15:8>(v7050)
  t599 = extract<63:56>(v7129)
  t600 = extract<55:48>(v7129)
  t601 = extract<47:40>(v7129)
  t602 = extract<39:32>(v7129)
  t603 = extract<31:24>(v7129)
  t604 = extract<23:16>(v7129)
  t605 = extract<15:8>(v7129)
  t606 = extract<63:56>(v7158)
  t607 = extract<55:48>(v7158)
  t608 = extract<47:40>(v7158)
  t609 = extract<39:32>(v7158)
  t610 = extract<31:24>(v7158)
  t611 = extract<23:16>(v7158)
  t612 = extract<15:8>(v7158)
  t613 = extract<63:56>(v7256)
  t614 = extract<55:48>(v7256)
  t615 = extract<47:40>(v7256)
  t616 = extract<39:32>(v7256)
  t617 = extract<31:24>(v7256)
  t618 = extract<23:16>(v7256)
  t619 = extract<15:8>(v7256)
  t620 = extract<63:56>(v7289)
  t621 = extract<55:48>(v7289)
  t622 = extract<47:40>(v7289)
  t623 = extract<39:32>(v7289)
  t624 = extract<31:24>(v7289)
  t625 = extract<23:16>(v7289)
  t626 = extract<15:8>(v7289)
  t627 = extract<63:56>(v7641)
  t628 = extract<55:48>(v7641)
  t629 = extract<47:40>(v7641)
  t630 = extract<39:32>(v7641)
  t631 = extract<31:24>(v7641)
  t632 = extract<23:16>(v7641)
  t633 = extract<15:8>(v7641)
  t634 = extract<63:56>(v7711)
  t635 = extract<55:48>(v7711)
  t636 = extract<47:40>(v7711)
  t637 = extract<39:32>(v7711)
  t638 = extract<31:24>(v7711)
  t639 = extract<23:16>(v7711)
  t640 = extract<15:8>(v7711)
  t641 = extract<63:56>(v7744)
  t642 = extract<55:48>(v7744)
  t643 = extract<47:40>(v7744)
  t644 = extract<39:32>(v7744)
  t645 = extract<31:24>(v7744)
  t646 = extract<23:16>(v7744)
  t647 = extract<15:8>(v7744)
  t648 = extract<63:56>(v7789)
  t649 = extract<55:48>(v7789)
  t650 = extract<47:40>(v7789)
  t651 = extract<39:32>(v7789)
  t652 = extract<31:24>(v7789)
  t653 = extract<23:16>(v7789)
  t654 = extract<15:8>(v7789)
  t655 = extract<63:56>(v7818)
  t656 = extract<55:48>(v7818)
  t657 = extract<47:40>(v7818)
  t658 = extract<39:32>(v7818)
  t659 = extract<31:24>(v7818)
  t660 = extract<23:16>(v7818)
  t661 = extract<15:8>(v7818)
  t662 = extract<63:56>(v8004)
  t663 = extract<55:48>(v8004)
  t664 = extract<47:40>(v8004)
  t665 = extract<39:32>(v8004)
  t666 = extract<31:24>(v8004)
  t667 = extract<23:16>(v8004)
  t668 = extract<15:8>(v8004)
  t669 = extract<63:56>(v8034)
  t670 = extract<55:48>(v8034)
  t671 = extract<47:40>(v8034)
  t672 = extract<39:32>(v8034)
  t673 = extract<31:24>(v8034)
  t674 = extract<23:16>(v8034)
  t675 = extract<15:8>(v8034)
  t676 = extract<7:0>(v8175)
  t677 = (0x2 * extract<7:0>(v8175))
  t678 = (0x3 * extract<7:0>(v8175))
  t679 = (0x4 * extract<7:0>(v8175))
  t680 = (0x5 * extract<7:0>(v8175))
  t681 = (0x6 * extract<7:0>(v8175))
  t682 = (0x7 * extract<7:0>(v8175))
  t683 = (0x8 * extract<7:0>(v8175))
  t684 = (0x9 * extract<7:0>(v8175))
  t685 = (0xa * extract<7:0>(v8175))
  t686 = (0xb * extract<7:0>(v8175))
  t687 = (0xc * extract<7:0>(v8175))
  t688 = (0xd * extract<7:0>(v8175))
  t689 = (0xe * extract<7:0>(v8175))
  t690 = (0xf * extract<7:0>(v8175))
  t691 = (0x10 * extract<7:0>(v8175))
  t692 = (0x11 * extract<7:0>(v8175))
  t693 = (0x12 * extract<7:0>(v8175))
  t694 = (0x13 * extract<7:0>(v8175))
  t695 = (0x14 * extract<7:0>(v8175))
  t696 = (0x15 * extract<7:0>(v8175))
  t697 = (0x16 * extract<7:0>(v8175))
  t698 = (0x17 * extract<7:0>(v8175))
  t699 = (0x18 * extract<7:0>(v8175))
  t700 = (0x19 * extract<7:0>(v8175))
  t701 = (0x1a * extract<7:0>(v8175))
  t702 = (0x1b * extract<7:0>(v8175))
  t703 = (0x1c * extract<7:0>(v8175))
  t704 = (0x1d * extract<7:0>(v8175))
  t705 = (0x1e * extract<7:0>(v8175))
  t706 = (0x1f * extract<7:0>(v8175))
  t707 = (0x20 * extract<7:0>(v8175))
  t708 = (0x21 * extract<7:0>(v8175))
  t709 = (0x22 * extract<7:0>(v8175))
  t710 = (0x23 * extract<7:0>(v8175))
  t711 = (0x24 * extract<7:0>(v8175))
  t712 = (0x25 * extract<7:0>(v8175))
  t713 = (0x26 * extract<7:0>(v8175))
  t714 = (0x27 * extract<7:0>(v8175))
  t715 = (0x28 * extract<7:0>(v8175))
  t716 = (0x29 * extract<7:0>(v8175))
  t717 = (0x2a * extract<7:0>(v8175))
  t718 = (0x2b * extract<7:0>(v8175))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402002ee: mov rax, qword ptr [r12]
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

    // 0x14195f596: imul rcx, r9
    rcx = v3639;

    // 0x14195f5b7: mov rsi, r15
    rsi = v2972;

    // 0x14195f5df: add rax, rdx
    rax = v3794;

    // 0x14195f5e9: mov r13, rbx
    r13 = v3618;

    // 0x14195f621: imul rsi, r10
    rsi = v3880;

    // 0x14195f652: mov rbx, rdi
    rbx = v2870;

    // 0x14195f65c: mov r11, qword ptr [rbp - 0x10]
    r11 = v2857;

    // 0x14195f67e: imul rax, r8
    rax = v3919;

    // 0x14195f699: add rdx, rdi
    rdx = v4009;

    // 0x14195f6a6: add rsi, rdx
    rsi = v4037;

    // 0x14195f6ba: mov rdi, r9
    rdi = v3839;

    // 0x14195f6cd: imul rax, r10
    rax = v4080;

    // 0x14195f701: imul r11, r8
    r11 = v4119;

    // 0x14195f72c: add rcx, rdx
    rcx = v4184;

    // 0x14195f740: mov r9, qword ptr [rbp - 0x38]
    r9 = v2955;

    // 0x14195f744: mov rdi, r9
    rdi = v4217;

    // 0x14195f747: xor rdi, rax
    rdi = t1;

    // 0x14195f74a: imul rdi, rax
    rdi = t2;

    // 0x14195f74e: mov rcx, rdi
    rcx = v4228;

    // 0x14195f751: shr rcx, 0x3c
    rcx = t3;

    // 0x14195f755: mov rbx, rdi
    rbx = v4228;

    // 0x14195f758: shr rbx, 0x20
    rbx = t4;

    // 0x14195f75c: shr rbx, cl
    rbx = t5;

    // 0x14195f769: mov r14, r9
    r14 = v4217;

    // 0x14195f76c: xor r14, r11
    r14 = t6;

    // 0x14195f76f: imul r14, r11
    r14 = t7;

    // 0x14195f773: mov rcx, r14
    rcx = v4268;

    // 0x14195f776: shr rcx, 0x3c
    rcx = t8;

    // 0x14195f77a: mov rdx, r14
    rdx = v4268;

    // 0x14195f77d: shr rdx, 0x20
    rdx = t9;

    // 0x14195f781: shr rdx, cl
    rdx = t10;

    // 0x14195f784: xor rbx, rdi
    rbx = t11;

    // 0x14195f787: imul rbx, rax
    rbx = t12;

    // 0x14195f78b: xor rdx, r14
    rdx = t13;

    // 0x14195f78e: imul rdx, r11
    rdx = t14;

    // 0x14195f79c: mov r11, r9
    r11 = v4217;

    // 0x14195f79f: xor r11, rdi
    r11 = t15;

    // 0x14195f7a2: imul r11, rdi
    r11 = t16;

    // 0x14195f7a6: mov rcx, r11
    rcx = v4330;

    // 0x14195f7a9: shr rcx, 0x3c
    rcx = t17;

    // 0x14195f7ad: mov rax, r11
    rax = v4330;

    // 0x14195f7b0: shr rax, 0x20
    rax = t18;

    // 0x14195f7b4: shr rax, cl
    rax = t19;

    // 0x14195f7b7: xor rax, r11
    rax = t20;

    // 0x14195f7ba: imul rax, rdi
    rax = t21;

    // 0x14195f7be: xor rax, rdx
    rax = t22;

    // 0x14195f7cb: mov r11, r9
    r11 = v4217;

    // 0x14195f7ce: xor r11, rdi
    r11 = t23;

    // 0x14195f7d1: imul r11, rdi
    r11 = t24;

    // 0x14195f7d5: mov rcx, r11
    rcx = v4388;

    // 0x14195f7d8: shr rcx, 0x3c
    rcx = t25;

    // 0x14195f7dc: mov r14, r11
    r14 = v4388;

    // 0x14195f7df: shr r14, 0x20
    r14 = t26;

    // 0x14195f7e3: shr r14, cl
    r14 = t27;

    // 0x14195f7f0: xor rcx, rax
    rcx = t28;

    // 0x14195f7f3: xor r14, r11
    r14 = t29;

    // 0x14195f7f6: imul r14, rdi
    r14 = t30;

    // 0x14195f7fa: xor r14, rdx
    r14 = t31;

    // 0x14195f807: xor r11, r14
    r11 = t32;

    // 0x14195f80a: xor rbx, rdx
    rbx = t33;

    // 0x14195f81e: add rax, rbx
    rax = t34;

    // 0x14195f823: or r11, rcx
    r11 = t35;

    // 0x14195f826: sete dil
    rdi = t36;

    // 0x14195f834: mov r14, r9
    r14 = v4217;

    // 0x14195f837: xor r14, r11
    r14 = t37;

    // 0x14195f83a: imul r14, r11
    r14 = t38;

    // 0x14195f83e: mov rcx, r14
    rcx = v4508;

    // 0x14195f841: shr rcx, 0x3c
    rcx = t39;

    // 0x14195f845: mov r15, r14
    r15 = v4508;

    // 0x14195f848: shr r15, 0x20
    r15 = t40;

    // 0x14195f84c: shr r15, cl
    r15 = t41;

    // 0x14195f84f: xor r15, r14
    r15 = t42;

    // 0x14195f852: imul r15, r11
    r15 = t43;

    // 0x14195f856: xor r15, rdx
    r15 = t44;

    // 0x14195f86b: sete cl
    rcx = t45;

    // 0x14195f86e: and ecx, edi
    rcx = t46;

    // 0x14195f870: mov r13, rcx
    r13 = v4570;

    // 0x14195f884: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3039;

    // 0x14195f888: mov r14, rbx
    r14 = v4592;

    // 0x14195f88b: xor r14, r11
    r14 = t47;

    // 0x14195f88e: imul r14, r11
    r14 = t48;

    // 0x14195f892: mov rcx, r14
    rcx = v4603;

    // 0x14195f895: shr rcx, 0x3c
    rcx = t49;

    // 0x14195f899: mov rdi, r14
    rdi = v4603;

    // 0x14195f89c: shr rdi, 0x20
    rdi = t50;

    // 0x14195f8a0: shr rdi, cl
    rdi = t51;

    // 0x14195f8b4: mov r12, rbx
    r12 = v4592;

    // 0x14195f8b7: xor r12, r15
    r12 = t52;

    // 0x14195f8ba: imul r12, r15
    r12 = t53;

    // 0x14195f8be: mov rcx, r12
    rcx = v4654;

    // 0x14195f8c1: shr rcx, 0x3c
    rcx = t54;

    // 0x14195f8c5: mov rdx, r12
    rdx = v4654;

    // 0x14195f8c8: shr rdx, 0x20
    rdx = t55;

    // 0x14195f8cc: shr rdx, cl
    rdx = t56;

    // 0x14195f8cf: xor rdi, r14
    rdi = t57;

    // 0x14195f8d2: imul rdi, r11
    rdi = t58;

    // 0x14195f8d6: xor rdx, r12
    rdx = t59;

    // 0x14195f8d9: imul rdx, r15
    rdx = t60;

    // 0x14195f8dd: xor rdi, rdx
    rdi = t61;

    // 0x14195f8ea: xor r11, rdi
    r11 = t62;

    // 0x14195f8f7: mov r14, rbx
    r14 = v4592;

    // 0x14195f8fa: xor r14, rdi
    r14 = t63;

    // 0x14195f8fd: imul r14, rdi
    r14 = t64;

    // 0x14195f901: mov rcx, r14
    rcx = v4732;

    // 0x14195f904: shr rcx, 0x3c
    rcx = t65;

    // 0x14195f908: mov r15, r14
    r15 = v4732;

    // 0x14195f90b: shr r15, 0x20
    r15 = t66;

    // 0x14195f90f: shr r15, cl
    r15 = t67;

    // 0x14195f912: xor r15, r14
    r15 = t68;

    // 0x14195f915: imul r15, rdi
    r15 = t69;

    // 0x14195f919: xor r15, rdx
    r15 = t70;

    // 0x14195f926: xor r14, r15
    r14 = t71;

    // 0x14195f929: imul rax, r13
    rax = t72;

    // 0x14195f92d: mov r9, qword ptr [rbp - 0x88]
    r9 = v2870;

    // 0x14195f948: sub rdi, rax
    rdi = t73;

    // 0x14195f94b: imul rdi, rcx
    rdi = v4816;

    // 0x14195f94f: or r14, r11
    r14 = t74;

    // 0x14195f959: sete r11b
    r11 = t75;

    // 0x14195f967: mov r15, rbx
    r15 = v4592;

    // 0x14195f96a: xor r15, r14
    r15 = t76;

    // 0x14195f96d: imul r15, r14
    r15 = t77;

    // 0x14195f971: mov rcx, r15
    rcx = v4859;

    // 0x14195f974: shr rcx, 0x3c
    rcx = t78;

    // 0x14195f978: mov r12, r15
    r12 = v4859;

    // 0x14195f97b: shr r12, 0x20
    r12 = t79;

    // 0x14195f97f: shr r12, cl
    r12 = t80;

    // 0x14195f982: xor r12, r15
    r12 = t81;

    // 0x14195f985: imul r12, r14
    r12 = t82;

    // 0x14195f989: and r10b, r11b
    r10 = t83;

    // 0x14195f98c: xor r12, rdx
    r12 = t84;

    // 0x14195f99c: xor r11, r12
    r11 = t85;

    // 0x14195f9a6: sete r13b
    r13 = t86;

    // 0x14195f9b4: mov r15, rbx
    r15 = v4592;

    // 0x14195f9b7: xor r15, r14
    r15 = t87;

    // 0x14195f9ba: imul r15, r14
    r15 = t88;

    // 0x14195f9be: mov rcx, r15
    rcx = v4953;

    // 0x14195f9c1: shr rcx, 0x3c
    rcx = t89;

    // 0x14195f9c5: mov r12, r15
    r12 = v4953;

    // 0x14195f9c8: shr r12, 0x20
    r12 = t90;

    // 0x14195f9cc: shr r12, cl
    r12 = t91;

    // 0x14195f9cf: movzx ecx, r10b
    rcx = t92;

    // 0x14195f9d3: and r13d, ecx
    r13 = t93;

    // 0x14195f9d6: xor r12, r15
    r12 = t94;

    // 0x14195f9d9: imul r12, r14
    r12 = t95;

    // 0x14195f9dd: xor r12, rdx
    r12 = t96;

    // 0x14195f9e7: add rdi, rax
    rdi = t97;

    // 0x14195f9ea: mov rax, r12
    rax = v5005;

    // 0x14195f9ed: sub rax, rdi
    rax = t98;

    // 0x14195f9fa: add rdx, rax
    rdx = t99;

    // 0x14195f9fd: imul rdx, r13
    rdx = t100;

    // 0x14195fa08: add rdx, rdi
    rdx = t101;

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
    r10 = t102;

    // 0x14195fad1: imul r10, rbx
    r10 = v5272;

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
    rcx = t103;

    // 0x14195fb6b: sub rcx, r10
    rcx = t104;

    // 0x14195fb78: add rax, rcx
    rax = t105;

    // 0x14195fb7e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2903;

    // 0x14195fb85: mov r11, qword ptr [rbp - 0x40]
    r11 = v3595;

    // 0x14195fb90: lea rdi, [rdx + r10]
    rdi = t106;

    // 0x14195fb94: add rdi, rax
    rdi = v5517;

    // 0x14195fba1: sub r8, rdi
    r8 = t107;

    // 0x14195fbab: add rdi, r8
    rdi = v5519;

    // 0x14195fbb8: sub rcx, rdi
    rcx = t108;

    // 0x14195fbbb: add rdx, qword ptr [rbp - 0x78]
    rdx = t109;

    // 0x14195fbbf: add rdx, r10
    rdx = t110;

    // 0x14195fbc2: add rdx, rax
    rdx = v5569;

    // 0x14195fbc5: add rdx, r8
    rdx = v5577;

    // 0x14195fbd2: add rax, rdx
    rax = t111;

    // 0x14195fbe1: add rax, rcx
    rax = v5595;

    // 0x14195fbed: mov r11, qword ptr [rbp - 0x38]
    r11 = v2955;

    // 0x14195fbf1: mov r14d, r11d
    r14 = t112;

    // 0x14195fbf4: and r14d, edx
    r14 = t113;

    // 0x14195fbfd: mov eax, r11d
    rax = t114;

    // 0x14195fc00: and eax, r15d
    rax = t115;

    // 0x14195fc03: add eax, eax
    rax = t116;

    // 0x14195fc05: add r15d, r11d
    r15 = t117;

    // 0x14195fc08: and r15d, edx
    r15 = t118;

    // 0x14195fc0b: neg eax
    rax = t119;

    // 0x14195fc0d: add eax, r11d
    rax = t120;

    // 0x14195fc10: add eax, 0x1f394648
    rax = t121;

    // 0x14195fc15: and eax, edx
    rax = t122;

    // 0x14195fc17: mov rcx, r11
    rcx = v5641;

    // 0x14195fc1a: shr rcx, 0x1e
    rcx = t123;

    // 0x14195fc1e: mov edi, ecx
    rdi = t124;

    // 0x14195fc20: and edi, edx
    rdi = t125;

    // 0x14195fc22: mov r10, r11
    r10 = v5641;

    // 0x14195fc25: shr r10, 0x1d
    r10 = t126;

    // 0x14195fc29: and r10d, 0x38576234
    r10 = t127;

    // 0x14195fc36: seta r8b
    r8 = t128;

    // 0x14195fc3d: adc ecx, 0x1c2bb11a
    rcx = t129;

    // 0x14195fc43: mov r14d, ecx
    r14 = t129;

    // 0x14195fc46: sub r14d, r10d
    r14 = t130;

    // 0x14195fc49: sub r14d, r8d
    r14 = t131;

    // 0x14195fc4c: mov r15d, r14d
    r15 = t131;

    // 0x14195fc4f: shl r14, 0x1e
    r14 = t132;

    // 0x14195fc53: or rax, r14
    rax = t133;

    // 0x14195fc56: and r15d, edx
    r15 = t134;

    // 0x14195fc59: and ecx, edx
    rcx = t135;

    // 0x14195fc5b: mov rdx, r11
    rdx = v5641;

    // 0x14195fc5e: shr rdx, 0x3c
    rdx = t136;

    // 0x14195fc62: mov r14, r11
    r14 = v5641;

    // 0x14195fc65: shr r14, 0x3b
    r14 = t137;

    // 0x14195fc69: and r14b, 8
    r14 = t138;

    // 0x14195fc70: seta r15b
    r15 = t139;

    // 0x14195fc74: or r10d, r8d
    r10 = t140;

    // 0x14195fc77: neg r10d
    r10 = t141;

    // 0x14195fc81: sete r10b
    r10 = t142;

    // 0x14195fc85: and r8b, r10b
    r8 = t143;

    // 0x14195fc88: or r8b, r15b
    r8 = t144;

    // 0x14195fc8b: or r8b, r14b
    r8 = t145;

    // 0x14195fc90: adc dl, 0
    rdx = t146;

    // 0x14195fc9d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4196;

    // 0x14195fca8: sub dl, r8b
    rdx = t147;

    // 0x14195fcb5: and rcx, rax
    rcx = t148;

    // 0x14195fcb8: add dl, 4
    rdx = t149;

    // 0x14195fcbb: movzx eax, dl
    rax = t150;

    // 0x14195fcbe: shl rax, 0x3c
    rax = t151;

    // 0x14195fcc2: or rcx, rax
    rcx = t152;

    // 0x14195fcd6: sub rdx, rcx
    rdx = t153;

    // 0x14195fce3: add rax, rdx
    rax = t154;

    // 0x14195fce6: or r13, qword ptr [rbp - 0x48]
    r13 = t155;

    // 0x14195fcea: imul rax, r13
    rax = t156;

    // 0x14195fcee: add rax, rcx
    rax = t157;

    // 0x14195fcf1: mov ecx, r11d
    rcx = t158;

    // 0x14195fcf4: and ecx, 0x9d2c36fb
    rcx = t159;

    // 0x14195fcfa: add rcx, rcx
    rcx = t160;

    // 0x14195fd07: lea rdx, [r11 + rsi]
    rdx = t161;

    // 0x14195fd0b: mov rdi, rdx
    rdi = v6082;

    // 0x14195fd0e: sub rdx, rcx
    rdx = t162;

    // 0x14195fd1b: and rdi, rcx
    rdi = t163;

    // 0x14195fd1e: mov r8, r11
    r8 = v5641;

    // 0x14195fd21: shr r8, 0x21
    r8 = t164;

    // 0x14195fd25: shr r11, 0x20
    r11 = t165;

    // 0x14195fd29: and r11d, 0x731f7d0b
    r11 = t166;

    // 0x14195fd33: adc r8d, 0
    r8 = t167;

    // 0x14195fd37: and rdx, rcx
    rdx = t168;

    // 0x14195fd3d: sbb r8d, r11d
    r8 = t169;

    // 0x14195fd40: add r8d, 0x798fbe85
    r8 = t170;

    // 0x14195fd47: shl r8, 0x21
    r8 = t171;

    // 0x14195fd4b: sub rdx, rax
    rdx = t172;

    // 0x14195fd4e: add rdx, r8
    rdx = t173;

    // 0x14195fd51: mov r8, qword ptr [rbp - 0x80]
    r8 = v5280;

    // 0x14195fd55: imul rdx, r8
    rdx = v6192;

    // 0x14195fd59: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x14195fd5d: sub rdi, rax
    rdi = t174;

    // 0x14195fd69: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3624;

    // 0x14195fd70: mov rsi, r11
    rsi = v6233;

    // 0x14195fd76: sub rsi, rax
    rsi = t175;

    // 0x14195fd79: add rax, rdx
    rax = t176;

    // 0x14195fd7c: mov rcx, rdi
    rcx = v6208;

    // 0x14195fd7f: sub rcx, rdx
    rcx = t177;

    // 0x14195fd82: sub rsi, rdx
    rsi = t178;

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
    r9 = t179;

    // 0x14195fdc3: or r12, r8
    r12 = v6200;

    // 0x14195fdd3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4922;

    // 0x14195fdda: or rcx, qword ptr [rbp - 0xd0]
    rcx = t180;

    // 0x14195fde1: setne cl
    rcx = t181;

    // 0x14195fde4: or cl, sil
    rcx = t181;

    // 0x14195fde7: and cl, al
    rcx = t182;

    // 0x14195fde9: movzx ecx, cl
    rcx = t183;

    // 0x14195fdf0: mov rax, r12
    rax = v6378;

    // 0x14195fdf3: or rax, rcx
    rax = t184;

    // 0x14195fdf6: imul rax, r9
    rax = t185;

    // 0x14195fdfa: mov rcx, rdx
    rcx = v6368;

    // 0x14195fdfd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3026;

    // 0x14195fe04: sub rdx, rcx
    rdx = t186;

    // 0x14195fe07: sub rdx, rax
    rdx = t187;

    // 0x14195fe0a: sub r9, rax
    r9 = t188;

    // 0x14195fe0d: add rax, rcx
    rax = t189;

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
    r10 = t190;

    // 0x14195fe48: add r10, rcx
    r10 = v6561;

    // 0x14195fe4e: mov r13, qword ptr [rbp - 0x68]
    r13 = v3039;

    // 0x14195fe52: or eax, r13d
    rax = t191;

    // 0x14195fe55: lea edi, [r11 + r13]
    rdi = t192;

    // 0x14195fe59: mov r14d, edi
    r14 = t192;

    // 0x14195fe5e: mov eax, r13d
    rax = t193;

    // 0x14195fe66: and eax, ecx
    rax = t194;

    // 0x14195fe68: and r14d, ecx
    r14 = t195;

    // 0x14195fe73: mov rcx, r11
    rcx = v6233;

    // 0x14195fe7a: mov rdx, r13
    rdx = v6581;

    // 0x14195fe7d: shr rdx, 0x1b
    rdx = t196;

    // 0x14195fe81: mov r15d, edx
    r15 = t197;

    // 0x14195fe84: and r15d, r9d
    r15 = t198;

    // 0x14195fe87: lea r12d, [rcx + rdx]
    r12 = t199;

    // 0x14195fe8b: or edx, ecx
    rdx = t200;

    // 0x14195fe9c: seta bl
    rbx = t201;

    // 0x14195fe9f: add r12d, r8d
    r12 = t199;

    // 0x14195fea2: mov esi, r12d
    rsi = t199;

    // 0x14195fea5: and esi, r9d
    rsi = t202;

    // 0x14195feab: sub r12d, ebx
    r12 = t203;

    // 0x14195feae: and r9d, r12d
    r9 = t204;

    // 0x14195feb1: shl r12, 0x1b
    r12 = t205;

    // 0x14195feb5: or rdi, r12
    rdi = v6751;

    // 0x14195febc: shr r13, 0x36
    r13 = t206;

    // 0x14195fec3: or r12d, r13d
    r12 = t207;

    // 0x14195fee9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x14195fef0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5620;

    // 0x14195fef7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6347;

    // 0x14195feff: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6531;

    // 0x14195ff0b: seta al
    rax = t208;

    // 0x14195ff0e: add edx, ebx
    rdx = t209;

    // 0x14195ff10: neg edx
    rdx = t210;

    // 0x14195ff1a: sete cl
    rcx = t211;

    // 0x14195ff1d: and ecx, ebx
    rcx = t212;

    // 0x14195ff1f: or ecx, eax
    rcx = t213;

    // 0x14195ff21: add ecx, r12d
    rcx = t214;

    // 0x14195ff24: add r11d, r13d
    r11 = t215;

    // 0x14195ff27: add r11d, r15d
    r11 = t215;

    // 0x14195ff2a: sub r11d, ecx
    r11 = t216;

    // 0x14195ff37: and rcx, rdi
    rcx = t217;

    // 0x14195ff3a: shl r11, 0x36
    r11 = t218;

    // 0x14195ff3e: or rcx, r11
    rcx = t219;

    // 0x14195ff4f: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t220;

    // 0x14195ff61: add rax, rsi
    rax = t221;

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
    r9 = t222;

    // 0x14195ffb4: imul r9, rcx
    r9 = t223;

    // 0x14195ffb8: add r8, r9
    r8 = t224;

    // 0x14195ffbf: mov r14, qword ptr [rbp - 0x30]
    r14 = v3052;

    // 0x14195ffc3: sub r14, r8
    r14 = t225;

    // 0x14195ffc6: add r14, rax
    r14 = t226;

    // 0x14195ffc9: mov r12, r14
    r12 = v7158;

    // 0x14195ffd0: add r13, qword ptr [rbp - 0x100]
    r13 = v7096;

    // 0x14195ffd7: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4453;

    // 0x14195ffde: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5005;

    // 0x14195ffe5: sub rcx, r8
    rcx = t227;

    // 0x14195fff2: add rax, rcx
    rax = t228;

    // 0x14195fff5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4987;

    // 0x14195fffc: imul rax, rcx
    rax = t229;

    // 0x141960000: add r8, qword ptr [rbp - 0x78]
    r8 = t230;

    // 0x141960004: add r8, rax
    r8 = t231;

    // 0x141960007: or rdi, rcx
    rdi = t232;

    // 0x14196000a: sub rsi, r10
    rsi = t233;

    // 0x141960017: add rax, rsi
    rax = t234;

    // 0x14196001a: imul rax, rcx
    rax = t235;

    // 0x141960022: sub rsi, rax
    rsi = t236;

    // 0x14196002f: add rax, rsi
    rax = t237;

    // 0x141960032: imul rax, rdx
    rax = v7281;

    // 0x14196003e: mov cl, byte ptr [rbp - 3]
    rcx = t238;

    // 0x141960041: or cl, r15b
    rcx = t239;

    // 0x14196004a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5394;

    // 0x141960051: or rcx, rdx
    rcx = v7324;

    // 0x14196005e: sub r14, r8
    r14 = t240;

    // 0x141960065: sub rsi, rax
    rsi = t241;

    // 0x141960072: lea r10, [rsi + rbx]
    r10 = t242;

    // 0x141960082: sub r13, rdx
    r13 = v7179;

    // 0x141960085: sub r13, r9
    r13 = t243;

    // 0x141960088: add r14, r8
    r14 = v7223;

    // 0x141960092: mov r8, qword ptr [rbp - 0x50]
    r8 = v3000;

    // 0x141960096: sub r8, r12
    r8 = v7404;

    // 0x14196009d: mov rax, qword ptr [rbp - 0x70]
    rax = v3065;

    // 0x1419600a1: sub rax, r12
    rax = v7418;

    // 0x1419600a4: sub rax, rcx
    rax = v7420;

    // 0x1419600b3: sub rsi, r10
    rsi = v7347;

    // 0x1419600c0: add r9, rsi
    r9 = t244;

    // 0x1419600cb: sub rsi, r9
    rsi = v7455;

    // 0x1419600ce: add rsi, rbx
    rsi = t245;

    // 0x1419600d7: sub r8, rcx
    r8 = v7406;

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
    r9 = t246;

    // 0x141960129: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2974;

    // 0x141960130: mov r15, qword ptr [rbp - 0x60]
    r15 = v7014;

    // 0x141960134: sub rbx, r15
    rbx = t247;

    // 0x14196013d: imul rbx, rax
    rbx = v7620;

    // 0x141960141: add rbx, r15
    rbx = t248;

    // 0x141960144: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x141960152: add rcx, r12
    rcx = v7402;

    // 0x141960155: add rcx, qword ptr [rbp - 0x70]
    rcx = v7436;

    // 0x141960159: add r11, rcx
    r11 = v7670;

    // 0x141960163: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3013;

    // 0x14196016a: sub rcx, r12
    rcx = v7697;

    // 0x14196016d: imul rdi, rcx
    rdi = t249;

    // 0x141960171: add rdi, r12
    rdi = v7707;

    // 0x14196017b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3039;

    // 0x14196017f: sub rcx, r15
    rcx = t250;

    // 0x141960182: imul rcx, rax
    rcx = v7732;

    // 0x141960186: add rcx, r15
    rcx = t251;

    // 0x141960190: add rdx, qword ptr [rbp - 0x58]
    rdx = v7129;

    // 0x141960194: add rdx, r13
    rdx = v7763;

    // 0x1419601a1: add rax, rdx
    rax = t252;

    // 0x1419601a4: add rax, qword ptr [rbp - 0x30]
    rax = v7781;

    // 0x1419601b9: add rax, r14
    rax = t253;

    // 0x1419601bc: add rax, r9
    rax = v7810;

    // 0x1419601c6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5447;

    // 0x1419601de: add rax, r10
    rax = v7849;

    // 0x1419601f2: imul rax, qword ptr [rbp - 0xa8]
    rax = t254;

    // 0x1419601fa: add rax, qword ptr [rbp - 0x108]
    rax = t255;

    // 0x141960201: add rax, qword ptr [rbp - 0x28]
    rax = t256;

    // 0x141960205: add rax, qword ptr [rbp - 0x20]
    rax = t257;

    // 0x141960209: add rax, qword ptr [rbp - 0x48]
    rax = t258;

    // 0x14196020d: add rax, qword ptr [rbp - 0x10]
    rax = v7906;

    // 0x141960211: add rax, qword ptr [rbp - 0x50]
    rax = v7914;

    // 0x141960215: add rax, rsi
    rax = v7922;

    // 0x141960222: add rcx, rax
    rcx = t259;

    // 0x141960225: add rcx, qword ptr [rbp - 0x18]
    rcx = t260;

    // 0x141960229: mov r12, r8
    r12 = v7649;

    // 0x141960233: pop rbp
    rbp = v2057;

    // 0x1404216d0: mov rsp, r12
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

    // 0x14008fb5e: mov rax, rcx
    rax = v7984;

    // 0x14008fb61: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14008fb6b: mov r9, rcx
    r9 = v7984;

    // 0x14008fb6e: imul r9, r8
    r9 = t261;

    // 0x14008fb72: mov r10, r9
    r10 = v8100;

    // 0x14008fb75: shr r10, 0x20
    r10 = t262;

    // 0x14008fb79: mov rcx, r9
    rcx = v8100;

    // 0x14008fb7c: shr rcx, 0x3c
    rcx = t263;

    // 0x14008fb80: shr r10, cl
    r10 = t264;

    // 0x14008fb83: xor r10, r9
    r10 = t265;

    // 0x14008fb86: imul r10, r8
    r10 = t266;

    // 0x14008fb8a: xor r10, rax
    r10 = t267;

    // 0x14008fb8d: mov bl, byte ptr [rdx + 8]
    rbx = t268;

    // 0x14008fb90: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008fba3: imul rdx, r10
    rdx = t269;

    // 0x14008fbb1: xor rcx, rax
    rcx = t270;

    // 0x14008fbb4: xor rcx, rdx
    rcx = t271;

    // 0x14008fbc1: imul rax, r10
    rax = t272;

    // 0x14008fbcc: sub rdx, rax
    rdx = t273;

    // 0x14008fbcf: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t274;
    *(uint8_t*)0x7fff001fee4e = t275;
    *(uint8_t*)0x7fff001fee4d = t276;
    *(uint8_t*)0x7fff001fee4c = t277;
    *(uint8_t*)0x7fff001fee4b = t278;
    *(uint8_t*)0x7fff001fee4a = t279;
    *(uint8_t*)0x7fff001fee49 = t280;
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
    *(uint8_t*)0x7fff001fee77 = t281;
    *(uint8_t*)0x7fff001fee76 = t282;
    *(uint8_t*)0x7fff001fee75 = t283;
    *(uint8_t*)0x7fff001fee74 = t284;
    *(uint8_t*)0x7fff001fee73 = t285;
    *(uint8_t*)0x7fff001fee72 = t286;
    *(uint8_t*)0x7fff001fee71 = t287;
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
    *(uint8_t*)0x7fff001fee97 = t288;
    *(uint8_t*)0x7fff001fee96 = t289;
    *(uint8_t*)0x7fff001fee95 = t290;
    *(uint8_t*)0x7fff001fee94 = t291;
    *(uint8_t*)0x7fff001fee93 = t292;
    *(uint8_t*)0x7fff001fee92 = t293;
    *(uint8_t*)0x7fff001fee91 = t294;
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
    *(uint8_t*)0x7fff001feecf = t295;
    *(uint8_t*)0x7fff001feece = t296;
    *(uint8_t*)0x7fff001feecd = t297;
    *(uint8_t*)0x7fff001feecc = t298;
    *(uint8_t*)0x7fff001feecb = t299;
    *(uint8_t*)0x7fff001feeca = t300;
    *(uint8_t*)0x7fff001feec9 = t301;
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
    *(uint8_t*)0x7fff001fee27 = t302;
    *(uint8_t*)0x7fff001fee26 = t303;
    *(uint8_t*)0x7fff001fee25 = t304;
    *(uint8_t*)0x7fff001fee24 = t305;
    *(uint8_t*)0x7fff001fee23 = t306;
    *(uint8_t*)0x7fff001fee22 = t307;
    *(uint8_t*)0x7fff001fee21 = t308;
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
    *(uint8_t*)0x7fff001fef2f = t309;
    *(uint8_t*)0x7fff001fef2e = t310;
    *(uint8_t*)0x7fff001fef2d = t311;
    *(uint8_t*)0x7fff001fef2c = t312;
    *(uint8_t*)0x7fff001fef2b = t313;
    *(uint8_t*)0x7fff001fef2a = t314;
    *(uint8_t*)0x7fff001fef29 = t315;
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
    *(uint8_t*)0x7fff001fef3f = t316;
    *(uint8_t*)0x7fff001fef3e = t317;
    *(uint8_t*)0x7fff001fef3d = t318;
    *(uint8_t*)0x7fff001fef3c = t319;
    *(uint8_t*)0x7fff001fef3b = t320;
    *(uint8_t*)0x7fff001fef3a = t321;
    *(uint8_t*)0x7fff001fef39 = t322;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t323;
    *(uint8_t*)0x7fff001fef46 = t324;
    *(uint8_t*)0x7fff001fef45 = t325;
    *(uint8_t*)0x7fff001fef44 = t326;
    *(uint8_t*)0x7fff001fef43 = t327;
    *(uint8_t*)0x7fff001fef42 = t328;
    *(uint8_t*)0x7fff001fef41 = t329;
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
    *(uint8_t*)0x7fff001fef67 = t330;
    *(uint8_t*)0x7fff001fef66 = t331;
    *(uint8_t*)0x7fff001fef65 = t332;
    *(uint8_t*)0x7fff001fef64 = t333;
    *(uint8_t*)0x7fff001fef63 = t334;
    *(uint8_t*)0x7fff001fef62 = t335;
    *(uint8_t*)0x7fff001fef61 = t336;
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
    *(uint8_t*)0x7fff001fef97 = t337;
    *(uint8_t*)0x7fff001fef96 = t338;
    *(uint8_t*)0x7fff001fef95 = t339;
    *(uint8_t*)0x7fff001fef94 = t340;
    *(uint8_t*)0x7fff001fef93 = t341;
    *(uint8_t*)0x7fff001fef92 = t342;
    *(uint8_t*)0x7fff001fef91 = t343;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t344;
    *(uint8_t*)0x7fff001fef9e = t345;
    *(uint8_t*)0x7fff001fef9d = t346;
    *(uint8_t*)0x7fff001fef9c = t347;
    *(uint8_t*)0x7fff001fef9b = t348;
    *(uint8_t*)0x7fff001fef9a = t349;
    *(uint8_t*)0x7fff001fef99 = t350;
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
    *(uint8_t*)0x7fff001fefb7 = t351;
    *(uint8_t*)0x7fff001fefb6 = t352;
    *(uint8_t*)0x7fff001fefb5 = t353;
    *(uint8_t*)0x7fff001fefb4 = t354;
    *(uint8_t*)0x7fff001fefb3 = t355;
    *(uint8_t*)0x7fff001fefb2 = t356;
    *(uint8_t*)0x7fff001fefb1 = t357;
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

    // 0x1403a15da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402002ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140200310: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14195f270: push rbp
    *(uint8_t*)0x7fff001fee37 = t330;
    *(uint8_t*)0x7fff001fee36 = t331;
    *(uint8_t*)0x7fff001fee35 = t332;
    *(uint8_t*)0x7fff001fee34 = t333;
    *(uint8_t*)0x7fff001fee33 = t334;
    *(uint8_t*)0x7fff001fee32 = t335;
    *(uint8_t*)0x7fff001fee31 = t336;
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
    *(uint8_t*)0x7fff001fee17 = t358;
    *(uint8_t*)0x7fff001fee16 = t359;
    *(uint8_t*)0x7fff001fee15 = t360;
    *(uint8_t*)0x7fff001fee14 = t361;
    *(uint8_t*)0x7fff001fee13 = t362;
    *(uint8_t*)0x7fff001fee12 = t363;
    *(uint8_t*)0x7fff001fee11 = t364;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14195f291: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t365;
    *(uint8_t*)0x7fff001fee0e = t366;
    *(uint8_t*)0x7fff001fee0d = t367;
    *(uint8_t*)0x7fff001fee0c = t368;
    *(uint8_t*)0x7fff001fee0b = t369;
    *(uint8_t*)0x7fff001fee0a = t370;
    *(uint8_t*)0x7fff001fee09 = t371;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x14195f29a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x14195f2a3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t372;
    *(uint8_t*)0x7fff001fedd6 = t373;
    *(uint8_t*)0x7fff001fedd5 = t374;
    *(uint8_t*)0x7fff001fedd4 = t375;
    *(uint8_t*)0x7fff001fedd3 = t376;
    *(uint8_t*)0x7fff001fedd2 = t377;
    *(uint8_t*)0x7fff001fedd1 = t378;
    *(uint64_t*)0x7fff001fedd0 = v2844;

    // 0x14195f2af: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x14195f2c5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb6593384d557c84d;

    // 0x14195f2c8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14195f2d8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xb6593384d557c84e;

    // 0x14195f2e1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x14195f314: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t379;
    *(uint8_t*)0x7fff001fedfe = t380;
    *(uint8_t*)0x7fff001fedfd = t381;
    *(uint8_t*)0x7fff001fedfc = t382;
    *(uint8_t*)0x7fff001fedfb = t383;
    *(uint8_t*)0x7fff001fedfa = t384;
    *(uint8_t*)0x7fff001fedf9 = t385;
    *(uint64_t*)0x7fff001fedf8 = v2955;

    // 0x14195f32c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t386;
    *(uint8_t*)0x7fff001fed26 = t387;
    *(uint8_t*)0x7fff001fed25 = t388;
    *(uint8_t*)0x7fff001fed24 = t389;
    *(uint8_t*)0x7fff001fed23 = t390;
    *(uint8_t*)0x7fff001fed22 = t391;
    *(uint8_t*)0x7fff001fed21 = t392;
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
    *(uint8_t*)0x7fff001fede7 = t393;
    *(uint8_t*)0x7fff001fede6 = t394;
    *(uint8_t*)0x7fff001fede5 = t395;
    *(uint8_t*)0x7fff001fede4 = t396;
    *(uint8_t*)0x7fff001fede3 = t397;
    *(uint8_t*)0x7fff001fede2 = t398;
    *(uint8_t*)0x7fff001fede1 = t399;
    *(uint64_t*)0x7fff001fede0 = v3000;

    // 0x14195f356: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t400;
    *(uint8_t*)0x7fff001fed1e = t401;
    *(uint8_t*)0x7fff001fed1d = t402;
    *(uint8_t*)0x7fff001fed1c = t403;
    *(uint8_t*)0x7fff001fed1b = t404;
    *(uint8_t*)0x7fff001fed1a = t405;
    *(uint8_t*)0x7fff001fed19 = t406;
    *(uint64_t*)0x7fff001fed18 = v3013;

    // 0x14195f365: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t407;
    *(uint8_t*)0x7fff001fed3e = t408;
    *(uint8_t*)0x7fff001fed3d = t409;
    *(uint8_t*)0x7fff001fed3c = t410;
    *(uint8_t*)0x7fff001fed3b = t411;
    *(uint8_t*)0x7fff001fed3a = t412;
    *(uint8_t*)0x7fff001fed39 = t413;
    *(uint64_t*)0x7fff001fed38 = v3026;

    // 0x14195f374: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t414;
    *(uint8_t*)0x7fff001fedce = t415;
    *(uint8_t*)0x7fff001fedcd = t416;
    *(uint8_t*)0x7fff001fedcc = t417;
    *(uint8_t*)0x7fff001fedcb = t418;
    *(uint8_t*)0x7fff001fedca = t419;
    *(uint8_t*)0x7fff001fedc9 = t420;
    *(uint64_t*)0x7fff001fedc8 = v3039;

    // 0x14195f380: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t421;
    *(uint8_t*)0x7fff001fee06 = t422;
    *(uint8_t*)0x7fff001fee05 = t423;
    *(uint8_t*)0x7fff001fee04 = t424;
    *(uint8_t*)0x7fff001fee03 = t425;
    *(uint8_t*)0x7fff001fee02 = t426;
    *(uint8_t*)0x7fff001fee01 = t427;
    *(uint64_t*)0x7fff001fee00 = v3052;

    // 0x14195f4be: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3065;

    // 0x14195f4c5: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x3;

    // 0x14195f4cf: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195f527: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x94;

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
    *(bytes<0>*)<sym> = 0xd88c20e602e758f;

    // 0x14195f551: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14195f562: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd88c20e602e7590;

    // 0x14195f576: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4178e43b16aef840;

    // 0x14195f587: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x4178e43b16aef83f;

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
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3839;

    // 0x14195f655: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xa6;
    *(uint8_t*)0x7fff001fedae = 0xe1;
    *(uint8_t*)0x7fff001fedad = 0xf9;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint8_t*)0x7fff001fedab = 0x3c;
    *(uint8_t*)0x7fff001fedaa = 0xc9;
    *(uint8_t*)0x7fff001feda9 = 0xa8;
    *(uint64_t*)0x7fff001feda8 = v2870;

    // 0x14195f72f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x8;
    *(uint8_t*)0x7fff001fed59 = 0xfb;
    *(uint64_t*)0x7fff001fed58 = v4196;

    // 0x14195f80d: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t428;
    *(uint8_t*)0x7fff001fed46 = t429;
    *(uint8_t*)0x7fff001fed45 = t430;
    *(uint8_t*)0x7fff001fed44 = t431;
    *(uint8_t*)0x7fff001fed43 = t432;
    *(uint8_t*)0x7fff001fed42 = t433;
    *(uint8_t*)0x7fff001fed41 = t434;
    *(uint64_t*)0x7fff001fed40 = v4453;

    // 0x14195f863: cmp r15, rcx
    *(bytes<0>*)<sym> = t435;

    // 0x14195f86e: and ecx, edi
    *(bytes<0>*)<sym> = t436;

    // 0x14195f873: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t437;
    *(uint8_t*)0x7fff001fed8e = t438;
    *(uint8_t*)0x7fff001fed8d = t439;
    *(uint8_t*)0x7fff001fed8c = t440;
    *(uint8_t*)0x7fff001fed8b = t441;
    *(uint8_t*)0x7fff001fed8a = t442;
    *(uint8_t*)0x7fff001fed89 = t443;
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
    *(uint8_t*)0x7fff001fed67 = t444;
    *(uint8_t*)0x7fff001fed66 = t445;
    *(uint8_t*)0x7fff001fed65 = t446;
    *(uint8_t*)0x7fff001fed64 = t447;
    *(uint8_t*)0x7fff001fed63 = t448;
    *(uint8_t*)0x7fff001fed62 = t449;
    *(uint8_t*)0x7fff001fed61 = t450;
    *(uint64_t*)0x7fff001fed60 = v4828;

    // 0x14195f99f: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t451;
    *(uint8_t*)0x7fff001fed76 = t452;
    *(uint8_t*)0x7fff001fed75 = t453;
    *(uint8_t*)0x7fff001fed74 = t454;
    *(uint8_t*)0x7fff001fed73 = t455;
    *(uint8_t*)0x7fff001fed72 = t456;
    *(uint8_t*)0x7fff001fed71 = t457;
    *(uint64_t*)0x7fff001fed70 = v4922;

    // 0x14195f9cf: movzx ecx, r10b
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x14195f9d3: and r13d, ecx
    *(bytes<0>*)<sym> = t460;

    // 0x14195f9e0: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t461;
    *(uint8_t*)0x7fff001fed56 = t462;
    *(uint8_t*)0x7fff001fed55 = t463;
    *(uint8_t*)0x7fff001fed54 = t464;
    *(uint8_t*)0x7fff001fed53 = t465;
    *(uint8_t*)0x7fff001fed52 = t466;
    *(uint8_t*)0x7fff001fed51 = t467;
    *(uint64_t*)0x7fff001fed50 = v5005;

    // 0x14195fa01: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t468;
    *(uint8_t*)0x7fff001fed6e = t469;
    *(uint8_t*)0x7fff001fed6d = t470;
    *(uint8_t*)0x7fff001fed6c = t471;
    *(uint8_t*)0x7fff001fed6b = t472;
    *(uint8_t*)0x7fff001fed6a = t473;
    *(uint8_t*)0x7fff001fed69 = t474;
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
    *(uint8_t*)0x7fff001fee1f = t475;
    *(uint8_t*)0x7fff001fee1e = t476;
    *(uint8_t*)0x7fff001fee1d = t477;
    *(uint8_t*)0x7fff001fee1c = t478;
    *(uint8_t*)0x7fff001fee1b = t479;
    *(uint8_t*)0x7fff001fee1a = t480;
    *(uint8_t*)0x7fff001fee19 = t481;
    *(uint64_t*)0x7fff001fee18 = v5620;

    // 0x14195fbf1: mov r14d, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x14195fbf4: and r14d, edx
    *(bytes<0>*)<sym> = t483;

    // 0x14195fbfd: mov eax, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x14195fc00: and eax, r15d
    *(bytes<0>*)<sym> = t484;

    // 0x14195fc03: add eax, eax
    *(bytes<0>*)<sym> = t485;

    // 0x14195fc05: add r15d, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x14195fc08: and r15d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x14195fc0b: neg eax
    *(bytes<0>*)<sym> = t488;

    // 0x14195fc0d: add eax, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x14195fc10: add eax, 0x1f394648
    *(bytes<0>*)<sym> = t490;

    // 0x14195fc15: and eax, edx
    *(bytes<0>*)<sym> = t491;

    // 0x14195fc1e: mov edi, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x14195fc20: and edi, edx
    *(bytes<0>*)<sym> = t493;

    // 0x14195fc29: and r10d, 0x38576234
    *(bytes<0>*)<sym> = t494;

    // 0x14195fc33: cmp eax, r15d
    *(bytes<0>*)<sym> = t495;

    // 0x14195fc3a: cmp r15d, r14d
    *(bytes<0>*)<sym> = t496;

    // 0x14195fc3d: adc ecx, 0x1c2bb11a
    *(bytes<0>*)<sym> = t497;

    // 0x14195fc46: sub r14d, r10d
    *(bytes<0>*)<sym> = t498;

    // 0x14195fc49: sub r14d, r8d
    *(bytes<0>*)<sym> = t499;

    // 0x14195fc56: and r15d, edx
    *(bytes<0>*)<sym> = t500;

    // 0x14195fc59: and ecx, edx
    *(bytes<0>*)<sym> = t501;

    // 0x14195fc6d: cmp r15d, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x14195fc74: or r10d, r8d
    *(bytes<0>*)<sym> = t503;

    // 0x14195fc77: neg r10d
    *(bytes<0>*)<sym> = t504;

    // 0x14195fc7a: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t505;

    // 0x14195fc8e: cmp ecx, edi
    *(bytes<0>*)<sym> = t506;

    // 0x14195fca4: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v5951;

    // 0x14195fcbb: movzx eax, dl
    *(bytes<0>*)<sym> = t507;
    *(bytes<0>*)<sym> = t508;

    // 0x14195fcf1: mov ecx, r11d
    *(bytes<0>*)<sym> = t482;

    // 0x14195fcf4: and ecx, 0x9d2c36fb
    *(bytes<0>*)<sym> = t509;

    // 0x14195fd29: and r11d, 0x731f7d0b
    *(bytes<0>*)<sym> = t510;

    // 0x14195fd30: cmp rdi, rsi
    *(bytes<0>*)<sym> = t511;

    // 0x14195fd33: adc r8d, 0
    *(bytes<0>*)<sym> = t512;

    // 0x14195fd3a: cmp rdi, rdx
    *(bytes<0>*)<sym> = t513;

    // 0x14195fd3d: sbb r8d, r11d
    *(bytes<0>*)<sym> = t514;

    // 0x14195fd40: add r8d, 0x798fbe85
    *(bytes<0>*)<sym> = t515;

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
    *(uint8_t*)0x7fff001fee17 = t516;
    *(uint8_t*)0x7fff001fee16 = t517;
    *(uint8_t*)0x7fff001fee15 = t518;
    *(uint8_t*)0x7fff001fee14 = t519;
    *(uint8_t*)0x7fff001fee13 = t520;
    *(uint8_t*)0x7fff001fee12 = t521;
    *(uint8_t*)0x7fff001fee11 = t522;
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
    *(bytes<0>*)<sym> = t523;
    *(bytes<0>*)<sym> = t524;

    // 0x14195fdec: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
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
    *(uint8_t*)0x7fff001fee0f = t532;
    *(uint8_t*)0x7fff001fee0e = t533;
    *(uint8_t*)0x7fff001fee0d = t534;
    *(uint8_t*)0x7fff001fee0c = t535;
    *(uint8_t*)0x7fff001fee0b = t536;
    *(uint8_t*)0x7fff001fee0a = t537;
    *(uint8_t*)0x7fff001fee09 = t538;
    *(uint64_t*)0x7fff001fee08 = v6531;

    // 0x14195fe52: or eax, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x14195fe55: lea edi, [r11 + r13]
    *(bytes<0>*)<sym> = t539;

    // 0x14195fe5e: mov eax, r13d
    *(bytes<0>*)<sym> = t539;

    // 0x14195fe66: and eax, ecx
    *(bytes<0>*)<sym> = t540;

    // 0x14195fe68: and r14d, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x14195fe81: mov r15d, edx
    *(bytes<0>*)<sym> = t542;

    // 0x14195fe84: and r15d, r9d
    *(bytes<0>*)<sym> = t543;

    // 0x14195fe87: lea r12d, [rcx + rdx]
    *(bytes<0>*)<sym> = t542;

    // 0x14195fe8b: or edx, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x14195fe90: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195fe99: cmp edi, r14d
    *(bytes<0>*)<sym> = t544;

    // 0x14195fea5: and esi, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x14195feab: sub r12d, ebx
    *(bytes<0>*)<sym> = t546;

    // 0x14195feae: and r9d, r12d
    *(bytes<0>*)<sym> = t547;

    // 0x14195fec3: or r12d, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x14195fec8: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195fed4: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195fee6: cmp r9d, esi
    *(bytes<0>*)<sym> = t549;

    // 0x14195fef4: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t550;
    *(uint8_t*)0x7fff001fee46 = t551;
    *(uint8_t*)0x7fff001fee45 = t552;
    *(uint8_t*)0x7fff001fee44 = t553;
    *(uint8_t*)0x7fff001fee43 = t554;
    *(uint8_t*)0x7fff001fee42 = t555;
    *(uint8_t*)0x7fff001fee41 = t556;
    *(uint64_t*)0x7fff001fee40 = v6861;

    // 0x14195fefb: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t557;
    *(uint8_t*)0x7fff001fee4e = t558;
    *(uint8_t*)0x7fff001fee4d = t559;
    *(uint8_t*)0x7fff001fee4c = t560;
    *(uint8_t*)0x7fff001fee4b = t561;
    *(uint8_t*)0x7fff001fee4a = t562;
    *(uint8_t*)0x7fff001fee49 = t563;
    *(uint64_t*)0x7fff001fee48 = v6874;

    // 0x14195ff03: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t564;
    *(uint8_t*)0x7fff001fee76 = t565;
    *(uint8_t*)0x7fff001fee75 = t566;
    *(uint8_t*)0x7fff001fee74 = t567;
    *(uint8_t*)0x7fff001fee73 = t568;
    *(uint8_t*)0x7fff001fee72 = t569;
    *(uint8_t*)0x7fff001fee71 = t570;
    *(uint64_t*)0x7fff001fee70 = v6887;

    // 0x14195ff07: mov qword ptr [rcx + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t571;
    *(uint8_t*)0x7fff001fee96 = t572;
    *(uint8_t*)0x7fff001fee95 = t573;
    *(uint8_t*)0x7fff001fee94 = t574;
    *(uint8_t*)0x7fff001fee93 = t575;
    *(uint8_t*)0x7fff001fee92 = t576;
    *(uint8_t*)0x7fff001fee91 = t577;
    *(uint64_t*)0x7fff001fee90 = v6571;

    // 0x14195ff0e: add edx, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x14195ff10: neg edx
    *(bytes<0>*)<sym> = t579;

    // 0x14195ff14: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t580;

    // 0x14195ff1d: and ecx, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x14195ff1f: or ecx, eax
    *(bytes<0>*)<sym> = t582;

    // 0x14195ff21: add ecx, r12d
    *(bytes<0>*)<sym> = t583;

    // 0x14195ff24: add r11d, r13d
    *(bytes<0>*)<sym> = t548;

    // 0x14195ff2a: sub r11d, ecx
    *(bytes<0>*)<sym> = t584;

    // 0x14195ff41: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t585;
    *(uint8_t*)0x7fff001fedd6 = t586;
    *(uint8_t*)0x7fff001fedd5 = t587;
    *(uint8_t*)0x7fff001fedd4 = t588;
    *(uint8_t*)0x7fff001fedd3 = t589;
    *(uint8_t*)0x7fff001fedd2 = t590;
    *(uint8_t*)0x7fff001fedd1 = t591;
    *(uint64_t*)0x7fff001fedd0 = v7014;

    // 0x14195ff6f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t592;
    *(uint8_t*)0x7fff001fee0e = t593;
    *(uint8_t*)0x7fff001fee0d = t594;
    *(uint8_t*)0x7fff001fee0c = t595;
    *(uint8_t*)0x7fff001fee0b = t596;
    *(uint8_t*)0x7fff001fee0a = t597;
    *(uint8_t*)0x7fff001fee09 = t598;
    *(uint64_t*)0x7fff001fee08 = v7050;

    // 0x14195ffbb: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t599;
    *(uint8_t*)0x7fff001fedde = t600;
    *(uint8_t*)0x7fff001feddd = t601;
    *(uint8_t*)0x7fff001feddc = t602;
    *(uint8_t*)0x7fff001feddb = t603;
    *(uint8_t*)0x7fff001fedda = t604;
    *(uint8_t*)0x7fff001fedd9 = t605;
    *(uint64_t*)0x7fff001fedd8 = v7129;

    // 0x14195ffcc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t606;
    *(uint8_t*)0x7fff001fee06 = t607;
    *(uint8_t*)0x7fff001fee05 = t608;
    *(uint8_t*)0x7fff001fee04 = t609;
    *(uint8_t*)0x7fff001fee03 = t610;
    *(uint8_t*)0x7fff001fee02 = t611;
    *(uint8_t*)0x7fff001fee01 = t612;
    *(uint64_t*)0x7fff001fee00 = v7158;

    // 0x14196001e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t613;
    *(uint8_t*)0x7fff001fee16 = t614;
    *(uint8_t*)0x7fff001fee15 = t615;
    *(uint8_t*)0x7fff001fee14 = t616;
    *(uint8_t*)0x7fff001fee13 = t617;
    *(uint8_t*)0x7fff001fee12 = t618;
    *(uint8_t*)0x7fff001fee11 = t619;
    *(uint64_t*)0x7fff001fee10 = v7256;

    // 0x141960036: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t620;
    *(uint8_t*)0x7fff001fedee = t621;
    *(uint8_t*)0x7fff001feded = t622;
    *(uint8_t*)0x7fff001fedec = t623;
    *(uint8_t*)0x7fff001fedeb = t624;
    *(uint8_t*)0x7fff001fedea = t625;
    *(uint8_t*)0x7fff001fede9 = t626;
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
    *(uint8_t*)0x7fff001fef2f = t627;
    *(uint8_t*)0x7fff001fef2e = t628;
    *(uint8_t*)0x7fff001fef2d = t629;
    *(uint8_t*)0x7fff001fef2c = t630;
    *(uint8_t*)0x7fff001fef2b = t631;
    *(uint8_t*)0x7fff001fef2a = t632;
    *(uint8_t*)0x7fff001fef29 = t633;
    *(uint64_t*)0x7fff001fef28 = v7641;

    // 0x14196015c: mov qword ptr [r8 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7678;

    // 0x141960174: mov qword ptr [r8 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t634;
    *(uint8_t*)0x7fff001fef66 = t635;
    *(uint8_t*)0x7fff001fef65 = t636;
    *(uint8_t*)0x7fff001fef64 = t637;
    *(uint8_t*)0x7fff001fef63 = t638;
    *(uint8_t*)0x7fff001fef62 = t639;
    *(uint8_t*)0x7fff001fef61 = t640;
    *(uint64_t*)0x7fff001fef60 = v7711;

    // 0x141960189: mov qword ptr [r8 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t641;
    *(uint8_t*)0x7fff001fef9e = t642;
    *(uint8_t*)0x7fff001fef9d = t643;
    *(uint8_t*)0x7fff001fef9c = t644;
    *(uint8_t*)0x7fff001fef9b = t645;
    *(uint8_t*)0x7fff001fef9a = t646;
    *(uint8_t*)0x7fff001fef99 = t647;
    *(uint64_t*)0x7fff001fef98 = v7744;

    // 0x1419601a8: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t648;
    *(uint8_t*)0x7fff001fefb6 = t649;
    *(uint8_t*)0x7fff001fefb5 = t650;
    *(uint8_t*)0x7fff001fefb4 = t651;
    *(uint8_t*)0x7fff001fefb3 = t652;
    *(uint8_t*)0x7fff001fefb2 = t653;
    *(uint8_t*)0x7fff001fefb1 = t654;
    *(uint64_t*)0x7fff001fefb0 = v7789;

    // 0x1419601bf: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t655;
    *(uint8_t*)0x7fff001fefde = t656;
    *(uint8_t*)0x7fff001fefdd = t657;
    *(uint8_t*)0x7fff001fefdc = t658;
    *(uint8_t*)0x7fff001fefdb = t659;
    *(uint8_t*)0x7fff001fefda = t660;
    *(uint8_t*)0x7fff001fefd9 = t661;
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

    // 0x1404216d3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x16;
    *(uint64_t*)0x7fff001fee38 = 0x1404216d8;

    // 0x1404216e0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x16;
    *(uint64_t*)0x7fff001feff8 = 0x1404216e4;

    // 0x14008fb58: push rsi
    *(uint8_t*)0x7fff001feff7 = t662;
    *(uint8_t*)0x7fff001feff6 = t663;
    *(uint8_t*)0x7fff001feff5 = t664;
    *(uint8_t*)0x7fff001feff4 = t665;
    *(uint8_t*)0x7fff001feff3 = t666;
    *(uint8_t*)0x7fff001feff2 = t667;
    *(uint8_t*)0x7fff001feff1 = t668;
    *(uint64_t*)0x7fff001feff0 = v8004;

    // 0x14008fb59: push rbx
    *(uint8_t*)0x7fff001fefef = t669;
    *(uint8_t*)0x7fff001fefee = t670;
    *(uint8_t*)0x7fff001fefed = t671;
    *(uint8_t*)0x7fff001fefec = t672;
    *(uint8_t*)0x7fff001fefeb = t673;
    *(uint8_t*)0x7fff001fefea = t674;
    *(uint8_t*)0x7fff001fefe9 = t675;
    *(uint64_t*)0x7fff001fefe8 = v8034;

    // 0x14008fbcf: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xfb;
    *(uint64_t*)0x7fff001fefb8 = 0x14008fbd1;

    // 0xbeecab46ccdcd960: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t676;
    *(uint8_t*)0x7bd9150c5abd0462 = t676;

    // 0xbeecab46ccdcd962: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t677;
    *(uint8_t*)0x7bd9150c5abd0462 = t677;

    // 0xbeecab46ccdcd964: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t678;
    *(uint8_t*)0x7bd9150c5abd0462 = t678;

    // 0xbeecab46ccdcd966: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t679;
    *(uint8_t*)0x7bd9150c5abd0462 = t679;

    // 0xbeecab46ccdcd968: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t680;
    *(uint8_t*)0x7bd9150c5abd0462 = t680;

    // 0xbeecab46ccdcd96a: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t681;
    *(uint8_t*)0x7bd9150c5abd0462 = t681;

    // 0xbeecab46ccdcd96c: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t682;
    *(uint8_t*)0x7bd9150c5abd0462 = t682;

    // 0xbeecab46ccdcd96e: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t683;
    *(uint8_t*)0x7bd9150c5abd0462 = t683;

    // 0xbeecab46ccdcd970: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t684;
    *(uint8_t*)0x7bd9150c5abd0462 = t684;

    // 0xbeecab46ccdcd972: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t685;
    *(uint8_t*)0x7bd9150c5abd0462 = t685;

    // 0xbeecab46ccdcd974: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t686;
    *(uint8_t*)0x7bd9150c5abd0462 = t686;

    // 0xbeecab46ccdcd976: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t687;
    *(uint8_t*)0x7bd9150c5abd0462 = t687;

    // 0xbeecab46ccdcd978: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t688;
    *(uint8_t*)0x7bd9150c5abd0462 = t688;

    // 0xbeecab46ccdcd97a: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t689;
    *(uint8_t*)0x7bd9150c5abd0462 = t689;

    // 0xbeecab46ccdcd97c: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t690;
    *(uint8_t*)0x7bd9150c5abd0462 = t690;

    // 0xbeecab46ccdcd97e: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t691;
    *(uint8_t*)0x7bd9150c5abd0462 = t691;

    // 0xbeecab46ccdcd980: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t692;
    *(uint8_t*)0x7bd9150c5abd0462 = t692;

    // 0xbeecab46ccdcd982: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t693;
    *(uint8_t*)0x7bd9150c5abd0462 = t693;

    // 0xbeecab46ccdcd984: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t694;
    *(uint8_t*)0x7bd9150c5abd0462 = t694;

    // 0xbeecab46ccdcd986: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t695;
    *(uint8_t*)0x7bd9150c5abd0462 = t695;

    // 0xbeecab46ccdcd988: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t696;
    *(uint8_t*)0x7bd9150c5abd0462 = t696;

    // 0xbeecab46ccdcd98a: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t697;
    *(uint8_t*)0x7bd9150c5abd0462 = t697;

    // 0xbeecab46ccdcd98c: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t698;
    *(uint8_t*)0x7bd9150c5abd0462 = t698;

    // 0xbeecab46ccdcd98e: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t699;
    *(uint8_t*)0x7bd9150c5abd0462 = t699;

    // 0xbeecab46ccdcd990: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t700;
    *(uint8_t*)0x7bd9150c5abd0462 = t700;

    // 0xbeecab46ccdcd992: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t701;
    *(uint8_t*)0x7bd9150c5abd0462 = t701;

    // 0xbeecab46ccdcd994: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t702;
    *(uint8_t*)0x7bd9150c5abd0462 = t702;

    // 0xbeecab46ccdcd996: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t703;
    *(uint8_t*)0x7bd9150c5abd0462 = t703;

    // 0xbeecab46ccdcd998: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t704;
    *(uint8_t*)0x7bd9150c5abd0462 = t704;

    // 0xbeecab46ccdcd99a: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t705;
    *(uint8_t*)0x7bd9150c5abd0462 = t705;

    // 0xbeecab46ccdcd99c: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t706;
    *(uint8_t*)0x7bd9150c5abd0462 = t706;

    // 0xbeecab46ccdcd99e: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t707;
    *(uint8_t*)0x7bd9150c5abd0462 = t707;

    // 0xbeecab46ccdcd9a0: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t708;
    *(uint8_t*)0x7bd9150c5abd0462 = t708;

    // 0xbeecab46ccdcd9a2: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t709;
    *(uint8_t*)0x7bd9150c5abd0462 = t709;

    // 0xbeecab46ccdcd9a4: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t710;
    *(uint8_t*)0x7bd9150c5abd0462 = t710;

    // 0xbeecab46ccdcd9a6: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t711;
    *(uint8_t*)0x7bd9150c5abd0462 = t711;

    // 0xbeecab46ccdcd9a8: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t712;
    *(uint8_t*)0x7bd9150c5abd0462 = t712;

    // 0xbeecab46ccdcd9aa: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t713;
    *(uint8_t*)0x7bd9150c5abd0462 = t713;

    // 0xbeecab46ccdcd9ac: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t714;
    *(uint8_t*)0x7bd9150c5abd0462 = t714;

    // 0xbeecab46ccdcd9ae: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t715;
    *(uint8_t*)0x7bd9150c5abd0462 = t715;

    // 0xbeecab46ccdcd9b0: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t716;
    *(uint8_t*)0x7bd9150c5abd0462 = t716;

    // 0xbeecab46ccdcd9b2: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t717;
    *(uint8_t*)0x7bd9150c5abd0462 = t717;

    // 0xbeecab46ccdcd9b4: add byte ptr [rax], al
    *(uint8_t*)0x7bd9150c5abd0462 = t718;
    *(uint8_t*)0x7bd9150c5abd0462 = t718;
```
