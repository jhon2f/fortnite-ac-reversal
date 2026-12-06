# Devirtualized pseudocode — chain driver_140438317

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140438317` |
| seed | `0x1ec62a58769ca494` |
| insns_emulated | `4000` |
| expected_insns | `1606` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25800` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1544 |
| raw mem_writes | 6080 |
| stmts after lifting | 3114 |
| constant-only writes before fold | 1877 |
| constant-only writes after fold  | 1877 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 1115 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25802
```

## CSE common sub-expressions

```
    t1 = (v3661 * v3105)
    t2 = zext<?>(v3690)
    t3 = zext<?>(v3695)
    t4 = zext<?>(v3703)
    t5 = zext<?>(v3706)
    t6 = (v3738 >> 0x16)
    t7 = zext<?>(v3747)
    t8 = zext<?>(v3750)
    t9 = concat(0x0, (((~(v3767) & ~(v3771)) == 1) ? 0x1 : 0x0))
   t10 = zext<?>(v3775)
   t11 = zext<?>(v3784)
   t12 = (v3785 << 0x16)
   t13 = (v3707 | v3795)
   t14 = (v3675 >> 0x2c)
   t15 = zext<?>(v3823)
   t16 = zext<?>(v3832)
   t17 = concat(0x0, (((~(v3849) & ~(v3853)) == 1) ? 0x1 : 0x0))
   t18 = concat(0x0, ((v3869 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3873)
   t20 = zext<?>(v3881)
   t21 = zext<?>(v3889)
   t22 = (v3890 << 0x2c)
   t23 = (v3802 & v3564)
   t24 = (v3905 | v3898)
   t25 = (v3921 ^ v3919)
   t26 = (v3923 * v3919)
   t27 = (v3934 >> 0x3c)
   t28 = (v3943 >> 0x20)
   t29 = (v3945 >> (zext<64>(extract<7:0>(v3936)) & 0x3f))
   t30 = (v3952 ^ v3930)
   t31 = (v3959 * v3919)
   t32 = (v3972 ^ v3970)
   t33 = (v3974 * v3970)
   t34 = (v3985 >> 0x3c)
   t35 = (v3994 >> 0x20)
   t36 = (v3996 >> (zext<64>(extract<7:0>(v3987)) & 0x3f))
   t37 = (v4003 ^ v3981)
   t38 = (v4010 * v3970)
   t39 = (v3966 ^ v4017)
   t40 = (v4030 ^ v4028)
   t41 = (v4032 * v4028)
   t42 = (v4043 >> 0x3c)
   t43 = (v4052 >> 0x20)
   t44 = (v4054 >> (zext<64>(extract<7:0>(v4045)) & 0x3f))
   t45 = (v4068 ^ v4021)
   t46 = (v4061 ^ v4039)
   t47 = (v4077 * v4028)
   t48 = (v4084 ^ v4017)
   t49 = (v4095 ^ v4088)
   t50 = (v4097 | v4070)
   t51 = concat(0x0, ((v4116 == 1) ? 0x1 : 0x0))
   t52 = (v3912 ^ v4127)
   t53 = (v4129 * v4127)
   t54 = (v4140 >> 0x3c)
   t55 = (v4149 >> 0x20)
   t56 = (v4151 >> (zext<64>(extract<7:0>(v4142)) & 0x3f))
   t57 = (v4158 ^ v4136)
   t58 = (v4165 * v4127)
   t59 = (v4172 ^ v4017)
   t60 = concat(0x0, ((v4198 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v4229)
   t62 = zext<?>(v4232)
   t63 = (v3642 * v4233)
   t64 = (v4221 + v4240)
   t65 = (v4262 * v4233)
   t66 = (v4278 + v4270)
   t67 = (v4359 * v4621)
   t68 = (v4649 + v4657)
   t69 = (v4681 * v4621)
   t70 = (v4697 + v4689)
   t71 = zext<?>(v5808)
   t72 = (v4791 * v5809)
   t73 = (v5786 + v5816)
   t74 = (v5911 * v5809)
   t75 = (v5943 + v5951)
   t76 = (v6052 * v5809)
   t77 = (v6156 + v6164)
   t78 = (v6229 * v5809)
   t79 = (v6255 + v6237)
   t80 = zext<?>(v7199)
   t81 = (v7206 ^ v7204)
   t82 = (v7208 * v7204)
   t83 = (v7219 >> 0x3c)
   t84 = (v7228 >> 0x20)
   t85 = (v7230 >> (zext<64>(extract<7:0>(v7221)) & 0x3f))
   t86 = (v7237 ^ v7215)
   t87 = (v7254 * v7204)
   t88 = (v7267 ^ v7265)
   t89 = (v7269 * v7265)
   t90 = (v7280 >> 0x3c)
   t91 = (v7289 >> 0x20)
   t92 = (v7291 >> (zext<64>(extract<7:0>(v7282)) & 0x3f))
   t93 = (v7298 ^ v7276)
   t94 = (v7305 * v7265)
   t95 = (v7312 ^ v7261)
   t96 = (v7327 ^ v7320)
   t97 = concat(0x0, ((v7341 == 0) ? 0x1 : 0x0))
   t98 = (v7358 ^ v7356)
   t99 = (v7360 * v7356)
  t100 = (v7371 >> 0x3c)
  t101 = (v7380 >> 0x20)
  t102 = (v7382 >> (zext<64>(extract<7:0>(v7373)) & 0x3f))
  t103 = (v7389 ^ v7367)
  t104 = (v7396 * v7356)
  t105 = (v7403 ^ v7261)
  t106 = (v7414 ^ v7407)
  t107 = concat(0x0, ((v7428 == 0) ? 0x1 : 0x0))
  t108 = (v7423 | v7336)
  t109 = concat(extract<63:8>(v7336), ((v7448 == 1) ? 0x1 : 0x0))
  t110 = concat(extract<63:8>(v7336), 0x0)
  t111 = (v7461 ^ v7459)
  t112 = (v7474 * v7459)
  t113 = (v7485 >> 0x3c)
  t114 = (v7494 >> 0x20)
  t115 = (v7496 >> (zext<64>(extract<7:0>(v7487)) & 0x3f))
  t116 = (v7503 ^ v7481)
  t117 = (v7510 * v7459)
  t118 = (v7517 ^ v7261)
  t119 = concat(0x0, ((v7543 == 0) ? 0x1 : 0x0))
  t120 = concat(0x0, ((v7543 == 1) ? 0x1 : 0x0))
  t121 = (v7586 ^ v7584)
  t122 = (v7588 * v7584)
  t123 = (v7599 >> 0x3c)
  t124 = (v7608 >> 0x20)
  t125 = (v7610 >> (zext<64>(extract<7:0>(v7601)) & 0x3f))
  t126 = (v7617 ^ v7595)
  t127 = (v7624 * v7584)
  t128 = (v7631 ^ v7261)
  t129 = (v7671 + v7663)
  t130 = (v8319 * v8321)
  t131 = (v8530 | v8523)
  t132 = (v8539 | v7545)
  t133 = (v8541 | v8532)
  t134 = zext<?>(v8566)
  t135 = concat(extract<63:8>(v8567), (((v4198 == 1) ? 0x1 : 0x0) & v4124))
  t136 = zext<?>(v8584)
  t137 = (v8658 * v8640)
  t138 = (v8640 * v8664)
  t139 = extract<127:64>((zext<?>(v8640) * 0xd10d52c4b7015548))
  t140 = (v8667 + v8660)
  t141 = (v8666 + v8679)
  t142 = ((v8689 + v8671) + zext<?>(v8683))
  t143 = (v8756 - v8754)
  t144 = -(v8754)
  t145 = (v8881 - v8872)
  t146 = (v8891 + v8883)
  t147 = (v8903 + v8951)
  t148 = (v8981 - v8983)
  t149 = (v9043 + v8983)
  t150 = zext<?>(v9070)
  t151 = zext<?>(v9078)
  t152 = zext<?>(v9095)
  t153 = zext<?>(v9098)
  t154 = zext<?>(v9106)
  t155 = (v9132 >> 0x1d)
  t156 = zext<?>(v9141)
  t157 = zext<?>(v9144)
  t158 = zext<?>(v9152)
  t159 = zext<?>(v9155)
  t160 = concat(0x0, (((~(v9189) & ~(v9193)) == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v9207)
  t162 = zext<?>(v9223)
  t163 = zext<?>(v9232)
  t164 = (v9224 << 0x1d)
  t165 = (v8879 >> 0x3a)
  t166 = concat(0x0, extract<7:0>(v9263))
  t167 = concat(extract<63:8>(v9145), 0x0)
  t168 = concat(extract<63:8>(v9233), (((~(v9322) & ~(v9326)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v9330)
  t170 = zext<?>(v9339)
  t171 = concat(0x0, ((v9353 == 1) ? 0x1 : 0x0))
  t172 = concat(0x0, ((((~(v9189) & ~(v9193)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)))
  t173 = concat(0x0, (((((~(v9189) & ~(v9193)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)) | (((~(v9322) & ~(v9326)) == 1) ? 0x1 : 0x0)))
  t174 = concat(0x0, ((((((~(v9189) & ~(v9193)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)) | (((~(v9322) & ~(v9326)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9263)))
  t175 = concat(0x0, (extract<7:0>(v9263) - ((((((~(v9189) & ~(v9193)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)) | (((~(v9322) & ~(v9326)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9263))))
  t176 = (v9403 & v9247)
  t177 = zext<?>(v9413)
  t178 = (v9414 << 0x3a)
  t179 = (v9405 | v9416)
  t180 = (v9430 * v9432)
  t181 = (v9432 - v9423)
  t182 = (v9434 - v9452)
  t183 = concat(extract<63:8>(v9769), 0x0)
  t184 = (v9819 - v9452)
  t185 = (v9841 + v9834)
  t186 = (v10115 * v10095)
  t187 = (v10231 * v10233)
  t188 = (v10233 * v10239)
  t189 = extract<127:64>((zext<?>(v10233) * 0xdb82504382181d0c))
  t190 = (v10242 + v10235)
  t191 = (v10241 + v10254)
  t192 = ((v10264 + v10246) + zext<?>(v10258))
  t193 = (v10322 ^ v10318)
  t194 = (v10324 * v10318)
  t195 = (v10335 >> 0x3c)
  t196 = (v10344 >> 0x20)
  t197 = (v10346 >> (zext<64>(extract<7:0>(v10337)) & 0x3f))
  t198 = (v10320 ^ v10371)
  t199 = (v10373 * v10371)
  t200 = (v10384 >> 0x3c)
  t201 = (v10393 >> 0x20)
  t202 = (v10395 >> (zext<64>(extract<7:0>(v10386)) & 0x3f))
  t203 = zext<?>(v10409)
  t204 = zext<?>(v10417)
  t205 = zext<?>(v10422)
  t206 = zext<?>(v10430)
  t207 = zext<?>(v10435)
  t208 = (v10443 & v9978)
  t209 = concat(extract<63:8>(v10436), (extract<7:0>(v10435) ^ 0xe4))
  t210 = concat(extract<63:8>(v10436), ((extract<7:0>(v10435) ^ 0xe4) + 0x31))
  t211 = zext<?>(v10472)
  t212 = (v10473 | v10454)
  t213 = (v10482 * v10475)
  t214 = (v10637 - v10629)
  t215 = (v10647 + v10639)
  t216 = (v11102 * v11100)
  t217 = (v11108 >> 0x20)
  t218 = (v11117 >> 0x3c)
  t219 = (v11110 >> (zext<64>(extract<7:0>(v11119)) & 0x3f))
  t220 = (v11126 ^ v11104)
  t221 = (v11135 * v11100)
  t222 = (v11142 ^ v11096)
  t223 = (v11167 * v11146)
  t224 = -(v11169)
  t225 = (v11185 * v11146)
  t226 = (v11191 ^ v11096)
  t227 = (v11193 ^ v11187)
  t228 = (v11207 * v11146)
  t229 = (v11213 - v11209)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v3040)
  t315 = extract<55:48>(v3040)
  t316 = extract<47:40>(v3040)
  t317 = extract<39:32>(v3040)
  t318 = extract<31:24>(v3040)
  t319 = extract<23:16>(v3040)
  t320 = extract<15:8>(v3040)
  t321 = extract<63:56>(v3079)
  t322 = extract<55:48>(v3079)
  t323 = extract<47:40>(v3079)
  t324 = extract<39:32>(v3079)
  t325 = extract<31:24>(v3079)
  t326 = extract<23:16>(v3079)
  t327 = extract<15:8>(v3079)
  t328 = extract<63:56>(v3092)
  t329 = extract<55:48>(v3092)
  t330 = extract<47:40>(v3092)
  t331 = extract<39:32>(v3092)
  t332 = extract<31:24>(v3092)
  t333 = extract<23:16>(v3092)
  t334 = extract<15:8>(v3092)
  t335 = extract<63:56>(v3105)
  t336 = extract<55:48>(v3105)
  t337 = extract<47:40>(v3105)
  t338 = extract<39:32>(v3105)
  t339 = extract<31:24>(v3105)
  t340 = extract<23:16>(v3105)
  t341 = extract<15:8>(v3105)
  t342 = extract<63:56>(v3131)
  t343 = extract<55:48>(v3131)
  t344 = extract<47:40>(v3131)
  t345 = extract<39:32>(v3131)
  t346 = extract<31:24>(v3131)
  t347 = extract<23:16>(v3131)
  t348 = extract<15:8>(v3131)
  t349 = extract<63:56>(v3157)
  t350 = extract<55:48>(v3157)
  t351 = extract<47:40>(v3157)
  t352 = extract<39:32>(v3157)
  t353 = extract<31:24>(v3157)
  t354 = extract<23:16>(v3157)
  t355 = extract<15:8>(v3157)
  t356 = extract<63:56>(v3170)
  t357 = extract<55:48>(v3170)
  t358 = extract<47:40>(v3170)
  t359 = extract<39:32>(v3170)
  t360 = extract<31:24>(v3170)
  t361 = extract<23:16>(v3170)
  t362 = extract<15:8>(v3170)
  t363 = extract<63:56>(v3209)
  t364 = extract<55:48>(v3209)
  t365 = extract<47:40>(v3209)
  t366 = extract<39:32>(v3209)
  t367 = extract<31:24>(v3209)
  t368 = extract<23:16>(v3209)
  t369 = extract<15:8>(v3209)
  t370 = extract<31:0>(v3675)
  t371 = (v3690 & 0x3fffff)
  t372 = extract<31:0>((v3673 + v3675))
  t373 = (v3703 & 0x3fffff)
  t374 = extract<31:0>(v3740)
  t375 = (v3747 & 0x3fffff)
  t376 = (v3695 - v3706)
  t377 = (0x1800000 + extract<31:0>(v3773))
  t378 = (extract<31:0>(v3740) + v3775)
  t379 = (extract<31:0>(v3816) + 0x6)
  t380 = (v3784 & 0x3fffff)
  t381 = (v3750 - v3832)
  t382 = (v3775 & 0x3fffff)
  t383 = (extract<31:0>(v3871) & extract<31:0>(v3773))
  t384 = (v3873 | extract<31:0>(v3855))
  t385 = (v3881 + v3823)
  t386 = ((v4116 == 1) ? 0x1 : 0x0)
  t387 = extract<31:0>(v4118)
  t388 = (v4176 - v4183)
  t389 = ((v4198 == 1) ? 0x1 : 0x0)
  t390 = extract<31:0>(v4200)
  t391 = (v4229 & extract<31:0>(v4200))
  t392 = extract<63:56>(v4621)
  t393 = extract<55:48>(v4621)
  t394 = extract<47:40>(v4621)
  t395 = extract<39:32>(v4621)
  t396 = extract<31:24>(v4232)
  t397 = extract<23:16>(v4232)
  t398 = extract<15:8>(v4232)
  t399 = (0x1 | v4232)
  t400 = (extract<31:0>(v3157) * 0xea0ddbbd)
  t401 = extract<63:56>(v7200)
  t402 = extract<55:48>(v7200)
  t403 = extract<47:40>(v7200)
  t404 = extract<39:32>(v7200)
  t405 = extract<31:24>(v7199)
  t406 = extract<23:16>(v7199)
  t407 = extract<15:8>(v7199)
  t408 = (v7521 - v7528)
  t409 = extract<63:56>(v7635)
  t410 = extract<55:48>(v7635)
  t411 = extract<47:40>(v7635)
  t412 = extract<39:32>(v7635)
  t413 = extract<31:24>(v7635)
  t414 = extract<23:16>(v7635)
  t415 = extract<15:8>(v7635)
  t416 = (((v4198 == 1) ? 0x1 : 0x0) & v4124)
  t417 = zext<?>(v8583)
  t418 = extract<63:56>(v8640)
  t419 = extract<55:48>(v8640)
  t420 = extract<47:40>(v8640)
  t421 = extract<39:32>(v8640)
  t422 = extract<31:24>(v8640)
  t423 = extract<23:16>(v8640)
  t424 = extract<15:8>(v8640)
  t425 = extract<63:56>(v8851)
  t426 = extract<55:48>(v8851)
  t427 = extract<47:40>(v8851)
  t428 = extract<39:32>(v8851)
  t429 = extract<31:24>(v8851)
  t430 = extract<23:16>(v8851)
  t431 = extract<15:8>(v8851)
  t432 = extract<63:56>(v8955)
  t433 = extract<55:48>(v8955)
  t434 = extract<47:40>(v8955)
  t435 = extract<39:32>(v8955)
  t436 = extract<31:24>(v8955)
  t437 = extract<23:16>(v8955)
  t438 = extract<15:8>(v8955)
  t439 = extract<63:56>(v9047)
  t440 = extract<55:48>(v9047)
  t441 = extract<47:40>(v9047)
  t442 = extract<39:32>(v9047)
  t443 = extract<31:24>(v9047)
  t444 = extract<23:16>(v9047)
  t445 = extract<15:8>(v9047)
  t446 = extract<31:0>(v8879)
  t447 = (v9095 & 0x1fffffff)
  t448 = (v9078 & 0x1fffffff)
  t449 = extract<31:0>(v9134)
  t450 = (v9141 & 0x1fffffff)
  t451 = -(v9106)
  t452 = (v9152 & 0x1fffffff)
  t453 = -(extract<31:0>(v9195))
  t454 = (0x1fffffff & v9223)
  t455 = (v9232 - v9207)
  t456 = (v9155 + extract<31:0>(v9195))
  t457 = -(v9330)
  t458 = (v9339 & 0x1fffffff)
  t459 = (extract<7:0>(v9263) - ((((((~(v9189) & ~(v9193)) == 1) ? 0x1 : 0x0) & ((v9353 == 1) ? 0x1 : 0x0)) | (((~(v9322) & ~(v9326)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9263)))
  t460 = zext<?>(v9412)
  t461 = extract<63:56>(v9743)
  t462 = extract<55:48>(v9743)
  t463 = extract<47:40>(v9743)
  t464 = extract<39:32>(v9743)
  t465 = extract<31:24>(v9743)
  t466 = extract<23:16>(v9743)
  t467 = extract<15:8>(v9743)
  t468 = extract<63:56>(v9756)
  t469 = extract<55:48>(v9756)
  t470 = extract<47:40>(v9756)
  t471 = extract<39:32>(v9756)
  t472 = extract<31:24>(v9756)
  t473 = extract<23:16>(v9756)
  t474 = extract<15:8>(v9756)
  t475 = extract<63:56>(v9769)
  t476 = extract<55:48>(v9769)
  t477 = extract<47:40>(v9769)
  t478 = extract<39:32>(v9769)
  t479 = extract<31:24>(v9769)
  t480 = extract<23:16>(v9769)
  t481 = extract<15:8>(v9769)
  t482 = extract<63:56>(v9911)
  t483 = extract<55:48>(v9911)
  t484 = extract<47:40>(v9911)
  t485 = extract<39:32>(v9911)
  t486 = extract<31:24>(v9911)
  t487 = extract<23:16>(v9911)
  t488 = extract<15:8>(v9911)
  t489 = extract<63:56>(v10177)
  t490 = extract<55:48>(v10177)
  t491 = extract<47:40>(v10177)
  t492 = extract<39:32>(v10177)
  t493 = extract<31:24>(v10177)
  t494 = extract<23:16>(v10177)
  t495 = extract<15:8>(v10177)
  t496 = extract<63:56>(v10212)
  t497 = extract<55:48>(v10212)
  t498 = extract<47:40>(v10212)
  t499 = extract<39:32>(v10212)
  t500 = extract<31:24>(v10212)
  t501 = extract<23:16>(v10212)
  t502 = extract<15:8>(v10212)
  t503 = (extract<31:0>(v10331) ^ extract<31:0>(v10353))
  t504 = (0xe54e6a93 * v10409)
  t505 = (extract<31:0>(v10380) ^ extract<31:0>(v10402))
  t506 = (0xb776d95d * v10422)
  t507 = (v10430 ^ v10417)
  t508 = ((extract<7:0>(v10435) ^ 0xe4) + 0x31)
  t509 = zext<?>(v10471)
  t510 = extract<63:56>(v10974)
  t511 = extract<55:48>(v10974)
  t512 = extract<47:40>(v10974)
  t513 = extract<39:32>(v10974)
  t514 = extract<31:24>(v10974)
  t515 = extract<23:16>(v10974)
  t516 = extract<15:8>(v10974)
  t517 = extract<63:56>(v10982)
  t518 = extract<55:48>(v10982)
  t519 = extract<47:40>(v10982)
  t520 = extract<39:32>(v10982)
  t521 = extract<31:24>(v10982)
  t522 = extract<23:16>(v10982)
  t523 = extract<15:8>(v10982)
  t524 = extract<63:56>(v11014)
  t525 = extract<55:48>(v11014)
  t526 = extract<47:40>(v11014)
  t527 = extract<39:32>(v11014)
  t528 = extract<31:24>(v11014)
  t529 = extract<23:16>(v11014)
  t530 = extract<15:8>(v11014)
  t531 = extract<63:56>(v11012)
  t532 = extract<55:48>(v11012)
  t533 = extract<47:40>(v11012)
  t534 = extract<39:32>(v11012)
  t535 = extract<31:24>(v11012)
  t536 = extract<23:16>(v11012)
  t537 = extract<15:8>(v11012)
  t538 = extract<7:0>(v11160)
  t539 = (0x2 * extract<7:0>(v11160))
  t540 = (0x3 * extract<7:0>(v11160))
  t541 = (0x4 * extract<7:0>(v11160))
  t542 = (0x5 * extract<7:0>(v11160))
  t543 = (0x6 * extract<7:0>(v11160))
  t544 = (0x7 * extract<7:0>(v11160))
  t545 = (0x8 * extract<7:0>(v11160))
  t546 = (0x9 * extract<7:0>(v11160))
  t547 = (0xa * extract<7:0>(v11160))
  t548 = (0xb * extract<7:0>(v11160))
  t549 = (0xc * extract<7:0>(v11160))
  t550 = (0xd * extract<7:0>(v11160))
  t551 = (0xe * extract<7:0>(v11160))
  t552 = (0xf * extract<7:0>(v11160))
  t553 = (0x10 * extract<7:0>(v11160))
  t554 = (0x11 * extract<7:0>(v11160))
  t555 = (0x12 * extract<7:0>(v11160))
  t556 = (0x13 * extract<7:0>(v11160))
  t557 = (0x14 * extract<7:0>(v11160))
  t558 = (0x15 * extract<7:0>(v11160))
  t559 = (0x16 * extract<7:0>(v11160))
  t560 = (0x17 * extract<7:0>(v11160))
  t561 = (0x18 * extract<7:0>(v11160))
  t562 = (0x19 * extract<7:0>(v11160))
  t563 = (0x1a * extract<7:0>(v11160))
  t564 = (0x1b * extract<7:0>(v11160))
  t565 = (0x1c * extract<7:0>(v11160))
  t566 = (0x1d * extract<7:0>(v11160))
  t567 = (0x1e * extract<7:0>(v11160))
  t568 = (0x1f * extract<7:0>(v11160))
  t569 = (0x20 * extract<7:0>(v11160))
  t570 = (0x21 * extract<7:0>(v11160))
  t571 = (0x22 * extract<7:0>(v11160))
  t572 = (0x23 * extract<7:0>(v11160))
  t573 = (0x24 * extract<7:0>(v11160))
  t574 = (0x25 * extract<7:0>(v11160))
  t575 = (0x26 * extract<7:0>(v11160))
  t576 = (0x27 * extract<7:0>(v11160))
  t577 = (0x28 * extract<7:0>(v11160))
  t578 = (0x29 * extract<7:0>(v11160))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426c9bd5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1427f738e: mov rbp, rsp
    rbp = v2770;

    // 0x1427f739d: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1427f73a5: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1427f73d3: mov rsi, rcx
    rsi = v2829;

    // 0x1427f73de: mov rax, r14
    rax = v2794;

    // 0x1427f7414: mov rcx, r13
    rcx = v2792;

    // 0x1427f7429: mov rdx, r10
    rdx = v2935;

    // 0x1427f7433: mov rdi, r13
    rdi = v2792;

    // 0x1427f7463: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1427f746e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1427f748f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1427f749b: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1427f74a7: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1427f74b6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1427f74c5: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1427f74d4: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1427f74e3: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1427f74f2: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x1427f751f: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1427f752e: mov r10, r11
    r10 = v2844;

    // 0x1427f753f: mov r11, r15
    r11 = v2796;

    // 0x1427f7570: mov r15, rax
    r15 = v3293;

    // 0x1427f7577: mov rax, r10
    rax = v3222;

    // 0x1427f759c: sub r9, r10
    r9 = v3349;

    // 0x1427f75a2: mov rax, r14
    rax = v2794;

    // 0x1427f75a9: add r8, r10
    r8 = v3369;

    // 0x1427f75ac: mov r15, qword ptr [rbp - 0x18]
    r15 = v2829;

    // 0x1427f75b4: add r8, r9
    r8 = v3390;

    // 0x1427f75e5: add r9, r10
    r9 = v3441;

    // 0x1427f760e: mov r9, rcx
    r9 = v3502;

    // 0x1427f7693: mov r10, qword ptr [r8 + rdi]
    r10 = v3020;

    // 0x1427f7697: imul rcx, rbx
    rcx = t1;

    // 0x1427f76a2: mov r12d, ecx
    r12 = t2;

    // 0x1427f76aa: and r12d, eax
    r12 = t3;

    // 0x1427f76ad: lea r9d, [r10 + rcx]
    r9 = t4;

    // 0x1427f76b1: and r9d, eax
    r9 = t5;

    // 0x1427f76b9: mov r8, r10
    r8 = v3673;

    // 0x1427f76bc: mov rax, r10
    rax = v3673;

    // 0x1427f76c7: mov r13, rcx
    r13 = v3675;

    // 0x1427f76ca: shr r13, 0x16
    r13 = t6;

    // 0x1427f76ce: mov r10d, r13d
    r10 = t7;

    // 0x1427f76d1: and r10d, edi
    r10 = t8;

    // 0x1427f76d9: seta bl
    rbx = t9;

    // 0x1427f76dc: add r8d, ebx
    r8 = t10;

    // 0x1427f76df: add r13d, r8d
    r13 = t11;

    // 0x1427f76e2: mov r12d, r13d
    r12 = t11;

    // 0x1427f76e5: shl r13, 0x16
    r13 = t12;

    // 0x1427f76e9: or r9, r13
    r9 = t13;

    // 0x1427f76f0: shr rcx, 0x2c
    rcx = t14;

    // 0x1427f76f4: add ecx, eax
    rcx = t15;

    // 0x1427f76f6: and r12d, edi
    r12 = t16;

    // 0x1427f76ff: seta r13b
    r13 = t17;

    // 0x1427f770d: sete r10b
    r10 = t18;

    // 0x1427f7711: and r10d, ebx
    r10 = t19;

    // 0x1427f7714: or r10d, r13d
    r10 = t20;

    // 0x1427f7717: add r10d, ecx
    r10 = t21;

    // 0x1427f771a: shl r10, 0x2c
    r10 = t22;

    // 0x1427f771e: and r9, r14
    r9 = t23;

    // 0x1427f7721: or r9, r10
    r9 = t24;

    // 0x1427f772e: mov rbx, r9
    rbx = v3912;

    // 0x1427f7731: xor rbx, r10
    rbx = t25;

    // 0x1427f7734: imul rbx, r10
    rbx = t26;

    // 0x1427f7738: mov rcx, rbx
    rcx = v3930;

    // 0x1427f773b: shr rcx, 0x3c
    rcx = t27;

    // 0x1427f773f: mov r8, rbx
    r8 = v3930;

    // 0x1427f7742: shr r8, 0x20
    r8 = t28;

    // 0x1427f7746: shr r8, cl
    r8 = t29;

    // 0x1427f7749: xor r8, rbx
    r8 = t30;

    // 0x1427f774c: imul r8, r10
    r8 = t31;

    // 0x1427f775a: mov r12, r9
    r12 = v3912;

    // 0x1427f775d: xor r12, r10
    r12 = t32;

    // 0x1427f7760: imul r12, r10
    r12 = t33;

    // 0x1427f7764: mov rcx, r12
    rcx = v3981;

    // 0x1427f7767: shr rcx, 0x3c
    rcx = t34;

    // 0x1427f776b: mov rbx, r12
    rbx = v3981;

    // 0x1427f776e: shr rbx, 0x20
    rbx = t35;

    // 0x1427f7772: shr rbx, cl
    rbx = t36;

    // 0x1427f7775: xor rbx, r12
    rbx = t37;

    // 0x1427f7778: imul rbx, r10
    rbx = t38;

    // 0x1427f777c: xor r8, rbx
    r8 = t39;

    // 0x1427f7789: mov r12, r9
    r12 = v3912;

    // 0x1427f778c: xor r12, r10
    r12 = t40;

    // 0x1427f778f: imul r12, r10
    r12 = t41;

    // 0x1427f7793: mov rcx, r12
    rcx = v4039;

    // 0x1427f7796: shr rcx, 0x3c
    rcx = t42;

    // 0x1427f779a: mov r13, r12
    r13 = v4039;

    // 0x1427f779d: shr r13, 0x20
    r13 = t43;

    // 0x1427f77a1: shr r13, cl
    r13 = t44;

    // 0x1427f77ae: xor rcx, r8
    rcx = t45;

    // 0x1427f77b1: xor r13, r12
    r13 = t46;

    // 0x1427f77b4: imul r13, r10
    r13 = t47;

    // 0x1427f77b8: xor r13, rbx
    r13 = t48;

    // 0x1427f77c5: xor r8, r13
    r8 = t49;

    // 0x1427f77ca: or r8, rcx
    r8 = t50;

    // 0x1427f77cd: sete al
    rax = t51;

    // 0x1427f77e0: xor r9, r8
    r9 = t52;

    // 0x1427f77e3: imul r9, r8
    r9 = t53;

    // 0x1427f77e7: mov rcx, r9
    rcx = v4136;

    // 0x1427f77ea: shr rcx, 0x3c
    rcx = t54;

    // 0x1427f77ee: mov r10, r9
    r10 = v4136;

    // 0x1427f77f1: shr r10, 0x20
    r10 = t55;

    // 0x1427f77f5: shr r10, cl
    r10 = t56;

    // 0x1427f77f8: xor r10, r9
    r10 = t57;

    // 0x1427f77fb: imul r10, r8
    r10 = t58;

    // 0x1427f77ff: xor r10, rbx
    r10 = t59;

    // 0x1427f7811: sete bl
    rbx = t60;

    // 0x1427f781a: mov r11, qword ptr [rbp - 0x58]
    r11 = v2848;

    // 0x1427f782e: mov edx, eax
    rdx = t61;

    // 0x1427f7830: and edx, ebx
    rdx = t62;

    // 0x1427f7832: imul rsi, rdx
    rsi = t63;

    // 0x1427f7836: add rcx, rsi
    rcx = t64;

    // 0x1427f7841: mov rcx, qword ptr [rcx + rax]
    rcx = v3020;

    // 0x1427f7852: imul rsi, rdx
    rsi = t65;

    // 0x1427f7856: add rsi, rcx
    rsi = t66;

    // 0x1427f785d: mov rax, qword ptr [rsi + rax]
    rax = v3020;

    // 0x1427f786b: mov r14, qword ptr [rbp - 0x28]
    r14 = v3237;

    // 0x1427f7872: mov r8, qword ptr [rbp - 0x10]
    r8 = v3613;

    // 0x1427f7883: mov r13, rax
    r13 = v4294;

    // 0x1427f788d: mov rcx, r13
    rcx = v4328;

    // 0x1427f7894: mov r12, r13
    r12 = v4328;

    // 0x1427f78bc: mov r13, rax
    r13 = v4294;

    // 0x1427f78c6: mov rcx, r13
    rcx = v4389;

    // 0x1427f78cd: mov r8, r13
    r8 = v4389;

    // 0x1427f78eb: mov rbx, rax
    rbx = v4294;

    // 0x1427f78f5: mov rcx, rbx
    rcx = v4447;

    // 0x1427f78fc: mov r13, rbx
    r13 = v4447;

    // 0x1427f794a: mov rcx, rax
    rcx = v4544;

    // 0x1427f7951: mov r10, rax
    r10 = v4544;

    // 0x1427f7984: or ecx, edx
    rcx = t62;

    // 0x1427f799a: imul r9, rcx
    r9 = t67;

    // 0x1427f799e: add rax, r9
    rax = t68;

    // 0x1427f79a9: mov rax, qword ptr [rax + rsi]
    rax = v3020;

    // 0x1427f79b4: mov rbx, rdx
    rbx = v4677;

    // 0x1427f79bd: imul rbx, rcx
    rbx = t69;

    // 0x1427f79c1: add rbx, rax
    rbx = t70;

    // 0x1427f79df: mov rax, rdx
    rax = v4718;

    // 0x1427f79ef: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3144;

    // 0x1427f79f6: mov rsi, rdi
    rsi = v4749;

    // 0x1427f79f9: xor rsi, rdx
    rsi = v4747;

    // 0x1427f7a00: mov rcx, rsi
    rcx = v4760;

    // 0x1427f7a07: mov r12, rsi
    r12 = v4760;

    // 0x1427f7a2f: mov rdx, rdi
    rdx = v4749;

    // 0x1427f7a32: xor rdx, rax
    rdx = v4810;

    // 0x1427f7a39: mov rcx, rdx
    rcx = v4821;

    // 0x1427f7a40: mov r9, rdx
    r9 = v4821;

    // 0x1427f7a6b: mov r9, rdi
    r9 = v4749;

    // 0x1427f7a6e: mov r14, rdi
    r14 = v4749;

    // 0x1427f7a71: xor r9, rdx
    r9 = v4877;

    // 0x1427f7a78: mov rcx, r9
    rcx = v4890;

    // 0x1427f7a7f: mov rax, r9
    rax = v4890;

    // 0x1427f7a9d: xor r14, rdx
    r14 = v4937;

    // 0x1427f7aa4: mov rcx, r14
    rcx = v4946;

    // 0x1427f7aab: mov r13, r14
    r13 = v4946;

    // 0x1427f7ae1: mov rdi, qword ptr [rbx + r15]
    rdi = v3020;

    // 0x1427f7aef: mov r13, rdi
    r13 = v5017;

    // 0x1427f7af9: mov rcx, r13
    rcx = v5030;

    // 0x1427f7b00: mov rdx, r13
    rdx = v5030;

    // 0x1427f7b14: mov rax, rdi
    rax = v5017;

    // 0x1427f7b1e: mov rcx, rax
    rcx = v5070;

    // 0x1427f7b25: mov rsi, rax
    rsi = v5070;

    // 0x1427f7b61: mov rdx, rdi
    rdx = v5017;

    // 0x1427f7b6b: mov rcx, rdx
    rcx = v5162;

    // 0x1427f7b72: mov r14, rdx
    r14 = v5162;

    // 0x1427f7ba7: mov rcx, rdi
    rcx = v5230;

    // 0x1427f7bae: mov r13, rdi
    r13 = v5230;

    // 0x1427f7bd6: or r9, r8
    r9 = v4870;

    // 0x1427f7bdd: or r9, r12
    r9 = v5004;

    // 0x1427f7c17: mov rsi, rax
    rsi = v5419;

    // 0x1427f7c1a: mov rdi, rax
    rdi = v5419;

    // 0x1427f7c1d: xor rsi, rdx
    rsi = v5421;

    // 0x1427f7c24: mov rcx, rsi
    rcx = v5434;

    // 0x1427f7c2b: mov rax, rsi
    rax = v5434;

    // 0x1427f7c46: mov rsi, rdi
    rsi = v5425;

    // 0x1427f7c49: xor rdi, rdx
    rdi = v5474;

    // 0x1427f7c50: mov rcx, rdi
    rcx = v5485;

    // 0x1427f7c57: mov r8, rdi
    r8 = v5485;

    // 0x1427f7c82: mov rdi, rsi
    rdi = v5476;

    // 0x1427f7c85: mov r9, rsi
    r9 = v5476;

    // 0x1427f7c8c: xor rdi, rax
    rdi = v5541;

    // 0x1427f7c93: mov rcx, rdi
    rcx = v5565;

    // 0x1427f7c9a: mov rbx, rdi
    rbx = v5565;

    // 0x1427f7cc1: or rax, rdx
    rax = v5534;

    // 0x1427f7ce0: mov rdx, r9
    rdx = v5545;

    // 0x1427f7ce3: xor rdx, rax
    rdx = v5668;

    // 0x1427f7cea: mov rcx, rdx
    rcx = v5679;

    // 0x1427f7cf1: mov rdi, rdx
    rdi = v5679;

    // 0x1427f7d26: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3118;

    // 0x1427f7d2d: mov rax, rdi
    rax = v5764;

    // 0x1427f7d4b: or esi, dword ptr [rbp - 0x30]
    rsi = t71;

    // 0x1427f7d4e: imul r10, rsi
    r10 = t72;

    // 0x1427f7d52: add rcx, r10
    rcx = t73;

    // 0x1427f7d55: mov r11, qword ptr [rbp - 0x18]
    r11 = v2829;

    // 0x1427f7d5d: mov rax, qword ptr [rcx + r15]
    rax = v3020;

    // 0x1427f7d6f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3237;

    // 0x1427f7d76: mov rax, r15
    rax = v5015;

    // 0x1427f7d7c: mov r14, rdi
    r14 = v5764;

    // 0x1427f7d7f: mov rdi, rax
    rdi = v5860;

    // 0x1427f7d9f: mov r10, qword ptr [rbp - 0x98]
    r10 = v4718;

    // 0x1427f7db6: mov r13, qword ptr [rbp - 0x50]
    r13 = v3293;

    // 0x1427f7dc1: sub rdi, rcx
    rdi = v5925;

    // 0x1427f7dd1: imul r8, rsi
    r8 = t74;

    // 0x1427f7dd5: add r10, r8
    r10 = t75;

    // 0x1427f7ddb: add r9, rcx
    r9 = v5963;

    // 0x1427f7de2: add r9, r10
    r9 = v5971;

    // 0x1427f7e16: mov r9, qword ptr [rbp - 0x10]
    r9 = v3613;

    // 0x1427f7e1a: mov r8, r9
    r8 = v6038;

    // 0x1427f7e3a: mov rax, qword ptr [rbp - 0x70]
    rax = v3310;

    // 0x1427f7e41: mov r12, r8
    r12 = v6062;

    // 0x1427f7e57: mov r10, qword ptr [rbp - 0x68]
    r10 = v2794;

    // 0x1427f7e68: mov rbx, r11
    rbx = v6004;

    // 0x1427f7e6e: sub r10, rcx
    r10 = v6138;

    // 0x1427f7e7e: imul rdi, rsi
    rdi = t76;

    // 0x1427f7e82: add r11, rdi
    r11 = t77;

    // 0x1427f7e88: add rbx, rcx
    rbx = v6176;

    // 0x1427f7e8b: mov r10, qword ptr [rbp - 0x18]
    r10 = v2829;

    // 0x1427f7e93: add rbx, r11
    rbx = v6184;

    // 0x1427f7eb4: imul rdi, rsi
    rdi = t78;

    // 0x1427f7ebc: sub r8, rcx
    r8 = v6098;

    // 0x1427f7ecc: add rax, rdi
    rax = t79;

    // 0x1427f7ecf: add r12, rcx
    r12 = v6108;

    // 0x1427f7ed6: add r12, rax
    r12 = v6271;

    // 0x1427f7eea: mov r12, rdx
    r12 = v5849;

    // 0x1427f7f1d: mov r11, rcx
    r11 = v6350;

    // 0x1427f7f24: mov r9, r10
    r9 = v6192;

    // 0x1427f7f31: mov r15, qword ptr [rbp - 0x20]
    r15 = v2792;

    // 0x1427f7f35: mov r8, r15
    r8 = v6368;

    // 0x1427f7f3f: mov rcx, r8
    rcx = v6379;

    // 0x1427f7f46: mov r10, r8
    r10 = v6379;

    // 0x1427f7f50: add r11, rdi
    r11 = v6358;

    // 0x1427f7f61: mov r14, r10
    r14 = v6434;

    // 0x1427f7f6e: mov r8, r15
    r8 = v6368;

    // 0x1427f7f78: mov rcx, r8
    rcx = v6451;

    // 0x1427f7f7f: mov rdi, r8
    rdi = v6451;

    // 0x1427f7f96: mov r11, r15
    r11 = v6368;

    // 0x1427f7fa0: mov rcx, r11
    rcx = v6498;

    // 0x1427f7fa7: mov r8, r11
    r8 = v6498;

    // 0x1427f7fae: shr r8, cl
    r8 = v6513;

    // 0x1427f7fc9: mov r10, r15
    r10 = v6368;

    // 0x1427f7fd3: mov rcx, r10
    rcx = v6560;

    // 0x1427f7fda: mov r11, r10
    r11 = v6560;

    // 0x1427f8033: mov r14, r15
    r14 = v6368;

    // 0x1427f803d: mov rcx, r14
    rcx = v6680;

    // 0x1427f8044: mov r11, r14
    r11 = v6680;

    // 0x1427f806b: mov r15, rdi
    r15 = v6744;

    // 0x1427f8078: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3144;

    // 0x1427f807f: mov r11, r14
    r11 = v6750;

    // 0x1427f8082: xor r11, r10
    r11 = v6748;

    // 0x1427f8089: mov rcx, r11
    rcx = v6761;

    // 0x1427f8090: mov rdi, r11
    rdi = v6761;

    // 0x1427f8097: shr rdi, cl
    rdi = v6776;

    // 0x1427f80b2: mov r11, r14
    r11 = v6750;

    // 0x1427f80b5: xor r11, r10
    r11 = v6819;

    // 0x1427f80bc: mov rcx, r11
    rcx = v6830;

    // 0x1427f80c3: mov r8, r11
    r8 = v6830;

    // 0x1427f80e1: mov r11, r14
    r11 = v6750;

    // 0x1427f80e4: mov rdx, r14
    rdx = v6750;

    // 0x1427f80e7: xor r11, r10
    r11 = v6877;

    // 0x1427f80ee: mov rcx, r11
    rcx = v6890;

    // 0x1427f80f5: mov r14, r11
    r14 = v6890;

    // 0x1427f8127: mov rdi, r12
    rdi = v6304;

    // 0x1427f8137: mov rbx, r12
    rbx = v6304;

    // 0x1427f814b: sub rdi, rax
    rdi = v6996;

    // 0x1427f8163: mov r14, rdx
    r14 = v6881;

    // 0x1427f8166: xor r14, r11
    r14 = v7019;

    // 0x1427f816d: mov rcx, r14
    rcx = v7030;

    // 0x1427f8174: mov r15, r14
    r15 = v7030;

    // 0x1427f819f: mov r12, r11
    r12 = v7101;

    // 0x1427f81ac: mov r15, rdx
    r15 = v6881;

    // 0x1427f81af: xor r15, r11
    r15 = v7105;

    // 0x1427f81b6: mov rcx, r15
    rcx = v7116;

    // 0x1427f81bd: mov r14, r15
    r14 = v7116;

    // 0x1427f81dc: add rdi, rax
    rdi = v6955;

    // 0x1427f81df: sub r14, rdi
    r14 = v7176;

    // 0x1427f81e2: imul edx, dword ptr [rbp - 0xf8], 0xea0ddbbd
    rdx = t80;

    // 0x1427f81f6: mov r10, rdx
    r10 = v7200;

    // 0x1427f81f9: xor r10, r8
    r10 = t81;

    // 0x1427f81fc: imul r10, r8
    r10 = t82;

    // 0x1427f8200: mov rcx, r10
    rcx = v7215;

    // 0x1427f8203: shr rcx, 0x3c
    rcx = t83;

    // 0x1427f8207: mov rax, r10
    rax = v7215;

    // 0x1427f820a: shr rax, 0x20
    rax = t84;

    // 0x1427f820e: shr rax, cl
    rax = t85;

    // 0x1427f821e: xor rax, r10
    rax = t86;

    // 0x1427f8221: imul rax, r8
    rax = t87;

    // 0x1427f822f: mov r10, rdx
    r10 = v7200;

    // 0x1427f8232: xor r10, r8
    r10 = t88;

    // 0x1427f8235: imul r10, r8
    r10 = t89;

    // 0x1427f8239: mov rcx, r10
    rcx = v7276;

    // 0x1427f823c: shr rcx, 0x3c
    rcx = t90;

    // 0x1427f8240: mov r15, r10
    r15 = v7276;

    // 0x1427f8243: shr r15, 0x20
    r15 = t91;

    // 0x1427f8247: shr r15, cl
    r15 = t92;

    // 0x1427f824a: xor r15, r10
    r15 = t93;

    // 0x1427f824d: imul r15, r8
    r15 = t94;

    // 0x1427f8255: xor r15, rax
    r15 = t95;

    // 0x1427f8264: xor r14, r15
    r14 = t96;

    // 0x1427f8267: setne cl
    rcx = t97;

    // 0x1427f827b: mov r15, rdx
    r15 = v7200;

    // 0x1427f827e: xor r15, r10
    r15 = t98;

    // 0x1427f8281: imul r15, r10
    r15 = t99;

    // 0x1427f8285: mov rcx, r15
    rcx = v7367;

    // 0x1427f8288: shr rcx, 0x3c
    rcx = t100;

    // 0x1427f828c: mov r12, r15
    r12 = v7367;

    // 0x1427f828f: shr r12, 0x20
    r12 = t101;

    // 0x1427f8293: shr r12, cl
    r12 = t102;

    // 0x1427f8296: xor r12, r15
    r12 = t103;

    // 0x1427f8299: imul r12, r10
    r12 = t104;

    // 0x1427f829d: xor r12, rax
    r12 = t105;

    // 0x1427f82ac: xor rcx, r12
    rcx = t106;

    // 0x1427f82af: setne sil
    rsi = t107;

    // 0x1427f82ba: or rcx, r14
    rcx = t108;

    // 0x1427f82bd: sete r14b
    r14 = t109;

    // 0x1427f82c1: and r14b, r13b
    r14 = t110;

    // 0x1427f82ce: mov r12, rdx
    r12 = v7200;

    // 0x1427f82d8: xor r12, r15
    r12 = t111;

    // 0x1427f82db: imul r12, r15
    r12 = t112;

    // 0x1427f82df: mov rcx, r12
    rcx = v7481;

    // 0x1427f82e2: shr rcx, 0x3c
    rcx = t113;

    // 0x1427f82e6: mov r13, r12
    r13 = v7481;

    // 0x1427f82e9: shr r13, 0x20
    r13 = t114;

    // 0x1427f82ed: shr r13, cl
    r13 = t115;

    // 0x1427f82f0: xor r13, r12
    r13 = t116;

    // 0x1427f82f3: imul r13, r15
    r13 = t117;

    // 0x1427f82f7: xor r13, rax
    r13 = t118;

    // 0x1427f8309: setne sil
    rsi = t119;

    // 0x1427f831a: sete r15b
    r15 = t120;

    // 0x1427f8325: mov rsi, r15
    rsi = v7564;

    // 0x1427f8336: mov r15, rdx
    r15 = v7200;

    // 0x1427f8339: xor r15, r14
    r15 = t121;

    // 0x1427f833c: imul r15, r14
    r15 = t122;

    // 0x1427f8340: mov rcx, r15
    rcx = v7595;

    // 0x1427f8343: shr rcx, 0x3c
    rcx = t123;

    // 0x1427f8347: mov rdx, r15
    rdx = v7595;

    // 0x1427f834a: shr rdx, 0x20
    rdx = t124;

    // 0x1427f834e: shr rdx, cl
    rdx = t125;

    // 0x1427f8351: xor rdx, r15
    rdx = t126;

    // 0x1427f8354: imul rdx, r14
    rdx = t127;

    // 0x1427f8358: xor rdx, rax
    rdx = t128;

    // 0x1427f8362: add r11, rdi
    r11 = v7183;

    // 0x1427f8365: mov rcx, rdx
    rcx = v7635;

    // 0x1427f8368: sub rcx, r11
    rcx = v7661;

    // 0x1427f8375: add rax, rcx
    rax = t129;

    // 0x1427f837c: add rax, r11
    rax = v7653;

    // 0x1427f8389: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5476;

    // 0x1427f838d: xor rsi, rdi
    rsi = v7693;

    // 0x1427f8394: mov rcx, rsi
    rcx = v7704;

    // 0x1427f839b: mov rdx, rsi
    rdx = v7704;

    // 0x1427f83b0: mov rdi, rdx
    rdi = v7744;

    // 0x1427f83c9: sub rsi, rax
    rsi = v7773;

    // 0x1427f83db: sub rdi, r15
    rdi = v7751;

    // 0x1427f83e8: mov r13, qword ptr [rbp - 0x60]
    r13 = v3673;

    // 0x1427f83ec: mov r12, r13
    r12 = v7812;

    // 0x1427f83f6: mov rcx, r12
    rcx = v7823;

    // 0x1427f83fd: mov r11, r12
    r11 = v7823;

    // 0x1427f8425: mov r12, r13
    r12 = v7812;

    // 0x1427f842f: mov rcx, r12
    rcx = v7884;

    // 0x1427f8436: mov rdi, r12
    rdi = v7884;

    // 0x1427f8473: mov r14, r13
    r14 = v7812;

    // 0x1427f847d: mov rcx, r14
    rcx = v7976;

    // 0x1427f8484: mov r12, r14
    r12 = v7976;

    // 0x1427f8498: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5983;

    // 0x1427f84d2: mov r12, r13
    r12 = v7812;

    // 0x1427f84dc: mov rcx, r12
    rcx = v8073;

    // 0x1427f84e3: mov r14, r12
    r14 = v8073;

    // 0x1427f84f7: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6198;

    // 0x1427f8530: mov r13, qword ptr [rbp - 0x18]
    r13 = v2829;

    // 0x1427f853b: mov r14, rcx
    r14 = v8179;

    // 0x1427f8545: sub r15, r9
    r15 = v7924;

    // 0x1427f8552: add r11, r15
    r11 = v8211;

    // 0x1427f8555: add rax, qword ptr [rbp - 0x100]
    rax = v3027;

    // 0x1427f855c: add rax, rsi
    rax = v8221;

    // 0x1427f855f: add rax, r9
    rax = v8229;

    // 0x1427f856f: mov rsi, rcx
    rsi = v8247;

    // 0x1427f8572: mov rax, qword ptr [rbp - 0x30]
    rax = v4621;

    // 0x1427f857d: mov r15, rax
    r15 = v8259;

    // 0x1427f8580: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3237;

    // 0x1427f858c: mov rax, r8
    rax = v8009;

    // 0x1427f8592: add rsi, r11
    rsi = v8255;

    // 0x1427f85a3: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3040;

    // 0x1427f85a7: imul rsi, rdx
    rsi = t130;

    // 0x1427f85ab: sub rdx, rax
    rdx = v8321;

    // 0x1427f85ae: mov r12, qword ptr [rbp - 0x10]
    r12 = v7147;

    // 0x1427f85b2: or r12, qword ptr [rbp - 0x68]
    r12 = v6978;

    // 0x1427f85b6: mov r9, r12
    r9 = v8337;

    // 0x1427f85b9: or r9, qword ptr [rbp - 0x70]
    r9 = v6790;

    // 0x1427f85c1: add rax, r9
    rax = v8353;

    // 0x1427f85c4: sub rsi, rax
    rsi = v8323;

    // 0x1427f85cf: mov r11, qword ptr [rbp - 0x58]
    r11 = v5834;

    // 0x1427f85d6: mov r8, qword ptr [rbp - 0x20]
    r8 = v7564;

    // 0x1427f85de: sub r11, rax
    r11 = v8392;

    // 0x1427f85e1: add rax, rsi
    rax = v8401;

    // 0x1427f85e4: sub r11, rsi
    r11 = v8405;

    // 0x1427f85e7: add rsi, r9
    rsi = v8353;

    // 0x1427f85ea: sub rdx, rsi
    rdx = v8327;

    // 0x1427f85ed: mov r9, qword ptr [rbp - 0x40]
    r9 = v7783;

    // 0x1427f85f5: add rax, r11
    rax = v8447;

    // 0x1427f85f8: sub rdx, r11
    rdx = v8437;

    // 0x1427f85fb: mov rcx, r14
    rcx = v8190;

    // 0x1427f85fe: or rcx, r15
    rcx = v8270;

    // 0x1427f8601: mov r11, r15
    r11 = v8270;

    // 0x1427f860c: mov r14, rcx
    r14 = v8469;

    // 0x1427f860f: add rdx, rax
    rdx = v8451;

    // 0x1427f861e: or rax, qword ptr [rbp - 0xa0]
    rax = v3263;

    // 0x1427f8625: mov rcx, qword ptr [rbp - 0x128]
    rcx = v7430;

    // 0x1427f862c: or rcx, rax
    rcx = t131;

    // 0x1427f862f: mov rax, qword ptr [rbp - 0x130]
    rax = v7343;

    // 0x1427f8636: or rax, qword ptr [rbp - 0x118]
    rax = t132;

    // 0x1427f863d: or rax, rcx
    rax = t133;

    // 0x1427f8640: mov rdx, rax
    rdx = v8548;

    // 0x1427f864f: mov eax, dword ptr [rbp - 0xe4]
    rax = t134;

    // 0x1427f8655: and al, byte ptr [rbp - 0xe8]
    rax = t135;

    // 0x1427f865b: or al, cl
    rax = t135;

    // 0x1427f865d: movzx esi, al
    rsi = t136;

    // 0x1427f8663: or rsi, rdx
    rsi = v8555;

    // 0x1427f8680: or rax, rsi
    rax = v8594;

    // 0x1427f8691: imul rcx, rax
    rcx = t137;

    // 0x1427f869f: mul rdx
    rax = t138;
    rdx = t139;

    // 0x1427f86a2: add rdx, rcx
    rdx = t140;

    // 0x1427f86af: add rax, rcx
    rax = t141;

    // 0x1427f86bc: adc rcx, rdx
    rcx = t142;

    // 0x1427f86bf: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3066;

    // 0x1427f86ca: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3053;

    // 0x1427f86df: add rdx, rsi
    rdx = v8707;

    // 0x1427f86e2: add rdx, rcx
    rdx = v8701;

    // 0x1427f86ec: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3170;

    // 0x1427f86f3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3079;

    // 0x1427f86fa: sub rsi, rdx
    rsi = t143;

    // 0x1427f86fd: or r8, r12
    r8 = v8337;

    // 0x1427f8708: mov rcx, qword ptr [rbp - 0x50]
    rcx = v8106;

    // 0x1427f870c: sub rcx, rdx
    rcx = t144;

    // 0x1427f870f: sub rcx, r8
    rcx = v8790;

    // 0x1427f8712: sub rsi, r8
    rsi = v8758;

    // 0x1427f8715: lea rax, [r8 + rdx]
    rax = v8754;

    // 0x1427f871d: add rax, rcx
    rax = v8814;

    // 0x1427f8720: sub rsi, rcx
    rsi = v8806;

    // 0x1427f872b: add rsi, rax
    rsi = v8820;

    // 0x1427f8742: mov r15, qword ptr [rbp - 0x188]
    r15 = v3092;

    // 0x1427f8749: mov rcx, r15
    rcx = v8879;

    // 0x1427f874c: sub rcx, rax
    rcx = t145;

    // 0x1427f8759: add rdx, rcx
    rdx = t146;

    // 0x1427f877c: or rcx, r14
    rcx = v8926;

    // 0x1427f8783: imul rdx, rcx
    rdx = v8893;

    // 0x1427f8787: add rsi, rdx
    rsi = t147;

    // 0x1427f8798: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3105;

    // 0x1427f879f: mov r8, qword ptr [rbp - 0x170]
    r8 = v5017;

    // 0x1427f87a6: sub rsi, r8
    rsi = t148;

    // 0x1427f87b3: mov rdx, qword ptr [rbp - 0x160]
    rdx = v5735;

    // 0x1427f87ba: or rdx, qword ptr [rbp - 0x168]
    rdx = v5639;

    // 0x1427f87d0: imul rax, rsi
    rax = v8985;

    // 0x1427f87d4: add rax, r8
    rax = t149;

    // 0x1427f87de: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8009;

    // 0x1427f87e4: or eax, r15d
    rax = t150;

    // 0x1427f87e7: lea edi, [rcx + r15]
    rdi = t151;

    // 0x1427f87eb: mov rdx, rcx
    rdx = v9066;

    // 0x1427f87ee: mov r10d, edi
    r10 = t151;

    // 0x1427f87f8: mov eax, r15d
    rax = t152;

    // 0x1427f87fb: and eax, ecx
    rax = t153;

    // 0x1427f87fd: and r10d, ecx
    r10 = t154;

    // 0x1427f8802: mov rsi, rdx
    rsi = v9081;

    // 0x1427f8805: mov r13, rdx
    r13 = v9081;

    // 0x1427f880c: mov r8, r15
    r8 = v8879;

    // 0x1427f880f: shr r8, 0x1d
    r8 = t155;

    // 0x1427f8813: mov r9d, r8d
    r9 = t156;

    // 0x1427f8816: and r9d, ecx
    r9 = t157;

    // 0x1427f8819: lea r14d, [rsi + r8]
    r14 = t158;

    // 0x1427f881d: or r8d, esi
    r8 = t159;

    // 0x1427f882d: seta bl
    rbx = t160;

    // 0x1427f8830: add r14d, edx
    r14 = t158;

    // 0x1427f8833: mov r11d, r14d
    r11 = t158;

    // 0x1427f8836: and r11d, ecx
    r11 = t161;

    // 0x1427f883c: sub r14d, ebx
    r14 = t162;

    // 0x1427f883f: and ecx, r14d
    rcx = t163;

    // 0x1427f8842: shl r14, 0x1d
    r14 = t164;

    // 0x1427f8846: or rdi, r14
    rdi = v9240;

    // 0x1427f8849: mov rax, r13
    rax = v9123;

    // 0x1427f8850: shr r15, 0x3a
    r15 = t165;

    // 0x1427f8857: or r10b, r15b
    r10 = t166;

    // 0x1427f885d: seta r9b
    r9 = t167;

    // 0x1427f8876: seta cl
    rcx = t168;

    // 0x1427f8879: add r8d, ebx
    r8 = t169;

    // 0x1427f887c: neg r8d
    r8 = t170;

    // 0x1427f8886: sete sil
    rsi = t171;

    // 0x1427f888a: add al, r15b
    rax = t166;

    // 0x1427f888d: add al, dl
    rax = t166;

    // 0x1427f888f: and bl, sil
    rbx = t172;

    // 0x1427f8892: or bl, cl
    rbx = t173;

    // 0x1427f8894: add bl, r10b
    rbx = t174;

    // 0x1427f8897: sub al, bl
    rax = t175;

    // 0x1427f88a3: and r14, rdi
    r14 = t176;

    // 0x1427f88a6: movzx eax, al
    rax = t177;

    // 0x1427f88a9: shl rax, 0x3a
    rax = t178;

    // 0x1427f88ad: or r14, rax
    r14 = t179;

    // 0x1427f88ba: mov r8, qword ptr [rbp - 0x198]
    r8 = v3131;

    // 0x1427f88c1: imul r11, r8
    r11 = t180;

    // 0x1427f88c5: sub r8, r14
    r8 = t181;

    // 0x1427f88c8: mov r13, r8
    r13 = v9438;

    // 0x1427f88cf: add r14, r13
    r14 = v9423;

    // 0x1427f88d2: sub r11, r14
    r11 = t182;

    // 0x1427f88da: mov r15, qword ptr [rbp - 0x58]
    r15 = v5834;

    // 0x1427f88e8: mov rsi, r15
    rsi = v9472;

    // 0x1427f8911: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6283;

    // 0x1427f8918: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6408;

    // 0x1427f8979: mov rbx, qword ptr [rbp - 0x190]
    rbx = v2673;

    // 0x1427f8980: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8300;

    // 0x1427f8987: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8495;

    // 0x1427f8992: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8735;

    // 0x1427f899d: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8711;

    // 0x1427f89a8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8851;

    // 0x1427f89b3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8955;

    // 0x1427f89be: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9047;

    // 0x1427f89cc: seta cl
    rcx = t183;

    // 0x1427f89f2: sub rax, r14
    rax = t184;

    // 0x1427f89f5: add rax, rsi
    rax = t185;

    // 0x1427f89f8: lea rcx, [r14 + r11]
    rcx = v9452;

    // 0x1427f89fc: sub rax, r11
    rax = v9849;

    // 0x1427f89ff: add r11, r13
    r11 = v9448;

    // 0x1427f8a02: sub r8, r11
    r8 = v9438;

    // 0x1427f8a05: mov r15, qword ptr [rbp - 0x40]
    r15 = v7783;

    // 0x1427f8a0d: add rcx, rax
    rcx = v9857;

    // 0x1427f8a10: sub r8, rax
    r8 = v9875;

    // 0x1427f8a13: mov r14, qword ptr [rbp - 0x38]
    r14 = v8493;

    // 0x1427f8a1b: add r8, rcx
    r8 = v9889;

    // 0x1427f8a25: mov r12, qword ptr [rbp - 0x20]
    r12 = v7564;

    // 0x1427f8a29: mov rdx, r12
    rdx = v9930;

    // 0x1427f8a2c: mov r9, qword ptr [rbp - 0xc0]
    r9 = v3144;

    // 0x1427f8a53: mov rdi, rcx
    rdi = v9948;

    // 0x1427f8a56: sub rdi, r9
    rdi = v9952;

    // 0x1427f8a6b: add rax, r9
    rax = v9934;

    // 0x1427f8a78: mov r10, qword ptr [rbp - 0x178]
    r10 = v5326;

    // 0x1427f8a7f: or r10, r9
    r10 = v9980;

    // 0x1427f8a8a: add rdx, rdi
    rdx = v9954;

    // 0x1427f8a91: sub rcx, r9
    rcx = v9948;

    // 0x1427f8a94: add rcx, r8
    rcx = v9966;

    // 0x1427f8a97: sub rdx, r9
    rdx = v10002;

    // 0x1427f8a9a: add rax, r9
    rax = v10010;

    // 0x1427f8a9d: mov r11, qword ptr [rbp - 0x90]
    r11 = v8179;

    // 0x1427f8aa8: sub rcx, rdx
    rcx = v10022;

    // 0x1427f8aab: add rax, rdx
    rax = v10048;

    // 0x1427f8ab3: add rax, rcx
    rax = v10068;

    // 0x1427f8abd: mov r10, qword ptr [rbp - 0x68]
    r10 = v6978;

    // 0x1427f8ac1: mov rax, r10
    rax = v10091;

    // 0x1427f8ac4: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3157;

    // 0x1427f8add: add rcx, rdi
    rcx = v10095;

    // 0x1427f8aea: imul rdx, rdi
    rdx = t186;

    // 0x1427f8afc: add rdx, rdi
    rdx = v10117;

    // 0x1427f8aff: mov rax, r12
    rax = v9930;

    // 0x1427f8b02: or rax, qword ptr [rbp - 0x10]
    rax = v7147;

    // 0x1427f8b0a: add rcx, rax
    rcx = v10107;

    // 0x1427f8b0d: sub rdi, rax
    rdi = v10123;

    // 0x1427f8b10: mov rax, r14
    rax = v9905;

    // 0x1427f8b13: or rax, r15
    rax = v9883;

    // 0x1427f8b1a: add rax, rcx
    rax = v10148;

    // 0x1427f8b24: mov rax, qword ptr [rbp - 0xf0]
    rax = v3170;

    // 0x1427f8b2b: mov r13, qword ptr [rbp - 0x50]
    r13 = v8106;

    // 0x1427f8b2f: sub rax, r13
    rax = v10196;

    // 0x1427f8b32: imul rax, qword ptr [rbp - 0x28]
    rax = v10200;

    // 0x1427f8b37: add rax, r13
    rax = v10208;

    // 0x1427f8b4b: mov rax, qword ptr [rbp - 0x18]
    rax = v8640;

    // 0x1427f8b4f: imul rcx, rax
    rcx = t187;

    // 0x1427f8b5d: mul rdx
    rax = t188;
    rdx = t189;

    // 0x1427f8b60: add rdx, rcx
    rdx = t190;

    // 0x1427f8b6d: add rax, rcx
    rax = t191;

    // 0x1427f8b7a: adc rcx, rdx
    rcx = t192;

    // 0x1427f8b7d: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v3196;

    // 0x1427f8b88: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3183;

    // 0x1427f8b96: add rdx, rdi
    rdx = v10282;

    // 0x1427f8b99: add rdx, rcx
    rdx = v10276;

    // 0x1427f8bad: mov r14, qword ptr [rbp - 0x138]
    r14 = v7200;

    // 0x1427f8bb4: mov rdi, r14
    rdi = v10320;

    // 0x1427f8bb7: xor rdi, rdx
    rdi = t193;

    // 0x1427f8bba: imul rdi, rdx
    rdi = t194;

    // 0x1427f8bbe: mov rcx, rdi
    rcx = v10331;

    // 0x1427f8bc1: shr rcx, 0x3c
    rcx = t195;

    // 0x1427f8bc5: mov r9, rdi
    r9 = v10331;

    // 0x1427f8bc8: shr r9, 0x20
    r9 = t196;

    // 0x1427f8bcc: shr r9, cl
    r9 = t197;

    // 0x1427f8be0: xor r14, r8
    r14 = t198;

    // 0x1427f8be3: imul r14, r8
    r14 = t199;

    // 0x1427f8be7: mov rcx, r14
    rcx = v10380;

    // 0x1427f8bea: shr rcx, 0x3c
    rcx = t200;

    // 0x1427f8bee: mov rax, r14
    rax = v10380;

    // 0x1427f8bf1: shr rax, 0x20
    rax = t201;

    // 0x1427f8bf5: shr rax, cl
    rax = t202;

    // 0x1427f8bf8: xor edi, r9d
    rdi = t203;

    // 0x1427f8bfb: imul edx, edi
    rdx = t204;

    // 0x1427f8bfe: xor r14d, eax
    r14 = t205;

    // 0x1427f8c01: imul r8d, r14d
    r8 = t206;

    // 0x1427f8c05: xor r8d, edx
    r8 = t207;

    // 0x1427f8c08: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3209;

    // 0x1427f8c0f: mov rax, rcx
    rax = v10443;

    // 0x1427f8c12: and rcx, rsi
    rcx = t208;

    // 0x1427f8c15: mov rdx, rcx
    rdx = v10447;

    // 0x1427f8c18: xor r8b, 0xe4
    r8 = t209;

    // 0x1427f8c1c: add r8b, 0x31
    r8 = t210;

    // 0x1427f8c20: movzx ecx, r8b
    rcx = t211;

    // 0x1427f8c24: or rcx, rdx
    rcx = t212;

    // 0x1427f8c31: imul rdx, rcx
    rdx = t213;

    // 0x1427f8c35: mov rsi, r13
    rsi = v10198;

    // 0x1427f8c38: sub rax, r13
    rax = v10445;

    // 0x1427f8c3b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8337;

    // 0x1427f8c43: add rsi, rcx
    rsi = v10500;

    // 0x1427f8c46: mov rdi, rcx
    rdi = v10500;

    // 0x1427f8c49: sub rdx, rsi
    rdx = v10484;

    // 0x1427f8c50: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8009;

    // 0x1427f8c54: sub rcx, rsi
    rcx = v10526;

    // 0x1427f8c57: add rsi, rdx
    rsi = v10522;

    // 0x1427f8c5a: sub rcx, rdx
    rcx = v10528;

    // 0x1427f8c5d: add rdx, rdi
    rdx = v10512;

    // 0x1427f8c60: sub rax, rdx
    rax = v10490;

    // 0x1427f8c67: add rsi, rcx
    rsi = v10568;

    // 0x1427f8c6a: sub rax, rcx
    rax = v10560;

    // 0x1427f8c6d: mov r14, qword ptr [rbp - 0x38]
    r14 = v8493;

    // 0x1427f8c75: add rax, rsi
    rax = v10572;

    // 0x1427f8c89: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6625;

    // 0x1427f8c97: add rax, rcx
    rax = v10615;

    // 0x1427f8c9a: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7635;

    // 0x1427f8ca1: sub rdx, rax
    rdx = t214;

    // 0x1427f8cae: add rcx, rdx
    rcx = t215;

    // 0x1427f8cb5: add rcx, rax
    rcx = v10629;

    // 0x1427f8cb8: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7744;

    // 0x1427f8cd3: add rax, rcx
    rax = v10661;

    // 0x1427f8cfc: add rdx, rcx
    rdx = v10725;

    // 0x1427f8d10: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6790;

    // 0x1427f8d30: add rcx, rdx
    rcx = v10766;

    // 0x1427f8d37: sub rdx, rcx
    rdx = v10762;

    // 0x1427f8d44: add rsi, rdx
    rsi = v10788;

    // 0x1427f8d4c: sub rdx, rsi
    rdx = v10780;

    // 0x1427f8d59: add rdi, rdx
    rdi = v10810;

    // 0x1427f8d60: sub rdx, rdi
    rdx = v10802;

    // 0x1427f8d6d: add r8, rdx
    r8 = v10832;

    // 0x1427f8d74: sub rdx, r8
    rdx = v10824;

    // 0x1427f8d81: add r9, rdx
    r9 = v10854;

    // 0x1427f8d88: add rax, qword ptr [rbp - 0xc8]
    rax = v3118;

    // 0x1427f8d8f: add rax, rcx
    rax = v10868;

    // 0x1427f8d92: add rax, rsi
    rax = v10876;

    // 0x1427f8d95: add rax, rdi
    rax = v10884;

    // 0x1427f8d98: add rax, r8
    rax = v10892;

    // 0x1427f8d9b: add rax, r9
    rax = v10900;

    // 0x1427f8daf: mov r12, rbx
    r12 = v9689;

    // 0x1427f8db9: pop rbp
    rbp = v2057;

    // 0x140432213: mov rsp, r12
    rsp = v10934;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9704;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9743;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9756;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9769;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9911;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10072;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10177;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10212;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10594;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10968;

    // 0x14014ff7b: mov rax, rcx
    rax = v10962;

    // 0x14014ff88: mov r10, rsi
    r10 = v11096;

    // 0x14014ff8b: imul r10, r8
    r10 = t216;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11104;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t217;

    // 0x14014ff96: mov rcx, r10
    rcx = v11104;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t218;

    // 0x14014ff9d: shr rbx, cl
    rbx = t219;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11018;

    // 0x14014ffa3: xor rbx, r10
    rbx = t220;

    // 0x14014ffa6: imul rbx, r8
    rbx = t221;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t222;

    // 0x14014ffb1: or rax, r9
    rax = v10992;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t223;

    // 0x14014ffc9: neg rcx
    rcx = t224;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t225;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t226;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t227;

    // 0x14014fff8: imul rdx, rbx
    rdx = t228;

    // 0x140150003: sub r9, rdx
    r9 = t229;

    // 0x140150006: mov rdx, rax
    rdx = v11160;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x14043832e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426c9be6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426c9bf7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1427f738d: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1427f73b7: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc61e19c78a162807;

    // 0x1427f73cd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc61e19c78a162808;

    // 0x1427f73d6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2829;

    // 0x1427f73e4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2848;

    // 0x1427f741e: cmp esi, 0x78
    *(bytes<0>*)<sym> = 0x400;

    // 0x1427f7436: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x1427f7440: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f7467: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x6b;
    *(uint8_t*)0x7fff001fed35 = 0xa0;
    *(uint8_t*)0x7fff001fed34 = 0x9b;
    *(uint8_t*)0x7fff001fed33 = 0x60;
    *(uint8_t*)0x7fff001fed32 = 0xa7;
    *(uint8_t*)0x7fff001fed31 = 0x90;
    *(uint64_t*)0x7fff001fed30 = v3027;

    // 0x1427f7473: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t314;
    *(uint8_t*)0x7fff001fedfe = t315;
    *(uint8_t*)0x7fff001fedfd = t316;
    *(uint8_t*)0x7fff001fedfc = t317;
    *(uint8_t*)0x7fff001fedfb = t318;
    *(uint8_t*)0x7fff001fedfa = t319;
    *(uint8_t*)0x7fff001fedf9 = t320;
    *(uint64_t*)0x7fff001fedf8 = v3040;

    // 0x1427f747c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3053;

    // 0x1427f7488: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3066;

    // 0x1427f7494: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t321;
    *(uint8_t*)0x7fff001fed66 = t322;
    *(uint8_t*)0x7fff001fed65 = t323;
    *(uint8_t*)0x7fff001fed64 = t324;
    *(uint8_t*)0x7fff001fed63 = t325;
    *(uint8_t*)0x7fff001fed62 = t326;
    *(uint8_t*)0x7fff001fed61 = t327;
    *(uint64_t*)0x7fff001fed60 = v3079;

    // 0x1427f74a0: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t328;
    *(uint8_t*)0x7fff001fecae = t329;
    *(uint8_t*)0x7fff001fecad = t330;
    *(uint8_t*)0x7fff001fecac = t331;
    *(uint8_t*)0x7fff001fecab = t332;
    *(uint8_t*)0x7fff001fecaa = t333;
    *(uint8_t*)0x7fff001feca9 = t334;
    *(uint64_t*)0x7fff001feca8 = v3092;

    // 0x1427f74af: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t335;
    *(uint8_t*)0x7fff001fecb6 = t336;
    *(uint8_t*)0x7fff001fecb5 = t337;
    *(uint8_t*)0x7fff001fecb4 = t338;
    *(uint8_t*)0x7fff001fecb3 = t339;
    *(uint8_t*)0x7fff001fecb2 = t340;
    *(uint8_t*)0x7fff001fecb1 = t341;
    *(uint64_t*)0x7fff001fecb0 = v3105;

    // 0x1427f74be: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3118;

    // 0x1427f74cd: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t342;
    *(uint8_t*)0x7fff001fec9e = t343;
    *(uint8_t*)0x7fff001fec9d = t344;
    *(uint8_t*)0x7fff001fec9c = t345;
    *(uint8_t*)0x7fff001fec9b = t346;
    *(uint8_t*)0x7fff001fec9a = t347;
    *(uint8_t*)0x7fff001fec99 = t348;
    *(uint64_t*)0x7fff001fec98 = v3131;

    // 0x1427f74dc: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3144;

    // 0x1427f74eb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t349;
    *(uint8_t*)0x7fff001fed3e = t350;
    *(uint8_t*)0x7fff001fed3d = t351;
    *(uint8_t*)0x7fff001fed3c = t352;
    *(uint8_t*)0x7fff001fed3b = t353;
    *(uint8_t*)0x7fff001fed3a = t354;
    *(uint8_t*)0x7fff001fed39 = t355;
    *(uint64_t*)0x7fff001fed38 = v3157;

    // 0x1427f74fa: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t356;
    *(uint8_t*)0x7fff001fed46 = t357;
    *(uint8_t*)0x7fff001fed45 = t358;
    *(uint8_t*)0x7fff001fed44 = t359;
    *(uint8_t*)0x7fff001fed43 = t360;
    *(uint8_t*)0x7fff001fed42 = t361;
    *(uint8_t*)0x7fff001fed41 = t362;
    *(uint64_t*)0x7fff001fed40 = v3170;

    // 0x1427f7509: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3183;

    // 0x1427f7518: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3196;

    // 0x1427f7527: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = t363;
    *(uint8_t*)0x7fff001fec86 = t364;
    *(uint8_t*)0x7fff001fec85 = t365;
    *(uint8_t*)0x7fff001fec84 = t366;
    *(uint8_t*)0x7fff001fec83 = t367;
    *(uint8_t*)0x7fff001fec82 = t368;
    *(uint8_t*)0x7fff001fec81 = t369;
    *(uint64_t*)0x7fff001fec80 = v3209;

    // 0x1427f7531: mov qword ptr [r8 + r11], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3020;

    // 0x1427f7551: cmp r15, r9
    *(bytes<0>*)<sym> = 0xff7dfc5588328103;

    // 0x1427f7557: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3263;

    // 0x1427f756a: cmp r15, r9
    *(bytes<0>*)<sym> = 0xff7dfc5588328104;

    // 0x1427f7573: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3293;

    // 0x1427f757d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3310;

    // 0x1427f75a5: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1427f75f2: mov qword ptr [rsi + r8], r9
    *(uint8_t*)0x7fff001ff157 = 0xff;
    *(uint8_t*)0x7fff001ff156 = 0xff;
    *(uint8_t*)0x7fff001ff155 = 0xff;
    *(uint8_t*)0x7fff001ff154 = 0xff;
    *(uint8_t*)0x7fff001ff153 = 0xfe;
    *(uint8_t*)0x7fff001ff152 = 0x36;
    *(uint8_t*)0x7fff001ff151 = 0x3c;
    *(uint64_t*)0x7fff001ff150 = v3453;

    // 0x1427f7604: cmp r8d, 0x10
    *(bytes<0>*)<sym> = 0x400;

    // 0x1427f761b: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f7650: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v3237;

    // 0x1427f7661: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3613;

    // 0x1427f769b: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x1427f76a2: mov r12d, ecx
    *(bytes<0>*)<sym> = t370;

    // 0x1427f76aa: and r12d, eax
    *(bytes<0>*)<sym> = t371;

    // 0x1427f76ad: lea r9d, [r10 + rcx]
    *(bytes<0>*)<sym> = t372;

    // 0x1427f76b1: and r9d, eax
    *(bytes<0>*)<sym> = t373;

    // 0x1427f76bf: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3673;

    // 0x1427f76ce: mov r10d, r13d
    *(bytes<0>*)<sym> = t374;

    // 0x1427f76d1: and r10d, edi
    *(bytes<0>*)<sym> = t375;

    // 0x1427f76d6: cmp r12d, r9d
    *(bytes<0>*)<sym> = t376;

    // 0x1427f76dc: add r8d, ebx
    *(bytes<0>*)<sym> = t377;

    // 0x1427f76df: add r13d, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x1427f76f4: add ecx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x1427f76f6: and r12d, edi
    *(bytes<0>*)<sym> = t380;

    // 0x1427f76fc: cmp r10d, r12d
    *(bytes<0>*)<sym> = t381;

    // 0x1427f7706: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t382;

    // 0x1427f7711: and r10d, ebx
    *(bytes<0>*)<sym> = t383;

    // 0x1427f7714: or r10d, r13d
    *(bytes<0>*)<sym> = t384;

    // 0x1427f7717: add r10d, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x1427f77d0: mov dword ptr [rbp - 0xe8], eax
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = t386;
    *(uint32_t*)0x7fff001fed48 = t387;

    // 0x1427f780e: cmp r10, rcx
    *(bytes<0>*)<sym> = t388;

    // 0x1427f7814: mov dword ptr [rbp - 0xe4], ebx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = t389;
    *(uint32_t*)0x7fff001fed4c = t390;

    // 0x1427f782e: mov edx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x1427f7830: and edx, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x1427f7933: mov dword ptr [rbp - 0xe0], edi
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1427f796f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x79f5964f60481982;

    // 0x1427f797a: mov dword ptr [rbp - 0xdc], eax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1427f7986: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t392;
    *(uint8_t*)0x7fff001fee06 = t393;
    *(uint8_t*)0x7fff001fee05 = t394;
    *(uint8_t*)0x7fff001fee04 = t395;
    *(uint8_t*)0x7fff001fee03 = t396;
    *(uint8_t*)0x7fff001fee02 = t397;
    *(uint8_t*)0x7fff001fee01 = t398;
    *(uint64_t*)0x7fff001fee00 = v4621;

    // 0x1427f79d8: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4718;

    // 0x1427f7b4a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x27019c971efcf578;

    // 0x1427f7b5a: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x60;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x4;
    *(uint64_t*)0x7fff001fecc0 = v5017;

    // 0x1427f7b90: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2873d15f28e864b7;

    // 0x1427f7bd0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2b5989052c329cee;

    // 0x1427f7be4: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5326;

    // 0x1427f7bf9: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f7bfe: cmp cl, bl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1427f7c88: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5476;

    // 0x1427f7cae: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5521;

    // 0x1427f7cc4: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5639;

    // 0x1427f7cd0: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x1;
    *(uint32_t*)0x7fff001fed58 = 0x1;

    // 0x1427f7d14: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5735;

    // 0x1427f7d20: mov dword ptr [rbp - 0xd4], ecx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint32_t*)0x7fff001fed5c = 0x1;

    // 0x1427f7d45: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x1427f7d4b: or esi, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t399;

    // 0x1427f7d61: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v5834;

    // 0x1427f7de5: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v5983;

    // 0x1427f7e96: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v6198;

    // 0x1427f7ed9: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x69;
    *(uint8_t*)0x7fff001fecde = 0x66;
    *(uint8_t*)0x7fff001fecdd = 0xcc;
    *(uint8_t*)0x7fff001fecdc = 0x6c;
    *(uint8_t*)0x7fff001fecdb = 0xba;
    *(uint8_t*)0x7fff001fecda = 0xfb;
    *(uint8_t*)0x7fff001fecd9 = 0xf4;
    *(uint64_t*)0x7fff001fecd8 = v6283;

    // 0x1427f7f53: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x14;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v6408;

    // 0x1427f800b: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x30;
    *(uint8_t*)0x7fff001fed9e = 0x39;
    *(uint8_t*)0x7fff001fed9d = 0x8f;
    *(uint8_t*)0x7fff001fed9c = 0x67;
    *(uint8_t*)0x7fff001fed9b = 0x39;
    *(uint8_t*)0x7fff001fed9a = 0xca;
    *(uint8_t*)0x7fff001fed99 = 0xf9;
    *(uint64_t*)0x7fff001fed98 = v6625;

    // 0x1427f8064: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf200cdc2b02ea34b;

    // 0x1427f809d: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6790;

    // 0x1427f8130: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fee2d = 0xb0;

    // 0x1427f813d: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6978;

    // 0x1427f8198: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8a50a7e5e738c85c;

    // 0x1427f81ce: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7147;

    // 0x1427f81e2: imul edx, dword ptr [rbp - 0xf8], 0xea0ddbbd
    *(bytes<0>*)<sym> = t400;

    // 0x1427f826a: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7343;

    // 0x1427f82b3: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7430;

    // 0x1427f82d1: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t401;
    *(uint8_t*)0x7fff001fecfe = t402;
    *(uint8_t*)0x7fff001fecfd = t403;
    *(uint8_t*)0x7fff001fecfc = t404;
    *(uint8_t*)0x7fff001fecfb = t405;
    *(uint8_t*)0x7fff001fecfa = t406;
    *(uint8_t*)0x7fff001fecf9 = t407;
    *(uint64_t*)0x7fff001fecf8 = v7200;

    // 0x1427f8306: cmp r13, rcx
    *(bytes<0>*)<sym> = t408;

    // 0x1427f830d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7545;

    // 0x1427f8328: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7564;

    // 0x1427f835b: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t409;
    *(uint8_t*)0x7fff001fecee = t410;
    *(uint8_t*)0x7fff001feced = t411;
    *(uint8_t*)0x7fff001fecec = t412;
    *(uint8_t*)0x7fff001feceb = t413;
    *(uint8_t*)0x7fff001fecea = t414;
    *(uint8_t*)0x7fff001fece9 = t415;
    *(uint64_t*)0x7fff001fece8 = v7635;

    // 0x1427f83b3: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x3a;
    *(uint8_t*)0x7fff001fecf6 = 0x2d;
    *(uint8_t*)0x7fff001fecf5 = 0x68;
    *(uint8_t*)0x7fff001fecf4 = 0xe4;
    *(uint8_t*)0x7fff001fecf3 = 0x62;
    *(uint8_t*)0x7fff001fecf2 = 0x9c;
    *(uint8_t*)0x7fff001fecf1 = 0xbe;
    *(uint64_t*)0x7fff001fecf0 = v7744;

    // 0x1427f83cf: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7783;

    // 0x1427f845a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xab;
    *(uint8_t*)0x7fff001fed16 = 0xca;
    *(uint8_t*)0x7fff001fed15 = 0x61;
    *(uint8_t*)0x7fff001fed14 = 0x9f;
    *(uint8_t*)0x7fff001fed13 = 0xb3;
    *(uint8_t*)0x7fff001fed12 = 0x91;
    *(uint8_t*)0x7fff001fed11 = 0x82;
    *(uint64_t*)0x7fff001fed10 = v7941;

    // 0x1427f8465: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1427f84a3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8009;

    // 0x1427f84be: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x16;
    *(uint8_t*)0x7fff001fed26 = 0xe1;
    *(uint8_t*)0x7fff001fed25 = 0x2e;
    *(uint8_t*)0x7fff001fed24 = 0xbb;
    *(uint8_t*)0x7fff001fed23 = 0x5d;
    *(uint8_t*)0x7fff001fed22 = 0x8a;
    *(uint8_t*)0x7fff001fed21 = 0x44;
    *(uint64_t*)0x7fff001fed20 = v8042;

    // 0x1427f84ff: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8106;

    // 0x1427f8522: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1427f853e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8179;

    // 0x1427f8595: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xf7;
    *(uint8_t*)0x7fff001fedd6 = 0xe;
    *(uint8_t*)0x7fff001fedd5 = 0xa7;
    *(uint8_t*)0x7fff001fedd4 = 0x6e;
    *(uint8_t*)0x7fff001fedd3 = 0xc9;
    *(uint8_t*)0x7fff001fedd2 = 0x50;
    *(uint8_t*)0x7fff001fedd1 = 0xfe;
    *(uint64_t*)0x7fff001fedd0 = v8300;

    // 0x1427f8604: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8270;

    // 0x1427f8612: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8495;

    // 0x1427f864f: mov eax, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t390;

    // 0x1427f865d: movzx esi, al
    *(bytes<0>*)<sym> = t416;
    *(bytes<0>*)<sym> = t417;

    // 0x1427f8683: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t418;
    *(uint8_t*)0x7fff001fee1e = t419;
    *(uint8_t*)0x7fff001fee1d = t420;
    *(uint8_t*)0x7fff001fee1c = t421;
    *(uint8_t*)0x7fff001fee1b = t422;
    *(uint8_t*)0x7fff001fee1a = t423;
    *(uint8_t*)0x7fff001fee19 = t424;
    *(uint64_t*)0x7fff001fee18 = v8640;

    // 0x1427f86d8: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8711;

    // 0x1427f86e5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8735;

    // 0x1427f8700: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8337;

    // 0x1427f8723: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8493;

    // 0x1427f872e: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t425;
    *(uint8_t*)0x7fff001fed66 = t426;
    *(uint8_t*)0x7fff001fed65 = t427;
    *(uint8_t*)0x7fff001fed64 = t428;
    *(uint8_t*)0x7fff001fed63 = t429;
    *(uint8_t*)0x7fff001fed62 = t430;
    *(uint8_t*)0x7fff001fed61 = t431;
    *(uint64_t*)0x7fff001fed60 = v8851;

    // 0x1427f877f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8933;

    // 0x1427f878a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t432;
    *(uint8_t*)0x7fff001fed96 = t433;
    *(uint8_t*)0x7fff001fed95 = t434;
    *(uint8_t*)0x7fff001fed94 = t435;
    *(uint8_t*)0x7fff001fed93 = t436;
    *(uint8_t*)0x7fff001fed92 = t437;
    *(uint8_t*)0x7fff001fed91 = t438;
    *(uint64_t*)0x7fff001fed90 = v8955;

    // 0x1427f87d7: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t439;
    *(uint8_t*)0x7fff001fed7e = t440;
    *(uint8_t*)0x7fff001fed7d = t441;
    *(uint8_t*)0x7fff001fed7c = t442;
    *(uint8_t*)0x7fff001fed7b = t443;
    *(uint8_t*)0x7fff001fed7a = t444;
    *(uint8_t*)0x7fff001fed79 = t445;
    *(uint64_t*)0x7fff001fed78 = v9047;

    // 0x1427f87e4: or eax, r15d
    *(bytes<0>*)<sym> = t446;

    // 0x1427f87e7: lea edi, [rcx + r15]
    *(bytes<0>*)<sym> = t446;

    // 0x1427f87f8: mov eax, r15d
    *(bytes<0>*)<sym> = t446;

    // 0x1427f87fb: and eax, ecx
    *(bytes<0>*)<sym> = t447;

    // 0x1427f87fd: and r10d, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x1427f8813: mov r9d, r8d
    *(bytes<0>*)<sym> = t449;

    // 0x1427f8816: and r9d, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x1427f8819: lea r14d, [rsi + r8]
    *(bytes<0>*)<sym> = t449;

    // 0x1427f881d: or r8d, esi
    *(bytes<0>*)<sym> = t449;

    // 0x1427f8822: cmp eax, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f882a: cmp edi, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x1427f8836: and r11d, ecx
    *(bytes<0>*)<sym> = t452;

    // 0x1427f883c: sub r14d, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x1427f883f: and ecx, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x1427f885a: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f8863: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f8873: cmp ecx, r11d
    *(bytes<0>*)<sym> = t455;

    // 0x1427f8879: add r8d, ebx
    *(bytes<0>*)<sym> = t456;

    // 0x1427f887c: neg r8d
    *(bytes<0>*)<sym> = t457;

    // 0x1427f887f: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t458;

    // 0x1427f88a6: movzx eax, al
    *(bytes<0>*)<sym> = t459;
    *(bytes<0>*)<sym> = t460;

    // 0x1427f88f8: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xffc00478;

    // 0x1427f8900: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1427f891f: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9541;

    // 0x1427f8960: cmp ecx, esi
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1427f8967: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x1427f8976: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427f8984: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = 0xf7;
    *(uint8_t*)0x7fff001fee46 = 0xe;
    *(uint8_t*)0x7fff001fee45 = 0xa7;
    *(uint8_t*)0x7fff001fee44 = 0x6e;
    *(uint8_t*)0x7fff001fee43 = 0xc9;
    *(uint8_t*)0x7fff001fee42 = 0x50;
    *(uint8_t*)0x7fff001fee41 = 0xfe;
    *(uint64_t*)0x7fff001fee40 = v9691;

    // 0x1427f898e: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9704;

    // 0x1427f8999: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v9717;

    // 0x1427f89a4: mov qword ptr [rbx + 0x10], rcx
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9730;

    // 0x1427f89af: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t461;
    *(uint8_t*)0x7fff001fee76 = t462;
    *(uint8_t*)0x7fff001fee75 = t463;
    *(uint8_t*)0x7fff001fee74 = t464;
    *(uint8_t*)0x7fff001fee73 = t465;
    *(uint8_t*)0x7fff001fee72 = t466;
    *(uint8_t*)0x7fff001fee71 = t467;
    *(uint64_t*)0x7fff001fee70 = v9743;

    // 0x1427f89ba: mov qword ptr [rbx + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t468;
    *(uint8_t*)0x7fff001fee96 = t469;
    *(uint8_t*)0x7fff001fee95 = t470;
    *(uint8_t*)0x7fff001fee94 = t471;
    *(uint8_t*)0x7fff001fee93 = t472;
    *(uint8_t*)0x7fff001fee92 = t473;
    *(uint8_t*)0x7fff001fee91 = t474;
    *(uint64_t*)0x7fff001fee90 = v9756;

    // 0x1427f89c5: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t475;
    *(uint8_t*)0x7fff001feece = t476;
    *(uint8_t*)0x7fff001feecd = t477;
    *(uint8_t*)0x7fff001feecc = t478;
    *(uint8_t*)0x7fff001feecb = t479;
    *(uint8_t*)0x7fff001feeca = t480;
    *(uint8_t*)0x7fff001feec9 = t481;
    *(uint64_t*)0x7fff001feec8 = v9769;

    // 0x1427f8a1e: mov qword ptr [rbx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v9911;

    // 0x1427f8ab6: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10072;

    // 0x1427f8b1d: mov qword ptr [rbx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t489;
    *(uint8_t*)0x7fff001fef66 = t490;
    *(uint8_t*)0x7fff001fef65 = t491;
    *(uint8_t*)0x7fff001fef64 = t492;
    *(uint8_t*)0x7fff001fef63 = t493;
    *(uint8_t*)0x7fff001fef62 = t494;
    *(uint8_t*)0x7fff001fef61 = t495;
    *(uint64_t*)0x7fff001fef60 = v10177;

    // 0x1427f8b3a: mov qword ptr [rbx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t496;
    *(uint8_t*)0x7fff001fef96 = t497;
    *(uint8_t*)0x7fff001fef95 = t498;
    *(uint8_t*)0x7fff001fef94 = t499;
    *(uint8_t*)0x7fff001fef93 = t500;
    *(uint8_t*)0x7fff001fef92 = t501;
    *(uint8_t*)0x7fff001fef91 = t502;
    *(uint64_t*)0x7fff001fef90 = v10212;

    // 0x1427f8b9c: mov qword ptr [rbx + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v10299;

    // 0x1427f8bcf: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10286;

    // 0x1427f8bf8: xor edi, r9d
    *(bytes<0>*)<sym> = t503;

    // 0x1427f8bfb: imul edx, edi
    *(bytes<0>*)<sym> = t504;

    // 0x1427f8bfe: xor r14d, eax
    *(bytes<0>*)<sym> = t505;

    // 0x1427f8c01: imul r8d, r14d
    *(bytes<0>*)<sym> = t506;

    // 0x1427f8c05: xor r8d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x1427f8c20: movzx ecx, r8b
    *(bytes<0>*)<sym> = t508;
    *(bytes<0>*)<sym> = t509;

    // 0x1427f8c78: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10594;

    // 0x1427f8cff: mov qword ptr [rbx + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v10733;

    // 0x140432216: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x22;
    *(uint64_t*)0x7fff001fee38 = 0x14043221b;

    // 0x140432223: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x22;
    *(uint64_t*)0x7fff001feff8 = 0x140432227;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t510;
    *(uint8_t*)0x7fff001feff6 = t511;
    *(uint8_t*)0x7fff001feff5 = t512;
    *(uint8_t*)0x7fff001feff4 = t513;
    *(uint8_t*)0x7fff001feff3 = t514;
    *(uint8_t*)0x7fff001feff2 = t515;
    *(uint8_t*)0x7fff001feff1 = t516;
    *(uint64_t*)0x7fff001feff0 = v10974;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t517;
    *(uint8_t*)0x7fff001fefee = t518;
    *(uint8_t*)0x7fff001fefed = t519;
    *(uint8_t*)0x7fff001fefec = t520;
    *(uint8_t*)0x7fff001fefeb = t521;
    *(uint8_t*)0x7fff001fefea = t522;
    *(uint8_t*)0x7fff001fefe9 = t523;
    *(uint64_t*)0x7fff001fefe8 = v10982;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t524;
    *(uint8_t*)0x7fff001fefe6 = t525;
    *(uint8_t*)0x7fff001fefe5 = t526;
    *(uint8_t*)0x7fff001fefe4 = t527;
    *(uint8_t*)0x7fff001fefe3 = t528;
    *(uint8_t*)0x7fff001fefe2 = t529;
    *(uint8_t*)0x7fff001fefe1 = t530;
    *(uint64_t*)0x7fff001fefe0 = v11014;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t531;
    *(uint8_t*)0x7fff001fefde = t532;
    *(uint8_t*)0x7fff001fefdd = t533;
    *(uint8_t*)0x7fff001fefdc = t534;
    *(uint8_t*)0x7fff001fefdb = t535;
    *(uint8_t*)0x7fff001fefda = t536;
    *(uint8_t*)0x7fff001fefd9 = t537;
    *(uint64_t*)0x7fff001fefd8 = v11012;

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
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;
```
