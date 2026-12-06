# Devirtualized pseudocode — chain driver_140448867

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140448867` |
| seed | `0x5f5b487b78ff6c75` |
| insns_emulated | `4000` |
| expected_insns | `1303` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a5e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1258 |
| raw mem_writes | 6646 |
| stmts after lifting | 2792 |
| constant-only writes before fold | 1462 |
| constant-only writes after fold  | 1462 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 890 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a60
```

## CSE common sub-expressions

```
    t1 = (v3827 * v3812)
    t2 = (v3844 + v3829)
    t3 = (v4146 ^ v4144)
    t4 = (v4148 * v4144)
    t5 = (v4159 >> 0x3c)
    t6 = (v4168 >> 0x20)
    t7 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
    t8 = (v4177 ^ v4155)
    t9 = (v4194 * v4144)
   t10 = (v4207 ^ v4205)
   t11 = (v4209 * v4205)
   t12 = (v4220 >> 0x3c)
   t13 = (v4229 >> 0x20)
   t14 = (v4231 >> (zext<64>(extract<7:0>(v4222)) & 0x3f))
   t15 = (v4238 ^ v4216)
   t16 = (v4245 * v4205)
   t17 = (v4201 ^ v4252)
   t18 = (v4265 ^ v4263)
   t19 = (v4267 * v4263)
   t20 = (v4278 >> 0x3c)
   t21 = (v4287 >> 0x20)
   t22 = (v4289 >> (zext<64>(extract<7:0>(v4280)) & 0x3f))
   t23 = (v4303 ^ v4256)
   t24 = (v4296 ^ v4274)
   t25 = (v4312 * v4263)
   t26 = (v4319 ^ v4252)
   t27 = (v4330 ^ v4323)
   t28 = (v4332 | v4305)
   t29 = concat(extract<63:8>(v4256), ((v4368 == 1) ? 0x1 : 0x0))
   t30 = concat(extract<63:8>(v4256), (((v4368 == 1) ? 0x1 : 0x0) & 0x1))
   t31 = (v4392 ^ v4390)
   t32 = (v4394 * v4390)
   t33 = (v4405 >> 0x3c)
   t34 = (v4414 >> 0x20)
   t35 = (v4416 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
   t36 = (v4423 ^ v4401)
   t37 = (v4430 * v4390)
   t38 = (v4437 ^ v4252)
   t39 = (v4448 ^ v4441)
   t40 = concat(0x0, ((v4455 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4473)
   t42 = zext<?>(v4476)
   t43 = (v4129 ^ v4497)
   t44 = (v4499 * v4497)
   t45 = (v4510 >> 0x3c)
   t46 = (v4519 >> 0x20)
   t47 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t48 = (v4528 ^ v4506)
   t49 = (v4535 * v4497)
   t50 = (v4542 ^ v4252)
   t51 = (v4546 - v4553)
   t52 = (v4569 + v4561)
   t53 = (v4571 * v4484)
   t54 = (v4600 + v4553)
   t55 = (v4617 - v4615)
   t56 = -(v4615)
   t57 = (v4619 + 0x10b71)
   t58 = (v4592 * v4660)
   t59 = zext<?>(v4679)
   t60 = zext<?>(v4682)
   t61 = zext<?>(v4692)
   t62 = zext<?>(v4695)
   t63 = (v4712 >> 0x1e)
   t64 = zext<?>(v4721)
   t65 = zext<?>(v4724)
   t66 = zext<?>(v4757)
   t67 = zext<?>(v4766)
   t68 = (v4758 << 0x1e)
   t69 = (v4696 | v4774)
   t70 = (v4673 >> 0x3c)
   t71 = concat(extract<63:8>(v4774), 0x0)
   t72 = concat(extract<63:8>(v4725), 0x1)
   t73 = concat(0x0, extract<7:0>(v4802))
   t74 = (v4851 & v4781)
   t75 = zext<?>(v4861)
   t76 = (v4862 << 0x3c)
   t77 = (v4853 | v4864)
   t78 = (v4880 ^ v4878)
   t79 = (v4882 * v4878)
   t80 = (v4893 >> 0x3c)
   t81 = (v4902 >> 0x20)
   t82 = (v4904 >> (zext<64>(extract<7:0>(v4895)) & 0x3f))
   t83 = (v4911 ^ v4889)
   t84 = (v4918 * v4878)
   t85 = (v4931 ^ v4929)
   t86 = (v4933 * v4929)
   t87 = (v4944 >> 0x3c)
   t88 = (v4953 >> 0x20)
   t89 = (v4955 >> (zext<64>(extract<7:0>(v4946)) & 0x3f))
   t90 = (v4962 ^ v4940)
   t91 = (v4969 * v4929)
   t92 = (v4976 ^ v4925)
   t93 = (v4989 ^ v4987)
   t94 = (v4991 * v4987)
   t95 = (v5002 >> 0x3c)
   t96 = (v5011 >> 0x20)
   t97 = (v5013 >> (zext<64>(extract<7:0>(v5004)) & 0x3f))
   t98 = (v5027 ^ v4980)
   t99 = (v5020 ^ v4998)
  t100 = (v5036 * v4987)
  t101 = (v5043 ^ v4925)
  t102 = (v5054 ^ v5047)
  t103 = (v5056 | v5029)
  t104 = concat(0x0, ((v5068 == 1) ? 0x1 : 0x0))
  t105 = (v5074 ^ v5072)
  t106 = (v5076 * v5072)
  t107 = (v5087 >> 0x3c)
  t108 = (v5096 >> 0x20)
  t109 = (v5098 >> (zext<64>(extract<7:0>(v5089)) & 0x3f))
  t110 = (v5105 ^ v5083)
  t111 = (v5209 * v5072)
  t112 = (v5216 ^ v4925)
  t113 = concat(0x0, ((v5242 == 1) ? 0x1 : 0x0))
  t114 = (v4871 ^ v5259)
  t115 = (v5261 * v5259)
  t116 = (v5272 >> 0x3c)
  t117 = (v5281 >> 0x20)
  t118 = (v5283 >> (zext<64>(extract<7:0>(v5274)) & 0x3f))
  t119 = (v5290 ^ v5268)
  t120 = (v5297 * v5259)
  t121 = (v5304 ^ v4925)
  t122 = (v5378 + v5315)
  t123 = (v5380 + v5328)
  t124 = (v5747 - v4600)
  t125 = (v5779 + v5771)
  t126 = (v5789 + v4600)
  t127 = (v5846 * v3812)
  t128 = (v5890 - v5886)
  t129 = (v5874 - v5886)
  t130 = (v5886 + v5857)
  t131 = (v5908 + v5920)
  t132 = (v5900 - v5920)
  t133 = (v5892 - v5920)
  t134 = (v5932 * v5948)
  t135 = (v5924 + v5950)
  t136 = (v5940 - v5950)
  t137 = (v6011 - v3773)
  t138 = (v6021 + v6013)
  t139 = (v6031 | v4363)
  t140 = (0xfffffffffffef48f + (v6040 + v5836))
  t141 = concat(0x0, ((v6038 == 0) ? 0x1 : 0x0))
  t142 = zext<?>(v6138)
  t143 = zext<?>(v6141)
  t144 = (v6023 * v6149)
  t145 = (v6181 ^ v4660)
  t146 = (v6196 - v6189)
  t147 = (v6198 * v6149)
  t148 = (v6206 + v6189)
  t149 = (v6094 - v6331)
  t150 = (v6341 + v6333)
  t151 = (v6373 | v5948)
  t152 = (v6422 - v6331)
  t153 = (v6424 - v6418)
  t154 = (v6343 - v6418)
  t155 = (v6494 - v6490)
  t156 = (v6502 * v5948)
  t157 = (v6535 * v5948)
  t158 = (v6669 * v6676)
  t159 = (v6682 * v6676)
  t160 = (v6690 * v6688)
  t161 = (v6692 + v6678)
  t162 = (v6684 * v6704)
  t163 = (v6710 * v6676)
  t164 = (v6676 * v6688)
  t165 = (v6712 + v6706)
  t166 = (v6716 + v6706)
  t167 = (v6411 * v6811)
  t168 = (v6817 * v6819)
  t169 = (v6821 + v5853)
  t170 = (v6813 * v6833)
  t171 = (v6839 * v6811)
  t172 = (v6811 * v6819)
  t173 = (v6841 + v6835)
  t174 = (v6845 + v6835)
  t175 = (v6938 + v6418)
  t176 = (v6940 + v6490)
  t177 = (v6948 + v6510)
  t178 = -(v6510)
  t179 = (v7031 - v7029)
  t180 = (v7041 + v7033)
  t181 = (v7142 - v7144)
  t182 = (v7146 + v7154)
  t183 = (v7170 + v7162)
  t184 = (v7190 + v7154)
  t185 = (v7226 + v7144)
  t186 = (v7266 + v7258)
  t187 = (v7268 + v6042)
  t188 = (v7420 ^ v7418)
  t189 = (v7422 * v7418)
  t190 = (v7433 >> 0x3c)
  t191 = (v7442 >> 0x20)
  t192 = (v7444 >> (zext<64>(extract<7:0>(v7435)) & 0x3f))
  t193 = (v7460 ^ v7458)
  t194 = (v7462 * v7458)
  t195 = (v7473 >> 0x3c)
  t196 = (v7482 >> 0x20)
  t197 = (v7484 >> (zext<64>(extract<7:0>(v7475)) & 0x3f))
  t198 = (v7451 ^ v7429)
  t199 = (v7498 * v7418)
  t200 = (v7491 ^ v7469)
  t201 = (v7509 * v7458)
  t202 = (v7505 ^ v7516)
  t203 = (v7527 ^ v7520)
  t204 = (v7549 ^ v7536)
  t205 = (v7551 * v7536)
  t206 = (v7562 >> 0x3c)
  t207 = (v7571 >> 0x20)
  t208 = (v7573 >> (zext<64>(extract<7:0>(v7564)) & 0x3f))
  t209 = (v7580 ^ v7558)
  t210 = (v7587 * v7536)
  t211 = (v7616 ^ v7516)
  t212 = (v7627 ^ v7620)
  t213 = (v7629 | v7529)
  t214 = concat(0x6a8e46d8eb4559, ((v7641 == 1) ? 0x1 : 0x0))
  t215 = (v7647 ^ v7645)
  t216 = (v7649 * v7645)
  t217 = (v7660 >> 0x3c)
  t218 = (v7669 >> 0x20)
  t219 = (v7671 >> (zext<64>(extract<7:0>(v7662)) & 0x3f))
  t220 = (v7678 ^ v7656)
  t221 = (v7685 * v7645)
  t222 = (v7701 ^ v7516)
  t223 = concat(0x0, ((v7720 == 1) ? 0x1 : 0x0))
  t224 = (v8510 ^ v8508)
  t225 = (v8512 * v8508)
  t226 = (v8523 >> 0x3c)
  t227 = (v8532 >> 0x20)
  t228 = (v8534 >> (zext<64>(extract<7:0>(v8525)) & 0x3f))
  t229 = (v8541 ^ v8519)
  t230 = (v8552 * v8508)
  t231 = (v8559 ^ v7516)
  t232 = (v8588 + v8580)
  t233 = (v8614 + v8606)
  t234 = (v8724 - v7862)
  t235 = zext<?>(v8796)
  t236 = zext<?>(v8804)
  t237 = zext<?>(v8828)
  t238 = (v8861 >> 0x1f)
  t239 = zext<?>(v8870)
  t240 = zext<?>(v8873)
  t241 = concat(0x0, (((~(v8890) & ~(v8894)) == 1) ? 0x1 : 0x0))
  t242 = concat(0x0, (((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v8932)
  t244 = zext<?>(v8943)
  t245 = zext<?>(v8951)
  t246 = zext<?>(v8960)
  t247 = zext<?>(v8969)
  t248 = (v8961 << 0x1f)
  t249 = (v8794 >> 0x3e)
  t250 = concat(0x0, extract<7:0>(v8991))
  t251 = concat(0x0, (((~(v9016) & ~(v9020)) == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v9024)
  t253 = concat(extract<63:8>(v9025), ((v9038 == 1) ? 0x1 : 0x0))
  t254 = concat(0x0, ((((~(v8890) & ~(v8894)) == 1) ? 0x1 : 0x0) & ((v9038 == 1) ? 0x1 : 0x0)))
  t255 = concat(0x0, (((((~(v8890) & ~(v8894)) == 1) ? 0x1 : 0x0) & ((v9038 == 1) ? 0x1 : 0x0)) | (((~(v9016) & ~(v9020)) == 1) ? 0x1 : 0x0)))
  t256 = concat(0x0, (((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v9120)
  t258 = zext<?>(v9129)
  t259 = concat(extract<63:8>(v9130), ((v9143 == 1) ? 0x1 : 0x0))
  t260 = concat(0x0, (extract<7:0>(v8991) + (((((~(v8890) & ~(v8894)) == 1) ? 0x1 : 0x0) & ((v9038 == 1) ? 0x1 : 0x0)) | (((~(v9016) & ~(v9020)) == 1) ? 0x1 : 0x0))))
  t261 = concat(0x0, ((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) & ((v9143 == 1) ? 0x1 : 0x0)))
  t262 = concat(0x0, (((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) & ((v9143 == 1) ? 0x1 : 0x0)) | (((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0)))
  t263 = concat(0x0, ((((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) & ((v9143 == 1) ? 0x1 : 0x0)) | (((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8991)))
  t264 = concat(0x0, ((extract<7:0>(v8991) + (((((~(v8890) & ~(v8894)) == 1) ? 0x1 : 0x0) & ((v9038 == 1) ? 0x1 : 0x0)) | (((~(v9016) & ~(v9020)) == 1) ? 0x1 : 0x0))) - ((((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) & ((v9143 == 1) ? 0x1 : 0x0)) | (((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8991))))
  t265 = (v9193 & v8984)
  t266 = zext<?>(v9203)
  t267 = (v9204 << 0x3e)
  t268 = (v9195 | v9206)
  t269 = (v9220 - v9213)
  t270 = (v9333 + v8563)
  t271 = (v9347 + v9349)
  t272 = (v9359 + v9351)
  t273 = (v9404 + v9066)
  t274 = (v9586 * v9584)
  t275 = (v9592 >> 0x20)
  t276 = (v9601 >> 0x3c)
  t277 = (v9594 >> (zext<64>(extract<7:0>(v9603)) & 0x3f))
  t278 = (v9610 ^ v9588)
  t279 = (v9619 * v9584)
  t280 = (v9626 ^ v9580)
  t281 = (v9651 * v9630)
  t282 = -(v9653)
  t283 = (v9669 * v9630)
  t284 = (v9675 ^ v9580)
  t285 = (v9677 ^ v9671)
  t286 = (v9691 * v9630)
  t287 = (v9697 - v9693)
  t288 = extract<63:56>(v2048)
  t289 = extract<55:48>(v2048)
  t290 = extract<47:40>(v2048)
  t291 = extract<39:32>(v2048)
  t292 = extract<31:24>(v2048)
  t293 = extract<23:16>(v2048)
  t294 = extract<15:8>(v2048)
  t295 = extract<63:56>(v2050)
  t296 = extract<55:48>(v2050)
  t297 = extract<47:40>(v2050)
  t298 = extract<39:32>(v2050)
  t299 = extract<31:24>(v2050)
  t300 = extract<23:16>(v2050)
  t301 = extract<15:8>(v2050)
  t302 = extract<63:56>(v2054)
  t303 = extract<55:48>(v2054)
  t304 = extract<47:40>(v2054)
  t305 = extract<39:32>(v2054)
  t306 = extract<31:24>(v2054)
  t307 = extract<23:16>(v2054)
  t308 = extract<15:8>(v2054)
  t309 = extract<63:56>(v2058)
  t310 = extract<55:48>(v2058)
  t311 = extract<47:40>(v2058)
  t312 = extract<39:32>(v2058)
  t313 = extract<31:24>(v2058)
  t314 = extract<23:16>(v2058)
  t315 = extract<15:8>(v2058)
  t316 = extract<63:56>(v2056)
  t317 = extract<55:48>(v2056)
  t318 = extract<47:40>(v2056)
  t319 = extract<39:32>(v2056)
  t320 = extract<31:24>(v2056)
  t321 = extract<23:16>(v2056)
  t322 = extract<15:8>(v2056)
  t323 = extract<63:56>(v2051)
  t324 = extract<55:48>(v2051)
  t325 = extract<47:40>(v2051)
  t326 = extract<39:32>(v2051)
  t327 = extract<31:24>(v2051)
  t328 = extract<23:16>(v2051)
  t329 = extract<15:8>(v2051)
  t330 = extract<63:56>(v2053)
  t331 = extract<55:48>(v2053)
  t332 = extract<47:40>(v2053)
  t333 = extract<39:32>(v2053)
  t334 = extract<31:24>(v2053)
  t335 = extract<23:16>(v2053)
  t336 = extract<15:8>(v2053)
  t337 = extract<63:56>(v2055)
  t338 = extract<55:48>(v2055)
  t339 = extract<47:40>(v2055)
  t340 = extract<39:32>(v2055)
  t341 = extract<31:24>(v2055)
  t342 = extract<23:16>(v2055)
  t343 = extract<15:8>(v2055)
  t344 = extract<63:56>(v2057)
  t345 = extract<55:48>(v2057)
  t346 = extract<47:40>(v2057)
  t347 = extract<39:32>(v2057)
  t348 = extract<31:24>(v2057)
  t349 = extract<23:16>(v2057)
  t350 = extract<15:8>(v2057)
  t351 = extract<63:56>(v2403)
  t352 = extract<55:48>(v2403)
  t353 = extract<47:40>(v2403)
  t354 = extract<39:32>(v2403)
  t355 = extract<31:24>(v2403)
  t356 = extract<23:16>(v2403)
  t357 = extract<15:8>(v2403)
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2049)
  t366 = extract<55:48>(v2049)
  t367 = extract<47:40>(v2049)
  t368 = extract<39:32>(v2049)
  t369 = extract<31:24>(v2049)
  t370 = extract<23:16>(v2049)
  t371 = extract<15:8>(v2049)
  t372 = extract<63:56>(v3812)
  t373 = extract<55:48>(v3812)
  t374 = extract<47:40>(v3812)
  t375 = extract<39:32>(v3812)
  t376 = extract<31:24>(v3812)
  t377 = extract<23:16>(v3812)
  t378 = extract<15:8>(v3812)
  t379 = extract<63:56>(v3829)
  t380 = extract<55:48>(v3829)
  t381 = extract<47:40>(v3829)
  t382 = extract<39:32>(v3829)
  t383 = extract<31:24>(v3829)
  t384 = extract<23:16>(v3829)
  t385 = extract<15:8>(v3829)
  t386 = extract<63:56>(v3846)
  t387 = extract<55:48>(v3846)
  t388 = extract<47:40>(v3846)
  t389 = extract<39:32>(v3846)
  t390 = extract<31:24>(v3846)
  t391 = extract<23:16>(v3846)
  t392 = extract<15:8>(v3846)
  t393 = extract<63:56>(v4363)
  t394 = extract<55:48>(v4363)
  t395 = extract<47:40>(v4363)
  t396 = extract<39:32>(v4363)
  t397 = extract<31:24>(v4363)
  t398 = extract<23:16>(v4363)
  t399 = extract<15:8>(v4363)
  t400 = extract<63:56>(v4450)
  t401 = extract<55:48>(v4450)
  t402 = extract<47:40>(v4450)
  t403 = extract<39:32>(v4450)
  t404 = extract<31:24>(v4450)
  t405 = extract<23:16>(v4450)
  t406 = extract<15:8>(v4450)
  t407 = (((v4368 == 1) ? 0x1 : 0x0) & 0x1)
  t408 = zext<?>(v4472)
  t409 = (extract<31:0>(v4470) & v4473)
  t410 = extract<63:56>(v4477)
  t411 = extract<55:48>(v4477)
  t412 = extract<47:40>(v4477)
  t413 = extract<39:32>(v4477)
  t414 = extract<31:24>(v4476)
  t415 = extract<23:16>(v4476)
  t416 = extract<15:8>(v4476)
  t417 = extract<63:56>(v4660)
  t418 = extract<55:48>(v4660)
  t419 = extract<47:40>(v4660)
  t420 = extract<39:32>(v4660)
  t421 = extract<31:24>(v4660)
  t422 = extract<23:16>(v4660)
  t423 = extract<15:8>(v4660)
  t424 = extract<31:0>(v4673)
  t425 = (v4679 & 0x3fffffff)
  t426 = (v4692 & 0x3fffffff)
  t427 = extract<31:0>(v4714)
  t428 = (v4721 & 0x3fffffff)
  t429 = (0x3fffffff & v4757)
  t430 = extract<7:0>(v4802)
  t431 = zext<?>(v4860)
  t432 = extract<63:56>(v5127)
  t433 = extract<55:48>(v5127)
  t434 = extract<47:40>(v5127)
  t435 = extract<39:32>(v5127)
  t436 = extract<31:24>(v5127)
  t437 = extract<23:16>(v5127)
  t438 = extract<15:8>(v5127)
  t439 = extract<63:56>(v5140)
  t440 = extract<55:48>(v5140)
  t441 = extract<47:40>(v5140)
  t442 = extract<39:32>(v5140)
  t443 = extract<31:24>(v5140)
  t444 = extract<23:16>(v5140)
  t445 = extract<15:8>(v5140)
  t446 = extract<63:56>(v5153)
  t447 = extract<55:48>(v5153)
  t448 = extract<47:40>(v5153)
  t449 = extract<39:32>(v5153)
  t450 = extract<31:24>(v5153)
  t451 = extract<23:16>(v5153)
  t452 = extract<15:8>(v5153)
  t453 = extract<63:56>(v5166)
  t454 = extract<55:48>(v5166)
  t455 = extract<47:40>(v5166)
  t456 = extract<39:32>(v5166)
  t457 = extract<31:24>(v5166)
  t458 = extract<23:16>(v5166)
  t459 = extract<15:8>(v5166)
  t460 = extract<63:56>(v5179)
  t461 = extract<55:48>(v5179)
  t462 = extract<47:40>(v5179)
  t463 = extract<39:32>(v5179)
  t464 = extract<31:24>(v5179)
  t465 = extract<23:16>(v5179)
  t466 = extract<15:8>(v5179)
  t467 = (v5227 - v5234)
  t468 = extract<63:56>(v5308)
  t469 = extract<55:48>(v5308)
  t470 = extract<47:40>(v5308)
  t471 = extract<39:32>(v5308)
  t472 = extract<31:24>(v5308)
  t473 = extract<23:16>(v5308)
  t474 = extract<15:8>(v5308)
  t475 = extract<63:56>(v5853)
  t476 = extract<55:48>(v5853)
  t477 = extract<47:40>(v5853)
  t478 = extract<39:32>(v5853)
  t479 = extract<31:24>(v5853)
  t480 = extract<23:16>(v5853)
  t481 = extract<15:8>(v5853)
  t482 = extract<63:56>(v6042)
  t483 = extract<55:48>(v6042)
  t484 = extract<47:40>(v6042)
  t485 = extract<39:32>(v6042)
  t486 = extract<31:24>(v6042)
  t487 = extract<23:16>(v6042)
  t488 = extract<15:8>(v6042)
  t489 = extract<63:56>(v6003)
  t490 = extract<55:48>(v6003)
  t491 = extract<47:40>(v6003)
  t492 = extract<39:32>(v6003)
  t493 = extract<31:24>(v6003)
  t494 = extract<23:16>(v6003)
  t495 = extract<15:8>(v6003)
  t496 = ((v6038 == 0) ? 0x1 : 0x0)
  t497 = zext<?>(v6137)
  t498 = (v6138 & 0x1)
  t499 = extract<63:56>(v6160)
  t500 = extract<55:48>(v6160)
  t501 = extract<47:40>(v6160)
  t502 = extract<39:32>(v6160)
  t503 = extract<31:24>(v6160)
  t504 = extract<23:16>(v6160)
  t505 = extract<15:8>(v6160)
  t506 = extract<63:56>(v6210)
  t507 = extract<55:48>(v6210)
  t508 = extract<47:40>(v6210)
  t509 = extract<39:32>(v6210)
  t510 = extract<31:24>(v6210)
  t511 = extract<23:16>(v6210)
  t512 = extract<15:8>(v6210)
  t513 = extract<63:56>(v6432)
  t514 = extract<55:48>(v6432)
  t515 = extract<47:40>(v6432)
  t516 = extract<39:32>(v6432)
  t517 = extract<31:24>(v6432)
  t518 = extract<23:16>(v6432)
  t519 = extract<15:8>(v6432)
  t520 = extract<63:56>(v6543)
  t521 = extract<55:48>(v6543)
  t522 = extract<47:40>(v6543)
  t523 = extract<39:32>(v6543)
  t524 = extract<31:24>(v6543)
  t525 = extract<23:16>(v6543)
  t526 = extract<15:8>(v6543)
  t527 = extract<63:56>(v6792)
  t528 = extract<55:48>(v6792)
  t529 = extract<47:40>(v6792)
  t530 = extract<39:32>(v6792)
  t531 = extract<31:24>(v6792)
  t532 = extract<23:16>(v6792)
  t533 = extract<15:8>(v6792)
  t534 = extract<63:56>(v6919)
  t535 = extract<55:48>(v6919)
  t536 = extract<47:40>(v6919)
  t537 = extract<39:32>(v6919)
  t538 = extract<31:24>(v6919)
  t539 = extract<23:16>(v6919)
  t540 = extract<15:8>(v6919)
  t541 = extract<63:56>(v6986)
  t542 = extract<55:48>(v6986)
  t543 = extract<47:40>(v6986)
  t544 = extract<39:32>(v6986)
  t545 = extract<31:24>(v6986)
  t546 = extract<23:16>(v6986)
  t547 = extract<15:8>(v6986)
  t548 = extract<63:56>(v7294)
  t549 = extract<55:48>(v7294)
  t550 = extract<47:40>(v7294)
  t551 = extract<39:32>(v7294)
  t552 = extract<31:24>(v7294)
  t553 = extract<23:16>(v7294)
  t554 = extract<15:8>(v7294)
  t555 = extract<63:56>(v7334)
  t556 = extract<55:48>(v7334)
  t557 = extract<47:40>(v7334)
  t558 = extract<39:32>(v7334)
  t559 = extract<31:24>(v7334)
  t560 = extract<23:16>(v7334)
  t561 = extract<15:8>(v7334)
  t562 = (v7705 - v7712)
  t563 = extract<63:56>(v7795)
  t564 = extract<55:48>(v7795)
  t565 = extract<47:40>(v7795)
  t566 = extract<39:32>(v7795)
  t567 = extract<31:24>(v7795)
  t568 = extract<23:16>(v7795)
  t569 = extract<15:8>(v7795)
  t570 = extract<63:56>(v7808)
  t571 = extract<55:48>(v7808)
  t572 = extract<47:40>(v7808)
  t573 = extract<39:32>(v7808)
  t574 = extract<31:24>(v7808)
  t575 = extract<23:16>(v7808)
  t576 = extract<15:8>(v7808)
  t577 = extract<63:56>(v7821)
  t578 = extract<55:48>(v7821)
  t579 = extract<47:40>(v7821)
  t580 = extract<39:32>(v7821)
  t581 = extract<31:24>(v7821)
  t582 = extract<23:16>(v7821)
  t583 = extract<15:8>(v7821)
  t584 = extract<63:56>(v7834)
  t585 = extract<55:48>(v7834)
  t586 = extract<47:40>(v7834)
  t587 = extract<39:32>(v7834)
  t588 = extract<31:24>(v7834)
  t589 = extract<23:16>(v7834)
  t590 = extract<15:8>(v7834)
  t591 = extract<63:56>(v7847)
  t592 = extract<55:48>(v7847)
  t593 = extract<47:40>(v7847)
  t594 = extract<39:32>(v7847)
  t595 = extract<31:24>(v7847)
  t596 = extract<23:16>(v7847)
  t597 = extract<15:8>(v7847)
  t598 = extract<63:56>(v7864)
  t599 = extract<55:48>(v7864)
  t600 = extract<47:40>(v7864)
  t601 = extract<39:32>(v7864)
  t602 = extract<31:24>(v7864)
  t603 = extract<23:16>(v7864)
  t604 = extract<15:8>(v7864)
  t605 = extract<63:56>(v8628)
  t606 = extract<55:48>(v8628)
  t607 = extract<47:40>(v8628)
  t608 = extract<39:32>(v8628)
  t609 = extract<31:24>(v8628)
  t610 = extract<23:16>(v8628)
  t611 = extract<15:8>(v8628)
  t612 = extract<63:56>(v8738)
  t613 = extract<55:48>(v8738)
  t614 = extract<47:40>(v8738)
  t615 = extract<39:32>(v8738)
  t616 = extract<31:24>(v8738)
  t617 = extract<23:16>(v8738)
  t618 = extract<15:8>(v8738)
  t619 = extract<31:0>(v8794)
  t620 = (v8804 & 0x7fffffff)
  t621 = extract<31:0>(v8863)
  t622 = -(v8828)
  t623 = (v8870 + extract<31:0>(v8896))
  t624 = (v8932 & 0x7fffffff)
  t625 = (v8932 - v8873)
  t626 = (v8951 - extract<31:0>(v8913))
  t627 = (0x7fffffff & v8960)
  t628 = -(v8943)
  t629 = (extract<31:0>(v8863) + extract<31:0>(v8896))
  t630 = (v9024 & 0x7fffffff)
  t631 = (v8969 - v8943)
  t632 = extract<63:56>(v9066)
  t633 = extract<55:48>(v9066)
  t634 = extract<47:40>(v9066)
  t635 = extract<39:32>(v9066)
  t636 = extract<31:24>(v9066)
  t637 = extract<23:16>(v9066)
  t638 = extract<15:8>(v9066)
  t639 = extract<63:56>(v9092)
  t640 = extract<55:48>(v9092)
  t641 = extract<47:40>(v9092)
  t642 = extract<39:32>(v9092)
  t643 = extract<31:24>(v9092)
  t644 = extract<23:16>(v9092)
  t645 = extract<15:8>(v9092)
  t646 = (v8873 + extract<31:0>(v8913))
  t647 = -(v9120)
  t648 = (v9129 & 0x7fffffff)
  t649 = ((extract<7:0>(v8991) + (((((~(v8890) & ~(v8894)) == 1) ? 0x1 : 0x0) & ((v9038 == 1) ? 0x1 : 0x0)) | (((~(v9016) & ~(v9020)) == 1) ? 0x1 : 0x0))) - ((((((~(v8907) & ~(v8911)) == 1) ? 0x1 : 0x0) & ((v9143 == 1) ? 0x1 : 0x0)) | (((~(v9058) & ~(v9062)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8991)))
  t650 = zext<?>(v9202)
  t651 = extract<63:56>(v9236)
  t652 = extract<55:48>(v9236)
  t653 = extract<47:40>(v9236)
  t654 = extract<39:32>(v9236)
  t655 = extract<31:24>(v9236)
  t656 = extract<23:16>(v9236)
  t657 = extract<15:8>(v9236)
  t658 = extract<63:56>(v9369)
  t659 = extract<55:48>(v9369)
  t660 = extract<47:40>(v9369)
  t661 = extract<39:32>(v9369)
  t662 = extract<31:24>(v9369)
  t663 = extract<23:16>(v9369)
  t664 = extract<15:8>(v9369)
  t665 = extract<63:56>(v9466)
  t666 = extract<55:48>(v9466)
  t667 = extract<47:40>(v9466)
  t668 = extract<39:32>(v9466)
  t669 = extract<31:24>(v9466)
  t670 = extract<23:16>(v9466)
  t671 = extract<15:8>(v9466)
  t672 = extract<63:56>(v9498)
  t673 = extract<55:48>(v9498)
  t674 = extract<47:40>(v9498)
  t675 = extract<39:32>(v9498)
  t676 = extract<31:24>(v9498)
  t677 = extract<23:16>(v9498)
  t678 = extract<15:8>(v9498)
  t679 = extract<63:56>(v9496)
  t680 = extract<55:48>(v9496)
  t681 = extract<47:40>(v9496)
  t682 = extract<39:32>(v9496)
  t683 = extract<31:24>(v9496)
  t684 = extract<23:16>(v9496)
  t685 = extract<15:8>(v9496)
  t686 = extract<7:0>(v9644)
  t687 = (0x2 * extract<7:0>(v9644))
  t688 = (0x3 * extract<7:0>(v9644))
  t689 = (0x4 * extract<7:0>(v9644))
  t690 = (0x5 * extract<7:0>(v9644))
  t691 = (0x6 * extract<7:0>(v9644))
  t692 = (0x7 * extract<7:0>(v9644))
  t693 = (0x8 * extract<7:0>(v9644))
  t694 = (0x9 * extract<7:0>(v9644))
  t695 = (0xa * extract<7:0>(v9644))
  t696 = (0xb * extract<7:0>(v9644))
  t697 = (0xc * extract<7:0>(v9644))
  t698 = (0xd * extract<7:0>(v9644))
  t699 = (0xe * extract<7:0>(v9644))
  t700 = (0xf * extract<7:0>(v9644))
  t701 = (0x10 * extract<7:0>(v9644))
  t702 = (0x11 * extract<7:0>(v9644))
  t703 = (0x12 * extract<7:0>(v9644))
  t704 = (0x13 * extract<7:0>(v9644))
  t705 = (0x14 * extract<7:0>(v9644))
  t706 = (0x15 * extract<7:0>(v9644))
  t707 = (0x16 * extract<7:0>(v9644))
  t708 = (0x17 * extract<7:0>(v9644))
  t709 = (0x18 * extract<7:0>(v9644))
  t710 = (0x19 * extract<7:0>(v9644))
  t711 = (0x1a * extract<7:0>(v9644))
  t712 = (0x1b * extract<7:0>(v9644))
  t713 = (0x1c * extract<7:0>(v9644))
  t714 = (0x1d * extract<7:0>(v9644))
  t715 = (0x1e * extract<7:0>(v9644))
  t716 = (0x1f * extract<7:0>(v9644))
  t717 = (0x20 * extract<7:0>(v9644))
  t718 = (0x21 * extract<7:0>(v9644))
  t719 = (0x22 * extract<7:0>(v9644))
  t720 = (0x23 * extract<7:0>(v9644))
  t721 = (0x24 * extract<7:0>(v9644))
  t722 = (0x25 * extract<7:0>(v9644))
  t723 = (0x26 * extract<7:0>(v9644))
  t724 = (0x27 * extract<7:0>(v9644))
  t725 = (0x28 * extract<7:0>(v9644))
  t726 = (0x29 * extract<7:0>(v9644))
  t727 = (0x2a * extract<7:0>(v9644))
  t728 = (0x2b * extract<7:0>(v9644))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401128f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d03b1b: mov rbp, rsp
    rbp = v2770;

    // 0x140d03b25: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140d03b2d: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140d03b39: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140d03b6f: mov r11, rax
    r11 = v2830;

    // 0x140d03b72: xor r11, r9
    r11 = v2832;

    // 0x140d03b79: mov rcx, r11
    rcx = v2843;

    // 0x140d03b80: mov rsi, r11
    rsi = v2843;

    // 0x140d03b9e: mov rbx, rax
    rbx = v2830;

    // 0x140d03ba1: xor rbx, r11
    rbx = v2891;

    // 0x140d03ba8: mov rcx, rbx
    rcx = v2902;

    // 0x140d03baf: mov r9, rbx
    r9 = v2902;

    // 0x140d03bda: mov rbx, rax
    rbx = v2830;

    // 0x140d03bdd: xor rbx, rsi
    rbx = v2958;

    // 0x140d03be4: mov rcx, rbx
    rcx = v2969;

    // 0x140d03beb: mov r14, rbx
    r14 = v2969;

    // 0x140d03c0e: or rcx, r11
    rcx = v2951;

    // 0x140d03c1f: mov rbx, rax
    rbx = v2830;

    // 0x140d03c22: xor rbx, r11
    rbx = v3041;

    // 0x140d03c29: mov rcx, rbx
    rcx = v3052;

    // 0x140d03c30: mov r14, rbx
    r14 = v3052;

    // 0x140d03c5f: imul r11, rcx
    r11 = v3109;

    // 0x140d03c63: mov r13, rcx
    r13 = v3115;

    // 0x140d03c7d: mov r14, rsi
    r14 = v3156;

    // 0x140d03ccd: add r15, r10
    r15 = v3253;

    // 0x140d03d0e: imul r11, r13
    r11 = v3299;

    // 0x140d03d15: imul r8, rsi
    r8 = v3338;

    // 0x140d03d36: add rbx, r10
    rbx = v3388;

    // 0x140d03d6b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140d03d99: mov r11, rcx
    r11 = v3493;

    // 0x140d03d9c: mov rbx, rcx
    rbx = v3493;

    // 0x140d03da6: mov rcx, r11
    rcx = v3508;

    // 0x140d03dad: mov rdi, r11
    rdi = v3508;

    // 0x140d03db7: imul r8, rsi
    r8 = v3454;

    // 0x140d03dd3: mov r10, rbx
    r10 = v3499;

    // 0x140d03ddd: mov rcx, r10
    rcx = v3582;

    // 0x140d03de4: mov rdx, r10
    rdx = v3582;

    // 0x140d03df8: mov r13, rbx
    r13 = v3499;

    // 0x140d03e02: mov rcx, rbx
    rcx = v3622;

    // 0x140d03e09: mov r15, rbx
    r15 = v3622;

    // 0x140d03e3b: mov r10, r13
    r10 = v3613;

    // 0x140d03e3e: mov r15, r13
    r15 = v3613;

    // 0x140d03e4c: mov rcx, r10
    rcx = v3713;

    // 0x140d03e53: mov r11, r10
    r11 = v3713;

    // 0x140d03e7e: mov r13, qword ptr [rbp - 0x10]
    r13 = v2807;

    // 0x140d03e9a: mov r10, qword ptr [r12 + 0x120]
    r10 = v2057;

    // 0x140d03eb7: imul r11, r10
    r11 = t1;

    // 0x140d03ec2: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x140d03ec7: add r8, r11
    r8 = t2;

    // 0x140d03f00: mov rcx, r15
    rcx = v3918;

    // 0x140d03f07: mov r11, r12
    r11 = v2673;

    // 0x140d03f0a: mov r12, r15
    r12 = v3918;

    // 0x140d03f11: shr r12, cl
    r12 = v3935;

    // 0x140d03f3a: xor rax, rdi
    rax = v3986;

    // 0x140d03f41: mov rcx, rax
    rcx = v3995;

    // 0x140d03f48: mov r10, rax
    r10 = v3995;

    // 0x140d03f66: mov r9, r10
    r9 = v4053;

    // 0x140d03f83: sub r8, rbx
    r8 = v4086;

    // 0x140d03f90: imul r8, rax
    r8 = v4088;

    // 0x140d03f94: add r8, rbx
    r8 = v4109;

    // 0x140d03f9a: mov rdi, qword ptr [r11 + 0x158]
    rdi = v2059;

    // 0x140d03fa1: mov r10, r11
    r10 = v3931;

    // 0x140d03fb2: mov r15, rdi
    r15 = v4129;

    // 0x140d03fb5: xor r15, r14
    r15 = t3;

    // 0x140d03fb8: imul r15, r14
    r15 = t4;

    // 0x140d03fbc: mov rcx, r15
    rcx = v4155;

    // 0x140d03fbf: shr rcx, 0x3c
    rcx = t5;

    // 0x140d03fc3: mov rbx, r15
    rbx = v4155;

    // 0x140d03fc6: shr rbx, 0x20
    rbx = t6;

    // 0x140d03fca: shr rbx, cl
    rbx = t7;

    // 0x140d03fda: xor rbx, r15
    rbx = t8;

    // 0x140d03fdd: imul rbx, r14
    rbx = t9;

    // 0x140d03feb: mov r15, rdi
    r15 = v4129;

    // 0x140d03fee: xor r15, r14
    r15 = t10;

    // 0x140d03ff1: imul r15, r14
    r15 = t11;

    // 0x140d03ff5: mov rcx, r15
    rcx = v4216;

    // 0x140d03ff8: shr rcx, 0x3c
    rcx = t12;

    // 0x140d03ffc: mov r9, r15
    r9 = v4216;

    // 0x140d03fff: shr r9, 0x20
    r9 = t13;

    // 0x140d04003: shr r9, cl
    r9 = t14;

    // 0x140d04006: xor r9, r15
    r9 = t15;

    // 0x140d04009: imul r9, r14
    r9 = t16;

    // 0x140d0400d: xor rbx, r9
    rbx = t17;

    // 0x140d0401a: mov r15, rdi
    r15 = v4129;

    // 0x140d0401d: xor r15, r14
    r15 = t18;

    // 0x140d04020: imul r15, r14
    r15 = t19;

    // 0x140d04024: mov rcx, r15
    rcx = v4274;

    // 0x140d04027: shr rcx, 0x3c
    rcx = t20;

    // 0x140d0402b: mov r12, r15
    r12 = v4274;

    // 0x140d0402e: shr r12, 0x20
    r12 = t21;

    // 0x140d04032: shr r12, cl
    r12 = t22;

    // 0x140d0403f: xor rcx, rbx
    rcx = t23;

    // 0x140d04042: xor r12, r15
    r12 = t24;

    // 0x140d04045: imul r12, r14
    r12 = t25;

    // 0x140d04049: xor r12, r9
    r12 = t26;

    // 0x140d04056: xor rdx, r12
    rdx = t27;

    // 0x140d04059: mov rax, qword ptr [rbp - 0x18]
    rax = v3115;

    // 0x140d04063: imul r13, rax
    r13 = v4186;

    // 0x140d04067: or rdx, rcx
    rdx = t28;

    // 0x140d04071: sete bl
    rbx = t29;

    // 0x140d04074: and bl, sil
    rbx = t30;

    // 0x140d04081: mov r14, rdi
    r14 = v4129;

    // 0x140d04084: xor r14, rsi
    r14 = t31;

    // 0x140d04087: imul r14, rsi
    r14 = t32;

    // 0x140d0408b: mov rcx, r14
    rcx = v4401;

    // 0x140d0408e: shr rcx, 0x3c
    rcx = t33;

    // 0x140d04092: mov r15, r14
    r15 = v4401;

    // 0x140d04095: shr r15, 0x20
    r15 = t34;

    // 0x140d04099: shr r15, cl
    r15 = t35;

    // 0x140d0409c: xor r15, r14
    r15 = t36;

    // 0x140d0409f: imul r15, rsi
    r15 = t37;

    // 0x140d040a3: xor r15, r9
    r15 = t38;

    // 0x140d040b0: xor rax, r15
    rax = t39;

    // 0x140d040bf: sete al
    rax = t40;

    // 0x140d040c2: movzx ecx, bl
    rcx = t41;

    // 0x140d040c5: and eax, ecx
    rax = t42;

    // 0x140d040c7: mov rdx, rax
    rdx = v4477;

    // 0x140d040db: xor rdi, rsi
    rdi = t43;

    // 0x140d040de: imul rdi, rsi
    rdi = t44;

    // 0x140d040e2: mov rcx, rdi
    rcx = v4506;

    // 0x140d040e5: shr rcx, 0x3c
    rcx = t45;

    // 0x140d040e9: mov rbx, rdi
    rbx = v4506;

    // 0x140d040ec: shr rbx, 0x20
    rbx = t46;

    // 0x140d040f0: shr rbx, cl
    rbx = t47;

    // 0x140d040f3: xor rbx, rdi
    rbx = t48;

    // 0x140d040f6: imul rbx, rsi
    rbx = t49;

    // 0x140d040fa: xor rbx, r9
    rbx = t50;

    // 0x140d04100: sub rbx, r13
    rbx = t51;

    // 0x140d0410d: add r12, rbx
    r12 = t52;

    // 0x140d0411a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2807;

    // 0x140d0412e: imul r12, rdx
    r12 = t53;

    // 0x140d04134: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3158;

    // 0x140d0413e: lea r14, [r12 + r13]
    r14 = t54;

    // 0x140d0414c: sub r11, r14
    r11 = t55;

    // 0x140d0414f: neg r14
    r14 = t56;

    // 0x140d04152: add r11, 0x10b71
    r11 = t57;

    // 0x140d04164: mov rcx, qword ptr [r10 + 0x100]
    rcx = v2055;

    // 0x140d04172: imul rax, rcx
    rax = t58;

    // 0x140d0417b: mov r9d, eax
    r9 = t59;

    // 0x140d0417e: and r9d, edi
    r9 = t60;

    // 0x140d04181: mov r10, qword ptr [rbp - 0x20]
    r10 = v2794;

    // 0x140d04185: lea esi, [r10 + rax]
    rsi = t61;

    // 0x140d04189: and esi, edi
    rsi = t62;

    // 0x140d0418b: mov r8, r10
    r8 = v4690;

    // 0x140d04192: mov rcx, rax
    rcx = v4673;

    // 0x140d04195: shr rcx, 0x1e
    rcx = t63;

    // 0x140d04199: mov edx, ecx
    rdx = t64;

    // 0x140d0419b: and edx, edi
    rdx = t65;

    // 0x140d041a8: add ecx, r8d
    rcx = t66;

    // 0x140d041ab: and edi, ecx
    rdi = t67;

    // 0x140d041ad: shl rcx, 0x1e
    rcx = t68;

    // 0x140d041b1: or rsi, rcx
    rsi = t69;

    // 0x140d041b8: shr rax, 0x3c
    rax = t70;

    // 0x140d041bc: add al, r10b
    rax = v4795;

    // 0x140d041c1: seta cl
    rcx = t71;

    // 0x140d041cb: sete dl
    rdx = t72;

    // 0x140d041d2: add bl, al
    rbx = t73;

    // 0x140d041de: and rdi, rsi
    rdi = t74;

    // 0x140d041e1: movzx eax, bl
    rax = t75;

    // 0x140d041e4: shl rax, 0x3c
    rax = t76;

    // 0x140d041e8: or rdi, rax
    rdi = t77;

    // 0x140d041f5: mov rdx, rdi
    rdx = v4871;

    // 0x140d041f8: xor rdx, rax
    rdx = t78;

    // 0x140d041fb: imul rdx, rax
    rdx = t79;

    // 0x140d041ff: mov rcx, rdx
    rcx = v4889;

    // 0x140d04202: shr rcx, 0x3c
    rcx = t80;

    // 0x140d04206: mov rsi, rdx
    rsi = v4889;

    // 0x140d04209: shr rsi, 0x20
    rsi = t81;

    // 0x140d0420d: shr rsi, cl
    rsi = t82;

    // 0x140d04210: xor rsi, rdx
    rsi = t83;

    // 0x140d04213: imul rsi, rax
    rsi = t84;

    // 0x140d04221: mov rdx, rdi
    rdx = v4871;

    // 0x140d04224: xor rdx, rax
    rdx = t85;

    // 0x140d04227: imul rdx, rax
    rdx = t86;

    // 0x140d0422b: mov rcx, rdx
    rcx = v4940;

    // 0x140d0422e: shr rcx, 0x3c
    rcx = t87;

    // 0x140d04232: mov r8, rdx
    r8 = v4940;

    // 0x140d04235: shr r8, 0x20
    r8 = t88;

    // 0x140d04239: shr r8, cl
    r8 = t89;

    // 0x140d0423c: xor r8, rdx
    r8 = t90;

    // 0x140d0423f: imul r8, rax
    r8 = t91;

    // 0x140d04243: xor r8, rsi
    r8 = t92;

    // 0x140d04250: mov rdx, rdi
    rdx = v4871;

    // 0x140d04253: xor rdx, rax
    rdx = t93;

    // 0x140d04256: imul rdx, rax
    rdx = t94;

    // 0x140d0425a: mov rcx, rdx
    rcx = v4998;

    // 0x140d0425d: shr rcx, 0x3c
    rcx = t95;

    // 0x140d04261: mov r9, rdx
    r9 = v4998;

    // 0x140d04264: shr r9, 0x20
    r9 = t96;

    // 0x140d04268: shr r9, cl
    r9 = t97;

    // 0x140d04275: xor rcx, r8
    rcx = t98;

    // 0x140d04278: xor r9, rdx
    r9 = t99;

    // 0x140d0427b: imul r9, rax
    r9 = t100;

    // 0x140d0427f: xor r9, rsi
    r9 = t101;

    // 0x140d0428c: xor rax, r9
    rax = t102;

    // 0x140d0428f: or rax, rcx
    rax = t103;

    // 0x140d04292: sete bl
    rbx = t104;

    // 0x140d0429f: mov rdx, rdi
    rdx = v4871;

    // 0x140d042a2: xor rdx, rax
    rdx = t105;

    // 0x140d042a5: imul rdx, rax
    rdx = t106;

    // 0x140d042a9: mov rcx, rdx
    rcx = v5083;

    // 0x140d042ac: shr rcx, 0x3c
    rcx = t107;

    // 0x140d042b0: mov r8, rdx
    r8 = v5083;

    // 0x140d042b3: shr r8, 0x20
    r8 = t108;

    // 0x140d042b7: shr r8, cl
    r8 = t109;

    // 0x140d042ba: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3931;

    // 0x140d042be: mov r9, qword ptr [rcx]
    r9 = v2710;

    // 0x140d042c5: mov r9, qword ptr [rcx + 0x30]
    r9 = v2050;

    // 0x140d042d0: mov r9, qword ptr [rcx + 0x50]
    r9 = v2054;

    // 0x140d042d8: mov r9, qword ptr [rcx + 0xe8]
    r9 = v2051;

    // 0x140d042e6: mov r9, qword ptr [rcx + 0xf8]
    r9 = v2053;

    // 0x140d042f4: mov r9, qword ptr [rcx + 0x170]
    r9 = v2049;

    // 0x140d04309: mov r9, qword ptr [rbp - 0x28]
    r9 = v3793;

    // 0x140d0430d: mov r10, qword ptr [rbp - 0x38]
    r10 = v3261;

    // 0x140d04315: xor r8, rdx
    r8 = t110;

    // 0x140d04318: imul r8, rax
    r8 = t111;

    // 0x140d0431f: xor r8, rsi
    r8 = t112;

    // 0x140d04334: sete cl
    rcx = t113;

    // 0x140d0433c: mov rbx, rcx
    rbx = v5250;

    // 0x140d04349: xor rdi, rax
    rdi = t114;

    // 0x140d0434c: imul rdi, rax
    rdi = t115;

    // 0x140d04350: mov rcx, rdi
    rcx = v5268;

    // 0x140d04353: shr rcx, 0x3c
    rcx = t116;

    // 0x140d04357: mov rdx, rdi
    rdx = v5268;

    // 0x140d0435a: shr rdx, 0x20
    rdx = t117;

    // 0x140d0435e: shr rdx, cl
    rdx = t118;

    // 0x140d04361: xor rdx, rdi
    rdx = t119;

    // 0x140d04364: imul rdx, rax
    rdx = t120;

    // 0x140d04368: xor rdx, rsi
    rdx = t121;

    // 0x140d0436b: mov r8, rdx
    r8 = v5308;

    // 0x140d04372: sub r14, r11
    r14 = v4627;

    // 0x140d0437f: mov r10, qword ptr [rbp - 0x30]
    r10 = v3613;

    // 0x140d04383: mov rsi, r10
    rsi = v5338;

    // 0x140d0438d: mov rcx, rsi
    rcx = v5349;

    // 0x140d04394: mov rdi, rsi
    rdi = v5349;

    // 0x140d043a8: add rdx, r8
    rdx = t122;

    // 0x140d043ab: add rdx, r14
    rdx = t123;

    // 0x140d043bf: mov r8, r10
    r8 = v5338;

    // 0x140d043c9: mov rcx, r8
    rcx = v5418;

    // 0x140d043d0: mov rsi, r8
    rsi = v5418;

    // 0x140d043ee: mov r8, r10
    r8 = v5338;

    // 0x140d043f8: mov rcx, r8
    rcx = v5476;

    // 0x140d043ff: mov r9, r8
    r9 = v5476;

    // 0x140d04406: shr r9, cl
    r9 = v5491;

    // 0x140d0443a: mov r8, r10
    r8 = v5338;

    // 0x140d04444: mov rcx, r8
    rcx = v5559;

    // 0x140d0444b: mov r9, r8
    r9 = v5559;

    // 0x140d0446c: mov r9, rbx
    r9 = v5257;

    // 0x140d04482: mov r14, rcx
    r14 = v5646;

    // 0x140d0448f: mov rdi, r10
    rdi = v5338;

    // 0x140d04499: mov rcx, rdi
    rcx = v5661;

    // 0x140d044a0: mov rbx, rdi
    rbx = v5661;

    // 0x140d044a3: mov r10, rdi
    r10 = v5661;

    // 0x140d044b7: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3396;

    // 0x140d044bb: mov r8, qword ptr [rbp - 0x48]
    r8 = v3541;

    // 0x140d044d4: mov rax, rbx
    rax = v5727;

    // 0x140d044da: sub rax, r12
    rax = t124;

    // 0x140d044dd: sub rax, r11
    rax = v5755;

    // 0x140d044e0: sub rax, rdx
    rax = v5763;

    // 0x140d044ed: add rcx, rax
    rcx = t125;

    // 0x140d044f4: add r13, r12
    r13 = t126;

    // 0x140d044f7: add r13, r11
    r13 = v5797;

    // 0x140d044fa: add r13, rdx
    r13 = v5805;

    // 0x140d04505: add r13, rcx
    r13 = v5813;

    // 0x140d04515: imul rax, qword ptr [rbp - 0x90]
    rax = t127;

    // 0x140d0451d: mov rcx, rax
    rcx = v5853;

    // 0x140d04524: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3793;

    // 0x140d04528: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3829;

    // 0x140d0452f: add rsi, rdi
    rsi = v5872;

    // 0x140d04532: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4096;

    // 0x140d04539: mov rax, r8
    rax = v5882;

    // 0x140d0453c: imul rax, rsi
    rax = v5874;

    // 0x140d04540: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3846;

    // 0x140d04544: sub rdx, rax
    rdx = t128;

    // 0x140d04547: sub rsi, rax
    rsi = t129;

    // 0x140d0454a: add rax, rcx
    rax = t130;

    // 0x140d0454d: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4341;

    // 0x140d04551: mov rcx, rbx
    rcx = v5916;

    // 0x140d04554: imul rcx, rdx
    rcx = v5892;

    // 0x140d04558: add rax, rcx
    rax = t131;

    // 0x140d0455b: sub rsi, rcx
    rsi = t132;

    // 0x140d0455e: sub rdx, rcx
    rdx = t133;

    // 0x140d04561: mov r15, qword ptr [rbp - 0xb8]
    r15 = v4477;

    // 0x140d04568: imul rsi, r15
    rsi = t134;

    // 0x140d0456c: add rax, rsi
    rax = t135;

    // 0x140d0456f: sub rdx, rsi
    rdx = t136;

    // 0x140d04572: mov rcx, r14
    rcx = v5709;

    // 0x140d04575: or rcx, qword ptr [rbp - 0x80]
    rcx = v4643;

    // 0x140d04579: or rcx, r9
    rcx = v5615;

    // 0x140d04580: mov r14, rcx
    r14 = v5979;

    // 0x140d04587: add rdx, rax
    rdx = v5954;

    // 0x140d0458a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5127;

    // 0x140d04591: sub rcx, qword ptr [rbp - 0x50]
    rcx = t137;

    // 0x140d0459f: add rax, rcx
    rax = t138;

    // 0x140d045a2: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4450;

    // 0x140d045a9: or rcx, qword ptr [rbp - 0xd0]
    rcx = t139;

    // 0x140d045ba: lea rsi, [rcx + r13 - 0x10b71]
    rsi = t140;

    // 0x140d045c6: mov r10, qword ptr [rbp - 0x60]
    r10 = v3931;

    // 0x140d045d1: setne r11b
    r11 = t141;

    // 0x140d045df: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2807;

    // 0x140d045fa: or r11b, cl
    r11 = t141;

    // 0x140d04607: movzx esi, r11b
    rsi = t142;

    // 0x140d0460b: and esi, edx
    rsi = t143;

    // 0x140d0460d: or rsi, r14
    rsi = v6142;

    // 0x140d04610: imul rax, rsi
    rax = t144;

    // 0x140d04614: add rax, rdi
    rax = v6156;

    // 0x140d04628: xor rax, qword ptr [rbp - 0xe0]
    rax = t145;

    // 0x140d0462f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5153;

    // 0x140d04636: sub rcx, rax
    rcx = t146;

    // 0x140d04639: imul rcx, rsi
    rcx = t147;

    // 0x140d0463d: add rcx, rax
    rcx = t148;

    // 0x140d04655: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2794;

    // 0x140d0465d: mov r12, r8
    r12 = v5882;

    // 0x140d04660: mov rdi, r8
    rdi = v5882;

    // 0x140d04671: mov r8, rdi
    r8 = v6243;

    // 0x140d04678: add r8, rsi
    r8 = v6235;

    // 0x140d0468d: add rax, rdi
    rax = v6263;

    // 0x140d04694: mov r11, rbx
    r11 = v5916;

    // 0x140d04697: add r8, rax
    r8 = v6281;

    // 0x140d0469a: sub rdi, rax
    rdi = v6263;

    // 0x140d046a1: mov rax, rcx
    rax = v6233;

    // 0x140d046b2: add r13, rdi
    r13 = v6295;

    // 0x140d046b5: add rcx, rdi
    rcx = v6295;

    // 0x140d046b8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5140;

    // 0x140d046bc: sub r9, rdi
    r9 = t149;

    // 0x140d046c9: add rbx, r9
    rbx = t150;

    // 0x140d046cc: mov rax, qword ptr [rbp - 0xf8]
    rax = v4053;

    // 0x140d046e7: mov r10, r11
    r10 = v6285;

    // 0x140d04709: add rsi, rax
    rsi = v6386;

    // 0x140d0470c: imul rsi, r12
    rsi = v6388;

    // 0x140d04714: or r10, r15
    r10 = t151;

    // 0x140d04717: imul r12, rbx
    r12 = v6343;

    // 0x140d0471b: mov r9, qword ptr [rbp - 0x68]
    r9 = v5179;

    // 0x140d0471f: sub r9, rdi
    r9 = t152;

    // 0x140d04722: sub r9, r12
    r9 = t153;

    // 0x140d04729: imul r14, r11
    r14 = v6363;

    // 0x140d0473d: imul rsi, r11
    rsi = v6465;

    // 0x140d04745: mov rdi, r11
    rdi = v6285;

    // 0x140d04748: imul rdi, r9
    rdi = v6432;

    // 0x140d0474c: sub rbx, r12
    rbx = t154;

    // 0x140d0474f: sub rbx, rdi
    rbx = t155;

    // 0x140d04752: imul rbx, r15
    rbx = t156;

    // 0x140d0476a: imul rsi, r15
    rsi = t157;

    // 0x140d04776: add r8, r15
    r8 = v6558;

    // 0x140d04779: sub rcx, r15
    rcx = v6323;

    // 0x140d0477c: sub r13, r15
    r13 = v6315;

    // 0x140d0477f: mov rax, rcx
    rax = v6570;

    // 0x140d04782: mov r9, qword ptr [rbp - 0x80]
    r9 = v4643;

    // 0x140d0478a: add r8, rax
    r8 = v6590;

    // 0x140d0478d: sub r13, rax
    r13 = v6578;

    // 0x140d04790: sub rcx, rax
    rcx = v6570;

    // 0x140d04793: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5257;

    // 0x140d0479e: add r8, r13
    r8 = v6620;

    // 0x140d047a1: sub rcx, r13
    rcx = v6610;

    // 0x140d047a4: mov r15, qword ptr [rbp - 0x30]
    r15 = v5709;

    // 0x140d047ac: add rcx, r8
    rcx = v6624;

    // 0x140d047af: mov r11, qword ptr [rbp - 0x60]
    r11 = v3931;

    // 0x140d047c7: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v5166;

    // 0x140d047ce: imul rax, rcx
    rax = t158;

    // 0x140d047d2: mov rdx, r10
    rdx = v6411;

    // 0x140d047d5: imul rdx, rcx
    rdx = t159;

    // 0x140d047e3: mov r8, rdx
    r8 = v6684;

    // 0x140d047e6: imul r8, r13
    r8 = t160;

    // 0x140d047ea: add r8, rax
    r8 = t161;

    // 0x140d047f7: imul rdx, rax
    rdx = t162;

    // 0x140d04805: imul rax, rcx
    rax = t163;

    // 0x140d04809: imul rcx, r13
    rcx = t164;

    // 0x140d0480d: add rax, rdx
    rax = t165;

    // 0x140d04810: add rcx, rdx
    rcx = t166;

    // 0x140d04813: mov rdx, rax
    rdx = v6720;

    // 0x140d04816: mov r13, r9
    r13 = v6588;

    // 0x140d0481d: add r8, rdx
    r8 = v6696;

    // 0x140d04820: sub rcx, rdx
    rcx = v6728;

    // 0x140d04823: sub rax, rdx
    rax = v6720;

    // 0x140d0482a: add r8, rcx
    r8 = v6744;

    // 0x140d0482d: sub rax, rcx
    rax = v6760;

    // 0x140d04834: add rax, r8
    rax = v6772;

    // 0x140d0483e: mov r8, qword ptr [rbp - 0x90]
    r8 = v3812;

    // 0x140d04845: imul r10, r8
    r10 = t167;

    // 0x140d04849: mov rax, r10
    rax = v6813;

    // 0x140d04856: imul rax, rdx
    rax = t168;

    // 0x140d0485a: add rax, qword ptr [rbp - 0x48]
    rax = t169;

    // 0x140d04868: imul r10, rcx
    r10 = t170;

    // 0x140d04876: imul rcx, r8
    rcx = t171;

    // 0x140d0487a: imul r8, rdx
    r8 = t172;

    // 0x140d0487e: add rcx, r10
    rcx = t173;

    // 0x140d04881: add r8, r10
    r8 = t174;

    // 0x140d04884: mov rdx, rcx
    rdx = v6849;

    // 0x140d0488b: add rax, rdx
    rax = v6825;

    // 0x140d0488e: sub r8, rdx
    r8 = v6857;

    // 0x140d04891: sub rcx, rdx
    rcx = v6849;

    // 0x140d04898: add rax, r8
    rax = v6871;

    // 0x140d0489b: sub rcx, r8
    rcx = v6887;

    // 0x140d048a2: add rcx, rax
    rcx = v6899;

    // 0x140d048ac: mov rax, qword ptr [rbp - 0x70]
    rax = v5140;

    // 0x140d048b0: add rax, r12
    rax = t175;

    // 0x140d048b3: add rax, rdi
    rax = t176;

    // 0x140d048b6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6432;

    // 0x140d048bd: add rax, rbx
    rax = t177;

    // 0x140d048c0: sub rcx, rbx
    rcx = t178;

    // 0x140d048c8: add rcx, rax
    rcx = v6966;

    // 0x140d048d2: mov r10, r11
    r10 = v6654;

    // 0x140d048ed: lea rcx, [r14 + rax]
    rcx = v7007;

    // 0x140d048f1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5308;

    // 0x140d048f5: sub rdi, rcx
    rdi = t179;

    // 0x140d04902: add rdx, rdi
    rdx = t180;

    // 0x140d04905: mov r9, qword ptr [rbp - 0x58]
    r9 = v5727;

    // 0x140d0490c: sub r9, rax
    r9 = v7053;

    // 0x140d04913: mov rdi, rsi
    rdi = v6618;

    // 0x140d04916: sub r9, rdx
    r9 = v7061;

    // 0x140d0492a: add rcx, rdx
    rcx = v7093;

    // 0x140d0493e: add rdx, rax
    rdx = v7111;

    // 0x140d04948: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6514;

    // 0x140d0494c: mov r11, qword ptr [rbp - 0x20]
    r11 = v6543;

    // 0x140d04950: sub rsi, r11
    rsi = t181;

    // 0x140d0495d: lea rax, [rsi + r9]
    rax = t182;

    // 0x140d04965: sub rsi, rax
    rsi = v7146;

    // 0x140d04972: add rcx, rsi
    rcx = t183;

    // 0x140d04979: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4024;

    // 0x140d04984: sub rsi, rcx
    rsi = v7162;

    // 0x140d04987: add rsi, r9
    rsi = t184;

    // 0x140d0498e: add rdx, qword ptr [rbp - 0x100]
    rdx = v3462;

    // 0x140d0499d: add rdx, r11
    rdx = t185;

    // 0x140d049a0: add rdx, rax
    rdx = v7234;

    // 0x140d049a3: add rdx, rcx
    rdx = v7242;

    // 0x140d049a6: add rdx, rsi
    rdx = v7250;

    // 0x140d049b3: add rax, rdx
    rax = t186;

    // 0x140d049b6: add rax, qword ptr [rbp - 0x50]
    rax = t187;

    // 0x140d049ba: mov r12, r10
    r12 = v7005;

    // 0x140d049c4: pop rbp
    rbp = v2057;

    // 0x1418603c7: mov rbp, rsp
    rbp = v7299;

    // 0x1418603d1: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1418603dd: mov r13, qword ptr [r12 + 0xe8]
    r13 = v6210;

    // 0x1418603e5: mov r15, qword ptr [r12 + 0x198]
    r15 = v7123;

    // 0x141860414: mov r9, rdi
    r9 = v7366;

    // 0x14186041a: mov rcx, r9
    rcx = v7370;

    // 0x141860434: add rax, rdx
    rax = v7402;

    // 0x141860441: mov r11, r13
    r11 = v7334;

    // 0x141860444: xor r11, r10
    r11 = t188;

    // 0x141860447: imul r11, r10
    r11 = t189;

    // 0x14186044b: mov rcx, r11
    rcx = v7429;

    // 0x14186044e: shr rcx, 0x3c
    rcx = t190;

    // 0x141860452: mov rdx, r11
    rdx = v7429;

    // 0x141860455: shr rdx, 0x20
    rdx = t191;

    // 0x141860459: shr rdx, cl
    rdx = t192;

    // 0x141860466: mov r14, r13
    r14 = v7334;

    // 0x141860469: xor r14, rbx
    r14 = t193;

    // 0x14186046c: imul r14, rbx
    r14 = t194;

    // 0x141860470: mov rcx, r14
    rcx = v7469;

    // 0x141860473: shr rcx, 0x3c
    rcx = t195;

    // 0x141860477: mov r8, r14
    r8 = v7469;

    // 0x14186047a: shr r8, 0x20
    r8 = t196;

    // 0x14186047e: shr r8, cl
    r8 = t197;

    // 0x141860481: xor rdx, r11
    rdx = t198;

    // 0x141860484: imul rdx, r10
    rdx = t199;

    // 0x141860488: xor r8, r14
    r8 = t200;

    // 0x14186048b: imul r8, rbx
    r8 = t201;

    // 0x14186048f: xor rdx, r8
    rdx = t202;

    // 0x14186049c: xor r10, rdx
    r10 = t203;

    // 0x1418604ad: mov r11, r13
    r11 = v7334;

    // 0x1418604b0: xor r11, rdx
    r11 = t204;

    // 0x1418604b3: imul r11, rdx
    r11 = t205;

    // 0x1418604b7: mov rcx, r11
    rcx = v7558;

    // 0x1418604ba: shr rcx, 0x3c
    rcx = t206;

    // 0x1418604be: mov rbx, r11
    rbx = v7558;

    // 0x1418604c1: shr rbx, 0x20
    rbx = t207;

    // 0x1418604c5: shr rbx, cl
    rbx = t208;

    // 0x1418604c8: xor rbx, r11
    rbx = t209;

    // 0x1418604d0: mov r14, rcx
    r14 = v7596;

    // 0x1418604d7: imul rbx, rdx
    rbx = t210;

    // 0x1418604db: xor rbx, r8
    rbx = t211;

    // 0x1418604e8: xor rcx, rbx
    rcx = t212;

    // 0x1418604eb: or rcx, r10
    rcx = t213;

    // 0x1418604ee: sete dl
    rdx = t214;

    // 0x1418604fb: mov r11, r13
    r11 = v7334;

    // 0x1418604fe: xor r11, r10
    r11 = t215;

    // 0x141860501: imul r11, r10
    r11 = t216;

    // 0x141860505: mov rcx, r11
    rcx = v7656;

    // 0x141860508: shr rcx, 0x3c
    rcx = t217;

    // 0x14186050c: mov rbx, r11
    rbx = v7656;

    // 0x14186050f: shr rbx, 0x20
    rbx = t218;

    // 0x141860513: shr rbx, cl
    rbx = t219;

    // 0x141860516: xor rbx, r11
    rbx = t220;

    // 0x14186051d: imul rbx, r10
    rbx = t221;

    // 0x141860521: xor rbx, r8
    rbx = t222;

    // 0x141860536: sete dl
    rdx = t223;

    // 0x141860542: or rdx, r14
    rdx = v7603;

    // 0x141860561: add rdx, rcx
    rdx = v7770;

    // 0x141860574: mov rbx, qword ptr [r12]
    rbx = v6042;

    // 0x14186057c: mov rcx, qword ptr [r12 + 8]
    rcx = v6003;

    // 0x141860585: mov rcx, qword ptr [r12 + 0x30]
    rcx = v6160;

    // 0x14186058e: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141860597: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418605a3: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1418605ab: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1418605b3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6986;

    // 0x1418605e4: mov rcx, rdi
    rcx = v7901;

    // 0x1418605fe: add rax, rdx
    rax = v7933;

    // 0x14186063a: add rdx, rax
    rdx = v7995;

    // 0x141860662: add rcx, rax
    rcx = v8042;

    // 0x141860698: mov rsi, r14
    rsi = v7951;

    // 0x14186069b: xor rsi, rax
    rsi = v8118;

    // 0x1418606a2: mov rcx, rsi
    rcx = v8129;

    // 0x1418606a9: mov rdi, rsi
    rdi = v8129;

    // 0x1418606c0: mov r10, r14
    r10 = v7951;

    // 0x1418606c3: xor r10, r9
    r10 = v8165;

    // 0x1418606ca: mov rcx, r10
    rcx = v8176;

    // 0x1418606d1: mov rsi, r10
    rsi = v8176;

    // 0x1418606f3: mov r10, r14
    r10 = v7951;

    // 0x1418606f6: xor r10, r9
    r10 = v8227;

    // 0x1418606fd: mov rcx, r10
    rcx = v8238;

    // 0x141860704: mov r11, r10
    r11 = v8238;

    // 0x14186073c: mov r10, r14
    r10 = v7951;

    // 0x14186073f: xor r10, rdi
    r10 = v8304;

    // 0x141860746: mov rcx, r10
    rcx = v8315;

    // 0x14186074d: mov r11, r10
    r11 = v8315;

    // 0x141860781: mov r10, r14
    r10 = v7951;

    // 0x141860784: xor r10, r9
    r10 = v8387;

    // 0x14186078b: mov rcx, r10
    rcx = v8398;

    // 0x141860792: mov r11, r10
    r11 = v8398;

    // 0x1418607d7: mov r9, rcx
    r9 = v8485;

    // 0x1418607e4: sub rdx, rax
    rdx = v8498;

    // 0x1418607f1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7334;

    // 0x1418607f5: xor rdi, rsi
    rdi = t224;

    // 0x1418607f8: imul rdi, rsi
    rdi = t225;

    // 0x1418607fc: mov rcx, rdi
    rcx = v8519;

    // 0x1418607ff: shr rcx, 0x3c
    rcx = t226;

    // 0x141860803: mov r10, rdi
    r10 = v8519;

    // 0x141860806: shr r10, 0x20
    r10 = t227;

    // 0x14186080a: shr r10, cl
    r10 = t228;

    // 0x141860812: xor r10, rdi
    r10 = t229;

    // 0x141860815: imul r10, rsi
    r10 = t230;

    // 0x141860819: xor r10, r8
    r10 = t231;

    // 0x14186081c: mov rcx, r10
    rcx = v8563;

    // 0x14186081f: sub rcx, rax
    rcx = v8570;

    // 0x141860822: sub rcx, rdx
    rcx = v8572;

    // 0x14186082f: add rsi, rcx
    rsi = t232;

    // 0x141860832: add rax, rbx
    rax = v7795;

    // 0x141860835: add rax, rdx
    rax = v8598;

    // 0x141860842: add rcx, rax
    rcx = t233;

    // 0x14186084a: add rcx, rsi
    rcx = v8616;

    // 0x14186085a: mov rax, r14
    rax = v7951;

    // 0x141860860: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7808;

    // 0x141860864: sub rcx, rax
    rcx = v8673;

    // 0x141860867: or r9, qword ptr [rbp - 0x38]
    r9 = v7746;

    // 0x141860873: add rcx, rax
    rcx = v8666;

    // 0x14186087a: mov rax, qword ptr [rbp - 0x20]
    rax = v7821;

    // 0x14186087e: sub rax, r13
    rax = t234;

    // 0x141860885: add rax, r13
    rax = v7862;

    // 0x14186088c: mov rax, qword ptr [rbp - 0x28]
    rax = v7834;

    // 0x141860890: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7879;

    // 0x141860894: sub rax, rcx
    rax = v8757;

    // 0x14186089b: add rax, rcx
    rax = v8759;

    // 0x1418608a5: mov r15, qword ptr [rbp - 0x80]
    r15 = v7847;

    // 0x1418608a9: or eax, r15d
    rax = t235;

    // 0x1418608ac: lea r8d, [r14 + r15]
    r8 = t236;

    // 0x1418608b0: mov ebx, r8d
    rbx = t236;

    // 0x1418608c0: and ebx, edi
    rbx = t237;

    // 0x1418608c5: mov rcx, r14
    rcx = v7951;

    // 0x1418608d2: mov rdx, r15
    rdx = v8794;

    // 0x1418608d5: shr rdx, 0x1f
    rdx = t238;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    r11 = t239;

    // 0x1418608dd: or ecx, edx
    rcx = t240;

    // 0x1418608e3: seta sil
    rsi = t241;

    // 0x1418608ec: seta al
    rax = t242;

    // 0x1418608f9: mov r13, qword ptr [rbp - 0x10]
    r13 = v8050;

    // 0x1418608fd: mov r12, qword ptr [rbp - 0x70]
    r12 = v8099;

    // 0x141860905: add r11d, esi
    r11 = t243;

    // 0x141860908: mov ebx, r11d
    rbx = t243;

    // 0x14186090b: and ebx, edi
    rbx = t244;

    // 0x14186090d: sub r11d, ecx
    r11 = t245;

    // 0x141860910: sub r11d, eax
    r11 = t246;

    // 0x141860913: and edi, r11d
    rdi = t247;

    // 0x141860916: shl r11, 0x1f
    r11 = t248;

    // 0x14186091a: or r8, r11
    r8 = v8977;

    // 0x14186091d: shr r15, 0x3e
    r15 = t249;

    // 0x141860928: or r11b, r15b
    r11 = t250;

    // 0x14186092e: seta r9b
    r9 = t251;

    // 0x141860932: add edx, esi
    rdx = t252;

    // 0x14186093a: sete dl
    rdx = t253;

    // 0x14186093d: and sil, dl
    rsi = t254;

    // 0x141860940: or sil, r9b
    rsi = t255;

    // 0x141860945: mov r12, qword ptr [rbp - 0x58]
    r12 = v7284;

    // 0x141860949: mov r9, qword ptr [rbp - 0x48]
    r9 = v8628;

    // 0x141860951: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8705;

    // 0x14186095a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8738;

    // 0x141860963: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8773;

    // 0x14186096c: seta dl
    rdx = t256;

    // 0x14186096f: add ecx, eax
    rcx = t257;

    // 0x141860971: neg ecx
    rcx = t258;

    // 0x141860979: sete cl
    rcx = t259;

    // 0x14186097c: add r14b, r15b
    r14 = t250;

    // 0x14186097f: add r14b, sil
    r14 = t260;

    // 0x141860982: and al, cl
    rax = t261;

    // 0x141860984: or al, dl
    rax = t262;

    // 0x141860986: add al, r11b
    rax = t263;

    // 0x141860989: sub r14b, al
    r14 = t264;

    // 0x141860996: and rax, r8
    rax = t265;

    // 0x141860999: movzx ecx, r14b
    rcx = t266;

    // 0x14186099d: shl rcx, 0x3e
    rcx = t267;

    // 0x1418609a1: or rax, rcx
    rax = t268;

    // 0x1418609a4: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7334;

    // 0x1418609a8: sub rcx, rax
    rcx = t269;

    // 0x1418609ab: mov rdx, qword ptr [rbp - 8]
    rdx = v8683;

    // 0x1418609b3: add rcx, rax
    rcx = v9213;

    // 0x1418609be: mov rax, qword ptr [rbp - 0x98]
    rax = v7780;

    // 0x1418609cd: mov rax, qword ptr [rbp - 0x90]
    rax = v7864;

    // 0x1418609d4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8468;

    // 0x1418609d8: sub rax, rcx
    rax = v9268;

    // 0x1418609df: add rax, rcx
    rax = v9270;

    // 0x141860a17: add rax, r10
    rax = t270;

    // 0x141860a1f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7795;

    // 0x141860a23: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7860;

    // 0x141860a2a: add rdx, rsi
    rdx = t271;

    // 0x141860a37: add rcx, rdx
    rcx = t272;

    // 0x141860a3a: add rcx, rax
    rcx = v9361;

    // 0x141860a54: add rax, rsi
    rax = v9349;

    // 0x141860a64: add rcx, r9
    rcx = t273;

    // 0x141860a6e: pop rbp
    rbp = v7294;

    // 0x1404706e8: mov rsp, r12
    rsp = v9064;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9079;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9092;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9105;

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
    r9 = v9236;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9255;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6792;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6919;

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
    rdx = v9284;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9452;

    // 0x14014ff7b: mov rax, rcx
    rax = v9446;

    // 0x14014ff88: mov r10, rsi
    r10 = v9580;

    // 0x14014ff8b: imul r10, r8
    r10 = t274;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9588;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t275;

    // 0x14014ff96: mov rcx, r10
    rcx = v9588;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t276;

    // 0x14014ff9d: shr rbx, cl
    rbx = t277;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9502;

    // 0x14014ffa3: xor rbx, r10
    rbx = t278;

    // 0x14014ffa6: imul rbx, r8
    rbx = t279;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t280;

    // 0x14014ffb1: or rax, r9
    rax = v9476;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t281;

    // 0x14014ffc9: neg rcx
    rcx = t282;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t283;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t284;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t285;

    // 0x14014fff8: imul rdx, rbx
    rdx = t286;

    // 0x140150003: sub r9, rdx
    r9 = t287;

    // 0x140150006: mov rdx, rax
    rdx = v9644;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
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
    *(uint8_t*)0x7fff001fee77 = t295;
    *(uint8_t*)0x7fff001fee76 = t296;
    *(uint8_t*)0x7fff001fee75 = t297;
    *(uint8_t*)0x7fff001fee74 = t298;
    *(uint8_t*)0x7fff001fee73 = t299;
    *(uint8_t*)0x7fff001fee72 = t300;
    *(uint8_t*)0x7fff001fee71 = t301;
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
    *(uint8_t*)0x7fff001fee97 = t302;
    *(uint8_t*)0x7fff001fee96 = t303;
    *(uint8_t*)0x7fff001fee95 = t304;
    *(uint8_t*)0x7fff001fee94 = t305;
    *(uint8_t*)0x7fff001fee93 = t306;
    *(uint8_t*)0x7fff001fee92 = t307;
    *(uint8_t*)0x7fff001fee91 = t308;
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
    *(uint8_t*)0x7fff001feecf = t309;
    *(uint8_t*)0x7fff001feece = t310;
    *(uint8_t*)0x7fff001feecd = t311;
    *(uint8_t*)0x7fff001feecc = t312;
    *(uint8_t*)0x7fff001feecb = t313;
    *(uint8_t*)0x7fff001feeca = t314;
    *(uint8_t*)0x7fff001feec9 = t315;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t316;
    *(uint8_t*)0x7fff001fee26 = t317;
    *(uint8_t*)0x7fff001fee25 = t318;
    *(uint8_t*)0x7fff001fee24 = t319;
    *(uint8_t*)0x7fff001fee23 = t320;
    *(uint8_t*)0x7fff001fee22 = t321;
    *(uint8_t*)0x7fff001fee21 = t322;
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
    *(uint8_t*)0x7fff001fef2f = t323;
    *(uint8_t*)0x7fff001fef2e = t324;
    *(uint8_t*)0x7fff001fef2d = t325;
    *(uint8_t*)0x7fff001fef2c = t326;
    *(uint8_t*)0x7fff001fef2b = t327;
    *(uint8_t*)0x7fff001fef2a = t328;
    *(uint8_t*)0x7fff001fef29 = t329;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t330;
    *(uint8_t*)0x7fff001fef3e = t331;
    *(uint8_t*)0x7fff001fef3d = t332;
    *(uint8_t*)0x7fff001fef3c = t333;
    *(uint8_t*)0x7fff001fef3b = t334;
    *(uint8_t*)0x7fff001fef3a = t335;
    *(uint8_t*)0x7fff001fef39 = t336;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t337;
    *(uint8_t*)0x7fff001fef46 = t338;
    *(uint8_t*)0x7fff001fef45 = t339;
    *(uint8_t*)0x7fff001fef44 = t340;
    *(uint8_t*)0x7fff001fef43 = t341;
    *(uint8_t*)0x7fff001fef42 = t342;
    *(uint8_t*)0x7fff001fef41 = t343;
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
    *(uint8_t*)0x7fff001fef67 = t344;
    *(uint8_t*)0x7fff001fef66 = t345;
    *(uint8_t*)0x7fff001fef65 = t346;
    *(uint8_t*)0x7fff001fef64 = t347;
    *(uint8_t*)0x7fff001fef63 = t348;
    *(uint8_t*)0x7fff001fef62 = t349;
    *(uint8_t*)0x7fff001fef61 = t350;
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
    *(uint8_t*)0x7fff001fef97 = t351;
    *(uint8_t*)0x7fff001fef96 = t352;
    *(uint8_t*)0x7fff001fef95 = t353;
    *(uint8_t*)0x7fff001fef94 = t354;
    *(uint8_t*)0x7fff001fef93 = t355;
    *(uint8_t*)0x7fff001fef92 = t356;
    *(uint8_t*)0x7fff001fef91 = t357;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t358;
    *(uint8_t*)0x7fff001fef9e = t359;
    *(uint8_t*)0x7fff001fef9d = t360;
    *(uint8_t*)0x7fff001fef9c = t361;
    *(uint8_t*)0x7fff001fef9b = t362;
    *(uint8_t*)0x7fff001fef9a = t363;
    *(uint8_t*)0x7fff001fef99 = t364;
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
    *(uint8_t*)0x7fff001fefb7 = t365;
    *(uint8_t*)0x7fff001fefb6 = t366;
    *(uint8_t*)0x7fff001fefb5 = t367;
    *(uint8_t*)0x7fff001fefb4 = t368;
    *(uint8_t*)0x7fff001fefb3 = t369;
    *(uint8_t*)0x7fff001fefb2 = t370;
    *(uint8_t*)0x7fff001fefb1 = t371;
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

    // 0x14044887e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140112901: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140112912: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d03b1a: push rbp
    *(uint8_t*)0x7fff001fee37 = t344;
    *(uint8_t*)0x7fff001fee36 = t345;
    *(uint8_t*)0x7fff001fee35 = t346;
    *(uint8_t*)0x7fff001fee34 = t347;
    *(uint8_t*)0x7fff001fee33 = t348;
    *(uint8_t*)0x7fff001fee32 = t349;
    *(uint8_t*)0x7fff001fee31 = t350;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d03b35: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x140d03c4e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d03c66: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3115;

    // 0x140d03c76: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xe3b948e95bd8f740;

    // 0x140d03c8c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3931f9eb453cf3a8;

    // 0x140d03c9d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x3931f9eb453cf3a7;

    // 0x140d03ca9: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3158;

    // 0x140d03cd0: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3261;

    // 0x140d03d39: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3396;

    // 0x140d03d47: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x140d03d73: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3462;

    // 0x140d03dbe: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3541;

    // 0x140d03e41: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3613;

    // 0x140d03e85: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3773;

    // 0x140d03e96: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3793;

    // 0x140d03ea2: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t372;
    *(uint8_t*)0x7fff001feda6 = t373;
    *(uint8_t*)0x7fff001feda5 = t374;
    *(uint8_t*)0x7fff001feda4 = t375;
    *(uint8_t*)0x7fff001feda3 = t376;
    *(uint8_t*)0x7fff001feda2 = t377;
    *(uint8_t*)0x7fff001feda1 = t378;
    *(uint64_t*)0x7fff001feda0 = v3812;

    // 0x140d03ebb: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = t379;
    *(uint8_t*)0x7fff001fed46 = t380;
    *(uint8_t*)0x7fff001fed45 = t381;
    *(uint8_t*)0x7fff001fed44 = t382;
    *(uint8_t*)0x7fff001fed43 = t383;
    *(uint8_t*)0x7fff001fed42 = t384;
    *(uint8_t*)0x7fff001fed41 = t385;
    *(uint64_t*)0x7fff001fed40 = v3829;

    // 0x140d03eca: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t386;
    *(uint8_t*)0x7fff001fedf6 = t387;
    *(uint8_t*)0x7fff001fedf5 = t388;
    *(uint8_t*)0x7fff001fedf4 = t389;
    *(uint8_t*)0x7fff001fedf3 = t390;
    *(uint8_t*)0x7fff001fedf2 = t391;
    *(uint8_t*)0x7fff001fedf1 = t392;
    *(uint64_t*)0x7fff001fedf0 = v3846;

    // 0x140d03ed1: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3865;

    // 0x140d03f2a: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x9535d7e67d999f8b;

    // 0x140d03f55: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4024;

    // 0x140d03f69: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x77;
    *(uint8_t*)0x7fff001fed3e = 0xc9;
    *(uint8_t*)0x7fff001fed3d = 0x68;
    *(uint8_t*)0x7fff001fed3c = 0x48;
    *(uint8_t*)0x7fff001fed3b = 0x90;
    *(uint8_t*)0x7fff001fed3a = 0xb8;
    *(uint8_t*)0x7fff001fed39 = 0x56;
    *(uint64_t*)0x7fff001fed38 = v4053;

    // 0x140d03f89: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4096;

    // 0x140d03fa4: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3931;

    // 0x140d0405f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4341;

    // 0x140d0406a: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t393;
    *(uint8_t*)0x7fff001fed66 = t394;
    *(uint8_t*)0x7fff001fed65 = t395;
    *(uint8_t*)0x7fff001fed64 = t396;
    *(uint8_t*)0x7fff001fed63 = t397;
    *(uint8_t*)0x7fff001fed62 = t398;
    *(uint8_t*)0x7fff001fed61 = t399;
    *(uint64_t*)0x7fff001fed60 = v4363;

    // 0x140d040b3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t400;
    *(uint8_t*)0x7fff001fed6e = t401;
    *(uint8_t*)0x7fff001fed6d = t402;
    *(uint8_t*)0x7fff001fed6c = t403;
    *(uint8_t*)0x7fff001fed6b = t404;
    *(uint8_t*)0x7fff001fed6a = t405;
    *(uint8_t*)0x7fff001fed69 = t406;
    *(uint64_t*)0x7fff001fed68 = v4450;

    // 0x140d040c2: movzx ecx, bl
    *(bytes<0>*)<sym> = t407;
    *(bytes<0>*)<sym> = t408;

    // 0x140d040c5: and eax, ecx
    *(bytes<0>*)<sym> = t409;

    // 0x140d040ca: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t410;
    *(uint8_t*)0x7fff001fed7e = t411;
    *(uint8_t*)0x7fff001fed7d = t412;
    *(uint8_t*)0x7fff001fed7c = t413;
    *(uint8_t*)0x7fff001fed7b = t414;
    *(uint8_t*)0x7fff001fed7a = t415;
    *(uint8_t*)0x7fff001fed79 = t416;
    *(uint64_t*)0x7fff001fed78 = v4477;

    // 0x140d0415c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4643;

    // 0x140d0416b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t417;
    *(uint8_t*)0x7fff001fed56 = t418;
    *(uint8_t*)0x7fff001fed55 = t419;
    *(uint8_t*)0x7fff001fed54 = t420;
    *(uint8_t*)0x7fff001fed53 = t421;
    *(uint8_t*)0x7fff001fed52 = t422;
    *(uint8_t*)0x7fff001fed51 = t423;
    *(uint64_t*)0x7fff001fed50 = v4660;

    // 0x140d0417b: mov r9d, eax
    *(bytes<0>*)<sym> = t424;

    // 0x140d0417e: and r9d, edi
    *(bytes<0>*)<sym> = t425;

    // 0x140d04185: lea esi, [r10 + rax]
    *(bytes<0>*)<sym> = t424;

    // 0x140d04189: and esi, edi
    *(bytes<0>*)<sym> = t426;

    // 0x140d04199: mov edx, ecx
    *(bytes<0>*)<sym> = t427;

    // 0x140d0419b: and edx, edi
    *(bytes<0>*)<sym> = t428;

    // 0x140d0419f: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d041a8: add ecx, r8d
    *(bytes<0>*)<sym> = t427;

    // 0x140d041ab: and edi, ecx
    *(bytes<0>*)<sym> = t429;

    // 0x140d041bf: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d041c4: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d041e1: movzx eax, bl
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x140d042c1: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5114;

    // 0x140d042c9: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t432;
    *(uint8_t*)0x7fff001fed96 = t433;
    *(uint8_t*)0x7fff001fed95 = t434;
    *(uint8_t*)0x7fff001fed94 = t435;
    *(uint8_t*)0x7fff001fed93 = t436;
    *(uint8_t*)0x7fff001fed92 = t437;
    *(uint8_t*)0x7fff001fed91 = t438;
    *(uint64_t*)0x7fff001fed90 = v5127;

    // 0x140d042d4: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t439;
    *(uint8_t*)0x7fff001fedc6 = t440;
    *(uint8_t*)0x7fff001fedc5 = t441;
    *(uint8_t*)0x7fff001fedc4 = t442;
    *(uint8_t*)0x7fff001fedc3 = t443;
    *(uint8_t*)0x7fff001fedc2 = t444;
    *(uint8_t*)0x7fff001fedc1 = t445;
    *(uint64_t*)0x7fff001fedc0 = v5140;

    // 0x140d042df: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t446;
    *(uint8_t*)0x7fff001fed76 = t447;
    *(uint8_t*)0x7fff001fed75 = t448;
    *(uint8_t*)0x7fff001fed74 = t449;
    *(uint8_t*)0x7fff001fed73 = t450;
    *(uint8_t*)0x7fff001fed72 = t451;
    *(uint8_t*)0x7fff001fed71 = t452;
    *(uint64_t*)0x7fff001fed70 = v5153;

    // 0x140d042ed: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t453;
    *(uint8_t*)0x7fff001fed4e = t454;
    *(uint8_t*)0x7fff001fed4d = t455;
    *(uint8_t*)0x7fff001fed4c = t456;
    *(uint8_t*)0x7fff001fed4b = t457;
    *(uint8_t*)0x7fff001fed4a = t458;
    *(uint8_t*)0x7fff001fed49 = t459;
    *(uint64_t*)0x7fff001fed48 = v5166;

    // 0x140d042fb: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t460;
    *(uint8_t*)0x7fff001fedce = t461;
    *(uint8_t*)0x7fff001fedcd = t462;
    *(uint8_t*)0x7fff001fedcc = t463;
    *(uint8_t*)0x7fff001fedcb = t464;
    *(uint8_t*)0x7fff001fedca = t465;
    *(uint8_t*)0x7fff001fedc9 = t466;
    *(uint64_t*)0x7fff001fedc8 = v5179;

    // 0x140d04311: mov qword ptr [rcx + r10], r9
    *(uint64_t*)0x7fff001fed28 = v5194;

    // 0x140d0432c: cmp r8, rax
    *(bytes<0>*)<sym> = t467;

    // 0x140d0436e: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t468;
    *(uint8_t*)0x7fff001fedfe = t469;
    *(uint8_t*)0x7fff001fedfd = t470;
    *(uint8_t*)0x7fff001fedfc = t471;
    *(uint8_t*)0x7fff001fedfb = t472;
    *(uint8_t*)0x7fff001fedfa = t473;
    *(uint8_t*)0x7fff001fedf9 = t474;
    *(uint64_t*)0x7fff001fedf8 = v5308;

    // 0x140d0446f: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5257;

    // 0x140d044bf: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x18;
    *(uint8_t*)0x7fff001fed29 = 0x12;
    *(uint64_t*)0x7fff001fed28 = v5696;

    // 0x140d044d0: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5727;

    // 0x140d04501: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v5709;

    // 0x140d04520: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t475;
    *(uint8_t*)0x7fff001fedee = t476;
    *(uint8_t*)0x7fff001feded = t477;
    *(uint8_t*)0x7fff001fedec = t478;
    *(uint8_t*)0x7fff001fedeb = t479;
    *(uint8_t*)0x7fff001fedea = t480;
    *(uint8_t*)0x7fff001fede9 = t481;
    *(uint64_t*)0x7fff001fede8 = v5853;

    // 0x140d04583: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5979;

    // 0x140d045c2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t482;
    *(uint8_t*)0x7fff001fede6 = t483;
    *(uint8_t*)0x7fff001fede5 = t484;
    *(uint8_t*)0x7fff001fede4 = t485;
    *(uint8_t*)0x7fff001fede3 = t486;
    *(uint8_t*)0x7fff001fede2 = t487;
    *(uint8_t*)0x7fff001fede1 = t488;
    *(uint64_t*)0x7fff001fede0 = v6042;

    // 0x140d045ca: mov qword ptr [r10], rsi
    *(uint8_t*)0x7fff001fee47 = t482;
    *(uint8_t*)0x7fff001fee46 = t483;
    *(uint8_t*)0x7fff001fee45 = t484;
    *(uint8_t*)0x7fff001fee44 = t485;
    *(uint8_t*)0x7fff001fee43 = t486;
    *(uint8_t*)0x7fff001fee42 = t487;
    *(uint8_t*)0x7fff001fee41 = t488;
    *(uint64_t*)0x7fff001fee40 = v6042;

    // 0x140d045cd: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
    *(uint64_t*)0x7fff001fee48 = v6003;

    // 0x140d04607: movzx esi, r11b
    *(bytes<0>*)<sym> = t496;
    *(bytes<0>*)<sym> = t497;

    // 0x140d0460b: and esi, edx
    *(bytes<0>*)<sym> = t498;

    // 0x140d04617: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t499;
    *(uint8_t*)0x7fff001fee76 = t500;
    *(uint8_t*)0x7fff001fee75 = t501;
    *(uint8_t*)0x7fff001fee74 = t502;
    *(uint8_t*)0x7fff001fee73 = t503;
    *(uint8_t*)0x7fff001fee72 = t504;
    *(uint8_t*)0x7fff001fee71 = t505;
    *(uint64_t*)0x7fff001fee70 = v6160;

    // 0x140d04640: mov qword ptr [r10 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t506;
    *(uint8_t*)0x7fff001fef2e = t507;
    *(uint8_t*)0x7fff001fef2d = t508;
    *(uint8_t*)0x7fff001fef2c = t509;
    *(uint8_t*)0x7fff001fef2b = t510;
    *(uint8_t*)0x7fff001fef2a = t511;
    *(uint8_t*)0x7fff001fef29 = t512;
    *(uint64_t*)0x7fff001fef28 = v6210;

    // 0x140d04710: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6396;

    // 0x140d04725: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t513;
    *(uint8_t*)0x7fff001fedce = t514;
    *(uint8_t*)0x7fff001fedcd = t515;
    *(uint8_t*)0x7fff001fedcc = t516;
    *(uint8_t*)0x7fff001fedcb = t517;
    *(uint8_t*)0x7fff001fedca = t518;
    *(uint8_t*)0x7fff001fedc9 = t519;
    *(uint64_t*)0x7fff001fedc8 = v6432;

    // 0x140d04741: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6473;

    // 0x140d04759: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6514;

    // 0x140d0476e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t520;
    *(uint8_t*)0x7fff001fee16 = t521;
    *(uint8_t*)0x7fff001fee15 = t522;
    *(uint8_t*)0x7fff001fee14 = t523;
    *(uint8_t*)0x7fff001fee13 = t524;
    *(uint8_t*)0x7fff001fee12 = t525;
    *(uint8_t*)0x7fff001fee11 = t526;
    *(uint64_t*)0x7fff001fee10 = v6543;

    // 0x140d047b3: mov qword ptr [r11 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6646;

    // 0x140d04837: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t527;
    *(uint8_t*)0x7fff001fef3e = t528;
    *(uint8_t*)0x7fff001fef3d = t529;
    *(uint8_t*)0x7fff001fef3c = t530;
    *(uint8_t*)0x7fff001fef3b = t531;
    *(uint8_t*)0x7fff001fef3a = t532;
    *(uint8_t*)0x7fff001fef39 = t533;
    *(uint64_t*)0x7fff001fef38 = v6792;

    // 0x140d048a5: mov qword ptr [r11 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t534;
    *(uint8_t*)0x7fff001fef66 = t535;
    *(uint8_t*)0x7fff001fef65 = t536;
    *(uint8_t*)0x7fff001fef64 = t537;
    *(uint8_t*)0x7fff001fef63 = t538;
    *(uint8_t*)0x7fff001fef62 = t539;
    *(uint8_t*)0x7fff001fef61 = t540;
    *(uint64_t*)0x7fff001fef60 = v6919;

    // 0x140d048cb: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t541;
    *(uint8_t*)0x7fff001fefb6 = t542;
    *(uint8_t*)0x7fff001fefb5 = t543;
    *(uint8_t*)0x7fff001fefb4 = t544;
    *(uint8_t*)0x7fff001fefb3 = t545;
    *(uint8_t*)0x7fff001fefb2 = t546;
    *(uint8_t*)0x7fff001fefb1 = t547;
    *(uint64_t*)0x7fff001fefb0 = v6986;

    // 0x140d04941: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7123;

    // 0x1418603c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t548;
    *(uint8_t*)0x7fff001fee36 = t549;
    *(uint8_t*)0x7fff001fee35 = t550;
    *(uint8_t*)0x7fff001fee34 = t551;
    *(uint8_t*)0x7fff001fee33 = t552;
    *(uint8_t*)0x7fff001fee32 = t553;
    *(uint8_t*)0x7fff001fee31 = t554;
    *(uint64_t*)0x7fff001fee30 = v7294;

    // 0x1418603d9: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7321;

    // 0x141860406: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf96bb553ed8299a8;

    // 0x1418604a9: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t555;
    *(uint8_t*)0x7fff001fedf6 = t556;
    *(uint8_t*)0x7fff001fedf5 = t557;
    *(uint8_t*)0x7fff001fedf4 = t558;
    *(uint8_t*)0x7fff001fedf3 = t559;
    *(uint8_t*)0x7fff001fedf2 = t560;
    *(uint8_t*)0x7fff001fedf1 = t561;
    *(uint64_t*)0x7fff001fedf0 = v7334;

    // 0x1418604d3: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v7596;

    // 0x14186052e: cmp rbx, rdx
    *(bytes<0>*)<sym> = t562;

    // 0x14186053e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7728;

    // 0x141860545: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7746;

    // 0x14186056d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7780;

    // 0x141860578: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t563;
    *(uint8_t*)0x7fff001fedd6 = t564;
    *(uint8_t*)0x7fff001fedd5 = t565;
    *(uint8_t*)0x7fff001fedd4 = t566;
    *(uint8_t*)0x7fff001fedd3 = t567;
    *(uint8_t*)0x7fff001fedd2 = t568;
    *(uint8_t*)0x7fff001fedd1 = t569;
    *(uint64_t*)0x7fff001fedd0 = v7795;

    // 0x141860581: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t570;
    *(uint8_t*)0x7fff001fee1e = t571;
    *(uint8_t*)0x7fff001fee1d = t572;
    *(uint8_t*)0x7fff001fee1c = t573;
    *(uint8_t*)0x7fff001fee1b = t574;
    *(uint8_t*)0x7fff001fee1a = t575;
    *(uint8_t*)0x7fff001fee19 = t576;
    *(uint64_t*)0x7fff001fee18 = v7808;

    // 0x14186058a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t577;
    *(uint8_t*)0x7fff001fee16 = t578;
    *(uint8_t*)0x7fff001fee15 = t579;
    *(uint8_t*)0x7fff001fee14 = t580;
    *(uint8_t*)0x7fff001fee13 = t581;
    *(uint8_t*)0x7fff001fee12 = t582;
    *(uint8_t*)0x7fff001fee11 = t583;
    *(uint64_t*)0x7fff001fee10 = v7821;

    // 0x141860593: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t584;
    *(uint8_t*)0x7fff001fee0e = t585;
    *(uint8_t*)0x7fff001fee0d = t586;
    *(uint8_t*)0x7fff001fee0c = t587;
    *(uint8_t*)0x7fff001fee0b = t588;
    *(uint8_t*)0x7fff001fee0a = t589;
    *(uint8_t*)0x7fff001fee09 = t590;
    *(uint64_t*)0x7fff001fee08 = v7834;

    // 0x14186059f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t591;
    *(uint8_t*)0x7fff001fedb6 = t592;
    *(uint8_t*)0x7fff001fedb5 = t593;
    *(uint8_t*)0x7fff001fedb4 = t594;
    *(uint8_t*)0x7fff001fedb3 = t595;
    *(uint8_t*)0x7fff001fedb2 = t596;
    *(uint8_t*)0x7fff001fedb1 = t597;
    *(uint64_t*)0x7fff001fedb0 = v7847;

    // 0x1418605bb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t598;
    *(uint8_t*)0x7fff001feda6 = t599;
    *(uint8_t*)0x7fff001feda5 = t600;
    *(uint8_t*)0x7fff001feda4 = t601;
    *(uint8_t*)0x7fff001feda3 = t602;
    *(uint8_t*)0x7fff001feda2 = t603;
    *(uint8_t*)0x7fff001feda1 = t604;
    *(uint64_t*)0x7fff001feda0 = v7864;

    // 0x1418605d0: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7879;

    // 0x141860630: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v7860;

    // 0x141860665: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xd9;
    *(uint8_t*)0x7fff001fee26 = 0xfe;
    *(uint8_t*)0x7fff001fee25 = 0xe4;
    *(uint8_t*)0x7fff001fee24 = 0x33;
    *(uint8_t*)0x7fff001fee23 = 0x23;
    *(uint8_t*)0x7fff001fee22 = 0x76;
    *(uint8_t*)0x7fff001fee21 = 0x84;
    *(uint64_t*)0x7fff001fee20 = v8050;

    // 0x141860676: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x9b;
    *(uint8_t*)0x7fff001fede6 = 0x3b;
    *(uint8_t*)0x7fff001fede5 = 0x61;
    *(uint8_t*)0x7fff001fede4 = 0xa;
    *(uint8_t*)0x7fff001fede3 = 0x5a;
    *(uint8_t*)0x7fff001fede2 = 0xbe;
    *(uint8_t*)0x7fff001fede1 = 0x9d;
    *(uint64_t*)0x7fff001fede0 = v7336;

    // 0x14186068a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x14;
    *(uint8_t*)0x7fff001fedc1 = 0xff;
    *(uint64_t*)0x7fff001fedc0 = v8099;

    // 0x1418607b0: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v7284;

    // 0x1418607b4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7e8e2d2705d0ec6c;

    // 0x1418607c5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8468;

    // 0x14186084d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t605;
    *(uint8_t*)0x7fff001fedee = t606;
    *(uint8_t*)0x7fff001feded = t607;
    *(uint8_t*)0x7fff001fedec = t608;
    *(uint8_t*)0x7fff001fedeb = t609;
    *(uint8_t*)0x7fff001fedea = t610;
    *(uint8_t*)0x7fff001fede9 = t611;
    *(uint64_t*)0x7fff001fede8 = v8628;

    // 0x14186086b: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8683;

    // 0x141860876: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8705;

    // 0x141860888: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t612;
    *(uint8_t*)0x7fff001fee16 = t613;
    *(uint8_t*)0x7fff001fee15 = t614;
    *(uint8_t*)0x7fff001fee14 = t615;
    *(uint8_t*)0x7fff001fee13 = t616;
    *(uint8_t*)0x7fff001fee12 = t617;
    *(uint8_t*)0x7fff001fee11 = t618;
    *(uint64_t*)0x7fff001fee10 = v8738;

    // 0x14186089e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8773;

    // 0x1418608a9: or eax, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x1418608ac: lea r8d, [r14 + r15]
    *(bytes<0>*)<sym> = t619;

    // 0x1418608c0: and ebx, edi
    *(bytes<0>*)<sym> = t620;

    // 0x1418608d9: lea r11d, [rcx + rdx]
    *(bytes<0>*)<sym> = t621;

    // 0x1418608dd: or ecx, edx
    *(bytes<0>*)<sym> = t621;

    // 0x1418608e1: cmp eax, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x1418608e9: cmp r8d, ebx
    *(bytes<0>*)<sym> = t622;

    // 0x141860901: mov qword ptr [rbx + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8919;

    // 0x141860905: add r11d, esi
    *(bytes<0>*)<sym> = t623;

    // 0x14186090b: and ebx, edi
    *(bytes<0>*)<sym> = t624;

    // 0x14186090d: sub r11d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x141860910: sub r11d, eax
    *(bytes<0>*)<sym> = t626;

    // 0x141860913: and edi, r11d
    *(bytes<0>*)<sym> = t627;

    // 0x14186092b: cmp r9d, ebx
    *(bytes<0>*)<sym> = t628;

    // 0x141860932: add edx, esi
    *(bytes<0>*)<sym> = t629;

    // 0x141860934: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t630;

    // 0x141860943: cmp edi, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x14186094d: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v9066;

    // 0x141860955: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9079;

    // 0x14186095e: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t639;
    *(uint8_t*)0x7fff001fee76 = t640;
    *(uint8_t*)0x7fff001fee75 = t641;
    *(uint8_t*)0x7fff001fee74 = t642;
    *(uint8_t*)0x7fff001fee73 = t643;
    *(uint8_t*)0x7fff001fee72 = t644;
    *(uint8_t*)0x7fff001fee71 = t645;
    *(uint64_t*)0x7fff001fee70 = v9092;

    // 0x141860967: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v9105;

    // 0x14186096f: add ecx, eax
    *(bytes<0>*)<sym> = t646;

    // 0x141860971: neg ecx
    *(bytes<0>*)<sym> = t647;

    // 0x141860973: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t648;

    // 0x141860999: movzx ecx, r14b
    *(bytes<0>*)<sym> = t649;
    *(bytes<0>*)<sym> = t650;

    // 0x1418609b6: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t651;
    *(uint8_t*)0x7fff001fef2e = t652;
    *(uint8_t*)0x7fff001fef2d = t653;
    *(uint8_t*)0x7fff001fef2c = t654;
    *(uint8_t*)0x7fff001fef2b = t655;
    *(uint8_t*)0x7fff001fef2a = t656;
    *(uint8_t*)0x7fff001fef29 = t657;
    *(uint64_t*)0x7fff001fef28 = v9236;

    // 0x1418609c5: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9255;

    // 0x1418609e2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9284;

    // 0x141860a05: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9314;

    // 0x141860a3d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t658;
    *(uint8_t*)0x7fff001fefe6 = t659;
    *(uint8_t*)0x7fff001fefe5 = t660;
    *(uint8_t*)0x7fff001fefe4 = t661;
    *(uint8_t*)0x7fff001fefe3 = t662;
    *(uint8_t*)0x7fff001fefe2 = t663;
    *(uint8_t*)0x7fff001fefe1 = t664;
    *(uint64_t*)0x7fff001fefe0 = v9369;

    // 0x1404706eb: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1404706f0;

    // 0x1404706f8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1404706fc;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v9458;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t665;
    *(uint8_t*)0x7fff001fefee = t666;
    *(uint8_t*)0x7fff001fefed = t667;
    *(uint8_t*)0x7fff001fefec = t668;
    *(uint8_t*)0x7fff001fefeb = t669;
    *(uint8_t*)0x7fff001fefea = t670;
    *(uint8_t*)0x7fff001fefe9 = t671;
    *(uint64_t*)0x7fff001fefe8 = v9466;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t672;
    *(uint8_t*)0x7fff001fefe6 = t673;
    *(uint8_t*)0x7fff001fefe5 = t674;
    *(uint8_t*)0x7fff001fefe4 = t675;
    *(uint8_t*)0x7fff001fefe3 = t676;
    *(uint8_t*)0x7fff001fefe2 = t677;
    *(uint8_t*)0x7fff001fefe1 = t678;
    *(uint64_t*)0x7fff001fefe0 = v9498;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t679;
    *(uint8_t*)0x7fff001fefde = t680;
    *(uint8_t*)0x7fff001fefdd = t681;
    *(uint8_t*)0x7fff001fefdc = t682;
    *(uint8_t*)0x7fff001fefdb = t683;
    *(uint8_t*)0x7fff001fefda = t684;
    *(uint8_t*)0x7fff001fefd9 = t685;
    *(uint64_t*)0x7fff001fefd8 = v9496;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;
```
