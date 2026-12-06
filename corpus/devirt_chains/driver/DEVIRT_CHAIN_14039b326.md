# Devirtualized pseudocode — chain driver_14039b326

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039b326` |
| seed | `0x3042b8374eb3e718` |
| insns_emulated | `3355` |
| expected_insns | `989` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5d6b5e8ad0a3ce22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 952 |
| raw mem_writes | 5777 |
| stmts after lifting | 2259 |
| constant-only writes before fold | 1140 |
| constant-only writes after fold  | 1140 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 549 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.70 |

## Final register state (meta.final_regs)

```
   rax = 0x425c214b7dc19212
   rcx = 0xd6bb3c23af45357
   rdx = 0x5d6b5e8ad0a3bc58
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x5d6b5e8ad0a3ce24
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
   t83 = (v4895 ^ v4701)
   t84 = (v4913 ^ v4906)
   t85 = concat(0x0, ((v4927 == 1) ? 0x1 : 0x0))
   t86 = (v4944 ^ v4942)
   t87 = (v4946 * v4942)
   t88 = (v4957 >> 0x3c)
   t89 = (v4966 >> 0x20)
   t90 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t91 = (v4975 ^ v4953)
   t92 = (v4991 * v4942)
   t93 = (v4998 ^ v4701)
   t94 = (v5028 - v5020)
   t95 = (v5038 + v5030)
   t96 = (v5267 - v5063)
   t97 = (v5462 - v5063)
   t98 = (v5480 + v5472)
   t99 = (v5524 - v5516)
  t100 = (v5548 - v5540)
  t101 = (v5063 + v2792)
  t102 = (v5590 + v5582)
  t103 = zext<?>(v5640)
  t104 = zext<?>(v5643)
  t105 = zext<?>(v5653)
  t106 = zext<?>(v5656)
  t107 = zext<?>(v5664)
  t108 = zext<?>(v5673)
  t109 = zext<?>(v5682)
  t110 = zext<?>(v5690)
  t111 = zext<?>(v5699)
  t112 = zext<?>(v5708)
  t113 = zext<?>(v5717)
  t114 = (v5725 >> 0x1e)
  t115 = zext<?>(v5734)
  t116 = zext<?>(v5737)
  t117 = (v5745 >> 0x1d)
  t118 = zext<?>(v5754)
  t119 = concat(0x0, (((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v5787)
  t121 = zext<?>(v5798)
  t122 = zext<?>(v5807)
  t123 = (v5808 << 0x1e)
  t124 = (v5718 | v5818)
  t125 = zext<?>(v5832)
  t126 = zext<?>(v5840)
  t127 = (v5848 >> 0x3c)
  t128 = (v5857 >> 0x3b)
  t129 = concat(extract<63:8>(v5859), (extract<7:0>(v5859) & 0x8))
  t130 = concat(extract<63:8>(v5833), (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v5883)
  t132 = zext<?>(v5891)
  t133 = concat(extract<63:8>(v5892), ((v5905 == 1) ? 0x1 : 0x0))
  t134 = concat(0x0, ((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5905 == 1) ? 0x1 : 0x0)))
  t135 = concat(0x0, (((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5905 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)))
  t136 = concat(0x0, ((((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5905 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5859) & 0x8)))
  t137 = concat(extract<63:8>(v5850), (extract<7:0>(v5850) + zext<?>(v5932)))
  t138 = concat(extract<63:8>(v5850), ((extract<7:0>(v5850) + zext<?>(v5932)) - ((((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5905 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5859) & 0x8))))
  t139 = (v5969 & v5825)
  t140 = concat(extract<63:8>(v5850), (((extract<7:0>(v5850) + zext<?>(v5932)) - ((((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5905 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5859) & 0x8))) + 0x4))
  t141 = zext<?>(v5987)
  t142 = (v5988 << 0x3c)
  t143 = (v5971 | v5990)
  t144 = (v6013 - v5997)
  t145 = (v6029 + v6021)
  t146 = zext<?>(v6058)
  t147 = zext<?>(v6061)
  t148 = (v6062 + v6062)
  t149 = (v5638 + v6077)
  t150 = (v6079 - v6069)
  t151 = (v6081 & v6091)
  t152 = (v6100 >> 0x21)
  t153 = (v5638 >> 0x20)
  t154 = zext<?>(v6116)
  t155 = zext<?>(v6132)
  t156 = (v6083 & v6091)
  t157 = zext<?>(v6156)
  t158 = zext<?>(v6165)
  t159 = (v6166 << 0x21)
  t160 = (v6141 - v6050)
  t161 = (v6181 + v6174)
  t162 = (v6203 - v6050)
  t163 = -(v6050)
  t164 = (v6363 - v6365)
  t165 = (v6404 | v4828)
  t166 = concat(extract<63:8>(v6406), ((v6411 == 0) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v6406), (((v6411 == 0) ? 0x1 : 0x0) | 0x1))
  t168 = concat(extract<63:8>(v6406), ((((v6411 == 0) ? 0x1 : 0x0) | 0x1) & 0x33))
  t169 = zext<?>(v6430)
  t170 = (v6446 * v6367)
  t171 = (v6459 - v6457)
  t172 = (v6461 - v6453)
  t173 = (v6367 - v6453)
  t174 = (v6453 + v6457)
  t175 = (v6556 * v6558)
  t176 = zext<?>(v6580)
  t177 = zext<?>(v6588)
  t178 = zext<?>(v6601)
  t179 = zext<?>(v6606)
  t180 = zext<?>(v6614)
  t181 = (v6640 >> 0x1b)
  t182 = zext<?>(v6649)
  t183 = zext<?>(v6652)
  t184 = zext<?>(v6660)
  t185 = zext<?>(v6663)
  t186 = concat(0x0, (((~(v6697) & ~(v6701)) == 1) ? 0x1 : 0x0))
  t187 = zext<?>(v6715)
  t188 = zext<?>(v6731)
  t189 = zext<?>(v6740)
  t190 = (v6732 << 0x1b)
  t191 = (v6578 >> 0x36)
  t192 = zext<?>(v6778)
  t193 = concat(0x0, (((~(v6850) & ~(v6854)) == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6910)
  t195 = zext<?>(v6919)
  t196 = concat(0x0, ((v6940 == 1) ? 0x1 : 0x0))
  t197 = zext<?>(v6944)
  t198 = zext<?>(v6952)
  t199 = zext<?>(v6960)
  t200 = zext<?>(v6969)
  t201 = zext<?>(v6986)
  t202 = (v6995 & v6755)
  t203 = (v6987 << 0x36)
  t204 = (v6997 | v7004)
  t205 = (v7029 * v4570)
  t206 = (v7035 + v7031)
  t207 = (v7115 * v7103)
  t208 = (v7082 + v7122)
  t209 = (v7145 - v7126)
  t210 = (v7147 + v7089)
  t211 = (v7186 - v7184)
  t212 = (v7196 + v7188)
  t213 = (v7184 + v2792)
  t214 = (v7243 + v7235)
  t215 = (v7276 + v7268)
  t216 = (v7330 - v7220)
  t217 = (v7344 + v7352)
  t218 = (v7375 - v7122)
  t219 = -(v7411)
  t220 = (v7460 + v7452)
  t221 = (v7485 + v7352)
  t222 = (v7403 - v7411)
  t223 = (v7574 - v7391)
  t224 = (v7613 - v7615)
  t225 = (v7634 + v7615)
  t226 = (v7727 - v7615)
  t227 = (v7737 + v7615)
  t228 = (v7776 + v7768)
  t229 = (v7805 + v7391)
  t230 = (v7873 * v4570)
  t231 = (v7875 + v2972)
  t232 = (v7935 + v7927)
  t233 = (v7937 + v5617)
  t234 = (v8095 * v8093)
  t235 = (v8101 >> 0x20)
  t236 = (v8110 >> 0x3c)
  t237 = (v8103 >> (zext<64>(extract<7:0>(v8112)) & 0x3f))
  t238 = (v8119 ^ v8097)
  t239 = (v8126 * v8093)
  t240 = (v8133 ^ v8091)
  t241 = concat(extract<63:8>(v8031), vip_ctx_208)
  t242 = (v8148 * v8137)
  t243 = (v8154 ^ v8091)
  t244 = (v8156 ^ v8150)
  t245 = (v8170 * v8137)
  t246 = (v8176 - v8172)
  t247 = extract<63:56>(v2048)
  t248 = extract<55:48>(v2048)
  t249 = extract<47:40>(v2048)
  t250 = extract<39:32>(v2048)
  t251 = extract<31:24>(v2048)
  t252 = extract<23:16>(v2048)
  t253 = extract<15:8>(v2048)
  t254 = extract<63:56>(v2050)
  t255 = extract<55:48>(v2050)
  t256 = extract<47:40>(v2050)
  t257 = extract<39:32>(v2050)
  t258 = extract<31:24>(v2050)
  t259 = extract<23:16>(v2050)
  t260 = extract<15:8>(v2050)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2058)
  t269 = extract<55:48>(v2058)
  t270 = extract<47:40>(v2058)
  t271 = extract<39:32>(v2058)
  t272 = extract<31:24>(v2058)
  t273 = extract<23:16>(v2058)
  t274 = extract<15:8>(v2058)
  t275 = extract<63:56>(v2056)
  t276 = extract<55:48>(v2056)
  t277 = extract<47:40>(v2056)
  t278 = extract<39:32>(v2056)
  t279 = extract<31:24>(v2056)
  t280 = extract<23:16>(v2056)
  t281 = extract<15:8>(v2056)
  t282 = extract<63:56>(v2051)
  t283 = extract<55:48>(v2051)
  t284 = extract<47:40>(v2051)
  t285 = extract<39:32>(v2051)
  t286 = extract<31:24>(v2051)
  t287 = extract<23:16>(v2051)
  t288 = extract<15:8>(v2051)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2055)
  t297 = extract<55:48>(v2055)
  t298 = extract<47:40>(v2055)
  t299 = extract<39:32>(v2055)
  t300 = extract<31:24>(v2055)
  t301 = extract<23:16>(v2055)
  t302 = extract<15:8>(v2055)
  t303 = extract<63:56>(v2057)
  t304 = extract<55:48>(v2057)
  t305 = extract<47:40>(v2057)
  t306 = extract<39:32>(v2057)
  t307 = extract<31:24>(v2057)
  t308 = extract<23:16>(v2057)
  t309 = extract<15:8>(v2057)
  t310 = extract<63:56>(v2403)
  t311 = extract<55:48>(v2403)
  t312 = extract<47:40>(v2403)
  t313 = extract<39:32>(v2403)
  t314 = extract<31:24>(v2403)
  t315 = extract<23:16>(v2403)
  t316 = extract<15:8>(v2403)
  t317 = extract<63:56>(v2059)
  t318 = extract<55:48>(v2059)
  t319 = extract<47:40>(v2059)
  t320 = extract<39:32>(v2059)
  t321 = extract<31:24>(v2059)
  t322 = extract<23:16>(v2059)
  t323 = extract<15:8>(v2059)
  t324 = extract<63:56>(v2049)
  t325 = extract<55:48>(v2049)
  t326 = extract<47:40>(v2049)
  t327 = extract<39:32>(v2049)
  t328 = extract<31:24>(v2049)
  t329 = extract<23:16>(v2049)
  t330 = extract<15:8>(v2049)
  t331 = extract<63:56>(v2805)
  t332 = extract<55:48>(v2805)
  t333 = extract<47:40>(v2805)
  t334 = extract<39:32>(v2805)
  t335 = extract<31:24>(v2805)
  t336 = extract<23:16>(v2805)
  t337 = extract<15:8>(v2805)
  t338 = extract<63:56>(v2818)
  t339 = extract<55:48>(v2818)
  t340 = extract<47:40>(v2818)
  t341 = extract<39:32>(v2818)
  t342 = extract<31:24>(v2818)
  t343 = extract<23:16>(v2818)
  t344 = extract<15:8>(v2818)
  t345 = extract<63:56>(v2844)
  t346 = extract<55:48>(v2844)
  t347 = extract<47:40>(v2844)
  t348 = extract<39:32>(v2844)
  t349 = extract<31:24>(v2844)
  t350 = extract<23:16>(v2844)
  t351 = extract<15:8>(v2844)
  t352 = extract<63:56>(v2955)
  t353 = extract<55:48>(v2955)
  t354 = extract<47:40>(v2955)
  t355 = extract<39:32>(v2955)
  t356 = extract<31:24>(v2955)
  t357 = extract<23:16>(v2955)
  t358 = extract<15:8>(v2955)
  t359 = extract<63:56>(v2974)
  t360 = extract<55:48>(v2974)
  t361 = extract<47:40>(v2974)
  t362 = extract<39:32>(v2974)
  t363 = extract<31:24>(v2974)
  t364 = extract<23:16>(v2974)
  t365 = extract<15:8>(v2974)
  t366 = extract<63:56>(v3000)
  t367 = extract<55:48>(v3000)
  t368 = extract<47:40>(v3000)
  t369 = extract<39:32>(v3000)
  t370 = extract<31:24>(v3000)
  t371 = extract<23:16>(v3000)
  t372 = extract<15:8>(v3000)
  t373 = extract<63:56>(v3013)
  t374 = extract<55:48>(v3013)
  t375 = extract<47:40>(v3013)
  t376 = extract<39:32>(v3013)
  t377 = extract<31:24>(v3013)
  t378 = extract<23:16>(v3013)
  t379 = extract<15:8>(v3013)
  t380 = extract<63:56>(v3026)
  t381 = extract<55:48>(v3026)
  t382 = extract<47:40>(v3026)
  t383 = extract<39:32>(v3026)
  t384 = extract<31:24>(v3026)
  t385 = extract<23:16>(v3026)
  t386 = extract<15:8>(v3026)
  t387 = extract<63:56>(v3039)
  t388 = extract<55:48>(v3039)
  t389 = extract<47:40>(v3039)
  t390 = extract<39:32>(v3039)
  t391 = extract<31:24>(v3039)
  t392 = extract<23:16>(v3039)
  t393 = extract<15:8>(v3039)
  t394 = extract<63:56>(v3052)
  t395 = extract<55:48>(v3052)
  t396 = extract<47:40>(v3052)
  t397 = extract<39:32>(v3052)
  t398 = extract<31:24>(v3052)
  t399 = extract<23:16>(v3052)
  t400 = extract<15:8>(v3052)
  t401 = extract<63:56>(v4453)
  t402 = extract<55:48>(v4453)
  t403 = extract<47:40>(v4453)
  t404 = extract<39:32>(v4453)
  t405 = extract<31:24>(v4453)
  t406 = extract<23:16>(v4453)
  t407 = extract<15:8>(v4453)
  t408 = (v4548 - v4555)
  t409 = (extract<31:0>(v4567) & extract<31:0>(v4495))
  t410 = extract<63:56>(v4570)
  t411 = extract<55:48>(v4570)
  t412 = extract<47:40>(v4570)
  t413 = extract<39:32>(v4570)
  t414 = extract<31:24>(v4569)
  t415 = extract<23:16>(v4569)
  t416 = extract<15:8>(v4569)
  t417 = extract<63:56>(v4828)
  t418 = extract<55:48>(v4828)
  t419 = extract<47:40>(v4828)
  t420 = extract<39:32>(v4828)
  t421 = extract<31:24>(v4828)
  t422 = extract<23:16>(v4828)
  t423 = extract<15:8>(v4828)
  t424 = extract<63:56>(v4922)
  t425 = extract<55:48>(v4922)
  t426 = extract<47:40>(v4922)
  t427 = extract<39:32>(v4922)
  t428 = extract<31:24>(v4922)
  t429 = extract<23:16>(v4922)
  t430 = extract<15:8>(v4922)
  t431 = extract<63:56>(v5002)
  t432 = extract<55:48>(v5002)
  t433 = extract<47:40>(v5002)
  t434 = extract<39:32>(v5002)
  t435 = extract<31:24>(v5002)
  t436 = extract<23:16>(v5002)
  t437 = extract<15:8>(v5002)
  t438 = extract<63:56>(v5617)
  t439 = extract<55:48>(v5617)
  t440 = extract<47:40>(v5617)
  t441 = extract<39:32>(v5617)
  t442 = extract<31:24>(v5617)
  t443 = extract<23:16>(v5617)
  t444 = extract<15:8>(v5617)
  t445 = extract<31:0>(v5638)
  t446 = (v5640 & 0x3fffffff)
  t447 = (v5653 & 0x1f394648)
  t448 = (v5656 + v5656)
  t449 = (0x1f394648 + extract<31:0>(v5638))
  t450 = (v5673 & 0x3fffffff)
  t451 = -(v5664)
  t452 = (v5690 + extract<31:0>(v5638))
  t453 = (v5699 + 0x1f394648)
  t454 = (v5708 & 0x3fffffff)
  t455 = extract<31:0>(v5727)
  t456 = (v5734 & 0x3fffffff)
  t457 = (extract<31:0>(v5747) & 0x38576234)
  t458 = (v5717 - v5682)
  t459 = (v5682 - v5643)
  t460 = ((extract<31:0>(v5727) + 0x1c2bb11a) + zext<?>(v5781))
  t461 = (v5787 - v5754)
  t462 = (v5798 - extract<31:0>(v5777))
  t463 = (v5807 & 0x3fffffff)
  t464 = (v5787 & 0x3fffffff)
  t465 = (v5832 - v5840)
  t466 = (v5754 | extract<31:0>(v5777))
  t467 = -(v5883)
  t468 = (v5891 & 0x3fffffff)
  t469 = (v5840 - v5737)
  t470 = (((extract<7:0>(v5850) + zext<?>(v5932)) - ((((((~(v5771) & ~(v5775)) == 1) ? 0x1 : 0x0) & ((v5905 == 1) ? 0x1 : 0x0)) | (((~(v5875) & ~(v5879)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5859) & 0x8))) + 0x4)
  t471 = zext<?>(v5986)
  t472 = (v6058 & 0x9d2c36fb)
  t473 = (extract<31:0>(v6109) & 0x731f7d0b)
  t474 = (v6093 - v6077)
  t475 = (extract<31:0>(v6102) + zext<?>(v6126))
  t476 = (v6093 - v6141)
  t477 = (v6132 - (v6116 + zext<?>(v6150)))
  t478 = (v6156 + 0x798fbe85)
  t479 = extract<63:56>(v6344)
  t480 = extract<55:48>(v6344)
  t481 = extract<47:40>(v6344)
  t482 = extract<39:32>(v6344)
  t483 = extract<31:24>(v6344)
  t484 = extract<23:16>(v6344)
  t485 = extract<15:8>(v6344)
  t486 = ((((v6411 == 0) ? 0x1 : 0x0) | 0x1) & 0x33)
  t487 = zext<?>(v6429)
  t488 = extract<63:56>(v6431)
  t489 = extract<55:48>(v6431)
  t490 = extract<47:40>(v6431)
  t491 = extract<39:32>(v6431)
  t492 = extract<31:24>(v6430)
  t493 = extract<23:16>(v6430)
  t494 = extract<15:8>(v6430)
  t495 = extract<63:56>(v6528)
  t496 = extract<55:48>(v6528)
  t497 = extract<47:40>(v6528)
  t498 = extract<39:32>(v6528)
  t499 = extract<31:24>(v6528)
  t500 = extract<23:16>(v6528)
  t501 = extract<15:8>(v6528)
  t502 = extract<31:0>(v6578)
  t503 = (v6601 & 0x7ffffff)
  t504 = (v6588 & 0x7ffffff)
  t505 = extract<31:0>(v6642)
  t506 = (v6649 & 0x7ffffff)
  t507 = -(v6614)
  t508 = (v6660 & 0x7ffffff)
  t509 = -(extract<31:0>(v6703))
  t510 = (0x7ffffff & v6731)
  t511 = extract<31:0>(v6769)
  t512 = (v6740 - v6715)
  t513 = extract<63:56>(v6858)
  t514 = extract<55:48>(v6858)
  t515 = extract<47:40>(v6858)
  t516 = extract<39:32>(v6858)
  t517 = extract<31:24>(v6858)
  t518 = extract<23:16>(v6858)
  t519 = extract<15:8>(v6858)
  t520 = extract<63:56>(v6871)
  t521 = extract<55:48>(v6871)
  t522 = extract<47:40>(v6871)
  t523 = extract<39:32>(v6871)
  t524 = extract<31:24>(v6871)
  t525 = extract<23:16>(v6871)
  t526 = extract<15:8>(v6871)
  t527 = extract<63:56>(v6884)
  t528 = extract<55:48>(v6884)
  t529 = extract<47:40>(v6884)
  t530 = extract<39:32>(v6884)
  t531 = extract<31:24>(v6884)
  t532 = extract<23:16>(v6884)
  t533 = extract<15:8>(v6884)
  t534 = extract<63:56>(v6568)
  t535 = extract<55:48>(v6568)
  t536 = extract<47:40>(v6568)
  t537 = extract<39:32>(v6568)
  t538 = extract<31:24>(v6568)
  t539 = extract<23:16>(v6568)
  t540 = extract<15:8>(v6568)
  t541 = (v6663 + extract<31:0>(v6703))
  t542 = -(v6910)
  t543 = (v6919 & 0x7ffffff)
  t544 = (extract<31:0>(v6942) & extract<31:0>(v6703))
  t545 = (v6944 | extract<31:0>(v6908))
  t546 = (v6952 + v6778)
  t547 = (v6969 - v6960)
  t548 = extract<63:56>(v7011)
  t549 = extract<55:48>(v7011)
  t550 = extract<47:40>(v7011)
  t551 = extract<39:32>(v7011)
  t552 = extract<31:24>(v7011)
  t553 = extract<23:16>(v7011)
  t554 = extract<15:8>(v7011)
  t555 = extract<63:56>(v7126)
  t556 = extract<55:48>(v7126)
  t557 = extract<47:40>(v7126)
  t558 = extract<39:32>(v7126)
  t559 = extract<31:24>(v7126)
  t560 = extract<23:16>(v7126)
  t561 = extract<15:8>(v7126)
  t562 = extract<63:56>(v7155)
  t563 = extract<55:48>(v7155)
  t564 = extract<47:40>(v7155)
  t565 = extract<39:32>(v7155)
  t566 = extract<31:24>(v7155)
  t567 = extract<23:16>(v7155)
  t568 = extract<15:8>(v7155)
  t569 = extract<63:56>(v7638)
  t570 = extract<55:48>(v7638)
  t571 = extract<47:40>(v7638)
  t572 = extract<39:32>(v7638)
  t573 = extract<31:24>(v7638)
  t574 = extract<23:16>(v7638)
  t575 = extract<15:8>(v7638)
  t576 = extract<63:56>(v7675)
  t577 = extract<55:48>(v7675)
  t578 = extract<47:40>(v7675)
  t579 = extract<39:32>(v7675)
  t580 = extract<31:24>(v7675)
  t581 = extract<23:16>(v7675)
  t582 = extract<15:8>(v7675)
  t583 = extract<63:56>(v7741)
  t584 = extract<55:48>(v7741)
  t585 = extract<47:40>(v7741)
  t586 = extract<39:32>(v7741)
  t587 = extract<31:24>(v7741)
  t588 = extract<23:16>(v7741)
  t589 = extract<15:8>(v7741)
  t590 = extract<63:56>(v7786)
  t591 = extract<55:48>(v7786)
  t592 = extract<47:40>(v7786)
  t593 = extract<39:32>(v7786)
  t594 = extract<31:24>(v7786)
  t595 = extract<23:16>(v7786)
  t596 = extract<15:8>(v7786)
  t597 = extract<63:56>(v7815)
  t598 = extract<55:48>(v7815)
  t599 = extract<47:40>(v7815)
  t600 = extract<39:32>(v7815)
  t601 = extract<31:24>(v7815)
  t602 = extract<23:16>(v7815)
  t603 = extract<15:8>(v7815)
  t604 = extract<63:56>(v8001)
  t605 = extract<55:48>(v8001)
  t606 = extract<47:40>(v8001)
  t607 = extract<39:32>(v8001)
  t608 = extract<31:24>(v8001)
  t609 = extract<23:16>(v8001)
  t610 = extract<15:8>(v8001)
  t611 = extract<63:56>(v8031)
  t612 = extract<55:48>(v8031)
  t613 = extract<47:40>(v8031)
  t614 = extract<39:32>(v8031)
  t615 = extract<31:24>(v8031)
  t616 = extract<23:16>(v8031)
  t617 = extract<15:8>(v8031)
  t618 = extract<7:0>(v8172)
  t619 = (0x2 * extract<7:0>(v8172))
  t620 = (0x3 * extract<7:0>(v8172))
  t621 = (0x4 * extract<7:0>(v8172))
  t622 = (0x5 * extract<7:0>(v8172))
  t623 = (0x6 * extract<7:0>(v8172))
  t624 = (0x7 * extract<7:0>(v8172))
  t625 = (0x8 * extract<7:0>(v8172))
  t626 = (0x9 * extract<7:0>(v8172))
  t627 = (0xa * extract<7:0>(v8172))
  t628 = (0xb * extract<7:0>(v8172))
  t629 = (0xc * extract<7:0>(v8172))
  t630 = (0xd * extract<7:0>(v8172))
  t631 = (0xe * extract<7:0>(v8172))
  t632 = (0xf * extract<7:0>(v8172))
  t633 = (0x10 * extract<7:0>(v8172))
  t634 = (0x11 * extract<7:0>(v8172))
  t635 = (0x12 * extract<7:0>(v8172))
  t636 = (0x13 * extract<7:0>(v8172))
  t637 = (0x14 * extract<7:0>(v8172))
  t638 = (0x15 * extract<7:0>(v8172))
  t639 = (0x16 * extract<7:0>(v8172))
  t640 = (0x17 * extract<7:0>(v8172))
  t641 = (0x18 * extract<7:0>(v8172))
  t642 = (0x19 * extract<7:0>(v8172))
  t643 = (0x1a * extract<7:0>(v8172))
  t644 = (0x1b * extract<7:0>(v8172))
  t645 = (0x1c * extract<7:0>(v8172))
  t646 = (0x1d * extract<7:0>(v8172))
  t647 = (0x1e * extract<7:0>(v8172))
  t648 = (0x1f * extract<7:0>(v8172))
  t649 = (0x20 * extract<7:0>(v8172))
  t650 = (0x21 * extract<7:0>(v8172))
  t651 = (0x22 * extract<7:0>(v8172))
  t652 = (0x23 * extract<7:0>(v8172))
  t653 = (0x24 * extract<7:0>(v8172))
  t654 = (0x25 * extract<7:0>(v8172))
  t655 = (0x26 * extract<7:0>(v8172))
  t656 = (0x27 * extract<7:0>(v8172))
  t657 = (0x28 * extract<7:0>(v8172))
  t658 = (0x29 * extract<7:0>(v8172))
  t659 = (0x2a * extract<7:0>(v8172))
  t660 = (0x2b * extract<7:0>(v8172))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141215567: mov rax, qword ptr [r12]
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

    // 0x14195f625: add rsi, rax
    rsi = v3854;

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

    // 0x14195f6de: add rdx, rax
    rdx = v4059;

    // 0x14195f705: sub rdi, r11
    rdi = v4136;

    // 0x14195f715: add rax, rcx
    rax = v4066;

    // 0x14195f718: add rax, r11
    rax = v4166;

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

    // 0x14195f98c: xor r12, rdx
    r12 = t83;

    // 0x14195f99c: xor r11, r12
    r11 = t84;

    // 0x14195f9a6: sete r13b
    r13 = t85;

    // 0x14195f9b4: mov r15, rbx
    r15 = v4592;

    // 0x14195f9b7: xor r15, r14
    r15 = t86;

    // 0x14195f9ba: imul r15, r14
    r15 = t87;

    // 0x14195f9be: mov rcx, r15
    rcx = v4953;

    // 0x14195f9c1: shr rcx, 0x3c
    rcx = t88;

    // 0x14195f9c5: mov r12, r15
    r12 = v4953;

    // 0x14195f9c8: shr r12, 0x20
    r12 = t89;

    // 0x14195f9cc: shr r12, cl
    r12 = t90;

    // 0x14195f9d6: xor r12, r15
    r12 = t91;

    // 0x14195f9d9: imul r12, r14
    r12 = t92;

    // 0x14195f9dd: xor r12, rdx
    r12 = t93;

    // 0x14195f9e7: add rdi, rax
    rdi = v4788;

    // 0x14195f9ea: mov rax, r12
    rax = v5002;

    // 0x14195f9ed: sub rax, rdi
    rax = t94;

    // 0x14195f9fa: add rdx, rax
    rdx = t95;

    // 0x14195fa08: add rdx, rdi
    rdx = v5020;

    // 0x14195fa15: mov r11, qword ptr [rbp - 0x98]
    r11 = v2987;

    // 0x14195fa1c: mov r10, r11
    r10 = v5073;

    // 0x14195fa1f: xor r10, rdi
    r10 = v5071;

    // 0x14195fa26: mov rcx, r10
    rcx = v5084;

    // 0x14195fa2d: mov rax, r10
    rax = v5084;

    // 0x14195fa37: mov r14, r11
    r14 = v5073;

    // 0x14195fa44: xor r14, r15
    r14 = v5115;

    // 0x14195fa4b: mov rcx, r14
    rcx = v5124;

    // 0x14195fa52: mov r12, r14
    r12 = v5124;

    // 0x14195fa7a: mov r10, r11
    r10 = v5073;

    // 0x14195fa87: xor r10, r14
    r10 = v5193;

    // 0x14195fa8e: mov rcx, r10
    rcx = v5202;

    // 0x14195fa95: mov r15, r10
    r15 = v5202;

    // 0x14195fac6: sub r10, rdx
    r10 = t96;

    // 0x14195fadc: mov r14, r11
    r14 = v5073;

    // 0x14195fae9: xor r14, r15
    r14 = v5305;

    // 0x14195faf0: mov rcx, r14
    rcx = v5314;

    // 0x14195faf7: mov r12, r14
    r12 = v5314;

    // 0x14195fb2c: mov r12, r8
    r12 = v5384;

    // 0x14195fb2f: mov rdi, r11
    rdi = v5073;

    // 0x14195fb3c: xor rdi, r8
    rdi = v5395;

    // 0x14195fb43: mov rcx, rdi
    rcx = v5404;

    // 0x14195fb4a: mov r11, rdi
    r11 = v5404;

    // 0x14195fb65: mov rcx, r11
    rcx = v5444;

    // 0x14195fb68: sub rcx, rdx
    rcx = t97;

    // 0x14195fb6b: sub rcx, r10
    rcx = v5464;

    // 0x14195fb78: add rax, rcx
    rax = t98;

    // 0x14195fb7e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2903;

    // 0x14195fb85: mov r11, qword ptr [rbp - 0x40]
    r11 = v3595;

    // 0x14195fb90: lea rdi, [rdx + r10]
    rdi = v5063;

    // 0x14195fb94: add rdi, rax
    rdi = v5514;

    // 0x14195fba1: sub r8, rdi
    r8 = t99;

    // 0x14195fbab: add rdi, r8
    rdi = v5516;

    // 0x14195fbb8: sub rcx, rdi
    rcx = t100;

    // 0x14195fbbb: add rdx, qword ptr [rbp - 0x78]
    rdx = t101;

    // 0x14195fbbf: add rdx, r10
    rdx = v5558;

    // 0x14195fbc2: add rdx, rax
    rdx = v5566;

    // 0x14195fbc5: add rdx, r8
    rdx = v5574;

    // 0x14195fbd2: add rax, rdx
    rax = t102;

    // 0x14195fbe1: add rax, rcx
    rax = v5592;

    // 0x14195fbed: mov r11, qword ptr [rbp - 0x38]
    r11 = v2955;

    // 0x14195fbf1: mov r14d, r11d
    r14 = t103;

    // 0x14195fbf4: and r14d, edx
    r14 = t104;

    // 0x14195fbfd: mov eax, r11d
    rax = t105;

    // 0x14195fc00: and eax, r15d
    rax = t106;

    // 0x14195fc03: add eax, eax
    rax = t107;

    // 0x14195fc05: add r15d, r11d
    r15 = t108;

    // 0x14195fc08: and r15d, edx
    r15 = t109;

    // 0x14195fc0b: neg eax
    rax = t110;

    // 0x14195fc0d: add eax, r11d
    rax = t111;

    // 0x14195fc10: add eax, 0x1f394648
    rax = t112;

    // 0x14195fc15: and eax, edx
    rax = t113;

    // 0x14195fc17: mov rcx, r11
    rcx = v5638;

    // 0x14195fc1a: shr rcx, 0x1e
    rcx = t114;

    // 0x14195fc1e: mov edi, ecx
    rdi = t115;

    // 0x14195fc20: and edi, edx
    rdi = t116;

    // 0x14195fc22: mov r10, r11
    r10 = v5638;

    // 0x14195fc25: shr r10, 0x1d
    r10 = t117;

    // 0x14195fc29: and r10d, 0x38576234
    r10 = t118;

    // 0x14195fc36: seta r8b
    r8 = t119;

    // 0x14195fc3d: adc ecx, 0x1c2bb11a
    rcx = t120;

    // 0x14195fc43: mov r14d, ecx
    r14 = t120;

    // 0x14195fc46: sub r14d, r10d
    r14 = t121;

    // 0x14195fc49: sub r14d, r8d
    r14 = t122;

    // 0x14195fc4c: mov r15d, r14d
    r15 = t122;

    // 0x14195fc4f: shl r14, 0x1e
    r14 = t123;

    // 0x14195fc53: or rax, r14
    rax = t124;

    // 0x14195fc56: and r15d, edx
    r15 = t125;

    // 0x14195fc59: and ecx, edx
    rcx = t126;

    // 0x14195fc5b: mov rdx, r11
    rdx = v5638;

    // 0x14195fc5e: shr rdx, 0x3c
    rdx = t127;

    // 0x14195fc62: mov r14, r11
    r14 = v5638;

    // 0x14195fc65: shr r14, 0x3b
    r14 = t128;

    // 0x14195fc69: and r14b, 8
    r14 = t129;

    // 0x14195fc70: seta r15b
    r15 = t130;

    // 0x14195fc74: or r10d, r8d
    r10 = t131;

    // 0x14195fc77: neg r10d
    r10 = t132;

    // 0x14195fc81: sete r10b
    r10 = t133;

    // 0x14195fc85: and r8b, r10b
    r8 = t134;

    // 0x14195fc88: or r8b, r15b
    r8 = t135;

    // 0x14195fc8b: or r8b, r14b
    r8 = t136;

    // 0x14195fc90: adc dl, 0
    rdx = t137;

    // 0x14195fc9d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4196;

    // 0x14195fca8: sub dl, r8b
    rdx = t138;

    // 0x14195fcb5: and rcx, rax
    rcx = t139;

    // 0x14195fcb8: add dl, 4
    rdx = t140;

    // 0x14195fcbb: movzx eax, dl
    rax = t141;

    // 0x14195fcbe: shl rax, 0x3c
    rax = t142;

    // 0x14195fcc2: or rcx, rax
    rcx = t143;

    // 0x14195fcd6: sub rdx, rcx
    rdx = t144;

    // 0x14195fce3: add rax, rdx
    rax = t145;

    // 0x14195fce6: or r13, qword ptr [rbp - 0x48]
    r13 = v4796;

    // 0x14195fcee: add rax, rcx
    rax = v5997;

    // 0x14195fcf1: mov ecx, r11d
    rcx = t146;

    // 0x14195fcf4: and ecx, 0x9d2c36fb
    rcx = t147;

    // 0x14195fcfa: add rcx, rcx
    rcx = t148;

    // 0x14195fd07: lea rdx, [r11 + rsi]
    rdx = t149;

    // 0x14195fd0b: mov rdi, rdx
    rdi = v6079;

    // 0x14195fd0e: sub rdx, rcx
    rdx = t150;

    // 0x14195fd1b: and rdi, rcx
    rdi = t151;

    // 0x14195fd1e: mov r8, r11
    r8 = v5638;

    // 0x14195fd21: shr r8, 0x21
    r8 = t152;

    // 0x14195fd25: shr r11, 0x20
    r11 = t153;

    // 0x14195fd29: and r11d, 0x731f7d0b
    r11 = t154;

    // 0x14195fd33: adc r8d, 0
    r8 = t155;

    // 0x14195fd37: and rdx, rcx
    rdx = t156;

    // 0x14195fd3d: sbb r8d, r11d
    r8 = t157;

    // 0x14195fd40: add r8d, 0x798fbe85
    r8 = t158;

    // 0x14195fd47: shl r8, 0x21
    r8 = t159;

    // 0x14195fd4b: sub rdx, rax
    rdx = t160;

    // 0x14195fd4e: add rdx, r8
    rdx = t161;

    // 0x14195fd51: mov r8, qword ptr [rbp - 0x80]
    r8 = v5277;

    // 0x14195fd59: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x14195fd5d: sub rdi, rax
    rdi = t162;

    // 0x14195fd69: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3624;

    // 0x14195fd70: mov rsi, r11
    rsi = v6230;

    // 0x14195fd76: sub rsi, rax
    rsi = t163;

    // 0x14195fd79: add rax, rdx
    rax = v6050;

    // 0x14195fd7c: mov rcx, rdi
    rcx = v6205;

    // 0x14195fd7f: sub rcx, rdx
    rcx = v6257;

    // 0x14195fd82: sub rsi, rdx
    rsi = v6241;

    // 0x14195fd85: mov rdx, rcx
    rdx = v6259;

    // 0x14195fd93: add rax, rcx
    rax = v6249;

    // 0x14195fd96: sub rsi, rcx
    rsi = v6267;

    // 0x14195fd99: sub rdx, rcx
    rdx = v6275;

    // 0x14195fda0: add rax, rsi
    rax = v6292;

    // 0x14195fda3: mov rcx, rdx
    rcx = v6308;

    // 0x14195fda6: sub rcx, rsi
    rcx = v6328;

    // 0x14195fda9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5600;

    // 0x14195fdb1: add rcx, rax
    rcx = v6320;

    // 0x14195fdb8: mov r9, qword ptr [rbp - 0x28]
    r9 = v2818;

    // 0x14195fdbc: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3000;

    // 0x14195fdc0: sub r9, rdx
    r9 = t164;

    // 0x14195fdc3: or r12, r8
    r12 = v6197;

    // 0x14195fdd3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4922;

    // 0x14195fdda: or rcx, qword ptr [rbp - 0xd0]
    rcx = t165;

    // 0x14195fde1: setne cl
    rcx = t166;

    // 0x14195fde4: or cl, sil
    rcx = t167;

    // 0x14195fde7: and cl, al
    rcx = t168;

    // 0x14195fde9: movzx ecx, cl
    rcx = t169;

    // 0x14195fdf0: mov rax, r12
    rax = v6375;

    // 0x14195fdf3: or rax, rcx
    rax = v6431;

    // 0x14195fdf6: imul rax, r9
    rax = t170;

    // 0x14195fdfa: mov rcx, rdx
    rcx = v6365;

    // 0x14195fdfd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3026;

    // 0x14195fe04: sub rdx, rcx
    rdx = t171;

    // 0x14195fe07: sub rdx, rax
    rdx = t172;

    // 0x14195fe0a: sub r9, rax
    r9 = t173;

    // 0x14195fe0d: add rax, rcx
    rax = t174;

    // 0x14195fe1b: add rax, rdx
    rax = v6485;

    // 0x14195fe1e: sub r9, rdx
    r9 = v6477;

    // 0x14195fe25: add r9, rax
    r9 = v6508;

    // 0x14195fe2c: mov rax, rdi
    rax = v6338;

    // 0x14195fe2f: or rax, rbx
    rax = v5534;

    // 0x14195fe3c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2844;

    // 0x14195fe40: imul r10, rcx
    r10 = t175;

    // 0x14195fe48: add r10, rcx
    r10 = v6558;

    // 0x14195fe4e: mov r13, qword ptr [rbp - 0x68]
    r13 = v3039;

    // 0x14195fe52: or eax, r13d
    rax = t176;

    // 0x14195fe55: lea edi, [r11 + r13]
    rdi = t177;

    // 0x14195fe59: mov r14d, edi
    r14 = t177;

    // 0x14195fe5e: mov eax, r13d
    rax = t178;

    // 0x14195fe66: and eax, ecx
    rax = t179;

    // 0x14195fe68: and r14d, ecx
    r14 = t180;

    // 0x14195fe73: mov rcx, r11
    rcx = v6230;

    // 0x14195fe7a: mov rdx, r13
    rdx = v6578;

    // 0x14195fe7d: shr rdx, 0x1b
    rdx = t181;

    // 0x14195fe81: mov r15d, edx
    r15 = t182;

    // 0x14195fe84: and r15d, r9d
    r15 = t183;

    // 0x14195fe87: lea r12d, [rcx + rdx]
    r12 = t184;

    // 0x14195fe8b: or edx, ecx
    rdx = t185;

    // 0x14195fe9c: seta bl
    rbx = t186;

    // 0x14195fe9f: add r12d, r8d
    r12 = t184;

    // 0x14195fea2: mov esi, r12d
    rsi = t184;

    // 0x14195fea5: and esi, r9d
    rsi = t187;

    // 0x14195feab: sub r12d, ebx
    r12 = t188;

    // 0x14195feae: and r9d, r12d
    r9 = t189;

    // 0x14195feb1: shl r12, 0x1b
    r12 = t190;

    // 0x14195feb5: or rdi, r12
    rdi = v6748;

    // 0x14195febc: shr r13, 0x36
    r13 = t191;

    // 0x14195fec3: or r12d, r13d
    r12 = t192;

    // 0x14195fee9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x14195fef0: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5617;

    // 0x14195fef7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6344;

    // 0x14195feff: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6528;

    // 0x14195ff0b: seta al
    rax = t193;

    // 0x14195ff0e: add edx, ebx
    rdx = t194;

    // 0x14195ff10: neg edx
    rdx = t195;

    // 0x14195ff1a: sete cl
    rcx = t196;

    // 0x14195ff1d: and ecx, ebx
    rcx = t197;

    // 0x14195ff1f: or ecx, eax
    rcx = t198;

    // 0x14195ff21: add ecx, r12d
    rcx = t199;

    // 0x14195ff24: add r11d, r13d
    r11 = t200;

    // 0x14195ff27: add r11d, r15d
    r11 = t200;

    // 0x14195ff2a: sub r11d, ecx
    r11 = t201;

    // 0x14195ff37: and rcx, rdi
    rcx = t202;

    // 0x14195ff3a: shl r11, 0x36
    r11 = t203;

    // 0x14195ff3e: or rcx, r11
    rcx = t204;

    // 0x14195ff4f: imul rsi, qword ptr [rbp - 0xa8]
    rsi = t205;

    // 0x14195ff61: add rax, rsi
    rax = t206;

    // 0x14195ff64: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4796;

    // 0x14195ff6c: mov r10, rax
    r10 = v7047;

    // 0x14195ff73: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5534;

    // 0x14195ff7a: or rdi, r11
    rdi = v7064;

    // 0x14195ff7d: or rdi, qword ptr [rbp - 0x38]
    rdi = v6375;

    // 0x14195ff9c: mov r13, rax
    r13 = v7089;

    // 0x14195ffa2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2831;

    // 0x14195ffa9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5277;

    // 0x14195ffad: mov r9, qword ptr [rbp - 0x10]
    r9 = v6431;

    // 0x14195ffb1: or r9, rdx
    r9 = v7113;

    // 0x14195ffb4: imul r9, rcx
    r9 = t207;

    // 0x14195ffb8: add r8, r9
    r8 = t208;

    // 0x14195ffbf: mov r14, qword ptr [rbp - 0x30]
    r14 = v3052;

    // 0x14195ffc3: sub r14, r8
    r14 = t209;

    // 0x14195ffc6: add r14, rax
    r14 = t210;

    // 0x14195ffc9: mov r12, r14
    r12 = v7155;

    // 0x14195ffd0: add r13, qword ptr [rbp - 0x100]
    r13 = v7093;

    // 0x14195ffd7: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4453;

    // 0x14195ffde: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5002;

    // 0x14195ffe5: sub rcx, r8
    rcx = t211;

    // 0x14195fff2: add rax, rcx
    rax = t212;

    // 0x14195fff5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4984;

    // 0x141960000: add r8, qword ptr [rbp - 0x78]
    r8 = t213;

    // 0x141960004: add r8, rax
    r8 = v7212;

    // 0x141960007: or rdi, rcx
    rdi = v7206;

    // 0x14196000a: sub rsi, r10
    rsi = v7031;

    // 0x141960017: add rax, rsi
    rax = t214;

    // 0x141960022: sub rsi, rax
    rsi = v7235;

    // 0x14196002f: add rax, rsi
    rax = t215;

    // 0x14196004a: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5391;

    // 0x141960051: or rcx, rdx
    rcx = v7314;

    // 0x14196005e: sub r14, r8
    r14 = t216;

    // 0x141960065: sub rsi, rax
    rsi = v7268;

    // 0x141960072: lea r10, [rsi + rbx]
    r10 = t217;

    // 0x141960082: sub r13, rdx
    r13 = v7176;

    // 0x141960085: sub r13, r9
    r13 = t218;

    // 0x141960088: add r14, r8
    r14 = v7220;

    // 0x141960092: mov r8, qword ptr [rbp - 0x50]
    r8 = v3000;

    // 0x141960096: sub r8, r12
    r8 = v7401;

    // 0x141960099: imul rcx, r8
    rcx = v7403;

    // 0x14196009d: mov rax, qword ptr [rbp - 0x70]
    rax = v3065;

    // 0x1419600a1: sub rax, r12
    rax = v7415;

    // 0x1419600a4: sub rax, rcx
    rax = t219;

    // 0x1419600b3: sub rsi, r10
    rsi = v7344;

    // 0x1419600c0: add r9, rsi
    r9 = t220;

    // 0x1419600cb: sub rsi, r9
    rsi = v7452;

    // 0x1419600ce: add rsi, rbx
    rsi = t221;

    // 0x1419600d7: sub r8, rcx
    r8 = t222;

    // 0x1419600da: sub r8, rax
    r8 = v7510;

    // 0x1419600dd: mov rax, qword ptr [rbp - 0x40]
    rax = v5600;

    // 0x1419600e5: mov r11, r8
    r11 = v7528;

    // 0x1419600e8: or rdi, rax
    rdi = v7526;

    // 0x1419600eb: mov r8, qword ptr [rbp - 0x30]
    r8 = v7155;

    // 0x1419600ef: sub r8, rdx
    r8 = v7541;

    // 0x1419600f2: sub r8, r13
    r8 = v7543;

    // 0x141960107: sub r9, r14
    r9 = t223;

    // 0x141960129: mov rbx, qword ptr [rbp - 0x110]
    rbx = v2974;

    // 0x141960130: mov r15, qword ptr [rbp - 0x60]
    r15 = v7011;

    // 0x141960134: sub rbx, r15
    rbx = t224;

    // 0x14196013d: imul rbx, rax
    rbx = v7617;

    // 0x141960141: add rbx, r15
    rbx = t225;

    // 0x141960144: mov r8, qword ptr [rbp - 0x90]
    r8 = v2673;

    // 0x141960152: add rcx, r12
    rcx = v7411;

    // 0x141960155: add rcx, qword ptr [rbp - 0x70]
    rcx = v7659;

    // 0x141960159: add r11, rcx
    r11 = v7667;

    // 0x141960163: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3013;

    // 0x14196016a: sub rcx, r12
    rcx = v7694;

    // 0x141960171: add rdi, r12
    rdi = v7399;

    // 0x14196017b: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3039;

    // 0x14196017f: sub rcx, r15
    rcx = t226;

    // 0x141960182: imul rcx, rax
    rcx = v7729;

    // 0x141960186: add rcx, r15
    rcx = t227;

    // 0x141960190: add rdx, qword ptr [rbp - 0x58]
    rdx = v7126;

    // 0x141960194: add rdx, r13
    rdx = v7760;

    // 0x1419601a1: add rax, rdx
    rax = t228;

    // 0x1419601a4: add rax, qword ptr [rbp - 0x30]
    rax = v7778;

    // 0x1419601b9: add rax, r14
    rax = t229;

    // 0x1419601bc: add rax, r9
    rax = v7807;

    // 0x1419601c6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5444;

    // 0x1419601de: add rax, r10
    rax = v7846;

    // 0x1419601f2: imul rax, qword ptr [rbp - 0xa8]
    rax = t230;

    // 0x1419601fa: add rax, qword ptr [rbp - 0x108]
    rax = t231;

    // 0x141960201: add rax, qword ptr [rbp - 0x28]
    rax = v7879;

    // 0x141960205: add rax, qword ptr [rbp - 0x20]
    rax = v7887;

    // 0x141960209: add rax, qword ptr [rbp - 0x48]
    rax = v7895;

    // 0x14196020d: add rax, qword ptr [rbp - 0x10]
    rax = v7903;

    // 0x141960211: add rax, qword ptr [rbp - 0x50]
    rax = v7911;

    // 0x141960215: add rax, rsi
    rax = v7919;

    // 0x141960222: add rcx, rax
    rcx = t232;

    // 0x141960225: add rcx, qword ptr [rbp - 0x18]
    rcx = t233;

    // 0x141960229: mov r12, r8
    r12 = v7646;

    // 0x141960233: pop rbp
    rbp = v2057;

    // 0x1404249c1: mov rsp, r12
    rsp = v7953;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6871;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6884;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6568;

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
    r9 = v7638;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7675;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7708;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7741;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7786;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401dd130: mov rax, rcx
    rax = v7981;

    // 0x1401dd133: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1401dd13d: mov r9, rcx
    r9 = v7981;

    // 0x1401dd140: imul r9, r8
    r9 = t234;

    // 0x1401dd144: mov r10, r9
    r10 = v8097;

    // 0x1401dd147: shr r10, 0x20
    r10 = t235;

    // 0x1401dd14b: mov rcx, r9
    rcx = v8097;

    // 0x1401dd14e: shr rcx, 0x3c
    rcx = t236;

    // 0x1401dd152: shr r10, cl
    r10 = t237;

    // 0x1401dd155: xor r10, r9
    r10 = t238;

    // 0x1401dd158: imul r10, r8
    r10 = t239;

    // 0x1401dd15c: xor r10, rax
    r10 = t240;

    // 0x1401dd15f: mov bl, byte ptr [rdx + 8]
    rbx = t241;

    // 0x1401dd162: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1401dd175: imul rdx, r10
    rdx = t242;

    // 0x1401dd183: xor rcx, rax
    rcx = t243;

    // 0x1401dd186: xor rcx, rdx
    rcx = t244;

    // 0x1401dd193: imul rax, r10
    rax = t245;

    // 0x1401dd19e: sub rdx, rax
    rdx = t246;

    // 0x1401dd1a1: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t247;
    *(uint8_t*)0x7fff001fee4e = t248;
    *(uint8_t*)0x7fff001fee4d = t249;
    *(uint8_t*)0x7fff001fee4c = t250;
    *(uint8_t*)0x7fff001fee4b = t251;
    *(uint8_t*)0x7fff001fee4a = t252;
    *(uint8_t*)0x7fff001fee49 = t253;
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
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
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
    *(uint8_t*)0x7fff001fee97 = t261;
    *(uint8_t*)0x7fff001fee96 = t262;
    *(uint8_t*)0x7fff001fee95 = t263;
    *(uint8_t*)0x7fff001fee94 = t264;
    *(uint8_t*)0x7fff001fee93 = t265;
    *(uint8_t*)0x7fff001fee92 = t266;
    *(uint8_t*)0x7fff001fee91 = t267;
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
    *(uint8_t*)0x7fff001feecf = t268;
    *(uint8_t*)0x7fff001feece = t269;
    *(uint8_t*)0x7fff001feecd = t270;
    *(uint8_t*)0x7fff001feecc = t271;
    *(uint8_t*)0x7fff001feecb = t272;
    *(uint8_t*)0x7fff001feeca = t273;
    *(uint8_t*)0x7fff001feec9 = t274;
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
    *(uint8_t*)0x7fff001fee27 = t275;
    *(uint8_t*)0x7fff001fee26 = t276;
    *(uint8_t*)0x7fff001fee25 = t277;
    *(uint8_t*)0x7fff001fee24 = t278;
    *(uint8_t*)0x7fff001fee23 = t279;
    *(uint8_t*)0x7fff001fee22 = t280;
    *(uint8_t*)0x7fff001fee21 = t281;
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
    *(uint8_t*)0x7fff001fef2f = t282;
    *(uint8_t*)0x7fff001fef2e = t283;
    *(uint8_t*)0x7fff001fef2d = t284;
    *(uint8_t*)0x7fff001fef2c = t285;
    *(uint8_t*)0x7fff001fef2b = t286;
    *(uint8_t*)0x7fff001fef2a = t287;
    *(uint8_t*)0x7fff001fef29 = t288;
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
    *(uint8_t*)0x7fff001fef3f = t289;
    *(uint8_t*)0x7fff001fef3e = t290;
    *(uint8_t*)0x7fff001fef3d = t291;
    *(uint8_t*)0x7fff001fef3c = t292;
    *(uint8_t*)0x7fff001fef3b = t293;
    *(uint8_t*)0x7fff001fef3a = t294;
    *(uint8_t*)0x7fff001fef39 = t295;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t296;
    *(uint8_t*)0x7fff001fef46 = t297;
    *(uint8_t*)0x7fff001fef45 = t298;
    *(uint8_t*)0x7fff001fef44 = t299;
    *(uint8_t*)0x7fff001fef43 = t300;
    *(uint8_t*)0x7fff001fef42 = t301;
    *(uint8_t*)0x7fff001fef41 = t302;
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
    *(uint8_t*)0x7fff001fef67 = t303;
    *(uint8_t*)0x7fff001fef66 = t304;
    *(uint8_t*)0x7fff001fef65 = t305;
    *(uint8_t*)0x7fff001fef64 = t306;
    *(uint8_t*)0x7fff001fef63 = t307;
    *(uint8_t*)0x7fff001fef62 = t308;
    *(uint8_t*)0x7fff001fef61 = t309;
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
    *(uint8_t*)0x7fff001fef97 = t310;
    *(uint8_t*)0x7fff001fef96 = t311;
    *(uint8_t*)0x7fff001fef95 = t312;
    *(uint8_t*)0x7fff001fef94 = t313;
    *(uint8_t*)0x7fff001fef93 = t314;
    *(uint8_t*)0x7fff001fef92 = t315;
    *(uint8_t*)0x7fff001fef91 = t316;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t317;
    *(uint8_t*)0x7fff001fef9e = t318;
    *(uint8_t*)0x7fff001fef9d = t319;
    *(uint8_t*)0x7fff001fef9c = t320;
    *(uint8_t*)0x7fff001fef9b = t321;
    *(uint8_t*)0x7fff001fef9a = t322;
    *(uint8_t*)0x7fff001fef99 = t323;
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
    *(uint8_t*)0x7fff001fefb7 = t324;
    *(uint8_t*)0x7fff001fefb6 = t325;
    *(uint8_t*)0x7fff001fefb5 = t326;
    *(uint8_t*)0x7fff001fefb4 = t327;
    *(uint8_t*)0x7fff001fefb3 = t328;
    *(uint8_t*)0x7fff001fefb2 = t329;
    *(uint8_t*)0x7fff001fefb1 = t330;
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

    // 0x14039b33d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141215578: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141215589: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14195f270: push rbp
    *(uint8_t*)0x7fff001fee37 = t303;
    *(uint8_t*)0x7fff001fee36 = t304;
    *(uint8_t*)0x7fff001fee35 = t305;
    *(uint8_t*)0x7fff001fee34 = t306;
    *(uint8_t*)0x7fff001fee33 = t307;
    *(uint8_t*)0x7fff001fee32 = t308;
    *(uint8_t*)0x7fff001fee31 = t309;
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
    *(uint8_t*)0x7fff001fee17 = t331;
    *(uint8_t*)0x7fff001fee16 = t332;
    *(uint8_t*)0x7fff001fee15 = t333;
    *(uint8_t*)0x7fff001fee14 = t334;
    *(uint8_t*)0x7fff001fee13 = t335;
    *(uint8_t*)0x7fff001fee12 = t336;
    *(uint8_t*)0x7fff001fee11 = t337;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14195f291: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t338;
    *(uint8_t*)0x7fff001fee0e = t339;
    *(uint8_t*)0x7fff001fee0d = t340;
    *(uint8_t*)0x7fff001fee0c = t341;
    *(uint8_t*)0x7fff001fee0b = t342;
    *(uint8_t*)0x7fff001fee0a = t343;
    *(uint8_t*)0x7fff001fee09 = t344;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x14195f29a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x14195f2a3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t345;
    *(uint8_t*)0x7fff001fedd6 = t346;
    *(uint8_t*)0x7fff001fedd5 = t347;
    *(uint8_t*)0x7fff001fedd4 = t348;
    *(uint8_t*)0x7fff001fedd3 = t349;
    *(uint8_t*)0x7fff001fedd2 = t350;
    *(uint8_t*)0x7fff001fedd1 = t351;
    *(uint64_t*)0x7fff001fedd0 = v2844;

    // 0x14195f2af: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x14195f2c5: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4bac10ba99f966eb;

    // 0x14195f2c8: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14195f2d8: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4bac10ba99f966ec;

    // 0x14195f2e1: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2903;

    // 0x14195f314: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t352;
    *(uint8_t*)0x7fff001fedfe = t353;
    *(uint8_t*)0x7fff001fedfd = t354;
    *(uint8_t*)0x7fff001fedfc = t355;
    *(uint8_t*)0x7fff001fedfb = t356;
    *(uint8_t*)0x7fff001fedfa = t357;
    *(uint8_t*)0x7fff001fedf9 = t358;
    *(uint64_t*)0x7fff001fedf8 = v2955;

    // 0x14195f32c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t359;
    *(uint8_t*)0x7fff001fed26 = t360;
    *(uint8_t*)0x7fff001fed25 = t361;
    *(uint8_t*)0x7fff001fed24 = t362;
    *(uint8_t*)0x7fff001fed23 = t363;
    *(uint8_t*)0x7fff001fed22 = t364;
    *(uint8_t*)0x7fff001fed21 = t365;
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
    *(uint8_t*)0x7fff001fede7 = t366;
    *(uint8_t*)0x7fff001fede6 = t367;
    *(uint8_t*)0x7fff001fede5 = t368;
    *(uint8_t*)0x7fff001fede4 = t369;
    *(uint8_t*)0x7fff001fede3 = t370;
    *(uint8_t*)0x7fff001fede2 = t371;
    *(uint8_t*)0x7fff001fede1 = t372;
    *(uint64_t*)0x7fff001fede0 = v3000;

    // 0x14195f356: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t373;
    *(uint8_t*)0x7fff001fed1e = t374;
    *(uint8_t*)0x7fff001fed1d = t375;
    *(uint8_t*)0x7fff001fed1c = t376;
    *(uint8_t*)0x7fff001fed1b = t377;
    *(uint8_t*)0x7fff001fed1a = t378;
    *(uint8_t*)0x7fff001fed19 = t379;
    *(uint64_t*)0x7fff001fed18 = v3013;

    // 0x14195f365: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t380;
    *(uint8_t*)0x7fff001fed3e = t381;
    *(uint8_t*)0x7fff001fed3d = t382;
    *(uint8_t*)0x7fff001fed3c = t383;
    *(uint8_t*)0x7fff001fed3b = t384;
    *(uint8_t*)0x7fff001fed3a = t385;
    *(uint8_t*)0x7fff001fed39 = t386;
    *(uint64_t*)0x7fff001fed38 = v3026;

    // 0x14195f374: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t387;
    *(uint8_t*)0x7fff001fedce = t388;
    *(uint8_t*)0x7fff001fedcd = t389;
    *(uint8_t*)0x7fff001fedcc = t390;
    *(uint8_t*)0x7fff001fedcb = t391;
    *(uint8_t*)0x7fff001fedca = t392;
    *(uint8_t*)0x7fff001fedc9 = t393;
    *(uint64_t*)0x7fff001fedc8 = v3039;

    // 0x14195f380: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t394;
    *(uint8_t*)0x7fff001fee06 = t395;
    *(uint8_t*)0x7fff001fee05 = t396;
    *(uint8_t*)0x7fff001fee04 = t397;
    *(uint8_t*)0x7fff001fee03 = t398;
    *(uint8_t*)0x7fff001fee02 = t399;
    *(uint8_t*)0x7fff001fee01 = t400;
    *(uint64_t*)0x7fff001fee00 = v3052;

    // 0x14195f4be: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3065;

    // 0x14195f4c5: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x3;

    // 0x14195f4cf: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195f527: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x32;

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
    *(bytes<0>*)<sym> = 0xa2db9f4424d0142d;

    // 0x14195f551: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14195f562: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa2db9f4424d0142e;

    // 0x14195f576: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd6cbc170db5096de;

    // 0x14195f587: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd6cbc170db5096dd;

    // 0x14195f58d: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x1;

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
    *(uint8_t*)0x7fff001fedaf = 0x3c;
    *(uint8_t*)0x7fff001fedae = 0x34;
    *(uint8_t*)0x7fff001fedad = 0xd6;
    *(uint8_t*)0x7fff001fedac = 0x7c;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0x6b;
    *(uint8_t*)0x7fff001feda9 = 0x47;
    *(uint64_t*)0x7fff001feda8 = v2870;

    // 0x14195f72f: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x1d;
    *(uint8_t*)0x7fff001fed59 = 0xd1;
    *(uint64_t*)0x7fff001fed58 = v4196;

    // 0x14195f80d: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = t401;
    *(uint8_t*)0x7fff001fed46 = t402;
    *(uint8_t*)0x7fff001fed45 = t403;
    *(uint8_t*)0x7fff001fed44 = t404;
    *(uint8_t*)0x7fff001fed43 = t405;
    *(uint8_t*)0x7fff001fed42 = t406;
    *(uint8_t*)0x7fff001fed41 = t407;
    *(uint64_t*)0x7fff001fed40 = v4453;

    // 0x14195f863: cmp r15, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x14195f86e: and ecx, edi
    *(bytes<0>*)<sym> = t409;

    // 0x14195f873: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t410;
    *(uint8_t*)0x7fff001fed8e = t411;
    *(uint8_t*)0x7fff001fed8d = t412;
    *(uint8_t*)0x7fff001fed8c = t413;
    *(uint8_t*)0x7fff001fed8b = t414;
    *(uint8_t*)0x7fff001fed8a = t415;
    *(uint8_t*)0x7fff001fed89 = t416;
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
    *(uint8_t*)0x7fff001fed67 = t417;
    *(uint8_t*)0x7fff001fed66 = t418;
    *(uint8_t*)0x7fff001fed65 = t419;
    *(uint8_t*)0x7fff001fed64 = t420;
    *(uint8_t*)0x7fff001fed63 = t421;
    *(uint8_t*)0x7fff001fed62 = t422;
    *(uint8_t*)0x7fff001fed61 = t423;
    *(uint64_t*)0x7fff001fed60 = v4828;

    // 0x14195f99f: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t424;
    *(uint8_t*)0x7fff001fed76 = t425;
    *(uint8_t*)0x7fff001fed75 = t426;
    *(uint8_t*)0x7fff001fed74 = t427;
    *(uint8_t*)0x7fff001fed73 = t428;
    *(uint8_t*)0x7fff001fed72 = t429;
    *(uint8_t*)0x7fff001fed71 = t430;
    *(uint64_t*)0x7fff001fed70 = v4922;

    // 0x14195f9e0: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t431;
    *(uint8_t*)0x7fff001fed56 = t432;
    *(uint8_t*)0x7fff001fed55 = t433;
    *(uint8_t*)0x7fff001fed54 = t434;
    *(uint8_t*)0x7fff001fed53 = t435;
    *(uint8_t*)0x7fff001fed52 = t436;
    *(uint8_t*)0x7fff001fed51 = t437;
    *(uint64_t*)0x7fff001fed50 = v5002;

    // 0x14195fa01: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4984;

    // 0x14195facd: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5277;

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
    *(uint64_t*)0x7fff001fed90 = v5444;

    // 0x14195fbd9: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5600;

    // 0x14195fbe4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t438;
    *(uint8_t*)0x7fff001fee1e = t439;
    *(uint8_t*)0x7fff001fee1d = t440;
    *(uint8_t*)0x7fff001fee1c = t441;
    *(uint8_t*)0x7fff001fee1b = t442;
    *(uint8_t*)0x7fff001fee1a = t443;
    *(uint8_t*)0x7fff001fee19 = t444;
    *(uint64_t*)0x7fff001fee18 = v5617;

    // 0x14195fbf1: mov r14d, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x14195fbf4: and r14d, edx
    *(bytes<0>*)<sym> = t446;

    // 0x14195fbfd: mov eax, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x14195fc00: and eax, r15d
    *(bytes<0>*)<sym> = t447;

    // 0x14195fc03: add eax, eax
    *(bytes<0>*)<sym> = t448;

    // 0x14195fc05: add r15d, r11d
    *(bytes<0>*)<sym> = t449;

    // 0x14195fc08: and r15d, edx
    *(bytes<0>*)<sym> = t450;

    // 0x14195fc0b: neg eax
    *(bytes<0>*)<sym> = t451;

    // 0x14195fc0d: add eax, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x14195fc10: add eax, 0x1f394648
    *(bytes<0>*)<sym> = t453;

    // 0x14195fc15: and eax, edx
    *(bytes<0>*)<sym> = t454;

    // 0x14195fc1e: mov edi, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x14195fc20: and edi, edx
    *(bytes<0>*)<sym> = t456;

    // 0x14195fc29: and r10d, 0x38576234
    *(bytes<0>*)<sym> = t457;

    // 0x14195fc33: cmp eax, r15d
    *(bytes<0>*)<sym> = t458;

    // 0x14195fc3a: cmp r15d, r14d
    *(bytes<0>*)<sym> = t459;

    // 0x14195fc3d: adc ecx, 0x1c2bb11a
    *(bytes<0>*)<sym> = t460;

    // 0x14195fc46: sub r14d, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x14195fc49: sub r14d, r8d
    *(bytes<0>*)<sym> = t462;

    // 0x14195fc56: and r15d, edx
    *(bytes<0>*)<sym> = t463;

    // 0x14195fc59: and ecx, edx
    *(bytes<0>*)<sym> = t464;

    // 0x14195fc6d: cmp r15d, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x14195fc74: or r10d, r8d
    *(bytes<0>*)<sym> = t466;

    // 0x14195fc77: neg r10d
    *(bytes<0>*)<sym> = t467;

    // 0x14195fc7a: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t468;

    // 0x14195fc8e: cmp ecx, edi
    *(bytes<0>*)<sym> = t469;

    // 0x14195fca4: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xd1;
    *(uint64_t*)0x7fff001ff008 = v5948;

    // 0x14195fcbb: movzx eax, dl
    *(bytes<0>*)<sym> = t470;
    *(bytes<0>*)<sym> = t471;

    // 0x14195fcf1: mov ecx, r11d
    *(bytes<0>*)<sym> = t445;

    // 0x14195fcf4: and ecx, 0x9d2c36fb
    *(bytes<0>*)<sym> = t472;

    // 0x14195fd29: and r11d, 0x731f7d0b
    *(bytes<0>*)<sym> = t473;

    // 0x14195fd30: cmp rdi, rsi
    *(bytes<0>*)<sym> = t474;

    // 0x14195fd33: adc r8d, 0
    *(bytes<0>*)<sym> = t475;

    // 0x14195fd3a: cmp rdi, rdx
    *(bytes<0>*)<sym> = t476;

    // 0x14195fd3d: sbb r8d, r11d
    *(bytes<0>*)<sym> = t477;

    // 0x14195fd40: add r8d, 0x798fbe85
    *(bytes<0>*)<sym> = t478;

    // 0x14195fd88: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5391;

    // 0x14195fdb4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t479;
    *(uint8_t*)0x7fff001fee16 = t480;
    *(uint8_t*)0x7fff001fee15 = t481;
    *(uint8_t*)0x7fff001fee14 = t482;
    *(uint8_t*)0x7fff001fee13 = t483;
    *(uint8_t*)0x7fff001fee12 = t484;
    *(uint8_t*)0x7fff001fee11 = t485;
    *(uint64_t*)0x7fff001fee10 = v6344;

    // 0x14195fdc6: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6375;

    // 0x14195fde9: movzx ecx, cl
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x14195fdec: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v6431;

    // 0x14195fe10: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5534;

    // 0x14195fe28: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t495;
    *(uint8_t*)0x7fff001fee0e = t496;
    *(uint8_t*)0x7fff001fee0d = t497;
    *(uint8_t*)0x7fff001fee0c = t498;
    *(uint8_t*)0x7fff001fee0b = t499;
    *(uint8_t*)0x7fff001fee0a = t500;
    *(uint8_t*)0x7fff001fee09 = t501;
    *(uint64_t*)0x7fff001fee08 = v6528;

    // 0x14195fe52: or eax, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x14195fe55: lea edi, [r11 + r13]
    *(bytes<0>*)<sym> = t502;

    // 0x14195fe5e: mov eax, r13d
    *(bytes<0>*)<sym> = t502;

    // 0x14195fe66: and eax, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x14195fe68: and r14d, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x14195fe81: mov r15d, edx
    *(bytes<0>*)<sym> = t505;

    // 0x14195fe84: and r15d, r9d
    *(bytes<0>*)<sym> = t506;

    // 0x14195fe87: lea r12d, [rcx + rdx]
    *(bytes<0>*)<sym> = t505;

    // 0x14195fe8b: or edx, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x14195fe90: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195fe99: cmp edi, r14d
    *(bytes<0>*)<sym> = t507;

    // 0x14195fea5: and esi, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x14195feab: sub r12d, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x14195feae: and r9d, r12d
    *(bytes<0>*)<sym> = t510;

    // 0x14195fec3: or r12d, r13d
    *(bytes<0>*)<sym> = t511;

    // 0x14195fec8: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195fed4: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14195fee6: cmp r9d, esi
    *(bytes<0>*)<sym> = t512;

    // 0x14195fef4: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t513;
    *(uint8_t*)0x7fff001fee46 = t514;
    *(uint8_t*)0x7fff001fee45 = t515;
    *(uint8_t*)0x7fff001fee44 = t516;
    *(uint8_t*)0x7fff001fee43 = t517;
    *(uint8_t*)0x7fff001fee42 = t518;
    *(uint8_t*)0x7fff001fee41 = t519;
    *(uint64_t*)0x7fff001fee40 = v6858;

    // 0x14195fefb: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t520;
    *(uint8_t*)0x7fff001fee4e = t521;
    *(uint8_t*)0x7fff001fee4d = t522;
    *(uint8_t*)0x7fff001fee4c = t523;
    *(uint8_t*)0x7fff001fee4b = t524;
    *(uint8_t*)0x7fff001fee4a = t525;
    *(uint8_t*)0x7fff001fee49 = t526;
    *(uint64_t*)0x7fff001fee48 = v6871;

    // 0x14195ff03: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t527;
    *(uint8_t*)0x7fff001fee76 = t528;
    *(uint8_t*)0x7fff001fee75 = t529;
    *(uint8_t*)0x7fff001fee74 = t530;
    *(uint8_t*)0x7fff001fee73 = t531;
    *(uint8_t*)0x7fff001fee72 = t532;
    *(uint8_t*)0x7fff001fee71 = t533;
    *(uint64_t*)0x7fff001fee70 = v6884;

    // 0x14195ff07: mov qword ptr [rcx + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t534;
    *(uint8_t*)0x7fff001fee96 = t535;
    *(uint8_t*)0x7fff001fee95 = t536;
    *(uint8_t*)0x7fff001fee94 = t537;
    *(uint8_t*)0x7fff001fee93 = t538;
    *(uint8_t*)0x7fff001fee92 = t539;
    *(uint8_t*)0x7fff001fee91 = t540;
    *(uint64_t*)0x7fff001fee90 = v6568;

    // 0x14195ff0e: add edx, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x14195ff10: neg edx
    *(bytes<0>*)<sym> = t542;

    // 0x14195ff14: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t543;

    // 0x14195ff1d: and ecx, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x14195ff1f: or ecx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x14195ff21: add ecx, r12d
    *(bytes<0>*)<sym> = t546;

    // 0x14195ff24: add r11d, r13d
    *(bytes<0>*)<sym> = t511;

    // 0x14195ff2a: sub r11d, ecx
    *(bytes<0>*)<sym> = t547;

    // 0x14195ff41: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t548;
    *(uint8_t*)0x7fff001fedd6 = t549;
    *(uint8_t*)0x7fff001fedd5 = t550;
    *(uint8_t*)0x7fff001fedd4 = t551;
    *(uint8_t*)0x7fff001fedd3 = t552;
    *(uint8_t*)0x7fff001fedd2 = t553;
    *(uint8_t*)0x7fff001fedd1 = t554;
    *(uint64_t*)0x7fff001fedd0 = v7011;

    // 0x14195ff6f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7047;

    // 0x14195ffbb: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t555;
    *(uint8_t*)0x7fff001fedde = t556;
    *(uint8_t*)0x7fff001feddd = t557;
    *(uint8_t*)0x7fff001feddc = t558;
    *(uint8_t*)0x7fff001feddb = t559;
    *(uint8_t*)0x7fff001fedda = t560;
    *(uint8_t*)0x7fff001fedd9 = t561;
    *(uint64_t*)0x7fff001fedd8 = v7126;

    // 0x14195ffcc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t562;
    *(uint8_t*)0x7fff001fee06 = t563;
    *(uint8_t*)0x7fff001fee05 = t564;
    *(uint8_t*)0x7fff001fee04 = t565;
    *(uint8_t*)0x7fff001fee03 = t566;
    *(uint8_t*)0x7fff001fee02 = t567;
    *(uint8_t*)0x7fff001fee01 = t568;
    *(uint64_t*)0x7fff001fee00 = v7155;

    // 0x14196001e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7253;

    // 0x141960036: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7286;

    // 0x14196007a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7356;

    // 0x1419600ab: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7433;

    // 0x1419600c7: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7470;

    // 0x1419600f9: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7559;

    // 0x14196014b: mov qword ptr [r8 + 0xe8], rbx
    *(uint8_t*)0x7fff001fef2f = t569;
    *(uint8_t*)0x7fff001fef2e = t570;
    *(uint8_t*)0x7fff001fef2d = t571;
    *(uint8_t*)0x7fff001fef2c = t572;
    *(uint8_t*)0x7fff001fef2b = t573;
    *(uint8_t*)0x7fff001fef2a = t574;
    *(uint8_t*)0x7fff001fef29 = t575;
    *(uint64_t*)0x7fff001fef28 = v7638;

    // 0x14196015c: mov qword ptr [r8 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t576;
    *(uint8_t*)0x7fff001fef46 = t577;
    *(uint8_t*)0x7fff001fef45 = t578;
    *(uint8_t*)0x7fff001fef44 = t579;
    *(uint8_t*)0x7fff001fef43 = t580;
    *(uint8_t*)0x7fff001fef42 = t581;
    *(uint8_t*)0x7fff001fef41 = t582;
    *(uint64_t*)0x7fff001fef40 = v7675;

    // 0x141960174: mov qword ptr [r8 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7708;

    // 0x141960189: mov qword ptr [r8 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t583;
    *(uint8_t*)0x7fff001fef9e = t584;
    *(uint8_t*)0x7fff001fef9d = t585;
    *(uint8_t*)0x7fff001fef9c = t586;
    *(uint8_t*)0x7fff001fef9b = t587;
    *(uint8_t*)0x7fff001fef9a = t588;
    *(uint8_t*)0x7fff001fef99 = t589;
    *(uint64_t*)0x7fff001fef98 = v7741;

    // 0x1419601a8: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t590;
    *(uint8_t*)0x7fff001fefb6 = t591;
    *(uint8_t*)0x7fff001fefb5 = t592;
    *(uint8_t*)0x7fff001fefb4 = t593;
    *(uint8_t*)0x7fff001fefb3 = t594;
    *(uint8_t*)0x7fff001fefb2 = t595;
    *(uint8_t*)0x7fff001fefb1 = t596;
    *(uint64_t*)0x7fff001fefb0 = v7786;

    // 0x1419601bf: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t597;
    *(uint8_t*)0x7fff001fefde = t598;
    *(uint8_t*)0x7fff001fefdd = t599;
    *(uint8_t*)0x7fff001fefdc = t600;
    *(uint8_t*)0x7fff001fefdb = t601;
    *(uint8_t*)0x7fff001fefda = t602;
    *(uint8_t*)0x7fff001fefd9 = t603;
    *(uint64_t*)0x7fff001fefd8 = v7815;

    // 0x1419601e1: mov qword ptr [r8 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x95;
    *(uint8_t*)0x7fff001fefe6 = 0xb4;
    *(uint8_t*)0x7fff001fefe5 = 0x4a;
    *(uint8_t*)0x7fff001fefe4 = 0x51;
    *(uint8_t*)0x7fff001fefe3 = 0xf0;
    *(uint8_t*)0x7fff001fefe2 = 0xa8;
    *(uint8_t*)0x7fff001fefe1 = 0x59;
    *(uint64_t*)0x7fff001fefe0 = v7854;

    // 0x1404249c4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x49;
    *(uint64_t*)0x7fff001fee38 = 0x1404249c9;

    // 0x1404249d1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = 0x1404249d5;

    // 0x1401dd12a: push rsi
    *(uint8_t*)0x7fff001feff7 = t604;
    *(uint8_t*)0x7fff001feff6 = t605;
    *(uint8_t*)0x7fff001feff5 = t606;
    *(uint8_t*)0x7fff001feff4 = t607;
    *(uint8_t*)0x7fff001feff3 = t608;
    *(uint8_t*)0x7fff001feff2 = t609;
    *(uint8_t*)0x7fff001feff1 = t610;
    *(uint64_t*)0x7fff001feff0 = v8001;

    // 0x1401dd12b: push rbx
    *(uint8_t*)0x7fff001fefef = t611;
    *(uint8_t*)0x7fff001fefee = t612;
    *(uint8_t*)0x7fff001fefed = t613;
    *(uint8_t*)0x7fff001fefec = t614;
    *(uint8_t*)0x7fff001fefeb = t615;
    *(uint8_t*)0x7fff001fefea = t616;
    *(uint8_t*)0x7fff001fefe9 = t617;
    *(uint64_t*)0x7fff001fefe8 = v8031;

    // 0x1401dd1a1: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1d;
    *(uint8_t*)0x7fff001fefb9 = 0xd1;
    *(uint64_t*)0x7fff001fefb8 = 0x1401dd1a3;

    // 0x5d6b5e8ad0a3bc58: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t618;
    *(uint8_t*)0x425c214b7dc19212 = t618;

    // 0x5d6b5e8ad0a3bc5a: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t619;
    *(uint8_t*)0x425c214b7dc19212 = t619;

    // 0x5d6b5e8ad0a3bc5c: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t620;
    *(uint8_t*)0x425c214b7dc19212 = t620;

    // 0x5d6b5e8ad0a3bc5e: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t621;
    *(uint8_t*)0x425c214b7dc19212 = t621;

    // 0x5d6b5e8ad0a3bc60: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t622;
    *(uint8_t*)0x425c214b7dc19212 = t622;

    // 0x5d6b5e8ad0a3bc62: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t623;
    *(uint8_t*)0x425c214b7dc19212 = t623;

    // 0x5d6b5e8ad0a3bc64: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t624;
    *(uint8_t*)0x425c214b7dc19212 = t624;

    // 0x5d6b5e8ad0a3bc66: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t625;
    *(uint8_t*)0x425c214b7dc19212 = t625;

    // 0x5d6b5e8ad0a3bc68: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t626;
    *(uint8_t*)0x425c214b7dc19212 = t626;

    // 0x5d6b5e8ad0a3bc6a: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t627;
    *(uint8_t*)0x425c214b7dc19212 = t627;

    // 0x5d6b5e8ad0a3bc6c: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t628;
    *(uint8_t*)0x425c214b7dc19212 = t628;

    // 0x5d6b5e8ad0a3bc6e: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t629;
    *(uint8_t*)0x425c214b7dc19212 = t629;

    // 0x5d6b5e8ad0a3bc70: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t630;
    *(uint8_t*)0x425c214b7dc19212 = t630;

    // 0x5d6b5e8ad0a3bc72: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t631;
    *(uint8_t*)0x425c214b7dc19212 = t631;

    // 0x5d6b5e8ad0a3bc74: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t632;
    *(uint8_t*)0x425c214b7dc19212 = t632;

    // 0x5d6b5e8ad0a3bc76: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t633;
    *(uint8_t*)0x425c214b7dc19212 = t633;

    // 0x5d6b5e8ad0a3bc78: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t634;
    *(uint8_t*)0x425c214b7dc19212 = t634;

    // 0x5d6b5e8ad0a3bc7a: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t635;
    *(uint8_t*)0x425c214b7dc19212 = t635;

    // 0x5d6b5e8ad0a3bc7c: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t636;
    *(uint8_t*)0x425c214b7dc19212 = t636;

    // 0x5d6b5e8ad0a3bc7e: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t637;
    *(uint8_t*)0x425c214b7dc19212 = t637;

    // 0x5d6b5e8ad0a3bc80: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t638;
    *(uint8_t*)0x425c214b7dc19212 = t638;

    // 0x5d6b5e8ad0a3bc82: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t639;
    *(uint8_t*)0x425c214b7dc19212 = t639;

    // 0x5d6b5e8ad0a3bc84: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t640;
    *(uint8_t*)0x425c214b7dc19212 = t640;

    // 0x5d6b5e8ad0a3bc86: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t641;
    *(uint8_t*)0x425c214b7dc19212 = t641;

    // 0x5d6b5e8ad0a3bc88: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t642;
    *(uint8_t*)0x425c214b7dc19212 = t642;

    // 0x5d6b5e8ad0a3bc8a: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t643;
    *(uint8_t*)0x425c214b7dc19212 = t643;

    // 0x5d6b5e8ad0a3bc8c: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t644;
    *(uint8_t*)0x425c214b7dc19212 = t644;

    // 0x5d6b5e8ad0a3bc8e: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t645;
    *(uint8_t*)0x425c214b7dc19212 = t645;

    // 0x5d6b5e8ad0a3bc90: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t646;
    *(uint8_t*)0x425c214b7dc19212 = t646;

    // 0x5d6b5e8ad0a3bc92: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t647;
    *(uint8_t*)0x425c214b7dc19212 = t647;

    // 0x5d6b5e8ad0a3bc94: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t648;
    *(uint8_t*)0x425c214b7dc19212 = t648;

    // 0x5d6b5e8ad0a3bc96: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t649;
    *(uint8_t*)0x425c214b7dc19212 = t649;

    // 0x5d6b5e8ad0a3bc98: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t650;
    *(uint8_t*)0x425c214b7dc19212 = t650;

    // 0x5d6b5e8ad0a3bc9a: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t651;
    *(uint8_t*)0x425c214b7dc19212 = t651;

    // 0x5d6b5e8ad0a3bc9c: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t652;
    *(uint8_t*)0x425c214b7dc19212 = t652;

    // 0x5d6b5e8ad0a3bc9e: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t653;
    *(uint8_t*)0x425c214b7dc19212 = t653;

    // 0x5d6b5e8ad0a3bca0: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t654;
    *(uint8_t*)0x425c214b7dc19212 = t654;

    // 0x5d6b5e8ad0a3bca2: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t655;
    *(uint8_t*)0x425c214b7dc19212 = t655;

    // 0x5d6b5e8ad0a3bca4: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t656;
    *(uint8_t*)0x425c214b7dc19212 = t656;

    // 0x5d6b5e8ad0a3bca6: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t657;
    *(uint8_t*)0x425c214b7dc19212 = t657;

    // 0x5d6b5e8ad0a3bca8: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t658;
    *(uint8_t*)0x425c214b7dc19212 = t658;

    // 0x5d6b5e8ad0a3bcaa: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t659;
    *(uint8_t*)0x425c214b7dc19212 = t659;

    // 0x5d6b5e8ad0a3bcac: add byte ptr [rax], al
    *(uint8_t*)0x425c214b7dc19212 = t660;
    *(uint8_t*)0x425c214b7dc19212 = t660;
```
