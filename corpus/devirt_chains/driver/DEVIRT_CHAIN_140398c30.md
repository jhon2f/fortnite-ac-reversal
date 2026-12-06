# Devirtualized pseudocode — chain driver_140398c30

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140398c30` |
| seed | `0x2d1cd427e9c5e688` |
| insns_emulated | `3879` |
| expected_insns | `1408` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13517589bf251dd6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1350 |
| raw mem_writes | 6217 |
| stmts after lifting | 2903 |
| constant-only writes before fold | 1447 |
| constant-only writes after fold  | 1447 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 893 |
| CSE duplicate RHS avoided | 108 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.61 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xef6b2caa2ff2ab9a
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x13517589bf251dd8
```

## CSE common sub-expressions

```
    t1 = (v3694 - v3391)
    t2 = zext<?>(v3828)
    t3 = zext<?>(v3831)
    t4 = zext<?>(v3846)
    t5 = zext<?>(v3849)
    t6 = (v3857 >> 0x1c)
    t7 = zext<?>(v3877)
    t8 = zext<?>(v3880)
    t9 = concat(0x0, ((v3904 == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3923)
   t11 = (v3926 << 0x1c)
   t12 = (v3850 | v3928)
   t13 = (v3391 >> 0x38)
   t14 = concat(0xb2b820b073462b, ((v3954 == 1) ? 0x1 : 0x0))
   t15 = (v3935 & v3958)
   t16 = (v3979 + v3960)
   t17 = concat(0x0, (((v3904 == 1) ? 0x1 : 0x0) & ((v3954 == 1) ? 0x1 : 0x0)))
   t18 = concat(0x0, ((((v3904 == 1) ? 0x1 : 0x0) & ((v3954 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3942)))
   t19 = zext<?>(v4011)
   t20 = (v4012 << 0x38)
   t21 = (v3987 + v4014)
   t22 = (v4021 - v3822)
   t23 = (v4045 - v4071)
   t24 = (v4061 + v4071)
   t25 = (v4151 - v4105)
   t26 = (v4153 - v4147)
   t27 = (v4169 + v4161)
   t28 = (v4189 + v4197)
   t29 = zext<?>(v4500)
   t30 = zext<?>(v4505)
   t31 = zext<?>(v4521)
   t32 = zext<?>(v4524)
   t33 = (v4525 << 0x1c)
   t34 = (v4506 | v4535)
   t35 = zext<?>(v4549)
   t36 = zext<?>(v4642)
   t37 = concat(extract<63:8>(v4643), (extract<7:0>(v3942) + zext<?>(v4561)))
   t38 = zext<?>(v4654)
   t39 = (v4655 << 0x38)
   t40 = (v4542 & v4664)
   t41 = (v4666 | v4657)
   t42 = (v4682 - v4673)
   t43 = zext<?>(v4696)
   t44 = zext<?>(v4699)
   t45 = concat(0x0, ((v4716 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4724)
   t47 = (v4733 << 0x1c)
   t48 = (v4700 | v4735)
   t49 = concat(extract<63:8>(v4735), ((v4754 == 1) ? 0x1 : 0x0))
   t50 = concat(0x0, (((v4716 == 1) ? 0x1 : 0x0) & ((v4754 == 1) ? 0x1 : 0x0)))
   t51 = concat(0x0, ((((v4716 == 1) ? 0x1 : 0x0) & ((v4754 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3942)))
   t52 = zext<?>(v4774)
   t53 = (v4775 << 0x38)
   t54 = (v4742 & v4664)
   t55 = (v4784 - v4680)
   t56 = (v4791 + v4777)
   t57 = (v6319 ^ v6315)
   t58 = (v6321 * v6315)
   t59 = (v6332 >> 0x3c)
   t60 = (v6341 >> 0x20)
   t61 = (v6343 >> (zext<64>(extract<7:0>(v6334)) & 0x3f))
   t62 = (v6350 ^ v6328)
   t63 = (v6366 ^ v6364)
   t64 = (v6368 * v6364)
   t65 = (v6379 >> 0x3c)
   t66 = (v6388 >> 0x20)
   t67 = (v6390 >> (zext<64>(extract<7:0>(v6381)) & 0x3f))
   t68 = (v6357 * v6315)
   t69 = (v6397 ^ v6375)
   t70 = (v6408 * v6364)
   t71 = (v6415 ^ v6404)
   t72 = (v6428 ^ v6426)
   t73 = (v6430 * v6426)
   t74 = (v6441 >> 0x3c)
   t75 = (v6450 >> 0x20)
   t76 = (v6452 >> (zext<64>(extract<7:0>(v6443)) & 0x3f))
   t77 = (v6466 ^ v6419)
   t78 = (v6459 ^ v6437)
   t79 = (v6475 * v6426)
   t80 = (v6482 ^ v6404)
   t81 = (v6493 ^ v6486)
   t82 = (v6495 | v6468)
   t83 = concat(0xabe4d6c42f4248, ((v6553 == 1) ? 0x1 : 0x0))
   t84 = (v6559 ^ v6557)
   t85 = (v6563 * v6557)
   t86 = (v6574 >> 0x3c)
   t87 = (v6583 >> 0x20)
   t88 = (v6585 >> (zext<64>(extract<7:0>(v6576)) & 0x3f))
   t89 = (v6592 ^ v6570)
   t90 = (v6599 * v6557)
   t91 = concat(0x0, (0x1 & ((v6553 == 1) ? 0x1 : 0x0)))
   t92 = (v6606 ^ v6404)
   t93 = concat(0x0, ((v6639 == 1) ? 0x1 : 0x0))
   t94 = (v6647 ^ v6645)
   t95 = (v6649 * v6645)
   t96 = (v6660 >> 0x3c)
   t97 = (v6669 >> 0x20)
   t98 = (v6671 >> (zext<64>(extract<7:0>(v6662)) & 0x3f))
   t99 = zext<?>(v6686)
  t100 = zext<?>(v6689)
  t101 = (v6678 ^ v6656)
  t102 = (v6710 * v6645)
  t103 = (v6717 ^ v6404)
  t104 = (v6721 - v6749)
  t105 = (v6807 + v6757)
  t106 = (v6809 * v6697)
  t107 = (v6749 + v6964)
  t108 = (v6985 - v6977)
  t109 = (v7173 - v6977)
  t110 = (v7180 - v7008)
  t111 = (v7196 + v7188)
  t112 = (v6977 + v7008)
  t113 = (v7527 - v7519)
  t114 = (v7549 - v7541)
  t115 = (v7559 + v6964)
  t116 = (v7567 + v7008)
  t117 = (v7599 + v7591)
  t118 = zext<?>(v7640)
  t119 = zext<?>(v7643)
  t120 = zext<?>(v7653)
  t121 = zext<?>(v7656)
  t122 = zext<?>(v7664)
  t123 = zext<?>(v7673)
  t124 = zext<?>(v7682)
  t125 = zext<?>(v7690)
  t126 = zext<?>(v7699)
  t127 = zext<?>(v7708)
  t128 = zext<?>(v7717)
  t129 = (v7725 >> 0x16)
  t130 = zext<?>(v7734)
  t131 = zext<?>(v7737)
  t132 = (v7745 >> 0x15)
  t133 = zext<?>(v7756)
  t134 = concat(0x0, (((~(v7773) & ~(v7777)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7789)
  t136 = zext<?>(v7800)
  t137 = zext<?>(v7809)
  t138 = (v7810 << 0x16)
  t139 = (v7718 | v7820)
  t140 = zext<?>(v7834)
  t141 = zext<?>(v7842)
  t142 = (v7850 >> 0x2c)
  t143 = (v7859 >> 0x2b)
  t144 = zext<?>(v7868)
  t145 = concat(0x0, (((~(v7885) & ~(v7889)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v7893)
  t147 = zext<?>(v7901)
  t148 = concat(0x0, ((v7922 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v7926)
  t150 = zext<?>(v7934)
  t151 = zext<?>(v7942)
  t152 = zext<?>(v7958)
  t153 = zext<?>(v7967)
  t154 = (v7976 & v7827)
  t155 = zext<?>(v7985)
  t156 = (v7986 << 0x2c)
  t157 = (v7978 | v7994)
  t158 = (v8050 - v8001)
  t159 = (v8032 * v8052)
  t160 = (v8001 + v8060)
  t161 = -(v8064)
  t162 = (v8064 + v8141)
  t163 = (v8145 - v8141)
  t164 = (v8141 + v8060)
  t165 = (v8052 - v8169)
  t166 = (v8239 ^ v3115)
  t167 = (v8254 - v7747)
  t168 = (v8270 - v7747)
  t169 = (v8272 - v8264)
  t170 = (v8292 + v7747)
  t171 = -(v8292)
  t172 = (v8322 - v8324)
  t173 = (v8324 + v8336)
  t174 = (v8342 - v8336)
  t175 = (v8377 | v8030)
  t176 = (v8358 * v8415)
  t177 = (v8422 + v8350)
  t178 = zext<?>(v8458)
  t179 = (v8481 - v8473)
  t180 = (v8491 * v8030)
  t181 = (v8247 - v8473)
  t182 = (v8473 + v8493)
  t183 = (v8497 - v8493)
  t184 = (v8483 - v8493)
  t185 = (v8505 + v8529)
  t186 = (v8521 - v8529)
  t187 = (v8579 - v8581)
  t188 = (v8591 | v8334)
  t189 = (v8583 * v8593)
  t190 = (v8611 + v8581)
  t191 = zext<?>(v8638)
  t192 = zext<?>(v8646)
  t193 = zext<?>(v8677)
  t194 = zext<?>(v8680)
  t195 = zext<?>(v8688)
  t196 = (v8737 >> 0x1c)
  t197 = zext<?>(v8757)
  t198 = zext<?>(v8760)
  t199 = zext<?>(v8770)
  t200 = zext<?>(v8778)
  t201 = concat(0x0, (((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0))
  t202 = (v8636 >> 0x38)
  t203 = zext<?>(v8839)
  t204 = concat(0x0, extract<7:0>(v8825))
  t205 = concat(extract<63:8>(v8840), 0x0)
  t206 = zext<?>(v8857)
  t207 = zext<?>(v8872)
  t208 = (v8866 << 0x1c)
  t209 = zext<?>(v8896)
  t210 = concat(extract<63:8>(v8761), 0x0)
  t211 = concat(extract<63:8>(v8897), (((~(v8955) & ~(v8959)) == 1) ? 0x1 : 0x0))
  t212 = zext<?>(v8963)
  t213 = zext<?>(v8972)
  t214 = concat(extract<63:8>(v8873), ((v8986 == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, ((((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0) & ((v8986 == 1) ? 0x1 : 0x0)))
  t216 = concat(extract<63:8>(v8897), ((((~(v8955) & ~(v8959)) == 1) ? 0x1 : 0x0) | ((((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0) & ((v8986 == 1) ? 0x1 : 0x0))))
  t217 = concat(0x0, -(((((~(v8955) & ~(v8959)) == 1) ? 0x1 : 0x0) | ((((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0) & ((v8986 == 1) ? 0x1 : 0x0)))))
  t218 = zext<?>(v9013)
  t219 = (v9014 << 0x38)
  t220 = (v8887 & v9023)
  t221 = (v9025 - v3050)
  t222 = (v9032 + v9016)
  t223 = concat(0x0, (((~(v9063) & ~(v9067)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v9077)
  t225 = (v9078 << 0x1c)
  t226 = zext<?>(v9104)
  t227 = zext<?>(v9112)
  t228 = zext<?>(v9121)
  t229 = concat(extract<63:8>(v8873), (((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v9158)
  t231 = concat(extract<63:8>(v9159), ((v9172 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v9063) & ~(v9067)) == 1) ? 0x1 : 0x0) & ((v9172 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, (((((~(v9063) & ~(v9067)) == 1) ? 0x1 : 0x0) & ((v9172 == 1) ? 0x1 : 0x0)) | (((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0)))
  t234 = concat(extract<63:8>(v8873), (((~(v9200) & ~(v9204)) == 1) ? 0x1 : 0x0))
  t235 = concat(extract<63:8>(v8873), ((((~(v9200) & ~(v9204)) == 1) ? 0x1 : 0x0) | ((((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0) & ((v8986 == 1) ? 0x1 : 0x0))))
  t236 = (v9095 & v9293)
  t237 = concat(0x0, ((((((~(v9063) & ~(v9067)) == 1) ? 0x1 : 0x0) & ((v9172 == 1) ? 0x1 : 0x0)) | (((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0)) - ((((~(v9200) & ~(v9204)) == 1) ? 0x1 : 0x0) | ((((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0) & ((v8986 == 1) ? 0x1 : 0x0)))))
  t238 = zext<?>(v9311)
  t239 = (v9312 << 0x38)
  t240 = (v9295 - v9321)
  t241 = (v9323 + v9314)
  t242 = (v9331 - v9048)
  t243 = (v9361 + v9353)
  t244 = -(v9353)
  t245 = (v9393 * v9395)
  t246 = (v9401 * v9395)
  t247 = (v9407 + v9403)
  t248 = (v9397 + v9427)
  t249 = (v9417 - v9427)
  t250 = (v9439 * v9447)
  t251 = (v9449 + v9431)
  t252 = zext<?>(v9461)
  t253 = zext<?>(v9464)
  t254 = zext<?>(v9472)
  t255 = zext<?>(v9480)
  t256 = zext<?>(v9483)
  t257 = zext<?>(v9491)
  t258 = zext<?>(v9494)
  t259 = zext<?>(v9497)
  t260 = zext<?>(v9506)
  t261 = zext<?>(v9516)
  t262 = zext<?>(v9524)
  t263 = concat(0x0, (((~(v9543) & ~(v9547)) == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v9570)
  t265 = zext<?>(v9590)
  t266 = zext<?>(v9598)
  t267 = (v9606 - v9608)
  t268 = (v9624 - v9608)
  t269 = (v9608 + v9620)
  t270 = (v9626 - v9620)
  t271 = (v9642 * v9447)
  t272 = (v9650 + v9634)
  t273 = (v9677 - v9675)
  t274 = (v9689 | v9691)
  t275 = (v9707 * v9679)
  t276 = (v9714 + v9675)
  t277 = (v9737 - v9739)
  t278 = (v9741 * v8593)
  t279 = (v9749 + v9739)
  t280 = (v9774 - v9772)
  t281 = (v9788 - v9772)
  t282 = (v9772 + v9784)
  t283 = (v9790 - v9784)
  t284 = (v9806 * v9654)
  t285 = (v9814 + v9798)
  t286 = (v9857 - v9599)
  t287 = (v9867 * v9859)
  t288 = (v9599 + v9869)
  t289 = -(v9873)
  t290 = (v9859 - v9869)
  t291 = (v9873 + v9910)
  t292 = (v9914 - v9910)
  t293 = (v10049 * v6690)
  t294 = (v10043 - v10057)
  t295 = (v10069 + v10061)
  t296 = (v10061 - v10079)
  t297 = (v10102 + v10100)
  t298 = (v10124 + v10116)
  t299 = (v10138 + v10057)
  t300 = (v10146 + v10079)
  t301 = (v10178 + v9208)
  t302 = (v10180 + v10170)
  t303 = (v10362 * v10360)
  t304 = (v10368 >> 0x20)
  t305 = (v10377 >> 0x3c)
  t306 = (v10370 >> (zext<64>(extract<7:0>(v10379)) & 0x3f))
  t307 = (v10386 ^ v10364)
  t308 = (v10395 * v10360)
  t309 = (v10402 ^ v10356)
  t310 = (v10358 << 0x30)
  t311 = (v10413 | v10252)
  t312 = (v10427 * v10406)
  t313 = -(v10429)
  t314 = (v10445 * v10406)
  t315 = (v10451 ^ v10356)
  t316 = (v10453 ^ v10447)
  t317 = (v10467 * v10406)
  t318 = (v10473 - v10469)
  t319 = extract<63:56>(v2048)
  t320 = extract<55:48>(v2048)
  t321 = extract<47:40>(v2048)
  t322 = extract<39:32>(v2048)
  t323 = extract<31:24>(v2048)
  t324 = extract<23:16>(v2048)
  t325 = extract<15:8>(v2048)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2054)
  t334 = extract<55:48>(v2054)
  t335 = extract<47:40>(v2054)
  t336 = extract<39:32>(v2054)
  t337 = extract<31:24>(v2054)
  t338 = extract<23:16>(v2054)
  t339 = extract<15:8>(v2054)
  t340 = extract<63:56>(v2058)
  t341 = extract<55:48>(v2058)
  t342 = extract<47:40>(v2058)
  t343 = extract<39:32>(v2058)
  t344 = extract<31:24>(v2058)
  t345 = extract<23:16>(v2058)
  t346 = extract<15:8>(v2058)
  t347 = extract<63:56>(v2056)
  t348 = extract<55:48>(v2056)
  t349 = extract<47:40>(v2056)
  t350 = extract<39:32>(v2056)
  t351 = extract<31:24>(v2056)
  t352 = extract<23:16>(v2056)
  t353 = extract<15:8>(v2056)
  t354 = extract<63:56>(v2051)
  t355 = extract<55:48>(v2051)
  t356 = extract<47:40>(v2051)
  t357 = extract<39:32>(v2051)
  t358 = extract<31:24>(v2051)
  t359 = extract<23:16>(v2051)
  t360 = extract<15:8>(v2051)
  t361 = extract<63:56>(v2053)
  t362 = extract<55:48>(v2053)
  t363 = extract<47:40>(v2053)
  t364 = extract<39:32>(v2053)
  t365 = extract<31:24>(v2053)
  t366 = extract<23:16>(v2053)
  t367 = extract<15:8>(v2053)
  t368 = extract<63:56>(v2055)
  t369 = extract<55:48>(v2055)
  t370 = extract<47:40>(v2055)
  t371 = extract<39:32>(v2055)
  t372 = extract<31:24>(v2055)
  t373 = extract<23:16>(v2055)
  t374 = extract<15:8>(v2055)
  t375 = extract<63:56>(v2057)
  t376 = extract<55:48>(v2057)
  t377 = extract<47:40>(v2057)
  t378 = extract<39:32>(v2057)
  t379 = extract<31:24>(v2057)
  t380 = extract<23:16>(v2057)
  t381 = extract<15:8>(v2057)
  t382 = extract<63:56>(v2403)
  t383 = extract<55:48>(v2403)
  t384 = extract<47:40>(v2403)
  t385 = extract<39:32>(v2403)
  t386 = extract<31:24>(v2403)
  t387 = extract<23:16>(v2403)
  t388 = extract<15:8>(v2403)
  t389 = extract<63:56>(v2059)
  t390 = extract<55:48>(v2059)
  t391 = extract<47:40>(v2059)
  t392 = extract<39:32>(v2059)
  t393 = extract<31:24>(v2059)
  t394 = extract<23:16>(v2059)
  t395 = extract<15:8>(v2059)
  t396 = extract<63:56>(v2049)
  t397 = extract<55:48>(v2049)
  t398 = extract<47:40>(v2049)
  t399 = extract<39:32>(v2049)
  t400 = extract<31:24>(v2049)
  t401 = extract<23:16>(v2049)
  t402 = extract<15:8>(v2049)
  t403 = extract<63:56>(v2983)
  t404 = extract<55:48>(v2983)
  t405 = extract<47:40>(v2983)
  t406 = extract<39:32>(v2983)
  t407 = extract<31:24>(v2983)
  t408 = extract<23:16>(v2983)
  t409 = extract<15:8>(v2983)
  t410 = extract<63:56>(v2996)
  t411 = extract<55:48>(v2996)
  t412 = extract<47:40>(v2996)
  t413 = extract<39:32>(v2996)
  t414 = extract<31:24>(v2996)
  t415 = extract<23:16>(v2996)
  t416 = extract<15:8>(v2996)
  t417 = extract<63:56>(v3022)
  t418 = extract<55:48>(v3022)
  t419 = extract<47:40>(v3022)
  t420 = extract<39:32>(v3022)
  t421 = extract<31:24>(v3022)
  t422 = extract<23:16>(v3022)
  t423 = extract<15:8>(v3022)
  t424 = extract<63:56>(v3050)
  t425 = extract<55:48>(v3050)
  t426 = extract<47:40>(v3050)
  t427 = extract<39:32>(v3050)
  t428 = extract<31:24>(v3050)
  t429 = extract<23:16>(v3050)
  t430 = extract<15:8>(v3050)
  t431 = extract<63:56>(v3076)
  t432 = extract<55:48>(v3076)
  t433 = extract<47:40>(v3076)
  t434 = extract<39:32>(v3076)
  t435 = extract<31:24>(v3076)
  t436 = extract<23:16>(v3076)
  t437 = extract<15:8>(v3076)
  t438 = extract<63:56>(v3089)
  t439 = extract<55:48>(v3089)
  t440 = extract<47:40>(v3089)
  t441 = extract<39:32>(v3089)
  t442 = extract<31:24>(v3089)
  t443 = extract<23:16>(v3089)
  t444 = extract<15:8>(v3089)
  t445 = extract<63:56>(v3102)
  t446 = extract<55:48>(v3102)
  t447 = extract<47:40>(v3102)
  t448 = extract<39:32>(v3102)
  t449 = extract<31:24>(v3102)
  t450 = extract<23:16>(v3102)
  t451 = extract<15:8>(v3102)
  t452 = extract<63:56>(v3115)
  t453 = extract<55:48>(v3115)
  t454 = extract<47:40>(v3115)
  t455 = extract<39:32>(v3115)
  t456 = extract<31:24>(v3115)
  t457 = extract<23:16>(v3115)
  t458 = extract<15:8>(v3115)
  t459 = extract<63:56>(v3128)
  t460 = extract<55:48>(v3128)
  t461 = extract<47:40>(v3128)
  t462 = extract<39:32>(v3128)
  t463 = extract<31:24>(v3128)
  t464 = extract<23:16>(v3128)
  t465 = extract<15:8>(v3128)
  t466 = extract<63:56>(v3035)
  t467 = extract<55:48>(v3035)
  t468 = extract<47:40>(v3035)
  t469 = extract<39:32>(v3035)
  t470 = extract<31:24>(v3035)
  t471 = extract<23:16>(v3035)
  t472 = extract<15:8>(v3035)
  t473 = extract<31:0>(v3391)
  t474 = (v3828 & 0xfffffff)
  t475 = extract<31:24>(v3831)
  t476 = extract<23:16>(v3831)
  t477 = extract<15:8>(v3831)
  t478 = extract<31:0>((0x10 + v3391))
  t479 = (v3846 & 0xfffffff)
  t480 = extract<63:56>(v3391)
  t481 = extract<55:48>(v3391)
  t482 = extract<47:40>(v3391)
  t483 = extract<39:32>(v3391)
  t484 = extract<31:24>(v3391)
  t485 = extract<23:16>(v3391)
  t486 = extract<15:8>(v3391)
  t487 = extract<31:0>(v3870)
  t488 = (v3877 & 0xfffffff)
  t489 = extract<31:24>(v3880)
  t490 = extract<23:16>(v3880)
  t491 = extract<15:8>(v3880)
  t492 = (v3849 - 0x10)
  t493 = extract<31:0>((v3910 + v3870))
  t494 = (v3923 & 0xfffffff)
  t495 = ((((v3904 == 1) ? 0x1 : 0x0) & ((v3954 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3942))
  t496 = zext<?>(v4010)
  t497 = extract<63:56>(v4201)
  t498 = extract<55:48>(v4201)
  t499 = extract<47:40>(v4201)
  t500 = extract<39:32>(v4201)
  t501 = extract<31:24>(v4201)
  t502 = extract<23:16>(v4201)
  t503 = extract<15:8>(v4201)
  t504 = extract<31:0>((0x18 + v4498))
  t505 = (v4500 & 0xfffffff)
  t506 = (v4505 - v3831)
  t507 = (v4521 + zext<?>(v4515))
  t508 = (v4524 & 0xfffffff)
  t509 = (v4549 - v3880)
  t510 = extract<31:0>(v3942)
  t511 = (extract<7:0>(v3942) + zext<?>(v4561))
  t512 = zext<?>(v4653)
  t513 = extract<31:0>((0x20 + v4498))
  t514 = (v4696 & 0xfffffff)
  t515 = (v4699 - 0x20)
  t516 = (extract<31:0>(v3870) + extract<31:0>(v4722))
  t517 = (v4724 & 0xfffffff)
  t518 = ((((v4716 == 1) ? 0x1 : 0x0) & ((v4754 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3942))
  t519 = zext<?>(v4773)
  t520 = extract<31:24>(v4876)
  t521 = extract<23:16>(v4876)
  t522 = extract<15:8>(v4876)
  t523 = extract<7:0>(v4876)
  t524 = extract<31:0>(v4876)
  t525 = (v6617 - v6624)
  t526 = (0x1 & ((v6553 == 1) ? 0x1 : 0x0))
  t527 = zext<?>(v6685)
  t528 = (extract<31:0>(v6643) & v6686)
  t529 = extract<63:56>(v6690)
  t530 = extract<55:48>(v6690)
  t531 = extract<47:40>(v6690)
  t532 = extract<39:32>(v6690)
  t533 = extract<31:24>(v6689)
  t534 = extract<23:16>(v6689)
  t535 = extract<15:8>(v6689)
  t536 = extract<63:56>(v7617)
  t537 = extract<55:48>(v7617)
  t538 = extract<47:40>(v7617)
  t539 = extract<39:32>(v7617)
  t540 = extract<31:24>(v7617)
  t541 = extract<23:16>(v7617)
  t542 = extract<15:8>(v7617)
  t543 = extract<31:0>(v7638)
  t544 = (v7640 & 0x3fffff)
  t545 = (v7653 & 0x1d7f85)
  t546 = (v7656 + v7656)
  t547 = (0x1d7f85 + extract<31:0>(v7638))
  t548 = (v7673 & 0x3fffff)
  t549 = -(v7664)
  t550 = (v7690 + extract<31:0>(v7638))
  t551 = (v7699 + 0x1d7f85)
  t552 = (v7708 & 0x3fffff)
  t553 = extract<31:0>(v7727)
  t554 = (v7734 & 0x3fffff)
  t555 = (extract<31:0>(v7749) & 0x2899a6)
  t556 = (v7717 - v7682)
  t557 = (v7682 - v7643)
  t558 = ((extract<31:0>(v7727) + 0x144cd3) + zext<?>(v7783))
  t559 = (v7789 - v7756)
  t560 = (v7800 - extract<31:0>(v7779))
  t561 = (v7809 & 0x3fffff)
  t562 = (v7789 & 0x3fffff)
  t563 = (extract<31:0>(v7861) & 0xa4f86)
  t564 = (v7834 - v7842)
  t565 = (v7756 | extract<31:0>(v7779))
  t566 = -(v7893)
  t567 = (v7901 & 0x3fffff)
  t568 = (extract<31:0>(v7924) & extract<31:0>(v7779))
  t569 = (v7926 | extract<31:0>(v7891))
  t570 = (v7934 | v7868)
  t571 = (v7842 - v7737)
  t572 = (extract<31:0>(v7852) + zext<?>(v7952))
  t573 = (v7958 - v7942)
  t574 = (v7967 + 0xd27c3)
  t575 = extract<63:56>(v8032)
  t576 = extract<55:48>(v8032)
  t577 = extract<47:40>(v8032)
  t578 = extract<39:32>(v8032)
  t579 = extract<63:56>(v8209)
  t580 = extract<55:48>(v8209)
  t581 = extract<47:40>(v8209)
  t582 = extract<39:32>(v8209)
  t583 = extract<31:24>(v8209)
  t584 = extract<23:16>(v8209)
  t585 = extract<15:8>(v8209)
  t586 = extract<63:56>(v8415)
  t587 = extract<55:48>(v8415)
  t588 = extract<47:40>(v8415)
  t589 = extract<39:32>(v8415)
  t590 = extract<31:24>(v8415)
  t591 = extract<23:16>(v8415)
  t592 = extract<15:8>(v8415)
  t593 = extract<63:56>(v8439)
  t594 = extract<55:48>(v8439)
  t595 = extract<47:40>(v8439)
  t596 = extract<39:32>(v8439)
  t597 = extract<31:24>(v8439)
  t598 = extract<23:16>(v8439)
  t599 = extract<15:8>(v8439)
  t600 = extract<31:0>(v3050)
  t601 = extract<63:56>(v8560)
  t602 = extract<55:48>(v8560)
  t603 = extract<47:40>(v8560)
  t604 = extract<39:32>(v8560)
  t605 = extract<31:24>(v8560)
  t606 = extract<23:16>(v8560)
  t607 = extract<15:8>(v8560)
  t608 = extract<63:56>(v8593)
  t609 = extract<55:48>(v8593)
  t610 = extract<47:40>(v8593)
  t611 = extract<39:32>(v8593)
  t612 = extract<31:24>(v8593)
  t613 = extract<23:16>(v8593)
  t614 = extract<15:8>(v8593)
  t615 = extract<63:56>(v8615)
  t616 = extract<55:48>(v8615)
  t617 = extract<47:40>(v8615)
  t618 = extract<39:32>(v8615)
  t619 = extract<31:24>(v8615)
  t620 = extract<23:16>(v8615)
  t621 = extract<15:8>(v8615)
  t622 = extract<31:0>(v8636)
  t623 = (v8677 & 0xfffffff)
  t624 = (v8646 & 0xfffffff)
  t625 = extract<31:24>(v8688)
  t626 = extract<23:16>(v8688)
  t627 = extract<15:8>(v8688)
  t628 = extract<7:0>(v8688)
  t629 = extract<63:56>(v8739)
  t630 = extract<55:48>(v8739)
  t631 = extract<47:40>(v8739)
  t632 = extract<39:32>(v8739)
  t633 = extract<31:24>(v8739)
  t634 = extract<23:16>(v8739)
  t635 = extract<15:8>(v8739)
  t636 = extract<31:0>(v8739)
  t637 = (v8757 & 0xfffffff)
  t638 = -(v8688)
  t639 = extract<31:0>(v8825)
  t640 = -(extract<31:0>(v8823))
  t641 = (v8857 & 0xfffffff)
  t642 = (v8778 & 0xfffffff)
  t643 = (v8872 - v8896)
  t644 = (v8770 + extract<31:0>(v8823))
  t645 = -(v8963)
  t646 = (v8972 & 0xfffffff)
  t647 = -(((((~(v8955) & ~(v8959)) == 1) ? 0x1 : 0x0) | ((((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0) & ((v8986 == 1) ? 0x1 : 0x0))))
  t648 = zext<?>(v9012)
  t649 = (v8857 + extract<31:0>(v9075))
  t650 = (v9077 & 0xfffffff)
  t651 = (v8778 + extract<31:0>(v9075))
  t652 = (v9112 & 0xfffffff)
  t653 = -(v9121)
  t654 = (extract<31:0>(v9156) + extract<31:0>(v9075))
  t655 = (v9158 & 0xfffffff)
  t656 = (v9104 - v9121)
  t657 = extract<63:56>(v9208)
  t658 = extract<55:48>(v9208)
  t659 = extract<47:40>(v9208)
  t660 = extract<39:32>(v9208)
  t661 = extract<31:24>(v9208)
  t662 = extract<23:16>(v9208)
  t663 = extract<15:8>(v9208)
  t664 = extract<63:56>(v9221)
  t665 = extract<55:48>(v9221)
  t666 = extract<47:40>(v9221)
  t667 = extract<39:32>(v9221)
  t668 = extract<31:24>(v9221)
  t669 = extract<23:16>(v9221)
  t670 = extract<15:8>(v9221)
  t671 = extract<63:56>(v8314)
  t672 = extract<55:48>(v8314)
  t673 = extract<47:40>(v8314)
  t674 = extract<39:32>(v8314)
  t675 = extract<31:24>(v8314)
  t676 = extract<23:16>(v8314)
  t677 = extract<15:8>(v8314)
  t678 = extract<63:56>(v9245)
  t679 = extract<55:48>(v9245)
  t680 = extract<47:40>(v9245)
  t681 = extract<39:32>(v9245)
  t682 = extract<31:24>(v9245)
  t683 = extract<23:16>(v9245)
  t684 = extract<15:8>(v9245)
  t685 = extract<63:56>(v9258)
  t686 = extract<55:48>(v9258)
  t687 = extract<47:40>(v9258)
  t688 = extract<39:32>(v9258)
  t689 = extract<31:24>(v9258)
  t690 = extract<23:16>(v9258)
  t691 = extract<15:8>(v9258)
  t692 = extract<63:56>(v9271)
  t693 = extract<55:48>(v9271)
  t694 = extract<47:40>(v9271)
  t695 = extract<39:32>(v9271)
  t696 = extract<31:24>(v9271)
  t697 = extract<23:16>(v9271)
  t698 = extract<15:8>(v9271)
  t699 = ((((((~(v9063) & ~(v9067)) == 1) ? 0x1 : 0x0) & ((v9172 == 1) ? 0x1 : 0x0)) | (((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0)) - ((((~(v9200) & ~(v9204)) == 1) ? 0x1 : 0x0) | ((((~(v8817) & ~(v8821)) == 1) ? 0x1 : 0x0) & ((v8986 == 1) ? 0x1 : 0x0))))
  t700 = zext<?>(v9310)
  t701 = extract<31:0>(v9321)
  t702 = (v9461 & 0x7ff)
  t703 = (v9464 << 0x3)
  t704 = (v9480 & 0x7f800)
  t705 = extract<31:0>((v9473 + (v9484 * 0x8)))
  t706 = (v9494 + 0x30)
  t707 = (v9497 & 0x3ffff8)
  t708 = (extract<31:0>(v9514) >> 0x13)
  t709 = (v9516 & 0x3ff)
  t710 = (v9472 - v9491)
  t711 = extract<63:56>(v9385)
  t712 = extract<55:48>(v9385)
  t713 = extract<47:40>(v9385)
  t714 = extract<39:32>(v9385)
  t715 = extract<31:24>(v9385)
  t716 = extract<23:16>(v9385)
  t717 = extract<15:8>(v9385)
  t718 = (v9506 - v9491)
  t719 = ((extract<31:0>(v9549) + v9524) + zext<?>(v9564))
  t720 = extract<63:56>(v9453)
  t721 = extract<55:48>(v9453)
  t722 = extract<47:40>(v9453)
  t723 = extract<39:32>(v9453)
  t724 = extract<31:24>(v9453)
  t725 = extract<23:16>(v9453)
  t726 = extract<15:8>(v9453)
  t727 = (v9570 << 0x16)
  t728 = (v9590 | v9506)
  t729 = extract<63:56>(v9656)
  t730 = extract<55:48>(v9656)
  t731 = extract<47:40>(v9656)
  t732 = extract<39:32>(v9656)
  t733 = extract<31:24>(v9656)
  t734 = extract<23:16>(v9656)
  t735 = extract<15:8>(v9656)
  t736 = extract<63:56>(v9718)
  t737 = extract<55:48>(v9718)
  t738 = extract<47:40>(v9718)
  t739 = extract<39:32>(v9718)
  t740 = extract<31:24>(v9718)
  t741 = extract<23:16>(v9718)
  t742 = extract<15:8>(v9718)
  t743 = extract<63:56>(v9753)
  t744 = extract<55:48>(v9753)
  t745 = extract<47:40>(v9753)
  t746 = extract<39:32>(v9753)
  t747 = extract<31:24>(v9753)
  t748 = extract<23:16>(v9753)
  t749 = extract<15:8>(v9753)
  t750 = extract<63:56>(v9818)
  t751 = extract<55:48>(v9818)
  t752 = extract<47:40>(v9818)
  t753 = extract<39:32>(v9818)
  t754 = extract<31:24>(v9818)
  t755 = extract<23:16>(v9818)
  t756 = extract<15:8>(v9818)
  t757 = extract<63:56>(v9942)
  t758 = extract<55:48>(v9942)
  t759 = extract<47:40>(v9942)
  t760 = extract<39:32>(v9942)
  t761 = extract<31:24>(v9942)
  t762 = extract<23:16>(v9942)
  t763 = extract<15:8>(v9942)
  t764 = extract<63:56>(v10234)
  t765 = extract<55:48>(v10234)
  t766 = extract<47:40>(v10234)
  t767 = extract<39:32>(v10234)
  t768 = extract<31:24>(v10234)
  t769 = extract<23:16>(v10234)
  t770 = extract<15:8>(v10234)
  t771 = extract<63:56>(v10242)
  t772 = extract<55:48>(v10242)
  t773 = extract<47:40>(v10242)
  t774 = extract<39:32>(v10242)
  t775 = extract<31:24>(v10242)
  t776 = extract<23:16>(v10242)
  t777 = extract<15:8>(v10242)
  t778 = extract<63:56>(v10274)
  t779 = extract<55:48>(v10274)
  t780 = extract<47:40>(v10274)
  t781 = extract<39:32>(v10274)
  t782 = extract<31:24>(v10274)
  t783 = extract<23:16>(v10274)
  t784 = extract<15:8>(v10274)
  t785 = extract<63:56>(v10272)
  t786 = extract<55:48>(v10272)
  t787 = extract<47:40>(v10272)
  t788 = extract<39:32>(v10272)
  t789 = extract<31:24>(v10272)
  t790 = extract<23:16>(v10272)
  t791 = extract<15:8>(v10272)
  t792 = extract<7:0>(v10420)
  t793 = (0x2 * extract<7:0>(v10420))
  t794 = (0x3 * extract<7:0>(v10420))
  t795 = (0x4 * extract<7:0>(v10420))
  t796 = (0x5 * extract<7:0>(v10420))
  t797 = (0x6 * extract<7:0>(v10420))
  t798 = (0x7 * extract<7:0>(v10420))
  t799 = (0x8 * extract<7:0>(v10420))
  t800 = (0x9 * extract<7:0>(v10420))
  t801 = (0xa * extract<7:0>(v10420))
  t802 = (0xb * extract<7:0>(v10420))
  t803 = (0xc * extract<7:0>(v10420))
  t804 = (0xd * extract<7:0>(v10420))
  t805 = (0xe * extract<7:0>(v10420))
  t806 = (0xf * extract<7:0>(v10420))
  t807 = (0x10 * extract<7:0>(v10420))
  t808 = (0x11 * extract<7:0>(v10420))
  t809 = (0x12 * extract<7:0>(v10420))
  t810 = (0x13 * extract<7:0>(v10420))
  t811 = (0x14 * extract<7:0>(v10420))
  t812 = (0x15 * extract<7:0>(v10420))
  t813 = (0x16 * extract<7:0>(v10420))
  t814 = (0x17 * extract<7:0>(v10420))
  t815 = (0x18 * extract<7:0>(v10420))
  t816 = (0x19 * extract<7:0>(v10420))
  t817 = (0x1a * extract<7:0>(v10420))
  t818 = (0x1b * extract<7:0>(v10420))
  t819 = (0x1c * extract<7:0>(v10420))
  t820 = (0x1d * extract<7:0>(v10420))
  t821 = (0x1e * extract<7:0>(v10420))
  t822 = (0x1f * extract<7:0>(v10420))
  t823 = (0x20 * extract<7:0>(v10420))
  t824 = (0x21 * extract<7:0>(v10420))
  t825 = (0x22 * extract<7:0>(v10420))
  t826 = (0x23 * extract<7:0>(v10420))
  t827 = (0x24 * extract<7:0>(v10420))
  t828 = (0x25 * extract<7:0>(v10420))
  t829 = (0x26 * extract<7:0>(v10420))
  t830 = (0x27 * extract<7:0>(v10420))
  t831 = (0x28 * extract<7:0>(v10420))
  t832 = (0x29 * extract<7:0>(v10420))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421e95dd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e7c7a6: mov rbp, rsp
    rbp = v2770;

    // 0x141e7c7b0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e7c7bb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141e7c7c3: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141e7c7e2: mov rcx, r14
    rcx = v2820;

    // 0x141e7c818: mov r8, rcx
    r8 = v2879;

    // 0x141e7c84b: mov rdx, rcx
    rdx = v2941;

    // 0x141e7c84e: or rdx, r8
    rdx = v2881;

    // 0x141e7c851: imul rsi, rdx
    rsi = v2840;

    // 0x141e7c85b: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x141e7c867: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141e7c87c: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141e7c885: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x141e7c88d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141e7c899: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141e7c8a8: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141e7c8b7: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x141e7c8c6: mov r10, qword ptr [r12 + 0x100]
    r10 = v2055;

    // 0x141e7c8d5: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x141e7c8e4: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x141e7c8f3: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141e7c91d: mov rsi, r14
    rsi = v2820;

    // 0x141e7c930: imul r10, rdx
    r10 = v3175;

    // 0x141e7c955: mov rsi, r14
    rsi = v2820;

    // 0x141e7c968: imul r10, rdx
    r10 = v3237;

    // 0x141e7c98d: mov rsi, r14
    rsi = v2820;

    // 0x141e7c9a0: imul r10, rdx
    r10 = v3299;

    // 0x141e7c9c5: mov rsi, r14
    rsi = v2820;

    // 0x141e7c9d8: imul r10, rdx
    r10 = v3361;

    // 0x141e7c9ec: mov rbx, r15
    rbx = v3035;

    // 0x141e7ca00: mov rsi, r14
    rsi = v2820;

    // 0x141e7ca13: imul r10, rdx
    r10 = v3425;

    // 0x141e7ca38: mov rsi, r14
    rsi = v2820;

    // 0x141e7ca4b: imul r10, rdx
    r10 = v3487;

    // 0x141e7ca70: mov rsi, r14
    rsi = v2820;

    // 0x141e7caad: imul r10, rdx
    r10 = v3549;

    // 0x141e7cad0: mov rsi, r15
    rsi = v3629;

    // 0x141e7cad3: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3037;

    // 0x141e7caea: imul r10, rdx
    r10 = v3653;

    // 0x141e7cb02: mov rax, r15
    rax = v3629;

    // 0x141e7cb05: sub rax, rbx
    rax = t1;

    // 0x141e7cb69: mov r11, qword ptr [rbp - 0x18]
    r11 = v2911;

    // 0x141e7cb6d: imul r15, r11
    r15 = v3812;

    // 0x141e7cb76: mov eax, ebx
    rax = t2;

    // 0x141e7cb78: and eax, esi
    rax = t3;

    // 0x141e7cb7d: lea eax, [rbx + 0x10]
    rax = t4;

    // 0x141e7cb80: and eax, esi
    rax = t5;

    // 0x141e7cb82: mov r8, rbx
    r8 = v3391;

    // 0x141e7cb8c: shr r8, 0x1c
    r8 = t6;

    // 0x141e7cb90: mov ecx, r8d
    rcx = t7;

    // 0x141e7cb93: and ecx, esi
    rcx = t8;

    // 0x141e7cb9d: setb cl
    rcx = t9;

    // 0x141e7cba7: lea r12d, [rcx + r8]
    r12 = t10;

    // 0x141e7cbab: mov rsi, r12
    rsi = v3924;

    // 0x141e7cbae: shl rsi, 0x1c
    rsi = t11;

    // 0x141e7cbb2: or rax, rsi
    rax = t12;

    // 0x141e7cbb5: shr rbx, 0x38
    rbx = t13;

    // 0x141e7cbc0: sete dl
    rdx = t14;

    // 0x141e7cbcd: and rax, rsi
    rax = t15;

    // 0x141e7cbdd: mov r13, r12
    r13 = v3969;

    // 0x141e7cbe3: add r13, rax
    r13 = t16;

    // 0x141e7cbe6: and cl, dl
    rcx = t17;

    // 0x141e7cbe8: add cl, bl
    rcx = t18;

    // 0x141e7cbea: movzx eax, cl
    rax = t19;

    // 0x141e7cbed: shl rax, 0x38
    rax = t20;

    // 0x141e7cbf1: add r13, rax
    r13 = t21;

    // 0x141e7cbf4: sub r13, r15
    r13 = t22;

    // 0x141e7cc03: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2879;

    // 0x141e7cc07: imul r13, rsi
    r13 = v4029;

    // 0x141e7cc0b: sub r12, r13
    r12 = t23;

    // 0x141e7cc0e: add r10, r13
    r10 = t24;

    // 0x141e7cc16: add r10, r12
    r10 = v4083;

    // 0x141e7cc47: imul rdx, r11
    rdx = v4139;

    // 0x141e7cc4b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3089;

    // 0x141e7cc52: sub rcx, rax
    rcx = t25;

    // 0x141e7cc55: sub rcx, rdx
    rcx = t26;

    // 0x141e7cc62: add r15, rcx
    r15 = t27;

    // 0x141e7cc75: imul r15, rsi
    r15 = v4171;

    // 0x141e7cc79: add rax, r15
    rax = t28;

    // 0x141e7cc97: mov rax, r14
    rax = v2820;

    // 0x141e7ccaa: imul rcx, r11
    rcx = v4243;

    // 0x141e7ccc1: mov rax, r14
    rax = v2820;

    // 0x141e7ccd4: imul rcx, r11
    rcx = v4292;

    // 0x141e7cceb: mov rax, r14
    rax = v2820;

    // 0x141e7ccfe: imul rcx, r11
    rcx = v4341;

    // 0x141e7cd19: mov rax, r14
    rax = v2820;

    // 0x141e7cd30: imul rdx, r11
    rdx = v4412;

    // 0x141e7cd5b: imul r15, r11
    r15 = v4470;

    // 0x141e7cd65: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3391;

    // 0x141e7cd6c: lea r15d, [rdi + 0x18]
    r15 = t29;

    // 0x141e7cd75: and r15d, esi
    r15 = t30;

    // 0x141e7cd7c: mov edx, r8d
    rdx = t31;

    // 0x141e7cd7f: adc edx, 0
    rdx = t32;

    // 0x141e7cd82: mov r14d, edx
    r14 = t32;

    // 0x141e7cd85: shl rdx, 0x1c
    rdx = t33;

    // 0x141e7cd89: or r15, rdx
    r15 = t34;

    // 0x141e7cd8c: and r14d, esi
    r14 = t35;

    // 0x141e7cda3: mov rdx, qword ptr [rdx + r10]
    rdx = v3567;

    // 0x141e7cdb8: mov rdx, qword ptr [rdx + r12]
    rdx = v3567;

    // 0x141e7cdca: mov rdx, qword ptr [rdx + r13]
    rdx = v3567;

    // 0x141e7cddc: mov rcx, qword ptr [rdx + rcx]
    rcx = v3567;

    // 0x141e7cdee: mov rax, qword ptr [rcx + rax]
    rax = v3567;

    // 0x141e7cdf9: mov eax, ebx
    rax = t36;

    // 0x141e7cdfb: adc al, 0
    rax = t37;

    // 0x141e7cdfd: movzx eax, al
    rax = t38;

    // 0x141e7ce00: shl rax, 0x38
    rax = t39;

    // 0x141e7ce0e: and r15, rdx
    r15 = t40;

    // 0x141e7ce11: or r15, rax
    r15 = t41;

    // 0x141e7ce1b: mov r11, rsi
    r11 = v4680;

    // 0x141e7ce1e: sub r11, r15
    r11 = t42;

    // 0x141e7ce26: lea r10d, [rdi + 0x20]
    r10 = t43;

    // 0x141e7ce2a: and r10d, r9d
    r10 = t44;

    // 0x141e7ce33: setb al
    rax = t45;

    // 0x141e7ce36: add r8d, eax
    r8 = t46;

    // 0x141e7ce39: mov rcx, r8
    rcx = v4725;

    // 0x141e7ce3c: shl rcx, 0x1c
    rcx = t47;

    // 0x141e7ce40: or r10, rcx
    r10 = t48;

    // 0x141e7ce4a: sete cl
    rcx = t49;

    // 0x141e7ce4d: and al, cl
    rax = t50;

    // 0x141e7ce4f: add al, bl
    rax = t51;

    // 0x141e7ce51: movzx eax, al
    rax = t52;

    // 0x141e7ce54: shl rax, 0x38
    rax = t53;

    // 0x141e7ce58: and r10, rdx
    r10 = t54;

    // 0x141e7ce5b: sub r10, rsi
    r10 = t55;

    // 0x141e7ce5e: mov r8, rsi
    r8 = v4680;

    // 0x141e7ce61: add r10, rax
    r10 = t56;

    // 0x141e7ce64: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3063;

    // 0x141e7ce90: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3022;

    // 0x141e7cea7: mov rcx, rsi
    rcx = v4809;

    // 0x141e7cebe: mov rbx, r11
    rbx = v4941;

    // 0x141e7cec1: xor rbx, rdi
    rbx = v4943;

    // 0x141e7cec8: mov rcx, rbx
    rcx = v4954;

    // 0x141e7cecf: mov r14, rbx
    r14 = v4954;

    // 0x141e7ceec: mov rdi, r11
    rdi = v4941;

    // 0x141e7ceef: xor rdi, rax
    rdi = v5001;

    // 0x141e7cef6: mov rcx, rdi
    rcx = v5012;

    // 0x141e7cefd: mov rbx, rdi
    rbx = v5012;

    // 0x141e7cf28: mov rbx, r11
    rbx = v4941;

    // 0x141e7cf2b: xor rbx, rdi
    rbx = v5068;

    // 0x141e7cf32: mov rcx, rbx
    rcx = v5079;

    // 0x141e7cf39: mov r15, rbx
    r15 = v5079;

    // 0x141e7cf64: xor r11, rdi
    r11 = v5135;

    // 0x141e7cf6b: mov rcx, r11
    rcx = v5144;

    // 0x141e7cf72: mov r15, r11
    r15 = v5144;

    // 0x141e7cfb8: mov r13, qword ptr [rbp - 0x80]
    r13 = v2807;

    // 0x141e7cfbf: mov rax, qword ptr [rbp - 0x28]
    rax = v2820;

    // 0x141e7cfd3: mov r14, qword ptr [rbp - 0x18]
    r14 = v2911;

    // 0x141e7cfd7: imul r15, r14
    r15 = v5275;

    // 0x141e7cfe8: mov r8, qword ptr [rbp - 0x38]
    r8 = v3037;

    // 0x141e7cfec: mov r10, r8
    r10 = v5298;

    // 0x141e7cfef: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2805;

    // 0x141e7d020: mov r11, rcx
    r11 = v5355;

    // 0x141e7d026: mov rbx, r11
    rbx = v5359;

    // 0x141e7d039: imul rax, qword ptr [rbp - 0x30]
    rax = v5338;

    // 0x141e7d05f: imul r12, rsi
    r12 = v5379;

    // 0x141e7d06f: mov r15, qword ptr [rbp - 0x10]
    r15 = v3721;

    // 0x141e7d077: add r9, rbx
    r9 = v5474;

    // 0x141e7d08b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2820;

    // 0x141e7d09f: imul rax, r14
    rax = v5528;

    // 0x141e7d0a3: mov rdx, r14
    rdx = v5283;

    // 0x141e7d0e9: mov r12, qword ptr [rbp - 0x30]
    r12 = v2879;

    // 0x141e7d0ed: imul rsi, r12
    rsi = v5577;

    // 0x141e7d107: mov r14, qword ptr [rbp - 8]
    r14 = v5433;

    // 0x141e7d10b: imul r9, r14
    r9 = v5604;

    // 0x141e7d112: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2805;

    // 0x141e7d123: add rbx, r10
    rbx = v5692;

    // 0x141e7d12d: mov rsi, rdi
    rsi = v5674;

    // 0x141e7d14d: mov r9, rsi
    r9 = v5735;

    // 0x141e7d17d: imul rsi, r12
    rsi = v5764;

    // 0x141e7d19b: imul rdi, r14
    rdi = v5791;

    // 0x141e7d1a2: mov r11, rcx
    r11 = v5852;

    // 0x141e7d1bf: mov rbx, r13
    rbx = v5254;

    // 0x141e7d1e7: add rcx, rsi
    rcx = v5910;

    // 0x141e7d1fb: mov r13, qword ptr [rbp - 0x50]
    r13 = v3009;

    // 0x141e7d1ff: mov rax, r13
    rax = v5943;

    // 0x141e7d209: mov rcx, rax
    rcx = v5954;

    // 0x141e7d210: mov rdi, rax
    rdi = v5954;

    // 0x141e7d227: mov r9, r13
    r9 = v5943;

    // 0x141e7d231: mov rcx, r9
    rcx = v6001;

    // 0x141e7d238: mov rax, r9
    rax = v6001;

    // 0x141e7d25a: mov r9, r13
    r9 = v5943;

    // 0x141e7d264: mov rcx, r9
    rcx = v6063;

    // 0x141e7d26b: mov r10, r9
    r10 = v6063;

    // 0x141e7d2a3: mov r9, r13
    r9 = v5943;

    // 0x141e7d2ad: mov rcx, r9
    rcx = v6140;

    // 0x141e7d2b4: mov r10, r9
    r10 = v6140;

    // 0x141e7d2f3: mov r9, r13
    r9 = v5943;

    // 0x141e7d2fd: mov rcx, r9
    rcx = v6238;

    // 0x141e7d304: mov r10, r9
    r10 = v6238;

    // 0x141e7d33d: mov r10, qword ptr [rbp - 0x90]
    r10 = v3128;

    // 0x141e7d344: mov rdi, r10
    rdi = v6317;

    // 0x141e7d347: xor rdi, rax
    rdi = t57;

    // 0x141e7d34a: imul rdi, rax
    rdi = t58;

    // 0x141e7d34e: mov rcx, rdi
    rcx = v6328;

    // 0x141e7d351: shr rcx, 0x3c
    rcx = t59;

    // 0x141e7d355: mov rsi, rdi
    rsi = v6328;

    // 0x141e7d358: shr rsi, 0x20
    rsi = t60;

    // 0x141e7d35c: shr rsi, cl
    rsi = t61;

    // 0x141e7d35f: xor rsi, rdi
    rsi = t62;

    // 0x141e7d36c: mov r9, r10
    r9 = v6317;

    // 0x141e7d36f: xor r9, r8
    r9 = t63;

    // 0x141e7d372: imul r9, r8
    r9 = t64;

    // 0x141e7d376: mov rcx, r9
    rcx = v6375;

    // 0x141e7d379: shr rcx, 0x3c
    rcx = t65;

    // 0x141e7d37d: mov rdi, r9
    rdi = v6375;

    // 0x141e7d380: shr rdi, 0x20
    rdi = t66;

    // 0x141e7d384: shr rdi, cl
    rdi = t67;

    // 0x141e7d387: imul rsi, rax
    rsi = t68;

    // 0x141e7d38b: xor rdi, r9
    rdi = t69;

    // 0x141e7d38e: imul rdi, r8
    rdi = t70;

    // 0x141e7d392: xor rdi, rsi
    rdi = t71;

    // 0x141e7d39f: mov r8, r10
    r8 = v6317;

    // 0x141e7d3a2: xor r8, rax
    r8 = t72;

    // 0x141e7d3a5: imul r8, rax
    r8 = t73;

    // 0x141e7d3a9: mov rcx, r8
    rcx = v6437;

    // 0x141e7d3ac: shr rcx, 0x3c
    rcx = t74;

    // 0x141e7d3b0: mov r9, r8
    r9 = v6437;

    // 0x141e7d3b3: shr r9, 0x20
    r9 = t75;

    // 0x141e7d3b7: shr r9, cl
    r9 = t76;

    // 0x141e7d3c4: xor rcx, rdi
    rcx = t77;

    // 0x141e7d3c7: xor r9, r8
    r9 = t78;

    // 0x141e7d3ca: imul r9, rax
    r9 = t79;

    // 0x141e7d3ce: xor r9, rsi
    r9 = t80;

    // 0x141e7d3db: xor rdi, r9
    rdi = t81;

    // 0x141e7d3de: mov r13, rbx
    r13 = v5880;

    // 0x141e7d3e4: mov r14, rdx
    r14 = v5540;

    // 0x141e7d3f8: sub rax, r15
    rax = v6526;

    // 0x141e7d401: imul rax, r8
    rax = v6536;

    // 0x141e7d405: or rdi, rcx
    rdi = t82;

    // 0x141e7d408: sete bl
    rbx = t83;

    // 0x141e7d415: mov r8, r10
    r8 = v6317;

    // 0x141e7d418: mov r11, r10
    r11 = v6317;

    // 0x141e7d41b: xor r8, rdi
    r8 = t84;

    // 0x141e7d41e: imul r8, rdi
    r8 = t85;

    // 0x141e7d422: mov rcx, r8
    rcx = v6570;

    // 0x141e7d425: shr rcx, 0x3c
    rcx = t86;

    // 0x141e7d429: mov r9, r8
    r9 = v6570;

    // 0x141e7d42c: shr r9, 0x20
    r9 = t87;

    // 0x141e7d430: shr r9, cl
    r9 = t88;

    // 0x141e7d433: xor r9, r8
    r9 = t89;

    // 0x141e7d436: imul r9, rdi
    r9 = t90;

    // 0x141e7d43a: and r14b, bl
    r14 = t91;

    // 0x141e7d43d: xor r9, rsi
    r9 = t92;

    // 0x141e7d44f: sete dil
    rdi = t93;

    // 0x141e7d453: mov r10, rdi
    r10 = v6641;

    // 0x141e7d460: mov r9, r11
    r9 = v6561;

    // 0x141e7d463: xor r9, r8
    r9 = t94;

    // 0x141e7d466: imul r9, r8
    r9 = t95;

    // 0x141e7d46a: mov rcx, r9
    rcx = v6656;

    // 0x141e7d46d: shr rcx, 0x3c
    rcx = t96;

    // 0x141e7d471: mov rdi, r9
    rdi = v6656;

    // 0x141e7d474: shr rdi, 0x20
    rdi = t97;

    // 0x141e7d478: shr rdi, cl
    rdi = t98;

    // 0x141e7d47b: movzx ecx, r14b
    rcx = t99;

    // 0x141e7d47f: and r10d, ecx
    r10 = t100;

    // 0x141e7d482: mov rdx, r10
    rdx = v6690;

    // 0x141e7d489: xor rdi, r9
    rdi = t101;

    // 0x141e7d48c: imul rdi, r8
    rdi = t102;

    // 0x141e7d490: xor rdi, rsi
    rdi = t103;

    // 0x141e7d493: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2792;

    // 0x141e7d49a: add rcx, r15
    rcx = v6728;

    // 0x141e7d4a1: add r15, rax
    r15 = v6544;

    // 0x141e7d4a4: sub rdi, r15
    rdi = t104;

    // 0x141e7d4b1: mov r11, qword ptr [rbp - 0x88]
    r11 = v3063;

    // 0x141e7d4b8: mov r10, r11
    r10 = v6767;

    // 0x141e7d4bb: xor r10, r8
    r10 = v6765;

    // 0x141e7d4c2: mov rcx, r10
    rcx = v6778;

    // 0x141e7d4c9: mov r9, r10
    r9 = v6778;

    // 0x141e7d4dd: add rsi, rdi
    rsi = t105;

    // 0x141e7d4f1: mov r10, r11
    r10 = v6767;

    // 0x141e7d4f4: xor r10, rdi
    r10 = v6828;

    // 0x141e7d4fb: mov rcx, r10
    rcx = v6839;

    // 0x141e7d502: mov r8, r10
    r8 = v6839;

    // 0x141e7d520: mov r10, r11
    r10 = v6767;

    // 0x141e7d523: mov r14, r11
    r14 = v6767;

    // 0x141e7d526: xor r10, rdi
    r10 = v6886;

    // 0x141e7d52d: mov rcx, r10
    rcx = v6899;

    // 0x141e7d534: mov r11, r10
    r11 = v6899;

    // 0x141e7d562: imul rsi, rdx
    rsi = t106;

    // 0x141e7d56c: add r15, rsi
    r15 = t107;

    // 0x141e7d579: sub r9, r15
    r9 = t108;

    // 0x141e7d584: imul r9, r10
    r9 = v6987;

    // 0x141e7d598: mov r10, r14
    r10 = v6890;

    // 0x141e7d59b: mov r13, r14
    r13 = v6890;

    // 0x141e7d59e: xor r10, rdi
    r10 = v7021;

    // 0x141e7d5a5: mov rcx, r10
    rcx = v7034;

    // 0x141e7d5ac: mov r11, r10
    r11 = v7034;

    // 0x141e7d5dd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5488;

    // 0x141e7d5f9: mov rdi, r13
    rdi = v7025;

    // 0x141e7d5fc: xor rdi, rdx
    rdi = v7122;

    // 0x141e7d603: mov rcx, rdi
    rcx = v7133;

    // 0x141e7d60a: mov r10, rdi
    r10 = v7133;

    // 0x141e7d61e: sub r10, r15
    r10 = t109;

    // 0x141e7d621: sub r10, r9
    r10 = t110;

    // 0x141e7d62e: add rdi, r10
    rdi = t111;

    // 0x141e7d63b: mov r10, r11
    r10 = v7109;

    // 0x141e7d63e: xor r10, r8
    r10 = v7206;

    // 0x141e7d645: mov rcx, r10
    rcx = v7217;

    // 0x141e7d64c: mov rdx, r10
    rdx = v7217;

    // 0x141e7d663: mov r12, r11
    r12 = v7109;

    // 0x141e7d666: xor r12, rbx
    r12 = v7253;

    // 0x141e7d66d: mov rcx, r12
    rcx = v7264;

    // 0x141e7d674: mov r10, r12
    r10 = v7264;

    // 0x141e7d696: mov rbx, r11
    rbx = v7109;

    // 0x141e7d699: xor rbx, r8
    rbx = v7315;

    // 0x141e7d6a0: mov rcx, rbx
    rcx = v7326;

    // 0x141e7d6a7: mov r12, rbx
    r12 = v7326;

    // 0x141e7d6e2: mov rbx, r11
    rbx = v7109;

    // 0x141e7d6e5: xor rbx, r10
    rbx = v7398;

    // 0x141e7d6ec: mov rcx, rbx
    rcx = v7409;

    // 0x141e7d6f3: mov r12, rbx
    r12 = v7409;

    // 0x141e7d727: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3721;

    // 0x141e7d72d: mov r12, rdx
    r12 = v7493;

    // 0x141e7d730: mov r8, qword ptr [rbp - 8]
    r8 = v5433;

    // 0x141e7d737: add r15, r9
    r15 = t112;

    // 0x141e7d73a: add r15, rdi
    r15 = v7511;

    // 0x141e7d747: sub rcx, r15
    rcx = t113;

    // 0x141e7d74e: add r15, rcx
    r15 = v7519;

    // 0x141e7d75b: sub rdx, r15
    rdx = t114;

    // 0x141e7d762: add rax, rsi
    rax = t115;

    // 0x141e7d765: add rax, r9
    rax = t116;

    // 0x141e7d768: add rax, rdi
    rax = v7575;

    // 0x141e7d76b: add rax, rcx
    rax = v7583;

    // 0x141e7d778: add rcx, rax
    rcx = t117;

    // 0x141e7d783: mov r15, rax
    r15 = v7609;

    // 0x141e7d786: add rcx, rdx
    rcx = v7601;

    // 0x141e7d792: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2996;

    // 0x141e7d799: mov r8d, r10d
    r8 = t118;

    // 0x141e7d79c: and r8d, esi
    r8 = t119;

    // 0x141e7d7a5: mov eax, r10d
    rax = t120;

    // 0x141e7d7a8: and eax, r9d
    rax = t121;

    // 0x141e7d7ab: add eax, eax
    rax = t122;

    // 0x141e7d7ad: add r9d, r10d
    r9 = t123;

    // 0x141e7d7b0: and r9d, esi
    r9 = t124;

    // 0x141e7d7b3: neg eax
    rax = t125;

    // 0x141e7d7b5: add eax, r10d
    rax = t126;

    // 0x141e7d7b8: add eax, 0x1d7f85
    rax = t127;

    // 0x141e7d7bd: and eax, esi
    rax = t128;

    // 0x141e7d7bf: mov rcx, r10
    rcx = v7638;

    // 0x141e7d7c2: shr rcx, 0x16
    rcx = t129;

    // 0x141e7d7c6: mov edx, ecx
    rdx = t130;

    // 0x141e7d7c8: and edx, esi
    rdx = t131;

    // 0x141e7d7ca: mov rdi, r10
    rdi = v7638;

    // 0x141e7d7cd: mov r13, r10
    r13 = v7638;

    // 0x141e7d7d0: shr rdi, 0x15
    rdi = t132;

    // 0x141e7d7d4: and edi, 0x2899a6
    rdi = t133;

    // 0x141e7d7df: seta bl
    rbx = t134;

    // 0x141e7d7e5: adc ecx, 0x144cd3
    rcx = t135;

    // 0x141e7d7eb: mov r8d, ecx
    r8 = t135;

    // 0x141e7d7ee: sub r8d, edi
    r8 = t136;

    // 0x141e7d7f1: sub r8d, ebx
    r8 = t137;

    // 0x141e7d7f4: mov r9d, r8d
    r9 = t137;

    // 0x141e7d7f7: shl r8, 0x16
    r8 = t138;

    // 0x141e7d7fb: or rax, r8
    rax = t139;

    // 0x141e7d7fe: and r9d, esi
    r9 = t140;

    // 0x141e7d801: and ecx, esi
    rcx = t141;

    // 0x141e7d803: mov rsi, r10
    rsi = v7638;

    // 0x141e7d806: shr rsi, 0x2c
    rsi = t142;

    // 0x141e7d80a: mov r8, r10
    r8 = v7638;

    // 0x141e7d80d: shr r8, 0x2b
    r8 = t143;

    // 0x141e7d811: and r8d, 0xa4f86
    r8 = t144;

    // 0x141e7d81e: seta r10b
    r10 = t145;

    // 0x141e7d822: or edi, ebx
    rdi = t146;

    // 0x141e7d824: neg edi
    rdi = t147;

    // 0x141e7d82f: sete r9b
    r9 = t148;

    // 0x141e7d833: and r9d, ebx
    r9 = t149;

    // 0x141e7d836: or r9d, r10d
    r9 = t150;

    // 0x141e7d839: or r9d, r8d
    r9 = t151;

    // 0x141e7d83e: adc esi, 0
    rsi = t152;

    // 0x141e7d841: sub esi, r9d
    rsi = t153;

    // 0x141e7d84e: and rdx, rax
    rdx = t154;

    // 0x141e7d851: add esi, 0xd27c3
    rsi = t155;

    // 0x141e7d857: shl rsi, 0x2c
    rsi = t156;

    // 0x141e7d85b: or rdx, rsi
    rdx = t157;

    // 0x141e7d85e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2807;

    // 0x141e7d86c: or rax, qword ptr [rbp - 0x70]
    rax = v2941;

    // 0x141e7d870: mov r10, qword ptr [rbp - 0x18]
    r10 = v6690;

    // 0x141e7d874: or rax, r10
    rax = v8030;

    // 0x141e7d87b: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2983;

    // 0x141e7d882: sub r9, rdx
    r9 = t158;

    // 0x141e7d885: imul rax, r9
    rax = t159;

    // 0x141e7d889: add rdx, rax
    rdx = t160;

    // 0x141e7d88c: or r14, qword ptr [rbp - 0x28]
    r14 = v6995;

    // 0x141e7d898: mov rsi, r11
    rsi = v7109;

    // 0x141e7d89e: sub rsi, rdx
    rsi = t161;

    // 0x141e7d8a3: mov r8, rdi
    r8 = v8008;

    // 0x141e7d8ac: mov rdi, r11
    rdi = v7109;

    // 0x141e7d8b2: imul rsi, r14
    rsi = v8105;

    // 0x141e7d8b6: sub rdi, rdx
    rdi = t161;

    // 0x141e7d8b9: add rdx, rsi
    rdx = t162;

    // 0x141e7d8bc: sub rdi, rsi
    rdi = t163;

    // 0x141e7d8bf: add rsi, rax
    rsi = t164;

    // 0x141e7d8c2: sub r9, rsi
    r9 = t165;

    // 0x141e7d8c9: add rdx, rdi
    rdx = v8153;

    // 0x141e7d8cc: sub r9, rdi
    r9 = v8177;

    // 0x141e7d8d3: add r9, rdx
    r9 = v8189;

    // 0x141e7d8f4: xor rax, qword ptr [rbp - 0xd0]
    rax = t166;

    // 0x141e7d8fb: mov rcx, rax
    rcx = v8247;

    // 0x141e7d8fe: sub rcx, r13
    rcx = t167;

    // 0x141e7d901: imul rcx, r14
    rcx = v8256;

    // 0x141e7d905: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3022;

    // 0x141e7d909: mov r8, rdi
    r8 = v8268;

    // 0x141e7d90c: sub r8, r13
    r8 = t168;

    // 0x141e7d90f: sub r8, rcx
    r8 = t169;

    // 0x141e7d916: add r8, rcx
    r8 = v8264;

    // 0x141e7d919: lea rcx, [r8 + r13]
    rcx = t170;

    // 0x141e7d91d: neg r8
    r8 = t171;

    // 0x141e7d924: add r8, rcx
    r8 = v8300;

    // 0x141e7d927: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3128;

    // 0x141e7d92e: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4614;

    // 0x141e7d932: sub rcx, rdx
    rcx = t172;

    // 0x141e7d935: mov r9, qword ptr [rbp - 0x40]
    r9 = v6508;

    // 0x141e7d939: imul rcx, r9
    rcx = v8326;

    // 0x141e7d93d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3009;

    // 0x141e7d944: add rdx, rcx
    rdx = t173;

    // 0x141e7d947: sub rsi, rcx
    rsi = t174;

    // 0x141e7d94e: mov rcx, r14
    rcx = v8072;

    // 0x141e7d951: or rcx, r10
    rcx = t175;

    // 0x141e7d954: or rcx, r15
    rcx = v8379;

    // 0x141e7d965: or rcx, r12
    rcx = v8386;

    // 0x141e7d968: imul rsi, rcx
    rsi = t176;

    // 0x141e7d96c: mov rbx, rcx
    rbx = v8415;

    // 0x141e7d973: add rsi, rdx
    rsi = t177;

    // 0x141e7d97a: mov ecx, dword ptr [rbp - 0xa0]
    rcx = t178;

    // 0x141e7d980: sub rcx, r11
    rcx = v8459;

    // 0x141e7d983: imul rcx, r9
    rcx = v8461;

    // 0x141e7d987: add rcx, r11
    rcx = v8469;

    // 0x141e7d98a: mov rsi, rdi
    rsi = v8268;

    // 0x141e7d98d: sub rsi, rcx
    rsi = t179;

    // 0x141e7d990: mov rdx, rsi
    rdx = v8483;

    // 0x141e7d993: imul rdx, r10
    rdx = t180;

    // 0x141e7d997: sub rax, rcx
    rax = t181;

    // 0x141e7d99a: add rcx, rdx
    rcx = t182;

    // 0x141e7d99d: sub rax, rdx
    rax = t183;

    // 0x141e7d9a0: sub rsi, rdx
    rsi = t184;

    // 0x141e7d9a3: imul rax, r14
    rax = v8513;

    // 0x141e7d9a7: add rcx, rax
    rcx = t185;

    // 0x141e7d9aa: sub rsi, rax
    rsi = t186;

    // 0x141e7d9ad: or r12, r15
    r12 = v7615;

    // 0x141e7d9b4: add r12, rcx
    r12 = v8533;

    // 0x141e7d9be: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3391;

    // 0x141e7d9c5: mov rax, qword ptr [rbp - 0x68]
    rax = v4599;

    // 0x141e7d9c9: sub rdx, rax
    rdx = t187;

    // 0x141e7d9cc: mov rcx, rbx
    rcx = v8426;

    // 0x141e7d9cf: or rcx, r9
    rcx = t188;

    // 0x141e7d9d6: imul rdx, rcx
    rdx = t189;

    // 0x141e7d9da: add rdx, rax
    rdx = t190;

    // 0x141e7d9e4: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3102;

    // 0x141e7d9eb: or eax, ecx
    rax = t191;

    // 0x141e7d9ed: lea r15d, [r11 + rcx]
    r15 = t192;

    // 0x141e7d9f1: mov edx, r15d
    rdx = t192;

    // 0x141e7da07: mov ebx, ecx
    rbx = t193;

    // 0x141e7da09: and ebx, eax
    rbx = t194;

    // 0x141e7da0b: and edx, eax
    rdx = t195;

    // 0x141e7da0d: mov r13d, edx
    r13 = t195;

    // 0x141e7da19: mov rsi, r11
    rsi = v7109;

    // 0x141e7da2a: mov rdx, rcx
    rdx = v8636;

    // 0x141e7da2d: shr rdx, 0x1c
    rdx = t196;

    // 0x141e7da38: mov r12d, edx
    r12 = t197;

    // 0x141e7da3b: and r12d, eax
    r12 = t198;

    // 0x141e7da40: or edi, edx
    rdi = t199;

    // 0x141e7da42: lea r10d, [rsi + rdx]
    r10 = t200;

    // 0x141e7da46: mov edx, r10d
    rdx = t200;

    // 0x141e7da59: seta r14b
    r14 = t201;

    // 0x141e7da5d: shr rcx, 0x38
    rcx = t202;

    // 0x141e7da65: lea r9d, [r11 + rcx]
    r9 = t203;

    // 0x141e7da69: or r11b, cl
    r11 = t204;

    // 0x141e7da6c: sub r9b, r11b
    r9 = t205;

    // 0x141e7da6f: sub edx, r14d
    rdx = t206;

    // 0x141e7da72: lea r11d, [rdx + rax]
    r11 = t206;

    // 0x141e7da76: mov ebx, r11d
    rbx = t206;

    // 0x141e7da7f: and ebx, r13d
    rbx = t207;

    // 0x141e7da82: shl r11, 0x1c
    r11 = t208;

    // 0x141e7da86: or r11, r15
    r11 = v8880;

    // 0x141e7da89: lea ecx, [rax + r10]
    rcx = t200;

    // 0x141e7da8d: and ecx, r13d
    rcx = t209;

    // 0x141e7da93: seta r12b
    r12 = t210;

    // 0x141e7daae: seta cl
    rcx = t211;

    // 0x141e7dab1: add edi, r14d
    rdi = t212;

    // 0x141e7dab4: neg edi
    rdi = t213;

    // 0x141e7dabc: sete bl
    rbx = t214;

    // 0x141e7dabf: and r14b, bl
    r14 = t215;

    // 0x141e7dac2: or cl, r14b
    rcx = t216;

    // 0x141e7dac5: sub al, cl
    rax = t217;

    // 0x141e7dac7: movzx eax, al
    rax = t218;

    // 0x141e7daca: shl rax, 0x38
    rax = t219;

    // 0x141e7dad8: and r11, rcx
    r11 = t220;

    // 0x141e7dadb: sub r11, qword ptr [rbp - 0xa0]
    r11 = t221;

    // 0x141e7dae2: add r11, rax
    r11 = t222;

    // 0x141e7dae5: imul r11, qword ptr [rbp - 0x10]
    r11 = v9040;

    // 0x141e7daec: mov eax, dword ptr [rbp - 0xac]
    rax = t195;

    // 0x141e7db02: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5704;

    // 0x141e7db0d: seta cl
    rcx = t223;

    // 0x141e7db10: add edx, ecx
    rdx = t224;

    // 0x141e7db12: mov esi, edx
    rsi = t224;

    // 0x141e7db14: shl rdx, 0x1c
    rdx = t225;

    // 0x141e7db18: or rdx, r15
    rdx = v9088;

    // 0x141e7db20: and esi, edi
    rsi = t226;

    // 0x141e7db22: add r10d, ecx
    r10 = t227;

    // 0x141e7db25: and r10d, edi
    r10 = t228;

    // 0x141e7db2f: seta bl
    rbx = t229;

    // 0x141e7db32: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5811;

    // 0x141e7db39: mov r15, qword ptr [rbp - 0x118]
    r15 = v5922;

    // 0x141e7db40: mov r12, qword ptr [rbp - 0x110]
    r12 = v6196;

    // 0x141e7db4b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8739;

    // 0x141e7db52: add edi, ecx
    rdi = t230;

    // 0x141e7db5a: sete dil
    rdi = t231;

    // 0x141e7db5e: and cl, dil
    rcx = t232;

    // 0x141e7db61: or cl, bl
    rcx = t233;

    // 0x141e7db63: add cl, r9b
    rcx = t233;

    // 0x141e7db69: mov r12, qword ptr [rbp - 0x140]
    r12 = v2673;

    // 0x141e7db70: mov r10, qword ptr [rbp - 8]
    r10 = v7617;

    // 0x141e7db78: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8209;

    // 0x141e7db86: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8439;

    // 0x141e7db8f: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8560;

    // 0x141e7db9b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8615;

    // 0x141e7dba7: seta bl
    rbx = t234;

    // 0x141e7dbaa: or bl, r14b
    rbx = t235;

    // 0x141e7dbb7: and rdx, rsi
    rdx = t236;

    // 0x141e7dbba: sub cl, bl
    rcx = t237;

    // 0x141e7dbbc: movzx ecx, cl
    rcx = t238;

    // 0x141e7dbbf: shl rcx, 0x38
    rcx = t239;

    // 0x141e7dbc3: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3050;

    // 0x141e7dbca: sub rdx, r9
    rdx = t240;

    // 0x141e7dbcd: add rdx, rcx
    rdx = t241;

    // 0x141e7dbd0: sub rdx, r11
    rdx = t242;

    // 0x141e7dbd3: mov r13, qword ptr [rbp - 0x100]
    r13 = v7500;

    // 0x141e7dbde: add rdx, r11
    rdx = v9048;

    // 0x141e7dbe1: mov rcx, r9
    rcx = v9321;

    // 0x141e7dbe4: add rcx, rdx
    rcx = t243;

    // 0x141e7dbe7: neg rdx
    rdx = t244;

    // 0x141e7dbea: mov r14, qword ptr [rbp - 0x108]
    r14 = v7615;

    // 0x141e7dbf5: add rdx, rcx
    rdx = v9363;

    // 0x141e7dc02: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3391;

    // 0x141e7dc09: imul rcx, rdi
    rcx = t245;

    // 0x141e7dc17: imul rsi, rdi
    rsi = t246;

    // 0x141e7dc1b: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3567;

    // 0x141e7dc22: add rdi, rsi
    rdi = t247;

    // 0x141e7dc25: add rsi, qword ptr [rbp - 0x88]
    rsi = v9403;

    // 0x141e7dc2c: mov r15, qword ptr [rbp - 0x40]
    r15 = v6508;

    // 0x141e7dc30: imul rdi, r15
    rdi = v9409;

    // 0x141e7dc34: add rcx, rdi
    rcx = t248;

    // 0x141e7dc37: sub rsi, rdi
    rsi = t249;

    // 0x141e7dc3a: mov r11, qword ptr [rbp - 0x60]
    r11 = v8415;

    // 0x141e7dc3e: imul rsi, r11
    rsi = t250;

    // 0x141e7dc42: add rsi, rcx
    rsi = t251;

    // 0x141e7dc45: mov edi, r9d
    rdi = t252;

    // 0x141e7dc48: and edi, 0x7ff
    rdi = t253;

    // 0x141e7dc4e: shl edi, 3
    rdi = t254;

    // 0x141e7dc51: mov ecx, r9d
    rcx = t255;

    // 0x141e7dc54: and ecx, 0x7f800
    rcx = t256;

    // 0x141e7dc5a: lea ebx, [rdi + rcx*8]
    rbx = t257;

    // 0x141e7dc5d: lea r8d, [rdi + rcx*8]
    r8 = t258;

    // 0x141e7dc61: add r8d, 0x30
    r8 = t259;

    // 0x141e7dc65: and r8d, 0x3ffff8
    r8 = t260;

    // 0x141e7dc6c: mov rcx, r9
    rcx = v9321;

    // 0x141e7dc6f: shr ecx, 0x13
    rcx = t261;

    // 0x141e7dc72: and ecx, 0x3ff
    rcx = t262;

    // 0x141e7dc78: mov r9, rcx
    r9 = v9525;

    // 0x141e7dc7f: seta cl
    rcx = t263;

    // 0x141e7dc8d: adc ecx, r9d
    rcx = t264;

    // 0x141e7dc98: shl ecx, 0x16
    rcx = t265;

    // 0x141e7dc9b: or ecx, r8d
    rcx = t266;

    // 0x141e7dc9e: mov rdx, rcx
    rdx = v9599;

    // 0x141e7dca1: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4629;

    // 0x141e7dca8: sub rdx, rsi
    rdx = t267;

    // 0x141e7dcab: mov r9, r15
    r9 = v9425;

    // 0x141e7dcae: imul rdx, r15
    rdx = v9610;

    // 0x141e7dcb2: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3076;

    // 0x141e7dcb9: sub rdi, rsi
    rdi = t268;

    // 0x141e7dcbc: add rsi, rdx
    rsi = t269;

    // 0x141e7dcbf: sub rdi, rdx
    rdi = t270;

    // 0x141e7dcc2: imul rdi, r11
    rdi = t271;

    // 0x141e7dcc6: mov r15, r11
    r15 = v9447;

    // 0x141e7dcc9: add rdi, rsi
    rdi = t272;

    // 0x141e7dcd4: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2983;

    // 0x141e7dcdb: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3089;

    // 0x141e7dce2: sub rdi, rsi
    rdi = t273;

    // 0x141e7dce5: mov r11, qword ptr [rbp - 0x10]
    r11 = v8072;

    // 0x141e7dce9: mov rdx, r11
    rdx = v9687;

    // 0x141e7dcec: mov r8, qword ptr [rbp - 0x70]
    r8 = v8032;

    // 0x141e7dcf0: or rdx, r8
    rdx = t274;

    // 0x141e7dcf3: or rdx, r14
    rdx = v9693;

    // 0x141e7dcf6: or rdx, r13
    rdx = v9700;

    // 0x141e7dcf9: imul rdx, rdi
    rdx = t275;

    // 0x141e7dcfd: add rdx, rsi
    rdx = t276;

    // 0x141e7dd08: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3102;

    // 0x141e7dd0f: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4569;

    // 0x141e7dd16: sub rdx, rsi
    rdx = t277;

    // 0x141e7dd19: imul rdx, qword ptr [rbp - 0x48]
    rdx = t278;

    // 0x141e7dd1e: add rdx, rsi
    rdx = t279;

    // 0x141e7dd29: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4584;

    // 0x141e7dd2d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2996;

    // 0x141e7dd34: sub rdi, rdx
    rdi = t280;

    // 0x141e7dd37: imul rdi, r9
    rdi = v9776;

    // 0x141e7dd3b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3115;

    // 0x141e7dd42: sub rsi, rdx
    rsi = t281;

    // 0x141e7dd45: add rdx, rdi
    rdx = t282;

    // 0x141e7dd48: sub rsi, rdi
    rsi = t283;

    // 0x141e7dd4b: imul rsi, r15
    rsi = t284;

    // 0x141e7dd4f: add rsi, rdx
    rsi = t285;

    // 0x141e7dd5a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2792;

    // 0x141e7dd61: sub rsi, rax
    rsi = v9837;

    // 0x141e7dd71: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3128;

    // 0x141e7dd78: sub rsi, rcx
    rsi = t286;

    // 0x141e7dd7b: mov rdi, r8
    rdi = v9691;

    // 0x141e7dd7e: imul rdi, rsi
    rdi = t287;

    // 0x141e7dd82: add rcx, rdi
    rcx = t288;

    // 0x141e7dd85: mov r8, r11
    r8 = v9687;

    // 0x141e7dd88: or r8, r13
    r8 = v9881;

    // 0x141e7dd8f: add rdx, rax
    rdx = v9073;

    // 0x141e7dd92: sub rax, rcx
    rax = t289;

    // 0x141e7dd95: imul rax, r8
    rax = v9902;

    // 0x141e7dd99: sub rsi, rdi
    rsi = t290;

    // 0x141e7dd9c: add rcx, rax
    rcx = t291;

    // 0x141e7dd9f: sub rsi, rax
    rsi = t292;

    // 0x141e7dda6: add rsi, rcx
    rsi = v9922;

    // 0x141e7dde6: mov r8, qword ptr [rbp - 0x38]
    r8 = v3037;

    // 0x141e7de03: mov rsi, r9
    rsi = v9618;

    // 0x141e7de06: imul rax, r9
    rax = v10033;

    // 0x141e7de14: imul rsi, rcx
    rsi = v10041;

    // 0x141e7de25: imul rcx, qword ptr [rbp - 0x18]
    rcx = t293;

    // 0x141e7de2a: sub rsi, rcx
    rsi = t294;

    // 0x141e7de37: add rdx, rsi
    rdx = t295;

    // 0x141e7de3a: imul rdx, qword ptr [rbp - 0x28]
    rdx = v10071;

    // 0x141e7de3f: mov rdi, r13
    rdi = v9347;

    // 0x141e7de42: or rdi, qword ptr [rbp - 0x30]
    rdi = v7115;

    // 0x141e7de46: sub rsi, rdx
    rsi = t296;

    // 0x141e7de49: mov r9, rsi
    r9 = v10092;

    // 0x141e7de56: add rsi, r9
    rsi = t297;

    // 0x141e7de5d: sub r9, rsi
    r9 = v10100;

    // 0x141e7de6a: add rdi, r9
    rdi = t298;

    // 0x141e7de74: add rax, rcx
    rax = t299;

    // 0x141e7de77: add rax, rdx
    rax = t300;

    // 0x141e7de7a: add rax, rsi
    rax = v10154;

    // 0x141e7de7d: add rax, rdi
    rax = v10162;

    // 0x141e7de8a: add rcx, r10
    rcx = t301;

    // 0x141e7de8d: add rcx, rax
    rcx = t302;

    // 0x141e7de97: pop rbp
    rbp = v2057;

    // 0x1403b2da2: mov rsp, r12
    rsp = v9206;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9221;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8314;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9245;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9258;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9271;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9385;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9453;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9656;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9718;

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
    rbx = v9753;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9818;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9942;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10228;

    // 0x14014ff7b: mov rax, rcx
    rax = v10222;

    // 0x14014ff88: mov r10, rsi
    r10 = v10356;

    // 0x14014ff8b: imul r10, r8
    r10 = t303;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10364;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t304;

    // 0x14014ff96: mov rcx, r10
    rcx = v10364;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t305;

    // 0x14014ff9d: shr rbx, cl
    rbx = t306;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10278;

    // 0x14014ffa3: xor rbx, r10
    rbx = t307;

    // 0x14014ffa6: imul rbx, r8
    rbx = t308;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t309;

    // 0x14014ffad: shl rax, 0x30
    rax = t310;

    // 0x14014ffb1: or rax, r9
    rax = t311;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t312;

    // 0x14014ffc9: neg rcx
    rcx = t313;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t314;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t315;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t316;

    // 0x14014fff8: imul rdx, rbx
    rdx = t317;

    // 0x140150003: sub r9, rdx
    r9 = t318;

    // 0x140150006: mov rdx, rax
    rdx = v10420;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee77 = t326;
    *(uint8_t*)0x7fff001fee76 = t327;
    *(uint8_t*)0x7fff001fee75 = t328;
    *(uint8_t*)0x7fff001fee74 = t329;
    *(uint8_t*)0x7fff001fee73 = t330;
    *(uint8_t*)0x7fff001fee72 = t331;
    *(uint8_t*)0x7fff001fee71 = t332;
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
    *(uint8_t*)0x7fff001fee97 = t333;
    *(uint8_t*)0x7fff001fee96 = t334;
    *(uint8_t*)0x7fff001fee95 = t335;
    *(uint8_t*)0x7fff001fee94 = t336;
    *(uint8_t*)0x7fff001fee93 = t337;
    *(uint8_t*)0x7fff001fee92 = t338;
    *(uint8_t*)0x7fff001fee91 = t339;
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
    *(uint8_t*)0x7fff001feecf = t340;
    *(uint8_t*)0x7fff001feece = t341;
    *(uint8_t*)0x7fff001feecd = t342;
    *(uint8_t*)0x7fff001feecc = t343;
    *(uint8_t*)0x7fff001feecb = t344;
    *(uint8_t*)0x7fff001feeca = t345;
    *(uint8_t*)0x7fff001feec9 = t346;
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
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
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
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t361;
    *(uint8_t*)0x7fff001fef3e = t362;
    *(uint8_t*)0x7fff001fef3d = t363;
    *(uint8_t*)0x7fff001fef3c = t364;
    *(uint8_t*)0x7fff001fef3b = t365;
    *(uint8_t*)0x7fff001fef3a = t366;
    *(uint8_t*)0x7fff001fef39 = t367;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t368;
    *(uint8_t*)0x7fff001fef46 = t369;
    *(uint8_t*)0x7fff001fef45 = t370;
    *(uint8_t*)0x7fff001fef44 = t371;
    *(uint8_t*)0x7fff001fef43 = t372;
    *(uint8_t*)0x7fff001fef42 = t373;
    *(uint8_t*)0x7fff001fef41 = t374;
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
    *(uint8_t*)0x7fff001fef67 = t375;
    *(uint8_t*)0x7fff001fef66 = t376;
    *(uint8_t*)0x7fff001fef65 = t377;
    *(uint8_t*)0x7fff001fef64 = t378;
    *(uint8_t*)0x7fff001fef63 = t379;
    *(uint8_t*)0x7fff001fef62 = t380;
    *(uint8_t*)0x7fff001fef61 = t381;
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
    *(uint8_t*)0x7fff001fef97 = t382;
    *(uint8_t*)0x7fff001fef96 = t383;
    *(uint8_t*)0x7fff001fef95 = t384;
    *(uint8_t*)0x7fff001fef94 = t385;
    *(uint8_t*)0x7fff001fef93 = t386;
    *(uint8_t*)0x7fff001fef92 = t387;
    *(uint8_t*)0x7fff001fef91 = t388;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t389;
    *(uint8_t*)0x7fff001fef9e = t390;
    *(uint8_t*)0x7fff001fef9d = t391;
    *(uint8_t*)0x7fff001fef9c = t392;
    *(uint8_t*)0x7fff001fef9b = t393;
    *(uint8_t*)0x7fff001fef9a = t394;
    *(uint8_t*)0x7fff001fef99 = t395;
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
    *(uint8_t*)0x7fff001fefb7 = t396;
    *(uint8_t*)0x7fff001fefb6 = t397;
    *(uint8_t*)0x7fff001fefb5 = t398;
    *(uint8_t*)0x7fff001fefb4 = t399;
    *(uint8_t*)0x7fff001fefb3 = t400;
    *(uint8_t*)0x7fff001fefb2 = t401;
    *(uint8_t*)0x7fff001fefb1 = t402;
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

    // 0x140398c47: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421e95ee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421e95ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e7c7a5: push rbp
    *(uint8_t*)0x7fff001fee37 = t375;
    *(uint8_t*)0x7fff001fee36 = t376;
    *(uint8_t*)0x7fff001fee35 = t377;
    *(uint8_t*)0x7fff001fee34 = t378;
    *(uint8_t*)0x7fff001fee33 = t379;
    *(uint8_t*)0x7fff001fee32 = t380;
    *(uint8_t*)0x7fff001fee31 = t381;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e7c7b4: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xb9;
    *(uint8_t*)0x7fff001fed4e = 0xb6;
    *(uint8_t*)0x7fff001fed4d = 0xd1;
    *(uint8_t*)0x7fff001fed4c = 0x9;
    *(uint8_t*)0x7fff001fed4b = 0x63;
    *(uint8_t*)0x7fff001fed4a = 0x75;
    *(uint8_t*)0x7fff001fed49 = 0x2c;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141e7c7ff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x15cd6c8d8a80353;

    // 0x141e7c812: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x15cd6c8d8a80354;

    // 0x141e7c81b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2879;

    // 0x141e7c82b: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3eebb455e5fe6b3e;

    // 0x141e7c831: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2911;

    // 0x141e7c841: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3eebb455e5fe6b3d;

    // 0x141e7c847: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2941;

    // 0x141e7c860: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t403;
    *(uint8_t*)0x7fff001fed56 = t404;
    *(uint8_t*)0x7fff001fed55 = t405;
    *(uint8_t*)0x7fff001fed54 = t406;
    *(uint8_t*)0x7fff001fed53 = t407;
    *(uint8_t*)0x7fff001fed52 = t408;
    *(uint8_t*)0x7fff001fed51 = t409;
    *(uint64_t*)0x7fff001fed50 = v2983;

    // 0x141e7c86c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t410;
    *(uint8_t*)0x7fff001fed76 = t411;
    *(uint8_t*)0x7fff001fed75 = t412;
    *(uint8_t*)0x7fff001fed74 = t413;
    *(uint8_t*)0x7fff001fed73 = t414;
    *(uint8_t*)0x7fff001fed72 = t415;
    *(uint8_t*)0x7fff001fed71 = t416;
    *(uint64_t*)0x7fff001fed70 = v2996;

    // 0x141e7c878: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3009;

    // 0x141e7c881: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t417;
    *(uint8_t*)0x7fff001fedee = t418;
    *(uint8_t*)0x7fff001feded = t419;
    *(uint8_t*)0x7fff001fedec = t420;
    *(uint8_t*)0x7fff001fedeb = t421;
    *(uint8_t*)0x7fff001fedea = t422;
    *(uint8_t*)0x7fff001fede9 = t423;
    *(uint64_t*)0x7fff001fede8 = v3022;

    // 0x141e7c895: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v3037;

    // 0x141e7c8a1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t424;
    *(uint8_t*)0x7fff001fed96 = t425;
    *(uint8_t*)0x7fff001fed95 = t426;
    *(uint8_t*)0x7fff001fed94 = t427;
    *(uint8_t*)0x7fff001fed93 = t428;
    *(uint8_t*)0x7fff001fed92 = t429;
    *(uint8_t*)0x7fff001fed91 = t430;
    *(uint64_t*)0x7fff001fed90 = v3050;

    // 0x141e7c8b0: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3063;

    // 0x141e7c8bf: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t431;
    *(uint8_t*)0x7fff001fece6 = t432;
    *(uint8_t*)0x7fff001fece5 = t433;
    *(uint8_t*)0x7fff001fece4 = t434;
    *(uint8_t*)0x7fff001fece3 = t435;
    *(uint8_t*)0x7fff001fece2 = t436;
    *(uint8_t*)0x7fff001fece1 = t437;
    *(uint64_t*)0x7fff001fece0 = v3076;

    // 0x141e7c8ce: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t438;
    *(uint8_t*)0x7fff001fed5e = t439;
    *(uint8_t*)0x7fff001fed5d = t440;
    *(uint8_t*)0x7fff001fed5c = t441;
    *(uint8_t*)0x7fff001fed5b = t442;
    *(uint8_t*)0x7fff001fed5a = t443;
    *(uint8_t*)0x7fff001fed59 = t444;
    *(uint64_t*)0x7fff001fed58 = v3089;

    // 0x141e7c8dd: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t445;
    *(uint8_t*)0x7fff001fed6e = t446;
    *(uint8_t*)0x7fff001fed6d = t447;
    *(uint8_t*)0x7fff001fed6c = t448;
    *(uint8_t*)0x7fff001fed6b = t449;
    *(uint8_t*)0x7fff001fed6a = t450;
    *(uint8_t*)0x7fff001fed69 = t451;
    *(uint64_t*)0x7fff001fed68 = v3102;

    // 0x141e7c8ec: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t452;
    *(uint8_t*)0x7fff001fed66 = t453;
    *(uint8_t*)0x7fff001fed65 = t454;
    *(uint8_t*)0x7fff001fed64 = t455;
    *(uint8_t*)0x7fff001fed63 = t456;
    *(uint8_t*)0x7fff001fed62 = t457;
    *(uint8_t*)0x7fff001fed61 = t458;
    *(uint64_t*)0x7fff001fed60 = v3115;

    // 0x141e7c8fb: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t459;
    *(uint8_t*)0x7fff001feda6 = t460;
    *(uint8_t*)0x7fff001feda5 = t461;
    *(uint8_t*)0x7fff001feda4 = t462;
    *(uint8_t*)0x7fff001feda3 = t463;
    *(uint8_t*)0x7fff001feda2 = t464;
    *(uint8_t*)0x7fff001feda1 = t465;
    *(uint64_t*)0x7fff001feda0 = v3128;

    // 0x141e7c90c: mov qword ptr [rsi + rax], r10
    *(uint8_t*)0x7fff001fed8f = t438;
    *(uint8_t*)0x7fff001fed8e = t439;
    *(uint8_t*)0x7fff001fed8d = t440;
    *(uint8_t*)0x7fff001fed8c = t441;
    *(uint8_t*)0x7fff001fed8b = t442;
    *(uint8_t*)0x7fff001fed8a = t443;
    *(uint8_t*)0x7fff001fed89 = t444;
    *(uint64_t*)0x7fff001fed88 = v3089;

    // 0x141e7c944: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fed8f = t417;
    *(uint8_t*)0x7fff001fed8e = t418;
    *(uint8_t*)0x7fff001fed8d = t419;
    *(uint8_t*)0x7fff001fed8c = t420;
    *(uint8_t*)0x7fff001fed8b = t421;
    *(uint8_t*)0x7fff001fed8a = t422;
    *(uint8_t*)0x7fff001fed89 = t423;
    *(uint64_t*)0x7fff001fed88 = v3022;

    // 0x141e7c97c: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fed8f = t431;
    *(uint8_t*)0x7fff001fed8e = t432;
    *(uint8_t*)0x7fff001fed8d = t433;
    *(uint8_t*)0x7fff001fed8c = t434;
    *(uint8_t*)0x7fff001fed8b = t435;
    *(uint8_t*)0x7fff001fed8a = t436;
    *(uint8_t*)0x7fff001fed89 = t437;
    *(uint64_t*)0x7fff001fed88 = v3076;

    // 0x141e7c9b4: mov qword ptr [rsi + rax], r8
    *(uint64_t*)0x7fff001fed88 = v3009;

    // 0x141e7c9ef: mov qword ptr [rsi + rax], r15
    *(uint8_t*)0x7fff001fed8f = t466;
    *(uint8_t*)0x7fff001fed8e = t467;
    *(uint8_t*)0x7fff001fed8d = t468;
    *(uint8_t*)0x7fff001fed8c = t469;
    *(uint8_t*)0x7fff001fed8b = t470;
    *(uint8_t*)0x7fff001fed8a = t471;
    *(uint8_t*)0x7fff001fed89 = t472;
    *(uint64_t*)0x7fff001fed88 = v3035;

    // 0x141e7ca27: mov qword ptr [rsi + rax], r11
    *(uint8_t*)0x7fff001fed8f = t452;
    *(uint8_t*)0x7fff001fed8e = t453;
    *(uint8_t*)0x7fff001fed8d = t454;
    *(uint8_t*)0x7fff001fed8c = t455;
    *(uint8_t*)0x7fff001fed8b = t456;
    *(uint8_t*)0x7fff001fed8a = t457;
    *(uint8_t*)0x7fff001fed89 = t458;
    *(uint64_t*)0x7fff001fed88 = v3115;

    // 0x141e7ca5f: mov qword ptr [rsi + rax], r13
    *(uint8_t*)0x7fff001fed8f = t445;
    *(uint8_t*)0x7fff001fed8e = t446;
    *(uint8_t*)0x7fff001fed8d = t447;
    *(uint8_t*)0x7fff001fed8c = t448;
    *(uint8_t*)0x7fff001fed8b = t449;
    *(uint8_t*)0x7fff001fed8a = t450;
    *(uint8_t*)0x7fff001fed89 = t451;
    *(uint64_t*)0x7fff001fed88 = v3102;

    // 0x141e7cab1: mov qword ptr [r10 + r11], rsi
    *(uint64_t*)0x7fff001fed88 = v3586;

    // 0x141e7cab5: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0xe7;
    *(uint8_t*)0x7fff001fecee = 0x4f;
    *(uint8_t*)0x7fff001feced = 0xf4;
    *(uint8_t*)0x7fff001fecec = 0x58;
    *(uint8_t*)0x7fff001feceb = 0xf9;
    *(uint8_t*)0x7fff001fecea = 0xf3;
    *(uint8_t*)0x7fff001fece9 = 0x7f;
    *(uint64_t*)0x7fff001fece8 = v3567;

    // 0x141e7cafe: mov qword ptr [rdx + rax], r11
    *(uint8_t*)0x7fff001fed8f = 0xe7;
    *(uint8_t*)0x7fff001fed8e = 0x4f;
    *(uint8_t*)0x7fff001fed8d = 0xf4;
    *(uint8_t*)0x7fff001fed8c = 0x58;
    *(uint8_t*)0x7fff001fed8b = 0xf9;
    *(uint8_t*)0x7fff001fed8a = 0xf3;
    *(uint8_t*)0x7fff001fed89 = 0x7f;
    *(uint64_t*)0x7fff001fed88 = v3567;

    // 0x141e7cb14: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xf92cb613bbfc1ca2;

    // 0x141e7cb1a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3721;

    // 0x141e7cb26: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3743;

    // 0x141e7cb3c: mov dword ptr [rax + rbx], ecx
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x0;

    // 0x141e7cb76: mov eax, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x141e7cb78: and eax, esi
    *(bytes<0>*)<sym> = t474;

    // 0x141e7cb7a: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = t475;
    *(uint8_t*)0x7fff001fedba = t476;
    *(uint8_t*)0x7fff001fedb9 = t477;
    *(uint32_t*)0x7fff001fedb8 = v3831;

    // 0x141e7cb7d: lea eax, [rbx + 0x10]
    *(bytes<0>*)<sym> = t478;

    // 0x141e7cb80: and eax, esi
    *(bytes<0>*)<sym> = t479;

    // 0x141e7cb85: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = t480;
    *(uint8_t*)0x7fff001fed9e = t481;
    *(uint8_t*)0x7fff001fed9d = t482;
    *(uint8_t*)0x7fff001fed9c = t483;
    *(uint8_t*)0x7fff001fed9b = t484;
    *(uint8_t*)0x7fff001fed9a = t485;
    *(uint8_t*)0x7fff001fed99 = t486;
    *(uint64_t*)0x7fff001fed98 = v3391;

    // 0x141e7cb90: mov ecx, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x141e7cb93: and ecx, esi
    *(bytes<0>*)<sym> = t488;

    // 0x141e7cb95: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = t489;
    *(uint8_t*)0x7fff001fedf2 = t490;
    *(uint8_t*)0x7fff001fedf1 = t491;
    *(uint32_t*)0x7fff001fedf0 = v3880;

    // 0x141e7cb9a: cmp eax, 0x10
    *(bytes<0>*)<sym> = t492;

    // 0x141e7cba0: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x141e7cba7: lea r12d, [rcx + r8]
    *(bytes<0>*)<sym> = t493;

    // 0x141e7cbb9: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = t494;

    // 0x141e7cbea: movzx eax, cl
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x141e7cc86: mov qword ptr [rcx + r10], rax
    *(uint8_t*)0x17 = t497;
    *(uint8_t*)0x16 = t498;
    *(uint8_t*)0x15 = t499;
    *(uint8_t*)0x14 = t500;
    *(uint8_t*)0x13 = t501;
    *(uint8_t*)0x12 = t502;
    *(uint8_t*)0x11 = t503;
    *(uint64_t*)0x10 = v4201;

    // 0x141e7cd15: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xab;
    *(uint8_t*)0x7fff001fedb6 = 0xe4;
    *(uint8_t*)0x7fff001fedb5 = 0xd6;
    *(uint8_t*)0x7fff001fedb4 = 0xc4;
    *(uint8_t*)0x7fff001fedb3 = 0x2f;
    *(uint8_t*)0x7fff001fedb2 = 0x42;
    *(uint8_t*)0x7fff001fedb1 = 0x48;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x141e7cd1c: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x141e7cd37: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x141e7cd6c: lea r15d, [rdi + 0x18]
    *(bytes<0>*)<sym> = t504;

    // 0x141e7cd75: and r15d, esi
    *(bytes<0>*)<sym> = t505;

    // 0x141e7cd78: cmp r15d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t506;

    // 0x141e7cd7c: mov edx, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x141e7cd7f: adc edx, 0
    *(bytes<0>*)<sym> = t507;

    // 0x141e7cd8c: and r14d, esi
    *(bytes<0>*)<sym> = t508;

    // 0x141e7cd95: cmp r14d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t509;

    // 0x141e7cda7: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xe7;
    *(uint8_t*)0x7fff001fecfe = 0x4f;
    *(uint8_t*)0x7fff001fecfd = 0xf4;
    *(uint8_t*)0x7fff001fecfc = 0x58;
    *(uint8_t*)0x7fff001fecfb = 0xf9;
    *(uint8_t*)0x7fff001fecfa = 0xf3;
    *(uint8_t*)0x7fff001fecf9 = 0x7f;
    *(uint64_t*)0x7fff001fecf8 = v4569;

    // 0x141e7cdbc: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xe7;
    *(uint8_t*)0x7fff001fedbe = 0x4f;
    *(uint8_t*)0x7fff001fedbd = 0xf4;
    *(uint8_t*)0x7fff001fedbc = 0x58;
    *(uint8_t*)0x7fff001fedbb = 0xf9;
    *(uint8_t*)0x7fff001fedba = 0xf3;
    *(uint8_t*)0x7fff001fedb9 = 0x7f;
    *(uint64_t*)0x7fff001fedb8 = v4584;

    // 0x141e7cdce: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4599;

    // 0x141e7cde0: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4614;

    // 0x141e7cdf2: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xe7;
    *(uint8_t*)0x7fff001fed06 = 0x4f;
    *(uint8_t*)0x7fff001fed05 = 0xf4;
    *(uint8_t*)0x7fff001fed04 = 0x58;
    *(uint8_t*)0x7fff001fed03 = 0xf9;
    *(uint8_t*)0x7fff001fed02 = 0xf3;
    *(uint8_t*)0x7fff001fed01 = 0x7f;
    *(uint64_t*)0x7fff001fed00 = v4629;

    // 0x141e7cdf9: mov eax, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x141e7cdfd: movzx eax, al
    *(bytes<0>*)<sym> = t511;
    *(bytes<0>*)<sym> = t512;

    // 0x141e7ce26: lea r10d, [rdi + 0x20]
    *(bytes<0>*)<sym> = t513;

    // 0x141e7ce2a: and r10d, r9d
    *(bytes<0>*)<sym> = t514;

    // 0x141e7ce2f: cmp r10d, 0x20
    *(bytes<0>*)<sym> = t515;

    // 0x141e7ce36: add r8d, eax
    *(bytes<0>*)<sym> = t516;

    // 0x141e7ce43: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t517;

    // 0x141e7ce51: movzx eax, al
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x141e7ce89: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141e7ce94: mov dword ptr [r11 + r15], ecx
    *(uint8_t*)0x1b = t520;
    *(uint8_t*)0x1a = t521;
    *(uint8_t*)0x19 = t522;
    *(uint8_t*)0x18 = t523;
    *(uint32_t*)0x18 = t524;

    // 0x141e7ce98: cmp edx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7d05b: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5433;

    // 0x141e7d07a: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5488;

    // 0x141e7d126: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0xc2;
    *(uint8_t*)0x7fff001fed0e = 0xf4;
    *(uint8_t*)0x7fff001fed0d = 0x30;
    *(uint8_t*)0x7fff001fed0c = 0x35;
    *(uint8_t*)0x7fff001fed0b = 0x82;
    *(uint8_t*)0x7fff001fed0a = 0x90;
    *(uint8_t*)0x7fff001fed09 = 0xf6;
    *(uint64_t*)0x7fff001fed08 = v5704;

    // 0x141e7d184: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v5811;

    // 0x141e7d1ea: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v5922;

    // 0x141e7d2d9: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6196;

    // 0x141e7d325: cmp r10, rax
    *(bytes<0>*)<sym> = 0x3f821b2d0c7efe7f;

    // 0x141e7d3ea: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6508;

    // 0x141e7d44c: cmp r9, rcx
    *(bytes<0>*)<sym> = t525;

    // 0x141e7d47b: movzx ecx, r14b
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x141e7d47f: and r10d, ecx
    *(bytes<0>*)<sym> = t528;

    // 0x141e7d485: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t529;
    *(uint8_t*)0x7fff001fee1e = t530;
    *(uint8_t*)0x7fff001fee1d = t531;
    *(uint8_t*)0x7fff001fee1c = t532;
    *(uint8_t*)0x7fff001fee1b = t533;
    *(uint8_t*)0x7fff001fee1a = t534;
    *(uint8_t*)0x7fff001fee19 = t535;
    *(uint64_t*)0x7fff001fee18 = v6690;

    // 0x141e7d49d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0xb9;
    *(uint8_t*)0x7fff001fee16 = 0xb6;
    *(uint8_t*)0x7fff001fee15 = 0xd1;
    *(uint8_t*)0x7fff001fee14 = 0x9;
    *(uint8_t*)0x7fff001fee13 = 0x63;
    *(uint8_t*)0x7fff001fee12 = 0x75;
    *(uint8_t*)0x7fff001fee11 = 0x2c;
    *(uint64_t*)0x7fff001fee10 = v6730;

    // 0x141e7d580: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6995;

    // 0x141e7d5d0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9a78317076f14cb4;

    // 0x141e7d714: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7115;

    // 0x141e7d789: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t536;
    *(uint8_t*)0x7fff001fee2e = t537;
    *(uint8_t*)0x7fff001fee2d = t538;
    *(uint8_t*)0x7fff001fee2c = t539;
    *(uint8_t*)0x7fff001fee2b = t540;
    *(uint8_t*)0x7fff001fee2a = t541;
    *(uint8_t*)0x7fff001fee29 = t542;
    *(uint64_t*)0x7fff001fee28 = v7617;

    // 0x141e7d799: mov r8d, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x141e7d79c: and r8d, esi
    *(bytes<0>*)<sym> = t544;

    // 0x141e7d7a5: mov eax, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x141e7d7a8: and eax, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x141e7d7ab: add eax, eax
    *(bytes<0>*)<sym> = t546;

    // 0x141e7d7ad: add r9d, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x141e7d7b0: and r9d, esi
    *(bytes<0>*)<sym> = t548;

    // 0x141e7d7b3: neg eax
    *(bytes<0>*)<sym> = t549;

    // 0x141e7d7b5: add eax, r10d
    *(bytes<0>*)<sym> = t550;

    // 0x141e7d7b8: add eax, 0x1d7f85
    *(bytes<0>*)<sym> = t551;

    // 0x141e7d7bd: and eax, esi
    *(bytes<0>*)<sym> = t552;

    // 0x141e7d7c6: mov edx, ecx
    *(bytes<0>*)<sym> = t553;

    // 0x141e7d7c8: and edx, esi
    *(bytes<0>*)<sym> = t554;

    // 0x141e7d7d4: and edi, 0x2899a6
    *(bytes<0>*)<sym> = t555;

    // 0x141e7d7dc: cmp eax, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x141e7d7e2: cmp r9d, r8d
    *(bytes<0>*)<sym> = t557;

    // 0x141e7d7e5: adc ecx, 0x144cd3
    *(bytes<0>*)<sym> = t558;

    // 0x141e7d7ee: sub r8d, edi
    *(bytes<0>*)<sym> = t559;

    // 0x141e7d7f1: sub r8d, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x141e7d7fe: and r9d, esi
    *(bytes<0>*)<sym> = t561;

    // 0x141e7d801: and ecx, esi
    *(bytes<0>*)<sym> = t562;

    // 0x141e7d811: and r8d, 0xa4f86
    *(bytes<0>*)<sym> = t563;

    // 0x141e7d81b: cmp r9d, ecx
    *(bytes<0>*)<sym> = t564;

    // 0x141e7d822: or edi, ebx
    *(bytes<0>*)<sym> = t565;

    // 0x141e7d824: neg edi
    *(bytes<0>*)<sym> = t566;

    // 0x141e7d829: test edi, 0x3fffff
    *(bytes<0>*)<sym> = t567;

    // 0x141e7d833: and r9d, ebx
    *(bytes<0>*)<sym> = t568;

    // 0x141e7d836: or r9d, r10d
    *(bytes<0>*)<sym> = t569;

    // 0x141e7d839: or r9d, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x141e7d83c: cmp ecx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x141e7d83e: adc esi, 0
    *(bytes<0>*)<sym> = t572;

    // 0x141e7d841: sub esi, r9d
    *(bytes<0>*)<sym> = t573;

    // 0x141e7d851: add esi, 0xd27c3
    *(bytes<0>*)<sym> = t574;

    // 0x141e7d877: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t575;
    *(uint8_t*)0x7fff001fedc6 = t576;
    *(uint8_t*)0x7fff001fedc5 = t577;
    *(uint8_t*)0x7fff001fedc4 = t578;
    *(uint8_t*)0x7fff001fedc3 = t533;
    *(uint8_t*)0x7fff001fedc2 = t534;
    *(uint8_t*)0x7fff001fedc1 = t535;
    *(uint64_t*)0x7fff001fedc0 = v8032;

    // 0x141e7d8d6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t579;
    *(uint8_t*)0x7fff001fedde = t580;
    *(uint8_t*)0x7fff001feddd = t581;
    *(uint8_t*)0x7fff001feddc = t582;
    *(uint8_t*)0x7fff001feddb = t583;
    *(uint8_t*)0x7fff001fedda = t584;
    *(uint8_t*)0x7fff001fedd9 = t585;
    *(uint64_t*)0x7fff001fedd8 = v8209;

    // 0x141e7d94a: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8072;

    // 0x141e7d957: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7615;

    // 0x141e7d95e: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7500;

    // 0x141e7d96f: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t586;
    *(uint8_t*)0x7fff001fedd6 = t587;
    *(uint8_t*)0x7fff001fedd5 = t588;
    *(uint8_t*)0x7fff001fedd4 = t589;
    *(uint8_t*)0x7fff001fedd3 = t590;
    *(uint8_t*)0x7fff001fedd2 = t591;
    *(uint8_t*)0x7fff001fedd1 = t592;
    *(uint64_t*)0x7fff001fedd0 = v8415;

    // 0x141e7d976: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t593;
    *(uint8_t*)0x7fff001fede6 = t594;
    *(uint8_t*)0x7fff001fede5 = t595;
    *(uint8_t*)0x7fff001fede4 = t596;
    *(uint8_t*)0x7fff001fede3 = t597;
    *(uint8_t*)0x7fff001fede2 = t598;
    *(uint8_t*)0x7fff001fede1 = t599;
    *(uint64_t*)0x7fff001fede0 = v8439;

    // 0x141e7d97a: mov ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t600;

    // 0x141e7d9b7: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t601;
    *(uint8_t*)0x7fff001fed3e = t602;
    *(uint8_t*)0x7fff001fed3d = t603;
    *(uint8_t*)0x7fff001fed3c = t604;
    *(uint8_t*)0x7fff001fed3b = t605;
    *(uint8_t*)0x7fff001fed3a = t606;
    *(uint8_t*)0x7fff001fed39 = t607;
    *(uint64_t*)0x7fff001fed38 = v8560;

    // 0x141e7d9d2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t608;
    *(uint8_t*)0x7fff001fedee = t609;
    *(uint8_t*)0x7fff001feded = t610;
    *(uint8_t*)0x7fff001fedec = t611;
    *(uint8_t*)0x7fff001fedeb = t612;
    *(uint8_t*)0x7fff001fedea = t613;
    *(uint8_t*)0x7fff001fede9 = t614;
    *(uint64_t*)0x7fff001fede8 = v8593;

    // 0x141e7d9dd: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t615;
    *(uint8_t*)0x7fff001fedce = t616;
    *(uint8_t*)0x7fff001fedcd = t617;
    *(uint8_t*)0x7fff001fedcc = t618;
    *(uint8_t*)0x7fff001fedcb = t619;
    *(uint8_t*)0x7fff001fedca = t620;
    *(uint8_t*)0x7fff001fedc9 = t621;
    *(uint64_t*)0x7fff001fedc8 = v8615;

    // 0x141e7d9eb: or eax, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x141e7d9ed: lea r15d, [r11 + rcx]
    *(bytes<0>*)<sym> = t622;

    // 0x141e7da01: mov dword ptr [rbp - 0xb0], esi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x141e7da07: mov ebx, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x141e7da09: and ebx, eax
    *(bytes<0>*)<sym> = t623;

    // 0x141e7da0b: and edx, eax
    *(bytes<0>*)<sym> = t624;

    // 0x141e7da10: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = t625;
    *(uint8_t*)0x7fff001fed86 = t626;
    *(uint8_t*)0x7fff001fed85 = t627;
    *(uint8_t*)0x7fff001fed84 = t628;
    *(uint32_t*)0x7fff001fed84 = v8688;

    // 0x141e7da24: mov dword ptr [rbp - 0xb4], edx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141e7da31: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t629;
    *(uint8_t*)0x7fff001fed46 = t630;
    *(uint8_t*)0x7fff001fed45 = t631;
    *(uint8_t*)0x7fff001fed44 = t632;
    *(uint8_t*)0x7fff001fed43 = t633;
    *(uint8_t*)0x7fff001fed42 = t634;
    *(uint8_t*)0x7fff001fed41 = t635;
    *(uint64_t*)0x7fff001fed40 = v8739;

    // 0x141e7da38: mov r12d, edx
    *(bytes<0>*)<sym> = t636;

    // 0x141e7da3b: and r12d, eax
    *(bytes<0>*)<sym> = t637;

    // 0x141e7da40: or edi, edx
    *(bytes<0>*)<sym> = t636;

    // 0x141e7da42: lea r10d, [rsi + rdx]
    *(bytes<0>*)<sym> = t636;

    // 0x141e7da4d: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7da56: cmp r15d, r13d
    *(bytes<0>*)<sym> = t638;

    // 0x141e7da65: lea r9d, [r11 + rcx]
    *(bytes<0>*)<sym> = t639;

    // 0x141e7da6f: sub edx, r14d
    *(bytes<0>*)<sym> = t640;

    // 0x141e7da7f: and ebx, r13d
    *(bytes<0>*)<sym> = t641;

    // 0x141e7da8d: and ecx, r13d
    *(bytes<0>*)<sym> = t642;

    // 0x141e7da90: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7da99: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e7daac: cmp ebx, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x141e7dab1: add edi, r14d
    *(bytes<0>*)<sym> = t644;

    // 0x141e7dab4: neg edi
    *(bytes<0>*)<sym> = t645;

    // 0x141e7dab6: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t646;

    // 0x141e7dac7: movzx eax, al
    *(bytes<0>*)<sym> = t647;
    *(bytes<0>*)<sym> = t648;

    // 0x141e7daf2: cmp dword ptr [rbp - 0xb0], eax
    *(bytes<0>*)<sym> = t638;

    // 0x141e7db10: add edx, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x141e7db20: and esi, edi
    *(bytes<0>*)<sym> = t650;

    // 0x141e7db22: add r10d, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x141e7db25: and r10d, edi
    *(bytes<0>*)<sym> = t652;

    // 0x141e7db28: cmp dword ptr [rbp - 0xb4], r10d
    *(bytes<0>*)<sym> = t653;

    // 0x141e7db47: mov qword ptr [r12 + rdi], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9141;

    // 0x141e7db52: add edi, ecx
    *(bytes<0>*)<sym> = t654;

    // 0x141e7db54: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t655;

    // 0x141e7db66: cmp esi, r10d
    *(bytes<0>*)<sym> = t656;

    // 0x141e7db74: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t657;
    *(uint8_t*)0x7fff001fee46 = t658;
    *(uint8_t*)0x7fff001fee45 = t659;
    *(uint8_t*)0x7fff001fee44 = t660;
    *(uint8_t*)0x7fff001fee43 = t661;
    *(uint8_t*)0x7fff001fee42 = t662;
    *(uint8_t*)0x7fff001fee41 = t663;
    *(uint64_t*)0x7fff001fee40 = v9208;

    // 0x141e7db7c: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t664;
    *(uint8_t*)0x7fff001fee4e = t665;
    *(uint8_t*)0x7fff001fee4d = t666;
    *(uint8_t*)0x7fff001fee4c = t667;
    *(uint8_t*)0x7fff001fee4b = t668;
    *(uint8_t*)0x7fff001fee4a = t669;
    *(uint8_t*)0x7fff001fee49 = t670;
    *(uint64_t*)0x7fff001fee48 = v9221;

    // 0x141e7db81: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t671;
    *(uint8_t*)0x7fff001fee76 = t672;
    *(uint8_t*)0x7fff001fee75 = t673;
    *(uint8_t*)0x7fff001fee74 = t674;
    *(uint8_t*)0x7fff001fee73 = t675;
    *(uint8_t*)0x7fff001fee72 = t676;
    *(uint8_t*)0x7fff001fee71 = t677;
    *(uint64_t*)0x7fff001fee70 = v8314;

    // 0x141e7db8a: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t678;
    *(uint8_t*)0x7fff001fee8e = t679;
    *(uint8_t*)0x7fff001fee8d = t680;
    *(uint8_t*)0x7fff001fee8c = t681;
    *(uint8_t*)0x7fff001fee8b = t682;
    *(uint8_t*)0x7fff001fee8a = t683;
    *(uint8_t*)0x7fff001fee89 = t684;
    *(uint64_t*)0x7fff001fee88 = v9245;

    // 0x141e7db96: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t685;
    *(uint8_t*)0x7fff001fee96 = t686;
    *(uint8_t*)0x7fff001fee95 = t687;
    *(uint8_t*)0x7fff001fee94 = t688;
    *(uint8_t*)0x7fff001fee93 = t689;
    *(uint8_t*)0x7fff001fee92 = t690;
    *(uint8_t*)0x7fff001fee91 = t691;
    *(uint64_t*)0x7fff001fee90 = v9258;

    // 0x141e7db9f: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t692;
    *(uint8_t*)0x7fff001feece = t693;
    *(uint8_t*)0x7fff001feecd = t694;
    *(uint8_t*)0x7fff001feecc = t695;
    *(uint8_t*)0x7fff001feecb = t696;
    *(uint8_t*)0x7fff001feeca = t697;
    *(uint8_t*)0x7fff001feec9 = t698;
    *(uint64_t*)0x7fff001feec8 = v9271;

    // 0x141e7dbbc: movzx ecx, cl
    *(bytes<0>*)<sym> = t699;
    *(bytes<0>*)<sym> = t700;

    // 0x141e7dc45: mov edi, r9d
    *(bytes<0>*)<sym> = t701;

    // 0x141e7dc48: and edi, 0x7ff
    *(bytes<0>*)<sym> = t702;

    // 0x141e7dc4e: shl edi, 3
    *(bytes<0>*)<sym> = t703;

    // 0x141e7dc51: mov ecx, r9d
    *(bytes<0>*)<sym> = t701;

    // 0x141e7dc54: and ecx, 0x7f800
    *(bytes<0>*)<sym> = t704;

    // 0x141e7dc5a: lea ebx, [rdi + rcx*8]
    *(bytes<0>*)<sym> = t705;

    // 0x141e7dc5d: lea r8d, [rdi + rcx*8]
    *(bytes<0>*)<sym> = t705;

    // 0x141e7dc61: add r8d, 0x30
    *(bytes<0>*)<sym> = t706;

    // 0x141e7dc65: and r8d, 0x3ffff8
    *(bytes<0>*)<sym> = t707;

    // 0x141e7dc6f: shr ecx, 0x13
    *(bytes<0>*)<sym> = t708;

    // 0x141e7dc72: and ecx, 0x3ff
    *(bytes<0>*)<sym> = t709;

    // 0x141e7dc7d: cmp edi, ebx
    *(bytes<0>*)<sym> = t710;

    // 0x141e7dc82: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t711;
    *(uint8_t*)0x7fff001fef2e = t712;
    *(uint8_t*)0x7fff001fef2d = t713;
    *(uint8_t*)0x7fff001fef2c = t714;
    *(uint8_t*)0x7fff001fef2b = t715;
    *(uint8_t*)0x7fff001fef2a = t716;
    *(uint8_t*)0x7fff001fef29 = t717;
    *(uint64_t*)0x7fff001fef28 = v9385;

    // 0x141e7dc8a: cmp r8d, ebx
    *(bytes<0>*)<sym> = t718;

    // 0x141e7dc8d: adc ecx, r9d
    *(bytes<0>*)<sym> = t719;

    // 0x141e7dc90: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t720;
    *(uint8_t*)0x7fff001fef36 = t721;
    *(uint8_t*)0x7fff001fef35 = t722;
    *(uint8_t*)0x7fff001fef34 = t723;
    *(uint8_t*)0x7fff001fef33 = t724;
    *(uint8_t*)0x7fff001fef32 = t725;
    *(uint8_t*)0x7fff001fef31 = t726;
    *(uint64_t*)0x7fff001fef30 = v9453;

    // 0x141e7dc98: shl ecx, 0x16
    *(bytes<0>*)<sym> = t727;

    // 0x141e7dc9b: or ecx, r8d
    *(bytes<0>*)<sym> = t728;

    // 0x141e7dccc: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t729;
    *(uint8_t*)0x7fff001fef3e = t730;
    *(uint8_t*)0x7fff001fef3d = t731;
    *(uint8_t*)0x7fff001fef3c = t732;
    *(uint8_t*)0x7fff001fef3b = t733;
    *(uint8_t*)0x7fff001fef3a = t734;
    *(uint8_t*)0x7fff001fef39 = t735;
    *(uint64_t*)0x7fff001fef38 = v9656;

    // 0x141e7dd00: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t736;
    *(uint8_t*)0x7fff001fef46 = t737;
    *(uint8_t*)0x7fff001fef45 = t738;
    *(uint8_t*)0x7fff001fef44 = t739;
    *(uint8_t*)0x7fff001fef43 = t740;
    *(uint8_t*)0x7fff001fef42 = t741;
    *(uint8_t*)0x7fff001fef41 = t742;
    *(uint64_t*)0x7fff001fef40 = v9718;

    // 0x141e7dd21: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t743;
    *(uint8_t*)0x7fff001fef96 = t744;
    *(uint8_t*)0x7fff001fef95 = t745;
    *(uint8_t*)0x7fff001fef94 = t746;
    *(uint8_t*)0x7fff001fef93 = t747;
    *(uint8_t*)0x7fff001fef92 = t748;
    *(uint8_t*)0x7fff001fef91 = t749;
    *(uint64_t*)0x7fff001fef90 = v9753;

    // 0x141e7dd52: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t750;
    *(uint8_t*)0x7fff001fef9e = t751;
    *(uint8_t*)0x7fff001fef9d = t752;
    *(uint8_t*)0x7fff001fef9c = t753;
    *(uint8_t*)0x7fff001fef9b = t754;
    *(uint8_t*)0x7fff001fef9a = t755;
    *(uint8_t*)0x7fff001fef99 = t756;
    *(uint64_t*)0x7fff001fef98 = v9818;

    // 0x141e7dda9: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t757;
    *(uint8_t*)0x7fff001fefb6 = t758;
    *(uint8_t*)0x7fff001fefb5 = t759;
    *(uint8_t*)0x7fff001fefb4 = t760;
    *(uint8_t*)0x7fff001fefb3 = t761;
    *(uint8_t*)0x7fff001fefb2 = t762;
    *(uint8_t*)0x7fff001fefb1 = t763;
    *(uint64_t*)0x7fff001fefb0 = v9942;

    // 0x141e7ddb1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9894;

    // 0x141e7ddd4: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9983;

    // 0x141e7ddf1: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10014;

    // 0x1403b2da5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x2d;
    *(uint64_t*)0x7fff001fee38 = 0x1403b2daa;

    // 0x1403b2db2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x2d;
    *(uint64_t*)0x7fff001feff8 = 0x1403b2db6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t764;
    *(uint8_t*)0x7fff001feff6 = t765;
    *(uint8_t*)0x7fff001feff5 = t766;
    *(uint8_t*)0x7fff001feff4 = t767;
    *(uint8_t*)0x7fff001feff3 = t768;
    *(uint8_t*)0x7fff001feff2 = t769;
    *(uint8_t*)0x7fff001feff1 = t770;
    *(uint64_t*)0x7fff001feff0 = v10234;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t771;
    *(uint8_t*)0x7fff001fefee = t772;
    *(uint8_t*)0x7fff001fefed = t773;
    *(uint8_t*)0x7fff001fefec = t774;
    *(uint8_t*)0x7fff001fefeb = t775;
    *(uint8_t*)0x7fff001fefea = t776;
    *(uint8_t*)0x7fff001fefe9 = t777;
    *(uint64_t*)0x7fff001fefe8 = v10242;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t778;
    *(uint8_t*)0x7fff001fefe6 = t779;
    *(uint8_t*)0x7fff001fefe5 = t780;
    *(uint8_t*)0x7fff001fefe4 = t781;
    *(uint8_t*)0x7fff001fefe3 = t782;
    *(uint8_t*)0x7fff001fefe2 = t783;
    *(uint8_t*)0x7fff001fefe1 = t784;
    *(uint64_t*)0x7fff001fefe0 = v10274;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t785;
    *(uint8_t*)0x7fff001fefde = t786;
    *(uint8_t*)0x7fff001fefdd = t787;
    *(uint8_t*)0x7fff001fefdc = t788;
    *(uint8_t*)0x7fff001fefdb = t789;
    *(uint8_t*)0x7fff001fefda = t790;
    *(uint8_t*)0x7fff001fefd9 = t791;
    *(uint64_t*)0x7fff001fefd8 = v10272;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x13517589bf250b4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x13517589bf250b50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x13517589bf250b52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x13517589bf250b54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x13517589bf250b56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x13517589bf250b58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x13517589bf250b5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x13517589bf250b5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x13517589bf250b5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x13517589bf250b60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x13517589bf250b62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x13517589bf250b64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x13517589bf250b66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x13517589bf250b68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x13517589bf250b6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x13517589bf250b6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x13517589bf250b6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x13517589bf250b70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x13517589bf250b72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x13517589bf250b74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x13517589bf250b76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x13517589bf250b78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x13517589bf250b7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x13517589bf250b7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x13517589bf250b7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x13517589bf250b80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x13517589bf250b82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x13517589bf250b84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x13517589bf250b86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x13517589bf250b88: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x13517589bf250b8a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x13517589bf250b8c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x13517589bf250b8e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x13517589bf250b90: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x13517589bf250b92: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x13517589bf250b94: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x13517589bf250b96: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x13517589bf250b98: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x13517589bf250b9a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x13517589bf250b9c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x13517589bf250b9e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;
```
