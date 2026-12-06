# Devirtualized pseudocode — chain driver_14044d45e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044d45e` |
| seed | `0x3416f4c88c0fd46` |
| insns_emulated | `4000` |
| expected_insns | `1226` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd253b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2050 |
| raw mem_writes | 5273 |
| stmts after lifting | 3913 |
| constant-only writes before fold | 2343 |
| constant-only writes after fold  | 2343 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 1730 |
| CSE duplicate RHS avoided | 76 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.50 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd253b6
```

## CSE common sub-expressions

```
    t1 = (v5295 * v3788)
    t2 = (v5297 - v5256)
    t3 = (v5301 + v5309)
    t4 = (v5276 - v5321)
    t5 = (v6709 * v6711)
    t6 = (v6711 - v6731)
    t7 = -(v6781)
    t8 = (v6739 - v6803)
    t9 = (v6869 - v6839)
   t10 = (v6877 - v6799)
   t11 = (v6799 + v6781)
   t12 = (v6893 + v6839)
   t13 = -(v6921)
   t14 = (v6911 + v6921)
   t15 = (v6933 + v6941)
   t16 = (v6981 - v6979)
   t17 = (v7015 - v6979)
   t18 = (v7017 - v7011)
   t19 = (v6983 - v7011)
   t20 = (v7011 + v6979)
   t21 = (v7041 + v7051)
   t22 = (v7033 - v7051)
   t23 = (v7025 - v7051)
   t24 = (v7055 + v7083)
   t25 = (v7071 - v7083)
   t26 = (v7063 - v7083)
   t27 = (v7087 + v7111)
   t28 = (v7125 - v7111)
   t29 = (v7135 + v7117)
   t30 = (v7304 - v7295)
   t31 = (v7324 & v7322)
   t32 = (v7333 & v7322)
   t33 = (v7342 >> 0x22)
   t34 = zext<?>(v7362)
   t35 = zext<?>(v7378)
   t36 = (v7322 & v7306)
   t37 = zext<?>(v7402)
   t38 = (v7403 << 0x22)
   t39 = (v7411 | v7387)
   t40 = (v7425 - v7418)
   t41 = (v7439 & v7441)
   t42 = (v7302 & v7441)
   t43 = (v7293 >> 0x2a)
   t44 = zext<?>(v7473)
   t45 = zext<?>(v7489)
   t46 = (v7306 & v7441)
   t47 = zext<?>(v7513)
   t48 = (v7514 << 0x2a)
   t49 = (v7535 | v7498)
   t50 = (v7542 - v7418)
   t51 = (v7435 + v7418)
   t52 = (v7549 - v7435)
   t53 = (v7557 + v7579)
   t54 = -(v7579)
   t55 = (v7601 + v7583)
   t56 = (v8068 + v8091)
   t57 = (v8091 & 0xffffffffffffff00)
   t58 = (v8104 | v8102)
   t59 = (v8113 * v8106)
   t60 = (v8115 + v8068)
   t61 = (v8135 + v3788)
   t62 = (v8137 + v8171)
   t63 = (v8306 + v8171)
   t64 = (v8326 - v8322)
   t65 = (v8334 + v8171)
   t66 = (v8363 + v8171)
   t67 = (v8407 - v8390)
   t68 = (v8415 + v8171)
   t69 = -(v8594)
   t70 = (v8431 - v8594)
   t71 = (v8642 - v8627)
   t72 = (v8314 - v8322)
   t73 = (v8681 - v8506)
   t74 = (v8729 + v8506)
   t75 = (v8737 + v8697)
   t76 = (v8786 - v8779)
   t77 = (v8788 + v8796)
   t78 = (v8812 - v8808)
   t79 = (v8814 - v8779)
   t80 = (v8822 + v8796)
   t81 = (v8798 - v8808)
   t82 = (v8842 - v8838)
   t83 = (v8808 + v8779)
   t84 = (v8862 + v8838)
   t85 = (v8878 + v8870)
   t86 = (v8880 + v8858)
   t87 = (v8703 + v5321)
   t88 = (v8915 + v8390)
   t89 = (v8923 + v8594)
   t90 = (v8931 + v8627)
   t91 = (v8939 + v8660)
   t92 = zext<?>(v10432)
   t93 = (v12703 & 0xffffffffffffff00)
   t94 = (v12707 - v12714)
   t95 = (v12705 - v12714)
   t96 = zext<?>(v12807)
   t97 = zext<?>(v12815)
   t98 = zext<?>(v12848)
   t99 = (v12865 >> 0x1d)
  t100 = zext<?>(v12892)
  t101 = zext<?>(v12895)
  t102 = concat(0x0, (((~(v12912) & ~(v12916)) == 1) ? 0x1 : 0x0))
  t103 = concat(0x0, (((~(v12929) & ~(v12933)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v12937)
  t105 = zext<?>(v12948)
  t106 = zext<?>(v12956)
  t107 = zext<?>(v12965)
  t108 = zext<?>(v12974)
  t109 = (v12966 << 0x1d)
  t110 = (v12996 >> 0x3a)
  t111 = concat(0x0, extract<7:0>(v12998))
  t112 = concat(0x0, (((~(v13025) & ~(v13029)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v13033)
  t114 = concat(extract<63:8>(v13034), ((v13047 == 1) ? 0x1 : 0x0))
  t115 = concat(0x0, ((((~(v12912) & ~(v12916)) == 1) ? 0x1 : 0x0) & ((v13047 == 1) ? 0x1 : 0x0)))
  t116 = concat(0x0, (((((~(v12912) & ~(v12916)) == 1) ? 0x1 : 0x0) & ((v13047 == 1) ? 0x1 : 0x0)) | (((~(v13025) & ~(v13029)) == 1) ? 0x1 : 0x0)))
  t117 = concat(extract<63:8>(v13034), (((~(v13067) & ~(v13071)) == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v13075)
  t119 = zext<?>(v13084)
  t120 = concat(extract<63:8>(v12949), ((v13098 == 1) ? 0x1 : 0x0))
  t121 = concat(0x0, (extract<7:0>(v12998) + (((((~(v12912) & ~(v12916)) == 1) ? 0x1 : 0x0) & ((v13047 == 1) ? 0x1 : 0x0)) | (((~(v13025) & ~(v13029)) == 1) ? 0x1 : 0x0))))
  t122 = concat(0x0, ((((~(v12929) & ~(v12933)) == 1) ? 0x1 : 0x0) & ((v13098 == 1) ? 0x1 : 0x0)))
  t123 = concat(0x0, (((((~(v12929) & ~(v12933)) == 1) ? 0x1 : 0x0) & ((v13098 == 1) ? 0x1 : 0x0)) | (((~(v13067) & ~(v13071)) == 1) ? 0x1 : 0x0)))
  t124 = concat(0x0, ((((((~(v12929) & ~(v12933)) == 1) ? 0x1 : 0x0) & ((v13098 == 1) ? 0x1 : 0x0)) | (((~(v13067) & ~(v13071)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12998)))
  t125 = concat(0x0, ((extract<7:0>(v12998) + (((((~(v12912) & ~(v12916)) == 1) ? 0x1 : 0x0) & ((v13047 == 1) ? 0x1 : 0x0)) | (((~(v13025) & ~(v13029)) == 1) ? 0x1 : 0x0))) - ((((((~(v12929) & ~(v12933)) == 1) ? 0x1 : 0x0) & ((v13098 == 1) ? 0x1 : 0x0)) | (((~(v13067) & ~(v13071)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12998))))
  t126 = (v13148 & v12989)
  t127 = zext<?>(v13158)
  t128 = (v13159 << 0x3a)
  t129 = (v13150 | v13161)
  t130 = zext<?>(v13177)
  t131 = zext<?>(v13180)
  t132 = zext<?>(v13190)
  t133 = (v13205 >> 0x1a)
  t134 = zext<?>(v13214)
  t135 = zext<?>(v13217)
  t136 = zext<?>(v13234)
  t137 = zext<?>(v13237)
  t138 = concat(0x0, (((~(v13273) & ~(v13277)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v13291)
  t140 = zext<?>(v13307)
  t141 = zext<?>(v13316)
  t142 = (v13308 << 0x1a)
  t143 = (v12805 >> 0x34)
  t144 = zext<?>(v13354)
  t145 = concat(0x0, (((~(v13426) & ~(v13430)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v13434)
  t147 = zext<?>(v13443)
  t148 = concat(0x0, ((v13464 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v13468)
  t150 = zext<?>(v13476)
  t151 = zext<?>(v13484)
  t152 = zext<?>(v13493)
  t153 = zext<?>(v13510)
  t154 = (v13331 & v13519)
  t155 = (v13511 << 0x34)
  t156 = (v13521 | v13528)
  t157 = (v13535 - v13168)
  t158 = (v13564 - v13556)
  t159 = (v13578 - v13556)
  t160 = -(v13746)
  t161 = (v13864 + v13746)
  t162 = (v14265 * v14263)
  t163 = (v14271 >> 0x20)
  t164 = (v14280 >> 0x3c)
  t165 = (v14273 >> (zext<64>(extract<7:0>(v14282)) & 0x3f))
  t166 = (v14289 ^ v14267)
  t167 = (v14298 * v14263)
  t168 = (v14305 ^ v14259)
  t169 = (v14330 * v14309)
  t170 = -(v14332)
  t171 = (v14348 * v14309)
  t172 = (v14354 ^ v14259)
  t173 = (v14356 ^ v14350)
  t174 = (v14370 * v14309)
  t175 = (v14376 - v14372)
  t176 = extract<63:56>(v2048)
  t177 = extract<55:48>(v2048)
  t178 = extract<47:40>(v2048)
  t179 = extract<39:32>(v2048)
  t180 = extract<31:24>(v2048)
  t181 = extract<23:16>(v2048)
  t182 = extract<15:8>(v2048)
  t183 = extract<63:56>(v2050)
  t184 = extract<55:48>(v2050)
  t185 = extract<47:40>(v2050)
  t186 = extract<39:32>(v2050)
  t187 = extract<31:24>(v2050)
  t188 = extract<23:16>(v2050)
  t189 = extract<15:8>(v2050)
  t190 = extract<63:56>(v2054)
  t191 = extract<55:48>(v2054)
  t192 = extract<47:40>(v2054)
  t193 = extract<39:32>(v2054)
  t194 = extract<31:24>(v2054)
  t195 = extract<23:16>(v2054)
  t196 = extract<15:8>(v2054)
  t197 = extract<63:56>(v2058)
  t198 = extract<55:48>(v2058)
  t199 = extract<47:40>(v2058)
  t200 = extract<39:32>(v2058)
  t201 = extract<31:24>(v2058)
  t202 = extract<23:16>(v2058)
  t203 = extract<15:8>(v2058)
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2051)
  t212 = extract<55:48>(v2051)
  t213 = extract<47:40>(v2051)
  t214 = extract<39:32>(v2051)
  t215 = extract<31:24>(v2051)
  t216 = extract<23:16>(v2051)
  t217 = extract<15:8>(v2051)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2055)
  t226 = extract<55:48>(v2055)
  t227 = extract<47:40>(v2055)
  t228 = extract<39:32>(v2055)
  t229 = extract<31:24>(v2055)
  t230 = extract<23:16>(v2055)
  t231 = extract<15:8>(v2055)
  t232 = extract<63:56>(v2057)
  t233 = extract<55:48>(v2057)
  t234 = extract<47:40>(v2057)
  t235 = extract<39:32>(v2057)
  t236 = extract<31:24>(v2057)
  t237 = extract<23:16>(v2057)
  t238 = extract<15:8>(v2057)
  t239 = extract<63:56>(v2403)
  t240 = extract<55:48>(v2403)
  t241 = extract<47:40>(v2403)
  t242 = extract<39:32>(v2403)
  t243 = extract<31:24>(v2403)
  t244 = extract<23:16>(v2403)
  t245 = extract<15:8>(v2403)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2049)
  t254 = extract<55:48>(v2049)
  t255 = extract<47:40>(v2049)
  t256 = extract<39:32>(v2049)
  t257 = extract<31:24>(v2049)
  t258 = extract<23:16>(v2049)
  t259 = extract<15:8>(v2049)
  t260 = extract<63:56>(v3645)
  t261 = extract<55:48>(v3645)
  t262 = extract<47:40>(v3645)
  t263 = extract<39:32>(v3645)
  t264 = extract<31:24>(v3645)
  t265 = extract<23:16>(v3645)
  t266 = extract<15:8>(v3645)
  t267 = extract<63:56>(v3658)
  t268 = extract<55:48>(v3658)
  t269 = extract<47:40>(v3658)
  t270 = extract<39:32>(v3658)
  t271 = extract<31:24>(v3658)
  t272 = extract<23:16>(v3658)
  t273 = extract<15:8>(v3658)
  t274 = extract<63:56>(v3684)
  t275 = extract<55:48>(v3684)
  t276 = extract<47:40>(v3684)
  t277 = extract<39:32>(v3684)
  t278 = extract<31:24>(v3684)
  t279 = extract<23:16>(v3684)
  t280 = extract<15:8>(v3684)
  t281 = extract<63:56>(v3710)
  t282 = extract<55:48>(v3710)
  t283 = extract<47:40>(v3710)
  t284 = extract<39:32>(v3710)
  t285 = extract<31:24>(v3710)
  t286 = extract<23:16>(v3710)
  t287 = extract<15:8>(v3710)
  t288 = extract<63:56>(v3723)
  t289 = extract<55:48>(v3723)
  t290 = extract<47:40>(v3723)
  t291 = extract<39:32>(v3723)
  t292 = extract<31:24>(v3723)
  t293 = extract<23:16>(v3723)
  t294 = extract<15:8>(v3723)
  t295 = extract<63:56>(v3736)
  t296 = extract<55:48>(v3736)
  t297 = extract<47:40>(v3736)
  t298 = extract<39:32>(v3736)
  t299 = extract<31:24>(v3736)
  t300 = extract<23:16>(v3736)
  t301 = extract<15:8>(v3736)
  t302 = extract<63:56>(v3749)
  t303 = extract<55:48>(v3749)
  t304 = extract<47:40>(v3749)
  t305 = extract<39:32>(v3749)
  t306 = extract<31:24>(v3749)
  t307 = extract<23:16>(v3749)
  t308 = extract<15:8>(v3749)
  t309 = extract<63:56>(v3762)
  t310 = extract<55:48>(v3762)
  t311 = extract<47:40>(v3762)
  t312 = extract<39:32>(v3762)
  t313 = extract<31:24>(v3762)
  t314 = extract<23:16>(v3762)
  t315 = extract<15:8>(v3762)
  t316 = extract<63:56>(v3775)
  t317 = extract<55:48>(v3775)
  t318 = extract<47:40>(v3775)
  t319 = extract<39:32>(v3775)
  t320 = extract<31:24>(v3775)
  t321 = extract<23:16>(v3775)
  t322 = extract<15:8>(v3775)
  t323 = extract<63:56>(v3788)
  t324 = extract<55:48>(v3788)
  t325 = extract<47:40>(v3788)
  t326 = extract<39:32>(v3788)
  t327 = extract<31:24>(v3788)
  t328 = extract<23:16>(v3788)
  t329 = extract<15:8>(v3788)
  t330 = extract<63:56>(v4165)
  t331 = extract<55:48>(v4165)
  t332 = extract<47:40>(v4165)
  t333 = extract<39:32>(v4165)
  t334 = extract<31:24>(v4165)
  t335 = extract<23:16>(v4165)
  t336 = extract<15:8>(v4165)
  t337 = extract<63:56>(v5321)
  t338 = extract<55:48>(v5321)
  t339 = extract<47:40>(v5321)
  t340 = extract<39:32>(v5321)
  t341 = extract<31:24>(v5321)
  t342 = extract<23:16>(v5321)
  t343 = extract<15:8>(v5321)
  t344 = extract<63:56>(v5336)
  t345 = extract<55:48>(v5336)
  t346 = extract<47:40>(v5336)
  t347 = extract<39:32>(v5336)
  t348 = extract<31:24>(v5336)
  t349 = extract<23:16>(v5336)
  t350 = extract<15:8>(v5336)
  t351 = extract<63:56>(v5355)
  t352 = extract<55:48>(v5355)
  t353 = extract<47:40>(v5355)
  t354 = extract<39:32>(v5355)
  t355 = extract<31:24>(v5355)
  t356 = extract<23:16>(v5355)
  t357 = extract<15:8>(v5355)
  t358 = extract<63:56>(v6945)
  t359 = extract<55:48>(v6945)
  t360 = extract<47:40>(v6945)
  t361 = extract<39:32>(v6945)
  t362 = extract<31:24>(v6945)
  t363 = extract<23:16>(v6945)
  t364 = extract<15:8>(v6945)
  t365 = extract<63:56>(v7139)
  t366 = extract<55:48>(v7139)
  t367 = extract<47:40>(v7139)
  t368 = extract<39:32>(v7139)
  t369 = extract<31:24>(v7139)
  t370 = extract<23:16>(v7139)
  t371 = extract<15:8>(v7139)
  t372 = extract<31:0>(v7344)
  t373 = (v7335 - v7326)
  t374 = (extract<31:0>(v7344) + zext<?>(v7372))
  t375 = (v7335 - v7387)
  t376 = (v7378 - (v7362 + zext<?>(v7396)))
  t377 = extract<31:0>(v7457)
  t378 = (v7450 - v7498)
  t379 = (v7489 - (v7473 + zext<?>(v7507)))
  t380 = extract<63:56>(v7314)
  t381 = extract<55:48>(v7314)
  t382 = extract<47:40>(v7314)
  t383 = extract<39:32>(v7314)
  t384 = extract<31:24>(v7314)
  t385 = extract<23:16>(v7314)
  t386 = extract<15:8>(v7314)
  t387 = extract<63:56>(v7605)
  t388 = extract<55:48>(v7605)
  t389 = extract<47:40>(v7605)
  t390 = extract<39:32>(v7605)
  t391 = extract<31:24>(v7605)
  t392 = extract<23:16>(v7605)
  t393 = extract<15:8>(v7605)
  t394 = extract<63:56>(v8371)
  t395 = extract<55:48>(v8371)
  t396 = extract<47:40>(v8371)
  t397 = extract<39:32>(v8371)
  t398 = extract<31:24>(v8371)
  t399 = extract<23:16>(v8371)
  t400 = extract<15:8>(v8371)
  t401 = extract<63:56>(v8390)
  t402 = extract<55:48>(v8390)
  t403 = extract<47:40>(v8390)
  t404 = extract<39:32>(v8390)
  t405 = extract<31:24>(v8390)
  t406 = extract<23:16>(v8390)
  t407 = extract<15:8>(v8390)
  t408 = extract<63:56>(v8594)
  t409 = extract<55:48>(v8594)
  t410 = extract<47:40>(v8594)
  t411 = extract<39:32>(v8594)
  t412 = extract<31:24>(v8594)
  t413 = extract<23:16>(v8594)
  t414 = extract<15:8>(v8594)
  t415 = extract<63:56>(v8627)
  t416 = extract<55:48>(v8627)
  t417 = extract<47:40>(v8627)
  t418 = extract<39:32>(v8627)
  t419 = extract<31:24>(v8627)
  t420 = extract<23:16>(v8627)
  t421 = extract<15:8>(v8627)
  t422 = extract<63:56>(v8745)
  t423 = extract<55:48>(v8745)
  t424 = extract<47:40>(v8745)
  t425 = extract<39:32>(v8745)
  t426 = extract<31:24>(v8745)
  t427 = extract<23:16>(v8745)
  t428 = extract<15:8>(v8745)
  t429 = extract<63:56>(v7983)
  t430 = extract<55:48>(v7983)
  t431 = extract<47:40>(v7983)
  t432 = extract<39:32>(v7983)
  t433 = extract<31:24>(v7983)
  t434 = extract<23:16>(v7983)
  t435 = extract<15:8>(v7983)
  t436 = extract<63:56>(v8888)
  t437 = extract<55:48>(v8888)
  t438 = extract<47:40>(v8888)
  t439 = extract<39:32>(v8888)
  t440 = extract<31:24>(v8888)
  t441 = extract<23:16>(v8888)
  t442 = extract<15:8>(v8888)
  t443 = extract<63:56>(v8947)
  t444 = extract<55:48>(v8947)
  t445 = extract<47:40>(v8947)
  t446 = extract<39:32>(v8947)
  t447 = extract<31:24>(v8947)
  t448 = extract<23:16>(v8947)
  t449 = extract<15:8>(v8947)
  t450 = extract<63:56>(v9101)
  t451 = extract<55:48>(v9101)
  t452 = extract<47:40>(v9101)
  t453 = extract<39:32>(v9101)
  t454 = extract<31:24>(v9101)
  t455 = extract<23:16>(v9101)
  t456 = extract<15:8>(v9101)
  t457 = extract<63:56>(v10406)
  t458 = extract<55:48>(v10406)
  t459 = extract<47:40>(v10406)
  t460 = extract<39:32>(v10406)
  t461 = extract<31:24>(v10406)
  t462 = extract<23:16>(v10406)
  t463 = extract<15:8>(v10406)
  t464 = extract<63:56>(v10419)
  t465 = extract<55:48>(v10419)
  t466 = extract<47:40>(v10419)
  t467 = extract<39:32>(v10419)
  t468 = extract<31:24>(v10419)
  t469 = extract<23:16>(v10419)
  t470 = extract<15:8>(v10419)
  t471 = extract<31:0>(v7314)
  t472 = extract<63:56>(v10433)
  t473 = extract<55:48>(v10433)
  t474 = extract<47:40>(v10433)
  t475 = extract<39:32>(v10433)
  t476 = extract<63:56>(v10446)
  t477 = extract<55:48>(v10446)
  t478 = extract<47:40>(v10446)
  t479 = extract<39:32>(v10446)
  t480 = extract<31:24>(v10446)
  t481 = extract<23:16>(v10446)
  t482 = extract<15:8>(v10446)
  t483 = extract<63:56>(v10459)
  t484 = extract<55:48>(v10459)
  t485 = extract<47:40>(v10459)
  t486 = extract<39:32>(v10459)
  t487 = extract<31:24>(v10459)
  t488 = extract<23:16>(v10459)
  t489 = extract<15:8>(v10459)
  t490 = extract<63:56>(v10472)
  t491 = extract<55:48>(v10472)
  t492 = extract<47:40>(v10472)
  t493 = extract<39:32>(v10472)
  t494 = extract<31:24>(v10472)
  t495 = extract<23:16>(v10472)
  t496 = extract<15:8>(v10472)
  t497 = extract<63:56>(v10485)
  t498 = extract<55:48>(v10485)
  t499 = extract<47:40>(v10485)
  t500 = extract<39:32>(v10485)
  t501 = extract<31:24>(v10485)
  t502 = extract<23:16>(v10485)
  t503 = extract<15:8>(v10485)
  t504 = extract<63:56>(v12782)
  t505 = extract<55:48>(v12782)
  t506 = extract<47:40>(v12782)
  t507 = extract<39:32>(v12782)
  t508 = extract<31:24>(v12782)
  t509 = extract<23:16>(v12782)
  t510 = extract<15:8>(v12782)
  t511 = extract<31:0>(v12805)
  t512 = extract<31:24>(v12805)
  t513 = extract<23:16>(v12805)
  t514 = extract<15:8>(v12805)
  t515 = (v12815 & 0x1fffffff)
  t516 = extract<31:0>(v12867)
  t517 = -(v12848)
  t518 = (v12892 + extract<31:0>(v12918))
  t519 = (v12937 & 0x1fffffff)
  t520 = (v12937 - v12895)
  t521 = (v12956 - extract<31:0>(v12935))
  t522 = (0x1fffffff & v12965)
  t523 = -(v12948)
  t524 = (extract<31:0>(v12867) + extract<31:0>(v12918))
  t525 = (v13033 & 0x1fffffff)
  t526 = (v12974 - v12948)
  t527 = (v12895 + extract<31:0>(v12935))
  t528 = -(v13075)
  t529 = (v13084 & 0x1fffffff)
  t530 = ((extract<7:0>(v12998) + (((((~(v12912) & ~(v12916)) == 1) ? 0x1 : 0x0) & ((v13047 == 1) ? 0x1 : 0x0)) | (((~(v13025) & ~(v13029)) == 1) ? 0x1 : 0x0))) - ((((((~(v12929) & ~(v12933)) == 1) ? 0x1 : 0x0) & ((v13098 == 1) ? 0x1 : 0x0)) | (((~(v13067) & ~(v13071)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v12998)))
  t531 = zext<?>(v13157)
  t532 = (v13177 & 0x3ffffff)
  t533 = (v12815 & 0x3ffffff)
  t534 = extract<31:0>(v13207)
  t535 = (v13214 & 0x3ffffff)
  t536 = -(v13190)
  t537 = (v13234 & 0x3ffffff)
  t538 = -(extract<31:0>(v13279))
  t539 = (0x3ffffff & v13307)
  t540 = extract<31:0>(v13338)
  t541 = (v13316 - v13291)
  t542 = (v13237 + extract<31:0>(v13279))
  t543 = -(v13434)
  t544 = (v13443 & 0x3ffffff)
  t545 = (extract<31:0>(v13466) & extract<31:0>(v13279))
  t546 = (v13468 | extract<31:0>(v13432))
  t547 = (v13476 + v13354)
  t548 = (v13493 - v13484)
  t549 = extract<63:56>(v13804)
  t550 = extract<55:48>(v13804)
  t551 = extract<47:40>(v13804)
  t552 = extract<39:32>(v13804)
  t553 = extract<31:24>(v13804)
  t554 = extract<23:16>(v13804)
  t555 = extract<15:8>(v13804)
  t556 = extract<63:56>(v13610)
  t557 = extract<55:48>(v13610)
  t558 = extract<47:40>(v13610)
  t559 = extract<39:32>(v13610)
  t560 = extract<31:24>(v13610)
  t561 = extract<23:16>(v13610)
  t562 = extract<15:8>(v13610)
  t563 = extract<63:56>(v13868)
  t564 = extract<55:48>(v13868)
  t565 = extract<47:40>(v13868)
  t566 = extract<39:32>(v13868)
  t567 = extract<31:24>(v13868)
  t568 = extract<23:16>(v13868)
  t569 = extract<15:8>(v13868)
  t570 = extract<63:56>(v14137)
  t571 = extract<55:48>(v14137)
  t572 = extract<47:40>(v14137)
  t573 = extract<39:32>(v14137)
  t574 = extract<31:24>(v14137)
  t575 = extract<23:16>(v14137)
  t576 = extract<15:8>(v14137)
  t577 = extract<63:56>(v14145)
  t578 = extract<55:48>(v14145)
  t579 = extract<47:40>(v14145)
  t580 = extract<39:32>(v14145)
  t581 = extract<31:24>(v14145)
  t582 = extract<23:16>(v14145)
  t583 = extract<15:8>(v14145)
  t584 = extract<63:56>(v14177)
  t585 = extract<55:48>(v14177)
  t586 = extract<47:40>(v14177)
  t587 = extract<39:32>(v14177)
  t588 = extract<31:24>(v14177)
  t589 = extract<23:16>(v14177)
  t590 = extract<15:8>(v14177)
  t591 = extract<63:56>(v14175)
  t592 = extract<55:48>(v14175)
  t593 = extract<47:40>(v14175)
  t594 = extract<39:32>(v14175)
  t595 = extract<31:24>(v14175)
  t596 = extract<23:16>(v14175)
  t597 = extract<15:8>(v14175)
  t598 = extract<7:0>(v14323)
  t599 = (0x2 * extract<7:0>(v14323))
  t600 = (0x3 * extract<7:0>(v14323))
  t601 = (0x4 * extract<7:0>(v14323))
  t602 = (0x5 * extract<7:0>(v14323))
  t603 = (0x6 * extract<7:0>(v14323))
  t604 = (0x7 * extract<7:0>(v14323))
  t605 = (0x8 * extract<7:0>(v14323))
  t606 = (0x9 * extract<7:0>(v14323))
  t607 = (0xa * extract<7:0>(v14323))
  t608 = (0xb * extract<7:0>(v14323))
  t609 = (0xc * extract<7:0>(v14323))
  t610 = (0xd * extract<7:0>(v14323))
  t611 = (0xe * extract<7:0>(v14323))
  t612 = (0xf * extract<7:0>(v14323))
  t613 = (0x10 * extract<7:0>(v14323))
  t614 = (0x11 * extract<7:0>(v14323))
  t615 = (0x12 * extract<7:0>(v14323))
  t616 = (0x13 * extract<7:0>(v14323))
  t617 = (0x14 * extract<7:0>(v14323))
  t618 = (0x15 * extract<7:0>(v14323))
  t619 = (0x16 * extract<7:0>(v14323))
  t620 = (0x17 * extract<7:0>(v14323))
  t621 = (0x18 * extract<7:0>(v14323))
  t622 = (0x19 * extract<7:0>(v14323))
  t623 = (0x1a * extract<7:0>(v14323))
  t624 = (0x1b * extract<7:0>(v14323))
  t625 = (0x1c * extract<7:0>(v14323))
  t626 = (0x1d * extract<7:0>(v14323))
  t627 = (0x1e * extract<7:0>(v14323))
  t628 = (0x1f * extract<7:0>(v14323))
  t629 = (0x20 * extract<7:0>(v14323))
  t630 = (0x21 * extract<7:0>(v14323))
  t631 = (0x22 * extract<7:0>(v14323))
  t632 = (0x23 * extract<7:0>(v14323))
  t633 = (0x24 * extract<7:0>(v14323))
  t634 = (0x25 * extract<7:0>(v14323))
  t635 = (0x26 * extract<7:0>(v14323))
  t636 = (0x27 * extract<7:0>(v14323))
  t637 = (0x28 * extract<7:0>(v14323))
  t638 = (0x29 * extract<7:0>(v14323))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141d24bad: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141123e87: mov rbp, rsp
    rbp = v2770;

    // 0x141123e91: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141123e99: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141123ea1: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141123ec0: mov r15, rax
    r15 = v2809;

    // 0x141123edb: mov r10, rsi
    r10 = v2794;

    // 0x141123ede: xor r10, r8
    r10 = v2832;

    // 0x141123ee5: mov rcx, r10
    rcx = v2843;

    // 0x141123eec: mov r9, r10
    r9 = v2843;

    // 0x141123f0a: mov rbx, rsi
    rbx = v2794;

    // 0x141123f0d: xor rbx, r10
    rbx = v2891;

    // 0x141123f14: mov rcx, rbx
    rcx = v2902;

    // 0x141123f1b: mov rax, rbx
    rax = v2902;

    // 0x141123f46: mov rbx, rsi
    rbx = v2794;

    // 0x141123f49: xor rbx, r9
    rbx = v2958;

    // 0x141123f50: mov rcx, rbx
    rcx = v2969;

    // 0x141123f57: mov r14, rbx
    r14 = v2969;

    // 0x141123f7e: or rcx, r10
    rcx = v2951;

    // 0x141123f8e: mov r10, rsi
    r10 = v2794;

    // 0x141123f91: xor r10, r9
    r10 = v3052;

    // 0x141123f98: mov rcx, r10
    rcx = v3063;

    // 0x141123f9f: mov r14, r10
    r14 = v3063;

    // 0x141123fd2: imul rcx, rax
    rcx = v3120;

    // 0x141124019: imul rdi, r8
    rdi = v3221;

    // 0x141124027: mov rbx, rsi
    rbx = v2794;

    // 0x14112402a: xor rbx, r10
    rbx = v3249;

    // 0x141124031: mov rcx, rbx
    rcx = v3260;

    // 0x141124038: mov r9, rbx
    r9 = v3260;

    // 0x141124056: mov r10, rsi
    r10 = v2794;

    // 0x141124059: xor r10, rdi
    r10 = v3308;

    // 0x141124060: mov rcx, r10
    rcx = v3319;

    // 0x141124067: mov r8, r10
    r8 = v3319;

    // 0x14112406e: shr r8, cl
    r8 = v3334;

    // 0x141124092: mov r9, rsi
    r9 = v2794;

    // 0x141124095: xor r9, rdi
    r9 = v3375;

    // 0x14112409c: mov rcx, r9
    rcx = v3386;

    // 0x1411240a3: mov r10, r9
    r10 = v3386;

    // 0x1411240e4: or rcx, r15
    rcx = v3368;

    // 0x1411240f5: mov r15, rsi
    r15 = v2794;

    // 0x1411240f8: xor r15, r9
    r15 = v3488;

    // 0x1411240ff: mov rcx, r15
    rcx = v3499;

    // 0x141124106: mov r11, r12
    r11 = v2673;

    // 0x141124109: mov r12, r15
    r12 = v3499;

    // 0x141124143: imul rdi, rax
    rdi = v3582;

    // 0x141124173: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x14112417d: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x141124188: mov rcx, qword ptr [r11 + 0x30]
    rcx = v2050;

    // 0x14112419b: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2054;

    // 0x1411241a6: mov rax, qword ptr [r11 + 0xc0]
    rax = v2390;

    // 0x1411241b4: mov rcx, qword ptr [r11 + 0xe8]
    rcx = v2051;

    // 0x1411241c2: mov rcx, qword ptr [r11 + 0xf8]
    rcx = v2053;

    // 0x1411241d0: mov r9, qword ptr [r11 + 0x100]
    r9 = v2055;

    // 0x1411241de: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x1411241ec: mov rcx, qword ptr [r11 + 0x150]
    rcx = v2403;

    // 0x1411241fa: mov rcx, qword ptr [r11 + 0x158]
    rcx = v2059;

    // 0x141124208: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x141124237: imul rbx, rcx
    rbx = v3833;

    // 0x141124248: mov r10, rsi
    r10 = v2794;

    // 0x14112424b: xor r10, r9
    r10 = v3855;

    // 0x141124252: mov rcx, r10
    rcx = v3866;

    // 0x141124259: mov rdx, r10
    rdx = v3866;

    // 0x141124277: mov r10, rsi
    r10 = v2794;

    // 0x14112427a: xor r10, r9
    r10 = v3914;

    // 0x141124281: mov rcx, r10
    rcx = v3925;

    // 0x141124288: mov rax, r10
    rax = v3925;

    // 0x1411242b3: mov r10, rsi
    r10 = v2794;

    // 0x1411242b6: xor r10, rdx
    r10 = v3981;

    // 0x1411242bd: mov rcx, r10
    rcx = v3992;

    // 0x1411242c4: mov rbx, r10
    rbx = v3992;

    // 0x1411242ec: mov r10, rsi
    r10 = v2794;

    // 0x1411242f2: mov rdx, r8
    rdx = v3580;

    // 0x1411242f5: sub rdx, rsi
    rdx = v4069;

    // 0x1411242fa: or rcx, r9
    rcx = v3974;

    // 0x14112430a: mov r11, rsi
    r11 = v2794;

    // 0x14112430d: xor r11, r9
    r11 = v4095;

    // 0x141124314: mov rcx, r11
    rcx = v4106;

    // 0x14112431b: mov r15, r11
    r15 = v4106;

    // 0x141124346: mov rcx, qword ptr [rcx + rdi]
    rcx = v3736;

    // 0x14112435b: imul rdx, rax
    rdx = v4071;

    // 0x14112435f: mov r11, rax
    r11 = v4182;

    // 0x141124365: imul rdx, r14
    rdx = v4195;

    // 0x14112437c: mov rdi, rsi
    rdi = v2794;

    // 0x1411243a3: or rdi, r9
    rdi = v4248;

    // 0x1411243a6: mov rbx, r8
    rbx = v3580;

    // 0x1411243a9: mov rdx, r8
    rdx = v3580;

    // 0x1411243b2: imul rdx, r11
    rdx = v4296;

    // 0x1411243b6: mov rsi, r11
    rsi = v4193;

    // 0x1411243bc: imul rdx, r14
    rdx = v4318;

    // 0x1411243c4: mov r11, r12
    r11 = v3823;

    // 0x1411243d4: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3697;

    // 0x1411243de: mov rcx, rbx
    rcx = v4350;

    // 0x1411243f1: mov rcx, r12
    rcx = v4348;

    // 0x141124407: mov r15, qword ptr [rbp - 0x48]
    r15 = v3562;

    // 0x14112440b: imul r9, r15
    r9 = v4370;

    // 0x14112441f: mov r9, rbx
    r9 = v4350;

    // 0x141124432: imul r10, rsi
    r10 = v4441;

    // 0x14112443c: mov r8, qword ptr [rbp - 0x10]
    r8 = v3179;

    // 0x141124440: imul rdx, r8
    rdx = v4412;

    // 0x14112446c: mov rdi, rbx
    rdi = v4350;

    // 0x14112448f: imul r10, r15
    r10 = v4528;

    // 0x1411244b6: mov rax, rsi
    rax = v4316;

    // 0x1411244bd: imul rdx, rsi
    rdx = v4585;

    // 0x1411244c4: imul rdi, r8
    rdi = v4558;

    // 0x1411244e8: mov r9, qword ptr [rbp - 0x70]
    r9 = v2809;

    // 0x1411244ec: mov rdi, r9
    rdi = v4665;

    // 0x14112450c: mov r10, r9
    r10 = v4665;

    // 0x14112451f: imul rsi, qword ptr [rbp - 0x40]
    rsi = v4679;

    // 0x141124527: imul rbx, r15
    rbx = v4708;

    // 0x14112455b: imul r10, rax
    r10 = v4777;

    // 0x141124569: sub rdi, rcx
    rdi = v4797;

    // 0x14112457d: add rsi, rcx
    rsi = v4827;

    // 0x141124584: add rsi, rax
    rsi = v4835;

    // 0x1411245b1: imul rdi, r8
    rdi = v4883;

    // 0x1411245f3: imul r10, r14
    r10 = v4922;

    // 0x141124608: mov r10, qword ptr [rbp - 0x20]
    r10 = v2794;

    // 0x14112460c: xor r10, rdi
    r10 = v4983;

    // 0x141124613: mov rcx, r10
    rcx = v4994;

    // 0x14112461a: mov r9, r10
    r9 = v4994;

    // 0x141124641: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3671;

    // 0x141124645: mov r10, rdx
    r10 = v5056;

    // 0x14112464f: mov rcx, r10
    rcx = v5067;

    // 0x141124656: mov r8, r10
    r8 = v5067;

    // 0x14112466a: mov r15, rdx
    r15 = v5056;

    // 0x14112466d: mov r14, rdx
    r14 = v5056;

    // 0x141124677: mov rcx, r15
    rcx = v5109;

    // 0x14112467e: mov rdx, r15
    rdx = v5109;

    // 0x1411246b0: mov r8, r14
    r8 = v5100;

    // 0x1411246ba: mov rcx, r8
    rcx = v5187;

    // 0x1411246c1: mov rbx, r8
    rbx = v5187;

    // 0x1411246f7: mov rbx, rdi
    rbx = v5256;

    // 0x14112470e: imul r8, qword ptr [rbp - 0x78]
    r8 = t1;

    // 0x141124713: sub r8, rdi
    r8 = t2;

    // 0x141124720: add r8, rdi
    r8 = t3;

    // 0x141124723: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3126;

    // 0x141124727: imul r8, rdi
    r8 = v5311;

    // 0x141124732: sub rbx, r8
    rbx = t4;

    // 0x14112473c: add r11, rbx
    r11 = v5336;

    // 0x141124750: imul r8, rdi
    r8 = v5376;

    // 0x141124766: mov r10, r14
    r10 = v5100;

    // 0x141124770: mov rcx, r10
    rcx = v5415;

    // 0x141124777: mov r15, r10
    r15 = v5415;

    // 0x1411247ab: mov rdi, rcx
    rdi = v5492;

    // 0x1411247b8: mov rsi, r14
    rsi = v5100;

    // 0x1411247c2: mov rcx, rsi
    rcx = v5507;

    // 0x1411247c9: mov r10, rsi
    r10 = v5507;

    // 0x1411247d3: mov rcx, rdi
    rcx = v5494;

    // 0x141124804: mov r9, qword ptr [rbp - 0x20]
    r9 = v2794;

    // 0x141124808: mov rdx, r9
    rdx = v5598;

    // 0x14112480b: xor rdx, rax
    rdx = v5596;

    // 0x141124812: mov rcx, rdx
    rcx = v5609;

    // 0x141124819: mov r10, rdx
    r10 = v5609;

    // 0x141124823: add rdi, r8
    rdi = v5384;

    // 0x141124837: mov rsi, r9
    rsi = v5598;

    // 0x14112483a: mov r14, r9
    r14 = v5598;

    // 0x14112483d: xor rsi, rax
    rsi = v5657;

    // 0x141124844: mov rcx, rsi
    rcx = v5670;

    // 0x14112484b: mov rdx, rsi
    rdx = v5670;

    // 0x14112485f: mov r11, qword ptr [rbp - 0x10]
    r11 = v3179;

    // 0x141124877: imul r8, rax
    r8 = v5734;

    // 0x14112489b: mov r10, r9
    r10 = v5598;

    // 0x14112489e: xor r10, rax
    r10 = v5772;

    // 0x1411248a5: mov rcx, r10
    rcx = v5783;

    // 0x1411248ac: mov rbx, r10
    rbx = v5783;

    // 0x1411248df: mov rbx, r9
    rbx = v5598;

    // 0x1411248e2: xor rbx, r10
    rbx = v5856;

    // 0x1411248e9: mov rcx, rbx
    rcx = v5867;

    // 0x1411248f0: mov r15, rbx
    r15 = v5867;

    // 0x14112491d: mov r9, rcx
    r9 = v5935;

    // 0x141124931: mov rsi, r14
    rsi = v5661;

    // 0x141124934: xor rsi, rax
    rsi = v5955;

    // 0x14112493b: mov rcx, rsi
    rcx = v5966;

    // 0x141124942: mov r10, rsi
    r10 = v5966;

    // 0x14112495d: mov rax, r10
    rax = v6006;

    // 0x14112497d: mov rdx, r14
    rdx = v5661;

    // 0x141124980: xor rdx, rax
    rdx = v6052;

    // 0x141124987: mov rcx, rdx
    rcx = v6063;

    // 0x14112498e: mov r10, rdx
    r10 = v6063;

    // 0x141124998: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3562;

    // 0x1411249b9: mov rax, r10
    rax = v6123;

    // 0x1411249c2: sub rax, rsi
    rax = v6155;

    // 0x1411249d2: imul r14, rcx
    r14 = v6173;

    // 0x1411249d6: lea r10, [r8 + rsi]
    r10 = v5742;

    // 0x1411249eb: mov r13, r12
    r13 = v4505;

    // 0x1411249ee: xor r13, r15
    r13 = v6197;

    // 0x1411249f5: mov rcx, r13
    rcx = v6208;

    // 0x1411249fc: mov rax, r13
    rax = v6208;

    // 0x141124a24: mov r13, r12
    r13 = v4505;

    // 0x141124a27: xor r13, r15
    r13 = v6258;

    // 0x141124a2e: mov rcx, r13
    rcx = v6269;

    // 0x141124a35: mov rbx, r13
    rbx = v6269;

    // 0x141124a60: mov r9, r12
    r9 = v4505;

    // 0x141124a63: xor r9, r15
    r9 = v6325;

    // 0x141124a6a: mov rcx, r9
    rcx = v6336;

    // 0x141124a71: mov rax, r9
    rax = v6336;

    // 0x141124a8f: mov r11, r12
    r11 = v4505;

    // 0x141124a92: xor r11, r9
    r11 = v6383;

    // 0x141124a99: mov rcx, r11
    rcx = v6394;

    // 0x141124aa0: mov r15, r11
    r15 = v6394;

    // 0x141124ad1: mov r11, qword ptr [rbp - 0x88]
    r11 = v3619;

    // 0x141124adb: mov r15, qword ptr [rbp - 0x80]
    r15 = v2796;

    // 0x141124aea: imul rdx, r9
    rdx = v6239;

    // 0x141124b09: mov r13, qword ptr [rbp - 0x20]
    r13 = v2794;

    // 0x141124b0d: mov r9, r13
    r9 = v6523;

    // 0x141124b10: xor r9, rax
    r9 = v6521;

    // 0x141124b17: mov rcx, r9
    rcx = v6534;

    // 0x141124b1e: mov r11, r9
    r11 = v6534;

    // 0x141124b3d: mov rax, r11
    rax = v6574;

    // 0x141124b46: sub rax, rsi
    rax = v6602;

    // 0x141124b79: imul rcx, rbx
    rcx = v6636;

    // 0x141124b91: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3645;

    // 0x141124b98: imul rax, r8
    rax = t5;

    // 0x141124b9c: sub rax, r13
    rax = v6713;

    // 0x141124b9f: mov r11, qword ptr [rbp - 0x40]
    r11 = v3126;

    // 0x141124ba3: imul rax, r11
    rax = v6717;

    // 0x141124ba7: add rax, r13
    rax = v6727;

    // 0x141124baa: sub r8, rax
    r8 = t6;

    // 0x141124bad: mov r10, qword ptr [rbp - 0x58]
    r10 = v5538;

    // 0x141124bb1: mov rsi, r10
    rsi = v6747;

    // 0x141124bc1: mov rdx, r12
    rdx = v4505;

    // 0x141124bc7: add rax, rsi
    rax = v6731;

    // 0x141124bca: sub rdx, rax
    rdx = t7;

    // 0x141124bcd: mov r9, qword ptr [rbp - 0x28]
    r9 = v5714;

    // 0x141124bd1: imul rdx, r9
    rdx = v6789;

    // 0x141124bd5: add rsi, rdx
    rsi = v6799;

    // 0x141124bd8: sub r8, rsi
    r8 = t8;

    // 0x141124bdb: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5935;

    // 0x141124be2: or rsi, qword ptr [rbp - 0x48]
    rsi = v6094;

    // 0x141124bea: imul rsi, r8
    rsi = v6811;

    // 0x141124bf7: mov rdi, r12
    rdi = v4505;

    // 0x141124bfd: sub rdi, rax
    rdi = t7;

    // 0x141124c00: sub rdi, rsi
    rdi = t9;

    // 0x141124c03: sub rdi, rdx
    rdi = t10;

    // 0x141124c06: add rdx, rax
    rdx = t11;

    // 0x141124c09: mov rax, r8
    rax = v6811;

    // 0x141124c0f: add rdx, rsi
    rdx = t12;

    // 0x141124c12: mov r15, qword ptr [rbp - 0x38]
    r15 = v6479;

    // 0x141124c16: imul rdi, r15
    rdi = v6885;

    // 0x141124c1a: sub rax, rdi
    rax = t13;

    // 0x141124c1d: add rdx, rdi
    rdx = t14;

    // 0x141124c20: imul rax, rbx
    rax = v6925;

    // 0x141124c24: add rdx, rax
    rdx = t15;

    // 0x141124c27: mov rax, qword ptr [rbp - 0xb8]
    rax = v3512;

    // 0x141124c35: mov r14, rax
    r14 = v6953;

    // 0x141124c38: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3671;

    // 0x141124c3c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3658;

    // 0x141124c43: sub rdx, rdi
    rdx = t16;

    // 0x141124c46: mov rax, r11
    rax = v6725;

    // 0x141124c49: or rax, r10
    rax = v6991;

    // 0x141124c53: imul rax, rdx
    rax = v6983;

    // 0x141124c57: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3762;

    // 0x141124c5e: sub rsi, rdi
    rsi = t17;

    // 0x141124c61: sub rsi, rax
    rsi = t18;

    // 0x141124c64: sub rdx, rax
    rdx = t19;

    // 0x141124c67: add rax, rdi
    rax = t20;

    // 0x141124c6a: mov rcx, rsi
    rcx = v7025;

    // 0x141124c6d: imul rcx, r9
    rcx = v7049;

    // 0x141124c71: add rax, rcx
    rax = t21;

    // 0x141124c74: sub rdx, rcx
    rdx = t22;

    // 0x141124c77: sub rsi, rcx
    rsi = t23;

    // 0x141124c7a: mov rcx, rdx
    rcx = v7063;

    // 0x141124c7d: mov r8, qword ptr [rbp - 0x10]
    r8 = v6821;

    // 0x141124c81: imul rcx, r8
    rcx = v7079;

    // 0x141124c85: add rax, rcx
    rax = t24;

    // 0x141124c88: sub rsi, rcx
    rsi = t25;

    // 0x141124c8b: sub rdx, rcx
    rdx = t26;

    // 0x141124c8e: imul rsi, r15
    rsi = v7095;

    // 0x141124c92: mov r9, r15
    r9 = v6919;

    // 0x141124c95: add rax, rsi
    rax = t27;

    // 0x141124c98: mov rcx, rdx
    rcx = v7103;

    // 0x141124c9b: sub rcx, rsi
    rcx = t28;

    // 0x141124c9e: imul rcx, rbx
    rcx = v7127;

    // 0x141124ca2: add rcx, rax
    rcx = t29;

    // 0x141124ca9: sub rdi, r13
    rdi = v6979;

    // 0x141124cac: mov rax, qword ptr [rbp - 0x80]
    rax = v2796;

    // 0x141124cc0: or rcx, r8
    rcx = v7081;

    // 0x141124cc3: mov r15, rcx
    r15 = v7195;

    // 0x141124cc9: mov rsi, rbx
    rsi = v6514;

    // 0x141124cd3: imul rsi, rdi
    rsi = v7158;

    // 0x141124cd7: add rsi, r13
    rsi = v7231;

    // 0x141124ce1: mov rax, qword ptr [rbp - 0x108]
    rax = v3684;

    // 0x141124ce8: sub rax, r13
    rax = v7261;

    // 0x141124cf1: or rdx, rbx
    rdx = v6514;

    // 0x141124cf4: imul rdx, rax
    rdx = v7263;

    // 0x141124cf8: mov rdi, r12
    rdi = v4505;

    // 0x141124cfb: mov rax, qword ptr [rbp - 0x110]
    rax = v3775;

    // 0x141124d02: or rdi, rax
    rdi = v7293;

    // 0x141124d05: lea r8, [r12 + rax]
    r8 = v7293;

    // 0x141124d09: mov rsi, r8
    rsi = v7302;

    // 0x141124d0c: sub rsi, rdi
    rsi = t30;

    // 0x141124d0f: add rdx, r13
    rdx = v7287;

    // 0x141124d1c: mov r9, rax
    r9 = v7293;

    // 0x141124d1f: and r9, rdi
    r9 = t31;

    // 0x141124d22: mov r11, r8
    r11 = v7302;

    // 0x141124d25: and r11, rdi
    r11 = t32;

    // 0x141124d28: mov rbx, rax
    rbx = v7293;

    // 0x141124d2b: shr rbx, 0x22
    rbx = t33;

    // 0x141124d2f: mov r10, r12
    r10 = v4505;

    // 0x141124d39: or r14d, ebx
    r14 = t34;

    // 0x141124d3f: adc r10d, ebx
    r10 = t35;

    // 0x141124d42: and rdi, rsi
    rdi = t36;

    // 0x141124d48: sbb r10d, r14d
    r10 = t37;

    // 0x141124d4b: shl r10, 0x22
    r10 = t38;

    // 0x141124d4f: or r10, rdi
    r10 = t39;

    // 0x141124d52: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3710;

    // 0x141124d59: sub r9, r10
    r9 = t40;

    // 0x141124d5c: imul rcx, r9
    rcx = v7427;

    // 0x141124d60: mov rdi, rax
    rdi = v7293;

    // 0x141124d6d: and rdi, r11
    rdi = t41;

    // 0x141124d70: and r8, r11
    r8 = t42;

    // 0x141124d73: shr rax, 0x2a
    rax = t43;

    // 0x141124d7e: or ebx, eax
    rbx = t44;

    // 0x141124d83: adc r12d, eax
    r12 = t45;

    // 0x141124d86: and rsi, r11
    rsi = t46;

    // 0x141124d8c: sbb r12d, ebx
    r12 = t47;

    // 0x141124d8f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3512;

    // 0x141124d9a: shl r12, 0x2a
    r12 = t48;

    // 0x141124d9e: or r12, rsi
    r12 = t49;

    // 0x141124da1: sub r12, r10
    r12 = t50;

    // 0x141124da4: lea rdx, [rcx + r10]
    rdx = t51;

    // 0x141124da8: sub r12, rcx
    r12 = t52;

    // 0x141124dab: mov rsi, r9
    rsi = v7427;

    // 0x141124db1: mov r11, qword ptr [rbp - 0x38]
    r11 = v6479;

    // 0x141124db5: imul r12, r11
    r12 = v7559;

    // 0x141124db9: add rdx, r12
    rdx = t53;

    // 0x141124dbc: sub rsi, r12
    rsi = t54;

    // 0x141124dbf: mov r9, qword ptr [rbp - 0x50]
    r9 = v6514;

    // 0x141124dc3: imul rsi, r9
    rsi = v7591;

    // 0x141124dc7: add rsi, rdx
    rsi = t55;

    // 0x141124dec: lea rsi, [rdx + r13]
    rsi = v7635;

    // 0x141124df0: imul rsi, r15
    rsi = v7643;

    // 0x141124e02: add rax, rdx
    rax = v7635;

    // 0x141124e1c: add rdx, rax
    rdx = v7689;

    // 0x141124e29: mov rdi, r13
    rdi = v6523;

    // 0x141124e2c: xor rdi, rsi
    rdi = v7701;

    // 0x141124e33: mov rcx, rdi
    rcx = v7712;

    // 0x141124e3a: mov rax, rdi
    rax = v7712;

    // 0x141124e52: mov rdx, r13
    rdx = v6523;

    // 0x141124e5f: xor rdx, rsi
    rdx = v7765;

    // 0x141124e66: mov rcx, rdx
    rcx = v7774;

    // 0x141124e6d: mov rdi, rdx
    rdi = v7774;

    // 0x141124eba: mov rdx, r13
    rdx = v6523;

    // 0x141124ec7: xor rdx, rax
    rdx = v7866;

    // 0x141124ece: mov rcx, rdx
    rcx = v7875;

    // 0x141124ed5: mov rsi, rdx
    rsi = v7875;

    // 0x141124ee4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3736;

    // 0x141124eeb: sub rcx, r13
    rcx = v7915;

    // 0x141124eee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6821;

    // 0x141124ef9: mov r15, qword ptr [rbp - 0x58]
    r15 = v5538;

    // 0x141124efd: mov r12, r15
    r12 = v7945;

    // 0x141124f00: or r12, qword ptr [rbp - 0x28]
    r12 = v5714;

    // 0x141124f04: mov r8, qword ptr [rbp - 0x40]
    r8 = v3126;

    // 0x141124f08: or r12, r8
    r12 = v7949;

    // 0x141124f11: imul r12, rcx
    r12 = v7917;

    // 0x141124f15: add r12, r13
    r12 = v7979;

    // 0x141124f18: mov rdx, r13
    rdx = v6523;

    // 0x141124f25: xor rdx, rsi
    rdx = v7993;

    // 0x141124f2c: mov rcx, rdx
    rcx = v8002;

    // 0x141124f33: mov rdi, rdx
    rdi = v8002;

    // 0x141124f44: imul r10, r8
    r10 = v7846;

    // 0x141124f4c: mov rdi, r8
    rdi = v7956;

    // 0x141124f4f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5276;

    // 0x141124f61: mov rax, qword ptr [rbp - 0xb0]
    rax = v3723;

    // 0x141124f68: lea rbx, [rdx + rax]
    rbx = t56;

    // 0x141124f6c: and rax, 0xffffffffffffff00
    rax = t57;

    // 0x141124f72: mov rcx, rax
    rcx = v8095;

    // 0x141124f79: or rax, rcx
    rax = t58;

    // 0x141124f86: imul r11, rax
    r11 = t59;

    // 0x141124f8d: add r11, rdx
    r11 = t60;

    // 0x141124f90: mov r10, qword ptr [rbp - 0xf8]
    r10 = v5336;

    // 0x141124f97: add r10, qword ptr [rbp - 0x78]
    r10 = t61;

    // 0x141124f9b: mov rax, qword ptr [rbp - 0xd8]
    rax = v6006;

    // 0x141124fb3: mov rcx, r15
    rcx = v7945;

    // 0x141124fc4: lea r15, [r10 + r8]
    r15 = t62;

    // 0x141124fd6: imul rax, rdi
    rax = v8179;

    // 0x141124fef: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5935;

    // 0x141124ffa: sub rax, rdx
    rax = v8181;

    // 0x14112500a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5714;

    // 0x14112500e: imul rdi, rsi
    rdi = v8226;

    // 0x14112502a: mov r13, rdi
    r13 = v8269;

    // 0x141125034: mov rdi, rcx
    rdi = v8210;

    // 0x141125037: or rdi, rsi
    rdi = v8234;

    // 0x141125041: sub rbx, r14
    rbx = v8093;

    // 0x141125044: add rbx, r8
    rbx = t63;

    // 0x141125047: imul rdi, rbx
    rdi = v8314;

    // 0x14112504b: sub r11, r14
    r11 = v8127;

    // 0x14112504e: sub r11, rdi
    r11 = t64;

    // 0x141125051: add r11, r8
    r11 = t65;

    // 0x141125054: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5355;

    // 0x14112505f: sub rcx, r15
    rcx = v8350;

    // 0x141125062: add rcx, r8
    rcx = t66;

    // 0x141125069: imul rcx, rsi
    rcx = v8371;

    // 0x141125071: mov rdx, r10
    rdx = v8137;

    // 0x141125074: sub rdx, r15
    rdx = v8405;

    // 0x141125077: sub rdx, rcx
    rdx = t67;

    // 0x14112507a: add rdx, r8
    rdx = t68;

    // 0x14112507d: mov r8, rdx
    r8 = v8423;

    // 0x141125080: add r9, qword ptr [rbp - 0x68]
    r9 = v5036;

    // 0x141125084: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v6123;

    // 0x14112509b: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6094;

    // 0x14112509f: imul r10, rsi
    r10 = v8453;

    // 0x1411250a3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6574;

    // 0x1411250c1: imul r11, rsi
    r11 = v8342;

    // 0x1411250c5: sub rax, r13
    rax = v8251;

    // 0x1411250d5: imul r15, rsi
    r15 = v8520;

    // 0x1411250e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6479;

    // 0x1411250ed: imul r14, rdx
    r14 = v8542;

    // 0x141125101: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6514;

    // 0x141125109: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6821;

    // 0x14112510d: imul rcx, r8
    rcx = v8431;

    // 0x141125115: mov rax, qword ptr [rbp - 0x18]
    rax = v8371;

    // 0x14112511d: sub rax, rcx
    rax = t69;

    // 0x141125120: imul rax, rdx
    rax = v8619;

    // 0x141125128: sub r8, rcx
    r8 = t70;

    // 0x14112512b: sub r8, rax
    r8 = t71;

    // 0x14112512e: mov rax, rsi
    rax = v8574;

    // 0x141125131: imul r8, rsi
    r8 = v8650;

    // 0x141125135: mov rsi, qword ptr [rbp - 0x68]
    rsi = v8487;

    // 0x141125139: imul rsi, rax
    rsi = v8664;

    // 0x14112513d: imul r13, rax
    r13 = v8566;

    // 0x141125144: sub rbx, rdi
    rbx = t72;

    // 0x141125147: sub rbx, r11
    rbx = t73;

    // 0x14112514a: imul rbx, rax
    rbx = v8689;

    // 0x14112515c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8049;

    // 0x141125163: add rcx, qword ptr [rbp - 0xa0]
    rcx = v8167;

    // 0x14112516a: add rcx, rdi
    rcx = v8322;

    // 0x14112516d: add rcx, r11
    rcx = t74;

    // 0x141125170: add rcx, rbx
    rcx = t75;

    // 0x141125173: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3512;

    // 0x141125196: mov rbx, qword ptr [rbp - 0x128]
    rbx = v3749;

    // 0x14112519d: sub rbx, rcx
    rbx = t76;

    // 0x1411251aa: add rbx, rdi
    rbx = t77;

    // 0x1411251ad: mov r11, qword ptr [rbp - 0x98]
    r11 = v6993;

    // 0x1411251b4: imul r11, rbx
    r11 = v8798;

    // 0x1411251b8: mov r12, qword ptr [rbp - 0x120]
    r12 = v4165;

    // 0x1411251bf: sub r12, r11
    r12 = t78;

    // 0x1411251c2: sub r12, rcx
    r12 = t79;

    // 0x1411251c5: add r12, rdi
    r12 = t80;

    // 0x1411251c8: imul r12, qword ptr [rbp - 0x28]
    r12 = v8830;

    // 0x1411251cd: sub rbx, r11
    rbx = t81;

    // 0x1411251d0: sub rbx, r12
    rbx = t82;

    // 0x1411251d3: imul rbx, qword ptr [rbp - 0x30]
    rbx = v8850;

    // 0x1411251d8: add r11, rcx
    r11 = t83;

    // 0x1411251db: add r11, r12
    r11 = t84;

    // 0x1411251e8: add rcx, r11
    rcx = t85;

    // 0x1411251eb: add rcx, rbx
    rcx = t86;

    // 0x1411251f5: add rax, qword ptr [rbp - 0x118]
    rax = t87;

    // 0x1411251fc: add rax, qword ptr [rbp - 0xa8]
    rax = v8907;

    // 0x141125203: add rax, qword ptr [rbp - 0x20]
    rax = t88;

    // 0x141125207: add rax, qword ptr [rbp - 0x10]
    rax = t89;

    // 0x14112520b: add rax, qword ptr [rbp - 0x18]
    rax = t90;

    // 0x14112520f: add rax, r8
    rax = t91;

    // 0x141125244: imul rax, qword ptr [rbp - 0x40]
    rax = v9011;

    // 0x141125250: add rax, qword ptr [rbp - 0x78]
    rax = v9017;

    // 0x141125258: add rax, qword ptr [rbp - 0xb0]
    rax = v9033;

    // 0x14112527c: mov r12, rdx
    r12 = v8753;

    // 0x141125286: pop rbp
    rbp = v2057;

    // 0x141888bf0: mov rbp, rsp
    rbp = v9106;

    // 0x141888bfa: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141888c02: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8992;

    // 0x141888c4b: mov r15, rsi
    r15 = v9158;

    // 0x141888c7c: lea r13, [rdx + rdi]
    r13 = v9134;

    // 0x141888c80: mov rax, rcx
    rax = v9228;

    // 0x141888c97: mov r14, rsi
    r14 = v9224;

    // 0x141888cad: mov r11, rsi
    r11 = v9281;

    // 0x141888cb0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141888cbf: mov rsi, rax
    rsi = v9285;

    // 0x141888cd8: sub r9, rdi
    r9 = v9325;

    // 0x141888cdb: sub r9, r8
    r9 = v9333;

    // 0x141888cf5: add r13, r8
    r13 = v9359;

    // 0x141888cfc: add r13, rdx
    r13 = v9378;

    // 0x141888d31: lea r9, [rdx + r8]
    r9 = v9411;

    // 0x141888d58: sub rcx, r8
    rcx = v9486;

    // 0x141888d63: sub rcx, rdi
    rcx = v9494;

    // 0x141888d7a: add r9, rdi
    r9 = v9539;

    // 0x141888d7d: add r9, rdx
    r9 = v9547;

    // 0x141888db6: add rsi, rcx
    rsi = v9576;

    // 0x141888dc9: mov rdi, rsi
    rdi = v9625;

    // 0x141888e17: sub rdx, rax
    rdx = v9661;

    // 0x141888e27: add rdi, rax
    rdi = v9669;

    // 0x141888e32: add rdi, rcx
    rdi = v9746;

    // 0x141888e6b: mov r12, qword ptr [r12 + 0xf0]
    r12 = v7693;

    // 0x141888e78: mov rdi, r12
    rdi = v9846;

    // 0x141888e7e: mov rax, r12
    rax = v9846;

    // 0x141888ea2: mov r10, rsi
    r10 = v9905;

    // 0x141888eb0: add r10, r11
    r10 = v9918;

    // 0x141888eba: mov rdx, rcx
    rdx = v9930;

    // 0x141888ec1: add rdx, r10
    rdx = v9922;

    // 0x141888f1f: add rax, rdi
    rax = v10046;

    // 0x141888f26: add rcx, rax
    rcx = v10054;

    // 0x141888f38: add rdi, rsi
    rdi = v10077;

    // 0x141888f3b: add rdi, rcx
    rdi = v10069;

    // 0x141888f3e: mov rax, rdx
    rax = v9999;

    // 0x141888f5a: mov r10, rsi
    r10 = v10156;

    // 0x141888fc4: mov r12, qword ptr [rbp - 0x18]
    r12 = v9130;

    // 0x141888fd1: mov rcx, qword ptr [rbp - 0x90]
    rcx = v9091;

    // 0x141888fd8: mov rdx, qword ptr [rcx]
    rdx = v6690;

    // 0x141888fdf: mov rdx, qword ptr [rcx + 8]
    rdx = v6945;

    // 0x141888fe7: mov rdx, qword ptr [rcx + 0x30]
    rdx = v7139;

    // 0x141888fef: mov edx, dword ptr [rcx + 0x50]
    rdx = t92;

    // 0x141888ff9: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v7605;

    // 0x141889007: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x141889012: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x141889020: mov rcx, qword ptr [rcx + 0x170]
    rcx = v8947;

    // 0x141889038: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9390;

    // 0x141889060: add r14, qword ptr [rbp - 0x68]
    r14 = v9801;

    // 0x141889064: mov rax, qword ptr [rbp - 0x98]
    rax = v9128;

    // 0x141889093: sub rcx, rsi
    rcx = v10601;

    // 0x1418890a3: add rsi, rax
    rsi = v10566;

    // 0x1418890b8: add rdx, rdi
    rdx = v10641;

    // 0x1418890c5: mov rsi, r15
    rsi = v10502;

    // 0x1418890c8: xor rsi, rax
    rsi = v10661;

    // 0x1418890cf: mov rcx, rsi
    rcx = v10672;

    // 0x1418890d6: mov r13, rsi
    r13 = v10672;

    // 0x1418890ed: mov r8, r15
    r8 = v10502;

    // 0x1418890f0: xor r8, rdi
    r8 = v10708;

    // 0x1418890f7: mov rcx, r8
    rcx = v10719;

    // 0x1418890fe: mov rsi, r8
    rsi = v10719;

    // 0x141889120: mov r8, r15
    r8 = v10502;

    // 0x141889123: xor r8, rdi
    r8 = v10770;

    // 0x14188912a: mov rcx, r8
    rcx = v10781;

    // 0x141889131: mov r9, r8
    r9 = v10781;

    // 0x141889169: mov r8, r15
    r8 = v10502;

    // 0x14188916c: xor r8, rsi
    r8 = v10847;

    // 0x141889173: mov rcx, r8
    rcx = v10858;

    // 0x14188917a: mov r9, r8
    r9 = v10858;

    // 0x1418891ae: mov r8, r15
    r8 = v10502;

    // 0x1418891b1: xor r8, rdi
    r8 = v10930;

    // 0x1418891b8: mov rcx, r8
    rcx = v10941;

    // 0x1418891bf: mov r9, r8
    r9 = v10941;

    // 0x1418891ec: mov rax, qword ptr [rbp - 0x40]
    rax = v9555;

    // 0x1418891f8: mov r10, rdi
    r10 = v11011;

    // 0x141889205: mov r9, rax
    r9 = v11009;

    // 0x141889208: xor r9, rdi
    r9 = v11015;

    // 0x14188920f: mov rcx, r9
    rcx = v11026;

    // 0x141889216: mov r8, r9
    r8 = v11026;

    // 0x14188921d: shr r8, cl
    r8 = v11041;

    // 0x141889223: mov rbx, r10
    rbx = v11055;

    // 0x14188923b: mov rdi, rax
    rdi = v11009;

    // 0x14188923e: xor rdi, rsi
    rdi = v11086;

    // 0x141889245: mov rcx, rdi
    rcx = v11097;

    // 0x14188924c: mov r9, rdi
    r9 = v11097;

    // 0x14188926a: mov rdi, rax
    rdi = v11009;

    // 0x14188926d: xor rdi, rsi
    rdi = v11144;

    // 0x141889274: mov rcx, rdi
    rcx = v11155;

    // 0x14188927b: mov r10, rdi
    r10 = v11155;

    // 0x1418892ad: mov r14, r12
    r14 = v10375;

    // 0x1418892b3: mov r10, qword ptr [rbp - 0x20]
    r10 = v9191;

    // 0x1418892c8: sub r13, r11
    r13 = v11248;

    // 0x1418892d9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9886;

    // 0x1418892fc: mov rdi, rax
    rdi = v11009;

    // 0x1418892ff: xor rdi, rsi
    rdi = v11288;

    // 0x141889306: mov rcx, rdi
    rcx = v11310;

    // 0x14188930d: mov r8, rdi
    r8 = v11310;

    // 0x141889314: shr r8, cl
    r8 = v11325;

    // 0x141889321: mov r12, qword ptr [rbp - 0x38]
    r12 = v9769;

    // 0x141889330: mov rsi, r10
    rsi = v11228;

    // 0x141889354: mov r8, rdx
    r8 = v11397;

    // 0x141889365: xor rax, rdx
    rax = v11417;

    // 0x14188936c: mov rcx, rax
    rcx = v11426;

    // 0x141889373: mov rdi, rax
    rdi = v11426;

    // 0x141889387: add r13, r11
    r13 = v11220;

    // 0x14188938a: sub rdi, r13
    rdi = v11466;

    // 0x14188939e: add rdx, r13
    rdx = v11473;

    // 0x1418893ab: mov r8, qword ptr [rbp - 0x88]
    r8 = v9846;

    // 0x1418893b2: mov rdi, r8
    rdi = v11513;

    // 0x1418893b5: xor rdi, rsi
    rdi = v11511;

    // 0x1418893bc: mov rcx, rdi
    rcx = v11524;

    // 0x1418893c3: mov rax, rdi
    rax = v11524;

    // 0x1418893d7: mov r10, r8
    r10 = v11513;

    // 0x1418893da: mov r11, r8
    r11 = v11513;

    // 0x1418893dd: xor r10, r9
    r10 = v11553;

    // 0x1418893e4: mov rcx, r10
    rcx = v11566;

    // 0x1418893eb: mov r8, r10
    r8 = v11566;

    // 0x14188941d: mov rsi, r11
    rsi = v11557;

    // 0x141889420: xor rsi, rax
    rsi = v11633;

    // 0x141889427: mov rcx, rsi
    rcx = v11644;

    // 0x14188942e: mov r9, rsi
    r9 = v11644;

    // 0x141889452: mov r10, qword ptr [rbp - 0x10]
    r10 = v9262;

    // 0x141889463: sub rsi, rdx
    rsi = v11711;

    // 0x141889488: mov rdi, r11
    rdi = v11557;

    // 0x14188948b: xor rdi, rax
    rdi = v11758;

    // 0x141889492: mov rcx, rdi
    rcx = v11769;

    // 0x141889499: mov r9, rdi
    r9 = v11769;

    // 0x1418894c9: mov r10, rax
    r10 = v11850;

    // 0x1418894d6: mov r9, r11
    r9 = v11557;

    // 0x1418894d9: xor r9, rdi
    r9 = v11854;

    // 0x1418894e0: mov rcx, r9
    rcx = v11865;

    // 0x1418894e7: mov rax, r9
    rax = v11865;

    // 0x1418894f7: mov r11, r10
    r11 = v11896;

    // 0x141889508: sub rax, rdx
    rax = v11927;

    // 0x14188950b: sub rax, rsi
    rax = v11934;

    // 0x141889518: mov r10, r15
    r10 = v10502;

    // 0x14188951b: xor r10, rdi
    r10 = v11950;

    // 0x141889522: mov rcx, r10
    rcx = v11961;

    // 0x141889529: mov r8, r10
    r8 = v11961;

    // 0x141889551: mov rdi, r15
    rdi = v10502;

    // 0x141889554: xor rdi, rax
    rdi = v12011;

    // 0x14188955b: mov rcx, rdi
    rcx = v12022;

    // 0x141889562: mov r13, rdi
    r13 = v12022;

    // 0x14188958d: mov r8, r15
    r8 = v10502;

    // 0x141889590: xor r8, rax
    r8 = v12078;

    // 0x141889597: mov rcx, r8
    rcx = v12089;

    // 0x14188959e: mov r10, r8
    r10 = v12089;

    // 0x1418895c3: mov r12, qword ptr [rbp - 0x30]
    r12 = v9283;

    // 0x1418895ca: mov r11, qword ptr [rbp - 0x18]
    r11 = v9130;

    // 0x1418895d5: add r10, rdx
    r10 = v11503;

    // 0x1418895e2: sub rax, r10
    rax = v12172;

    // 0x141889601: mov r8, r15
    r8 = v10502;

    // 0x141889604: xor r8, rdi
    r8 = v12208;

    // 0x14188960b: mov rcx, r8
    rcx = v12219;

    // 0x141889612: mov r14, r8
    r14 = v12219;

    // 0x14188963c: mov r12, rdi
    r12 = v12290;

    // 0x141889649: mov r8, r15
    r8 = v10502;

    // 0x14188964c: xor r8, rdi
    r8 = v12294;

    // 0x141889653: mov rcx, r8
    rcx = v12305;

    // 0x14188965a: mov r14, r8
    r14 = v12305;

    // 0x141889674: sub r14, rdx
    r14 = v12354;

    // 0x141889677: sub r14, rsi
    r14 = v12361;

    // 0x14188967a: sub r14, r9
    r14 = v12369;

    // 0x14188967d: sub r14, rax
    r14 = v12377;

    // 0x14188968d: add r10, qword ptr [rbp - 0x48]
    r10 = v10393;

    // 0x141889691: add r10, rax
    r10 = v12403;

    // 0x1418896a1: mov rdi, rax
    rdi = v12421;

    // 0x1418896b5: mov rsi, r15
    rsi = v10502;

    // 0x1418896c7: mov rax, r15
    rax = v10502;

    // 0x1418896d0: add rdi, rdx
    rdi = v12429;

    // 0x1418896d7: sub rax, rsi
    rax = v12495;

    // 0x1418896da: mov rcx, qword ptr [rbp - 0x38]
    rcx = v11397;

    // 0x1418896de: or rcx, qword ptr [rbp - 0x40]
    rcx = v11230;

    // 0x1418896ed: add rax, rsi
    rax = v12465;

    // 0x1418896f0: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10156;

    // 0x1418896f8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9999;

    // 0x1418896fc: sub rdx, rax
    rdx = v12570;

    // 0x1418896ff: add rdx, rcx
    rdx = v12563;

    // 0x141889702: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11721;

    // 0x14188970a: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10406;

    // 0x14188970e: sub rsi, rax
    rsi = v12594;

    // 0x141889711: sub rsi, rdx
    rsi = v12596;

    // 0x141889714: mov rcx, r15
    rcx = v10502;

    // 0x141889717: sub rcx, rax
    rcx = v12612;

    // 0x14188971a: sub rcx, rdx
    rcx = v12614;

    // 0x14188971d: add rdx, rax
    rdx = v12553;

    // 0x141889720: mov rax, rsi
    rax = v12604;

    // 0x141889723: mov r11, qword ptr [rbp - 0x28]
    r11 = v11896;

    // 0x14188972b: sub rcx, rax
    rcx = v12622;

    // 0x14188972e: add rdx, rax
    rdx = v12642;

    // 0x141889731: or r12, qword ptr [rbp - 0x10]
    r12 = v12182;

    // 0x14188973d: add rdx, rcx
    rdx = v12669;

    // 0x141889744: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10419;

    // 0x141889748: mov rax, rdx
    rax = v12703;

    // 0x14188974b: and rdx, 0xffffffffffffff00
    rdx = t93;

    // 0x141889752: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10459;

    // 0x141889756: sub rdx, rcx
    rdx = t94;

    // 0x141889759: add rdx, qword ptr [rbp - 0xb0]
    rdx = v12716;

    // 0x141889760: sub rax, rcx
    rax = t95;

    // 0x141889763: or r11, rdi
    r11 = v12588;

    // 0x14188976e: add rcx, rax
    rcx = v12714;

    // 0x141889771: sub rdx, rax
    rdx = v12724;

    // 0x141889778: add rdx, rcx
    rdx = v12762;

    // 0x14188977f: mov r10, r15
    r10 = v10502;

    // 0x141889785: mov r11, qword ptr [rbp - 0xd0]
    r11 = v10472;

    // 0x14188978c: or eax, r11d
    rax = t96;

    // 0x14188978f: lea edi, [r15 + r11]
    rdi = t97;

    // 0x141889796: mov r15d, edi
    r15 = t97;

    // 0x1418897a8: mov edx, edi
    rdx = t97;

    // 0x1418897aa: and edx, r14d
    rdx = t98;

    // 0x1418897b3: mov rax, r11
    rax = v12805;

    // 0x1418897b6: shr rax, 0x1d
    rax = t99;

    // 0x1418897ba: mov rbx, r10
    rbx = v12801;

    // 0x1418897c7: lea esi, [rbx + rax]
    rsi = t100;

    // 0x1418897ca: or ebx, eax
    rbx = t101;

    // 0x1418897d1: seta r12b
    r12 = t102;

    // 0x1418897db: seta r13b
    r13 = t103;

    // 0x1418897df: add esi, r12d
    rsi = t104;

    // 0x1418897e2: mov ecx, esi
    rcx = t104;

    // 0x1418897e4: and ecx, r14d
    rcx = t105;

    // 0x1418897e7: sub esi, ebx
    rsi = t106;

    // 0x1418897e9: sub esi, r13d
    rsi = t107;

    // 0x1418897ec: and r14d, esi
    r14 = t108;

    // 0x1418897ef: shl rsi, 0x1d
    rsi = t109;

    // 0x1418897f3: or r8, rsi
    r8 = v12982;

    // 0x1418897f6: mov rdx, r11
    rdx = v12805;

    // 0x1418897f9: shr rdx, 0x3a
    rdx = t110;

    // 0x1418897fd: mov rdi, r10
    rdi = v12801;

    // 0x141889806: or sil, dl
    rsi = t111;

    // 0x14188980c: seta r9b
    r9 = t112;

    // 0x141889810: add eax, r12d
    rax = t113;

    // 0x141889818: sete al
    rax = t114;

    // 0x14188981b: and r12b, al
    r12 = t115;

    // 0x14188981e: or r12b, r9b
    r12 = t116;

    // 0x141889824: seta al
    rax = t117;

    // 0x141889827: add ebx, r13d
    rbx = t118;

    // 0x14188982a: neg ebx
    rbx = t119;

    // 0x141889832: sete cl
    rcx = t120;

    // 0x141889835: add dil, dl
    rdi = t111;

    // 0x141889838: add dil, r12b
    rdi = t121;

    // 0x14188983b: and r13b, cl
    r13 = t122;

    // 0x14188983e: or r13b, al
    r13 = t123;

    // 0x141889841: add r13b, sil
    r13 = t124;

    // 0x141889844: sub dil, r13b
    rdi = t125;

    // 0x141889851: and r13, r8
    r13 = t126;

    // 0x141889854: movzx eax, dil
    rax = t127;

    // 0x141889858: shl rax, 0x3a
    rax = t128;

    // 0x14188985c: or r13, rax
    r13 = t129;

    // 0x141889865: mov edx, r11d
    rdx = t130;

    // 0x141889868: and edx, r14d
    rdx = t131;

    // 0x14188986b: mov ebx, dword ptr [rbp - 0x60]
    rbx = t97;

    // 0x14188986e: and ebx, r14d
    rbx = t132;

    // 0x141889874: mov rax, r11
    rax = v12805;

    // 0x141889877: shr rax, 0x1a
    rax = t133;

    // 0x14188987b: mov r12d, eax
    r12 = t134;

    // 0x14188987e: and r12d, r14d
    r12 = t135;

    // 0x141889881: mov rcx, r10
    rcx = v12801;

    // 0x141889888: lea esi, [rcx + rax]
    rsi = t136;

    // 0x14188988b: or eax, ecx
    rax = t137;

    // 0x141889891: mov edx, ebx
    rdx = t132;

    // 0x14188989c: seta bl
    rbx = t138;

    // 0x14188989f: add esi, edi
    rsi = t136;

    // 0x1418898a1: mov edx, esi
    rdx = t136;

    // 0x1418898a3: and edx, r14d
    rdx = t139;

    // 0x1418898a8: sub esi, ebx
    rsi = t140;

    // 0x1418898aa: and r14d, esi
    r14 = t141;

    // 0x1418898ad: shl rsi, 0x1a
    rsi = t142;

    // 0x1418898b1: or r15, rsi
    r15 = v13324;

    // 0x1418898b4: shr r11, 0x34
    r11 = t143;

    // 0x1418898bf: or r9d, r11d
    r9 = t144;

    // 0x1418898e4: seta cl
    rcx = t145;

    // 0x1418898e7: add eax, ebx
    rax = t146;

    // 0x1418898e9: neg eax
    rax = t147;

    // 0x1418898f2: sete dl
    rdx = t148;

    // 0x1418898f5: and edx, ebx
    rdx = t149;

    // 0x1418898f7: or edx, ecx
    rdx = t150;

    // 0x1418898f9: add edx, r9d
    rdx = t151;

    // 0x1418898fc: add r10d, r11d
    r10 = t152;

    // 0x1418898ff: add r10d, esi
    r10 = t152;

    // 0x141889902: sub r10d, edx
    r10 = t153;

    // 0x14188990f: and r15, rax
    r15 = t154;

    // 0x141889912: shl r10, 0x34
    r10 = t155;

    // 0x141889916: or r15, r10
    r15 = t156;

    // 0x141889919: sub r15, r13
    r15 = t157;

    // 0x14188991c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v12531;

    // 0x141889927: add r15, r13
    r15 = v13168;

    // 0x14188992a: mov rax, qword ptr [rbp - 0xd8]
    rax = v10446;

    // 0x141889931: sub rax, r15
    rax = t158;

    // 0x141889939: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10433;

    // 0x141889940: sub r8, r15
    r8 = t159;

    // 0x141889943: add r15, rax
    r15 = v13556;

    // 0x141889946: sub r8, rax
    r8 = v13580;

    // 0x141889949: mov r9, qword ptr [rbp - 0x58]
    r9 = v12662;

    // 0x141889951: add r8, r15
    r8 = v13588;

    // 0x14188995e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v9846;

    // 0x14188997b: mov rsi, rdx
    rsi = v13626;

    // 0x14188997e: add rcx, rax
    rcx = v13622;

    // 0x141889999: mov rsi, rdi
    rsi = v13620;

    // 0x1418899a0: add rsi, qword ptr [rbp - 0x70]
    rsi = v10538;

    // 0x1418899ab: add rsi, rdx
    rsi = v13660;

    // 0x1418899ae: add rax, rdx
    rax = v13648;

    // 0x1418899b1: mov r10, qword ptr [rbp - 0x20]
    r10 = v11721;

    // 0x1418899b9: add rcx, rsi
    rcx = v13697;

    // 0x1418899bc: sub rax, rsi
    rax = v13687;

    // 0x1418899bf: mov rdx, r9
    rdx = v13604;

    // 0x1418899c2: mov r14, r9
    r14 = v13604;

    // 0x1418899c5: mov r9, qword ptr [rbp - 0x28]
    r9 = v11896;

    // 0x1418899c9: or rdx, r9
    rdx = v13721;

    // 0x1418899d0: add rax, rcx
    rax = v13701;

    // 0x1418899d8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10485;

    // 0x1418899df: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v11009;

    // 0x1418899e6: sub rsi, rdx
    rsi = t160;

    // 0x1418899ee: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v11832;

    // 0x1418899fc: mov r12, qword ptr [rbp - 0x90]
    r12 = v9091;

    // 0x141889a03: mov r11, qword ptr [rbp - 0x18]
    r11 = v12502;

    // 0x141889a0b: mov rdi, qword ptr [rbp - 0x80]
    rdi = v12684;

    // 0x141889a14: mov rdi, qword ptr [rbp - 0x78]
    rdi = v12782;

    // 0x141889a37: or rax, r14
    rax = v13855;

    // 0x141889a3a: imul rax, rsi
    rax = v13750;

    // 0x141889a3e: add rax, rdx
    rax = t161;

    // 0x141889a53: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11055;

    // 0x141889a73: add rcx, rdx
    rcx = v13901;

    // 0x141889a7b: sub rdx, rcx
    rdx = v13897;

    // 0x141889a88: add rsi, rdx
    rsi = v13923;

    // 0x141889a90: sub rdx, rsi
    rdx = v13915;

    // 0x141889a9d: add rdi, rdx
    rdi = v13945;

    // 0x141889aa4: sub rdx, rdi
    rdx = v13937;

    // 0x141889ab1: add r8, rdx
    r8 = v13967;

    // 0x141889ab8: sub rdx, r8
    rdx = v13959;

    // 0x141889ac5: add r9, rdx
    r9 = v13989;

    // 0x141889acd: sub rdx, r9
    rdx = v13981;

    // 0x141889ada: add r10, rdx
    r10 = v14011;

    // 0x141889ae2: add rax, qword ptr [rbp - 0x98]
    rax = v9128;

    // 0x141889ae9: add rax, rcx
    rax = v14025;

    // 0x141889aec: add rax, rsi
    rax = v14033;

    // 0x141889aef: add rax, rdi
    rax = v14041;

    // 0x141889af2: add rax, r8
    rax = v14049;

    // 0x141889af5: add rax, r9
    rax = v14057;

    // 0x141889af8: add rax, r10
    rax = v14065;

    // 0x141889b12: pop rbp
    rbp = v9101;

    // 0x1403c99ee: mov rsp, r12
    rsp = v13776;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13791;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13804;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7235;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7314;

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
    r9 = v13610;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13734;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8745;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7983;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8888;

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
    rdx = v13868;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14131;

    // 0x14014ff7b: mov rax, rcx
    rax = v14125;

    // 0x14014ff88: mov r10, rsi
    r10 = v14259;

    // 0x14014ff8b: imul r10, r8
    r10 = t162;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14267;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t163;

    // 0x14014ff96: mov rcx, r10
    rcx = v14267;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t164;

    // 0x14014ff9d: shr rbx, cl
    rbx = t165;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14181;

    // 0x14014ffa3: xor rbx, r10
    rbx = t166;

    // 0x14014ffa6: imul rbx, r8
    rbx = t167;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t168;

    // 0x14014ffb1: or rax, r9
    rax = v14155;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t169;

    // 0x14014ffc9: neg rcx
    rcx = t170;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t171;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t172;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t173;

    // 0x14014fff8: imul rdx, rbx
    rdx = t174;

    // 0x140150003: sub r9, rdx
    r9 = t175;

    // 0x140150006: mov rdx, rax
    rdx = v14323;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t176;
    *(uint8_t*)0x7fff001fee4e = t177;
    *(uint8_t*)0x7fff001fee4d = t178;
    *(uint8_t*)0x7fff001fee4c = t179;
    *(uint8_t*)0x7fff001fee4b = t180;
    *(uint8_t*)0x7fff001fee4a = t181;
    *(uint8_t*)0x7fff001fee49 = t182;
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
    *(uint8_t*)0x7fff001fee77 = t183;
    *(uint8_t*)0x7fff001fee76 = t184;
    *(uint8_t*)0x7fff001fee75 = t185;
    *(uint8_t*)0x7fff001fee74 = t186;
    *(uint8_t*)0x7fff001fee73 = t187;
    *(uint8_t*)0x7fff001fee72 = t188;
    *(uint8_t*)0x7fff001fee71 = t189;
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
    *(uint8_t*)0x7fff001fee97 = t190;
    *(uint8_t*)0x7fff001fee96 = t191;
    *(uint8_t*)0x7fff001fee95 = t192;
    *(uint8_t*)0x7fff001fee94 = t193;
    *(uint8_t*)0x7fff001fee93 = t194;
    *(uint8_t*)0x7fff001fee92 = t195;
    *(uint8_t*)0x7fff001fee91 = t196;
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
    *(uint8_t*)0x7fff001feecf = t197;
    *(uint8_t*)0x7fff001feece = t198;
    *(uint8_t*)0x7fff001feecd = t199;
    *(uint8_t*)0x7fff001feecc = t200;
    *(uint8_t*)0x7fff001feecb = t201;
    *(uint8_t*)0x7fff001feeca = t202;
    *(uint8_t*)0x7fff001feec9 = t203;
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
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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
    *(uint8_t*)0x7fff001fef2f = t211;
    *(uint8_t*)0x7fff001fef2e = t212;
    *(uint8_t*)0x7fff001fef2d = t213;
    *(uint8_t*)0x7fff001fef2c = t214;
    *(uint8_t*)0x7fff001fef2b = t215;
    *(uint8_t*)0x7fff001fef2a = t216;
    *(uint8_t*)0x7fff001fef29 = t217;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t218;
    *(uint8_t*)0x7fff001fef3e = t219;
    *(uint8_t*)0x7fff001fef3d = t220;
    *(uint8_t*)0x7fff001fef3c = t221;
    *(uint8_t*)0x7fff001fef3b = t222;
    *(uint8_t*)0x7fff001fef3a = t223;
    *(uint8_t*)0x7fff001fef39 = t224;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t225;
    *(uint8_t*)0x7fff001fef46 = t226;
    *(uint8_t*)0x7fff001fef45 = t227;
    *(uint8_t*)0x7fff001fef44 = t228;
    *(uint8_t*)0x7fff001fef43 = t229;
    *(uint8_t*)0x7fff001fef42 = t230;
    *(uint8_t*)0x7fff001fef41 = t231;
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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint8_t*)0x7fff001fef97 = t239;
    *(uint8_t*)0x7fff001fef96 = t240;
    *(uint8_t*)0x7fff001fef95 = t241;
    *(uint8_t*)0x7fff001fef94 = t242;
    *(uint8_t*)0x7fff001fef93 = t243;
    *(uint8_t*)0x7fff001fef92 = t244;
    *(uint8_t*)0x7fff001fef91 = t245;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t246;
    *(uint8_t*)0x7fff001fef9e = t247;
    *(uint8_t*)0x7fff001fef9d = t248;
    *(uint8_t*)0x7fff001fef9c = t249;
    *(uint8_t*)0x7fff001fef9b = t250;
    *(uint8_t*)0x7fff001fef9a = t251;
    *(uint8_t*)0x7fff001fef99 = t252;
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
    *(uint8_t*)0x7fff001fefb7 = t253;
    *(uint8_t*)0x7fff001fefb6 = t254;
    *(uint8_t*)0x7fff001fefb5 = t255;
    *(uint8_t*)0x7fff001fefb4 = t256;
    *(uint8_t*)0x7fff001fefb3 = t257;
    *(uint8_t*)0x7fff001fefb2 = t258;
    *(uint8_t*)0x7fff001fefb1 = t259;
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

    // 0x14044d475: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141d24bbe: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141d24bcf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141123e86: push rbp
    *(uint8_t*)0x7fff001fee37 = t232;
    *(uint8_t*)0x7fff001fee36 = t233;
    *(uint8_t*)0x7fff001fee35 = t234;
    *(uint8_t*)0x7fff001fee34 = t235;
    *(uint8_t*)0x7fff001fee33 = t236;
    *(uint8_t*)0x7fff001fee32 = t237;
    *(uint8_t*)0x7fff001fee31 = t238;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141123ec3: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2809;

    // 0x141123f6b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2938;

    // 0x141123fbd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141123fce: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3126;

    // 0x141123fe0: cmp r13, r9
    *(bytes<0>*)<sym> = 0x6d1312ac832d6e81;

    // 0x141123ff4: cmp r13, r9
    *(bytes<0>*)<sym> = 0x6d1312ac832d6e82;

    // 0x141123ffb: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3179;

    // 0x141124009: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x1411240b7: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3355;

    // 0x141124127: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141124134: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3562;

    // 0x141124151: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x16eab658e658e28f;

    // 0x141124165: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x16eab658e658e290;

    // 0x14112416c: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3512;

    // 0x141124176: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3632;

    // 0x141124181: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t260;
    *(uint8_t*)0x7fff001fed46 = t261;
    *(uint8_t*)0x7fff001fed45 = t262;
    *(uint8_t*)0x7fff001fed44 = t263;
    *(uint8_t*)0x7fff001fed43 = t264;
    *(uint8_t*)0x7fff001fed42 = t265;
    *(uint8_t*)0x7fff001fed41 = t266;
    *(uint64_t*)0x7fff001fed40 = v3645;

    // 0x14112418c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t267;
    *(uint8_t*)0x7fff001fed9e = t268;
    *(uint8_t*)0x7fff001fed9d = t269;
    *(uint8_t*)0x7fff001fed9c = t270;
    *(uint8_t*)0x7fff001fed9b = t271;
    *(uint8_t*)0x7fff001fed9a = t272;
    *(uint8_t*)0x7fff001fed99 = t273;
    *(uint64_t*)0x7fff001fed98 = v3658;

    // 0x141124197: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3671;

    // 0x14112419f: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t274;
    *(uint8_t*)0x7fff001fed2e = t275;
    *(uint8_t*)0x7fff001fed2d = t276;
    *(uint8_t*)0x7fff001fed2c = t277;
    *(uint8_t*)0x7fff001fed2b = t278;
    *(uint8_t*)0x7fff001fed2a = t279;
    *(uint8_t*)0x7fff001fed29 = t280;
    *(uint64_t*)0x7fff001fed28 = v3684;

    // 0x1411241ad: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3697;

    // 0x1411241bb: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t281;
    *(uint8_t*)0x7fff001fed96 = t282;
    *(uint8_t*)0x7fff001fed95 = t283;
    *(uint8_t*)0x7fff001fed94 = t284;
    *(uint8_t*)0x7fff001fed93 = t285;
    *(uint8_t*)0x7fff001fed92 = t286;
    *(uint8_t*)0x7fff001fed91 = t287;
    *(uint64_t*)0x7fff001fed90 = v3710;

    // 0x1411241c9: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t288;
    *(uint8_t*)0x7fff001fed86 = t289;
    *(uint8_t*)0x7fff001fed85 = t290;
    *(uint8_t*)0x7fff001fed84 = t291;
    *(uint8_t*)0x7fff001fed83 = t292;
    *(uint8_t*)0x7fff001fed82 = t293;
    *(uint8_t*)0x7fff001fed81 = t294;
    *(uint64_t*)0x7fff001fed80 = v3723;

    // 0x1411241d7: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t295;
    *(uint8_t*)0x7fff001fed8e = t296;
    *(uint8_t*)0x7fff001fed8d = t297;
    *(uint8_t*)0x7fff001fed8c = t298;
    *(uint8_t*)0x7fff001fed8b = t299;
    *(uint8_t*)0x7fff001fed8a = t300;
    *(uint8_t*)0x7fff001fed89 = t301;
    *(uint64_t*)0x7fff001fed88 = v3736;

    // 0x1411241e5: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t302;
    *(uint8_t*)0x7fff001fed0e = t303;
    *(uint8_t*)0x7fff001fed0d = t304;
    *(uint8_t*)0x7fff001fed0c = t305;
    *(uint8_t*)0x7fff001fed0b = t306;
    *(uint8_t*)0x7fff001fed0a = t307;
    *(uint8_t*)0x7fff001fed09 = t308;
    *(uint64_t*)0x7fff001fed08 = v3749;

    // 0x1411241f3: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t309;
    *(uint8_t*)0x7fff001fed36 = t310;
    *(uint8_t*)0x7fff001fed35 = t311;
    *(uint8_t*)0x7fff001fed34 = t312;
    *(uint8_t*)0x7fff001fed33 = t313;
    *(uint8_t*)0x7fff001fed32 = t314;
    *(uint8_t*)0x7fff001fed31 = t315;
    *(uint64_t*)0x7fff001fed30 = v3762;

    // 0x141124201: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t316;
    *(uint8_t*)0x7fff001fed26 = t317;
    *(uint8_t*)0x7fff001fed25 = t318;
    *(uint8_t*)0x7fff001fed24 = t319;
    *(uint8_t*)0x7fff001fed23 = t320;
    *(uint8_t*)0x7fff001fed22 = t321;
    *(uint8_t*)0x7fff001fed21 = t322;
    *(uint64_t*)0x7fff001fed20 = v3775;

    // 0x14112420f: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t323;
    *(uint8_t*)0x7fff001fedbe = t324;
    *(uint8_t*)0x7fff001fedbd = t325;
    *(uint8_t*)0x7fff001fedbc = t326;
    *(uint8_t*)0x7fff001fedbb = t327;
    *(uint8_t*)0x7fff001fedba = t328;
    *(uint8_t*)0x7fff001fedb9 = t329;
    *(uint64_t*)0x7fff001fedb8 = v3788;

    // 0x14112421d: mov qword ptr [rcx + rdx], r9
    *(uint8_t*)0x7fff001fecff = t295;
    *(uint8_t*)0x7fff001fecfe = t296;
    *(uint8_t*)0x7fff001fecfd = t297;
    *(uint8_t*)0x7fff001fecfc = t298;
    *(uint8_t*)0x7fff001fecfb = t299;
    *(uint8_t*)0x7fff001fecfa = t300;
    *(uint8_t*)0x7fff001fecf9 = t301;
    *(uint64_t*)0x7fff001fecf8 = v3736;

    // 0x1411242d8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3961;

    // 0x141124339: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112434a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t330;
    *(uint8_t*)0x7fff001fed16 = t331;
    *(uint8_t*)0x7fff001fed15 = t332;
    *(uint8_t*)0x7fff001fed14 = t333;
    *(uint8_t*)0x7fff001fed13 = t334;
    *(uint8_t*)0x7fff001fed12 = t335;
    *(uint8_t*)0x7fff001fed11 = t336;
    *(uint64_t*)0x7fff001fed10 = v4165;

    // 0x141124378: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2794;

    // 0x141124394: cmp r9, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411243c0: mov dword ptr [rdx + r12], ecx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x1411244b9: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4316;

    // 0x1411245ec: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v3619;

    // 0x141124633: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v5036;

    // 0x1411246ec: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2796;

    // 0x1411246f3: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v5256;

    // 0x1411246fd: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v5276;

    // 0x14112472b: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t337;
    *(uint8_t*)0x7fff001fed1e = t338;
    *(uint8_t*)0x7fff001fed1d = t339;
    *(uint8_t*)0x7fff001fed1c = t340;
    *(uint8_t*)0x7fff001fed1b = t341;
    *(uint8_t*)0x7fff001fed1a = t342;
    *(uint8_t*)0x7fff001fed19 = t343;
    *(uint64_t*)0x7fff001fed18 = v5321;

    // 0x141124735: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t344;
    *(uint8_t*)0x7fff001fed3e = t345;
    *(uint8_t*)0x7fff001fed3d = t346;
    *(uint8_t*)0x7fff001fed3c = t347;
    *(uint8_t*)0x7fff001fed3b = t348;
    *(uint8_t*)0x7fff001fed3a = t349;
    *(uint8_t*)0x7fff001fed39 = t350;
    *(uint64_t*)0x7fff001fed38 = v5336;

    // 0x14112473f: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t351;
    *(uint8_t*)0x7fff001fee1e = t352;
    *(uint8_t*)0x7fff001fee1d = t353;
    *(uint8_t*)0x7fff001fee1c = t354;
    *(uint8_t*)0x7fff001fee1b = t355;
    *(uint8_t*)0x7fff001fee1a = t356;
    *(uint8_t*)0x7fff001fee19 = t357;
    *(uint64_t*)0x7fff001fee18 = v5355;

    // 0x14112478b: mov qword ptr [rcx + rsi], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v4971;

    // 0x1411247a5: cmp r15, rax
    *(bytes<0>*)<sym> = 0x47510bc7f0cfb0fe;

    // 0x1411247d8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5538;

    // 0x141124866: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5714;

    // 0x14112488a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdd4bda24748c0d36;

    // 0x1411248cf: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfc8fee79afa311b5;

    // 0x14112490e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa0d93e76426635bb;

    // 0x141124920: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v5935;

    // 0x141124956: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v6006;

    // 0x14112499f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6094;

    // 0x1411249ae: mov qword ptr [rbp - 0xe0], r10
    *(uint64_t*)0x7fff001fed50 = v6123;

    // 0x141124ae6: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v6479;

    // 0x141124b36: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6574;

    // 0x141124b80: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v6690;

    // 0x141124be6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6821;

    // 0x141124c2e: mov qword ptr [rax], r14
    *(uint64_t*)0x7fff001fee40 = v6690;

    // 0x141124c31: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
    *(uint64_t*)0x7fff001fee48 = v6945;

    // 0x141124c4c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v6993;

    // 0x141124ca5: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t365;
    *(uint8_t*)0x7fff001fee76 = t366;
    *(uint8_t*)0x7fff001fee75 = t367;
    *(uint8_t*)0x7fff001fee74 = t368;
    *(uint8_t*)0x7fff001fee73 = t369;
    *(uint8_t*)0x7fff001fee72 = t370;
    *(uint8_t*)0x7fff001fee71 = t371;
    *(uint64_t*)0x7fff001fee70 = v7139;

    // 0x141124ccc: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6514;

    // 0x141124cda: mov qword ptr [r14 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7235;

    // 0x141124d39: or r14d, ebx
    *(bytes<0>*)<sym> = t372;

    // 0x141124d3c: cmp r11, r9
    *(bytes<0>*)<sym> = t373;

    // 0x141124d3f: adc r10d, ebx
    *(bytes<0>*)<sym> = t374;

    // 0x141124d45: cmp r11, rdi
    *(bytes<0>*)<sym> = t375;

    // 0x141124d48: sbb r10d, r14d
    *(bytes<0>*)<sym> = t376;

    // 0x141124d7e: or ebx, eax
    *(bytes<0>*)<sym> = t377;

    // 0x141124d80: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141124d83: adc r12d, eax
    *(bytes<0>*)<sym> = t377;

    // 0x141124d89: cmp r8, rsi
    *(bytes<0>*)<sym> = t378;

    // 0x141124d8c: sbb r12d, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x141124d96: mov qword ptr [r8 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t380;
    *(uint8_t*)0x7fff001fee96 = t381;
    *(uint8_t*)0x7fff001fee95 = t382;
    *(uint8_t*)0x7fff001fee94 = t383;
    *(uint8_t*)0x7fff001fee93 = t384;
    *(uint8_t*)0x7fff001fee92 = t385;
    *(uint8_t*)0x7fff001fee91 = t386;
    *(uint64_t*)0x7fff001fee90 = v7314;

    // 0x141124dca: mov qword ptr [r8 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t387;
    *(uint8_t*)0x7fff001fef2e = t388;
    *(uint8_t*)0x7fff001fef2d = t389;
    *(uint8_t*)0x7fff001fef2c = t390;
    *(uint8_t*)0x7fff001fef2b = t391;
    *(uint8_t*)0x7fff001fef2a = t392;
    *(uint8_t*)0x7fff001fef29 = t393;
    *(uint64_t*)0x7fff001fef28 = v7605;

    // 0x141124e44: mov qword ptr [r8 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7693;

    // 0x141124ef5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v7927;

    // 0x141124f48: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v8049;

    // 0x141124feb: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v8195;

    // 0x141125012: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8236;

    // 0x14112502d: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v8269;

    // 0x14112503a: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8167;

    // 0x141125058: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v8175;

    // 0x141125065: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t394;
    *(uint8_t*)0x7fff001fee1e = t395;
    *(uint8_t*)0x7fff001fee1d = t396;
    *(uint8_t*)0x7fff001fee1c = t397;
    *(uint8_t*)0x7fff001fee1b = t398;
    *(uint8_t*)0x7fff001fee1a = t399;
    *(uint8_t*)0x7fff001fee19 = t400;
    *(uint64_t*)0x7fff001fee18 = v8371;

    // 0x14112506d: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t401;
    *(uint8_t*)0x7fff001fee16 = t402;
    *(uint8_t*)0x7fff001fee15 = t403;
    *(uint8_t*)0x7fff001fee14 = t404;
    *(uint8_t*)0x7fff001fee13 = t405;
    *(uint8_t*)0x7fff001fee12 = t406;
    *(uint8_t*)0x7fff001fee11 = t407;
    *(uint64_t*)0x7fff001fee10 = v8390;

    // 0x1411250bd: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8487;

    // 0x141125111: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v8594;

    // 0x141125124: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t415;
    *(uint8_t*)0x7fff001fee1e = t416;
    *(uint8_t*)0x7fff001fee1d = t417;
    *(uint8_t*)0x7fff001fee1c = t418;
    *(uint8_t*)0x7fff001fee1b = t419;
    *(uint8_t*)0x7fff001fee1a = t420;
    *(uint8_t*)0x7fff001fee19 = t421;
    *(uint64_t*)0x7fff001fee18 = v8627;

    // 0x14112517a: mov qword ptr [rdx + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v8745;

    // 0x141125181: mov qword ptr [rdx + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
    *(uint64_t*)0x7fff001fef40 = v7983;

    // 0x1411251ee: mov qword ptr [rdx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
    *(uint64_t*)0x7fff001fef60 = v8888;

    // 0x141125212: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t443;
    *(uint8_t*)0x7fff001fefb6 = t444;
    *(uint8_t*)0x7fff001fefb5 = t445;
    *(uint8_t*)0x7fff001fefb4 = t446;
    *(uint8_t*)0x7fff001fefb3 = t447;
    *(uint8_t*)0x7fff001fefb2 = t448;
    *(uint8_t*)0x7fff001fefb1 = t449;
    *(uint64_t*)0x7fff001fefb0 = v8947;

    // 0x141125233: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8992;

    // 0x141888bef: push rbp
    *(uint8_t*)0x7fff001fee37 = t450;
    *(uint8_t*)0x7fff001fee36 = t451;
    *(uint8_t*)0x7fff001fee35 = t452;
    *(uint8_t*)0x7fff001fee34 = t453;
    *(uint8_t*)0x7fff001fee33 = t454;
    *(uint8_t*)0x7fff001fee32 = t455;
    *(uint8_t*)0x7fff001fee31 = t456;
    *(uint64_t*)0x7fff001fee30 = v9101;

    // 0x141888c23: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc038c20ed96eaf96;

    // 0x141888c58: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x62e23e46a0c048f1;

    // 0x141888c5b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141888c6b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x62e23e46a0c048f2;

    // 0x141888ca6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x17f883eab9540442;

    // 0x141888cb8: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v9091;

    // 0x141888cee: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v9128;

    // 0x141888cff: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v9390;

    // 0x141888d5b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v9262;

    // 0x141888d80: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v9555;

    // 0x141888db2: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v9191;

    // 0x141888e2a: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v9283;

    // 0x141888e35: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v9769;

    // 0x141888e43: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v9130;

    // 0x141888e4a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9801;

    // 0x141888e81: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9846;

    // 0x141888e93: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9886;

    // 0x141888f0a: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141888f47: cmp r11, r10
    *(bytes<0>*)<sym> = v9918;

    // 0x141888f4e: cmp rdx, r10
    *(bytes<0>*)<sym> = v9999;

    // 0x141888f51: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v9999;

    // 0x141888f78: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x22816fbd;

    // 0x141888f92: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v10156;

    // 0x141888fad: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141888fb9: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141888fcf: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x10447195;

    // 0x141888fdb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xc3;
    *(uint8_t*)0x7fff001fedee = 0xb;
    *(uint8_t*)0x7fff001feded = 0xe;
    *(uint8_t*)0x7fff001fedec = 0xaf;
    *(uint8_t*)0x7fff001fedeb = 0xcd;
    *(uint8_t*)0x7fff001fedea = 0x14;
    *(uint8_t*)0x7fff001fede9 = 0x70;
    *(uint64_t*)0x7fff001fede8 = v10393;

    // 0x141888fe3: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t457;
    *(uint8_t*)0x7fff001fede6 = t458;
    *(uint8_t*)0x7fff001fede5 = t459;
    *(uint8_t*)0x7fff001fede4 = t460;
    *(uint8_t*)0x7fff001fede3 = t461;
    *(uint8_t*)0x7fff001fede2 = t462;
    *(uint8_t*)0x7fff001fede1 = t463;
    *(uint64_t*)0x7fff001fede0 = v10406;

    // 0x141888feb: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t464;
    *(uint8_t*)0x7fff001fedbe = t465;
    *(uint8_t*)0x7fff001fedbd = t466;
    *(uint8_t*)0x7fff001fedbc = t467;
    *(uint8_t*)0x7fff001fedbb = t468;
    *(uint8_t*)0x7fff001fedba = t469;
    *(uint8_t*)0x7fff001fedb9 = t470;
    *(uint64_t*)0x7fff001fedb8 = v10419;

    // 0x141888fef: mov edx, dword ptr [rcx + 0x50]
    *(bytes<0>*)<sym> = t471;

    // 0x141888ff2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t472;
    *(uint8_t*)0x7fff001fed56 = t473;
    *(uint8_t*)0x7fff001fed55 = t474;
    *(uint8_t*)0x7fff001fed54 = t475;
    *(uint8_t*)0x7fff001fed53 = t384;
    *(uint8_t*)0x7fff001fed52 = t385;
    *(uint8_t*)0x7fff001fed51 = t386;
    *(uint64_t*)0x7fff001fed50 = v10433;

    // 0x141889000: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t476;
    *(uint8_t*)0x7fff001fed5e = t477;
    *(uint8_t*)0x7fff001fed5d = t478;
    *(uint8_t*)0x7fff001fed5c = t479;
    *(uint8_t*)0x7fff001fed5b = t480;
    *(uint8_t*)0x7fff001fed5a = t481;
    *(uint8_t*)0x7fff001fed59 = t482;
    *(uint64_t*)0x7fff001fed58 = v10446;

    // 0x14188900e: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t483;
    *(uint8_t*)0x7fff001fedd6 = t484;
    *(uint8_t*)0x7fff001fedd5 = t485;
    *(uint8_t*)0x7fff001fedd4 = t486;
    *(uint8_t*)0x7fff001fedd3 = t487;
    *(uint8_t*)0x7fff001fedd2 = t488;
    *(uint8_t*)0x7fff001fedd1 = t489;
    *(uint64_t*)0x7fff001fedd0 = v10459;

    // 0x141889019: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t490;
    *(uint8_t*)0x7fff001fed66 = t491;
    *(uint8_t*)0x7fff001fed65 = t492;
    *(uint8_t*)0x7fff001fed64 = t493;
    *(uint8_t*)0x7fff001fed63 = t494;
    *(uint8_t*)0x7fff001fed62 = t495;
    *(uint8_t*)0x7fff001fed61 = t496;
    *(uint64_t*)0x7fff001fed60 = v10472;

    // 0x141889027: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t497;
    *(uint8_t*)0x7fff001fed4e = t498;
    *(uint8_t*)0x7fff001fed4d = t499;
    *(uint8_t*)0x7fff001fed4c = t500;
    *(uint8_t*)0x7fff001fed4b = t501;
    *(uint8_t*)0x7fff001fed4a = t502;
    *(uint8_t*)0x7fff001fed49 = t503;
    *(uint64_t*)0x7fff001fed48 = v10485;

    // 0x14188905c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x54;
    *(uint8_t*)0x7fff001fedc6 = 0x11;
    *(uint8_t*)0x7fff001fedc5 = 0x1c;
    *(uint8_t*)0x7fff001fedc4 = 0x65;
    *(uint8_t*)0x7fff001fedc3 = 0x62;
    *(uint8_t*)0x7fff001fedc2 = 0x81;
    *(uint8_t*)0x7fff001fedc1 = 0x6f;
    *(uint64_t*)0x7fff001fedc0 = v10538;

    // 0x1418891df: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x92284d800342119;

    // 0x141889226: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11055;

    // 0x1418892ba: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11230;

    // 0x1418892e1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v11273;

    // 0x1418892f5: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11009;

    // 0x141889325: mov qword ptr [rcx + r12], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10653;

    // 0x141889343: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1c8e386c879e70ff;

    // 0x141889357: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11397;

    // 0x141889469: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11721;

    // 0x141889474: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5f;
    *(uint8_t*)0x7fff001fed76 = 0xdf;
    *(uint8_t*)0x7fff001fed75 = 0xb7;
    *(uint8_t*)0x7fff001fed74 = 0xfe;
    *(uint8_t*)0x7fff001fed73 = 0xbf;
    *(uint8_t*)0x7fff001fed72 = 0x7d;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v11738;

    // 0x1418894bf: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xe0;
    *(uint8_t*)0x7fff001fed7e = 0x7;
    *(uint8_t*)0x7fff001fed7d = 0xe8;
    *(uint8_t*)0x7fff001fed7c = 0x9f;
    *(uint8_t*)0x7fff001fed7b = 0x90;
    *(uint8_t*)0x7fff001fed7a = 0x2f;
    *(uint8_t*)0x7fff001fed79 = 0x57;
    *(uint64_t*)0x7fff001fed78 = v11832;

    // 0x1418894fa: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11896;

    // 0x1418895e9: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12182;

    // 0x141889635: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdfc6ec3e3fdfcfdd;

    // 0x1418896a8: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12336;

    // 0x1418896d3: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xc;
    *(uint8_t*)0x7fff001fee1e = 0xdf;
    *(uint8_t*)0x7fff001fee1d = 0xa9;
    *(uint8_t*)0x7fff001fee1c = 0x71;
    *(uint8_t*)0x7fff001fee1b = 0x5e;
    *(uint8_t*)0x7fff001fee1a = 0xf1;
    *(uint8_t*)0x7fff001fee19 = 0x77;
    *(uint64_t*)0x7fff001fee18 = v12502;

    // 0x1418896e2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12531;

    // 0x141889739: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12662;

    // 0x141889740: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12684;

    // 0x141889766: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12740;

    // 0x14188977b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t504;
    *(uint8_t*)0x7fff001fedbe = t505;
    *(uint8_t*)0x7fff001fedbd = t506;
    *(uint8_t*)0x7fff001fedbc = t507;
    *(uint8_t*)0x7fff001fedbb = t508;
    *(uint8_t*)0x7fff001fedba = t509;
    *(uint8_t*)0x7fff001fedb9 = t510;
    *(uint64_t*)0x7fff001fedb8 = v12782;

    // 0x14188978c: or eax, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x14188978f: lea edi, [r15 + r11]
    *(bytes<0>*)<sym> = t511;

    // 0x141889793: mov dword ptr [rbp - 0x60], edi
    *(uint8_t*)0x7fff001fedd3 = t512;
    *(uint8_t*)0x7fff001fedd2 = t513;
    *(uint8_t*)0x7fff001fedd1 = t514;
    *(uint32_t*)0x7fff001fedd0 = v12815;

    // 0x1418897aa: and edx, r14d
    *(bytes<0>*)<sym> = t515;

    // 0x1418897c7: lea esi, [rbx + rax]
    *(bytes<0>*)<sym> = t516;

    // 0x1418897ca: or ebx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1418897cf: cmp ecx, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1418897d8: cmp r8d, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1418897df: add esi, r12d
    *(bytes<0>*)<sym> = t518;

    // 0x1418897e4: and ecx, r14d
    *(bytes<0>*)<sym> = t519;

    // 0x1418897e7: sub esi, ebx
    *(bytes<0>*)<sym> = t520;

    // 0x1418897e9: sub esi, r13d
    *(bytes<0>*)<sym> = t521;

    // 0x1418897ec: and r14d, esi
    *(bytes<0>*)<sym> = t522;

    // 0x141889809: cmp r9d, ecx
    *(bytes<0>*)<sym> = t523;

    // 0x141889810: add eax, r12d
    *(bytes<0>*)<sym> = t524;

    // 0x141889813: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = t525;

    // 0x141889821: cmp r14d, ecx
    *(bytes<0>*)<sym> = t526;

    // 0x141889827: add ebx, r13d
    *(bytes<0>*)<sym> = t527;

    // 0x14188982a: neg ebx
    *(bytes<0>*)<sym> = t528;

    // 0x14188982c: test ebx, 0x1fffffff
    *(bytes<0>*)<sym> = t529;

    // 0x141889854: movzx eax, dil
    *(bytes<0>*)<sym> = t530;
    *(bytes<0>*)<sym> = t531;

    // 0x141889865: mov edx, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x141889868: and edx, r14d
    *(bytes<0>*)<sym> = t532;

    // 0x14188986e: and ebx, r14d
    *(bytes<0>*)<sym> = t533;

    // 0x14188987b: mov r12d, eax
    *(bytes<0>*)<sym> = t534;

    // 0x14188987e: and r12d, r14d
    *(bytes<0>*)<sym> = t535;

    // 0x141889888: lea esi, [rcx + rax]
    *(bytes<0>*)<sym> = t534;

    // 0x14188988b: or eax, ecx
    *(bytes<0>*)<sym> = t534;

    // 0x14188988f: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141889899: cmp r15d, edx
    *(bytes<0>*)<sym> = t536;

    // 0x1418898a3: and edx, r14d
    *(bytes<0>*)<sym> = t537;

    // 0x1418898a8: sub esi, ebx
    *(bytes<0>*)<sym> = t538;

    // 0x1418898aa: and r14d, esi
    *(bytes<0>*)<sym> = t539;

    // 0x1418898bf: or r9d, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x1418898c5: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418898d0: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418898e1: cmp r14d, edx
    *(bytes<0>*)<sym> = t541;

    // 0x1418898e7: add eax, ebx
    *(bytes<0>*)<sym> = t542;

    // 0x1418898e9: neg eax
    *(bytes<0>*)<sym> = t543;

    // 0x1418898ed: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t544;

    // 0x1418898f5: and edx, ebx
    *(bytes<0>*)<sym> = t545;

    // 0x1418898f7: or edx, ecx
    *(bytes<0>*)<sym> = t546;

    // 0x1418898f9: add edx, r9d
    *(bytes<0>*)<sym> = t547;

    // 0x1418898fc: add r10d, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x141889902: sub r10d, edx
    *(bytes<0>*)<sym> = t548;

    // 0x141889a07: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0xc;
    *(uint8_t*)0x7fff001fee46 = 0xdf;
    *(uint8_t*)0x7fff001fee45 = 0xa9;
    *(uint8_t*)0x7fff001fee44 = 0x71;
    *(uint8_t*)0x7fff001fee43 = 0x5e;
    *(uint8_t*)0x7fff001fee42 = 0xf1;
    *(uint8_t*)0x7fff001fee41 = 0x77;
    *(uint64_t*)0x7fff001fee40 = v13778;

    // 0x141889a0f: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13791;

    // 0x141889a18: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t549;
    *(uint8_t*)0x7fff001fee76 = t550;
    *(uint8_t*)0x7fff001fee75 = t551;
    *(uint8_t*)0x7fff001fee74 = t552;
    *(uint8_t*)0x7fff001fee73 = t553;
    *(uint8_t*)0x7fff001fee72 = t554;
    *(uint8_t*)0x7fff001fee71 = t555;
    *(uint64_t*)0x7fff001fee70 = v13804;

    // 0x141889a1d: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t556;
    *(uint8_t*)0x7fff001fef2e = t557;
    *(uint8_t*)0x7fff001fef2d = t558;
    *(uint8_t*)0x7fff001fef2c = t559;
    *(uint8_t*)0x7fff001fef2b = t560;
    *(uint8_t*)0x7fff001fef2a = t561;
    *(uint8_t*)0x7fff001fef29 = t562;
    *(uint64_t*)0x7fff001fef28 = v13610;

    // 0x141889a25: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13734;

    // 0x141889a41: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t563;
    *(uint8_t*)0x7fff001fefb6 = t564;
    *(uint8_t*)0x7fff001fefb5 = t565;
    *(uint8_t*)0x7fff001fefb4 = t566;
    *(uint8_t*)0x7fff001fefb3 = t567;
    *(uint8_t*)0x7fff001fefb2 = t568;
    *(uint8_t*)0x7fff001fefb1 = t569;
    *(uint64_t*)0x7fff001fefb0 = v13868;

    // 0x1403c99f1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x1403c99f6;

    // 0x1403c99fe: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1403c9a02;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t570;
    *(uint8_t*)0x7fff001feff6 = t571;
    *(uint8_t*)0x7fff001feff5 = t572;
    *(uint8_t*)0x7fff001feff4 = t573;
    *(uint8_t*)0x7fff001feff3 = t574;
    *(uint8_t*)0x7fff001feff2 = t575;
    *(uint8_t*)0x7fff001feff1 = t576;
    *(uint64_t*)0x7fff001feff0 = v14137;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t577;
    *(uint8_t*)0x7fff001fefee = t578;
    *(uint8_t*)0x7fff001fefed = t579;
    *(uint8_t*)0x7fff001fefec = t580;
    *(uint8_t*)0x7fff001fefeb = t581;
    *(uint8_t*)0x7fff001fefea = t582;
    *(uint8_t*)0x7fff001fefe9 = t583;
    *(uint64_t*)0x7fff001fefe8 = v14145;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t584;
    *(uint8_t*)0x7fff001fefe6 = t585;
    *(uint8_t*)0x7fff001fefe5 = t586;
    *(uint8_t*)0x7fff001fefe4 = t587;
    *(uint8_t*)0x7fff001fefe3 = t588;
    *(uint8_t*)0x7fff001fefe2 = t589;
    *(uint8_t*)0x7fff001fefe1 = t590;
    *(uint64_t*)0x7fff001fefe0 = v14177;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t591;
    *(uint8_t*)0x7fff001fefde = t592;
    *(uint8_t*)0x7fff001fefdd = t593;
    *(uint8_t*)0x7fff001fefdc = t594;
    *(uint8_t*)0x7fff001fefdb = t595;
    *(uint8_t*)0x7fff001fefda = t596;
    *(uint8_t*)0x7fff001fefd9 = t597;
    *(uint64_t*)0x7fff001fefd8 = v14175;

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
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;
```
