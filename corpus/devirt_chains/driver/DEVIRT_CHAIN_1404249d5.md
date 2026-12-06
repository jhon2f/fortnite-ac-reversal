# Devirtualized pseudocode — chain driver_1404249d5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404249d5` |
| seed | `0x2d64611fe1e63614` |
| insns_emulated | `4000` |
| expected_insns | `1382` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1305 |
| raw mem_writes | 6718 |
| stmts after lifting | 3065 |
| constant-only writes before fold | 1449 |
| constant-only writes after fold  | 1449 |
| byte-stores coalesced | 168 |
| stmts killed by DCE | 806 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259c2
```

## CSE common sub-expressions

```
    t1 = (v3145 + v3294)
    t2 = (v3147 + v3317)
    t3 = (v3931 & v3933)
    t4 = -(v3942)
    t5 = (v3944 & v3933)
    t6 = -(v3929)
    t7 = (v3971 & v3933)
    t8 = (v3963 + v3982)
    t9 = (v4007 & v3933)
   t10 = zext<?>(v4027)
   t11 = zext<?>(v4030)
   t12 = zext<?>(v4039)
   t13 = (v4061 >> 0x23)
   t14 = (v4095 & v3933)
   t15 = concat(0x0, (((~(v4113) & ~(v4117)) == 1) ? 0x1 : 0x0))
   t16 = (v4087 - v3982)
   t17 = (v4181 & v3933)
   t18 = zext<?>(v4198)
   t19 = zext<?>(v4215)
   t20 = (v4138 + v4232)
   t21 = (v4234 & v3933)
   t22 = zext<?>(v4259)
   t23 = zext<?>(v4268)
   t24 = zext<?>(v4276)
   t25 = zext<?>(v4292)
   t26 = zext<?>(v4309)
   t27 = zext<?>(v4318)
   t28 = zext<?>(v4335)
   t29 = (v4224 << 0x23)
   t30 = (v4355 | v4183)
   t31 = zext<?>(v4371)
   t32 = zext<?>(v4379)
   t33 = concat(extract<63:8>(v4387), (extract<7:0>(v4379) & extract<7:0>(v4276)))
   t34 = (v4398 ^ v4396)
   t35 = (v4400 * v4396)
   t36 = (v4411 >> 0x3c)
   t37 = (v4420 >> 0x20)
   t38 = (v4422 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t39 = concat(extract<63:8>(v4387), ((extract<7:0>(v4379) & extract<7:0>(v4276)) ^ extract<7:0>(v4276)))
   t40 = (v4429 ^ v4407)
   t41 = (v4443 * v4396)
   t42 = (v4456 ^ v4454)
   t43 = (v4458 * v4454)
   t44 = (v4469 >> 0x3c)
   t45 = (v4478 >> 0x20)
   t46 = (v4480 >> (zext<64>(extract<7:0>(v4471)) & 0x3f))
   t47 = (v4487 ^ v4465)
   t48 = (v4494 * v4454)
   t49 = (v4501 ^ v4450)
   t50 = (v4512 ^ v4505)
   t51 = (v4523 ^ v4521)
   t52 = (v4525 * v4521)
   t53 = (v4536 >> 0x3c)
   t54 = (v4545 >> 0x20)
   t55 = (v4547 >> (zext<64>(extract<7:0>(v4538)) & 0x3f))
   t56 = (v4554 ^ v4532)
   t57 = (v4561 * v4521)
   t58 = (v4568 ^ v4450)
   t59 = (v4579 ^ v4572)
   t60 = (v4362 ^ v4588)
   t61 = (v4590 * v4588)
   t62 = (v4601 >> 0x3c)
   t63 = (v4610 >> 0x20)
   t64 = (v4612 >> (zext<64>(extract<7:0>(v4603)) & 0x3f))
   t65 = (v4581 | v4514)
   t66 = (v4619 ^ v4597)
   t67 = (v4633 * v4588)
   t68 = (v4640 ^ v4450)
   t69 = (v4651 ^ v4644)
   t70 = (v4653 | v4626)
   t71 = concat(extract<63:8>(v4387), ~(((extract<7:0>(v4379) & extract<7:0>(v4276)) ^ extract<7:0>(v4276))))
   t72 = concat(extract<63:8>(v4660), ((v4665 == 0) ? 0x1 : 0x0))
   t73 = concat(extract<63:8>(v4660), (((v4665 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4379) & extract<7:0>(v4276)) ^ extract<7:0>(v4276)))))
   t74 = concat(extract<63:8>(v4380), (extract<7:0>(v4379) & (((v4665 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4379) & extract<7:0>(v4276)) ^ extract<7:0>(v4276))))))
   t75 = concat(extract<63:8>(v4380), ((extract<7:0>(v4379) & (((v4665 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4379) & extract<7:0>(v4276)) ^ extract<7:0>(v4276))))) ^ (((v4665 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4379) & extract<7:0>(v4276)) ^ extract<7:0>(v4276))))))
   t76 = zext<?>(v4693)
   t77 = zext<?>(v4698)
   t78 = zext<?>(v4707)
   t79 = zext<?>(v4716)
   t80 = zext<?>(v4755)
   t81 = zext<?>(v4758)
   t82 = zext<?>(v4776)
   t83 = zext<?>(v4779)
   t84 = zext<?>(v4790)
   t85 = zext<?>(v4798)
   t86 = zext<?>(v4862)
   t87 = zext<?>(v4870)
   t88 = zext<?>(v4879)
   t89 = concat(0x0, (((~(v4893) & ~(v4897)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v4901)
   t91 = zext<?>(v4910)
   t92 = zext<?>(v4918)
   t93 = zext<?>(v4927)
   t94 = zext<?>(v5551)
   t95 = (v5511 * v5552)
   t96 = (v5541 + v5570)
   t97 = concat(0x0, v5567)
   t98 = zext<?>(v6168)
   t99 = (v5709 * v6169)
  t100 = (v6183 + v6171)
  t101 = (v6199 + v6191)
  t102 = (v6266 * v6169)
  t103 = (v6303 + v6299)
  t104 = (v6319 + v6311)
  t105 = (v6386 * v6169)
  t106 = (v6422 + v6394)
  t107 = (v6438 + v6430)
  t108 = (v6578 ^ v6574)
  t109 = (v6580 * v6574)
  t110 = (v6591 >> 0x3c)
  t111 = (v6600 >> 0x20)
  t112 = (v6602 >> (zext<64>(extract<7:0>(v6593)) & 0x3f))
  t113 = (v6609 ^ v6587)
  t114 = (v6626 * v6574)
  t115 = (v6639 ^ v6637)
  t116 = (v6643 * v6637)
  t117 = (v6654 >> 0x3c)
  t118 = (v6663 >> 0x20)
  t119 = (v6665 >> (zext<64>(extract<7:0>(v6656)) & 0x3f))
  t120 = (v6672 ^ v6650)
  t121 = (v6679 * v6637)
  t122 = (v6686 ^ v6633)
  t123 = (v6764 ^ v6757)
  t124 = concat(0x0, ((v6778 == 1) ? 0x1 : 0x0))
  t125 = (v6808 ^ v6806)
  t126 = (v6810 * v6806)
  t127 = (v6821 >> 0x3c)
  t128 = (v6830 >> 0x20)
  t129 = (v6832 >> (zext<64>(extract<7:0>(v6823)) & 0x3f))
  t130 = (v6839 ^ v6817)
  t131 = (v6846 * v6806)
  t132 = (v6853 ^ v6633)
  t133 = (v6864 ^ v6857)
  t134 = concat(extract<63:8>(v6736), ((v6871 == 1) ? 0x1 : 0x0))
  t135 = (v6892 ^ v6890)
  t136 = (v6894 * v6890)
  t137 = (v6905 >> 0x3c)
  t138 = (v6914 >> 0x20)
  t139 = (v6916 >> (zext<64>(extract<7:0>(v6907)) & 0x3f))
  t140 = (v6923 ^ v6901)
  t141 = (v6930 * v6890)
  t142 = zext<?>(v6941)
  t143 = concat(extract<63:8>(v6942), (((v6871 == 1) ? 0x1 : 0x0) & ((v6778 == 1) ? 0x1 : 0x0)))
  t144 = (v6937 ^ v6633)
  t145 = (v6958 ^ v6951)
  t146 = concat(0x0, ((v6972 == 1) ? 0x1 : 0x0))
  t147 = zext<?>(v6987)
  t148 = (v6999 ^ v6997)
  t149 = (v7001 * v6997)
  t150 = (v7012 >> 0x3c)
  t151 = (v7021 >> 0x20)
  t152 = (v7023 >> (zext<64>(extract<7:0>(v7014)) & 0x3f))
  t153 = (v7030 ^ v7008)
  t154 = (v7037 * v6997)
  t155 = (v7044 ^ v6633)
  t156 = (v7048 - v6753)
  t157 = (v7063 + v7055)
  t158 = zext<?>(v7074)
  t159 = zext<?>(v7077)
  t160 = (v7065 * v7078)
  t161 = (v7096 + v6753)
  t162 = (v7232 - v7142)
  t163 = (v7142 + v7242)
  t164 = (v7259 - v7257)
  t165 = (v7257 + v2889)
  t166 = (v7558 - v7142)
  t167 = (v7565 - v7242)
  t168 = (v7589 + v7581)
  t169 = concat(0x0, (0x1 & v5567))
  t170 = zext<?>(v7666)
  t171 = (v7657 * v7667)
  t172 = (v7686 + v7649)
  t173 = (v7783 * v7737)
  t174 = -(v7798)
  t175 = (v7848 - v7798)
  t176 = (v7838 + v7860)
  t177 = (v7850 - v7860)
  t178 = (v7872 * v7891)
  t179 = (v7898 + v7864)
  t180 = (v7934 & v7936)
  t181 = (v7938 + v7938)
  t182 = (v7953 + v7936)
  t183 = (v7955 - v7945)
  t184 = (v7973 & v7975)
  t185 = (v7963 & v7975)
  t186 = (v7991 >> 0x23)
  t187 = (v7936 >> 0x22)
  t188 = zext<?>(v8007)
  t189 = zext<?>(v8023)
  t190 = (v7965 & v7975)
  t191 = zext<?>(v8047)
  t192 = zext<?>(v8056)
  t193 = (v8057 << 0x23)
  t194 = (v8065 | v8032)
  t195 = (v8079 - v8072)
  t196 = (v8089 * v8081)
  t197 = (v8095 - v8072)
  t198 = (v8097 - v8091)
  t199 = (v8124 - v8091)
  t200 = (v8091 + v8072)
  t201 = (v8134 + v8142)
  t202 = (v8126 - v8142)
  t203 = (v8154 * v7902)
  t204 = (v8162 + v8146)
  t205 = (v8204 & 0xffffffffffffff00)
  t206 = (v8213 | v8206)
  t207 = (v8224 * v8215)
  t208 = (v8215 - v8202)
  t209 = (v8226 - v8202)
  t210 = (v8242 - v8238)
  t211 = (v8264 + v8202)
  t212 = (v8202 * v8222)
  t213 = (v8274 - v8264)
  t214 = -(v8264)
  t215 = (v8317 * v8325)
  t216 = (v8327 + v8309)
  t217 = (v8350 | v6773)
  t218 = (v7858 | v8325)
  t219 = (v8352 | v6866)
  t220 = concat(0x0, ((v8400 == 0) ? 0x1 : 0x0))
  t221 = (v8431 * v8453)
  t222 = (v8471 + v3357)
  t223 = zext<?>(v8568)
  t224 = zext<?>(v8578)
  t225 = (v8593 * v7776)
  t226 = zext<?>(v8616)
  t227 = zext<?>(v8621)
  t228 = zext<?>(v8629)
  t229 = (v8655 >> 0x1b)
  t230 = zext<?>(v8666)
  t231 = zext<?>(v8669)
  t232 = zext<?>(v8677)
  t233 = zext<?>(v8680)
  t234 = concat(0x0, (((~(v8714) & ~(v8718)) == 1) ? 0x1 : 0x0))
  t235 = zext<?>(v8732)
  t236 = zext<?>(v8748)
  t237 = zext<?>(v8757)
  t238 = (v8749 << 0x1b)
  t239 = (v8779 >> 0x36)
  t240 = zext<?>(v8797)
  t241 = concat(0x0, (((~(v8869) & ~(v8873)) == 1) ? 0x1 : 0x0))
  t242 = zext<?>(v8944)
  t243 = zext<?>(v8953)
  t244 = concat(0x0, ((v8974 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v8978)
  t246 = zext<?>(v8986)
  t247 = zext<?>(v8994)
  t248 = zext<?>(v9003)
  t249 = zext<?>(v9020)
  t250 = (v9029 & v8772)
  t251 = (v9021 << 0x36)
  t252 = (v9047 - v8612)
  t253 = (v9055 + v9038)
  t254 = (v9079 - v8612)
  t255 = (v9071 + v9091)
  t256 = (v9081 - v9091)
  t257 = (v9103 * v9111)
  t258 = (v9113 + v9095)
  t259 = (v9161 - v9154)
  t260 = (v9171 + v9163)
  t261 = (v9181 << 0x23)
  t262 = (v9173 + v9183)
  t263 = (v9198 * v9190)
  t264 = (v9214 + v9200)
  t265 = (v9146 - v9232)
  t266 = (v9246 * v7078)
  t267 = (v9254 - v9262)
  t268 = (v9266 * v8435)
  t269 = (v9232 + v9140)
  t270 = (v9278 + v9262)
  t271 = (v9286 + v9274)
  t272 = (v9313 - v3374)
  t273 = (v9323 + v9315)
  t274 = (v9337 | v7758)
  t275 = (v9325 * v9351)
  t276 = (v9358 + v3413)
  t277 = (v9393 + v9391)
  t278 = (v9405 * v9395)
  t279 = (v9383 - v9407)
  t280 = (v9411 + v9391)
  t281 = (v9395 - v9407)
  t282 = (v9407 + v5017)
  t283 = (v9427 - v9443)
  t284 = (v9435 + v9443)
  t285 = (v9447 * v9111)
  t286 = (v9455 + v9463)
  t287 = (v9486 * v8453)
  t288 = (v9492 + v9488)
  t289 = (v9494 * v3067)
  t290 = (v9517 * v9351)
  t291 = (v9519 + v8072)
  t292 = (v9551 - v9544)
  t293 = (v9561 + v9553)
  t294 = (v9563 * v9351)
  t295 = (v9577 + v9571)
  t296 = zext<?>(v9644)
  t297 = concat(extract<63:8>(v9645), (((v6972 == 1) ? 0x1 : 0x0) & ((v6871 == 1) ? 0x1 : 0x0)))
  t298 = zext<?>(v9655)
  t299 = zext<?>(v9660)
  t300 = concat(extract<63:8>(v9656), 0x0)
  t301 = (v9704 | v8359)
  t302 = (v9745 * v9628)
  t303 = extract<127:64>((zext<?>(v9745) * 0x6cb8d7db1b7a53be))
  t304 = (v9754 + v5415)
  t305 = ((v9763 + v5434) + zext<?>(v9773))
  t306 = zext<?>(v9822)
  t307 = zext<?>(v9830)
  t308 = (v9831 | v9111)
  t309 = (v9838 * v9849)
  t310 = (v9888 * v7078)
  t311 = (v9882 - v9896)
  t312 = (v9908 + v9900)
  t313 = (v9900 - v9918)
  t314 = (v9922 + v9930)
  t315 = (v9949 * v9942)
  t316 = (v9957 + v9951)
  t317 = (v9998 + v9990)
  t318 = (v10012 + v9930)
  t319 = (v10020 * v9940)
  t320 = (v10032 + v9896)
  t321 = (v10040 + v9918)
  t322 = (v10064 + v10028)
  t323 = (v10072 + v7716)
  t324 = (v10088 + v10080)
  t325 = zext<?>(v10178)
  t326 = (v10265 * v10263)
  t327 = (v10271 >> 0x20)
  t328 = (v10280 >> 0x3c)
  t329 = (v10273 >> (zext<64>(extract<7:0>(v10282)) & 0x3f))
  t330 = (v10289 ^ v10267)
  t331 = (v10298 * v10263)
  t332 = (v10305 ^ v10259)
  t333 = (v10261 << 0x30)
  t334 = (v10316 | v10154)
  t335 = (v10330 * v10309)
  t336 = -(v10332)
  t337 = (v10348 * v10309)
  t338 = (v10354 ^ v10259)
  t339 = (v10356 ^ v10350)
  t340 = (v10370 * v10309)
  t341 = (v10376 - v10372)
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2050)
  t350 = extract<55:48>(v2050)
  t351 = extract<47:40>(v2050)
  t352 = extract<39:32>(v2050)
  t353 = extract<31:24>(v2050)
  t354 = extract<23:16>(v2050)
  t355 = extract<15:8>(v2050)
  t356 = extract<63:56>(v2054)
  t357 = extract<55:48>(v2054)
  t358 = extract<47:40>(v2054)
  t359 = extract<39:32>(v2054)
  t360 = extract<31:24>(v2054)
  t361 = extract<23:16>(v2054)
  t362 = extract<15:8>(v2054)
  t363 = extract<63:56>(v2058)
  t364 = extract<55:48>(v2058)
  t365 = extract<47:40>(v2058)
  t366 = extract<39:32>(v2058)
  t367 = extract<31:24>(v2058)
  t368 = extract<23:16>(v2058)
  t369 = extract<15:8>(v2058)
  t370 = extract<63:56>(v2056)
  t371 = extract<55:48>(v2056)
  t372 = extract<47:40>(v2056)
  t373 = extract<39:32>(v2056)
  t374 = extract<31:24>(v2056)
  t375 = extract<23:16>(v2056)
  t376 = extract<15:8>(v2056)
  t377 = extract<63:56>(v2051)
  t378 = extract<55:48>(v2051)
  t379 = extract<47:40>(v2051)
  t380 = extract<39:32>(v2051)
  t381 = extract<31:24>(v2051)
  t382 = extract<23:16>(v2051)
  t383 = extract<15:8>(v2051)
  t384 = extract<63:56>(v2053)
  t385 = extract<55:48>(v2053)
  t386 = extract<47:40>(v2053)
  t387 = extract<39:32>(v2053)
  t388 = extract<31:24>(v2053)
  t389 = extract<23:16>(v2053)
  t390 = extract<15:8>(v2053)
  t391 = extract<63:56>(v2055)
  t392 = extract<55:48>(v2055)
  t393 = extract<47:40>(v2055)
  t394 = extract<39:32>(v2055)
  t395 = extract<31:24>(v2055)
  t396 = extract<23:16>(v2055)
  t397 = extract<15:8>(v2055)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v2403)
  t406 = extract<55:48>(v2403)
  t407 = extract<47:40>(v2403)
  t408 = extract<39:32>(v2403)
  t409 = extract<31:24>(v2403)
  t410 = extract<23:16>(v2403)
  t411 = extract<15:8>(v2403)
  t412 = extract<63:56>(v2059)
  t413 = extract<55:48>(v2059)
  t414 = extract<47:40>(v2059)
  t415 = extract<39:32>(v2059)
  t416 = extract<31:24>(v2059)
  t417 = extract<23:16>(v2059)
  t418 = extract<15:8>(v2059)
  t419 = extract<63:56>(v2049)
  t420 = extract<55:48>(v2049)
  t421 = extract<47:40>(v2049)
  t422 = extract<39:32>(v2049)
  t423 = extract<31:24>(v2049)
  t424 = extract<23:16>(v2049)
  t425 = extract<15:8>(v2049)
  t426 = extract<63:56>(v2987)
  t427 = extract<55:48>(v2987)
  t428 = extract<47:40>(v2987)
  t429 = extract<39:32>(v2987)
  t430 = extract<31:24>(v2987)
  t431 = extract<23:16>(v2987)
  t432 = extract<15:8>(v2987)
  t433 = extract<63:56>(v3000)
  t434 = extract<55:48>(v3000)
  t435 = extract<47:40>(v3000)
  t436 = extract<39:32>(v3000)
  t437 = extract<31:24>(v3000)
  t438 = extract<23:16>(v3000)
  t439 = extract<15:8>(v3000)
  t440 = extract<63:56>(v3013)
  t441 = extract<55:48>(v3013)
  t442 = extract<47:40>(v3013)
  t443 = extract<39:32>(v3013)
  t444 = extract<31:24>(v3013)
  t445 = extract<23:16>(v3013)
  t446 = extract<15:8>(v3013)
  t447 = extract<63:56>(v3026)
  t448 = extract<55:48>(v3026)
  t449 = extract<47:40>(v3026)
  t450 = extract<39:32>(v3026)
  t451 = extract<31:24>(v3026)
  t452 = extract<23:16>(v3026)
  t453 = extract<15:8>(v3026)
  t454 = extract<63:56>(v3054)
  t455 = extract<55:48>(v3054)
  t456 = extract<47:40>(v3054)
  t457 = extract<39:32>(v3054)
  t458 = extract<31:24>(v3054)
  t459 = extract<23:16>(v3054)
  t460 = extract<15:8>(v3054)
  t461 = extract<63:56>(v3067)
  t462 = extract<55:48>(v3067)
  t463 = extract<47:40>(v3067)
  t464 = extract<39:32>(v3067)
  t465 = extract<31:24>(v3067)
  t466 = extract<23:16>(v3067)
  t467 = extract<15:8>(v3067)
  t468 = extract<63:56>(v3080)
  t469 = extract<55:48>(v3080)
  t470 = extract<47:40>(v3080)
  t471 = extract<39:32>(v3080)
  t472 = extract<31:24>(v3080)
  t473 = extract<23:16>(v3080)
  t474 = extract<15:8>(v3080)
  t475 = extract<63:56>(v3093)
  t476 = extract<55:48>(v3093)
  t477 = extract<47:40>(v3093)
  t478 = extract<39:32>(v3093)
  t479 = extract<31:24>(v3093)
  t480 = extract<23:16>(v3093)
  t481 = extract<15:8>(v3093)
  t482 = extract<63:56>(v3132)
  t483 = extract<55:48>(v3132)
  t484 = extract<47:40>(v3132)
  t485 = extract<39:32>(v3132)
  t486 = extract<31:24>(v3132)
  t487 = extract<23:16>(v3132)
  t488 = extract<15:8>(v3132)
  t489 = extract<63:56>(v3298)
  t490 = extract<55:48>(v3298)
  t491 = extract<47:40>(v3298)
  t492 = extract<39:32>(v3298)
  t493 = extract<31:24>(v3298)
  t494 = extract<23:16>(v3298)
  t495 = extract<15:8>(v3298)
  t496 = extract<63:56>(v3336)
  t497 = extract<55:48>(v3336)
  t498 = extract<47:40>(v3336)
  t499 = extract<39:32>(v3336)
  t500 = extract<31:24>(v3336)
  t501 = extract<23:16>(v3336)
  t502 = extract<15:8>(v3336)
  t503 = extract<63:56>(v4009)
  t504 = extract<55:48>(v4009)
  t505 = extract<47:40>(v4009)
  t506 = extract<39:32>(v4009)
  t507 = extract<31:24>(v4009)
  t508 = extract<23:16>(v4009)
  t509 = extract<15:8>(v4009)
  t510 = extract<31:0>(v3999)
  t511 = (v4027 - 0xd089b0ee)
  t512 = (v4030 + 0xffffecb0)
  t513 = extract<63:56>(v4040)
  t514 = extract<55:48>(v4040)
  t515 = extract<47:40>(v4040)
  t516 = extract<39:32>(v4040)
  t517 = extract<31:24>(v4039)
  t518 = extract<23:16>(v4039)
  t519 = extract<15:8>(v4039)
  t520 = (v3935 - v4097)
  t521 = (v4183 - v4097)
  t522 = ((extract<31:0>(v4119) + extract<31:0>(v4063)) + zext<?>(v4192))
  t523 = (v4198 + 0xffffffff)
  t524 = (v4242 - v4232)
  t525 = (v4215 + zext<?>(v4251))
  t526 = (v4259 >> 0x1c)
  t527 = (v4268 & 0x1)
  t528 = zext<?>(v4286)
  t529 = (v3952 - 0x1)
  t530 = ((v4292 + 0xffffffff) + zext<?>(v4303))
  t531 = (v4309 - extract<31:0>(v4063))
  t532 = (v4009 - v3992)
  t533 = (v4318 + zext<?>(v4329))
  t534 = extract<63:56>(v4336)
  t535 = extract<55:48>(v4336)
  t536 = extract<47:40>(v4336)
  t537 = extract<39:32>(v4336)
  t538 = extract<31:24>(v4335)
  t539 = extract<23:16>(v4335)
  t540 = extract<15:8>(v4335)
  t541 = (v4335 >> 0x1c)
  t542 = (v4371 & 0x1)
  t543 = ((extract<7:0>(v4379) & (((v4665 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4379) & extract<7:0>(v4276)) ^ extract<7:0>(v4276))))) ^ (((v4665 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v4379) & extract<7:0>(v4276)) ^ extract<7:0>(v4276)))))
  t544 = zext<?>(v4692)
  t545 = (v4039 * v4693)
  t546 = (0xd089b0ee + v4698)
  t547 = (v4707 + 0x1350)
  t548 = extract<15:8>(v4716)
  t549 = extract<15:0>(v4716)
  t550 = extract<31:0>((0x4 + v3999))
  t551 = (v4755 * v4693)
  t552 = extract<63:56>(v4703)
  t553 = extract<55:48>(v4703)
  t554 = extract<47:40>(v4703)
  t555 = extract<39:32>(v4703)
  t556 = extract<31:24>(v4693)
  t557 = extract<23:16>(v4693)
  t558 = extract<15:8>(v4693)
  t559 = extract<31:0>((0x7fe + v4759))
  t560 = (v4758 + 0x7fc)
  t561 = (v4779 & 0x7ff)
  t562 = (v4776 & 0x7ff)
  t563 = (extract<31:0>(v3999) >> 0xb)
  t564 = (v4862 + 0x7e1)
  t565 = (v4870 * v4693)
  t566 = (extract<15:0>(v4790) - extract<15:0>(v4798))
  t567 = (extract<31:0>(v4899) + v4879)
  t568 = (v4901 << 0xb)
  t569 = (v4798 + v4910)
  t570 = (v4918 + 0xfffff800)
  t571 = extract<15:8>(v4927)
  t572 = extract<15:0>(v4927)
  t573 = extract<63:56>(v4994)
  t574 = extract<55:48>(v4994)
  t575 = extract<47:40>(v4994)
  t576 = extract<39:32>(v4994)
  t577 = extract<31:24>(v4994)
  t578 = extract<23:16>(v4994)
  t579 = extract<15:8>(v4994)
  t580 = (extract<31:0>(v5549) >> 0x1f)
  t581 = extract<63:56>(v5552)
  t582 = extract<55:48>(v5552)
  t583 = extract<47:40>(v5552)
  t584 = extract<39:32>(v5552)
  t585 = extract<31:24>(v5551)
  t586 = extract<23:16>(v5551)
  t587 = extract<15:8>(v5551)
  t588 = zext<?>(v5567)
  t589 = extract<63:56>(v6201)
  t590 = extract<55:48>(v6201)
  t591 = extract<47:40>(v6201)
  t592 = extract<39:32>(v6201)
  t593 = extract<31:24>(v6201)
  t594 = extract<23:16>(v6201)
  t595 = extract<15:8>(v6201)
  t596 = extract<63:56>(v6321)
  t597 = extract<55:48>(v6321)
  t598 = extract<47:40>(v6321)
  t599 = extract<39:32>(v6321)
  t600 = extract<31:24>(v6321)
  t601 = extract<23:16>(v6321)
  t602 = extract<15:8>(v6321)
  t603 = extract<63:56>(v6694)
  t604 = extract<55:48>(v6694)
  t605 = extract<47:40>(v6694)
  t606 = extract<39:32>(v6694)
  t607 = extract<31:24>(v6694)
  t608 = extract<23:16>(v6694)
  t609 = extract<15:8>(v6694)
  t610 = extract<63:56>(v6721)
  t611 = extract<55:48>(v6721)
  t612 = extract<47:40>(v6721)
  t613 = extract<39:32>(v6721)
  t614 = extract<31:24>(v6721)
  t615 = extract<23:16>(v6721)
  t616 = extract<15:8>(v6721)
  t617 = extract<63:56>(v6736)
  t618 = extract<55:48>(v6736)
  t619 = extract<47:40>(v6736)
  t620 = extract<39:32>(v6736)
  t621 = extract<31:24>(v6736)
  t622 = extract<23:16>(v6736)
  t623 = extract<15:8>(v6736)
  t624 = extract<63:56>(v6773)
  t625 = extract<55:48>(v6773)
  t626 = extract<47:40>(v6773)
  t627 = extract<39:32>(v6773)
  t628 = extract<31:24>(v6773)
  t629 = extract<23:16>(v6773)
  t630 = extract<15:8>(v6773)
  t631 = extract<63:56>(v6866)
  t632 = extract<55:48>(v6866)
  t633 = extract<47:40>(v6866)
  t634 = extract<39:32>(v6866)
  t635 = extract<31:24>(v6866)
  t636 = extract<23:16>(v6866)
  t637 = extract<15:8>(v6866)
  t638 = ((v6871 == 1) ? 0x1 : 0x0)
  t639 = extract<31:0>(v6884)
  t640 = extract<63:56>(v6967)
  t641 = extract<55:48>(v6967)
  t642 = extract<47:40>(v6967)
  t643 = extract<39:32>(v6967)
  t644 = extract<31:24>(v6967)
  t645 = extract<23:16>(v6967)
  t646 = extract<15:8>(v6967)
  t647 = extract<31:0>(v6985)
  t648 = ((v6972 == 1) ? 0x1 : 0x0)
  t649 = (((v6871 == 1) ? 0x1 : 0x0) & ((v6778 == 1) ? 0x1 : 0x0))
  t650 = zext<?>(v7073)
  t651 = (v7074 & v6987)
  t652 = extract<63:56>(v7078)
  t653 = extract<55:48>(v7078)
  t654 = extract<47:40>(v7078)
  t655 = extract<39:32>(v7078)
  t656 = extract<31:24>(v7077)
  t657 = extract<23:16>(v7077)
  t658 = extract<15:8>(v7077)
  t659 = (0x1 & v5567)
  t660 = zext<?>(v7665)
  t661 = extract<63:56>(v7667)
  t662 = extract<55:48>(v7667)
  t663 = extract<47:40>(v7667)
  t664 = extract<39:32>(v7667)
  t665 = extract<31:24>(v7666)
  t666 = extract<23:16>(v7666)
  t667 = extract<15:8>(v7666)
  t668 = extract<63:56>(v7716)
  t669 = extract<55:48>(v7716)
  t670 = extract<47:40>(v7716)
  t671 = extract<39:32>(v7716)
  t672 = extract<31:24>(v7716)
  t673 = extract<23:16>(v7716)
  t674 = extract<15:8>(v7716)
  t675 = extract<63:56>(v7758)
  t676 = extract<55:48>(v7758)
  t677 = extract<47:40>(v7758)
  t678 = extract<39:32>(v7758)
  t679 = extract<63:56>(v7776)
  t680 = extract<55:48>(v7776)
  t681 = extract<47:40>(v7776)
  t682 = extract<39:32>(v7776)
  t683 = extract<63:56>(v7891)
  t684 = extract<55:48>(v7891)
  t685 = extract<47:40>(v7891)
  t686 = extract<39:32>(v7891)
  t687 = extract<63:56>(v7915)
  t688 = extract<55:48>(v7915)
  t689 = extract<47:40>(v7915)
  t690 = extract<39:32>(v7915)
  t691 = extract<31:24>(v7915)
  t692 = extract<23:16>(v7915)
  t693 = extract<15:8>(v7915)
  t694 = (extract<31:0>(v8000) & 0xf171fc5)
  t695 = (v7984 - v7977)
  t696 = (extract<31:0>(v7993) + zext<?>(v8017))
  t697 = (v7984 - v8032)
  t698 = (v8023 - (v8007 + zext<?>(v8041)))
  t699 = (v8047 + 0x78b8fe2)
  t700 = extract<63:56>(v8097)
  t701 = extract<55:48>(v8097)
  t702 = extract<47:40>(v8097)
  t703 = extract<39:32>(v8097)
  t704 = extract<31:24>(v8097)
  t705 = extract<23:16>(v8097)
  t706 = extract<15:8>(v8097)
  t707 = extract<63:56>(v8166)
  t708 = extract<55:48>(v8166)
  t709 = extract<47:40>(v8166)
  t710 = extract<39:32>(v8166)
  t711 = extract<31:24>(v8166)
  t712 = extract<23:16>(v8166)
  t713 = extract<15:8>(v8166)
  t714 = extract<63:56>(v8331)
  t715 = extract<55:48>(v8331)
  t716 = extract<47:40>(v8331)
  t717 = extract<39:32>(v8331)
  t718 = extract<31:24>(v8331)
  t719 = extract<23:16>(v8331)
  t720 = extract<15:8>(v8331)
  t721 = extract<63:56>(v8359)
  t722 = extract<55:48>(v8359)
  t723 = extract<47:40>(v8359)
  t724 = extract<39:32>(v8359)
  t725 = extract<31:24>(v8359)
  t726 = extract<23:16>(v8359)
  t727 = extract<15:8>(v8359)
  t728 = extract<63:56>(v8377)
  t729 = extract<55:48>(v8377)
  t730 = extract<47:40>(v8377)
  t731 = extract<39:32>(v8377)
  t732 = extract<31:24>(v8377)
  t733 = extract<23:16>(v8377)
  t734 = extract<15:8>(v8377)
  t735 = extract<63:56>(v8435)
  t736 = extract<55:48>(v8435)
  t737 = extract<47:40>(v8435)
  t738 = extract<39:32>(v8435)
  t739 = extract<31:24>(v8435)
  t740 = extract<23:16>(v8435)
  t741 = extract<15:8>(v8435)
  t742 = extract<63:56>(v8453)
  t743 = extract<55:48>(v8453)
  t744 = extract<47:40>(v8453)
  t745 = extract<39:32>(v8453)
  t746 = extract<31:24>(v8453)
  t747 = extract<23:16>(v8453)
  t748 = extract<15:8>(v8453)
  t749 = extract<63:56>(v8475)
  t750 = extract<55:48>(v8475)
  t751 = extract<47:40>(v8475)
  t752 = extract<39:32>(v8475)
  t753 = extract<31:24>(v8475)
  t754 = extract<23:16>(v8475)
  t755 = extract<15:8>(v8475)
  t756 = extract<31:0>(v8566)
  t757 = extract<63:56>(v8593)
  t758 = extract<55:48>(v8593)
  t759 = extract<47:40>(v8593)
  t760 = extract<39:32>(v8593)
  t761 = extract<31:24>(v8593)
  t762 = extract<23:16>(v8593)
  t763 = extract<15:8>(v8593)
  t764 = (v8616 & 0x7ffffff)
  t765 = (v8578 & 0x7ffffff)
  t766 = extract<31:0>(v8659)
  t767 = (v8666 & 0x7ffffff)
  t768 = -(v8629)
  t769 = (v8677 & 0x7ffffff)
  t770 = -(extract<31:0>(v8720))
  t771 = (0x7ffffff & v8748)
  t772 = extract<31:0>(v8781)
  t773 = (v8757 - v8732)
  t774 = extract<63:56>(v8877)
  t775 = extract<55:48>(v8877)
  t776 = extract<47:40>(v8877)
  t777 = extract<39:32>(v8877)
  t778 = extract<31:24>(v8877)
  t779 = extract<23:16>(v8877)
  t780 = extract<15:8>(v8877)
  t781 = extract<63:56>(v8890)
  t782 = extract<55:48>(v8890)
  t783 = extract<47:40>(v8890)
  t784 = extract<39:32>(v8890)
  t785 = extract<31:24>(v8890)
  t786 = extract<23:16>(v8890)
  t787 = extract<15:8>(v8890)
  t788 = extract<63:56>(v8903)
  t789 = extract<55:48>(v8903)
  t790 = extract<47:40>(v8903)
  t791 = extract<39:32>(v8903)
  t792 = extract<31:24>(v8903)
  t793 = extract<23:16>(v8903)
  t794 = extract<15:8>(v8903)
  t795 = extract<63:56>(v8916)
  t796 = extract<55:48>(v8916)
  t797 = extract<47:40>(v8916)
  t798 = extract<39:32>(v8916)
  t799 = extract<31:24>(v8916)
  t800 = extract<23:16>(v8916)
  t801 = extract<15:8>(v8916)
  t802 = extract<63:56>(v8929)
  t803 = extract<55:48>(v8929)
  t804 = extract<47:40>(v8929)
  t805 = extract<39:32>(v8929)
  t806 = extract<31:24>(v8929)
  t807 = extract<23:16>(v8929)
  t808 = extract<15:8>(v8929)
  t809 = (v8680 + extract<31:0>(v8720))
  t810 = -(v8944)
  t811 = (v8953 & 0x7ffffff)
  t812 = (extract<31:0>(v8976) & extract<31:0>(v8720))
  t813 = (v8978 | extract<31:0>(v8942))
  t814 = (v8986 + v8797)
  t815 = (v9003 - v8994)
  t816 = extract<63:56>(v9117)
  t817 = extract<55:48>(v9117)
  t818 = extract<47:40>(v9117)
  t819 = extract<39:32>(v9117)
  t820 = extract<31:24>(v9117)
  t821 = extract<23:16>(v9117)
  t822 = extract<15:8>(v9117)
  t823 = extract<63:56>(v9294)
  t824 = extract<55:48>(v9294)
  t825 = extract<47:40>(v9294)
  t826 = extract<39:32>(v9294)
  t827 = extract<31:24>(v9294)
  t828 = extract<23:16>(v9294)
  t829 = extract<15:8>(v9294)
  t830 = extract<63:56>(v9362)
  t831 = extract<55:48>(v9362)
  t832 = extract<47:40>(v9362)
  t833 = extract<39:32>(v9362)
  t834 = extract<31:24>(v9362)
  t835 = extract<23:16>(v9362)
  t836 = extract<15:8>(v9362)
  t837 = extract<63:56>(v9467)
  t838 = extract<55:48>(v9467)
  t839 = extract<47:40>(v9467)
  t840 = extract<39:32>(v9467)
  t841 = extract<31:24>(v9467)
  t842 = extract<23:16>(v9467)
  t843 = extract<15:8>(v9467)
  t844 = extract<63:56>(v9502)
  t845 = extract<55:48>(v9502)
  t846 = extract<47:40>(v9502)
  t847 = extract<39:32>(v9502)
  t848 = extract<31:24>(v9502)
  t849 = extract<23:16>(v9502)
  t850 = extract<15:8>(v9502)
  t851 = extract<63:56>(v9523)
  t852 = extract<55:48>(v9523)
  t853 = extract<47:40>(v9523)
  t854 = extract<39:32>(v9523)
  t855 = extract<31:24>(v9523)
  t856 = extract<23:16>(v9523)
  t857 = extract<15:8>(v9523)
  t858 = extract<63:56>(v9585)
  t859 = extract<55:48>(v9585)
  t860 = extract<47:40>(v9585)
  t861 = extract<39:32>(v9585)
  t862 = extract<31:24>(v9585)
  t863 = extract<23:16>(v9585)
  t864 = extract<15:8>(v9585)
  t865 = (((v6972 == 1) ? 0x1 : 0x0) & ((v6871 == 1) ? 0x1 : 0x0))
  t866 = zext<?>(v9654)
  t867 = (extract<31:0>(v9658) & v9655)
  t868 = extract<63:56>(v9779)
  t869 = extract<55:48>(v9779)
  t870 = extract<47:40>(v9779)
  t871 = extract<39:32>(v9779)
  t872 = extract<31:24>(v9779)
  t873 = extract<23:16>(v9779)
  t874 = extract<15:8>(v9779)
  t875 = extract<63:56>(v9771)
  t876 = extract<55:48>(v9771)
  t877 = extract<47:40>(v9771)
  t878 = extract<39:32>(v9771)
  t879 = extract<31:24>(v9771)
  t880 = extract<23:16>(v9771)
  t881 = extract<15:8>(v9771)
  t882 = (0xd0 & v7077)
  t883 = (v9822 & 0x1)
  t884 = extract<63:56>(v9861)
  t885 = extract<55:48>(v9861)
  t886 = extract<47:40>(v9861)
  t887 = extract<39:32>(v9861)
  t888 = extract<31:24>(v9861)
  t889 = extract<23:16>(v9861)
  t890 = extract<15:8>(v9861)
  t891 = extract<63:56>(v9965)
  t892 = extract<55:48>(v9965)
  t893 = extract<47:40>(v9965)
  t894 = extract<39:32>(v9965)
  t895 = extract<31:24>(v9965)
  t896 = extract<23:16>(v9965)
  t897 = extract<15:8>(v9965)
  t898 = concat(v9788, v9789, v9790, v9791, v9792, v9793, v9794, v9795, v9799, v9800, v9801, v9802, v9803, v9804, v9805, v9806)
  t899 = extract<63:56>(v10136)
  t900 = extract<55:48>(v10136)
  t901 = extract<47:40>(v10136)
  t902 = extract<39:32>(v10136)
  t903 = extract<31:24>(v10136)
  t904 = extract<23:16>(v10136)
  t905 = extract<15:8>(v10136)
  t906 = extract<63:56>(v10144)
  t907 = extract<55:48>(v10144)
  t908 = extract<47:40>(v10144)
  t909 = extract<39:32>(v10144)
  t910 = extract<31:24>(v10144)
  t911 = extract<23:16>(v10144)
  t912 = extract<15:8>(v10144)
  t913 = extract<63:56>(v10176)
  t914 = extract<55:48>(v10176)
  t915 = extract<47:40>(v10176)
  t916 = extract<39:32>(v10176)
  t917 = extract<31:24>(v10176)
  t918 = extract<23:16>(v10176)
  t919 = extract<15:8>(v10176)
  t920 = extract<63:56>(v10174)
  t921 = extract<55:48>(v10174)
  t922 = extract<47:40>(v10174)
  t923 = extract<39:32>(v10174)
  t924 = extract<31:24>(v10174)
  t925 = extract<23:16>(v10174)
  t926 = extract<15:8>(v10174)
  t927 = extract<7:0>(v10323)
  t928 = (0x2 * extract<7:0>(v10323))
  t929 = (0x3 * extract<7:0>(v10323))
  t930 = (0x4 * extract<7:0>(v10323))
  t931 = (0x5 * extract<7:0>(v10323))
  t932 = (0x6 * extract<7:0>(v10323))
  t933 = (0x7 * extract<7:0>(v10323))
  t934 = (0x8 * extract<7:0>(v10323))
  t935 = (0x9 * extract<7:0>(v10323))
  t936 = (0xa * extract<7:0>(v10323))
  t937 = (0xb * extract<7:0>(v10323))
  t938 = (0xc * extract<7:0>(v10323))
  t939 = (0xd * extract<7:0>(v10323))
  t940 = (0xe * extract<7:0>(v10323))
  t941 = (0xf * extract<7:0>(v10323))
  t942 = (0x10 * extract<7:0>(v10323))
  t943 = (0x11 * extract<7:0>(v10323))
  t944 = (0x12 * extract<7:0>(v10323))
  t945 = (0x13 * extract<7:0>(v10323))
  t946 = (0x14 * extract<7:0>(v10323))
  t947 = (0x15 * extract<7:0>(v10323))
  t948 = (0x16 * extract<7:0>(v10323))
  t949 = (0x17 * extract<7:0>(v10323))
  t950 = (0x18 * extract<7:0>(v10323))
  t951 = (0x19 * extract<7:0>(v10323))
  t952 = (0x1a * extract<7:0>(v10323))
  t953 = (0x1b * extract<7:0>(v10323))
  t954 = (0x1c * extract<7:0>(v10323))
  t955 = (0x1d * extract<7:0>(v10323))
  t956 = (0x1e * extract<7:0>(v10323))
  t957 = (0x1f * extract<7:0>(v10323))
  t958 = (0x20 * extract<7:0>(v10323))
  t959 = (0x21 * extract<7:0>(v10323))
  t960 = (0x22 * extract<7:0>(v10323))
  t961 = (0x23 * extract<7:0>(v10323))
  t962 = (0x24 * extract<7:0>(v10323))
  t963 = (0x25 * extract<7:0>(v10323))
  t964 = (0x26 * extract<7:0>(v10323))
  t965 = (0x27 * extract<7:0>(v10323))
  t966 = (0x28 * extract<7:0>(v10323))
  t967 = (0x29 * extract<7:0>(v10323))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401b6aef: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14100bcf6: mov rbp, rsp
    rbp = v2770;

    // 0x14100bd00: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14100bd2e: mov rax, rcx
    rax = v2807;

    // 0x14100bd3c: mov rdx, rcx
    rdx = v2807;

    // 0x14100bd54: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14100bd63: or rdx, rax
    rdx = v2866;

    // 0x14100bd66: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x14100bda2: imul rax, rbx
    rax = v2953;

    // 0x14100bdaa: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14100bdb6: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14100bdc2: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14100bdcb: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14100bdda: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x14100bde2: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14100bdf1: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14100be00: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14100be0f: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14100be1e: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14100be4b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14100be5a: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x14100be62: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14100be78: mov rdx, rcx
    rdx = v3149;

    // 0x14100be7b: mov r14, rcx
    r14 = v3149;

    // 0x14100be7e: xor rdx, rax
    rdx = v3151;

    // 0x14100be85: mov rcx, rdx
    rcx = v3164;

    // 0x14100be8c: mov rsi, rdx
    rsi = v3164;

    // 0x14100be9d: mov r15, rsi
    r15 = v3200;

    // 0x14100beaa: mov rsi, r14
    rsi = v3155;

    // 0x14100bead: mov r13, r14
    r13 = v3155;

    // 0x14100beb0: xor rsi, rdx
    rsi = v3206;

    // 0x14100beb7: mov rcx, rsi
    rcx = v3219;

    // 0x14100bebe: mov rax, rsi
    rax = v3219;

    // 0x14100beee: mov rcx, r9
    rcx = v3039;

    // 0x14100bef5: add r8, rcx
    r8 = t1;

    // 0x14100bf09: add rdi, rcx
    rdi = t2;

    // 0x14100bf84: mov rsi, r13
    rsi = v3210;

    // 0x14100bf87: xor rsi, rax
    rsi = v3478;

    // 0x14100bf8e: mov rcx, rsi
    rcx = v3489;

    // 0x14100bf95: mov rdi, rsi
    rdi = v3489;

    // 0x14100bfc8: or rcx, rdx
    rcx = v3458;

    // 0x14100bfd8: mov rsi, r13
    rsi = v3210;

    // 0x14100bfdb: xor rsi, rdx
    rsi = v3592;

    // 0x14100bfe2: mov rcx, rsi
    rcx = v3603;

    // 0x14100bfe9: mov rdi, rsi
    rdi = v3603;

    // 0x14100c020: mov r15, rcx
    r15 = v3684;

    // 0x14100c034: mov r8, r13
    r8 = v3210;

    // 0x14100c03b: mov rsi, r13
    rsi = v3210;

    // 0x14100c03e: xor rsi, rax
    rsi = v3704;

    // 0x14100c045: mov rcx, rsi
    rcx = v3728;

    // 0x14100c04c: mov rdx, rsi
    rdx = v3728;

    // 0x14100c060: xor r8, rdi
    r8 = v3757;

    // 0x14100c067: mov rcx, r8
    rcx = v3766;

    // 0x14100c06e: mov r9, r8
    r9 = v3766;

    // 0x14100c096: imul r10, r15
    r10 = v3434;

    // 0x14100c0b9: imul rax, rbx
    rax = v3869;

    // 0x14100c0cc: mov rax, qword ptr [rbp - 0xe8]
    rax = v3132;

    // 0x14100c0d3: mov rsi, rax
    rsi = v3929;

    // 0x14100c0e0: and rsi, r14
    rsi = t3;

    // 0x14100c0e3: mov r8, rax
    r8 = v3929;

    // 0x14100c0e6: neg r8
    r8 = t4;

    // 0x14100c0e9: and r8, r14
    r8 = t5;

    // 0x14100c0ec: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2807;

    // 0x14100c0f3: mov r13, rdx
    r13 = v3959;

    // 0x14100c0f6: sub r13, rax
    r13 = t6;

    // 0x14100c0f9: mov r15, r13
    r15 = v3963;

    // 0x14100c0fc: and r15, r14
    r15 = t7;

    // 0x14100c10c: mov r12, r9
    r12 = v3982;

    // 0x14100c112: add r13, r9
    r13 = t8;

    // 0x14100c115: mov rcx, r13
    rcx = v3999;

    // 0x14100c118: and rcx, r14
    rcx = t9;

    // 0x14100c122: mov ecx, r13d
    rcx = t10;

    // 0x14100c125: sub ecx, r11d
    rcx = t11;

    // 0x14100c128: add ecx, 0xffffecb0
    rcx = t12;

    // 0x14100c132: mov rcx, rax
    rcx = v3929;

    // 0x14100c135: mov r10, rax
    r10 = v3929;

    // 0x14100c138: shr r10, 0x23
    r10 = t13;

    // 0x14100c13c: mov rax, rdx
    rax = v3959;

    // 0x14100c145: sub rcx, rdx
    rcx = v4059;

    // 0x14100c148: mov rdx, rcx
    rdx = v4087;

    // 0x14100c14b: and rdx, r14
    rdx = t14;

    // 0x14100c153: seta bl
    rbx = t15;

    // 0x14100c166: sub rcx, r9
    rcx = t16;

    // 0x14100c171: mov r11, qword ptr [rbp - 0xc8]
    r11 = v2848;

    // 0x14100c181: mov rdi, rcx
    rdi = v4138;

    // 0x14100c184: and rdi, r14
    rdi = t17;

    // 0x14100c18a: adc ebx, r10d
    rbx = t18;

    // 0x14100c191: adc ebx, -1
    rbx = t19;

    // 0x14100c194: sub ebx, eax
    rbx = t19;

    // 0x14100c19b: add rcx, rax
    rcx = t20;

    // 0x14100c19e: and rcx, r14
    rcx = t21;

    // 0x14100c1a4: mov eax, ebx
    rax = t19;

    // 0x14100c1a6: adc eax, 0
    rax = t22;

    // 0x14100c1a9: shr eax, 0x1c
    rax = t23;

    // 0x14100c1ac: and eax, 1
    rax = t24;

    // 0x14100c1b3: adc r11d, 0
    r11 = t25;

    // 0x14100c1bb: adc r11d, -1
    r11 = t26;

    // 0x14100c1bf: sub r11d, r10d
    r11 = t27;

    // 0x14100c1c9: adc r11d, r9d
    r11 = t28;

    // 0x14100c1d3: shl rbx, 0x23
    rbx = t29;

    // 0x14100c1d7: or rbx, rdi
    rbx = t30;

    // 0x14100c1da: mov edi, r11d
    rdi = t28;

    // 0x14100c1dd: shr edi, 0x1c
    rdi = t31;

    // 0x14100c1e0: and edi, 1
    rdi = t32;

    // 0x14100c1e3: mov r9d, edi
    r9 = t32;

    // 0x14100c1e6: and r9b, al
    r9 = t33;

    // 0x14100c1f3: mov rsi, rbx
    rsi = v4362;

    // 0x14100c1f6: xor rsi, rdx
    rsi = t34;

    // 0x14100c1f9: imul rsi, rdx
    rsi = t35;

    // 0x14100c1fd: mov rcx, rsi
    rcx = v4407;

    // 0x14100c200: shr rcx, 0x3c
    rcx = t36;

    // 0x14100c204: mov r11, rsi
    r11 = v4407;

    // 0x14100c207: shr r11, 0x20
    r11 = t37;

    // 0x14100c20b: shr r11, cl
    r11 = t38;

    // 0x14100c20e: xor r9b, al
    r9 = t39;

    // 0x14100c211: xor r11, rsi
    r11 = t40;

    // 0x14100c214: imul r11, rdx
    r11 = t41;

    // 0x14100c222: mov rdx, rbx
    rdx = v4362;

    // 0x14100c225: xor rdx, rax
    rdx = t42;

    // 0x14100c228: imul rdx, rax
    rdx = t43;

    // 0x14100c22c: mov rcx, rdx
    rcx = v4465;

    // 0x14100c22f: shr rcx, 0x3c
    rcx = t44;

    // 0x14100c233: mov rsi, rdx
    rsi = v4465;

    // 0x14100c236: shr rsi, 0x20
    rsi = t45;

    // 0x14100c23a: shr rsi, cl
    rsi = t46;

    // 0x14100c23d: xor rsi, rdx
    rsi = t47;

    // 0x14100c240: imul rsi, rax
    rsi = t48;

    // 0x14100c244: xor rsi, r11
    rsi = t49;

    // 0x14100c251: xor rax, rsi
    rax = t50;

    // 0x14100c25e: mov rsi, rbx
    rsi = v4362;

    // 0x14100c261: xor rsi, rdx
    rsi = t51;

    // 0x14100c264: imul rsi, rdx
    rsi = t52;

    // 0x14100c268: mov rcx, rsi
    rcx = v4532;

    // 0x14100c26b: shr rcx, 0x3c
    rcx = t53;

    // 0x14100c26f: mov r8, rsi
    r8 = v4532;

    // 0x14100c272: shr r8, 0x20
    r8 = t54;

    // 0x14100c276: shr r8, cl
    r8 = t55;

    // 0x14100c279: xor r8, rsi
    r8 = t56;

    // 0x14100c27c: imul r8, rdx
    r8 = t57;

    // 0x14100c280: xor r8, r11
    r8 = t58;

    // 0x14100c28d: xor rdx, r8
    rdx = t59;

    // 0x14100c29a: xor rbx, rsi
    rbx = t60;

    // 0x14100c29d: imul rbx, rsi
    rbx = t61;

    // 0x14100c2a1: mov rcx, rbx
    rcx = v4597;

    // 0x14100c2a4: shr rcx, 0x3c
    rcx = t62;

    // 0x14100c2a8: mov r8, rbx
    r8 = v4597;

    // 0x14100c2ab: shr r8, 0x20
    r8 = t63;

    // 0x14100c2af: shr r8, cl
    r8 = t64;

    // 0x14100c2b2: or rdx, rax
    rdx = t65;

    // 0x14100c2b5: xor r8, rbx
    r8 = t66;

    // 0x14100c2b8: imul r8, rsi
    r8 = t67;

    // 0x14100c2bc: xor r8, r11
    r8 = t68;

    // 0x14100c2c9: xor rax, r8
    rax = t69;

    // 0x14100c2cc: or rax, rdx
    rax = t70;

    // 0x14100c2cf: not r9b
    r9 = t71;

    // 0x14100c2d2: setne al
    rax = t72;

    // 0x14100c2d5: and al, r9b
    rax = t73;

    // 0x14100c2d8: and dil, al
    rdi = t74;

    // 0x14100c2db: xor dil, al
    rdi = t75;

    // 0x14100c2de: movzx eax, dil
    rax = t76;

    // 0x14100c2e2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4040;

    // 0x14100c2e6: imul ecx, eax
    rcx = t77;

    // 0x14100c2e9: mov rsi, rax
    rsi = v4694;

    // 0x14100c2ec: mov rax, qword ptr [rbp - 0x28]
    rax = v3911;

    // 0x14100c2f0: add eax, ecx
    rax = t78;

    // 0x14100c2f2: add eax, 0x1350
    rax = t79;

    // 0x14100c2f7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3877;

    // 0x14100c2fb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3896;

    // 0x14100c30d: mov r11, qword ptr [rbp - 0x68]
    r11 = v2916;

    // 0x14100c321: lea edx, [r13 + 4]
    rdx = t80;

    // 0x14100c325: imul edx, esi
    rdx = t81;

    // 0x14100c328: mov rdi, rsi
    rdi = v4703;

    // 0x14100c332: lea ecx, [rdx + 0x7fe]
    rcx = t82;

    // 0x14100c338: add edx, 0x7fc
    rdx = t83;

    // 0x14100c343: and edx, esi
    rdx = t84;

    // 0x14100c345: and ecx, esi
    rcx = t85;

    // 0x14100c347: mov r8, qword ptr [rbp - 0x58]
    r8 = v3357;

    // 0x14100c34b: mov rsi, r8
    rsi = v4806;

    // 0x14100c35b: mov rbx, rsi
    rbx = v4812;

    // 0x14100c35e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v3684;

    // 0x14100c365: imul rax, r14
    rax = v4820;

    // 0x14100c369: mov r15, qword ptr [rbp - 0x10]
    r15 = v3850;

    // 0x14100c36d: mov rsi, r15
    rsi = v4836;

    // 0x14100c376: mov r10, qword ptr [rbp - 0x70]
    r10 = v2949;

    // 0x14100c37a: imul rsi, r10
    rsi = v4840;

    // 0x14100c37e: shr r13d, 0xb
    r13 = t86;

    // 0x14100c382: add r13d, 0x7e1
    r13 = t87;

    // 0x14100c389: imul r13d, edi
    r13 = t88;

    // 0x14100c392: seta dil
    rdi = t89;

    // 0x14100c396: add edi, r13d
    rdi = t90;

    // 0x14100c399: shl edi, 0xb
    rdi = t91;

    // 0x14100c39c: add ecx, edi
    rcx = t92;

    // 0x14100c39e: add ecx, 0xfffff800
    rcx = t93;

    // 0x14100c3c5: imul rcx, r14
    rcx = v4960;

    // 0x14100c3c9: mov rax, r15
    rax = v4836;

    // 0x14100c3d2: imul rax, r10
    rax = v4974;

    // 0x14100c3d6: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3132;

    // 0x14100c3fc: imul rax, r14
    rax = v5036;

    // 0x14100c400: mov rcx, r15
    rcx = v4836;

    // 0x14100c409: imul rcx, r10
    rcx = v5050;

    // 0x14100c456: imul rcx, r14
    rcx = v5132;

    // 0x14100c45a: mov rax, r15
    rax = v4836;

    // 0x14100c463: imul rax, r10
    rax = v5146;

    // 0x14100c488: imul rcx, r14
    rcx = v5196;

    // 0x14100c48c: mov rax, r15
    rax = v4836;

    // 0x14100c495: imul rax, r10
    rax = v5210;

    // 0x14100c4cc: imul rcx, r14
    rcx = v5284;

    // 0x14100c4d0: mov rax, r15
    rax = v4836;

    // 0x14100c4d9: imul rax, r10
    rax = v5298;

    // 0x14100c4dd: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3413;

    // 0x14100c505: imul rcx, r14
    rcx = v5350;

    // 0x14100c509: mov rax, r15
    rax = v4836;

    // 0x14100c512: imul rax, r10
    rax = v5364;

    // 0x14100c516: mov r8, rax
    r8 = v5380;

    // 0x14100c56f: mov r13, r9
    r13 = v4810;

    // 0x14100c572: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3039;

    // 0x14100c579: mov rcx, r13
    rcx = v5491;

    // 0x14100c58c: mov rcx, rsi
    rcx = v5489;

    // 0x14100c5a9: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3067;

    // 0x14100c5b0: shr ecx, 0x1f
    rcx = t94;

    // 0x14100c5b7: imul rdx, rcx
    rdx = t95;

    // 0x14100c5bb: add rax, rdx
    rax = t96;

    // 0x14100c5be: imul rax, r10
    rax = v5574;

    // 0x14100c5d3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3041;

    // 0x14100c5da: mov rsi, rcx
    rsi = v5597;

    // 0x14100c5dd: mov r8, r9
    r8 = v4810;

    // 0x14100c607: mov rdi, r8
    rdi = v5649;

    // 0x14100c617: mov r14, rdx
    r14 = v5586;

    // 0x14100c61a: xor r14, r9
    r14 = v5667;

    // 0x14100c621: mov rcx, r14
    rcx = v5678;

    // 0x14100c628: mov rbx, r14
    rbx = v5678;

    // 0x14100c650: mov r14, rdx
    r14 = v5586;

    // 0x14100c653: xor r14, r9
    r14 = v5728;

    // 0x14100c65a: mov rcx, r14
    rcx = v5739;

    // 0x14100c661: mov rdi, r14
    rdi = v5739;

    // 0x14100c68c: mov r15, rdx
    r15 = v5586;

    // 0x14100c68f: xor r15, r14
    r15 = v5795;

    // 0x14100c696: mov rcx, r15
    rcx = v5806;

    // 0x14100c69d: mov rbx, r15
    rbx = v5806;

    // 0x14100c6a4: shr rbx, cl
    rbx = v5821;

    // 0x14100c6bb: mov r15, rdx
    r15 = v5586;

    // 0x14100c6be: xor r15, r14
    r15 = v5853;

    // 0x14100c6c5: mov rcx, r15
    rcx = v5864;

    // 0x14100c6cc: mov r12, r15
    r12 = v5864;

    // 0x14100c6fd: mov r15, qword ptr [rbp - 0x20]
    r15 = v5621;

    // 0x14100c701: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3684;

    // 0x14100c708: imul r15, r12
    r15 = v5936;

    // 0x14100c716: mov rdi, rdx
    rdi = v5586;

    // 0x14100c71d: mov r9, rdx
    r9 = v5586;

    // 0x14100c787: or cl, byte ptr [rbp - 0x28]
    rcx = t97;

    // 0x14100c78a: movzx ecx, cl
    rcx = t98;

    // 0x14100c78d: imul rax, rcx
    rax = t99;

    // 0x14100c797: add r10, rax
    r10 = t100;

    // 0x14100c7a4: add rax, r10
    rax = t101;

    // 0x14100c7e8: mov rbx, r12
    rbx = v5938;

    // 0x14100c7eb: imul rdx, r12
    rdx = v6239;

    // 0x14100c7f3: imul rdi, rcx
    rdi = t102;

    // 0x14100c7fa: add rax, rdi
    rax = t103;

    // 0x14100c807: add rdx, rax
    rdx = t104;

    // 0x14100c849: imul rdx, rcx
    rdx = t105;

    // 0x14100c84d: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3039;

    // 0x14100c85e: imul r15, r12
    r15 = v6359;

    // 0x14100c865: add rcx, rdx
    rcx = t106;

    // 0x14100c872: add r9, rcx
    r9 = t107;

    // 0x14100c8b3: mov r10, qword ptr [rbp - 0x70]
    r10 = v2949;

    // 0x14100c8b7: imul rdx, r10
    rdx = v6476;

    // 0x14100c8c5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3210;

    // 0x14100c8c9: xor rdi, rax
    rdi = v6508;

    // 0x14100c8d0: mov rcx, rdi
    rcx = v6519;

    // 0x14100c8d7: mov rsi, rdi
    rsi = v6519;

    // 0x14100c8de: shr rsi, cl
    rsi = v6534;

    // 0x14100c8f9: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3013;

    // 0x14100c8fd: mov r8, rdx
    r8 = v6576;

    // 0x14100c900: xor r8, rdi
    r8 = t108;

    // 0x14100c903: imul r8, rdi
    r8 = t109;

    // 0x14100c907: mov rcx, r8
    rcx = v6587;

    // 0x14100c90a: shr rcx, 0x3c
    rcx = t110;

    // 0x14100c90e: mov rax, r8
    rax = v6587;

    // 0x14100c911: shr rax, 0x20
    rax = t111;

    // 0x14100c915: shr rax, cl
    rax = t112;

    // 0x14100c925: xor rax, r8
    rax = t113;

    // 0x14100c928: imul rax, rdi
    rax = t114;

    // 0x14100c936: mov rdi, rdx
    rdi = v6576;

    // 0x14100c939: mov r14, rdx
    r14 = v6576;

    // 0x14100c93c: xor rdi, rsi
    rdi = t115;

    // 0x14100c93f: imul rdi, rsi
    rdi = t116;

    // 0x14100c943: mov rcx, rdi
    rcx = v6650;

    // 0x14100c946: shr rcx, 0x3c
    rcx = t117;

    // 0x14100c94a: mov r8, rdi
    r8 = v6650;

    // 0x14100c94d: shr r8, 0x20
    r8 = t118;

    // 0x14100c951: shr r8, cl
    r8 = t119;

    // 0x14100c954: xor r8, rdi
    r8 = t120;

    // 0x14100c957: imul r8, rsi
    r8 = t121;

    // 0x14100c95b: mov rcx, r10
    rcx = v6502;

    // 0x14100c95e: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6201;

    // 0x14100c962: imul rdx, r10
    rdx = v6692;

    // 0x14100c96a: mov r10, qword ptr [rbp - 0x30]
    r10 = v6284;

    // 0x14100c971: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6321;

    // 0x14100c975: imul rdx, rcx
    rdx = v6719;

    // 0x14100c97d: imul r9, rcx
    r9 = v6440;

    // 0x14100c988: mov r13, rcx
    r13 = v6690;

    // 0x14100c98b: imul r12, rbx
    r12 = v6618;

    // 0x14100c98f: xor r8, rax
    r8 = t122;

    // 0x14100c99e: xor rdx, r8
    rdx = t123;

    // 0x14100c9a8: sete cl
    rcx = t124;

    // 0x14100c9ab: mov rdx, rcx
    rdx = v6791;

    // 0x14100c9bf: mov rdi, r14
    rdi = v6641;

    // 0x14100c9c2: xor rdi, rsi
    rdi = t125;

    // 0x14100c9c5: imul rdi, rsi
    rdi = t126;

    // 0x14100c9c9: mov rcx, rdi
    rcx = v6817;

    // 0x14100c9cc: shr rcx, 0x3c
    rcx = t127;

    // 0x14100c9d0: mov r8, rdi
    r8 = v6817;

    // 0x14100c9d3: shr r8, 0x20
    r8 = t128;

    // 0x14100c9d7: shr r8, cl
    r8 = t129;

    // 0x14100c9da: xor r8, rdi
    r8 = t130;

    // 0x14100c9dd: imul r8, rsi
    r8 = t131;

    // 0x14100c9e1: xor r8, rax
    r8 = t132;

    // 0x14100c9ee: xor rcx, r8
    rcx = t133;

    // 0x14100c9f8: sete r9b
    r9 = t134;

    // 0x14100ca0a: mov rdi, r14
    rdi = v6641;

    // 0x14100ca0d: xor rdi, rsi
    rdi = t135;

    // 0x14100ca10: imul rdi, rsi
    rdi = t136;

    // 0x14100ca14: mov rcx, rdi
    rcx = v6901;

    // 0x14100ca17: shr rcx, 0x3c
    rcx = t137;

    // 0x14100ca1b: mov r8, rdi
    r8 = v6901;

    // 0x14100ca1e: shr r8, 0x20
    r8 = t138;

    // 0x14100ca22: shr r8, cl
    r8 = t139;

    // 0x14100ca25: xor r8, rdi
    r8 = t140;

    // 0x14100ca28: imul r8, rsi
    r8 = t141;

    // 0x14100ca2c: mov esi, r9d
    rsi = t142;

    // 0x14100ca2f: and sil, dl
    rsi = t143;

    // 0x14100ca32: xor r8, rax
    r8 = t144;

    // 0x14100ca41: xor rdx, r8
    rdx = t145;

    // 0x14100ca48: sete cl
    rcx = t146;

    // 0x14100ca4b: mov edx, ecx
    rdx = t147;

    // 0x14100ca5d: mov r8, r14
    r8 = v6641;

    // 0x14100ca60: xor r8, rdi
    r8 = t148;

    // 0x14100ca63: imul r8, rdi
    r8 = t149;

    // 0x14100ca67: mov rcx, r8
    rcx = v7008;

    // 0x14100ca6a: shr rcx, 0x3c
    rcx = t150;

    // 0x14100ca6e: mov r14, r8
    r14 = v7008;

    // 0x14100ca71: shr r14, 0x20
    r14 = t151;

    // 0x14100ca75: shr r14, cl
    r14 = t152;

    // 0x14100ca78: xor r14, r8
    r14 = t153;

    // 0x14100ca7b: imul r14, rdi
    r14 = t154;

    // 0x14100ca7f: xor r14, rax
    r14 = t155;

    // 0x14100ca82: sub r14, r12
    r14 = t156;

    // 0x14100ca8f: add r9, r14
    r9 = t157;

    // 0x14100ca92: movzx eax, sil
    rax = t158;

    // 0x14100ca96: and eax, edx
    rax = t159;

    // 0x14100ca9c: imul r9, rax
    r9 = t160;

    // 0x14100caaa: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2792;

    // 0x14100cab1: mov r8, rbx
    r8 = v7102;

    // 0x14100cab4: xor r8, rsi
    r8 = v7100;

    // 0x14100cabb: mov rcx, r8
    rcx = v7113;

    // 0x14100cac2: mov rdx, r8
    rdx = v7113;

    // 0x14100cacc: add r9, r12
    r9 = t161;

    // 0x14100cae0: mov rsi, rbx
    rsi = v7102;

    // 0x14100cae3: xor rsi, rax
    rsi = v7161;

    // 0x14100caea: mov rcx, rsi
    rcx = v7172;

    // 0x14100caf1: mov r14, rsi
    r14 = v7172;

    // 0x14100cb02: mov rax, qword ptr [rbp - 0x68]
    rax = v2916;

    // 0x14100cb17: sub rsi, r9
    rsi = t162;

    // 0x14100cb1a: imul rsi, rax
    rsi = v7234;

    // 0x14100cb1e: mov rax, qword ptr [rbp - 0x60]
    rax = v6141;

    // 0x14100cb27: lea rdi, [r9 + rsi]
    rdi = t163;

    // 0x14100cb35: sub r13, rdi
    r13 = t164;

    // 0x14100cb38: add rdi, qword ptr [rbp - 0x138]
    rdi = t165;

    // 0x14100cb4b: add rdi, r8
    rdi = v7269;

    // 0x14100cb6c: mov rax, rbx
    rax = v7102;

    // 0x14100cb6f: xor rax, r14
    rax = v7323;

    // 0x14100cb76: mov rcx, rax
    rcx = v7334;

    // 0x14100cb7d: mov r12, rax
    r12 = v7334;

    // 0x14100cba5: mov rax, qword ptr [rbp - 0x20]
    rax = v5940;

    // 0x14100cbad: mov r14, qword ptr [rbp - 0x18]
    r14 = v6694;

    // 0x14100cbb5: mov rax, qword ptr [rbp - 0x10]
    rax = v6721;

    // 0x14100cbd6: mov r15, rbx
    r15 = v7102;

    // 0x14100cbd9: xor r15, r10
    r15 = v7422;

    // 0x14100cbe0: mov rcx, r15
    rcx = v7433;

    // 0x14100cbe7: mov r12, r15
    r12 = v7433;

    // 0x14100cbf1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6736;

    // 0x14100cc28: xor rbx, rax
    rbx = v7509;

    // 0x14100cc2f: mov rcx, rbx
    rcx = v7518;

    // 0x14100cc36: mov r11, rbx
    r11 = v7518;

    // 0x14100cc4a: sub r11, r9
    r11 = t166;

    // 0x14100cc4d: sub r11, rsi
    r11 = t167;

    // 0x14100cc50: sub r11, r8
    r11 = v7573;

    // 0x14100cc5d: add rax, r11
    rax = t168;

    // 0x14100cc60: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2949;

    // 0x14100cc66: and cl, byte ptr [rbp - 0x28]
    rcx = t169;

    // 0x14100cc69: sub r13, r8
    r13 = v7261;

    // 0x14100cc7e: mov r11, rdx
    r11 = v7636;

    // 0x14100cc81: add rdi, rax
    rdi = v7294;

    // 0x14100cc84: sub r13, rax
    r13 = v7610;

    // 0x14100cc87: movzx eax, cl
    rax = t170;

    // 0x14100cc8a: imul r13, rax
    r13 = t171;

    // 0x14100cc8e: mov r10, rax
    r10 = v7667;

    // 0x14100cc95: mov rax, r13
    rax = v7669;

    // 0x14100cc98: mov r13, qword ptr [rbp - 0x68]
    r13 = v2916;

    // 0x14100cca5: mov rsi, r14
    rsi = v7399;

    // 0x14100ccab: add rax, rdi
    rax = t172;

    // 0x14100ccb2: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2987;

    // 0x14100ccb9: sub r9, rsi
    r9 = v7735;

    // 0x14100ccbc: mov rax, qword ptr [rbp - 0x120]
    rax = v3667;

    // 0x14100cccd: mov rcx, r8
    rcx = v7754;

    // 0x14100ccd0: or rcx, qword ptr [rbp - 0x48]
    rcx = v7078;

    // 0x14100ccdb: or rcx, qword ptr [rbp - 0xb0]
    rcx = v7758;

    // 0x14100cce2: mov rdx, rcx
    rdx = v7776;

    // 0x14100cce5: mov rbx, rcx
    rbx = v7776;

    // 0x14100ccec: imul rdx, r9
    rdx = t173;

    // 0x14100ccf3: mov r12, r13
    r12 = v7688;

    // 0x14100ccfc: mov rdi, r14
    rdi = v7399;

    // 0x14100cd02: sub rdi, rsi
    rdi = v7823;

    // 0x14100cd05: lea rcx, [rdx + rsi]
    rcx = v7798;

    // 0x14100cd09: sub rdi, rdx
    rdi = t174;

    // 0x14100cd0c: mov rsi, r9
    rsi = v7737;

    // 0x14100cd0f: sub rsi, rdx
    rsi = t175;

    // 0x14100cd12: mov rax, qword ptr [rbp - 0x30]
    rax = v7214;

    // 0x14100cd16: imul rdi, rax
    rdi = v7840;

    // 0x14100cd1a: add rcx, rdi
    rcx = t176;

    // 0x14100cd1d: sub rsi, rdi
    rsi = t177;

    // 0x14100cd20: mov rdx, r11
    rdx = v7647;

    // 0x14100cd23: or rdx, r10
    rdx = v7673;

    // 0x14100cd26: mov r10, qword ptr [rbp - 0x40]
    r10 = v7277;

    // 0x14100cd2a: or rdx, r10
    rdx = v7882;

    // 0x14100cd2d: imul rsi, rdx
    rsi = t178;

    // 0x14100cd31: mov r15, rdx
    r15 = v7891;

    // 0x14100cd3b: add rsi, rcx
    rsi = t179;

    // 0x14100cd4f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3026;

    // 0x14100cd56: and rdx, r9
    rdx = t180;

    // 0x14100cd59: add rdx, rdx
    rdx = t181;

    // 0x14100cd66: add rcx, r9
    rcx = t182;

    // 0x14100cd69: mov rsi, rcx
    rsi = v7955;

    // 0x14100cd6c: sub rcx, rdx
    rcx = t183;

    // 0x14100cd6f: mov rdx, r9
    rdx = v7936;

    // 0x14100cd7c: and rdx, rdi
    rdx = t184;

    // 0x14100cd7f: and rsi, rdi
    rsi = t185;

    // 0x14100cd82: mov r13, r9
    r13 = v7936;

    // 0x14100cd85: shr r13, 0x23
    r13 = t186;

    // 0x14100cd89: shr r9, 0x22
    r9 = t187;

    // 0x14100cd8d: and r9d, 0xf171fc5
    r9 = t188;

    // 0x14100cd97: adc r13d, 0
    r13 = t189;

    // 0x14100cd9b: and rcx, rdi
    rcx = t190;

    // 0x14100cda1: sbb r13d, r9d
    r13 = t191;

    // 0x14100cda4: add r13d, 0x78b8fe2
    r13 = t192;

    // 0x14100cdab: shl r13, 0x23
    r13 = t193;

    // 0x14100cdaf: or r13, rcx
    r13 = t194;

    // 0x14100cdb2: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3000;

    // 0x14100cdb9: sub rdi, r13
    rdi = t195;

    // 0x14100cdbc: mov rcx, rbx
    rcx = v7785;

    // 0x14100cdbf: imul rcx, rdi
    rcx = t196;

    // 0x14100cdc3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3080;

    // 0x14100cdca: sub rdx, r13
    rdx = t197;

    // 0x14100cdd4: sub rdx, rcx
    rdx = t198;

    // 0x14100cdd7: mov rsi, rdi
    rsi = v8081;

    // 0x14100cdda: sub rsi, rcx
    rsi = t199;

    // 0x14100cddd: add rcx, r13
    rcx = t200;

    // 0x14100cde0: imul rdx, rax
    rdx = v8116;

    // 0x14100cde4: add rcx, rdx
    rcx = t201;

    // 0x14100cde7: sub rsi, rdx
    rsi = t202;

    // 0x14100cdea: imul rsi, r15
    rsi = t203;

    // 0x14100cdee: add rsi, rcx
    rsi = t204;

    // 0x14100ce01: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3013;

    // 0x14100ce05: mov rdx, rdi
    rdx = v8202;

    // 0x14100ce08: and rdx, 0xffffffffffffff00
    rdx = t205;

    // 0x14100ce12: or rcx, rdx
    rcx = t206;

    // 0x14100ce23: imul rsi, rcx
    rsi = t207;

    // 0x14100ce27: sub rcx, rdi
    rcx = t208;

    // 0x14100ce2a: imul rcx, rax
    rcx = v8230;

    // 0x14100ce2e: sub rsi, rdi
    rsi = t209;

    // 0x14100ce31: sub rsi, rcx
    rsi = t210;

    // 0x14100ce34: mov r9, r10
    r9 = v7889;

    // 0x14100ce3b: add rsi, rcx
    rsi = v8238;

    // 0x14100ce3e: lea rcx, [rsi + rdi]
    rcx = t211;

    // 0x14100ce42: imul rdi, rdx
    rdi = t212;

    // 0x14100ce46: sub rdi, rsi
    rdi = t213;

    // 0x14100ce49: neg rsi
    rsi = t214;

    // 0x14100ce57: add rcx, rsi
    rcx = v8272;

    // 0x14100ce5a: sub rdi, rsi
    rdi = v8278;

    // 0x14100ce5d: mov r10, qword ptr [rbp - 0x18]
    r10 = v7667;

    // 0x14100ce61: imul rdi, r10
    rdi = t215;

    // 0x14100ce65: add rdi, rcx
    rdi = t216;

    // 0x14100ce6c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6967;

    // 0x14100ce70: or rcx, qword ptr [rbp - 0x90]
    rcx = t217;

    // 0x14100ce77: or rax, r10
    rax = t218;

    // 0x14100ce81: or r11, rax
    r11 = v8359;

    // 0x14100ce8b: or rcx, qword ptr [rbp - 0x88]
    rcx = t219;

    // 0x14100ce97: setne cl
    rcx = t220;

    // 0x14100ceb9: or r9, r11
    r9 = v8377;

    // 0x14100cec3: or rcx, r9
    rcx = v8435;

    // 0x14100ceca: imul rax, rcx
    rax = t221;

    // 0x14100cece: add rax, qword ptr [rbp - 0x58]
    rax = t222;

    // 0x14100ced6: mov rax, r14
    rax = v7399;

    // 0x14100cefb: or rcx, rax
    rcx = v8530;

    // 0x14100cefe: mov rsi, rcx
    rsi = v8546;

    // 0x14100cf05: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3093;

    // 0x14100cf0c: mov ecx, edx
    rcx = t223;

    // 0x14100cf0e: or ecx, r14d
    rcx = t223;

    // 0x14100cf11: lea r9d, [r14 + rdx]
    r9 = t224;

    // 0x14100cf15: mov eax, r9d
    rax = t224;

    // 0x14100cf1b: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3054;

    // 0x14100cf22: sub r15, rsi
    r15 = v8591;

    // 0x14100cf2c: imul r15, qword ptr [rbp - 0x28]
    r15 = t225;

    // 0x14100cf31: mov ecx, edx
    rcx = t226;

    // 0x14100cf38: and ecx, esi
    rcx = t227;

    // 0x14100cf3a: and eax, esi
    rax = t228;

    // 0x14100cf44: mov rbx, r14
    rbx = v7399;

    // 0x14100cf4b: mov r10, rdx
    r10 = v8566;

    // 0x14100cf4e: mov r8, rdx
    r8 = v8566;

    // 0x14100cf51: shr r10, 0x1b
    r10 = t229;

    // 0x14100cf55: mov esi, r10d
    rsi = t230;

    // 0x14100cf58: and esi, edi
    rsi = t231;

    // 0x14100cf5a: lea edx, [rbx + r10]
    rdx = t232;

    // 0x14100cf5e: or r10d, ebx
    r10 = t233;

    // 0x14100cf70: seta r11b
    r11 = t234;

    // 0x14100cf74: add edx, r12d
    rdx = t232;

    // 0x14100cf77: mov ecx, edx
    rcx = t232;

    // 0x14100cf79: and ecx, edi
    rcx = t235;

    // 0x14100cf7e: sub edx, r11d
    rdx = t236;

    // 0x14100cf81: and edi, edx
    rdi = t237;

    // 0x14100cf83: shl rdx, 0x1b
    rdx = t238;

    // 0x14100cf87: or r9, rdx
    r9 = v8765;

    // 0x14100cf8a: mov rdx, r8
    rdx = v8657;

    // 0x14100cf8d: shr rdx, 0x36
    rdx = t239;

    // 0x14100cf98: or r8d, edx
    r8 = t240;

    // 0x14100cfba: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v2673;

    // 0x14100cfc1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7716;

    // 0x14100cfc9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v7915;

    // 0x14100cfd5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8166;

    // 0x14100cfe1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8331;

    // 0x14100cfea: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8475;

    // 0x14100cff6: seta al
    rax = t241;

    // 0x14100cff9: add r10d, r11d
    r10 = t242;

    // 0x14100cffc: neg r10d
    r10 = t243;

    // 0x14100d008: sete cl
    rcx = t244;

    // 0x14100d00b: and ecx, r11d
    rcx = t245;

    // 0x14100d00e: or ecx, eax
    rcx = t246;

    // 0x14100d010: add ecx, r8d
    rcx = t247;

    // 0x14100d013: add r14d, edx
    r14 = t248;

    // 0x14100d016: add r14d, esi
    r14 = t248;

    // 0x14100d019: sub r14d, ecx
    r14 = t249;

    // 0x14100d026: and rax, r9
    rax = t250;

    // 0x14100d029: shl r14, 0x36
    r14 = t251;

    // 0x14100d02d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8546;

    // 0x14100d031: sub rax, rcx
    rax = v9031;

    // 0x14100d034: sub rax, r15
    rax = t252;

    // 0x14100d037: add rax, r14
    rax = t253;

    // 0x14100d03a: add rcx, r15
    rcx = v8612;

    // 0x14100d03d: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v8593;

    // 0x14100d044: sub rdx, r15
    rdx = t254;

    // 0x14100d047: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7214;

    // 0x14100d04b: imul rax, rbx
    rax = v9063;

    // 0x14100d04f: add rcx, rax
    rcx = t255;

    // 0x14100d052: sub rdx, rax
    rdx = t256;

    // 0x14100d055: mov r15, qword ptr [rbp - 0x158]
    r15 = v7891;

    // 0x14100d05c: imul rdx, r15
    rdx = t257;

    // 0x14100d060: add rdx, rcx
    rdx = t258;

    // 0x14100d075: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v2909;

    // 0x14100d098: mov r11, qword ptr [rbp - 0x68]
    r11 = v2916;

    // 0x14100d09f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4009;

    // 0x14100d0a6: sub rdi, rcx
    rdi = t259;

    // 0x14100d0b3: add rsi, rdi
    rsi = t260;

    // 0x14100d0b6: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4336;

    // 0x14100d0bd: shl rdi, 0x23
    rdi = t261;

    // 0x14100d0c1: add rsi, rdi
    rsi = t262;

    // 0x14100d0c4: mov rdi, qword ptr [rbp - 0x190]
    rdi = v4703;

    // 0x14100d0cb: imul rdi, rsi
    rdi = t263;

    // 0x14100d0df: add rsi, rdi
    rsi = t264;

    // 0x14100d0e2: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3684;

    // 0x14100d0e9: imul rsi, r10
    rsi = v9222;

    // 0x14100d0ed: sub rdx, rsi
    rdx = t265;

    // 0x14100d0f0: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2807;

    // 0x14100d0f7: add rcx, rdx
    rcx = v9236;

    // 0x14100d0fa: add rdx, qword ptr [rbp - 0xf8]
    rdx = v9236;

    // 0x14100d101: imul rcx, qword ptr [rbp - 0x48]
    rcx = t266;

    // 0x14100d106: sub rdx, rcx
    rdx = t267;

    // 0x14100d109: imul rdx, qword ptr [rbp - 0x88]
    rdx = t268;

    // 0x14100d111: add rsi, rax
    rsi = t269;

    // 0x14100d114: add rsi, rcx
    rsi = t270;

    // 0x14100d117: add rsi, rdx
    rsi = t271;

    // 0x14100d122: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3298;

    // 0x14100d129: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = t272;

    // 0x14100d13a: add rax, rcx
    rax = t273;

    // 0x14100d13d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3563;

    // 0x14100d144: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8377;

    // 0x14100d14b: or rdi, r9
    rdi = v9335;

    // 0x14100d14e: or rdi, qword ptr [rbp - 0x160]
    rdi = t274;

    // 0x14100d155: or rdi, qword ptr [rbp - 0x40]
    rdi = v9344;

    // 0x14100d159: imul rax, rdi
    rax = t275;

    // 0x14100d15d: add rax, qword ptr [rbp - 0x118]
    rax = t276;

    // 0x14100d16c: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v3317;

    // 0x14100d173: add rsi, qword ptr [rbp - 0x180]
    rsi = v9381;

    // 0x14100d184: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v3336;

    // 0x14100d18b: add rdx, rax
    rdx = t277;

    // 0x14100d18e: mov r14, qword ptr [rbp - 0x28]
    r14 = v7776;

    // 0x14100d192: mov rcx, r14
    rcx = v9403;

    // 0x14100d195: imul rcx, rdx
    rcx = t278;

    // 0x14100d199: sub rsi, rcx
    rsi = t279;

    // 0x14100d19c: add rsi, rax
    rsi = t280;

    // 0x14100d19f: sub rdx, rcx
    rdx = t281;

    // 0x14100d1a2: add rcx, qword ptr [rbp - 0x1a8]
    rcx = t282;

    // 0x14100d1a9: imul rsi, rbx
    rsi = v9419;

    // 0x14100d1ad: sub rdx, rsi
    rdx = t283;

    // 0x14100d1b0: add rcx, rsi
    rcx = t284;

    // 0x14100d1b3: imul rdx, r15
    rdx = t285;

    // 0x14100d1b7: add rcx, rdx
    rcx = t286;

    // 0x14100d1cc: imul rax, qword ptr [rbp - 0x50]
    rax = t287;

    // 0x14100d1db: add rcx, rax
    rcx = t288;

    // 0x14100d1de: imul rcx, qword ptr [rbp - 0x130]
    rcx = t289;

    // 0x14100d1ee: mov rax, qword ptr [rbp - 0xd0]
    rax = v8097;

    // 0x14100d1f5: imul rax, rdi
    rax = t290;

    // 0x14100d1f9: add rax, r13
    rax = t291;

    // 0x14100d211: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3093;

    // 0x14100d218: sub rdx, rax
    rdx = t292;

    // 0x14100d225: add rcx, rdx
    rcx = t293;

    // 0x14100d228: imul rcx, rdi
    rcx = t294;

    // 0x14100d239: add rdx, rcx
    rdx = t295;

    // 0x14100d244: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v3119;

    // 0x14100d25c: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v3106;

    // 0x14100d276: mov eax, dword ptr [rbp - 0xec]
    rax = t296;

    // 0x14100d27c: and al, byte ptr [rbp - 1]
    rax = t297;

    // 0x14100d27f: movzx eax, al
    rax = t298;

    // 0x14100d282: mov r8, qword ptr [rbp - 0x178]
    r8 = v6791;

    // 0x14100d289: and r8d, eax
    r8 = t299;

    // 0x14100d28c: mov al, byte ptr [rbp - 0x38]
    rax = t300;

    // 0x14100d28f: and al, byte ptr [rbp - 0x98]
    rax = t300;

    // 0x14100d295: and al, byte ptr [rbp - 0x20]
    rax = t300;

    // 0x14100d29f: mov rax, qword ptr [rbp - 0x70]
    rax = v2949;

    // 0x14100d2a7: mov rax, r8
    rax = v9661;

    // 0x14100d2aa: or rax, qword ptr [rbp - 0xa0]
    rax = t301;

    // 0x14100d2b1: or rax, rdx
    rax = v9706;

    // 0x14100d2b4: or rax, qword ptr [rbp - 0x128]
    rax = v9713;

    // 0x14100d2bb: mov rdx, rax
    rdx = v9720;

    // 0x14100d2be: mov rax, qword ptr [rbp - 0x120]
    rax = v3667;

    // 0x14100d2c5: or rax, r9
    rax = v9333;

    // 0x14100d2c8: or rax, rdx
    rax = v9727;

    // 0x14100d2cb: or rax, rdi
    rax = v9738;

    // 0x14100d2ce: mov rdi, rax
    rdi = v9745;

    // 0x14100d2d1: mul rcx
    rax = t302;
    rdx = t303;

    // 0x14100d2d8: add rdx, rsi
    rdx = v9755;

    // 0x14100d2db: add rax, qword ptr [rbp - 0x198]
    rax = t304;

    // 0x14100d2e2: adc rdx, qword ptr [rbp - 0x1a0]
    rdx = t305;

    // 0x14100d304: and eax, r14d
    rax = t306;

    // 0x14100d307: and eax, 1
    rax = t307;

    // 0x14100d30a: or rax, r15
    rax = t308;

    // 0x14100d30d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3132;

    // 0x14100d314: mov rdx, qword ptr [rbp - 0x170]
    rdx = v7403;

    // 0x14100d31b: sub rcx, rdx
    rcx = v9845;

    // 0x14100d31e: imul rax, rcx
    rax = t309;

    // 0x14100d322: add rax, rdx
    rax = v9857;

    // 0x14100d337: imul rax, r10
    rax = v9880;

    // 0x14100d348: imul rcx, qword ptr [rbp - 0x48]
    rcx = t310;

    // 0x14100d34d: sub rax, rcx
    rax = t311;

    // 0x14100d35a: add rdx, rax
    rdx = t312;

    // 0x14100d35d: imul rdx, rbx
    rdx = v9910;

    // 0x14100d361: sub rax, rdx
    rax = t313;

    // 0x14100d36e: lea rsi, [rax + r8]
    rsi = t314;

    // 0x14100d372: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7277;

    // 0x14100d37a: mov r11, qword ptr [rbp - 0x18]
    r11 = v7667;

    // 0x14100d37e: or rdi, r11
    rdi = v9940;

    // 0x14100d38b: imul r9, rdi
    r9 = t315;

    // 0x14100d3a0: add rdi, r9
    rdi = t316;

    // 0x14100d3b5: imul rdi, r10
    rdi = v9984;

    // 0x14100d3b9: sub rax, rsi
    rax = v9922;

    // 0x14100d3c6: add r9, rax
    r9 = t317;

    // 0x14100d3d1: sub rax, r9
    rax = v9990;

    // 0x14100d3d4: add rax, r8
    rax = t318;

    // 0x14100d3d7: imul rax, r11
    rax = t319;

    // 0x14100d3e2: add rdi, rcx
    rdi = t320;

    // 0x14100d3e5: add rdi, rdx
    rdi = t321;

    // 0x14100d3e8: add rdi, rsi
    rdi = v10048;

    // 0x14100d3eb: add rdi, r9
    rdi = v10056;

    // 0x14100d3ee: add rdi, rax
    rdi = t322;

    // 0x14100d3f1: add rdi, qword ptr [rbp - 0x10]
    rdi = t323;

    // 0x14100d3ff: add rax, rdi
    rax = t324;

    // 0x14100d409: pop rbp
    rbp = v2057;

    // 0x140479ad3: mov rsp, r12
    rsp = v8875;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8890;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8903;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8916;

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
    r9 = v9117;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9294;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9362;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9467;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9502;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9523;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9585;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t325;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9861;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10130;

    // 0x14014ff7b: mov rax, rcx
    rax = v10124;

    // 0x14014ff88: mov r10, rsi
    r10 = v10259;

    // 0x14014ff8b: imul r10, r8
    r10 = t326;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10267;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t327;

    // 0x14014ff96: mov rcx, r10
    rcx = v10267;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t328;

    // 0x14014ff9d: shr rbx, cl
    rbx = t329;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10181;

    // 0x14014ffa3: xor rbx, r10
    rbx = t330;

    // 0x14014ffa6: imul rbx, r8
    rbx = t331;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t332;

    // 0x14014ffad: shl rax, 0x30
    rax = t333;

    // 0x14014ffb1: or rax, r9
    rax = t334;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t335;

    // 0x14014ffc9: neg rcx
    rcx = t336;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t337;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t338;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t339;

    // 0x14014fff8: imul rdx, rbx
    rdx = t340;

    // 0x140150003: sub r9, rdx
    r9 = t341;

    // 0x140150006: mov rdx, rax
    rdx = v10323;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t342;
    *(uint8_t*)0x7fff001fee4e = t343;
    *(uint8_t*)0x7fff001fee4d = t344;
    *(uint8_t*)0x7fff001fee4c = t345;
    *(uint8_t*)0x7fff001fee4b = t346;
    *(uint8_t*)0x7fff001fee4a = t347;
    *(uint8_t*)0x7fff001fee49 = t348;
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
    *(uint8_t*)0x7fff001fee77 = t349;
    *(uint8_t*)0x7fff001fee76 = t350;
    *(uint8_t*)0x7fff001fee75 = t351;
    *(uint8_t*)0x7fff001fee74 = t352;
    *(uint8_t*)0x7fff001fee73 = t353;
    *(uint8_t*)0x7fff001fee72 = t354;
    *(uint8_t*)0x7fff001fee71 = t355;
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
    *(uint8_t*)0x7fff001fee97 = t356;
    *(uint8_t*)0x7fff001fee96 = t357;
    *(uint8_t*)0x7fff001fee95 = t358;
    *(uint8_t*)0x7fff001fee94 = t359;
    *(uint8_t*)0x7fff001fee93 = t360;
    *(uint8_t*)0x7fff001fee92 = t361;
    *(uint8_t*)0x7fff001fee91 = t362;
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
    *(uint8_t*)0x7fff001feecf = t363;
    *(uint8_t*)0x7fff001feece = t364;
    *(uint8_t*)0x7fff001feecd = t365;
    *(uint8_t*)0x7fff001feecc = t366;
    *(uint8_t*)0x7fff001feecb = t367;
    *(uint8_t*)0x7fff001feeca = t368;
    *(uint8_t*)0x7fff001feec9 = t369;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t370;
    *(uint8_t*)0x7fff001fee26 = t371;
    *(uint8_t*)0x7fff001fee25 = t372;
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint8_t*)0x7fff001fee23 = t374;
    *(uint8_t*)0x7fff001fee22 = t375;
    *(uint8_t*)0x7fff001fee21 = t376;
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
    *(uint8_t*)0x7fff001fef2f = t377;
    *(uint8_t*)0x7fff001fef2e = t378;
    *(uint8_t*)0x7fff001fef2d = t379;
    *(uint8_t*)0x7fff001fef2c = t380;
    *(uint8_t*)0x7fff001fef2b = t381;
    *(uint8_t*)0x7fff001fef2a = t382;
    *(uint8_t*)0x7fff001fef29 = t383;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t384;
    *(uint8_t*)0x7fff001fef3e = t385;
    *(uint8_t*)0x7fff001fef3d = t386;
    *(uint8_t*)0x7fff001fef3c = t387;
    *(uint8_t*)0x7fff001fef3b = t388;
    *(uint8_t*)0x7fff001fef3a = t389;
    *(uint8_t*)0x7fff001fef39 = t390;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t391;
    *(uint8_t*)0x7fff001fef46 = t392;
    *(uint8_t*)0x7fff001fef45 = t393;
    *(uint8_t*)0x7fff001fef44 = t394;
    *(uint8_t*)0x7fff001fef43 = t395;
    *(uint8_t*)0x7fff001fef42 = t396;
    *(uint8_t*)0x7fff001fef41 = t397;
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
    *(uint8_t*)0x7fff001fef67 = t398;
    *(uint8_t*)0x7fff001fef66 = t399;
    *(uint8_t*)0x7fff001fef65 = t400;
    *(uint8_t*)0x7fff001fef64 = t401;
    *(uint8_t*)0x7fff001fef63 = t402;
    *(uint8_t*)0x7fff001fef62 = t403;
    *(uint8_t*)0x7fff001fef61 = t404;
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
    *(uint8_t*)0x7fff001fef97 = t405;
    *(uint8_t*)0x7fff001fef96 = t406;
    *(uint8_t*)0x7fff001fef95 = t407;
    *(uint8_t*)0x7fff001fef94 = t408;
    *(uint8_t*)0x7fff001fef93 = t409;
    *(uint8_t*)0x7fff001fef92 = t410;
    *(uint8_t*)0x7fff001fef91 = t411;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t412;
    *(uint8_t*)0x7fff001fef9e = t413;
    *(uint8_t*)0x7fff001fef9d = t414;
    *(uint8_t*)0x7fff001fef9c = t415;
    *(uint8_t*)0x7fff001fef9b = t416;
    *(uint8_t*)0x7fff001fef9a = t417;
    *(uint8_t*)0x7fff001fef99 = t418;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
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

    // 0x1404249ec: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401b6b00: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401b6b11: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14100bcf5: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14100bd08: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x14100bd1d: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2807;

    // 0x14100bd34: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2826;

    // 0x14100bd43: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v2848;

    // 0x14100bd4d: cmp rax, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100bd58: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x74;
    *(uint8_t*)0x7fff001fecfe = 0x83;
    *(uint8_t*)0x7fff001fecfd = 0xd8;
    *(uint8_t*)0x7fff001fecfc = 0x7e;
    *(uint8_t*)0x7fff001fecfb = 0xeb;
    *(uint8_t*)0x7fff001fecfa = 0xb5;
    *(uint8_t*)0x7fff001fecf9 = 0xcc;
    *(uint64_t*)0x7fff001fecf8 = v2889;

    // 0x14100bd78: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfb2d0e72dd8c85b;

    // 0x14100bd7b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14100bd8b: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfb2d0e72dd8c85c;

    // 0x14100bd9b: mov qword ptr [rbp - 0x1c8], rdx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v2909;

    // 0x14100bda6: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2949;

    // 0x14100bdaf: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t426;
    *(uint8_t*)0x7fff001fed76 = t427;
    *(uint8_t*)0x7fff001fed75 = t428;
    *(uint8_t*)0x7fff001fed74 = t429;
    *(uint8_t*)0x7fff001fed73 = t430;
    *(uint8_t*)0x7fff001fed72 = t431;
    *(uint8_t*)0x7fff001fed71 = t432;
    *(uint64_t*)0x7fff001fed70 = v2987;

    // 0x14100bdbb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t433;
    *(uint8_t*)0x7fff001fed5e = t434;
    *(uint8_t*)0x7fff001fed5d = t435;
    *(uint8_t*)0x7fff001fed5c = t436;
    *(uint8_t*)0x7fff001fed5b = t437;
    *(uint8_t*)0x7fff001fed5a = t438;
    *(uint8_t*)0x7fff001fed59 = t439;
    *(uint64_t*)0x7fff001fed58 = v3000;

    // 0x14100bdc7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t440;
    *(uint8_t*)0x7fff001fedbe = t441;
    *(uint8_t*)0x7fff001fedbd = t442;
    *(uint8_t*)0x7fff001fedbc = t443;
    *(uint8_t*)0x7fff001fedbb = t444;
    *(uint8_t*)0x7fff001fedba = t445;
    *(uint8_t*)0x7fff001fedb9 = t446;
    *(uint64_t*)0x7fff001fedb8 = v3013;

    // 0x14100bdd3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t447;
    *(uint8_t*)0x7fff001fed96 = t448;
    *(uint8_t*)0x7fff001fed95 = t449;
    *(uint8_t*)0x7fff001fed94 = t450;
    *(uint8_t*)0x7fff001fed93 = t451;
    *(uint8_t*)0x7fff001fed92 = t452;
    *(uint8_t*)0x7fff001fed91 = t453;
    *(uint64_t*)0x7fff001fed90 = v3026;

    // 0x14100bdea: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3041;

    // 0x14100bdf9: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t454;
    *(uint8_t*)0x7fff001fed56 = t455;
    *(uint8_t*)0x7fff001fed55 = t456;
    *(uint8_t*)0x7fff001fed54 = t457;
    *(uint8_t*)0x7fff001fed53 = t458;
    *(uint8_t*)0x7fff001fed52 = t459;
    *(uint8_t*)0x7fff001fed51 = t460;
    *(uint64_t*)0x7fff001fed50 = v3054;

    // 0x14100be08: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t461;
    *(uint8_t*)0x7fff001fed06 = t462;
    *(uint8_t*)0x7fff001fed05 = t463;
    *(uint8_t*)0x7fff001fed04 = t464;
    *(uint8_t*)0x7fff001fed03 = t465;
    *(uint8_t*)0x7fff001fed02 = t466;
    *(uint8_t*)0x7fff001fed01 = t467;
    *(uint64_t*)0x7fff001fed00 = v3067;

    // 0x14100be17: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t468;
    *(uint8_t*)0x7fff001fed66 = t469;
    *(uint8_t*)0x7fff001fed65 = t470;
    *(uint8_t*)0x7fff001fed64 = t471;
    *(uint8_t*)0x7fff001fed63 = t472;
    *(uint8_t*)0x7fff001fed62 = t473;
    *(uint8_t*)0x7fff001fed61 = t474;
    *(uint64_t*)0x7fff001fed60 = v3080;

    // 0x14100be26: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t475;
    *(uint8_t*)0x7fff001fed26 = t476;
    *(uint8_t*)0x7fff001fed25 = t477;
    *(uint8_t*)0x7fff001fed24 = t478;
    *(uint8_t*)0x7fff001fed23 = t479;
    *(uint8_t*)0x7fff001fed22 = t480;
    *(uint8_t*)0x7fff001fed21 = t481;
    *(uint64_t*)0x7fff001fed20 = v3093;

    // 0x14100be35: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3106;

    // 0x14100be44: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v3119;

    // 0x14100be53: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t482;
    *(uint8_t*)0x7fff001fed4e = t483;
    *(uint8_t*)0x7fff001fed4d = t484;
    *(uint8_t*)0x7fff001fed4c = t485;
    *(uint8_t*)0x7fff001fed4b = t486;
    *(uint8_t*)0x7fff001fed4a = t487;
    *(uint8_t*)0x7fff001fed49 = t488;
    *(uint64_t*)0x7fff001fed48 = v3132;

    // 0x14100bedc: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3261;

    // 0x14100beea: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3039;

    // 0x14100bef8: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = t489;
    *(uint8_t*)0x7fff001fec76 = t490;
    *(uint8_t*)0x7fff001fec75 = t491;
    *(uint8_t*)0x7fff001fec74 = t492;
    *(uint8_t*)0x7fff001fec73 = t493;
    *(uint8_t*)0x7fff001fec72 = t494;
    *(uint8_t*)0x7fff001fec71 = t495;
    *(uint64_t*)0x7fff001fec70 = v3298;

    // 0x14100bf02: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x8e;
    *(uint8_t*)0x7fff001fec66 = 0x13;
    *(uint8_t*)0x7fff001fec65 = 0x68;
    *(uint8_t*)0x7fff001fec64 = 0xa7;
    *(uint8_t*)0x7fff001fec63 = 0xf9;
    *(uint8_t*)0x7fff001fec62 = 0x80;
    *(uint8_t*)0x7fff001fec61 = 0x58;
    *(uint64_t*)0x7fff001fec60 = v3317;

    // 0x14100bf0c: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = t496;
    *(uint8_t*)0x7fff001fec5e = t497;
    *(uint8_t*)0x7fff001fec5d = t498;
    *(uint8_t*)0x7fff001fec5c = t499;
    *(uint8_t*)0x7fff001fec5b = t500;
    *(uint8_t*)0x7fff001fec5a = t501;
    *(uint8_t*)0x7fff001fec59 = t502;
    *(uint64_t*)0x7fff001fec58 = v3336;

    // 0x14100bf21: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3357;

    // 0x14100bf32: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0xf7;
    *(uint8_t*)0x7fff001fedce = 0xc4;
    *(uint8_t*)0x7fff001fedcd = 0x68;
    *(uint8_t*)0x7fff001fedcc = 0x74;
    *(uint8_t*)0x7fff001fedcb = 0xd0;
    *(uint8_t*)0x7fff001fedca = 0x89;
    *(uint8_t*)0x7fff001fedc9 = 0xfd;
    *(uint64_t*)0x7fff001fedc8 = v2916;

    // 0x14100bf36: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = 0x33;
    *(uint8_t*)0x7fff001fec7e = 0xce;
    *(uint8_t*)0x7fff001fec7d = 0x84;
    *(uint8_t*)0x7fff001fec7c = 0xa1;
    *(uint8_t*)0x7fff001fec7b = 0x84;
    *(uint8_t*)0x7fff001fec7a = 0x23;
    *(uint8_t*)0x7fff001fec79 = 0x88;
    *(uint64_t*)0x7fff001fec78 = v3374;

    // 0x14100bf4d: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x74;
    *(uint8_t*)0x7fff001fed1e = 0x34;
    *(uint8_t*)0x7fff001fed1d = 0xc9;
    *(uint8_t*)0x7fff001fed1c = 0x5f;
    *(uint8_t*)0x7fff001fed1b = 0xa;
    *(uint8_t*)0x7fff001fed1a = 0x73;
    *(uint8_t*)0x7fff001fed19 = 0xa4;
    *(uint64_t*)0x7fff001fed18 = v3413;

    // 0x14100bf73: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3465;

    // 0x14100bfa9: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3204;

    // 0x14100bfbf: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3563;

    // 0x14100c009: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100c00f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3667;

    // 0x14100c023: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3684;

    // 0x14100c037: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v3210;

    // 0x14100c09a: mov qword ptr [rbp - 0x1b0], r12
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x7f;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1f;
    *(uint8_t*)0x7fff001fec81 = 0xee;
    *(uint64_t*)0x7fff001fec80 = v2673;

    // 0x14100c0ab: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3850;

    // 0x14100c0b5: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3877;

    // 0x14100c0bd: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3896;

    // 0x14100c0c8: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3911;

    // 0x14100c11b: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t503;
    *(uint8_t*)0x7fff001fed36 = t504;
    *(uint8_t*)0x7fff001fed35 = t505;
    *(uint8_t*)0x7fff001fed34 = t506;
    *(uint8_t*)0x7fff001fed33 = t507;
    *(uint8_t*)0x7fff001fed32 = t508;
    *(uint8_t*)0x7fff001fed31 = t509;
    *(uint64_t*)0x7fff001fed30 = v4009;

    // 0x14100c122: mov ecx, r13d
    *(bytes<0>*)<sym> = t510;

    // 0x14100c125: sub ecx, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x14100c128: add ecx, 0xffffecb0
    *(bytes<0>*)<sym> = t512;

    // 0x14100c12e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t513;
    *(uint8_t*)0x7fff001fee06 = t514;
    *(uint8_t*)0x7fff001fee05 = t515;
    *(uint8_t*)0x7fff001fee04 = t516;
    *(uint8_t*)0x7fff001fee03 = t517;
    *(uint8_t*)0x7fff001fee02 = t518;
    *(uint8_t*)0x7fff001fee01 = t519;
    *(uint64_t*)0x7fff001fee00 = v4040;

    // 0x14100c150: cmp rsi, rdx
    *(bytes<0>*)<sym> = t520;

    // 0x14100c16d: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x14100c187: cmp rdi, rdx
    *(bytes<0>*)<sym> = t521;

    // 0x14100c18a: adc ebx, r10d
    *(bytes<0>*)<sym> = t522;

    // 0x14100c18d: cmp rsi, 1
    *(bytes<0>*)<sym> = 0x7fffffffd;

    // 0x14100c191: adc ebx, -1
    *(bytes<0>*)<sym> = t523;

    // 0x14100c1a1: cmp rcx, rax
    *(bytes<0>*)<sym> = t524;

    // 0x14100c1a6: adc eax, 0
    *(bytes<0>*)<sym> = t525;

    // 0x14100c1a9: shr eax, 0x1c
    *(bytes<0>*)<sym> = t526;

    // 0x14100c1ac: and eax, 1
    *(bytes<0>*)<sym> = t527;

    // 0x14100c1af: cmp r15, qword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = v3973;

    // 0x14100c1b3: adc r11d, 0
    *(bytes<0>*)<sym> = t528;

    // 0x14100c1b7: cmp r8, 1
    *(bytes<0>*)<sym> = t529;

    // 0x14100c1bb: adc r11d, -1
    *(bytes<0>*)<sym> = t530;

    // 0x14100c1bf: sub r11d, r10d
    *(bytes<0>*)<sym> = t531;

    // 0x14100c1c2: cmp qword ptr [rbp - 0x100], r12
    *(bytes<0>*)<sym> = t532;

    // 0x14100c1c9: adc r11d, r9d
    *(bytes<0>*)<sym> = t533;

    // 0x14100c1cc: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t534;
    *(uint8_t*)0x7fff001fed6e = t535;
    *(uint8_t*)0x7fff001fed6d = t536;
    *(uint8_t*)0x7fff001fed6c = t537;
    *(uint8_t*)0x7fff001fed6b = t538;
    *(uint8_t*)0x7fff001fed6a = t539;
    *(uint8_t*)0x7fff001fed69 = t540;
    *(uint64_t*)0x7fff001fed68 = v4336;

    // 0x14100c1dd: shr edi, 0x1c
    *(bytes<0>*)<sym> = t541;

    // 0x14100c1e0: and edi, 1
    *(bytes<0>*)<sym> = t542;

    // 0x14100c2de: movzx eax, dil
    *(bytes<0>*)<sym> = t543;
    *(bytes<0>*)<sym> = t544;

    // 0x14100c2e6: imul ecx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x14100c2f0: add eax, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x14100c2f2: add eax, 0x1350
    *(bytes<0>*)<sym> = t547;

    // 0x14100c2ff: mov word ptr [rdx + rcx], ax
    *(uint8_t*)0x7fff001fec31 = t548;
    *(uint16_t*)0x7fff001fec30 = t549;

    // 0x14100c321: lea edx, [r13 + 4]
    *(bytes<0>*)<sym> = t550;

    // 0x14100c325: imul edx, esi
    *(bytes<0>*)<sym> = t551;

    // 0x14100c32b: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t552;
    *(uint8_t*)0x7fff001feca6 = t553;
    *(uint8_t*)0x7fff001feca5 = t554;
    *(uint8_t*)0x7fff001feca4 = t555;
    *(uint8_t*)0x7fff001feca3 = t556;
    *(uint8_t*)0x7fff001feca2 = t557;
    *(uint8_t*)0x7fff001feca1 = t558;
    *(uint64_t*)0x7fff001feca0 = v4703;

    // 0x14100c332: lea ecx, [rdx + 0x7fe]
    *(bytes<0>*)<sym> = t559;

    // 0x14100c338: add edx, 0x7fc
    *(bytes<0>*)<sym> = t560;

    // 0x14100c343: and edx, esi
    *(bytes<0>*)<sym> = t561;

    // 0x14100c345: and ecx, esi
    *(bytes<0>*)<sym> = t562;

    // 0x14100c37e: shr r13d, 0xb
    *(bytes<0>*)<sym> = t563;

    // 0x14100c382: add r13d, 0x7e1
    *(bytes<0>*)<sym> = t564;

    // 0x14100c389: imul r13d, edi
    *(bytes<0>*)<sym> = t565;

    // 0x14100c38f: cmp dx, cx
    *(bytes<0>*)<sym> = t566;

    // 0x14100c396: add edi, r13d
    *(bytes<0>*)<sym> = t567;

    // 0x14100c399: shl edi, 0xb
    *(bytes<0>*)<sym> = t568;

    // 0x14100c39c: add ecx, edi
    *(bytes<0>*)<sym> = t569;

    // 0x14100c39e: add ecx, 0xfffff800
    *(bytes<0>*)<sym> = t570;

    // 0x14100c3a4: mov word ptr [rsi + rax], cx
    *(uint8_t*)0x7fff001fec31 = t571;
    *(uint16_t*)0x7fff001fec30 = t572;

    // 0x14100c3dd: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fec37 = t573;
    *(uint8_t*)0x7fff001fec36 = t574;
    *(uint8_t*)0x7fff001fec35 = t575;
    *(uint8_t*)0x7fff001fec34 = t576;
    *(uint8_t*)0x7fff001fec33 = t577;
    *(uint8_t*)0x7fff001fec32 = t578;
    *(uint8_t*)0x7fff001fec31 = t579;
    *(uint64_t*)0x7fff001fec30 = v4994;

    // 0x14100c3f2: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x52;
    *(uint8_t*)0x7fff001fec8e = 0x30;
    *(uint8_t*)0x7fff001fec8d = 0xe9;
    *(uint8_t*)0x7fff001fec8c = 0xb3;
    *(uint8_t*)0x7fff001fec8b = 0xb;
    *(uint8_t*)0x7fff001fec8a = 0x6f;
    *(uint8_t*)0x7fff001fec89 = 0xbc;
    *(uint64_t*)0x7fff001fec88 = v5017;

    // 0x14100c467: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fec30 = v5124;

    // 0x14100c4a8: mov dword ptr [rax + rcx], edx
    *(uint32_t*)0x7fff001fec30 = 0xec79a602;

    // 0x14100c4c5: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0xce;
    *(uint8_t*)0x7fff001fedfe = 0xef;
    *(uint8_t*)0x7fff001fedfd = 0x81;
    *(uint8_t*)0x7fff001fedfc = 0x89;
    *(uint8_t*)0x7fff001fedfb = 0x2e;
    *(uint8_t*)0x7fff001fedfa = 0xd6;
    *(uint8_t*)0x7fff001fedf9 = 0x3;
    *(uint64_t*)0x7fff001fedf8 = v4828;

    // 0x14100c4e4: mov qword ptr [rax + rcx], rdx
    *(uint64_t*)0x7fff001fec30 = v5318;

    // 0x14100c526: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x28;
    *(uint8_t*)0x7fff001fecae = 0x57;
    *(uint8_t*)0x7fff001fecad = 0xf7;
    *(uint8_t*)0x7fff001fecac = 0x58;
    *(uint8_t*)0x7fff001fecab = 0x48;
    *(uint8_t*)0x7fff001fecaa = 0x87;
    *(uint8_t*)0x7fff001feca9 = 0xa4;
    *(uint64_t*)0x7fff001feca8 = v5388;

    // 0x14100c53c: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x93;
    *(uint8_t*)0x7fff001fec9e = 0x47;
    *(uint8_t*)0x7fff001fec9d = 0x28;
    *(uint8_t*)0x7fff001fec9c = 0x24;
    *(uint8_t*)0x7fff001fec9b = 0xe4;
    *(uint8_t*)0x7fff001fec9a = 0x85;
    *(uint8_t*)0x7fff001fec99 = 0xac;
    *(uint64_t*)0x7fff001fec98 = v5415;

    // 0x14100c547: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0xff;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0xff;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xff;
    *(uint64_t*)0x7fff001fec90 = v5434;

    // 0x14100c55c: movdqu xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001fec3f = 0xff;
    *(uint8_t*)0x7fff001fec3e = 0xff;
    *(uint8_t*)0x7fff001fec3d = 0xff;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0xff;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xff;
    *(uint8_t*)0x7fff001fec38 = 0xff;
    *(uint8_t*)0x7fff001fec37 = 0x93;
    *(uint8_t*)0x7fff001fec36 = 0x47;
    *(uint8_t*)0x7fff001fec35 = 0x28;
    *(uint8_t*)0x7fff001fec34 = 0x24;
    *(uint8_t*)0x7fff001fec33 = 0xe4;
    *(uint8_t*)0x7fff001fec32 = 0x85;
    *(uint8_t*)0x7fff001fec31 = 0xac;
    *(uint128_t*)0x7fff001fec30 = 0xffffffffffffffff93472824e485ac42;

    // 0x14100c5b0: shr ecx, 0x1f
    *(bytes<0>*)<sym> = t580;

    // 0x14100c5b3: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t581;
    *(uint8_t*)0x7fff001fee0e = t582;
    *(uint8_t*)0x7fff001fee0d = t583;
    *(uint8_t*)0x7fff001fee0c = t584;
    *(uint8_t*)0x7fff001fee0b = t585;
    *(uint8_t*)0x7fff001fee0a = t586;
    *(uint8_t*)0x7fff001fee09 = t587;
    *(uint64_t*)0x7fff001fee08 = v5552;

    // 0x14100c5f3: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5621;

    // 0x14100c70c: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0xbc;
    *(uint8_t*)0x7fff001fee16 = 0xc0;
    *(uint8_t*)0x7fff001fee15 = 0x48;
    *(uint8_t*)0x7fff001fee14 = 0x1d;
    *(uint8_t*)0x7fff001fee13 = 0x5b;
    *(uint8_t*)0x7fff001fee12 = 0x8d;
    *(uint8_t*)0x7fff001fee11 = 0xbe;
    *(uint64_t*)0x7fff001fee10 = v5940;

    // 0x14100c727: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v5586;

    // 0x14100c73a: cmp ebx, 3
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100c746: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100c781: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6141;

    // 0x14100c78a: movzx ecx, cl
    *(bytes<0>*)<sym> = t588;

    // 0x14100c7a7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v6201;

    // 0x14100c7ef: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6284;

    // 0x14100c80a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t596;
    *(uint8_t*)0x7fff001fee26 = t597;
    *(uint8_t*)0x7fff001fee25 = t598;
    *(uint8_t*)0x7fff001fee24 = t599;
    *(uint8_t*)0x7fff001fee23 = t600;
    *(uint8_t*)0x7fff001fee22 = t601;
    *(uint8_t*)0x7fff001fee21 = t602;
    *(uint64_t*)0x7fff001fee20 = v6321;

    // 0x14100c966: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t603;
    *(uint8_t*)0x7fff001fee1e = t604;
    *(uint8_t*)0x7fff001fee1d = t605;
    *(uint8_t*)0x7fff001fee1c = t606;
    *(uint8_t*)0x7fff001fee1b = t607;
    *(uint8_t*)0x7fff001fee1a = t608;
    *(uint8_t*)0x7fff001fee19 = t609;
    *(uint64_t*)0x7fff001fee18 = v6694;

    // 0x14100c979: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t610;
    *(uint8_t*)0x7fff001fee26 = t611;
    *(uint8_t*)0x7fff001fee25 = t612;
    *(uint8_t*)0x7fff001fee24 = t613;
    *(uint8_t*)0x7fff001fee23 = t614;
    *(uint8_t*)0x7fff001fee22 = t615;
    *(uint8_t*)0x7fff001fee21 = t616;
    *(uint64_t*)0x7fff001fee20 = v6721;

    // 0x14100c981: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t617;
    *(uint8_t*)0x7fff001fed9e = t618;
    *(uint8_t*)0x7fff001fed9d = t619;
    *(uint8_t*)0x7fff001fed9c = t620;
    *(uint8_t*)0x7fff001fed9b = t621;
    *(uint8_t*)0x7fff001fed9a = t622;
    *(uint8_t*)0x7fff001fed99 = t623;
    *(uint64_t*)0x7fff001fed98 = v6736;

    // 0x14100c9a1: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t624;
    *(uint8_t*)0x7fff001feda6 = t625;
    *(uint8_t*)0x7fff001feda5 = t626;
    *(uint8_t*)0x7fff001feda4 = t627;
    *(uint8_t*)0x7fff001feda3 = t628;
    *(uint8_t*)0x7fff001feda2 = t629;
    *(uint8_t*)0x7fff001feda1 = t630;
    *(uint64_t*)0x7fff001feda0 = v6773;

    // 0x14100c9ae: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6791;

    // 0x14100c9f1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t631;
    *(uint8_t*)0x7fff001fedae = t632;
    *(uint8_t*)0x7fff001fedad = t633;
    *(uint8_t*)0x7fff001fedac = t634;
    *(uint8_t*)0x7fff001fedab = t635;
    *(uint8_t*)0x7fff001fedaa = t636;
    *(uint8_t*)0x7fff001feda9 = t637;
    *(uint64_t*)0x7fff001feda8 = v6866;

    // 0x14100c9fc: mov byte ptr [rbp - 1], r9b
    *(uint8_t*)0x7fff001fee2f = t638;
    *(uint8_t*)0x7fff001fee2f = t638;

    // 0x14100ca2c: mov esi, r9d
    *(bytes<0>*)<sym> = t639;

    // 0x14100ca44: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t640;
    *(uint8_t*)0x7fff001fedb6 = t641;
    *(uint8_t*)0x7fff001fedb5 = t642;
    *(uint8_t*)0x7fff001fedb4 = t643;
    *(uint8_t*)0x7fff001fedb3 = t644;
    *(uint8_t*)0x7fff001fedb2 = t645;
    *(uint8_t*)0x7fff001fedb1 = t646;
    *(uint64_t*)0x7fff001fedb0 = v6967;

    // 0x14100ca4b: mov edx, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x14100ca4d: mov dword ptr [rbp - 0xec], ecx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = t648;
    *(uint32_t*)0x7fff001fed44 = t647;

    // 0x14100ca92: movzx eax, sil
    *(bytes<0>*)<sym> = t649;
    *(bytes<0>*)<sym> = t650;

    // 0x14100ca96: and eax, edx
    *(bytes<0>*)<sym> = t651;

    // 0x14100ca98: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t652;
    *(uint8_t*)0x7fff001fedee = t653;
    *(uint8_t*)0x7fff001feded = t654;
    *(uint8_t*)0x7fff001fedec = t655;
    *(uint8_t*)0x7fff001fedeb = t656;
    *(uint8_t*)0x7fff001fedea = t657;
    *(uint8_t*)0x7fff001fede9 = t658;
    *(uint64_t*)0x7fff001fede8 = v7078;

    // 0x14100cb09: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7214;

    // 0x14100cb43: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7277;

    // 0x14100cb5b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x424568b37feacbba;

    // 0x14100cb9b: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4d08334c1bdef74b;

    // 0x14100cbbd: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7403;

    // 0x14100cbf8: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6548;

    // 0x14100cc10: cmp r12, rax
    *(bytes<0>*)<sym> = 0x728353eee8172ee9;

    // 0x14100cc87: movzx eax, cl
    *(bytes<0>*)<sym> = t659;
    *(bytes<0>*)<sym> = t660;

    // 0x14100cc91: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t661;
    *(uint8_t*)0x7fff001fee1e = t662;
    *(uint8_t*)0x7fff001fee1d = t663;
    *(uint8_t*)0x7fff001fee1c = t664;
    *(uint8_t*)0x7fff001fee1b = t665;
    *(uint8_t*)0x7fff001fee1a = t666;
    *(uint8_t*)0x7fff001fee19 = t667;
    *(uint64_t*)0x7fff001fee18 = v7667;

    // 0x14100ccae: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t668;
    *(uint8_t*)0x7fff001fee26 = t669;
    *(uint8_t*)0x7fff001fee25 = t670;
    *(uint8_t*)0x7fff001fee24 = t671;
    *(uint8_t*)0x7fff001fee23 = t672;
    *(uint8_t*)0x7fff001fee22 = t673;
    *(uint8_t*)0x7fff001fee21 = t674;
    *(uint64_t*)0x7fff001fee20 = v7716;

    // 0x14100ccd4: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t675;
    *(uint8_t*)0x7fff001fecd6 = t676;
    *(uint8_t*)0x7fff001fecd5 = t677;
    *(uint8_t*)0x7fff001fecd4 = t678;
    *(uint8_t*)0x7fff001fecd3 = t656;
    *(uint8_t*)0x7fff001fecd2 = t657;
    *(uint8_t*)0x7fff001fecd1 = t658;
    *(uint64_t*)0x7fff001fecd0 = v7758;

    // 0x14100cce8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t679;
    *(uint8_t*)0x7fff001fee0e = t680;
    *(uint8_t*)0x7fff001fee0d = t681;
    *(uint8_t*)0x7fff001fee0c = t682;
    *(uint8_t*)0x7fff001fee0b = t656;
    *(uint8_t*)0x7fff001fee0a = t657;
    *(uint8_t*)0x7fff001fee09 = t658;
    *(uint64_t*)0x7fff001fee08 = v7776;

    // 0x14100cd34: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t683;
    *(uint8_t*)0x7fff001fecde = t684;
    *(uint8_t*)0x7fff001fecdd = t685;
    *(uint8_t*)0x7fff001fecdc = t686;
    *(uint8_t*)0x7fff001fecdb = t665;
    *(uint8_t*)0x7fff001fecda = t666;
    *(uint8_t*)0x7fff001fecd9 = t667;
    *(uint64_t*)0x7fff001fecd8 = v7891;

    // 0x14100cd3e: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t687;
    *(uint8_t*)0x7fff001fed76 = t688;
    *(uint8_t*)0x7fff001fed75 = t689;
    *(uint8_t*)0x7fff001fed74 = t690;
    *(uint8_t*)0x7fff001fed73 = t691;
    *(uint8_t*)0x7fff001fed72 = t692;
    *(uint8_t*)0x7fff001fed71 = t693;
    *(uint64_t*)0x7fff001fed70 = v7915;

    // 0x14100cd8d: and r9d, 0xf171fc5
    *(bytes<0>*)<sym> = t694;

    // 0x14100cd94: cmp rsi, rdx
    *(bytes<0>*)<sym> = t695;

    // 0x14100cd97: adc r13d, 0
    *(bytes<0>*)<sym> = t696;

    // 0x14100cd9e: cmp rsi, rcx
    *(bytes<0>*)<sym> = t697;

    // 0x14100cda1: sbb r13d, r9d
    *(bytes<0>*)<sym> = t698;

    // 0x14100cda4: add r13d, 0x78b8fe2
    *(bytes<0>*)<sym> = t699;

    // 0x14100cdcd: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t700;
    *(uint8_t*)0x7fff001fed66 = t701;
    *(uint8_t*)0x7fff001fed65 = t702;
    *(uint8_t*)0x7fff001fed64 = t703;
    *(uint8_t*)0x7fff001fed63 = t704;
    *(uint8_t*)0x7fff001fed62 = t705;
    *(uint8_t*)0x7fff001fed61 = t706;
    *(uint64_t*)0x7fff001fed60 = v8097;

    // 0x14100cdf1: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t707;
    *(uint8_t*)0x7fff001fed5e = t708;
    *(uint8_t*)0x7fff001fed5d = t709;
    *(uint8_t*)0x7fff001fed5c = t710;
    *(uint8_t*)0x7fff001fed5b = t711;
    *(uint8_t*)0x7fff001fed5a = t712;
    *(uint8_t*)0x7fff001fed59 = t713;
    *(uint64_t*)0x7fff001fed58 = v8166;

    // 0x14100ce4c: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v7647;

    // 0x14100ce68: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t714;
    *(uint8_t*)0x7fff001fedbe = t715;
    *(uint8_t*)0x7fff001fedbd = t716;
    *(uint8_t*)0x7fff001fedbc = t717;
    *(uint8_t*)0x7fff001fedbb = t718;
    *(uint8_t*)0x7fff001fedba = t719;
    *(uint8_t*)0x7fff001fedb9 = t720;
    *(uint64_t*)0x7fff001fedb8 = v8331;

    // 0x14100ce7a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t721;
    *(uint8_t*)0x7fff001fed96 = t722;
    *(uint8_t*)0x7fff001fed95 = t723;
    *(uint8_t*)0x7fff001fed94 = t724;
    *(uint8_t*)0x7fff001fed93 = t725;
    *(uint8_t*)0x7fff001fed92 = t726;
    *(uint8_t*)0x7fff001fed91 = t727;
    *(uint64_t*)0x7fff001fed90 = v8359;

    // 0x14100ce84: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t728;
    *(uint8_t*)0x7fff001feda6 = t729;
    *(uint8_t*)0x7fff001feda5 = t730;
    *(uint8_t*)0x7fff001feda4 = t731;
    *(uint8_t*)0x7fff001feda3 = t732;
    *(uint8_t*)0x7fff001feda2 = t733;
    *(uint8_t*)0x7fff001feda1 = t734;
    *(uint64_t*)0x7fff001feda0 = v8377;

    // 0x14100cebc: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t735;
    *(uint8_t*)0x7fff001fedae = t736;
    *(uint8_t*)0x7fff001fedad = t737;
    *(uint8_t*)0x7fff001fedac = t738;
    *(uint8_t*)0x7fff001fedab = t739;
    *(uint8_t*)0x7fff001fedaa = t740;
    *(uint8_t*)0x7fff001feda9 = t741;
    *(uint64_t*)0x7fff001feda8 = v8435;

    // 0x14100cec6: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t742;
    *(uint8_t*)0x7fff001fede6 = t743;
    *(uint8_t*)0x7fff001fede5 = t744;
    *(uint8_t*)0x7fff001fede4 = t745;
    *(uint8_t*)0x7fff001fede3 = t746;
    *(uint8_t*)0x7fff001fede2 = t747;
    *(uint8_t*)0x7fff001fede1 = t748;
    *(uint64_t*)0x7fff001fede0 = v8453;

    // 0x14100ced2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t749;
    *(uint8_t*)0x7fff001fedde = t750;
    *(uint8_t*)0x7fff001feddd = t751;
    *(uint8_t*)0x7fff001feddc = t752;
    *(uint8_t*)0x7fff001feddb = t753;
    *(uint8_t*)0x7fff001fedda = t754;
    *(uint8_t*)0x7fff001fedd9 = t755;
    *(uint64_t*)0x7fff001fedd8 = v8475;

    // 0x14100cf01: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8546;

    // 0x14100cf0c: mov ecx, edx
    *(bytes<0>*)<sym> = t756;

    // 0x14100cf11: lea r9d, [r14 + rdx]
    *(bytes<0>*)<sym> = t756;

    // 0x14100cf25: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t757;
    *(uint8_t*)0x7fff001fed56 = t758;
    *(uint8_t*)0x7fff001fed55 = t759;
    *(uint8_t*)0x7fff001fed54 = t760;
    *(uint8_t*)0x7fff001fed53 = t761;
    *(uint8_t*)0x7fff001fed52 = t762;
    *(uint8_t*)0x7fff001fed51 = t763;
    *(uint64_t*)0x7fff001fed50 = v8593;

    // 0x14100cf31: mov ecx, edx
    *(bytes<0>*)<sym> = t756;

    // 0x14100cf38: and ecx, esi
    *(bytes<0>*)<sym> = t764;

    // 0x14100cf3a: and eax, esi
    *(bytes<0>*)<sym> = t765;

    // 0x14100cf55: mov esi, r10d
    *(bytes<0>*)<sym> = t766;

    // 0x14100cf58: and esi, edi
    *(bytes<0>*)<sym> = t767;

    // 0x14100cf5a: lea edx, [rbx + r10]
    *(bytes<0>*)<sym> = t766;

    // 0x14100cf5e: or r10d, ebx
    *(bytes<0>*)<sym> = t766;

    // 0x14100cf64: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100cf6d: cmp r9d, eax
    *(bytes<0>*)<sym> = t768;

    // 0x14100cf79: and ecx, edi
    *(bytes<0>*)<sym> = t769;

    // 0x14100cf7e: sub edx, r11d
    *(bytes<0>*)<sym> = t770;

    // 0x14100cf81: and edi, edx
    *(bytes<0>*)<sym> = t771;

    // 0x14100cf98: or r8d, edx
    *(bytes<0>*)<sym> = t772;

    // 0x14100cf9d: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100cfa7: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14100cfb8: cmp edi, ecx
    *(bytes<0>*)<sym> = t773;

    // 0x14100cfc5: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t774;
    *(uint8_t*)0x7fff001fee46 = t775;
    *(uint8_t*)0x7fff001fee45 = t776;
    *(uint8_t*)0x7fff001fee44 = t777;
    *(uint8_t*)0x7fff001fee43 = t778;
    *(uint8_t*)0x7fff001fee42 = t779;
    *(uint8_t*)0x7fff001fee41 = t780;
    *(uint64_t*)0x7fff001fee40 = v8877;

    // 0x14100cfd0: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t781;
    *(uint8_t*)0x7fff001fee4e = t782;
    *(uint8_t*)0x7fff001fee4d = t783;
    *(uint8_t*)0x7fff001fee4c = t784;
    *(uint8_t*)0x7fff001fee4b = t785;
    *(uint8_t*)0x7fff001fee4a = t786;
    *(uint8_t*)0x7fff001fee49 = t787;
    *(uint64_t*)0x7fff001fee48 = v8890;

    // 0x14100cfdc: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t788;
    *(uint8_t*)0x7fff001fee76 = t789;
    *(uint8_t*)0x7fff001fee75 = t790;
    *(uint8_t*)0x7fff001fee74 = t791;
    *(uint8_t*)0x7fff001fee73 = t792;
    *(uint8_t*)0x7fff001fee72 = t793;
    *(uint8_t*)0x7fff001fee71 = t794;
    *(uint64_t*)0x7fff001fee70 = v8903;

    // 0x14100cfe5: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t795;
    *(uint8_t*)0x7fff001fee96 = t796;
    *(uint8_t*)0x7fff001fee95 = t797;
    *(uint8_t*)0x7fff001fee94 = t798;
    *(uint8_t*)0x7fff001fee93 = t799;
    *(uint8_t*)0x7fff001fee92 = t800;
    *(uint8_t*)0x7fff001fee91 = t801;
    *(uint64_t*)0x7fff001fee90 = v8916;

    // 0x14100cfee: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t802;
    *(uint8_t*)0x7fff001feeee = t803;
    *(uint8_t*)0x7fff001feeed = t804;
    *(uint8_t*)0x7fff001feeec = t805;
    *(uint8_t*)0x7fff001feeeb = t806;
    *(uint8_t*)0x7fff001feeea = t807;
    *(uint8_t*)0x7fff001feee9 = t808;
    *(uint64_t*)0x7fff001feee8 = v8929;

    // 0x14100cff9: add r10d, r11d
    *(bytes<0>*)<sym> = t809;

    // 0x14100cffc: neg r10d
    *(bytes<0>*)<sym> = t810;

    // 0x14100d001: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t811;

    // 0x14100d00b: and ecx, r11d
    *(bytes<0>*)<sym> = t812;

    // 0x14100d00e: or ecx, eax
    *(bytes<0>*)<sym> = t813;

    // 0x14100d010: add ecx, r8d
    *(bytes<0>*)<sym> = t814;

    // 0x14100d013: add r14d, edx
    *(bytes<0>*)<sym> = t772;

    // 0x14100d019: sub r14d, ecx
    *(bytes<0>*)<sym> = t815;

    // 0x14100d063: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t816;
    *(uint8_t*)0x7fff001fef2e = t817;
    *(uint8_t*)0x7fff001fef2d = t818;
    *(uint8_t*)0x7fff001fef2c = t819;
    *(uint8_t*)0x7fff001fef2b = t820;
    *(uint8_t*)0x7fff001fef2a = t821;
    *(uint8_t*)0x7fff001fef29 = t822;
    *(uint64_t*)0x7fff001fef28 = v9117;

    // 0x14100d11a: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t823;
    *(uint8_t*)0x7fff001fef36 = t824;
    *(uint8_t*)0x7fff001fef35 = t825;
    *(uint8_t*)0x7fff001fef34 = t826;
    *(uint8_t*)0x7fff001fef33 = t827;
    *(uint8_t*)0x7fff001fef32 = t828;
    *(uint8_t*)0x7fff001fef31 = t829;
    *(uint64_t*)0x7fff001fef30 = v9294;

    // 0x14100d164: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t830;
    *(uint8_t*)0x7fff001fef3e = t831;
    *(uint8_t*)0x7fff001fef3d = t832;
    *(uint8_t*)0x7fff001fef3c = t833;
    *(uint8_t*)0x7fff001fef3b = t834;
    *(uint8_t*)0x7fff001fef3a = t835;
    *(uint8_t*)0x7fff001fef39 = t836;
    *(uint64_t*)0x7fff001fef38 = v9362;

    // 0x14100d1ba: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t837;
    *(uint8_t*)0x7fff001fef46 = t838;
    *(uint8_t*)0x7fff001fef45 = t839;
    *(uint8_t*)0x7fff001fef44 = t840;
    *(uint8_t*)0x7fff001fef43 = t841;
    *(uint8_t*)0x7fff001fef42 = t842;
    *(uint8_t*)0x7fff001fef41 = t843;
    *(uint64_t*)0x7fff001fef40 = v9467;

    // 0x14100d1e6: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t844;
    *(uint8_t*)0x7fff001fef66 = t845;
    *(uint8_t*)0x7fff001fef65 = t846;
    *(uint8_t*)0x7fff001fef64 = t847;
    *(uint8_t*)0x7fff001fef63 = t848;
    *(uint8_t*)0x7fff001fef62 = t849;
    *(uint8_t*)0x7fff001fef61 = t850;
    *(uint64_t*)0x7fff001fef60 = v9502;

    // 0x14100d1fc: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t851;
    *(uint8_t*)0x7fff001fef96 = t852;
    *(uint8_t*)0x7fff001fef95 = t853;
    *(uint8_t*)0x7fff001fef94 = t854;
    *(uint8_t*)0x7fff001fef93 = t855;
    *(uint8_t*)0x7fff001fef92 = t856;
    *(uint8_t*)0x7fff001fef91 = t857;
    *(uint64_t*)0x7fff001fef90 = v9523;

    // 0x14100d23c: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t858;
    *(uint8_t*)0x7fff001fef9e = t859;
    *(uint8_t*)0x7fff001fef9d = t860;
    *(uint8_t*)0x7fff001fef9c = t861;
    *(uint8_t*)0x7fff001fef9b = t862;
    *(uint8_t*)0x7fff001fef9a = t863;
    *(uint8_t*)0x7fff001fef99 = t864;
    *(uint64_t*)0x7fff001fef98 = v9585;

    // 0x14100d276: mov eax, dword ptr [rbp - 0xec]
    *(bytes<0>*)<sym> = t647;

    // 0x14100d27f: movzx eax, al
    *(bytes<0>*)<sym> = t865;
    *(bytes<0>*)<sym> = t866;

    // 0x14100d289: and r8d, eax
    *(bytes<0>*)<sym> = t867;

    // 0x14100d2e9: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t868;
    *(uint8_t*)0x7fff001fefae = t869;
    *(uint8_t*)0x7fff001fefad = t870;
    *(uint8_t*)0x7fff001fefac = t871;
    *(uint8_t*)0x7fff001fefab = t872;
    *(uint8_t*)0x7fff001fefaa = t873;
    *(uint8_t*)0x7fff001fefa9 = t874;
    *(uint64_t*)0x7fff001fefa8 = v9779;

    // 0x14100d2f1: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t875;
    *(uint8_t*)0x7fff001fefa6 = t876;
    *(uint8_t*)0x7fff001fefa5 = t877;
    *(uint8_t*)0x7fff001fefa4 = t878;
    *(uint8_t*)0x7fff001fefa3 = t879;
    *(uint8_t*)0x7fff001fefa2 = t880;
    *(uint8_t*)0x7fff001fefa1 = t881;
    *(uint64_t*)0x7fff001fefa0 = v9771;

    // 0x14100d304: and eax, r14d
    *(bytes<0>*)<sym> = t882;

    // 0x14100d307: and eax, 1
    *(bytes<0>*)<sym> = t883;

    // 0x14100d325: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t884;
    *(uint8_t*)0x7fff001fefb6 = t885;
    *(uint8_t*)0x7fff001fefb5 = t886;
    *(uint8_t*)0x7fff001fefb4 = t887;
    *(uint8_t*)0x7fff001fefb3 = t888;
    *(uint8_t*)0x7fff001fefb2 = t889;
    *(uint8_t*)0x7fff001fefb1 = t890;
    *(uint64_t*)0x7fff001fefb0 = v9861;

    // 0x14100d3a3: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t891;
    *(uint8_t*)0x7fff001fefde = t892;
    *(uint8_t*)0x7fff001fefdd = t893;
    *(uint8_t*)0x7fff001fefdc = t894;
    *(uint8_t*)0x7fff001fefdb = t895;
    *(uint8_t*)0x7fff001fefda = t896;
    *(uint8_t*)0x7fff001fefd9 = t897;
    *(uint64_t*)0x7fff001fefd8 = v9965;

    // 0x140479ad6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x140479adb;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t898;

    // 0x140479ae3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x140479ae7;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t899;
    *(uint8_t*)0x7fff001feff6 = t900;
    *(uint8_t*)0x7fff001feff5 = t901;
    *(uint8_t*)0x7fff001feff4 = t902;
    *(uint8_t*)0x7fff001feff3 = t903;
    *(uint8_t*)0x7fff001feff2 = t904;
    *(uint8_t*)0x7fff001feff1 = t905;
    *(uint64_t*)0x7fff001feff0 = v10136;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t906;
    *(uint8_t*)0x7fff001fefee = t907;
    *(uint8_t*)0x7fff001fefed = t908;
    *(uint8_t*)0x7fff001fefec = t909;
    *(uint8_t*)0x7fff001fefeb = t910;
    *(uint8_t*)0x7fff001fefea = t911;
    *(uint8_t*)0x7fff001fefe9 = t912;
    *(uint64_t*)0x7fff001fefe8 = v10144;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t913;
    *(uint8_t*)0x7fff001fefe6 = t914;
    *(uint8_t*)0x7fff001fefe5 = t915;
    *(uint8_t*)0x7fff001fefe4 = t916;
    *(uint8_t*)0x7fff001fefe3 = t917;
    *(uint8_t*)0x7fff001fefe2 = t918;
    *(uint8_t*)0x7fff001fefe1 = t919;
    *(uint64_t*)0x7fff001fefe0 = v10176;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t920;
    *(uint8_t*)0x7fff001fefde = t921;
    *(uint8_t*)0x7fff001fefdd = t922;
    *(uint8_t*)0x7fff001fefdc = t923;
    *(uint8_t*)0x7fff001fefdb = t924;
    *(uint8_t*)0x7fff001fefda = t925;
    *(uint8_t*)0x7fff001fefd9 = t926;
    *(uint64_t*)0x7fff001fefd8 = v10174;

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
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;
```
