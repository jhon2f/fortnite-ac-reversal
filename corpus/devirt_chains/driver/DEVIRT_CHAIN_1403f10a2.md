# Devirtualized pseudocode — chain driver_1403f10a2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f10a2` |
| seed | `0xdb971fa7099f8105` |
| insns_emulated | `4000` |
| expected_insns | `1853` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x82d64af29ae080a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1712 |
| raw mem_writes | 5951 |
| stmts after lifting | 3633 |
| constant-only writes before fold | 2140 |
| constant-only writes after fold  | 2140 |
| byte-stores coalesced | 170 |
| stmts killed by DCE | 1367 |
| CSE duplicate RHS avoided | 97 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.96 |

## Final register state (meta.final_regs)

```
   rax = 0x82d64af29ae07098
   rcx = 0xf41b50660d318485
   rdx = 0x995ec93be2f725e9
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x82d64af29ae080a8
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3789)
    t2 = (v3843 * v3797)
    t3 = (v3906 - v3851)
    t4 = (v3922 + v3851)
    t5 = (v3944 - v3930)
    t6 = (v3951 - v3938)
    t7 = (v3967 + v3959)
    t8 = (v3930 + v3938)
    t9 = (v4492 >> 0x2)
   t10 = zext<?>(v4527)
   t11 = zext<?>(v4536)
   t12 = zext<?>(v4544)
   t13 = zext<?>(v4573)
   t14 = zext<?>(v4582)
   t15 = zext<?>(v4600)
   t16 = zext<?>(v4608)
   t17 = zext<?>(v4617)
   t18 = zext<?>(v4625)
   t19 = zext<?>(v4667)
   t20 = zext<?>(v4679)
   t21 = zext<?>(v4687)
   t22 = zext<?>(v4698)
   t23 = zext<?>(v4706)
   t24 = zext<?>(v4715)
   t25 = zext<?>(v4725)
   t26 = concat(extract<63:16>(v4626), (extract<15:0>(v4625) + zext<?>(v4736)))
   t27 = zext<?>(v4750)
   t28 = zext<?>(v4753)
   t29 = concat(extract<63:16>(v4626), ((extract<15:0>(v4625) + zext<?>(v4736)) - zext<?>(v4764)))
   t30 = zext<?>(v4788)
   t31 = zext<?>(v4791)
   t32 = zext<?>(v4799)
   t33 = concat(0x0, (((~(v4816) & ~(v4820)) == 1) ? 0x1 : 0x0))
   t34 = concat(extract<63:16>(v4626), (((extract<15:0>(v4625) + zext<?>(v4736)) - zext<?>(v4764)) + zext<?>(v4835)))
   t35 = zext<?>(v4849)
   t36 = zext<?>(v4852)
   t37 = zext<?>(v4923)
   t38 = zext<?>(v5059)
   t39 = (v5197 * v3790)
   t40 = (v5211 - v5205)
   t41 = (v5205 + v5178)
   t42 = (v5243 - v5227)
   t43 = (v5250 - v5237)
   t44 = (v5266 + v5258)
   t45 = (v5227 + v5276)
   t46 = (v5278 + v5237)
   t47 = (v6251 ^ v6247)
   t48 = (v6253 * v6247)
   t49 = (v6264 >> 0x3c)
   t50 = (v6273 >> 0x20)
   t51 = (v6275 >> (zext<64>(extract<7:0>(v6266)) & 0x3f))
   t52 = (v6291 ^ v6289)
   t53 = (v6295 * v6289)
   t54 = (v6306 >> 0x3c)
   t55 = (v6315 >> 0x20)
   t56 = (v6317 >> (zext<64>(extract<7:0>(v6308)) & 0x3f))
   t57 = (v6282 ^ v6260)
   t58 = (v6331 * v6247)
   t59 = (v6324 ^ v6302)
   t60 = (v6342 * v6289)
   t61 = (v6355 ^ v6353)
   t62 = (v6357 * v6353)
   t63 = (v6368 >> 0x3c)
   t64 = (v6377 >> 0x20)
   t65 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
   t66 = (v6386 ^ v6364)
   t67 = (v6393 * v6353)
   t68 = (v6400 ^ v6349)
   t69 = (v6413 ^ v6411)
   t70 = (v6415 * v6411)
   t71 = (v6426 >> 0x3c)
   t72 = (v6435 >> 0x20)
   t73 = (v6437 >> (zext<64>(extract<7:0>(v6428)) & 0x3f))
   t74 = (v6451 ^ v6404)
   t75 = (v6444 ^ v6422)
   t76 = (v6460 * v6411)
   t77 = (v6467 ^ v6349)
   t78 = (v6478 ^ v6471)
   t79 = (v6480 | v6453)
   t80 = (v6496 ^ v6494)
   t81 = (v6498 * v6494)
   t82 = (v6509 >> 0x3c)
   t83 = (v6518 >> 0x20)
   t84 = (v6520 >> (zext<64>(extract<7:0>(v6511)) & 0x3f))
   t85 = (v6527 ^ v6505)
   t86 = (v6534 * v6494)
   t87 = (v6338 ^ v6349)
   t88 = (v6541 ^ v6349)
   t89 = (v6570 ^ v6563)
   t90 = (v6632 + v6545)
   t91 = (v6572 | v6487)
   t92 = concat(0x0, ((v6660 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6708)
   t94 = (v6640 * v6716)
   t95 = (v6626 - v6878)
   t96 = (v6901 + v6893)
   t97 = (v6893 + v7094)
   t98 = (v7112 - v6924)
   t99 = (v7122 + v7114)
  t100 = (v7138 - v7136)
  t101 = (v7188 + v7140)
  t102 = (v6893 + v7522)
  t103 = (v7540 - v6924)
  t104 = (v7572 + v7564)
  t105 = (v7584 + v6878)
  t106 = (v7592 + v7136)
  t107 = (v7618 + v7616)
  t108 = (v7733 | v6583)
  t109 = (v7742 * v7735)
  t110 = (v7763 - v7744)
  t111 = (v7723 - v7744)
  t112 = (v7771 + v7797)
  t113 = (v7787 - v7797)
  t114 = (v7882 - v7884)
  t115 = (v7894 * v7886)
  t116 = (v7900 - v7884)
  t117 = (v7902 - v7896)
  t118 = (v7886 - v7896)
  t119 = (v7896 + v7884)
  t120 = (v7926 + v7934)
  t121 = (v7918 - v7934)
  t122 = (v7997 * v7884)
  t123 = zext<?>(v8066)
  t124 = zext<?>(v8074)
  t125 = zext<?>(v8098)
  t126 = (v8115 >> 0x1c)
  t127 = zext<?>(v8142)
  t128 = zext<?>(v8145)
  t129 = concat(0x0, (((~(v8162) & ~(v8166)) == 1) ? 0x1 : 0x0))
  t130 = concat(0x0, (((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v8187)
  t132 = zext<?>(v8198)
  t133 = zext<?>(v8206)
  t134 = zext<?>(v8215)
  t135 = zext<?>(v8224)
  t136 = (v8216 << 0x1c)
  t137 = (v8064 >> 0x38)
  t138 = concat(0x0, extract<7:0>(v8246))
  t139 = concat(0x0, (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v8279)
  t141 = concat(extract<63:8>(v8280), ((v8293 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((((~(v8162) & ~(v8166)) == 1) ? 0x1 : 0x0) & ((v8293 == 1) ? 0x1 : 0x0)))
  t143 = concat(0x0, (((((~(v8162) & ~(v8166)) == 1) ? 0x1 : 0x0) & ((v8293 == 1) ? 0x1 : 0x0)) | (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0)))
  t144 = concat(0x0, (((~(v8313) & ~(v8317)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v8321)
  t146 = zext<?>(v8330)
  t147 = concat(extract<63:8>(v8331), ((v8344 == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, (extract<7:0>(v8246) + (((((~(v8162) & ~(v8166)) == 1) ? 0x1 : 0x0) & ((v8293 == 1) ? 0x1 : 0x0)) | (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0))))
  t149 = concat(0x0, ((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) & ((v8344 == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, (((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) & ((v8344 == 1) ? 0x1 : 0x0)) | (((~(v8313) & ~(v8317)) == 1) ? 0x1 : 0x0)))
  t151 = concat(0x0, ((((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) & ((v8344 == 1) ? 0x1 : 0x0)) | (((~(v8313) & ~(v8317)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8246)))
  t152 = concat(0x0, ((extract<7:0>(v8246) + (((((~(v8162) & ~(v8166)) == 1) ? 0x1 : 0x0) & ((v8293 == 1) ? 0x1 : 0x0)) | (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0))) - ((((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) & ((v8344 == 1) ? 0x1 : 0x0)) | (((~(v8313) & ~(v8317)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8246))))
  t153 = (v8394 & v8239)
  t154 = zext<?>(v8404)
  t155 = (v8405 << 0x38)
  t156 = (v8396 | v8407)
  t157 = (v8437 | v7731)
  t158 = (v8462 - v8414)
  t159 = (v8464 * v8444)
  t160 = (v8482 ^ v8478)
  t161 = (v8484 * v8478)
  t162 = (v8495 >> 0x3c)
  t163 = (v8504 >> 0x20)
  t164 = (v8506 >> (zext<64>(extract<7:0>(v8497)) & 0x3f))
  t165 = (v8476 + v8414)
  t166 = (v8513 ^ v8491)
  t167 = (v8539 * v8478)
  t168 = (v8552 ^ v8550)
  t169 = (v8554 * v8550)
  t170 = (v8565 >> 0x3c)
  t171 = (v8574 >> 0x20)
  t172 = (v8576 >> (zext<64>(extract<7:0>(v8567)) & 0x3f))
  t173 = (v8583 ^ v8561)
  t174 = (v8590 * v8550)
  t175 = (v8597 ^ v8546)
  t176 = (v8608 ^ v8601)
  t177 = (v8619 ^ v8617)
  t178 = (v8621 * v8617)
  t179 = (v8632 >> 0x3c)
  t180 = (v8641 >> 0x20)
  t181 = (v8643 >> (zext<64>(extract<7:0>(v8634)) & 0x3f))
  t182 = (v8650 ^ v8628)
  t183 = (v8657 * v8617)
  t184 = (v8664 ^ v8546)
  t185 = (v8675 ^ v8668)
  t186 = (v8686 ^ v8684)
  t187 = (v8688 * v8684)
  t188 = (v8699 >> 0x3c)
  t189 = (v8695 >> 0x20)
  t190 = (v8710 >> (zext<64>(extract<7:0>(v8703)) & 0x3f))
  t191 = (v8677 | v8610)
  t192 = (v8717 ^ v8701)
  t193 = (v8731 * v8684)
  t194 = (v8738 ^ v8546)
  t195 = (v8749 ^ v8742)
  t196 = (v8751 | v8724)
  t197 = concat(0x0, ((v8797 == 0) ? 0x1 : 0x0))
  t198 = zext<?>(v8801)
  t199 = (v8809 & v8820)
  t200 = (v8840 >> 0x26)
  t201 = (v8802 | v7735)
  t202 = (v8867 * v8772)
  t203 = (v8889 + v8874)
  t204 = zext<?>(v9582)
  t205 = zext<?>(v9593)
  t206 = zext<?>(v9704)
  t207 = zext<?>(v9743)
  t208 = zext<?>(v9766)
  t209 = zext<?>(v9774)
  t210 = zext<?>(v9785)
  t211 = zext<?>(v9798)
  t212 = zext<?>(v9808)
  t213 = zext<?>(v9817)
  t214 = zext<?>(v9828)
  t215 = zext<?>(v9904)
  t216 = zext<?>(v10092)
  t217 = zext<?>(v10107)
  t218 = zext<?>(v10122)
  t219 = zext<?>(v10141)
  t220 = zext<?>(v10156)
  t221 = zext<?>(v10171)
  t222 = (v10190 - v10192)
  t223 = (v10192 + v10202)
  t224 = (v10225 - v10217)
  t225 = zext<?>(v10456)
  t226 = zext<?>(v10498)
  t227 = concat(0x0, (((~(v10978) & ~(v10982)) == 1) ? 0x1 : 0x0))
  t228 = zext<?>(v11324)
  t229 = zext<?>(v11346)
  t230 = zext<?>(v11408)
  t231 = zext<?>(v11445)
  t232 = zext<?>(v11448)
  t233 = zext<?>(v11465)
  t234 = zext<?>(v11492)
  t235 = zext<?>(v11504)
  t236 = concat(0x0, (((~(v11525) & ~(v11529)) == 1) ? 0x1 : 0x0))
  t237 = zext<?>(v11545)
  t238 = zext<?>(v11562)
  t239 = zext<?>(v11611)
  t240 = zext<?>(v11644)
  t241 = zext<?>(v11661)
  t242 = zext<?>(v11678)
  t243 = zext<?>(v11778)
  t244 = zext<?>(v11787)
  t245 = (v11788 << 0x1d)
  t246 = (v11521 | v11796)
  t247 = (v11819 & v11803)
  t248 = (v11835 * v11828)
  t249 = (v11851 - v11843)
  t250 = (v11853 - v8874)
  t251 = (v11837 - v11869)
  t252 = (v11930 + v3073)
  t253 = (v11938 * v8444)
  t254 = (v11946 + v5773)
  t255 = (v11977 - v11975)
  t256 = (v11971 - v11975)
  t257 = (v11993 - v11989)
  t258 = (v12011 + v12001)
  t259 = (v11975 + v12027)
  t260 = -(v12027)
  t261 = (v12076 >> 0x26)
  t262 = (v12104 * v12078)
  t263 = (v12110 * v12078)
  t264 = (v12112 + v12074)
  t265 = (v12173 + v12106)
  t266 = (v12208 * v12212)
  t267 = (v12228 - v12218)
  t268 = (v12230 - v12218)
  t269 = (v12246 - v12242)
  t270 = (v12128 - v12218)
  t271 = (v12266 - v12242)
  t272 = (v12292 + v12284)
  t273 = (v12274 + v12242)
  t274 = (v12242 + v12214)
  t275 = (v12312 - v12304)
  t276 = (v12512 + v6545)
  t277 = (v12514 * v6709)
  t278 = (v12540 + v12522)
  t279 = (v12579 * v12212)
  t280 = (v12571 * v12212)
  t281 = (v12589 + v12585)
  t282 = (v12585 - v12599)
  t283 = (v12611 + v12603)
  t284 = (v12633 + v12625)
  t285 = (v12657 + v12655)
  t286 = (v12581 + v12528)
  t287 = (v12671 + v12599)
  t288 = (v12715 + v12713)
  t289 = (v12717 + v7632)
  t290 = (v12899 * v12897)
  t291 = (v12905 >> 0x20)
  t292 = (v12914 >> 0x3c)
  t293 = (v12907 >> (zext<64>(extract<7:0>(v12916)) & 0x3f))
  t294 = (v12923 ^ v12901)
  t295 = (v12930 * v12897)
  t296 = (v12937 ^ v12765)
  t297 = (v12961 * v12941)
  t298 = (v12967 ^ v12765)
  t299 = (v12969 ^ v12963)
  t300 = (v12941 * v12895)
  t301 = (v12987 - v12983)
  t302 = extract<63:56>(v2048)
  t303 = extract<55:48>(v2048)
  t304 = extract<47:40>(v2048)
  t305 = extract<39:32>(v2048)
  t306 = extract<31:24>(v2048)
  t307 = extract<23:16>(v2048)
  t308 = extract<15:8>(v2048)
  t309 = extract<63:56>(v2050)
  t310 = extract<55:48>(v2050)
  t311 = extract<47:40>(v2050)
  t312 = extract<39:32>(v2050)
  t313 = extract<31:24>(v2050)
  t314 = extract<23:16>(v2050)
  t315 = extract<15:8>(v2050)
  t316 = extract<63:56>(v2054)
  t317 = extract<55:48>(v2054)
  t318 = extract<47:40>(v2054)
  t319 = extract<39:32>(v2054)
  t320 = extract<31:24>(v2054)
  t321 = extract<23:16>(v2054)
  t322 = extract<15:8>(v2054)
  t323 = extract<63:56>(v2058)
  t324 = extract<55:48>(v2058)
  t325 = extract<47:40>(v2058)
  t326 = extract<39:32>(v2058)
  t327 = extract<31:24>(v2058)
  t328 = extract<23:16>(v2058)
  t329 = extract<15:8>(v2058)
  t330 = extract<63:56>(v2056)
  t331 = extract<55:48>(v2056)
  t332 = extract<47:40>(v2056)
  t333 = extract<39:32>(v2056)
  t334 = extract<31:24>(v2056)
  t335 = extract<23:16>(v2056)
  t336 = extract<15:8>(v2056)
  t337 = extract<63:56>(v2051)
  t338 = extract<55:48>(v2051)
  t339 = extract<47:40>(v2051)
  t340 = extract<39:32>(v2051)
  t341 = extract<31:24>(v2051)
  t342 = extract<23:16>(v2051)
  t343 = extract<15:8>(v2051)
  t344 = extract<63:56>(v2053)
  t345 = extract<55:48>(v2053)
  t346 = extract<47:40>(v2053)
  t347 = extract<39:32>(v2053)
  t348 = extract<31:24>(v2053)
  t349 = extract<23:16>(v2053)
  t350 = extract<15:8>(v2053)
  t351 = extract<63:56>(v2055)
  t352 = extract<55:48>(v2055)
  t353 = extract<47:40>(v2055)
  t354 = extract<39:32>(v2055)
  t355 = extract<31:24>(v2055)
  t356 = extract<23:16>(v2055)
  t357 = extract<15:8>(v2055)
  t358 = extract<63:56>(v2057)
  t359 = extract<55:48>(v2057)
  t360 = extract<47:40>(v2057)
  t361 = extract<39:32>(v2057)
  t362 = extract<31:24>(v2057)
  t363 = extract<23:16>(v2057)
  t364 = extract<15:8>(v2057)
  t365 = extract<63:56>(v2403)
  t366 = extract<55:48>(v2403)
  t367 = extract<47:40>(v2403)
  t368 = extract<39:32>(v2403)
  t369 = extract<31:24>(v2403)
  t370 = extract<23:16>(v2403)
  t371 = extract<15:8>(v2403)
  t372 = extract<63:56>(v2059)
  t373 = extract<55:48>(v2059)
  t374 = extract<47:40>(v2059)
  t375 = extract<39:32>(v2059)
  t376 = extract<31:24>(v2059)
  t377 = extract<23:16>(v2059)
  t378 = extract<15:8>(v2059)
  t379 = extract<63:56>(v2049)
  t380 = extract<55:48>(v2049)
  t381 = extract<47:40>(v2049)
  t382 = extract<39:32>(v2049)
  t383 = extract<31:24>(v2049)
  t384 = extract<23:16>(v2049)
  t385 = extract<15:8>(v2049)
  t386 = extract<63:56>(v2989)
  t387 = extract<55:48>(v2989)
  t388 = extract<47:40>(v2989)
  t389 = extract<39:32>(v2989)
  t390 = extract<31:24>(v2989)
  t391 = extract<23:16>(v2989)
  t392 = extract<15:8>(v2989)
  t393 = extract<63:56>(v3008)
  t394 = extract<55:48>(v3008)
  t395 = extract<47:40>(v3008)
  t396 = extract<39:32>(v3008)
  t397 = extract<31:24>(v3008)
  t398 = extract<23:16>(v3008)
  t399 = extract<15:8>(v3008)
  t400 = extract<63:56>(v3021)
  t401 = extract<55:48>(v3021)
  t402 = extract<47:40>(v3021)
  t403 = extract<39:32>(v3021)
  t404 = extract<31:24>(v3021)
  t405 = extract<23:16>(v3021)
  t406 = extract<15:8>(v3021)
  t407 = extract<63:56>(v3034)
  t408 = extract<55:48>(v3034)
  t409 = extract<47:40>(v3034)
  t410 = extract<39:32>(v3034)
  t411 = extract<31:24>(v3034)
  t412 = extract<23:16>(v3034)
  t413 = extract<15:8>(v3034)
  t414 = extract<63:56>(v3047)
  t415 = extract<55:48>(v3047)
  t416 = extract<47:40>(v3047)
  t417 = extract<39:32>(v3047)
  t418 = extract<31:24>(v3047)
  t419 = extract<23:16>(v3047)
  t420 = extract<15:8>(v3047)
  t421 = extract<63:56>(v3073)
  t422 = extract<55:48>(v3073)
  t423 = extract<47:40>(v3073)
  t424 = extract<39:32>(v3073)
  t425 = extract<31:24>(v3073)
  t426 = extract<23:16>(v3073)
  t427 = extract<15:8>(v3073)
  t428 = extract<63:56>(v3086)
  t429 = extract<55:48>(v3086)
  t430 = extract<47:40>(v3086)
  t431 = extract<39:32>(v3086)
  t432 = extract<31:24>(v3086)
  t433 = extract<23:16>(v3086)
  t434 = extract<15:8>(v3086)
  t435 = extract<63:56>(v3099)
  t436 = extract<55:48>(v3099)
  t437 = extract<47:40>(v3099)
  t438 = extract<39:32>(v3099)
  t439 = extract<31:24>(v3099)
  t440 = extract<23:16>(v3099)
  t441 = extract<15:8>(v3099)
  t442 = extract<63:56>(v3112)
  t443 = extract<55:48>(v3112)
  t444 = extract<47:40>(v3112)
  t445 = extract<39:32>(v3112)
  t446 = extract<31:24>(v3112)
  t447 = extract<23:16>(v3112)
  t448 = extract<15:8>(v3112)
  t449 = extract<63:56>(v3125)
  t450 = extract<55:48>(v3125)
  t451 = extract<47:40>(v3125)
  t452 = extract<39:32>(v3125)
  t453 = extract<31:24>(v3125)
  t454 = extract<23:16>(v3125)
  t455 = extract<15:8>(v3125)
  t456 = extract<63:56>(v3138)
  t457 = extract<55:48>(v3138)
  t458 = extract<47:40>(v3138)
  t459 = extract<39:32>(v3138)
  t460 = extract<31:24>(v3138)
  t461 = extract<23:16>(v3138)
  t462 = extract<15:8>(v3138)
  t463 = (extract<31:0>(v3787) >> 0x1f)
  t464 = extract<63:56>(v3790)
  t465 = extract<55:48>(v3790)
  t466 = extract<47:40>(v3790)
  t467 = extract<39:32>(v3790)
  t468 = extract<31:24>(v3789)
  t469 = extract<23:16>(v3789)
  t470 = extract<15:8>(v3789)
  t471 = (extract<31:0>(v4494) * 0xfe3aff9d)
  t472 = (0xe76f8cca & v4527)
  t473 = extract<31:0>((v4016 + v4528))
  t474 = extract<63:56>(v4528)
  t475 = extract<55:48>(v4528)
  t476 = extract<47:40>(v4528)
  t477 = extract<39:32>(v4528)
  t478 = extract<31:24>(v4527)
  t479 = extract<23:16>(v4527)
  t480 = extract<15:8>(v4527)
  t481 = (v4544 - v4536)
  t482 = (v4573 - v4536)
  t483 = (v4527 >> 0x14)
  t484 = (v4600 + 0xe76)
  t485 = (v4536 >> 0x13)
  t486 = (v4608 - v4617)
  t487 = (v4544 & 0xfffff)
  t488 = (v4582 & 0x6460)
  t489 = (0x6460 + v4582)
  t490 = (v4582 & 0xfffff)
  t491 = (v4679 + v4679)
  t492 = (v4687 & 0xfffff)
  t493 = -(v4706)
  t494 = (v4667 - 0xf8cca)
  t495 = extract<31:0>((v4583 + v4726))
  t496 = (v4750 + 0x6460)
  t497 = (v4667 - v4698)
  t498 = extract<31:0>(v4770)
  t499 = (v4788 & 0xe4)
  t500 = (v4753 & 0xfffff)
  t501 = (v4799 - v4715)
  t502 = (v4715 - v4698)
  t503 = extract<31:0>((v4822 + (v4792 * 0x2)))
  t504 = (extract<31:0>(v4841) - v4849)
  t505 = (v4852 << 0x14)
  t506 = extract<31:0>((0xffffffff8e400000 + (v4924 + v4800)))
  t507 = extract<31:24>((0xffffffff8e400000 + (v4924 + v4800)))
  t508 = extract<23:16>((0xffffffff8e400000 + (v4924 + v4800)))
  t509 = extract<15:8>((0xffffffff8e400000 + (v4924 + v4800)))
  t510 = extract<63:56>(v6545)
  t511 = extract<55:48>(v6545)
  t512 = extract<47:40>(v6545)
  t513 = extract<39:32>(v6545)
  t514 = extract<31:24>(v6545)
  t515 = extract<23:16>(v6545)
  t516 = extract<15:8>(v6545)
  t517 = (extract<31:0>(v6664) & 0x1)
  t518 = extract<63:56>(v6709)
  t519 = extract<55:48>(v6709)
  t520 = extract<47:40>(v6709)
  t521 = extract<39:32>(v6709)
  t522 = extract<31:24>(v6708)
  t523 = extract<23:16>(v6708)
  t524 = extract<15:8>(v6708)
  t525 = extract<63:56>(v7632)
  t526 = extract<55:48>(v7632)
  t527 = extract<47:40>(v7632)
  t528 = extract<39:32>(v7632)
  t529 = extract<31:24>(v7632)
  t530 = extract<23:16>(v7632)
  t531 = extract<15:8>(v7632)
  t532 = extract<63:56>(v7735)
  t533 = extract<55:48>(v7735)
  t534 = extract<47:40>(v7735)
  t535 = extract<39:32>(v7735)
  t536 = extract<31:24>(v7735)
  t537 = extract<23:16>(v7735)
  t538 = extract<15:8>(v7735)
  t539 = extract<63:56>(v7863)
  t540 = extract<55:48>(v7863)
  t541 = extract<47:40>(v7863)
  t542 = extract<39:32>(v7863)
  t543 = extract<31:24>(v7863)
  t544 = extract<23:16>(v7863)
  t545 = extract<15:8>(v7863)
  t546 = extract<63:56>(v7958)
  t547 = extract<55:48>(v7958)
  t548 = extract<47:40>(v7958)
  t549 = extract<39:32>(v7958)
  t550 = extract<31:24>(v7958)
  t551 = extract<23:16>(v7958)
  t552 = extract<15:8>(v7958)
  t553 = extract<63:56>(v8041)
  t554 = extract<55:48>(v8041)
  t555 = extract<47:40>(v8041)
  t556 = extract<39:32>(v8041)
  t557 = extract<31:24>(v8041)
  t558 = extract<23:16>(v8041)
  t559 = extract<15:8>(v8041)
  t560 = extract<31:0>(v8064)
  t561 = (v8074 & 0xfffffff)
  t562 = extract<31:0>(v8117)
  t563 = -(v8098)
  t564 = (v8142 + extract<31:0>(v8168))
  t565 = (v8187 & 0xfffffff)
  t566 = (v8187 - v8145)
  t567 = (v8206 - extract<31:0>(v8185))
  t568 = (0xfffffff & v8215)
  t569 = -(v8198)
  t570 = (extract<31:0>(v8117) + extract<31:0>(v8168))
  t571 = (v8279 & 0xfffffff)
  t572 = (v8224 - v8198)
  t573 = (v8145 + extract<31:0>(v8185))
  t574 = -(v8321)
  t575 = (v8330 & 0xfffffff)
  t576 = ((extract<7:0>(v8246) + (((((~(v8162) & ~(v8166)) == 1) ? 0x1 : 0x0) & ((v8293 == 1) ? 0x1 : 0x0)) | (((~(v8271) & ~(v8275)) == 1) ? 0x1 : 0x0))) - ((((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) & ((v8344 == 1) ? 0x1 : 0x0)) | (((~(v8313) & ~(v8317)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v8246)))
  t577 = zext<?>(v8403)
  t578 = extract<63:56>(v8444)
  t579 = extract<55:48>(v8444)
  t580 = extract<47:40>(v8444)
  t581 = extract<39:32>(v8444)
  t582 = extract<31:24>(v8444)
  t583 = extract<23:16>(v8444)
  t584 = extract<15:8>(v8444)
  t585 = extract<63:56>(v8520)
  t586 = extract<55:48>(v8520)
  t587 = extract<47:40>(v8520)
  t588 = extract<39:32>(v8520)
  t589 = extract<31:24>(v8520)
  t590 = extract<23:16>(v8520)
  t591 = extract<15:8>(v8520)
  t592 = (extract<31:0>(v8799) & v3789)
  t593 = extract<63:56>(v8874)
  t594 = extract<55:48>(v8874)
  t595 = extract<47:40>(v8874)
  t596 = extract<39:32>(v8874)
  t597 = extract<31:24>(v8874)
  t598 = extract<23:16>(v8874)
  t599 = extract<15:8>(v8874)
  t600 = extract<63:56>(v8893)
  t601 = extract<55:48>(v8893)
  t602 = extract<47:40>(v8893)
  t603 = extract<39:32>(v8893)
  t604 = extract<31:24>(v8893)
  t605 = extract<23:16>(v8893)
  t606 = extract<15:8>(v8893)
  t607 = extract<31:0>((v9517 + v9580))
  t608 = (v9582 - 0xcedf1994)
  t609 = (v9593 - 0xcedf1994)
  t610 = extract<31:0>((v9705 + v9741))
  t611 = (v9704 & 0x51cc2177)
  t612 = (v9766 + v9766)
  t613 = (v9743 - v9774)
  t614 = (v9785 & 0x37a5ea9)
  t615 = (v9785 + 0x37a5ea9)
  t616 = (v9798 + v9798)
  t617 = (v9808 - v9817)
  t618 = (v4527 & 0x1fffffff)
  t619 = extract<31:24>(v9904)
  t620 = extract<23:16>(v9904)
  t621 = extract<15:8>(v9904)
  t622 = extract<7:0>(v9904)
  t623 = (v9743 & 0x1fffffff)
  t624 = extract<31:24>(v10092)
  t625 = extract<23:16>(v10092)
  t626 = extract<15:8>(v10092)
  t627 = extract<7:0>(v10092)
  t628 = (v9704 & 0x1fffffff)
  t629 = extract<31:24>(v10107)
  t630 = extract<23:16>(v10107)
  t631 = extract<15:8>(v10107)
  t632 = extract<7:0>(v10107)
  t633 = extract<63:56>(v10123)
  t634 = extract<55:48>(v10123)
  t635 = extract<47:40>(v10123)
  t636 = extract<39:32>(v10123)
  t637 = extract<31:24>(v10122)
  t638 = extract<23:16>(v10122)
  t639 = extract<15:8>(v10122)
  t640 = (v9785 & 0x1fffffff)
  t641 = extract<31:24>(v10141)
  t642 = extract<23:16>(v10141)
  t643 = extract<15:8>(v10141)
  t644 = extract<7:0>(v10141)
  t645 = (v9808 & 0x1fffffff)
  t646 = extract<31:24>(v10156)
  t647 = extract<23:16>(v10156)
  t648 = extract<15:8>(v10156)
  t649 = extract<7:0>(v10156)
  t650 = (v9828 & 0x1fffffff)
  t651 = extract<63:56>(v10172)
  t652 = extract<55:48>(v10172)
  t653 = extract<47:40>(v10172)
  t654 = extract<39:32>(v10172)
  t655 = extract<31:24>(v10171)
  t656 = extract<23:16>(v10171)
  t657 = extract<15:8>(v10171)
  t658 = extract<63:56>(v10202)
  t659 = extract<55:48>(v10202)
  t660 = extract<47:40>(v10202)
  t661 = extract<39:32>(v10202)
  t662 = extract<31:24>(v10202)
  t663 = extract<23:16>(v10202)
  t664 = extract<15:8>(v10202)
  t665 = extract<63:56>(v10250)
  t666 = extract<55:48>(v10250)
  t667 = extract<47:40>(v10250)
  t668 = extract<39:32>(v10250)
  t669 = extract<31:24>(v10250)
  t670 = extract<23:16>(v10250)
  t671 = extract<15:8>(v10250)
  t672 = (v4527 >> 0x1d)
  t673 = (v10456 + 0x1c)
  t674 = extract<31:24>(v10498)
  t675 = extract<23:16>(v10498)
  t676 = extract<15:8>(v10498)
  t677 = extract<7:0>(v10498)
  t678 = (v9904 - v10107)
  t679 = extract<31:0>(v10984)
  t680 = (v4527 >> 0x1c)
  t681 = (v10122 >> 0x1c)
  t682 = (v10498 - 0xe)
  t683 = (v11408 + v11445)
  t684 = (v11448 - 0xe)
  t685 = extract<31:0>((v11347 + (v11484 * 0x2)))
  t686 = (v11492 & 0x5)
  t687 = (v10171 - v10156)
  t688 = (v10092 - v10141)
  t689 = ((extract<31:0>(v11531) + v11504) + zext<?>(v11539))
  t690 = (0x2 + v10498)
  t691 = (v11562 - 0xe)
  t692 = (v11611 + v11445)
  t693 = (v11644 - 0xe)
  t694 = (v10092 - 0x11cc2177)
  t695 = (v11661 + zext<?>(v11672))
  t696 = (v10156 - v10141)
  t697 = extract<63:56>(v11713)
  t698 = extract<55:48>(v11713)
  t699 = extract<47:40>(v11713)
  t700 = extract<39:32>(v11713)
  t701 = extract<31:24>(v11713)
  t702 = extract<23:16>(v11713)
  t703 = extract<15:8>(v11713)
  t704 = extract<63:56>(v11726)
  t705 = extract<55:48>(v11726)
  t706 = extract<47:40>(v11726)
  t707 = extract<39:32>(v11726)
  t708 = extract<31:24>(v11726)
  t709 = extract<23:16>(v11726)
  t710 = extract<15:8>(v11726)
  t711 = extract<63:56>(v11739)
  t712 = extract<55:48>(v11739)
  t713 = extract<47:40>(v11739)
  t714 = extract<39:32>(v11739)
  t715 = extract<31:24>(v11739)
  t716 = extract<23:16>(v11739)
  t717 = extract<15:8>(v11739)
  t718 = extract<63:56>(v11752)
  t719 = extract<55:48>(v11752)
  t720 = extract<47:40>(v11752)
  t721 = extract<39:32>(v11752)
  t722 = extract<31:24>(v11752)
  t723 = extract<23:16>(v11752)
  t724 = extract<15:8>(v11752)
  t725 = extract<63:56>(v11765)
  t726 = extract<55:48>(v11765)
  t727 = extract<47:40>(v11765)
  t728 = extract<39:32>(v11765)
  t729 = extract<31:24>(v11765)
  t730 = extract<23:16>(v11765)
  t731 = extract<15:8>(v11765)
  t732 = (v11678 + zext<?>(v11705))
  t733 = (v11778 - v11545)
  t734 = extract<63:56>(v11907)
  t735 = extract<55:48>(v11907)
  t736 = extract<47:40>(v11907)
  t737 = extract<39:32>(v11907)
  t738 = extract<31:24>(v11907)
  t739 = extract<23:16>(v11907)
  t740 = extract<15:8>(v11907)
  t741 = extract<63:56>(v11950)
  t742 = extract<55:48>(v11950)
  t743 = extract<47:40>(v11950)
  t744 = extract<39:32>(v11950)
  t745 = extract<31:24>(v11950)
  t746 = extract<23:16>(v11950)
  t747 = extract<15:8>(v11950)
  t748 = extract<63:56>(v12085)
  t749 = extract<55:48>(v12085)
  t750 = extract<47:40>(v12085)
  t751 = extract<39:32>(v12085)
  t752 = extract<31:24>(v12085)
  t753 = extract<23:16>(v12085)
  t754 = extract<15:8>(v12085)
  t755 = extract<63:56>(v12177)
  t756 = extract<55:48>(v12177)
  t757 = extract<47:40>(v12177)
  t758 = extract<39:32>(v12177)
  t759 = extract<31:24>(v12177)
  t760 = extract<23:16>(v12177)
  t761 = extract<15:8>(v12177)
  t762 = extract<63:56>(v12362)
  t763 = extract<55:48>(v12362)
  t764 = extract<47:40>(v12362)
  t765 = extract<39:32>(v12362)
  t766 = extract<31:24>(v12362)
  t767 = extract<23:16>(v12362)
  t768 = extract<15:8>(v12362)
  t769 = extract<63:56>(v12548)
  t770 = extract<55:48>(v12548)
  t771 = extract<47:40>(v12548)
  t772 = extract<39:32>(v12548)
  t773 = extract<31:24>(v12548)
  t774 = extract<23:16>(v12548)
  t775 = extract<15:8>(v12548)
  t776 = extract<63:56>(v12771)
  t777 = extract<55:48>(v12771)
  t778 = extract<47:40>(v12771)
  t779 = extract<39:32>(v12771)
  t780 = extract<31:24>(v12771)
  t781 = extract<23:16>(v12771)
  t782 = extract<15:8>(v12771)
  t783 = extract<63:56>(v12779)
  t784 = extract<55:48>(v12779)
  t785 = extract<47:40>(v12779)
  t786 = extract<39:32>(v12779)
  t787 = extract<31:24>(v12779)
  t788 = extract<23:16>(v12779)
  t789 = extract<15:8>(v12779)
  t790 = extract<63:56>(v12811)
  t791 = extract<55:48>(v12811)
  t792 = extract<47:40>(v12811)
  t793 = extract<39:32>(v12811)
  t794 = extract<31:24>(v12811)
  t795 = extract<23:16>(v12811)
  t796 = extract<15:8>(v12811)
  t797 = extract<63:56>(v12809)
  t798 = extract<55:48>(v12809)
  t799 = extract<47:40>(v12809)
  t800 = extract<39:32>(v12809)
  t801 = extract<31:24>(v12809)
  t802 = extract<23:16>(v12809)
  t803 = extract<15:8>(v12809)
  t804 = extract<63:56>(v12815)
  t805 = extract<55:48>(v12815)
  t806 = extract<47:40>(v12815)
  t807 = extract<39:32>(v12815)
  t808 = extract<31:24>(v12815)
  t809 = extract<23:16>(v12815)
  t810 = extract<15:8>(v12815)
  t811 = extract<7:0>(v12989)
  t812 = (0x2 * extract<7:0>(v12989))
  t813 = (0x3 * extract<7:0>(v12989))
  t814 = (0x4 * extract<7:0>(v12989))
  t815 = (0x5 * extract<7:0>(v12989))
  t816 = (0x6 * extract<7:0>(v12989))
  t817 = (0x7 * extract<7:0>(v12989))
  t818 = (0x8 * extract<7:0>(v12989))
  t819 = (0x9 * extract<7:0>(v12989))
  t820 = (0xa * extract<7:0>(v12989))
  t821 = (0xb * extract<7:0>(v12989))
  t822 = (0xc * extract<7:0>(v12989))
  t823 = (0xd * extract<7:0>(v12989))
  t824 = (0xe * extract<7:0>(v12989))
  t825 = (0xf * extract<7:0>(v12989))
  t826 = (0x10 * extract<7:0>(v12989))
  t827 = (0x11 * extract<7:0>(v12989))
  t828 = (0x12 * extract<7:0>(v12989))
  t829 = (0x13 * extract<7:0>(v12989))
  t830 = (0x14 * extract<7:0>(v12989))
  t831 = (0x15 * extract<7:0>(v12989))
  t832 = (0x16 * extract<7:0>(v12989))
  t833 = (0x17 * extract<7:0>(v12989))
  t834 = (0x18 * extract<7:0>(v12989))
  t835 = (0x19 * extract<7:0>(v12989))
  t836 = (0x1a * extract<7:0>(v12989))
  t837 = (0x1b * extract<7:0>(v12989))
  t838 = (0x1c * extract<7:0>(v12989))
  t839 = (0x1d * extract<7:0>(v12989))
  t840 = (0x1e * extract<7:0>(v12989))
  t841 = (0x1f * extract<7:0>(v12989))
  t842 = (0x20 * extract<7:0>(v12989))
  t843 = (0x21 * extract<7:0>(v12989))
  t844 = (0x22 * extract<7:0>(v12989))
  t845 = (0x23 * extract<7:0>(v12989))
  t846 = (0x24 * extract<7:0>(v12989))
  t847 = (0x25 * extract<7:0>(v12989))
  t848 = (0x26 * extract<7:0>(v12989))
  t849 = (0x27 * extract<7:0>(v12989))
  t850 = (0x28 * extract<7:0>(v12989))
  t851 = (0x29 * extract<7:0>(v12989))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140f24702: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e2ca98: mov rbp, rsp
    rbp = v2770;

    // 0x141e2caa2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e2caad: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141e2cabc: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141e2cae8: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141e2cb32: mov rdx, rsi
    rdx = v2805;

    // 0x141e2cb6c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141e2cb85: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141e2cb91: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141e2cb9a: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141e2cba6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141e2cbb5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141e2cbc4: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141e2cbd3: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141e2cbe2: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141e2cbf1: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141e2cc00: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141e2cc0f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141e2cd39: mov rax, qword ptr [rbp - 0xe0]
    rax = v3060;

    // 0x141e2cd67: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2818;

    // 0x141e2cdf5: mov r13, qword ptr [rbp - 0x30]
    r13 = v2851;

    // 0x141e2ce1a: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3073;

    // 0x141e2ce21: shr esi, 0x1f
    rsi = t1;

    // 0x141e2ce24: mov rdi, rsi
    rdi = v3790;

    // 0x141e2ce32: mov rax, qword ptr [rbp - 0xb0]
    rax = v2805;

    // 0x141e2ce53: imul rsi, rdi
    rsi = t2;

    // 0x141e2ce82: sub r9, rsi
    r9 = t3;

    // 0x141e2ce88: add rdx, rsi
    rdx = t4;

    // 0x141e2ce8b: imul r9, rdi
    r9 = v3914;

    // 0x141e2ce9c: sub rsi, rdx
    rsi = t5;

    // 0x141e2ce9f: sub rsi, r9
    rsi = t6;

    // 0x141e2ceac: add rbx, rsi
    rbx = t7;

    // 0x141e2ceaf: add rdx, r9
    rdx = t8;

    // 0x141e2ceb6: add rdx, rbx
    rdx = v3977;

    // 0x141e2cef9: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2925;

    // 0x141e2cf70: mov r12, r11
    r12 = v3621;

    // 0x141e2cf83: mov rcx, rsi
    rcx = v4014;

    // 0x141e2cf93: mov rbx, rsi
    rbx = v4014;

    // 0x141e2cfb9: mov rdi, r13
    rdi = v3756;

    // 0x141e2d041: mov r9, rcx
    r9 = v4482;

    // 0x141e2d044: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3112;

    // 0x141e2d04b: shr rsi, 2
    rsi = t9;

    // 0x141e2d052: mov r14, r12
    r14 = v4173;

    // 0x141e2d062: imul esi, eax
    rsi = t10;

    // 0x141e2d065: mov rcx, r8
    rcx = v4016;

    // 0x141e2d06a: and edx, esi
    rdx = t11;

    // 0x141e2d06c: lea eax, [r8 + rsi]
    rax = t12;

    // 0x141e2d070: mov r12, rsi
    r12 = v4528;

    // 0x141e2d081: mov ecx, eax
    rcx = t12;

    // 0x141e2d083: sub eax, edx
    rax = t13;

    // 0x141e2d085: sub eax, edx
    rax = t14;

    // 0x141e2d08d: shr r12d, 0x14
    r12 = t15;

    // 0x141e2d091: add r12d, esi
    r12 = t16;

    // 0x141e2d094: shr edx, 0x13
    rdx = t17;

    // 0x141e2d097: sub r12d, edx
    r12 = t18;

    // 0x141e2d0b2: and ecx, r8d
    rcx = t19;

    // 0x141e2d0ba: mov r9d, eax
    r9 = t14;

    // 0x141e2d0bd: and r9d, esi
    r9 = t20;

    // 0x141e2d0c0: add esi, eax
    rsi = t21;

    // 0x141e2d0c2: mov ebx, eax
    rbx = t14;

    // 0x141e2d0c4: and ebx, r8d
    rbx = t22;

    // 0x141e2d0c7: add r9d, r9d
    r9 = t23;

    // 0x141e2d0ca: and esi, r8d
    rsi = t24;

    // 0x141e2d0d2: neg r9d
    r9 = t25;

    // 0x141e2d0d7: adc r12w, 0
    r12 = t26;

    // 0x141e2d0dc: lea r8d, [rax + r9]
    r8 = t27;

    // 0x141e2d0e0: add r8d, 0x6460
    r8 = t28;

    // 0x141e2d0e9: sbb r12w, 0
    r12 = t29;

    // 0x141e2d0f7: mov ecx, r12d
    rcx = t30;

    // 0x141e2d0fa: and ecx, 0xe4
    rcx = t31;

    // 0x141e2d100: and r8d, edi
    r8 = t32;

    // 0x141e2d109: seta r9b
    r9 = t33;

    // 0x141e2d11a: adc r12w, 0
    r12 = t34;

    // 0x141e2d11f: lea eax, [r9 + rcx*2]
    rax = t35;

    // 0x141e2d123: sub r12d, eax
    r12 = t36;

    // 0x141e2d143: mov rax, qword ptr [rbp - 0x50]
    rax = v4018;

    // 0x141e2d149: mov r9, qword ptr [rbp - 0x70]
    r9 = v3999;

    // 0x141e2d154: mov rsi, rax
    rsi = v4888;

    // 0x141e2d15e: shl r12d, 0x14
    r12 = t37;

    // 0x141e2d162: mov r10, qword ptr [rbp - 0x30]
    r10 = v2851;

    // 0x141e2d16c: mov rax, rsi
    rax = v4903;

    // 0x141e2d1b9: lea esi, [r12 + r8 - 0x71c00000]
    rsi = t38;

    // 0x141e2d1e2: mov r8, qword ptr [rbp - 0x20]
    r8 = v4641;

    // 0x141e2d218: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2818;

    // 0x141e2d22f: mov r15, qword ptr [rbp - 0x88]
    r15 = v3814;

    // 0x141e2d239: imul r15, qword ptr [rbp - 0x68]
    r15 = t39;

    // 0x141e2d23e: mov r13, qword ptr [rbp - 0x80]
    r13 = v3887;

    // 0x141e2d245: sub rax, r15
    rax = t40;

    // 0x141e2d248: add r15, rcx
    r15 = t41;

    // 0x141e2d24b: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3872;

    // 0x141e2d252: imul rax, r9
    rax = v5219;

    // 0x141e2d263: sub rcx, r15
    rcx = t42;

    // 0x141e2d266: sub rcx, rax
    rcx = t43;

    // 0x141e2d273: add rdx, rcx
    rdx = t44;

    // 0x141e2d276: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2805;

    // 0x141e2d27d: add r15, rcx
    r15 = t45;

    // 0x141e2d280: add r15, rax
    r15 = t46;

    // 0x141e2d287: mov r12, r10
    r12 = v4931;

    // 0x141e2d28a: add r15, rdx
    r15 = v5286;

    // 0x141e2d2b2: mov rax, qword ptr [rbp - 0x10]
    rax = v4033;

    // 0x141e2d2bd: mov r8, rdx
    r8 = v5342;

    // 0x141e2d2c7: mov r10, rax
    r10 = v5346;

    // 0x141e2d373: mov rcx, r13
    rcx = v5209;

    // 0x141e2d386: mov r15, r9
    r15 = v5235;

    // 0x141e2d389: imul rdx, r9
    rdx = v5680;

    // 0x141e2d38d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2805;

    // 0x141e2d3e4: imul rax, r15
    rax = v5792;

    // 0x141e2d3f9: mov r10, qword ptr [rbp - 0x178]
    r10 = v2853;

    // 0x141e2d40a: mov rcx, rdx
    rcx = v5830;

    // 0x141e2d40d: mov r8, rdx
    r8 = v5830;

    // 0x141e2d420: imul rdx, r15
    rdx = v5852;

    // 0x141e2d459: imul rdx, r15
    rdx = v5914;

    // 0x141e2d485: mov rax, r13
    rax = v5209;

    // 0x141e2d498: imul rcx, r15
    rcx = v5978;

    // 0x141e2d4cf: imul rsi, rdi
    rsi = v6036;

    // 0x141e2d4fd: add rcx, r8
    rcx = v6091;

    // 0x141e2d52a: imul r8, rdi
    r8 = v6139;

    // 0x141e2d53b: mov rbx, r14
    rbx = v5176;

    // 0x141e2d56b: add rsi, r9
    rsi = v6214;

    // 0x141e2d586: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3008;

    // 0x141e2d58d: mov r8, rdx
    r8 = v6249;

    // 0x141e2d590: xor r8, rsi
    r8 = t47;

    // 0x141e2d593: imul r8, rsi
    r8 = t48;

    // 0x141e2d597: mov rcx, r8
    rcx = v6260;

    // 0x141e2d59a: shr rcx, 0x3c
    rcx = t49;

    // 0x141e2d59e: mov r11, r8
    r11 = v6260;

    // 0x141e2d5a1: shr r11, 0x20
    r11 = t50;

    // 0x141e2d5a5: shr r11, cl
    r11 = t51;

    // 0x141e2d5b2: mov r10, rdx
    r10 = v6249;

    // 0x141e2d5b5: mov r14, rdx
    r14 = v6249;

    // 0x141e2d5b8: xor r10, r9
    r10 = t52;

    // 0x141e2d5bb: imul r10, r9
    r10 = t53;

    // 0x141e2d5bf: mov rcx, r10
    rcx = v6302;

    // 0x141e2d5c2: shr rcx, 0x3c
    rcx = t54;

    // 0x141e2d5c6: mov rdx, r10
    rdx = v6302;

    // 0x141e2d5c9: shr rdx, 0x20
    rdx = t55;

    // 0x141e2d5cd: shr rdx, cl
    rdx = t56;

    // 0x141e2d5d0: xor r11, r8
    r11 = t57;

    // 0x141e2d5d3: imul r11, rsi
    r11 = t58;

    // 0x141e2d5d7: xor rdx, r10
    rdx = t59;

    // 0x141e2d5da: imul rdx, r9
    rdx = t60;

    // 0x141e2d5e8: mov r9, r14
    r9 = v6293;

    // 0x141e2d5eb: xor r9, r8
    r9 = t61;

    // 0x141e2d5ee: imul r9, r8
    r9 = t62;

    // 0x141e2d5f2: mov rcx, r9
    rcx = v6364;

    // 0x141e2d5f5: shr rcx, 0x3c
    rcx = t63;

    // 0x141e2d5f9: mov rsi, r9
    rsi = v6364;

    // 0x141e2d5fc: shr rsi, 0x20
    rsi = t64;

    // 0x141e2d600: shr rsi, cl
    rsi = t65;

    // 0x141e2d603: xor rsi, r9
    rsi = t66;

    // 0x141e2d606: imul rsi, r8
    rsi = t67;

    // 0x141e2d60a: xor rsi, rdx
    rsi = t68;

    // 0x141e2d617: mov r9, r14
    r9 = v6293;

    // 0x141e2d61a: xor r9, r8
    r9 = t69;

    // 0x141e2d61d: imul r9, r8
    r9 = t70;

    // 0x141e2d621: mov rcx, r9
    rcx = v6422;

    // 0x141e2d624: shr rcx, 0x3c
    rcx = t71;

    // 0x141e2d628: mov r10, r9
    r10 = v6422;

    // 0x141e2d62b: shr r10, 0x20
    r10 = t72;

    // 0x141e2d62f: shr r10, cl
    r10 = t73;

    // 0x141e2d63c: xor rcx, rsi
    rcx = t74;

    // 0x141e2d63f: xor r10, r9
    r10 = t75;

    // 0x141e2d642: imul r10, r8
    r10 = t76;

    // 0x141e2d646: xor r10, rdx
    r10 = t77;

    // 0x141e2d653: xor r9, r10
    r9 = t78;

    // 0x141e2d656: or r9, rcx
    r9 = t79;

    // 0x141e2d663: mov r8, r14
    r8 = v6293;

    // 0x141e2d666: xor r8, rsi
    r8 = t80;

    // 0x141e2d669: imul r8, rsi
    r8 = t81;

    // 0x141e2d66d: mov rcx, r8
    rcx = v6505;

    // 0x141e2d670: shr rcx, 0x3c
    rcx = t82;

    // 0x141e2d674: mov r10, r8
    r10 = v6505;

    // 0x141e2d677: shr r10, 0x20
    r10 = t83;

    // 0x141e2d67b: shr r10, cl
    r10 = t84;

    // 0x141e2d67e: xor r10, r8
    r10 = t85;

    // 0x141e2d681: imul r10, rsi
    r10 = t86;

    // 0x141e2d685: xor r11, rdx
    r11 = t87;

    // 0x141e2d68f: xor r10, rdx
    r10 = t88;

    // 0x141e2d69c: xor rcx, r10
    rcx = t89;

    // 0x141e2d69f: mov r13, rbx
    r13 = v6160;

    // 0x141e2d6b6: mov rax, r10
    rax = v6583;

    // 0x141e2d6b9: imul rax, rdx
    rax = v6601;

    // 0x141e2d6d5: imul rbx, r10
    rbx = v6624;

    // 0x141e2d6e6: add r10, r11
    r10 = t90;

    // 0x141e2d6eb: or rcx, r9
    rcx = t91;

    // 0x141e2d6ee: sete dl
    rdx = t92;

    // 0x141e2d6f1: mov r14, rdx
    r14 = v6662;

    // 0x141e2d6fe: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3060;

    // 0x141e2d705: mov r8, r9
    r8 = v6668;

    // 0x141e2d708: xor r8, rdx
    r8 = v6666;

    // 0x141e2d70f: mov rcx, r8
    rcx = v6679;

    // 0x141e2d716: mov r11, r8
    r11 = v6679;

    // 0x141e2d720: and r14d, r15d
    r14 = t93;

    // 0x141e2d723: mov rax, r14
    rax = v6709;

    // 0x141e2d73e: mov r8, r9
    r8 = v6668;

    // 0x141e2d741: mov r14, r9
    r14 = v6668;

    // 0x141e2d744: xor r8, rdx
    r8 = v6740;

    // 0x141e2d74b: mov rcx, r8
    rcx = v6753;

    // 0x141e2d752: mov r9, r8
    r9 = v6753;

    // 0x141e2d77d: mov r9, r14
    r9 = v6744;

    // 0x141e2d780: mov r12, r14
    r12 = v6744;

    // 0x141e2d783: xor r9, r8
    r9 = v6809;

    // 0x141e2d78a: mov rcx, r9
    rcx = v6822;

    // 0x141e2d791: mov r14, r9
    r14 = v6822;

    // 0x141e2d7b2: imul r10, rax
    r10 = t94;

    // 0x141e2d7b9: mov rsi, r13
    rsi = v6579;

    // 0x141e2d7bf: sub rbx, r10
    rbx = t95;

    // 0x141e2d7cc: add r8, rbx
    r8 = t96;

    // 0x141e2d7da: imul r8, rax
    r8 = v6903;

    // 0x141e2d7f1: mov r9, r12
    r9 = v6813;

    // 0x141e2d7f4: xor r9, rdi
    r9 = v6944;

    // 0x141e2d7fb: mov rcx, r9
    rcx = v6955;

    // 0x141e2d802: mov r14, r9
    r14 = v6955;

    // 0x141e2d829: mov rax, rdi
    rax = v7019;

    // 0x141e2d836: mov r9, r12
    r9 = v6813;

    // 0x141e2d839: xor r9, rdi
    r9 = v7023;

    // 0x141e2d840: mov rcx, r9
    rcx = v7034;

    // 0x141e2d847: mov r14, r9
    r14 = v7034;

    // 0x141e2d86e: lea rcx, [rbx + r14]
    rcx = t97;

    // 0x141e2d872: sub rcx, r8
    rcx = t98;

    // 0x141e2d87f: add r11, rcx
    r11 = t99;

    // 0x141e2d886: lea rdi, [r8 + r11]
    rdi = v6924;

    // 0x141e2d88a: mov rdx, rbx
    rdx = v6893;

    // 0x141e2d88d: sub rdx, rdi
    rdx = t100;

    // 0x141e2d89a: mov rax, r12
    rax = v6813;

    // 0x141e2d89d: xor r12, r9
    r12 = v7148;

    // 0x141e2d8a4: mov rcx, r12
    rcx = v7159;

    // 0x141e2d8ab: mov r15, r12
    r15 = v7159;

    // 0x141e2d8bf: add r14, rdx
    r14 = t101;

    // 0x141e2d8d3: mov r12, rax
    r12 = v7150;

    // 0x141e2d8d6: xor r12, r9
    r12 = v7209;

    // 0x141e2d8dd: mov rcx, r12
    rcx = v7220;

    // 0x141e2d8e4: mov rdx, r12
    rdx = v7220;

    // 0x141e2d902: mov r12, rax
    r12 = v7150;

    // 0x141e2d905: xor r12, r9
    r12 = v7267;

    // 0x141e2d90c: mov rcx, r12
    rcx = v7278;

    // 0x141e2d913: mov r13, r12
    r13 = v7278;

    // 0x141e2d944: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2851;

    // 0x141e2d96a: mov r12, rax
    r12 = v7150;

    // 0x141e2d96d: xor r12, r9
    r12 = v7380;

    // 0x141e2d974: mov rcx, r12
    rcx = v7391;

    // 0x141e2d97b: mov r13, r12
    r13 = v7391;

    // 0x141e2d9b0: xor rax, rsi
    rax = v7464;

    // 0x141e2d9b7: mov rcx, rax
    rcx = v7473;

    // 0x141e2d9be: mov r13, rax
    r13 = v7473;

    // 0x141e2d9df: add rbx, r13
    rbx = t102;

    // 0x141e2d9e2: sub rbx, r8
    rbx = t103;

    // 0x141e2d9e5: sub rbx, r11
    rbx = v7548;

    // 0x141e2d9e8: sub rbx, r14
    rbx = v7556;

    // 0x141e2d9f5: add rcx, rbx
    rcx = t104;

    // 0x141e2d9f8: mov rax, qword ptr [rbp - 0x20]
    rax = v6605;

    // 0x141e2da03: add rax, r10
    rax = t105;

    // 0x141e2da06: add rax, rdi
    rax = t106;

    // 0x141e2da09: add rax, r14
    rax = v7600;

    // 0x141e2da0c: mov rdx, rax
    rdx = v7608;

    // 0x141e2da19: add rax, rdx
    rax = t107;

    // 0x141e2da20: add rax, rcx
    rax = v7620;

    // 0x141e2da34: mov rax, qword ptr [rbp - 0xe8]
    rax = v2818;

    // 0x141e2da52: mov r8, rdx
    r8 = v7672;

    // 0x141e2da64: mov r14, qword ptr [rbp - 0x28]
    r14 = v5882;

    // 0x141e2da68: mov rdx, r14
    rdx = v7710;

    // 0x141e2da6e: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v2989;

    // 0x141e2da75: sub rdi, rdx
    rdi = v7721;

    // 0x141e2da78: mov r13, qword ptr [rbp - 0x168]
    r13 = v6709;

    // 0x141e2da7f: mov rsi, r13
    rsi = v7731;

    // 0x141e2da82: or rsi, qword ptr [rbp - 0x80]
    rsi = t108;

    // 0x141e2da86: mov rcx, rdi
    rcx = v7723;

    // 0x141e2da89: imul rcx, rsi
    rcx = t109;

    // 0x141e2da8d: mov rax, rsi
    rax = v7735;

    // 0x141e2da97: mov rsi, r8
    rsi = v7680;

    // 0x141e2da9a: sub rsi, rdx
    rsi = v7761;

    // 0x141e2da9d: add rdx, rcx
    rdx = v7744;

    // 0x141e2daa0: sub rsi, rcx
    rsi = t110;

    // 0x141e2daa3: sub rdi, rcx
    rdi = t111;

    // 0x141e2daa6: mov r8, qword ptr [rbp - 0x88]
    r8 = v6911;

    // 0x141e2daad: imul rsi, r8
    rsi = v7779;

    // 0x141e2dab1: add rdx, rsi
    rdx = t112;

    // 0x141e2dab4: sub rdi, rsi
    rdi = t113;

    // 0x141e2dab7: mov rcx, r9
    rcx = v7504;

    // 0x141e2dac1: mov r11, qword ptr [rbp - 0x150]
    r11 = v7354;

    // 0x141e2dac8: or rcx, r11
    rcx = v7830;

    // 0x141e2dad2: mov r12, qword ptr [rbp - 0xa0]
    r12 = v7065;

    // 0x141e2dad9: or rcx, r12
    rcx = v7850;

    // 0x141e2dae0: add rdi, rdx
    rdi = v7801;

    // 0x141e2daea: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3008;

    // 0x141e2daf1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3021;

    // 0x141e2daf5: sub rsi, rdi
    rsi = t114;

    // 0x141e2daf8: mov rdx, rax
    rdx = v7748;

    // 0x141e2dafb: imul rdx, rsi
    rdx = t115;

    // 0x141e2daff: mov r10, qword ptr [rbp - 0x90]
    r10 = v3086;

    // 0x141e2db06: sub r10, rdi
    r10 = t116;

    // 0x141e2db09: sub r10, rdx
    r10 = t117;

    // 0x141e2db0c: sub rsi, rdx
    rsi = t118;

    // 0x141e2db0f: add rdx, rdi
    rdx = t119;

    // 0x141e2db12: imul r10, r8
    r10 = v7910;

    // 0x141e2db16: add rdx, r10
    rdx = t120;

    // 0x141e2db19: sub rsi, r10
    rsi = t121;

    // 0x141e2db20: add rsi, rdx
    rsi = v7938;

    // 0x141e2db2a: mov rcx, r12
    rcx = v7850;

    // 0x141e2db3f: add rdx, rdi
    rdx = v7884;

    // 0x141e2db4c: imul rsi, rdi
    rsi = t122;

    // 0x141e2db5e: add rsi, rax
    rsi = v7999;

    // 0x141e2db65: add rdx, rsi
    rdx = v7989;

    // 0x141e2db68: sub rax, rsi
    rax = v8005;

    // 0x141e2db6f: add rax, rdx
    rax = v8021;

    // 0x141e2db79: mov rax, r14
    rax = v7710;

    // 0x141e2db7e: mov r14, qword ptr [rbp - 0xf8]
    r14 = v3112;

    // 0x141e2db85: or edx, r14d
    rdx = t123;

    // 0x141e2db88: lea ecx, [rax + r14]
    rcx = t124;

    // 0x141e2db8c: mov r9d, ecx
    r9 = t124;

    // 0x141e2db9a: and r9d, edx
    r9 = t125;

    // 0x141e2dba5: mov r8, r14
    r8 = v8064;

    // 0x141e2dba8: shr r8, 0x1c
    r8 = t126;

    // 0x141e2dbac: mov rdi, rax
    rdi = v8060;

    // 0x141e2dbb8: lea r10d, [rdi + r8]
    r10 = t127;

    // 0x141e2dbbc: or edi, r8d
    rdi = t128;

    // 0x141e2dbc4: seta dl
    rdx = t129;

    // 0x141e2dbcc: seta sil
    rsi = t130;

    // 0x141e2dbd0: add r10d, edx
    r10 = t131;

    // 0x141e2dbd3: mov r11d, r10d
    r11 = t131;

    // 0x141e2dbd6: and r11d, r15d
    r11 = t132;

    // 0x141e2dbd9: sub r10d, edi
    r10 = t133;

    // 0x141e2dbdc: sub r10d, esi
    r10 = t134;

    // 0x141e2dbdf: and r15d, r10d
    r15 = t135;

    // 0x141e2dbe2: shl r10, 0x1c
    r10 = t136;

    // 0x141e2dbe6: or rcx, r10
    rcx = v8232;

    // 0x141e2dbe9: shr r14, 0x38
    r14 = t137;

    // 0x141e2dbf4: or r10b, r14b
    r10 = t138;

    // 0x141e2dbfa: seta bl
    rbx = t139;

    // 0x141e2dbfd: add r8d, edx
    r8 = t140;

    // 0x141e2dc07: sete r8b
    r8 = t141;

    // 0x141e2dc0b: and dl, r8b
    rdx = t142;

    // 0x141e2dc0e: or dl, bl
    rdx = t143;

    // 0x141e2dc13: seta bl
    rbx = t144;

    // 0x141e2dc16: add edi, esi
    rdi = t145;

    // 0x141e2dc18: neg edi
    rdi = t146;

    // 0x141e2dc20: sete dil
    rdi = t147;

    // 0x141e2dc24: add al, r14b
    rax = t138;

    // 0x141e2dc27: add al, dl
    rax = t148;

    // 0x141e2dc29: and sil, dil
    rsi = t149;

    // 0x141e2dc2c: or sil, bl
    rsi = t150;

    // 0x141e2dc2f: add sil, r10b
    rsi = t151;

    // 0x141e2dc32: sub al, sil
    rax = t152;

    // 0x141e2dc3f: and rdx, rcx
    rdx = t153;

    // 0x141e2dc42: movzx eax, al
    rax = t154;

    // 0x141e2dc45: shl rax, 0x38
    rax = t155;

    // 0x141e2dc49: or rdx, rax
    rdx = t156;

    // 0x141e2dc4c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6583;

    // 0x141e2dc57: or rcx, r12
    rcx = v8423;

    // 0x141e2dc5a: or rcx, qword ptr [rbp - 0x158]
    rcx = v8430;

    // 0x141e2dc61: or rcx, r13
    rcx = t157;

    // 0x141e2dc68: mov rax, qword ptr [rbp - 0x108]
    rax = v3047;

    // 0x141e2dc6f: sub rax, rdx
    rax = t158;

    // 0x141e2dc72: imul rax, rcx
    rax = t159;

    // 0x141e2dc76: mov r8, rax
    r8 = v8472;

    // 0x141e2dc83: mov r9, qword ptr [rbp - 0x48]
    r9 = v3034;

    // 0x141e2dc87: mov rdi, r9
    rdi = v8480;

    // 0x141e2dc8a: xor rdi, rsi
    rdi = t160;

    // 0x141e2dc8d: imul rdi, rsi
    rdi = t161;

    // 0x141e2dc91: mov rcx, rdi
    rcx = v8491;

    // 0x141e2dc94: shr rcx, 0x3c
    rcx = t162;

    // 0x141e2dc98: mov rax, rdi
    rax = v8491;

    // 0x141e2dc9b: shr rax, 0x20
    rax = t163;

    // 0x141e2dc9f: shr rax, cl
    rax = t164;

    // 0x141e2dca2: add r8, rdx
    r8 = t165;

    // 0x141e2dcac: xor rax, rdi
    rax = t166;

    // 0x141e2dcaf: imul rax, rsi
    rax = t167;

    // 0x141e2dcbd: mov rsi, r9
    rsi = v8480;

    // 0x141e2dcc0: xor rsi, rdx
    rsi = t168;

    // 0x141e2dcc3: imul rsi, rdx
    rsi = t169;

    // 0x141e2dcc7: mov rcx, rsi
    rcx = v8561;

    // 0x141e2dcca: shr rcx, 0x3c
    rcx = t170;

    // 0x141e2dcce: mov rdi, rsi
    rdi = v8561;

    // 0x141e2dcd1: shr rdi, 0x20
    rdi = t171;

    // 0x141e2dcd5: shr rdi, cl
    rdi = t172;

    // 0x141e2dcd8: xor rdi, rsi
    rdi = t173;

    // 0x141e2dcdb: imul rdi, rdx
    rdi = t174;

    // 0x141e2dcdf: xor rdi, rax
    rdi = t175;

    // 0x141e2dcec: xor rdx, rdi
    rdx = t176;

    // 0x141e2dcf9: mov rdi, r9
    rdi = v8480;

    // 0x141e2dcfc: xor rdi, rsi
    rdi = t177;

    // 0x141e2dcff: imul rdi, rsi
    rdi = t178;

    // 0x141e2dd03: mov rcx, rdi
    rcx = v8628;

    // 0x141e2dd06: shr rcx, 0x3c
    rcx = t179;

    // 0x141e2dd0a: mov r8, rdi
    r8 = v8628;

    // 0x141e2dd0d: shr r8, 0x20
    r8 = t180;

    // 0x141e2dd11: shr r8, cl
    r8 = t181;

    // 0x141e2dd14: xor r8, rdi
    r8 = t182;

    // 0x141e2dd17: imul r8, rsi
    r8 = t183;

    // 0x141e2dd1b: xor r8, rax
    r8 = t184;

    // 0x141e2dd28: xor rsi, r8
    rsi = t185;

    // 0x141e2dd35: mov r8, r9
    r8 = v8480;

    // 0x141e2dd38: xor r8, rdi
    r8 = t186;

    // 0x141e2dd3b: imul r8, rdi
    r8 = t187;

    // 0x141e2dd3f: mov rcx, r8
    rcx = v8695;

    // 0x141e2dd42: mov r9, r8
    r9 = v8695;

    // 0x141e2dd45: shr rcx, 0x3c
    rcx = t188;

    // 0x141e2dd49: shr r8, 0x20
    r8 = t189;

    // 0x141e2dd4d: shr r8, cl
    r8 = t190;

    // 0x141e2dd50: or rsi, rdx
    rsi = t191;

    // 0x141e2dd53: xor r8, r9
    r8 = t192;

    // 0x141e2dd56: imul r8, rdi
    r8 = t193;

    // 0x141e2dd5a: xor r8, rax
    r8 = t194;

    // 0x141e2dd67: xor rax, r8
    rax = t195;

    // 0x141e2dd6a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3060;

    // 0x141e2dd71: mov rcx, rdx
    rcx = v8758;

    // 0x141e2dd74: mov r8, qword ptr [rbp - 0x10]
    r8 = v4033;

    // 0x141e2dd7b: mov r10, rcx
    r10 = v8764;

    // 0x141e2dd88: or rax, rsi
    rax = t196;

    // 0x141e2dd8b: setne r9b
    r9 = t197;

    // 0x141e2dd8f: and r9d, dword ptr [rbp - 0x68]
    r9 = t198;

    // 0x141e2dd9d: mov rsi, rdx
    rsi = v8758;

    // 0x141e2dda3: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3125;

    // 0x141e2ddaa: and rax, rdi
    rax = t199;

    // 0x141e2ddad: mov rcx, rsi
    rcx = v8811;

    // 0x141e2ddb0: mov r11, rsi
    r11 = v8811;

    // 0x141e2ddb7: mov rsi, rdi
    rsi = v8820;

    // 0x141e2ddbe: shr rsi, 0x26
    rsi = t200;

    // 0x141e2ddc6: mov r13, r11
    r13 = v8831;

    // 0x141e2ddc9: add rcx, rsi
    rcx = v8853;

    // 0x141e2ddcc: or r9, qword ptr [rbp - 0x160]
    r9 = t201;

    // 0x141e2ddd3: imul r9, r10
    r9 = t202;

    // 0x141e2ddde: mov rsi, r8
    rsi = v8762;

    // 0x141e2dde1: mov r12, r8
    r12 = v8762;

    // 0x141e2dde4: add rsi, r9
    rsi = t203;

    // 0x141e2ddee: mov rsi, rcx
    rsi = v8859;

    // 0x141e2ddf9: add rcx, rax
    rcx = v8912;

    // 0x141e2de26: mov r8, rcx
    r8 = v8933;

    // 0x141e2de2d: mov rdx, rcx
    rdx = v8933;

    // 0x141e2de72: mov r10, rcx
    r10 = v8933;

    // 0x141e2def6: or rax, rcx
    rax = v9294;

    // 0x141e2df0e: mov rcx, r12
    rcx = v8891;

    // 0x141e2df13: mov r14, qword ptr [rbp - 0x60]
    r14 = v4014;

    // 0x141e2df20: mov r8, qword ptr [rbp - 0x78]
    r8 = v4012;

    // 0x141e2df35: mov r13, qword ptr [rbp - 0x70]
    r13 = v3999;

    // 0x141e2df3d: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4016;

    // 0x141e2df64: mov r10, qword ptr [rbp - 0x50]
    r10 = v4018;

    // 0x141e2df87: mov r14, qword ptr [rbp - 0x100]
    r14 = v4528;

    // 0x141e2df8e: lea edi, [rdx + r14]
    rdi = t204;

    // 0x141e2df94: sub edi, esi
    rdi = t205;

    // 0x141e2dfab: sub edi, ecx
    rdi = t205;

    // 0x141e2dfc3: sub edi, eax
    rdi = t206;

    // 0x141e2dfd0: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5342;

    // 0x141e2dfd7: lea ecx, [rdi + r10]
    rcx = t207;

    // 0x141e2dfdb: sub ecx, edx
    rcx = t207;

    // 0x141e2dfdd: mov r11d, edi
    r11 = t206;

    // 0x141e2dfe0: sub edi, edx
    rdi = t206;

    // 0x141e2dfe2: mov esi, edi
    rsi = t206;

    // 0x141e2dfe4: and edi, r10d
    rdi = t208;

    // 0x141e2dfe7: add edi, edi
    rdi = t209;

    // 0x141e2dfe9: mov edx, ecx
    rdx = t207;

    // 0x141e2dfeb: sub ecx, edi
    rcx = t210;

    // 0x141e2dff2: mov rdi, rcx
    rdi = v9786;

    // 0x141e2dff5: and ecx, eax
    rcx = t211;

    // 0x141e2dff7: mov r9d, edi
    r9 = t210;

    // 0x141e2dffa: add edi, eax
    rdi = t212;

    // 0x141e2dffc: add ecx, ecx
    rcx = t213;

    // 0x141e2dffe: mov r15d, edi
    r15 = t212;

    // 0x141e2e001: sub edi, ecx
    rdi = t214;

    // 0x141e2e008: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4033;

    // 0x141e2e010: mov rcx, r13
    rcx = v9430;

    // 0x141e2e020: mov r13, r12
    r13 = v9434;

    // 0x141e2e02a: mov r8, qword ptr [rbp - 0x78]
    r8 = v4012;

    // 0x141e2e038: and r14d, eax
    r14 = t215;

    // 0x141e2e056: mov r10, qword ptr [rbp - 0x40]
    r10 = v9470;

    // 0x141e2e064: mov r10, qword ptr [rbp - 0x28]
    r10 = v9527;

    // 0x141e2e075: mov r10, qword ptr [rbp - 0x20]
    r10 = v9602;

    // 0x141e2e086: mov r10, qword ptr [rbp - 0x90]
    r10 = v9661;

    // 0x141e2e09d: mov r10, qword ptr [rbp - 0x30]
    r10 = v9713;

    // 0x141e2e0a8: and edx, eax
    rdx = t216;

    // 0x141e2e0b0: and r11d, eax
    r11 = t217;

    // 0x141e2e0ba: and esi, eax
    rsi = t218;

    // 0x141e2e0c3: and r9d, eax
    r9 = t219;

    // 0x141e2e0cd: and r15d, eax
    r15 = t220;

    // 0x141e2e0d7: and edi, eax
    rdi = t221;

    // 0x141e2e0e0: mov r9, qword ptr [rbp - 0x148]
    r9 = v9316;

    // 0x141e2e0e7: mov rax, qword ptr [rbp - 0x68]
    rax = v8893;

    // 0x141e2e0eb: sub r9, rax
    r9 = t222;

    // 0x141e2e0ee: imul r9, qword ptr [rbp - 0x88]
    r9 = v10194;

    // 0x141e2e0fd: add rax, r9
    rax = t223;

    // 0x141e2e100: mov r9, qword ptr [rbp - 0x98]
    r9 = v9352;

    // 0x141e2e107: sub r9, rax
    r9 = t224;

    // 0x141e2e119: add rax, r9
    rax = v10217;

    // 0x141e2e120: mov r14, qword ptr [rbp - 0x60]
    r14 = v4014;

    // 0x141e2e132: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4018;

    // 0x141e2e139: mov r11, qword ptr [rbp - 0x10]
    r11 = v4033;

    // 0x141e2e14d: mov rdi, rdx
    rdi = v10324;

    // 0x141e2e16d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9373;

    // 0x141e2e181: mov r12, r11
    r12 = v10306;

    // 0x141e2e194: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4528;

    // 0x141e2e19b: shr edx, 0x1d
    rdx = t225;

    // 0x141e2e1af: add edx, edi
    rdx = t225;

    // 0x141e2e1b1: add edx, ecx
    rdx = t226;

    // 0x141e2e1b6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5342;

    // 0x141e2e1c2: mov rbx, qword ptr [rbp - 0x40]
    rbx = v9946;

    // 0x141e2e1e3: mov r9, qword ptr [rbp - 0x28]
    r9 = v9978;

    // 0x141e2e205: mov r13, qword ptr [rbp - 0x78]
    r13 = v4012;

    // 0x141e2e22b: mov r11, qword ptr [rbp - 0x20]
    r11 = v10010;

    // 0x141e2e240: mov rsi, r9
    rsi = v10577;

    // 0x141e2e267: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3999;

    // 0x141e2e274: mov r12, qword ptr [rbp - 0x90]
    r12 = v10042;

    // 0x141e2e29e: mov rsi, r11
    rsi = v10683;

    // 0x141e2e2d5: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v4016;

    // 0x141e2e2e8: mov ebx, dword ptr [rbp - 0xb8]
    rbx = t217;

    // 0x141e2e2f4: seta sil
    rsi = t227;

    // 0x141e2e354: mov rax, qword ptr [rbp - 0x50]
    rax = v4018;

    // 0x141e2e364: mov r12, qword ptr [rbp - 0x198]
    r12 = v10123;

    // 0x141e2e37a: mov rax, qword ptr [rbp - 0x30]
    rax = v10074;

    // 0x141e2e3bf: mov rax, qword ptr [rbp - 0x100]
    rax = v4528;

    // 0x141e2e3c6: shr eax, 0x1c
    rax = t228;

    // 0x141e2e3ce: shr r12d, 0x1c
    r12 = t229;

    // 0x141e2e3d2: mov eax, dword ptr [rbp - 0x38]
    rax = t226;

    // 0x141e2e3d5: mov edi, eax
    rdi = t226;

    // 0x141e2e3d7: sub edi, r10d
    rdi = t226;

    // 0x141e2e3da: add edi, r13d
    rdi = t226;

    // 0x141e2e3dd: sub edi, ebx
    rdi = t226;

    // 0x141e2e3df: sub edi, r14d
    rdi = t226;

    // 0x141e2e3e2: add edi, r15d
    rdi = t226;

    // 0x141e2e3e9: sub edi, r14d
    rdi = t226;

    // 0x141e2e3ec: sub edi, esi
    rdi = t230;

    // 0x141e2e3ee: add edi, r9d
    rdi = t230;

    // 0x141e2e3f5: sub edi, r9d
    rdi = t230;

    // 0x141e2e3fb: sub edi, esi
    rdi = t230;

    // 0x141e2e3fd: mov r10d, dword ptr [rbp - 0xd0]
    r10 = t231;

    // 0x141e2e404: add edi, r10d
    rdi = t232;

    // 0x141e2e407: sub edi, r8d
    rdi = t232;

    // 0x141e2e40a: sub edi, r11d
    rdi = t233;

    // 0x141e2e411: sub edi, r8d
    rdi = t233;

    // 0x141e2e414: sub edi, ecx
    rdi = t233;

    // 0x141e2e416: lea eax, [r12 + rdi*2]
    rax = t234;

    // 0x141e2e41a: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5342;

    // 0x141e2e424: and eax, edi
    rax = t235;

    // 0x141e2e428: mov ebx, dword ptr [rbp - 0x118]
    rbx = t220;

    // 0x141e2e42e: mov r11, qword ptr [rbp - 0x1a0]
    r11 = v10172;

    // 0x141e2e438: seta dil
    rdi = t236;

    // 0x141e2e43c: mov r12d, dword ptr [rbp - 0x120]
    r12 = t216;

    // 0x141e2e443: mov ecx, dword ptr [rbp - 0x11c]
    rcx = t219;

    // 0x141e2e44c: adc edi, eax
    rdi = t237;

    // 0x141e2e454: add edx, dword ptr [rbp - 0x38]
    rdx = t238;

    // 0x141e2e457: add edx, r13d
    rdx = t238;

    // 0x141e2e45a: sub edx, dword ptr [rbp - 0x60]
    rdx = t238;

    // 0x141e2e45d: sub edx, dword ptr [rbp - 0x14]
    rdx = t238;

    // 0x141e2e460: add edx, r15d
    rdx = t238;

    // 0x141e2e463: sub edx, r14d
    rdx = t238;

    // 0x141e2e466: sub edx, dword ptr [rbp - 0x28]
    rdx = t239;

    // 0x141e2e469: add edx, dword ptr [rbp - 0x78]
    rdx = t239;

    // 0x141e2e46c: sub edx, r9d
    rdx = t239;

    // 0x141e2e46f: sub edx, esi
    rdx = t239;

    // 0x141e2e471: add edx, r10d
    rdx = t240;

    // 0x141e2e474: sub edx, dword ptr [rbp - 0x10]
    rdx = t240;

    // 0x141e2e477: sub edx, dword ptr [rbp - 0x50]
    rdx = t241;

    // 0x141e2e481: adc edx, 0
    rdx = t242;

    // 0x141e2e484: sub edx, r8d
    rdx = t242;

    // 0x141e2e487: sub edx, dword ptr [rbp - 0x30]
    rdx = t242;

    // 0x141e2e48c: mov r12, qword ptr [rbp - 0x208]
    r12 = v2673;

    // 0x141e2e493: mov rax, qword ptr [rbp - 0x170]
    rax = v7632;

    // 0x141e2e49e: mov rax, qword ptr [rbp - 0xf0]
    rax = v7863;

    // 0x141e2e4aa: mov rax, qword ptr [rbp - 0xd8]
    rax = v7958;

    // 0x141e2e4b6: mov rax, qword ptr [rbp - 0x1c0]
    rax = v8041;

    // 0x141e2e4c2: mov rax, qword ptr [rbp - 0x108]
    rax = v8520;

    // 0x141e2e4d1: adc edx, 0
    rdx = t243;

    // 0x141e2e4d4: sub edx, edi
    rdx = t244;

    // 0x141e2e4d6: shl rdx, 0x1d
    rdx = t245;

    // 0x141e2e4da: or r11, rdx
    r11 = t246;

    // 0x141e2e4f8: and rcx, r11
    rcx = t247;

    // 0x141e2e4fb: or rcx, rax
    rcx = v11821;

    // 0x141e2e508: imul rax, rcx
    rax = t248;

    // 0x141e2e50c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10235;

    // 0x141e2e513: add rdx, qword ptr [rbp - 0x1a8]
    rdx = v10202;

    // 0x141e2e51a: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v8764;

    // 0x141e2e521: sub rcx, rdx
    rcx = t249;

    // 0x141e2e524: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = t250;

    // 0x141e2e52b: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10250;

    // 0x141e2e52f: sub rax, rdx
    rax = t251;

    // 0x141e2e532: mov r14, qword ptr [rbp - 0x150]
    r14 = v7354;

    // 0x141e2e53d: sub rcx, rax
    rcx = v11861;

    // 0x141e2e540: add rax, rdx
    rax = v11869;

    // 0x141e2e543: mov r9, qword ptr [rbp - 0x1c8]
    r9 = v7504;

    // 0x141e2e54e: add rax, rcx
    rax = v11893;

    // 0x141e2e559: mov rax, qword ptr [rbp - 0x1f0]
    rax = v5744;

    // 0x141e2e560: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2805;

    // 0x141e2e56a: add rax, qword ptr [rbp - 0x180]
    rax = t252;

    // 0x141e2e571: imul rax, qword ptr [rbp - 0x80]
    rax = t253;

    // 0x141e2e576: add rax, qword ptr [rbp - 0x1f8]
    rax = t254;

    // 0x141e2e593: mov rdi, qword ptr [rbp - 0x210]
    rdi = v3099;

    // 0x141e2e59a: mov rdx, qword ptr [rbp - 0x1d0]
    rdx = v7672;

    // 0x141e2e5a1: sub rdx, rdi
    rdx = t255;

    // 0x141e2e5a4: mov r13, qword ptr [rbp - 0x88]
    r13 = v6911;

    // 0x141e2e5ab: imul rdx, r13
    rdx = v11979;

    // 0x141e2e5af: sub rax, rdi
    rax = t256;

    // 0x141e2e5b2: sub rax, rdx
    rax = t257;

    // 0x141e2e5b5: mov rcx, rdx
    rcx = v11989;

    // 0x141e2e5c2: add rdx, rax
    rdx = t258;

    // 0x141e2e5c5: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7065;

    // 0x141e2e5d0: add rdx, rcx
    rdx = v12009;

    // 0x141e2e5d3: add rdi, rdx
    rdi = t259;

    // 0x141e2e5d6: neg rdx
    rdx = t260;

    // 0x141e2e5e1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v2818;

    // 0x141e2e5f1: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v3112;

    // 0x141e2e5f8: mov rsi, rbx
    rsi = v12074;

    // 0x141e2e5fb: shr rsi, cl
    rsi = t261;

    // 0x141e2e5fe: add rdx, rdi
    rdx = v12035;

    // 0x141e2e613: imul rax, rsi
    rax = t262;

    // 0x141e2e621: imul rcx, rsi
    rcx = t263;

    // 0x141e2e625: add rcx, rbx
    rcx = t264;

    // 0x141e2e632: mov rdi, r8
    rdi = v12055;

    // 0x141e2e652: mov rbx, r9
    rbx = v11901;

    // 0x141e2e655: or rdi, r9
    rdi = v12157;

    // 0x141e2e658: imul rdi, rcx
    rdi = v12116;

    // 0x141e2e65c: add rdi, rax
    rdi = t265;

    // 0x141e2e667: mov rcx, qword ptr [rbp - 0x218]
    rcx = v3138;

    // 0x141e2e66e: mov r8, qword ptr [rbp - 0x200]
    r8 = v5944;

    // 0x141e2e675: sub rcx, r8
    rcx = v12196;

    // 0x141e2e678: mov rax, rcx
    rax = v12200;

    // 0x141e2e67b: mov r9, rcx
    r9 = v12200;

    // 0x141e2e67e: mov r15, qword ptr [rbp - 0x160]
    r15 = v7735;

    // 0x141e2e685: imul rax, r15
    rax = t266;

    // 0x141e2e689: add r8, rax
    r8 = v12214;

    // 0x141e2e696: mov rdi, qword ptr [rbp - 0x148]
    rdi = v9316;

    // 0x141e2e6a1: sub rdi, r8
    rdi = t267;

    // 0x141e2e6a4: imul rdi, r13
    rdi = v12234;

    // 0x141e2e6a8: sub rcx, r8
    rcx = t268;

    // 0x141e2e6ab: sub rcx, rdi
    rcx = t269;

    // 0x141e2e6b2: sub rsi, r8
    rsi = t270;

    // 0x141e2e6b5: mov r10, r8
    r10 = v12218;

    // 0x141e2e6b8: sub rsi, rdi
    rsi = t271;

    // 0x141e2e6bb: sub rsi, rcx
    rsi = v12276;

    // 0x141e2e6c8: add r8, rsi
    r8 = t272;

    // 0x141e2e6cb: lea rsi, [r10 + rdi]
    rsi = t273;

    // 0x141e2e6cf: add rdi, rax
    rdi = t274;

    // 0x141e2e6d2: mov rax, r9
    rax = v12210;

    // 0x141e2e6d5: sub rax, rdi
    rax = t275;

    // 0x141e2e6d8: add rsi, rcx
    rsi = v12302;

    // 0x141e2e6db: sub rax, rcx
    rax = v12314;

    // 0x141e2e6e2: add rsi, r8
    rsi = v12322;

    // 0x141e2e6e5: sub rax, r8
    rax = v12330;

    // 0x141e2e6ec: add rax, rsi
    rax = v12342;

    // 0x141e2e6f7: mov r8, qword ptr [rbp - 0x188]
    r8 = v2792;

    // 0x141e2e6fe: mov rcx, r8
    rcx = v12381;

    // 0x141e2e71c: sub rcx, rax
    rcx = v12385;

    // 0x141e2e737: sub rcx, rsi
    rcx = v12433;

    // 0x141e2e747: add rax, rdx
    rax = v12137;

    // 0x141e2e74a: add rax, rsi
    rax = v12463;

    // 0x141e2e75e: add rcx, rdi
    rcx = v12481;

    // 0x141e2e773: add rax, qword ptr [rbp - 0x1e8]
    rax = t276;

    // 0x141e2e77a: imul rax, qword ptr [rbp - 0x168]
    rax = t277;

    // 0x141e2e782: mov rdx, r8
    rdx = v12381;

    // 0x141e2e785: mov rdi, qword ptr [rbp - 0x178]
    rdi = v2853;

    // 0x141e2e79c: add rcx, rax
    rcx = t278;

    // 0x141e2e7c3: imul r8, r15
    r8 = t279;

    // 0x141e2e7c7: imul rsi, r15
    rsi = t280;

    // 0x141e2e7d5: add rax, rsi
    rax = t281;

    // 0x141e2e7d8: imul rax, r13
    rax = v12591;

    // 0x141e2e7dc: sub rsi, rax
    rsi = t282;

    // 0x141e2e7e9: add rcx, rsi
    rcx = t283;

    // 0x141e2e7f0: sub rsi, rcx
    rsi = v12603;

    // 0x141e2e7fd: add rdx, rsi
    rdx = t284;

    // 0x141e2e804: sub rsi, rdx
    rsi = v12625;

    // 0x141e2e807: mov r9, rsi
    r9 = v12647;

    // 0x141e2e814: add rsi, r9
    rsi = t285;

    // 0x141e2e81b: add r8, rdi
    r8 = t286;

    // 0x141e2e81e: add r8, rax
    r8 = t287;

    // 0x141e2e821: add r8, rcx
    r8 = v12679;

    // 0x141e2e824: mov rax, r8
    rax = v12687;

    // 0x141e2e827: add rax, rdx
    rax = v12695;

    // 0x141e2e82a: add rax, rsi
    rax = v12697;

    // 0x141e2e82d: mov rcx, rax
    rcx = v12705;

    // 0x141e2e83a: add rax, rcx
    rax = t288;

    // 0x141e2e83d: add rax, qword ptr [rbp - 0x170]
    rax = t289;

    // 0x141e2e84b: pop rbp
    rbp = v2057;

    // 0x140489663: mov rsp, r12
    rsp = v11711;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11726;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11739;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11752;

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
    r9 = v11765;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11907;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11950;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12085;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12177;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12362;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000fb85: mov rsi, rcx
    rsi = v12759;

    // 0x14000fb92: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000fb9c: mov r10, r8
    r10 = v12765;

    // 0x14000fb9f: imul r10, r9
    r10 = t290;

    // 0x14000fba3: mov rbx, r10
    rbx = v12901;

    // 0x14000fba6: shr rbx, 0x20
    rbx = t291;

    // 0x14000fbaa: mov rcx, r10
    rcx = v12901;

    // 0x14000fbad: shr rcx, 0x3c
    rcx = t292;

    // 0x14000fbb1: shr rbx, cl
    rbx = t293;

    // 0x14000fbb4: xor rbx, r10
    rbx = t294;

    // 0x14000fbb7: imul rbx, r9
    rbx = t295;

    // 0x14000fbbb: xor rbx, r8
    rbx = t296;

    // 0x14000fbc1: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000fbd4: imul rcx, rbx
    rcx = t297;

    // 0x14000fbe2: xor rdi, r8
    rdi = t298;

    // 0x14000fbe5: xor rdi, rcx
    rdi = t299;

    // 0x14000fbe8: imul rbx, rax
    rbx = t300;

    // 0x14000fbf3: sub rax, rbx
    rax = t301;

    // 0x14000fbf6: mov rcx, rdi
    rcx = v12976;

    // 0x14000fbf9: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t302;
    *(uint8_t*)0x7fff001fee4e = t303;
    *(uint8_t*)0x7fff001fee4d = t304;
    *(uint8_t*)0x7fff001fee4c = t305;
    *(uint8_t*)0x7fff001fee4b = t306;
    *(uint8_t*)0x7fff001fee4a = t307;
    *(uint8_t*)0x7fff001fee49 = t308;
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
    *(uint8_t*)0x7fff001fee77 = t309;
    *(uint8_t*)0x7fff001fee76 = t310;
    *(uint8_t*)0x7fff001fee75 = t311;
    *(uint8_t*)0x7fff001fee74 = t312;
    *(uint8_t*)0x7fff001fee73 = t313;
    *(uint8_t*)0x7fff001fee72 = t314;
    *(uint8_t*)0x7fff001fee71 = t315;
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
    *(uint8_t*)0x7fff001fee97 = t316;
    *(uint8_t*)0x7fff001fee96 = t317;
    *(uint8_t*)0x7fff001fee95 = t318;
    *(uint8_t*)0x7fff001fee94 = t319;
    *(uint8_t*)0x7fff001fee93 = t320;
    *(uint8_t*)0x7fff001fee92 = t321;
    *(uint8_t*)0x7fff001fee91 = t322;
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
    *(uint8_t*)0x7fff001feecf = t323;
    *(uint8_t*)0x7fff001feece = t324;
    *(uint8_t*)0x7fff001feecd = t325;
    *(uint8_t*)0x7fff001feecc = t326;
    *(uint8_t*)0x7fff001feecb = t327;
    *(uint8_t*)0x7fff001feeca = t328;
    *(uint8_t*)0x7fff001feec9 = t329;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t330;
    *(uint8_t*)0x7fff001fee26 = t331;
    *(uint8_t*)0x7fff001fee25 = t332;
    *(uint8_t*)0x7fff001fee24 = t333;
    *(uint8_t*)0x7fff001fee23 = t334;
    *(uint8_t*)0x7fff001fee22 = t335;
    *(uint8_t*)0x7fff001fee21 = t336;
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
    *(uint8_t*)0x7fff001fef2f = t337;
    *(uint8_t*)0x7fff001fef2e = t338;
    *(uint8_t*)0x7fff001fef2d = t339;
    *(uint8_t*)0x7fff001fef2c = t340;
    *(uint8_t*)0x7fff001fef2b = t341;
    *(uint8_t*)0x7fff001fef2a = t342;
    *(uint8_t*)0x7fff001fef29 = t343;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t344;
    *(uint8_t*)0x7fff001fef3e = t345;
    *(uint8_t*)0x7fff001fef3d = t346;
    *(uint8_t*)0x7fff001fef3c = t347;
    *(uint8_t*)0x7fff001fef3b = t348;
    *(uint8_t*)0x7fff001fef3a = t349;
    *(uint8_t*)0x7fff001fef39 = t350;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t351;
    *(uint8_t*)0x7fff001fef46 = t352;
    *(uint8_t*)0x7fff001fef45 = t353;
    *(uint8_t*)0x7fff001fef44 = t354;
    *(uint8_t*)0x7fff001fef43 = t355;
    *(uint8_t*)0x7fff001fef42 = t356;
    *(uint8_t*)0x7fff001fef41 = t357;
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
    *(uint8_t*)0x7fff001fef67 = t358;
    *(uint8_t*)0x7fff001fef66 = t359;
    *(uint8_t*)0x7fff001fef65 = t360;
    *(uint8_t*)0x7fff001fef64 = t361;
    *(uint8_t*)0x7fff001fef63 = t362;
    *(uint8_t*)0x7fff001fef62 = t363;
    *(uint8_t*)0x7fff001fef61 = t364;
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
    *(uint8_t*)0x7fff001fef97 = t365;
    *(uint8_t*)0x7fff001fef96 = t366;
    *(uint8_t*)0x7fff001fef95 = t367;
    *(uint8_t*)0x7fff001fef94 = t368;
    *(uint8_t*)0x7fff001fef93 = t369;
    *(uint8_t*)0x7fff001fef92 = t370;
    *(uint8_t*)0x7fff001fef91 = t371;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t372;
    *(uint8_t*)0x7fff001fef9e = t373;
    *(uint8_t*)0x7fff001fef9d = t374;
    *(uint8_t*)0x7fff001fef9c = t375;
    *(uint8_t*)0x7fff001fef9b = t376;
    *(uint8_t*)0x7fff001fef9a = t377;
    *(uint8_t*)0x7fff001fef99 = t378;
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
    *(uint8_t*)0x7fff001fefb7 = t379;
    *(uint8_t*)0x7fff001fefb6 = t380;
    *(uint8_t*)0x7fff001fefb5 = t381;
    *(uint8_t*)0x7fff001fefb4 = t382;
    *(uint8_t*)0x7fff001fefb3 = t383;
    *(uint8_t*)0x7fff001fefb2 = t384;
    *(uint8_t*)0x7fff001fefb1 = t385;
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

    // 0x1403f10b9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140f24713: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140f24724: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e2ca97: push rbp
    *(uint8_t*)0x7fff001fee37 = t358;
    *(uint8_t*)0x7fff001fee36 = t359;
    *(uint8_t*)0x7fff001fee35 = t360;
    *(uint8_t*)0x7fff001fee34 = t361;
    *(uint8_t*)0x7fff001fee33 = t362;
    *(uint8_t*)0x7fff001fee32 = t363;
    *(uint8_t*)0x7fff001fee31 = t364;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e2caa6: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xf5;
    *(uint8_t*)0x7fff001fecae = 0xb7;
    *(uint8_t*)0x7fff001fecad = 0x58;
    *(uint8_t*)0x7fff001fecac = 0x5a;
    *(uint8_t*)0x7fff001fecab = 0xf6;
    *(uint8_t*)0x7fff001fecaa = 0x4;
    *(uint8_t*)0x7fff001feca9 = 0xe0;
    *(uint64_t*)0x7fff001feca8 = v2792;

    // 0x141e2cab5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2805;

    // 0x141e2cace: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb4639659da67fa3;

    // 0x141e2cad1: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141e2cae1: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb4639659da67fa4;

    // 0x141e2caf0: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x1;
    *(uint8_t*)0x7fff001fecbb = 0x40;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3d;
    *(uint64_t*)0x7fff001fecb8 = v2853;

    // 0x141e2cb04: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x7f;
    *(uint8_t*)0x7fff001fed4e = 0x2d;
    *(uint8_t*)0x7fff001fed4d = 0xcf;
    *(uint8_t*)0x7fff001fed4c = 0x7a;
    *(uint8_t*)0x7fff001fed4b = 0x82;
    *(uint8_t*)0x7fff001fed4a = 0x66;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v2818;

    // 0x141e2cb3b: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2925;

    // 0x141e2cb71: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t386;
    *(uint8_t*)0x7fff001fed46 = t387;
    *(uint8_t*)0x7fff001fed45 = t388;
    *(uint8_t*)0x7fff001fed44 = t389;
    *(uint8_t*)0x7fff001fed43 = t390;
    *(uint8_t*)0x7fff001fed42 = t391;
    *(uint8_t*)0x7fff001fed41 = t392;
    *(uint64_t*)0x7fff001fed40 = v2989;

    // 0x141e2cb8a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t393;
    *(uint8_t*)0x7fff001fed5e = t394;
    *(uint8_t*)0x7fff001fed5d = t395;
    *(uint8_t*)0x7fff001fed5c = t396;
    *(uint8_t*)0x7fff001fed5b = t397;
    *(uint8_t*)0x7fff001fed5a = t398;
    *(uint8_t*)0x7fff001fed59 = t399;
    *(uint64_t*)0x7fff001fed58 = v3008;

    // 0x141e2cb96: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t400;
    *(uint8_t*)0x7fff001fedf6 = t401;
    *(uint8_t*)0x7fff001fedf5 = t402;
    *(uint8_t*)0x7fff001fedf4 = t403;
    *(uint8_t*)0x7fff001fedf3 = t404;
    *(uint8_t*)0x7fff001fedf2 = t405;
    *(uint8_t*)0x7fff001fedf1 = t406;
    *(uint64_t*)0x7fff001fedf0 = v3021;

    // 0x141e2cba2: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t407;
    *(uint8_t*)0x7fff001fedee = t408;
    *(uint8_t*)0x7fff001feded = t409;
    *(uint8_t*)0x7fff001fedec = t410;
    *(uint8_t*)0x7fff001fedeb = t411;
    *(uint8_t*)0x7fff001fedea = t412;
    *(uint8_t*)0x7fff001fede9 = t413;
    *(uint64_t*)0x7fff001fede8 = v3034;

    // 0x141e2cbae: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t414;
    *(uint8_t*)0x7fff001fed2e = t415;
    *(uint8_t*)0x7fff001fed2d = t416;
    *(uint8_t*)0x7fff001fed2c = t417;
    *(uint8_t*)0x7fff001fed2b = t418;
    *(uint8_t*)0x7fff001fed2a = t419;
    *(uint8_t*)0x7fff001fed29 = t420;
    *(uint64_t*)0x7fff001fed28 = v3047;

    // 0x141e2cbbd: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3060;

    // 0x141e2cbcc: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t421;
    *(uint8_t*)0x7fff001fecb6 = t422;
    *(uint8_t*)0x7fff001fecb5 = t423;
    *(uint8_t*)0x7fff001fecb4 = t424;
    *(uint8_t*)0x7fff001fecb3 = t425;
    *(uint8_t*)0x7fff001fecb2 = t426;
    *(uint8_t*)0x7fff001fecb1 = t427;
    *(uint64_t*)0x7fff001fecb0 = v3073;

    // 0x141e2cbdb: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t428;
    *(uint8_t*)0x7fff001feda6 = t429;
    *(uint8_t*)0x7fff001feda5 = t430;
    *(uint8_t*)0x7fff001feda4 = t431;
    *(uint8_t*)0x7fff001feda3 = t432;
    *(uint8_t*)0x7fff001feda2 = t433;
    *(uint8_t*)0x7fff001feda1 = t434;
    *(uint64_t*)0x7fff001feda0 = v3086;

    // 0x141e2cbea: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t435;
    *(uint8_t*)0x7fff001fec26 = t436;
    *(uint8_t*)0x7fff001fec25 = t437;
    *(uint8_t*)0x7fff001fec24 = t438;
    *(uint8_t*)0x7fff001fec23 = t439;
    *(uint8_t*)0x7fff001fec22 = t440;
    *(uint8_t*)0x7fff001fec21 = t441;
    *(uint64_t*)0x7fff001fec20 = v3099;

    // 0x141e2cbf9: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t442;
    *(uint8_t*)0x7fff001fed3e = t443;
    *(uint8_t*)0x7fff001fed3d = t444;
    *(uint8_t*)0x7fff001fed3c = t445;
    *(uint8_t*)0x7fff001fed3b = t446;
    *(uint8_t*)0x7fff001fed3a = t447;
    *(uint8_t*)0x7fff001fed39 = t448;
    *(uint64_t*)0x7fff001fed38 = v3112;

    // 0x141e2cc08: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t449;
    *(uint8_t*)0x7fff001fed9e = t450;
    *(uint8_t*)0x7fff001fed9d = t451;
    *(uint8_t*)0x7fff001fed9c = t452;
    *(uint8_t*)0x7fff001fed9b = t453;
    *(uint8_t*)0x7fff001fed9a = t454;
    *(uint8_t*)0x7fff001fed99 = t455;
    *(uint64_t*)0x7fff001fed98 = v3125;

    // 0x141e2cc17: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t456;
    *(uint8_t*)0x7fff001fec1e = t457;
    *(uint8_t*)0x7fff001fec1d = t458;
    *(uint8_t*)0x7fff001fec1c = t459;
    *(uint8_t*)0x7fff001fec1b = t460;
    *(uint8_t*)0x7fff001fec1a = t461;
    *(uint8_t*)0x7fff001fec19 = t462;
    *(uint64_t*)0x7fff001fec18 = v3138;

    // 0x141e2cc47: mov qword ptr [rbp - 0x208], r12
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xee;
    *(uint64_t*)0x7fff001fec28 = v2673;

    // 0x141e2cc8b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v2851;

    // 0x141e2ccb4: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xfff7bd41;

    // 0x141e2ccf7: cmp dword ptr [rbp - 0x10], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2cd03: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2cd1b: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xf7b96;

    // 0x141e2cd33: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0xfff7ce75;

    // 0x141e2ce21: shr esi, 0x1f
    *(bytes<0>*)<sym> = t463;

    // 0x141e2ce27: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t464;
    *(uint8_t*)0x7fff001fedce = t465;
    *(uint8_t*)0x7fff001fedcd = t466;
    *(uint8_t*)0x7fff001fedcc = t467;
    *(uint8_t*)0x7fff001fedcb = t468;
    *(uint8_t*)0x7fff001fedca = t469;
    *(uint8_t*)0x7fff001fedc9 = t470;
    *(uint64_t*)0x7fff001fedc8 = v3790;

    // 0x141e2ce3c: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3814;

    // 0x141e2ce63: cmp r11, r8
    *(bytes<0>*)<sym> = 0x2cbe6eb77d5b4c1a;

    // 0x141e2ce6a: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3872;

    // 0x141e2ce7b: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v3887;

    // 0x141e2cec4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3999;

    // 0x141e2ced7: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4018;

    // 0x141e2cee8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4033;

    // 0x141e2cf2e: mov qword ptr [rcx + rbx], rdx
    *(uint64_t*)0x7fff001fecf0 = v4086;

    // 0x141e2cf8f: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4012;

    // 0x141e2cf96: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4014;

    // 0x141e2cfe9: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffff8cca;

    // 0x141e2cff5: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xf1994;

    // 0x141e2d013: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2d01a: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xaa738;

    // 0x141e2d062: imul esi, eax
    *(bytes<0>*)<sym> = t471;

    // 0x141e2d06a: and edx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x141e2d06c: lea eax, [r8 + rsi]
    *(bytes<0>*)<sym> = t473;

    // 0x141e2d073: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t474;
    *(uint8_t*)0x7fff001fed36 = t475;
    *(uint8_t*)0x7fff001fed35 = t476;
    *(uint8_t*)0x7fff001fed34 = t477;
    *(uint8_t*)0x7fff001fed33 = t478;
    *(uint8_t*)0x7fff001fed32 = t479;
    *(uint8_t*)0x7fff001fed31 = t480;
    *(uint64_t*)0x7fff001fed30 = v4528;

    // 0x141e2d07a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4016;

    // 0x141e2d083: sub eax, edx
    *(bytes<0>*)<sym> = t481;

    // 0x141e2d085: sub eax, edx
    *(bytes<0>*)<sym> = t482;

    // 0x141e2d08d: shr r12d, 0x14
    *(bytes<0>*)<sym> = t483;

    // 0x141e2d091: add r12d, esi
    *(bytes<0>*)<sym> = t484;

    // 0x141e2d094: shr edx, 0x13
    *(bytes<0>*)<sym> = t485;

    // 0x141e2d097: sub r12d, edx
    *(bytes<0>*)<sym> = t486;

    // 0x141e2d0a2: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4641;

    // 0x141e2d0b2: and ecx, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x141e2d0bd: and r9d, esi
    *(bytes<0>*)<sym> = t488;

    // 0x141e2d0c0: add esi, eax
    *(bytes<0>*)<sym> = t489;

    // 0x141e2d0c4: and ebx, r8d
    *(bytes<0>*)<sym> = t490;

    // 0x141e2d0c7: add r9d, r9d
    *(bytes<0>*)<sym> = t491;

    // 0x141e2d0ca: and esi, r8d
    *(bytes<0>*)<sym> = t492;

    // 0x141e2d0d2: neg r9d
    *(bytes<0>*)<sym> = t493;

    // 0x141e2d0d5: cmp ecx, edx
    *(bytes<0>*)<sym> = t494;

    // 0x141e2d0dc: lea r8d, [rax + r9]
    *(bytes<0>*)<sym> = t495;

    // 0x141e2d0e0: add r8d, 0x6460
    *(bytes<0>*)<sym> = t496;

    // 0x141e2d0e7: cmp ecx, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x141e2d0f7: mov ecx, r12d
    *(bytes<0>*)<sym> = t498;

    // 0x141e2d0fa: and ecx, 0xe4
    *(bytes<0>*)<sym> = t499;

    // 0x141e2d100: and r8d, edi
    *(bytes<0>*)<sym> = t500;

    // 0x141e2d106: cmp r8d, esi
    *(bytes<0>*)<sym> = t501;

    // 0x141e2d118: cmp esi, ebx
    *(bytes<0>*)<sym> = t502;

    // 0x141e2d11f: lea eax, [r9 + rcx*2]
    *(bytes<0>*)<sym> = t503;

    // 0x141e2d123: sub r12d, eax
    *(bytes<0>*)<sym> = t504;

    // 0x141e2d15e: shl r12d, 0x14
    *(bytes<0>*)<sym> = t505;

    // 0x141e2d1a8: cmp r15d, esi
    *(bytes<0>*)<sym> = 0xf1994;

    // 0x141e2d1af: cmp r15d, edi
    *(bytes<0>*)<sym> = 0xffff8cca;

    // 0x141e2d1b9: lea esi, [r12 + r8 - 0x71c00000]
    *(bytes<0>*)<sym> = t506;

    // 0x141e2d1d5: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2d1e6: mov dword ptr [r8 + rdi], esi
    *(uint8_t*)0x7fff001fecf3 = t507;
    *(uint8_t*)0x7fff001fecf2 = t508;
    *(uint8_t*)0x7fff001fecf1 = t509;
    *(uint32_t*)0x7fff001fecf0 = v5059;

    // 0x141e2d1ef: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2d2c0: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x51;
    *(uint8_t*)0x7fff001fed8a = 0xcc;
    *(uint8_t*)0x7fff001fed89 = 0x21;
    *(uint64_t*)0x7fff001fed88 = v5342;

    // 0x141e2d310: cmp edx, edi
    *(bytes<0>*)<sym> = 0xffff8cca;

    // 0x141e2d31b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x80084;

    // 0x141e2d336: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfff55872;

    // 0x141e2d33c: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffebe39;

    // 0x141e2d362: mov dword ptr [rcx + r15], eax
    *(uint32_t*)0x7fff001fecf0 = 0xe76f8cca;

    // 0x141e2d3c2: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0xcd;
    *(uint8_t*)0x7fff001fec46 = 0x96;
    *(uint8_t*)0x7fff001fec45 = 0xd0;
    *(uint8_t*)0x7fff001fec44 = 0xcf;
    *(uint8_t*)0x7fff001fec43 = 0x7b;
    *(uint8_t*)0x7fff001fec42 = 0x88;
    *(uint8_t*)0x7fff001fec41 = 0x8d;
    *(uint64_t*)0x7fff001fec40 = v5744;

    // 0x141e2d3d9: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x32;
    *(uint8_t*)0x7fff001fec3e = 0x69;
    *(uint8_t*)0x7fff001fec3d = 0xaf;
    *(uint8_t*)0x7fff001fec3c = 0x2f;
    *(uint8_t*)0x7fff001fec3b = 0x84;
    *(uint8_t*)0x7fff001fec3a = 0x97;
    *(uint8_t*)0x7fff001fec39 = 0x62;
    *(uint64_t*)0x7fff001fec38 = v5773;

    // 0x141e2d3e8: movups xmmword ptr [rax + rcx], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x141e2d438: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5882;

    // 0x141e2d471: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v5944;

    // 0x141e2d4a8: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x178a3bd51a15dbbc;

    // 0x141e2d578: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xfb;
    *(uint64_t*)0x7fff001ff008 = v6226;

    // 0x141e2d688: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = t510;
    *(uint8_t*)0x7fff001fec4e = t511;
    *(uint8_t*)0x7fff001fec4d = t512;
    *(uint8_t*)0x7fff001fec4c = t513;
    *(uint8_t*)0x7fff001fec4b = t514;
    *(uint8_t*)0x7fff001fec4a = t515;
    *(uint8_t*)0x7fff001fec49 = t516;
    *(uint64_t*)0x7fff001fec48 = v6545;

    // 0x141e2d6a8: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v6583;

    // 0x141e2d6bd: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6605;

    // 0x141e2d720: and r14d, r15d
    *(bytes<0>*)<sym> = t517;

    // 0x141e2d726: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = t518;
    *(uint8_t*)0x7fff001fecce = t519;
    *(uint8_t*)0x7fff001feccd = t520;
    *(uint8_t*)0x7fff001feccc = t521;
    *(uint8_t*)0x7fff001feccb = t522;
    *(uint8_t*)0x7fff001fecca = t523;
    *(uint8_t*)0x7fff001fecc9 = t524;
    *(uint64_t*)0x7fff001fecc8 = v6709;

    // 0x141e2d7d3: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6911;

    // 0x141e2d822: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa5392a328b6b5e52;

    // 0x141e2d856: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7065;

    // 0x141e2d867: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec57 = 0x53;
    *(uint8_t*)0x7fff001fec56 = 0x89;
    *(uint8_t*)0x7fff001fec55 = 0x7d;
    *(uint8_t*)0x7fff001fec54 = 0xb9;
    *(uint8_t*)0x7fff001fec53 = 0xfd;
    *(uint8_t*)0x7fff001fec52 = 0x3b;
    *(uint8_t*)0x7fff001fec51 = 0xc7;
    *(uint64_t*)0x7fff001fec50 = v7094;

    // 0x141e2d94f: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v7354;

    // 0x141e2d99f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x84c38b108accde93;

    // 0x141e2d9d8: mov qword ptr [rbp - 0x1d8], r13
    *(uint8_t*)0x7fff001fec5f = 0x39;
    *(uint8_t*)0x7fff001fec5e = 0xa3;
    *(uint8_t*)0x7fff001fec5d = 0x2d;
    *(uint8_t*)0x7fff001fec5c = 0x5;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0xfe;
    *(uint8_t*)0x7fff001fec59 = 0xbf;
    *(uint64_t*)0x7fff001fec58 = v7522;

    // 0x141e2da23: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t525;
    *(uint8_t*)0x7fff001fecc6 = t526;
    *(uint8_t*)0x7fff001fecc5 = t527;
    *(uint8_t*)0x7fff001fecc4 = t528;
    *(uint8_t*)0x7fff001fecc3 = t529;
    *(uint8_t*)0x7fff001fecc2 = t530;
    *(uint8_t*)0x7fff001fecc1 = t531;
    *(uint64_t*)0x7fff001fecc0 = v7632;

    // 0x141e2da55: mov qword ptr [rbp - 0x1d0], rdx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x7f;
    *(uint8_t*)0x7fff001fec64 = 0xff;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x1f;
    *(uint8_t*)0x7fff001fec61 = 0xf0;
    *(uint64_t*)0x7fff001fec60 = v7672;

    // 0x141e2da90: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t532;
    *(uint8_t*)0x7fff001fecd6 = t533;
    *(uint8_t*)0x7fff001fecd5 = t534;
    *(uint8_t*)0x7fff001fecd4 = t535;
    *(uint8_t*)0x7fff001fecd3 = t536;
    *(uint8_t*)0x7fff001fecd2 = t537;
    *(uint8_t*)0x7fff001fecd1 = t538;
    *(uint64_t*)0x7fff001fecd0 = v7735;

    // 0x141e2daba: mov qword ptr [rbp - 0x1c8], r9
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7504;

    // 0x141e2dacb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v7832;

    // 0x141e2dae3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t539;
    *(uint8_t*)0x7fff001fed46 = t540;
    *(uint8_t*)0x7fff001fed45 = t541;
    *(uint8_t*)0x7fff001fed44 = t542;
    *(uint8_t*)0x7fff001fed43 = t543;
    *(uint8_t*)0x7fff001fed42 = t544;
    *(uint8_t*)0x7fff001fed41 = t545;
    *(uint64_t*)0x7fff001fed40 = v7863;

    // 0x141e2db23: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t546;
    *(uint8_t*)0x7fff001fed5e = t547;
    *(uint8_t*)0x7fff001fed5d = t548;
    *(uint8_t*)0x7fff001fed5c = t549;
    *(uint8_t*)0x7fff001fed5b = t550;
    *(uint8_t*)0x7fff001fed5a = t551;
    *(uint8_t*)0x7fff001fed59 = t552;
    *(uint64_t*)0x7fff001fed58 = v7958;

    // 0x141e2db72: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t553;
    *(uint8_t*)0x7fff001fec76 = t554;
    *(uint8_t*)0x7fff001fec75 = t555;
    *(uint8_t*)0x7fff001fec74 = t556;
    *(uint8_t*)0x7fff001fec73 = t557;
    *(uint8_t*)0x7fff001fec72 = t558;
    *(uint8_t*)0x7fff001fec71 = t559;
    *(uint64_t*)0x7fff001fec70 = v8041;

    // 0x141e2db85: or edx, r14d
    *(bytes<0>*)<sym> = t560;

    // 0x141e2db88: lea ecx, [rax + r14]
    *(bytes<0>*)<sym> = t560;

    // 0x141e2db9a: and r9d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x141e2dbb8: lea r10d, [rdi + r8]
    *(bytes<0>*)<sym> = t562;

    // 0x141e2dbbc: or edi, r8d
    *(bytes<0>*)<sym> = t562;

    // 0x141e2dbc1: cmp esi, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x141e2dbc9: cmp ecx, r9d
    *(bytes<0>*)<sym> = t563;

    // 0x141e2dbd0: add r10d, edx
    *(bytes<0>*)<sym> = t564;

    // 0x141e2dbd6: and r11d, r15d
    *(bytes<0>*)<sym> = t565;

    // 0x141e2dbd9: sub r10d, edi
    *(bytes<0>*)<sym> = t566;

    // 0x141e2dbdc: sub r10d, esi
    *(bytes<0>*)<sym> = t567;

    // 0x141e2dbdf: and r15d, r10d
    *(bytes<0>*)<sym> = t568;

    // 0x141e2dbf7: cmp ebx, r11d
    *(bytes<0>*)<sym> = t569;

    // 0x141e2dbfd: add r8d, edx
    *(bytes<0>*)<sym> = t570;

    // 0x141e2dc00: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = t571;

    // 0x141e2dc10: cmp r15d, r11d
    *(bytes<0>*)<sym> = t572;

    // 0x141e2dc16: add edi, esi
    *(bytes<0>*)<sym> = t573;

    // 0x141e2dc18: neg edi
    *(bytes<0>*)<sym> = t574;

    // 0x141e2dc1a: test edi, 0xfffffff
    *(bytes<0>*)<sym> = t575;

    // 0x141e2dc42: movzx eax, al
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x141e2dc64: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t578;
    *(uint8_t*)0x7fff001fedb6 = t579;
    *(uint8_t*)0x7fff001fedb5 = t580;
    *(uint8_t*)0x7fff001fedb4 = t581;
    *(uint8_t*)0x7fff001fedb3 = t582;
    *(uint8_t*)0x7fff001fedb2 = t583;
    *(uint8_t*)0x7fff001fedb1 = t584;
    *(uint64_t*)0x7fff001fedb0 = v8444;

    // 0x141e2dca5: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = t585;
    *(uint8_t*)0x7fff001fed2e = t586;
    *(uint8_t*)0x7fff001fed2d = t587;
    *(uint8_t*)0x7fff001fed2c = t588;
    *(uint8_t*)0x7fff001fed2b = t589;
    *(uint8_t*)0x7fff001fed2a = t590;
    *(uint8_t*)0x7fff001fed29 = t591;
    *(uint64_t*)0x7fff001fed28 = v8520;

    // 0x141e2dd7e: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0xff;
    *(uint8_t*)0x7fff001fec86 = 0xff;
    *(uint8_t*)0x7fff001fec85 = 0xff;
    *(uint8_t*)0x7fff001fec84 = 0xff;
    *(uint8_t*)0x7fff001fec83 = 0x18;
    *(uint8_t*)0x7fff001fec82 = 0x90;
    *(uint8_t*)0x7fff001fec81 = 0x73;
    *(uint64_t*)0x7fff001fec80 = v8764;

    // 0x141e2dd8f: and r9d, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t592;

    // 0x141e2ddd7: mov qword ptr [rbp - 0x1b8], r9
    *(uint8_t*)0x7fff001fec7f = t593;
    *(uint8_t*)0x7fff001fec7e = t594;
    *(uint8_t*)0x7fff001fec7d = t595;
    *(uint8_t*)0x7fff001fec7c = t596;
    *(uint8_t*)0x7fff001fec7b = t597;
    *(uint8_t*)0x7fff001fec7a = t598;
    *(uint8_t*)0x7fff001fec79 = t599;
    *(uint64_t*)0x7fff001fec78 = v8874;

    // 0x141e2dde7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t600;
    *(uint8_t*)0x7fff001fedce = t601;
    *(uint8_t*)0x7fff001fedcd = t602;
    *(uint8_t*)0x7fff001fedcc = t603;
    *(uint8_t*)0x7fff001fedcb = t604;
    *(uint8_t*)0x7fff001fedca = t605;
    *(uint8_t*)0x7fff001fedc9 = t606;
    *(uint64_t*)0x7fff001fedc8 = v8893;

    // 0x141e2de3c: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2de44: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2de88: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2de92: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2dea9: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2deb7: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2dee2: mov qword ptr [rbp - 0x148], r14
    *(uint8_t*)0x7fff001fecef = 0x99;
    *(uint8_t*)0x7fff001fecee = 0x5e;
    *(uint8_t*)0x7fff001feced = 0xc9;
    *(uint8_t*)0x7fff001fecec = 0x3b;
    *(uint8_t*)0x7fff001feceb = 0xe2;
    *(uint8_t*)0x7fff001fecea = 0xf7;
    *(uint8_t*)0x7fff001fece9 = 0x25;
    *(uint64_t*)0x7fff001fece8 = v9316;

    // 0x141e2df07: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9352;

    // 0x141e2df1a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9373;

    // 0x141e2df53: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v9470;

    // 0x141e2df71: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9527;

    // 0x141e2df8e: lea edi, [rdx + r14]
    *(bytes<0>*)<sym> = t607;

    // 0x141e2df94: sub edi, esi
    *(bytes<0>*)<sym> = t608;

    // 0x141e2df98: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v9602;

    // 0x141e2dfaf: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v9661;

    // 0x141e2dfc3: sub edi, eax
    *(bytes<0>*)<sym> = t609;

    // 0x141e2dfc7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9713;

    // 0x141e2dfd7: lea ecx, [rdi + r10]
    *(bytes<0>*)<sym> = t610;

    // 0x141e2dfe4: and edi, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x141e2dfe7: add edi, edi
    *(bytes<0>*)<sym> = t612;

    // 0x141e2dfeb: sub ecx, edi
    *(bytes<0>*)<sym> = t613;

    // 0x141e2dff5: and ecx, eax
    *(bytes<0>*)<sym> = t614;

    // 0x141e2dffa: add edi, eax
    *(bytes<0>*)<sym> = t615;

    // 0x141e2dffc: add ecx, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x141e2e001: sub edi, ecx
    *(bytes<0>*)<sym> = t617;

    // 0x141e2e038: and r14d, eax
    *(bytes<0>*)<sym> = t618;

    // 0x141e2e03b: mov dword ptr [rbp - 0x114], r14d
    *(uint8_t*)0x7fff001fed1f = t619;
    *(uint8_t*)0x7fff001fed1e = t620;
    *(uint8_t*)0x7fff001fed1d = t621;
    *(uint8_t*)0x7fff001fed1c = t622;
    *(uint32_t*)0x7fff001fed1c = v9904;

    // 0x141e2e048: mov dword ptr [rbp - 0x124], r12d
    *(uint8_t*)0x7fff001fed0f = 0x11;
    *(uint8_t*)0x7fff001fed0e = 0xcc;
    *(uint8_t*)0x7fff001fed0d = 0x21;
    *(uint8_t*)0x7fff001fed0c = 0x77;
    *(uint32_t*)0x7fff001fed0c = 0x11cc2177;

    // 0x141e2e05d: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9946;

    // 0x141e2e06b: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9978;

    // 0x141e2e06f: and dword ptr [rbp - 0xc0], eax
    *(uint8_t*)0x7fff001fed73 = 0xe;
    *(uint8_t*)0x7fff001fed72 = 0xdf;
    *(uint8_t*)0x7fff001fed71 = 0x19;
    *(uint8_t*)0x7fff001fed70 = 0x94;
    *(uint32_t*)0x7fff001fed70 = 0xedf1994;

    // 0x141e2e07c: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10010;

    // 0x141e2e080: and dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x7;
    *(uint8_t*)0x7fff001fed76 = 0x6f;
    *(uint8_t*)0x7fff001fed75 = 0x8c;
    *(uint8_t*)0x7fff001fed74 = 0xca;
    *(uint32_t*)0x7fff001fed74 = 0x76f8cca;

    // 0x141e2e090: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x7;
    *(uint8_t*)0x7fff001feda2 = 0x6f;
    *(uint8_t*)0x7fff001feda1 = 0x8c;
    *(uint64_t*)0x7fff001feda0 = v10042;

    // 0x141e2e097: and dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = 0xe;
    *(uint8_t*)0x7fff001fed6e = 0xdf;
    *(uint8_t*)0x7fff001fed6d = 0x19;
    *(uint8_t*)0x7fff001fed6c = 0x94;
    *(uint32_t*)0x7fff001fed6c = 0xedf1994;

    // 0x141e2e0a4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10074;

    // 0x141e2e0a8: and edx, eax
    *(bytes<0>*)<sym> = t623;

    // 0x141e2e0aa: mov dword ptr [rbp - 0x120], edx
    *(uint8_t*)0x7fff001fed13 = t624;
    *(uint8_t*)0x7fff001fed12 = t625;
    *(uint8_t*)0x7fff001fed11 = t626;
    *(uint8_t*)0x7fff001fed10 = t627;
    *(uint32_t*)0x7fff001fed10 = v10092;

    // 0x141e2e0b0: and r11d, eax
    *(bytes<0>*)<sym> = t628;

    // 0x141e2e0b3: mov dword ptr [rbp - 0xb8], r11d
    *(uint8_t*)0x7fff001fed7b = t629;
    *(uint8_t*)0x7fff001fed7a = t630;
    *(uint8_t*)0x7fff001fed79 = t631;
    *(uint8_t*)0x7fff001fed78 = t632;
    *(uint32_t*)0x7fff001fed78 = v10107;

    // 0x141e2e0ba: and esi, eax
    *(bytes<0>*)<sym> = t628;

    // 0x141e2e0bc: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t633;
    *(uint8_t*)0x7fff001fec9e = t634;
    *(uint8_t*)0x7fff001fec9d = t635;
    *(uint8_t*)0x7fff001fec9c = t636;
    *(uint8_t*)0x7fff001fec9b = t637;
    *(uint8_t*)0x7fff001fec9a = t638;
    *(uint8_t*)0x7fff001fec99 = t639;
    *(uint64_t*)0x7fff001fec98 = v10123;

    // 0x141e2e0c3: and r9d, eax
    *(bytes<0>*)<sym> = t640;

    // 0x141e2e0c6: mov dword ptr [rbp - 0x11c], r9d
    *(uint8_t*)0x7fff001fed17 = t641;
    *(uint8_t*)0x7fff001fed16 = t642;
    *(uint8_t*)0x7fff001fed15 = t643;
    *(uint8_t*)0x7fff001fed14 = t644;
    *(uint32_t*)0x7fff001fed14 = v10141;

    // 0x141e2e0cd: and r15d, eax
    *(bytes<0>*)<sym> = t645;

    // 0x141e2e0d0: mov dword ptr [rbp - 0x118], r15d
    *(uint8_t*)0x7fff001fed1b = t646;
    *(uint8_t*)0x7fff001fed1a = t647;
    *(uint8_t*)0x7fff001fed19 = t648;
    *(uint8_t*)0x7fff001fed18 = t649;
    *(uint32_t*)0x7fff001fed18 = v10156;

    // 0x141e2e0d7: and edi, eax
    *(bytes<0>*)<sym> = t650;

    // 0x141e2e0d9: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = t651;
    *(uint8_t*)0x7fff001fec96 = t652;
    *(uint8_t*)0x7fff001fec95 = t653;
    *(uint8_t*)0x7fff001fec94 = t654;
    *(uint8_t*)0x7fff001fec93 = t655;
    *(uint8_t*)0x7fff001fec92 = t656;
    *(uint8_t*)0x7fff001fec91 = t657;
    *(uint64_t*)0x7fff001fec90 = v10172;

    // 0x141e2e0f6: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t658;
    *(uint8_t*)0x7fff001fec8e = t659;
    *(uint8_t*)0x7fff001fec8d = t660;
    *(uint8_t*)0x7fff001fec8c = t661;
    *(uint8_t*)0x7fff001fec8b = t662;
    *(uint8_t*)0x7fff001fec8a = t663;
    *(uint8_t*)0x7fff001fec89 = t664;
    *(uint64_t*)0x7fff001fec88 = v10202;

    // 0x141e2e112: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10235;

    // 0x141e2e11c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t665;
    *(uint8_t*)0x7fff001fedce = t666;
    *(uint8_t*)0x7fff001fedcd = t667;
    *(uint8_t*)0x7fff001fedcc = t668;
    *(uint8_t*)0x7fff001fedcb = t669;
    *(uint8_t*)0x7fff001fedca = t670;
    *(uint8_t*)0x7fff001fedc9 = t671;
    *(uint64_t*)0x7fff001fedc8 = v10250;

    // 0x141e2e150: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v10324;

    // 0x141e2e159: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xf8907336;

    // 0x141e2e162: mov dword ptr [rbp - 0x110], edx
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint8_t*)0x7fff001fed20 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x141e2e174: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10388;

    // 0x141e2e184: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10306;

    // 0x141e2e18c: mov dword ptr [rbp - 0x10c], edx
    *(uint8_t*)0x7fff001fed27 = 0xff;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xff;
    *(uint8_t*)0x7fff001fed24 = 0xf9;
    *(uint32_t*)0x7fff001fed24 = 0xfffffff9;

    // 0x141e2e19b: shr edx, 0x1d
    *(bytes<0>*)<sym> = t672;

    // 0x141e2e1a4: cmp dword ptr [rbp - 0x34], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2e1ac: mov dword ptr [rbp - 0x34], edi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x141e2e1b1: add edx, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x141e2e1b3: mov dword ptr [rbp - 0x38], edx
    *(uint8_t*)0x7fff001fedfb = t674;
    *(uint8_t*)0x7fff001fedfa = t675;
    *(uint8_t*)0x7fff001fedf9 = t676;
    *(uint8_t*)0x7fff001fedf8 = t677;
    *(uint32_t*)0x7fff001fedf8 = v10498;

    // 0x141e2e1c6: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xf120e66c;

    // 0x141e2e1d7: cmp dword ptr [rbp - 0x54], edi
    *(bytes<0>*)<sym> = 0xf8907336;

    // 0x141e2e1de: mov dword ptr [rbp - 0x54], esi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x141e2e1e7: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2e1ee: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141e2e212: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x141e2e21e: cmp dword ptr [rbp - 0x58], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2e226: mov dword ptr [rbp - 0x58], esi
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141e2e22f: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xf120e66c;

    // 0x141e2e236: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x141e2e24f: mov dword ptr [rbp - 0xb4], r12d
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141e2e282: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0xf8907336;

    // 0x141e2e289: mov dword ptr [rbp - 0x78], esi
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x141e2e28e: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2e295: mov dword ptr [rbp - 0x70], esi
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141e2e2cb: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0xe;

    // 0x141e2e2e2: mov dword ptr [rbp - 0x20], r9d
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141e2e2ee: cmp dword ptr [rbp - 0x114], ebx
    *(bytes<0>*)<sym> = t678;

    // 0x141e2e2f8: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = t679;

    // 0x141e2e300: cmp dword ptr [rbp - 0x30], r14d
    *(bytes<0>*)<sym> = 0xf120e66c;

    // 0x141e2e308: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141e2e35e: mov dword ptr [rbp - 0x50], r9d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0xe;

    // 0x141e2e36b: cmp r12d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e2e375: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x141e2e3c6: shr eax, 0x1c
    *(bytes<0>*)<sym> = t680;

    // 0x141e2e3cb: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141e2e3ce: shr r12d, 0x1c
    *(bytes<0>*)<sym> = t681;

    // 0x141e2e3ec: sub edi, esi
    *(bytes<0>*)<sym> = t682;

    // 0x141e2e3fd: mov r10d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t679;

    // 0x141e2e404: add edi, r10d
    *(bytes<0>*)<sym> = t683;

    // 0x141e2e40a: sub edi, r11d
    *(bytes<0>*)<sym> = t684;

    // 0x141e2e416: lea eax, [r12 + rdi*2]
    *(bytes<0>*)<sym> = t685;

    // 0x141e2e424: and eax, edi
    *(bytes<0>*)<sym> = t686;

    // 0x141e2e435: cmp r11d, ebx
    *(bytes<0>*)<sym> = t687;

    // 0x141e2e449: cmp r12d, ecx
    *(bytes<0>*)<sym> = t688;

    // 0x141e2e44c: adc edi, eax
    *(bytes<0>*)<sym> = t689;

    // 0x141e2e454: add edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t690;

    // 0x141e2e466: sub edx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t691;

    // 0x141e2e471: add edx, r10d
    *(bytes<0>*)<sym> = t692;

    // 0x141e2e477: sub edx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t693;

    // 0x141e2e47a: cmp r12d, dword ptr [rbp - 0x124]
    *(bytes<0>*)<sym> = t694;

    // 0x141e2e481: adc edx, 0
    *(bytes<0>*)<sym> = t695;

    // 0x141e2e48a: cmp ebx, ecx
    *(bytes<0>*)<sym> = t696;

    // 0x141e2e49a: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t697;
    *(uint8_t*)0x7fff001fee46 = t698;
    *(uint8_t*)0x7fff001fee45 = t699;
    *(uint8_t*)0x7fff001fee44 = t700;
    *(uint8_t*)0x7fff001fee43 = t701;
    *(uint8_t*)0x7fff001fee42 = t702;
    *(uint8_t*)0x7fff001fee41 = t703;
    *(uint64_t*)0x7fff001fee40 = v11713;

    // 0x141e2e4a5: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t704;
    *(uint8_t*)0x7fff001fee4e = t705;
    *(uint8_t*)0x7fff001fee4d = t706;
    *(uint8_t*)0x7fff001fee4c = t707;
    *(uint8_t*)0x7fff001fee4b = t708;
    *(uint8_t*)0x7fff001fee4a = t709;
    *(uint8_t*)0x7fff001fee49 = t710;
    *(uint64_t*)0x7fff001fee48 = v11726;

    // 0x141e2e4b1: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t711;
    *(uint8_t*)0x7fff001fee76 = t712;
    *(uint8_t*)0x7fff001fee75 = t713;
    *(uint8_t*)0x7fff001fee74 = t714;
    *(uint8_t*)0x7fff001fee73 = t715;
    *(uint8_t*)0x7fff001fee72 = t716;
    *(uint8_t*)0x7fff001fee71 = t717;
    *(uint64_t*)0x7fff001fee70 = v11739;

    // 0x141e2e4bd: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t718;
    *(uint8_t*)0x7fff001fee96 = t719;
    *(uint8_t*)0x7fff001fee95 = t720;
    *(uint8_t*)0x7fff001fee94 = t721;
    *(uint8_t*)0x7fff001fee93 = t722;
    *(uint8_t*)0x7fff001fee92 = t723;
    *(uint8_t*)0x7fff001fee91 = t724;
    *(uint64_t*)0x7fff001fee90 = v11752;

    // 0x141e2e4c9: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t725;
    *(uint8_t*)0x7fff001fef2e = t726;
    *(uint8_t*)0x7fff001fef2d = t727;
    *(uint8_t*)0x7fff001fef2c = t728;
    *(uint8_t*)0x7fff001fef2b = t729;
    *(uint8_t*)0x7fff001fef2a = t730;
    *(uint8_t*)0x7fff001fef29 = t731;
    *(uint64_t*)0x7fff001fef28 = v11765;

    // 0x141e2e4d1: adc edx, 0
    *(bytes<0>*)<sym> = t732;

    // 0x141e2e4d4: sub edx, edi
    *(bytes<0>*)<sym> = t733;

    // 0x141e2e551: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t734;
    *(uint8_t*)0x7fff001fef36 = t735;
    *(uint8_t*)0x7fff001fef35 = t736;
    *(uint8_t*)0x7fff001fef34 = t737;
    *(uint8_t*)0x7fff001fef33 = t738;
    *(uint8_t*)0x7fff001fef32 = t739;
    *(uint8_t*)0x7fff001fef31 = t740;
    *(uint64_t*)0x7fff001fef30 = v11907;

    // 0x141e2e57d: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t741;
    *(uint8_t*)0x7fff001fef3e = t742;
    *(uint8_t*)0x7fff001fef3d = t743;
    *(uint8_t*)0x7fff001fef3c = t744;
    *(uint8_t*)0x7fff001fef3b = t745;
    *(uint8_t*)0x7fff001fef3a = t746;
    *(uint8_t*)0x7fff001fef39 = t747;
    *(uint64_t*)0x7fff001fef38 = v11950;

    // 0x141e2e601: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t748;
    *(uint8_t*)0x7fff001fef66 = t749;
    *(uint8_t*)0x7fff001fef65 = t750;
    *(uint8_t*)0x7fff001fef64 = t751;
    *(uint8_t*)0x7fff001fef63 = t752;
    *(uint8_t*)0x7fff001fef62 = t753;
    *(uint8_t*)0x7fff001fef61 = t754;
    *(uint64_t*)0x7fff001fef60 = v12085;

    // 0x141e2e65f: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t755;
    *(uint8_t*)0x7fff001fef96 = t756;
    *(uint8_t*)0x7fff001fef95 = t757;
    *(uint8_t*)0x7fff001fef94 = t758;
    *(uint8_t*)0x7fff001fef93 = t759;
    *(uint8_t*)0x7fff001fef92 = t760;
    *(uint8_t*)0x7fff001fef91 = t761;
    *(uint64_t*)0x7fff001fef90 = v12177;

    // 0x141e2e6ef: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t762;
    *(uint8_t*)0x7fff001fefb6 = t763;
    *(uint8_t*)0x7fff001fefb5 = t764;
    *(uint8_t*)0x7fff001fefb4 = t765;
    *(uint8_t*)0x7fff001fefb3 = t766;
    *(uint8_t*)0x7fff001fefb2 = t767;
    *(uint8_t*)0x7fff001fefb1 = t768;
    *(uint64_t*)0x7fff001fefb0 = v12362;

    // 0x141e2e761: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12493;

    // 0x141e2e79f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t769;
    *(uint8_t*)0x7fff001fefe6 = t770;
    *(uint8_t*)0x7fff001fefe5 = t771;
    *(uint8_t*)0x7fff001fefe4 = t772;
    *(uint8_t*)0x7fff001fefe3 = t773;
    *(uint8_t*)0x7fff001fefe2 = t774;
    *(uint8_t*)0x7fff001fefe1 = t775;
    *(uint64_t*)0x7fff001fefe0 = v12548;

    // 0x140489666: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x14048966b;

    // 0x140489673: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x140489677;

    // 0x14000fb7c: push r14
    *(uint8_t*)0x7fff001feff7 = t776;
    *(uint8_t*)0x7fff001feff6 = t777;
    *(uint8_t*)0x7fff001feff5 = t778;
    *(uint8_t*)0x7fff001feff4 = t779;
    *(uint8_t*)0x7fff001feff3 = t780;
    *(uint8_t*)0x7fff001feff2 = t781;
    *(uint8_t*)0x7fff001feff1 = t782;
    *(uint64_t*)0x7fff001feff0 = v12771;

    // 0x14000fb7e: push rsi
    *(uint8_t*)0x7fff001fefef = t783;
    *(uint8_t*)0x7fff001fefee = t784;
    *(uint8_t*)0x7fff001fefed = t785;
    *(uint8_t*)0x7fff001fefec = t786;
    *(uint8_t*)0x7fff001fefeb = t787;
    *(uint8_t*)0x7fff001fefea = t788;
    *(uint8_t*)0x7fff001fefe9 = t789;
    *(uint64_t*)0x7fff001fefe8 = v12779;

    // 0x14000fb7f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t790;
    *(uint8_t*)0x7fff001fefe6 = t791;
    *(uint8_t*)0x7fff001fefe5 = t792;
    *(uint8_t*)0x7fff001fefe4 = t793;
    *(uint8_t*)0x7fff001fefe3 = t794;
    *(uint8_t*)0x7fff001fefe2 = t795;
    *(uint8_t*)0x7fff001fefe1 = t796;
    *(uint64_t*)0x7fff001fefe0 = v12811;

    // 0x14000fb80: push rbx
    *(uint8_t*)0x7fff001fefdf = t797;
    *(uint8_t*)0x7fff001fefde = t798;
    *(uint8_t*)0x7fff001fefdd = t799;
    *(uint8_t*)0x7fff001fefdc = t800;
    *(uint8_t*)0x7fff001fefdb = t801;
    *(uint8_t*)0x7fff001fefda = t802;
    *(uint8_t*)0x7fff001fefd9 = t803;
    *(uint64_t*)0x7fff001fefd8 = v12809;

    // 0x14000fbbe: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff0b7 = t804;
    *(uint8_t*)0x7fff001ff0b6 = t805;
    *(uint8_t*)0x7fff001ff0b5 = t806;
    *(uint8_t*)0x7fff001ff0b4 = t807;
    *(uint8_t*)0x7fff001ff0b3 = t808;
    *(uint8_t*)0x7fff001ff0b2 = t809;
    *(uint8_t*)0x7fff001ff0b1 = t810;
    *(uint64_t*)0x7fff001ff0b0 = v12815;

    // 0x14000fbf9: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14000fbfb;

    // 0x82d64af29ae07098: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t811;
    *(uint8_t*)0x82d64af29ae07098 = t811;

    // 0x82d64af29ae0709a: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t812;
    *(uint8_t*)0x82d64af29ae07098 = t812;

    // 0x82d64af29ae0709c: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t813;
    *(uint8_t*)0x82d64af29ae07098 = t813;

    // 0x82d64af29ae0709e: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t814;
    *(uint8_t*)0x82d64af29ae07098 = t814;

    // 0x82d64af29ae070a0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t815;
    *(uint8_t*)0x82d64af29ae07098 = t815;

    // 0x82d64af29ae070a2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t816;
    *(uint8_t*)0x82d64af29ae07098 = t816;

    // 0x82d64af29ae070a4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t817;
    *(uint8_t*)0x82d64af29ae07098 = t817;

    // 0x82d64af29ae070a6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t818;
    *(uint8_t*)0x82d64af29ae07098 = t818;

    // 0x82d64af29ae070a8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t819;
    *(uint8_t*)0x82d64af29ae07098 = t819;

    // 0x82d64af29ae070aa: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t820;
    *(uint8_t*)0x82d64af29ae07098 = t820;

    // 0x82d64af29ae070ac: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t821;
    *(uint8_t*)0x82d64af29ae07098 = t821;

    // 0x82d64af29ae070ae: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t822;
    *(uint8_t*)0x82d64af29ae07098 = t822;

    // 0x82d64af29ae070b0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t823;
    *(uint8_t*)0x82d64af29ae07098 = t823;

    // 0x82d64af29ae070b2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t824;
    *(uint8_t*)0x82d64af29ae07098 = t824;

    // 0x82d64af29ae070b4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t825;
    *(uint8_t*)0x82d64af29ae07098 = t825;

    // 0x82d64af29ae070b6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t826;
    *(uint8_t*)0x82d64af29ae07098 = t826;

    // 0x82d64af29ae070b8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t827;
    *(uint8_t*)0x82d64af29ae07098 = t827;

    // 0x82d64af29ae070ba: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t828;
    *(uint8_t*)0x82d64af29ae07098 = t828;

    // 0x82d64af29ae070bc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t829;
    *(uint8_t*)0x82d64af29ae07098 = t829;

    // 0x82d64af29ae070be: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t830;
    *(uint8_t*)0x82d64af29ae07098 = t830;

    // 0x82d64af29ae070c0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t831;
    *(uint8_t*)0x82d64af29ae07098 = t831;

    // 0x82d64af29ae070c2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t832;
    *(uint8_t*)0x82d64af29ae07098 = t832;

    // 0x82d64af29ae070c4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t833;
    *(uint8_t*)0x82d64af29ae07098 = t833;

    // 0x82d64af29ae070c6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t834;
    *(uint8_t*)0x82d64af29ae07098 = t834;

    // 0x82d64af29ae070c8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t835;
    *(uint8_t*)0x82d64af29ae07098 = t835;

    // 0x82d64af29ae070ca: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t836;
    *(uint8_t*)0x82d64af29ae07098 = t836;

    // 0x82d64af29ae070cc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t837;
    *(uint8_t*)0x82d64af29ae07098 = t837;

    // 0x82d64af29ae070ce: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t838;
    *(uint8_t*)0x82d64af29ae07098 = t838;

    // 0x82d64af29ae070d0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t839;
    *(uint8_t*)0x82d64af29ae07098 = t839;

    // 0x82d64af29ae070d2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t840;
    *(uint8_t*)0x82d64af29ae07098 = t840;

    // 0x82d64af29ae070d4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t841;
    *(uint8_t*)0x82d64af29ae07098 = t841;

    // 0x82d64af29ae070d6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t842;
    *(uint8_t*)0x82d64af29ae07098 = t842;

    // 0x82d64af29ae070d8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t843;
    *(uint8_t*)0x82d64af29ae07098 = t843;

    // 0x82d64af29ae070da: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t844;
    *(uint8_t*)0x82d64af29ae07098 = t844;

    // 0x82d64af29ae070dc: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t845;
    *(uint8_t*)0x82d64af29ae07098 = t845;

    // 0x82d64af29ae070de: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t846;
    *(uint8_t*)0x82d64af29ae07098 = t846;

    // 0x82d64af29ae070e0: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t847;
    *(uint8_t*)0x82d64af29ae07098 = t847;

    // 0x82d64af29ae070e2: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t848;
    *(uint8_t*)0x82d64af29ae07098 = t848;

    // 0x82d64af29ae070e4: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t849;
    *(uint8_t*)0x82d64af29ae07098 = t849;

    // 0x82d64af29ae070e6: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t850;
    *(uint8_t*)0x82d64af29ae07098 = t850;

    // 0x82d64af29ae070e8: add byte ptr [rax], al
    *(uint8_t*)0x82d64af29ae07098 = t851;
    *(uint8_t*)0x82d64af29ae07098 = t851;
```
