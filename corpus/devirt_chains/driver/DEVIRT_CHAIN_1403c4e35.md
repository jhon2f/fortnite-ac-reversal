# Devirtualized pseudocode — chain driver_1403c4e35

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4e35` |
| seed | `0xd8f34cec90e16a06` |
| insns_emulated | `4000` |
| expected_insns | `2066` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25468` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1927 |
| raw mem_writes | 5443 |
| stmts after lifting | 3780 |
| constant-only writes before fold | 2156 |
| constant-only writes after fold  | 2156 |
| byte-stores coalesced | 174 |
| stmts killed by DCE | 1468 |
| CSE duplicate RHS avoided | 96 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.96 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2546a
```

## CSE common sub-expressions

```
    t1 = zext<?>(v5103)
    t2 = zext<?>(v5108)
    t3 = (v5116 >> 0x1e)
    t4 = concat(0x0, ((v5147 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v5155)
    t6 = (v5164 << 0x1e)
    t7 = (v5109 | v5166)
    t8 = (v5180 >> 0x3c)
    t9 = concat(0x29e19b190f05f0, ((v5205 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v5147 == 1) ? 0x1 : 0x0) & ((v5205 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v5147 == 1) ? 0x1 : 0x0) & ((v5205 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5182)))
   t12 = zext<?>(v5225)
   t13 = (v5226 << 0x3c)
   t14 = (v5173 & v5235)
   t15 = (v5237 | v5228)
   t16 = (v5367 - v5244)
   t17 = (v5374 + v5360)
   t18 = (v5390 + v5244)
   t19 = (v5528 - v5394)
   t20 = -(v7021)
   t21 = (v7031 + v7021)
   t22 = (v7726 ^ v7728)
   t23 = (v7730 * v7728)
   t24 = (v7741 >> 0x3c)
   t25 = (v7750 >> 0x20)
   t26 = (v7752 >> (zext<64>(extract<7:0>(v7743)) & 0x3f))
   t27 = (v7759 ^ v7737)
   t28 = (v7789 * v7728)
   t29 = (v7804 ^ v7802)
   t30 = (v7808 * v7802)
   t31 = (v7819 >> 0x3c)
   t32 = (v7828 >> 0x20)
   t33 = (v7830 >> (zext<64>(extract<7:0>(v7821)) & 0x3f))
   t34 = (v7846 ^ v7844)
   t35 = (v7848 * v7844)
   t36 = (v7859 >> 0x3c)
   t37 = (v7868 >> 0x20)
   t38 = (v7870 >> (zext<64>(extract<7:0>(v7861)) & 0x3f))
   t39 = (v7837 ^ v7815)
   t40 = (v7884 * v7802)
   t41 = (v7877 ^ v7855)
   t42 = (v7895 * v7844)
   t43 = (v7902 ^ v7891)
   t44 = (v7913 ^ v7906)
   t45 = (v7924 ^ v7922)
   t46 = (v7926 * v7922)
   t47 = (v7937 >> 0x3c)
   t48 = (v7946 >> 0x20)
   t49 = (v7948 >> (zext<64>(extract<7:0>(v7939)) & 0x3f))
   t50 = (v7955 ^ v7933)
   t51 = (v7962 * v7922)
   t52 = (v7969 ^ v7891)
   t53 = (v7980 ^ v7973)
   t54 = (v7800 ^ v7891)
   t55 = (v8037 + v8019)
   t56 = (v7982 | v7915)
   t57 = concat(0x0, ((v8059 == 1) ? 0x1 : 0x0))
   t58 = (v8065 ^ v8063)
   t59 = (v8067 * v8063)
   t60 = (v8078 >> 0x3c)
   t61 = (v8087 >> 0x20)
   t62 = (v8089 >> (zext<64>(extract<7:0>(v8080)) & 0x3f))
   t63 = (v8096 ^ v8074)
   t64 = (v8103 * v8063)
   t65 = (v8110 ^ v7891)
   t66 = concat(0x0, ((v8136 == 1) ? 0x1 : 0x0))
   t67 = zext<?>(v8182)
   t68 = (v8039 * v8183)
   t69 = (v8234 - v8230)
   t70 = (v8244 + v8236)
   t71 = (v8497 - v8258)
   t72 = (v8707 - v8258)
   t73 = (v8709 - v8507)
   t74 = (v8725 + v8717)
   t75 = (v8741 - v8739)
   t76 = (v8743 - v8258)
   t77 = (v9169 - v8258)
   t78 = (v9176 - v8507)
   t79 = (v9192 - v8978)
   t80 = (v9208 + v9200)
   t81 = (v8258 + v2792)
   t82 = (v9218 + v8739)
   t83 = (v9226 + v8978)
   t84 = (v9234 + v9246)
   t85 = (v9307 * v9303)
   t86 = (v9313 * v8183)
   t87 = (v9462 - v9325)
   t88 = (v9474 + v9466)
   t89 = (v9507 * v9305)
   t90 = (v9511 - v9325)
   t91 = -(v9325)
   t92 = (v9509 - v9325)
   t93 = (v9563 + v9619)
   t94 = (v9579 - v9619)
   t95 = (v9587 - v9619)
   t96 = (v9623 + v9647)
   t97 = (v9639 - v9647)
   t98 = zext<?>(v9692)
   t99 = zext<?>(v9697)
  t100 = zext<?>(v9707)
  t101 = zext<?>(v9710)
  t102 = zext<?>(v9718)
  t103 = zext<?>(v9727)
  t104 = zext<?>(v9736)
  t105 = zext<?>(v9744)
  t106 = zext<?>(v9753)
  t107 = zext<?>(v9756)
  t108 = zext<?>(v9765)
  t109 = (v9773 >> 0x1e)
  t110 = zext<?>(v9782)
  t111 = zext<?>(v9785)
  t112 = (v9795 >> 0x1d)
  t113 = zext<?>(v9804)
  t114 = concat(0x0, (((~(v9821) & ~(v9825)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v9854)
  t116 = zext<?>(v9865)
  t117 = zext<?>(v9874)
  t118 = (v9875 << 0x1e)
  t119 = (v9766 | v9885)
  t120 = zext<?>(v9899)
  t121 = (v9907 >> 0x3c)
  t122 = (v9690 >> 0x3b)
  t123 = concat(extract<63:8>(v9916), (extract<7:0>(v9916) & 0xc))
  t124 = zext<?>(v9930)
  t125 = concat(extract<63:8>(v9900), (((~(v9940) & ~(v9944)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v9965)
  t127 = zext<?>(v9973)
  t128 = concat(extract<63:8>(v9974), ((v9987 == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, ((((~(v9821) & ~(v9825)) == 1) ? 0x1 : 0x0) & ((v9987 == 1) ? 0x1 : 0x0)))
  t130 = concat(0x0, (((((~(v9821) & ~(v9825)) == 1) ? 0x1 : 0x0) & ((v9987 == 1) ? 0x1 : 0x0)) | (((~(v9940) & ~(v9944)) == 1) ? 0x1 : 0x0)))
  t131 = concat(0x0, ((((((~(v9821) & ~(v9825)) == 1) ? 0x1 : 0x0) & ((v9987 == 1) ? 0x1 : 0x0)) | (((~(v9940) & ~(v9944)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9916) & 0xc)))
  t132 = concat(extract<63:8>(v9909), (extract<7:0>(v9909) + zext<?>(v10014)))
  t133 = concat(extract<63:8>(v9909), ((extract<7:0>(v9909) + zext<?>(v10014)) - ((((((~(v9821) & ~(v9825)) == 1) ? 0x1 : 0x0) & ((v9987 == 1) ? 0x1 : 0x0)) | (((~(v9940) & ~(v9944)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9916) & 0xc))))
  t134 = concat(extract<63:8>(v9909), (((extract<7:0>(v9909) + zext<?>(v10014)) - ((((((~(v9821) & ~(v9825)) == 1) ? 0x1 : 0x0) & ((v9987 == 1) ? 0x1 : 0x0)) | (((~(v9940) & ~(v9944)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9916) & 0xc))) + 0xe))
  t135 = zext<?>(v10045)
  t136 = (v10046 << 0x3c)
  t137 = (v9892 & v10055)
  t138 = (v10057 | v10048)
  t139 = (v9599 | v10073)
  t140 = (v10105 - v10064)
  t141 = (v10087 * v10107)
  t142 = (v9948 - v10064)
  t143 = (v10119 - v10115)
  t144 = (v10157 - v10115)
  t145 = (v10115 + v10064)
  t146 = (v10167 + v10171)
  t147 = (v10159 - v10171)
  t148 = (v10258 * v10239)
  t149 = (v10220 + v10260)
  t150 = -(v10264)
  t151 = (v10274 + v10237)
  t152 = (v10239 - v10260)
  t153 = (v10290 - v10300)
  t154 = (v10300 + v10264)
  t155 = (v10320 + v10312)
  t156 = (v10322 + v10337)
  t157 = (v10371 - v10362)
  t158 = (v10373 + v10381)
  t159 = (v10073 * v10383)
  t160 = (v10362 + v10391)
  t161 = -(v10395)
  t162 = (v10405 + v10381)
  t163 = (v10383 - v10391)
  t164 = (v10421 - v10429)
  t165 = (v10429 + v10395)
  t166 = (v10451 + v10443)
  t167 = (v10453 + v10461)
  t168 = concat(extract<63:8>(v10341), 0x0)
  t169 = (v10071 * v10603)
  t170 = (v10609 * v10605)
  t171 = (v10605 * v10615)
  t172 = (v10617 + v10603)
  t173 = (v10629 - v10603)
  t174 = (v10885 + v10631)
  t175 = (v10921 + v10901)
  t176 = (v10901 - v10933)
  t177 = (v10911 + v10933)
  t178 = (v10945 + v10953)
  t179 = (v11267 * v10087)
  t180 = -(v11271)
  t181 = (v11619 - v11271)
  t182 = (v11617 + v11629)
  t183 = (v11621 - v11629)
  t184 = (v11713 * v8183)
  t185 = (v11907 - v11721)
  t186 = (v11903 + v11909)
  t187 = (v11721 + v3638)
  t188 = (v11967 - v11985)
  t189 = (v11975 + v11985)
  t190 = (v11997 + v12007)
  t191 = zext<?>(v12021)
  t192 = zext<?>(v12030)
  t193 = concat(0x0, ((v12047 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v12057)
  t195 = (v12066 << 0x1e)
  t196 = (v12031 | v12068)
  t197 = concat(0x340404, ((v12087 == 1) ? 0x1 : 0x0))
  t198 = concat(0x0, (((v12047 == 1) ? 0x1 : 0x0) & ((v12087 == 1) ? 0x1 : 0x0)))
  t199 = concat(0x0, ((((v12047 == 1) ? 0x1 : 0x0) & ((v12087 == 1) ? 0x1 : 0x0)) + v5197))
  t200 = (v12075 & v11887)
  t201 = zext<?>(v12114)
  t202 = (v12115 << 0x3c)
  t203 = (v12106 | v12117)
  t204 = (v12131 - v12124)
  t205 = (v12143 * v12133)
  t206 = -(v12124)
  t207 = (v12124 + v12145)
  t208 = (v12151 - v12145)
  t209 = (v12133 - v12145)
  t210 = (v12159 + v12183)
  t211 = (v12175 - v12183)
  t212 = (v12205 + v12187)
  t213 = (v12228 - v12230)
  t214 = (v12240 | v12203)
  t215 = (v12242 * v12232)
  t216 = (v12266 - v12259)
  t217 = (v12268 + v12276)
  t218 = (v12286 * v12278)
  t219 = (v12259 + v12288)
  t220 = -(v12292)
  t221 = (v12302 + v12276)
  t222 = (v12278 - v12288)
  t223 = (v12318 - v12328)
  t224 = (v12328 + v12292)
  t225 = (v12348 + v12340)
  t226 = (v12350 + v12358)
  t227 = (v12255 + v12230)
  t228 = (v12419 - v12417)
  t229 = (v12417 + v12429)
  t230 = (v13012 - v12433)
  t231 = (v12433 + v13030)
  t232 = (v13030 + v12429)
  t233 = -(v13042)
  t234 = (v13085 * v13093)
  t235 = (v13099 * v13093)
  t236 = (v13093 * v13105)
  t237 = -(v13113)
  t238 = (v13113 + v13107)
  t239 = (v13115 - v13107)
  t240 = (v13105 - v13107)
  t241 = (v13123 + v13149)
  t242 = (v13139 - v13149)
  t243 = (v13169 + v13153)
  t244 = (v13204 * v13196)
  t245 = (v13212 - v13206)
  t246 = (v13196 - v13234)
  t247 = (v13256 + v13252)
  t248 = (v13234 + v13252)
  t249 = (v13242 - v13252)
  t250 = -(v13266)
  t251 = (v13258 + v13290)
  t252 = (v13274 - v13290)
  t253 = (v13335 - v13333)
  t254 = (v13345 + v13337)
  t255 = -(v13333)
  t256 = (v13369 - v13367)
  t257 = (v13385 + v13377)
  t258 = (v13333 + v13367)
  t259 = (v13411 + v13403)
  t260 = (v13413 + v13421)
  t261 = (v13527 + v13101)
  t262 = (v13101 - v13537)
  t263 = (v13549 + v13541)
  t264 = (v13541 - v13559)
  t265 = (v13571 + v13563)
  t266 = (v13585 + v13488)
  t267 = (v13587 + v13537)
  t268 = (v13595 + v13559)
  t269 = (v13621 + v13619)
  t270 = (v13623 + v12787)
  t271 = (v13807 * v13805)
  t272 = (v13813 >> 0x20)
  t273 = (v13822 >> 0x3c)
  t274 = (v13815 >> (zext<64>(extract<7:0>(v13824)) & 0x3f))
  t275 = (v13831 ^ v13809)
  t276 = (v13840 * v13805)
  t277 = (v13847 ^ v13801)
  t278 = (v13803 << 0x30)
  t279 = (v13858 | v13697)
  t280 = (v13872 * v13851)
  t281 = -(v13874)
  t282 = (v13890 * v13851)
  t283 = (v13896 ^ v13801)
  t284 = (v13898 ^ v13892)
  t285 = (v13912 * v13851)
  t286 = (v13918 - v13914)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v2805)
  t372 = extract<55:48>(v2805)
  t373 = extract<47:40>(v2805)
  t374 = extract<39:32>(v2805)
  t375 = extract<31:24>(v2805)
  t376 = extract<23:16>(v2805)
  t377 = extract<15:8>(v2805)
  t378 = extract<63:56>(v2818)
  t379 = extract<55:48>(v2818)
  t380 = extract<47:40>(v2818)
  t381 = extract<39:32>(v2818)
  t382 = extract<31:24>(v2818)
  t383 = extract<23:16>(v2818)
  t384 = extract<15:8>(v2818)
  t385 = extract<63:56>(v2951)
  t386 = extract<55:48>(v2951)
  t387 = extract<47:40>(v2951)
  t388 = extract<39:32>(v2951)
  t389 = extract<31:24>(v2951)
  t390 = extract<23:16>(v2951)
  t391 = extract<15:8>(v2951)
  t392 = extract<63:56>(v2964)
  t393 = extract<55:48>(v2964)
  t394 = extract<47:40>(v2964)
  t395 = extract<39:32>(v2964)
  t396 = extract<31:24>(v2964)
  t397 = extract<23:16>(v2964)
  t398 = extract<15:8>(v2964)
  t399 = extract<63:56>(v2990)
  t400 = extract<55:48>(v2990)
  t401 = extract<47:40>(v2990)
  t402 = extract<39:32>(v2990)
  t403 = extract<31:24>(v2990)
  t404 = extract<23:16>(v2990)
  t405 = extract<15:8>(v2990)
  t406 = extract<63:56>(v3016)
  t407 = extract<55:48>(v3016)
  t408 = extract<47:40>(v3016)
  t409 = extract<39:32>(v3016)
  t410 = extract<31:24>(v3016)
  t411 = extract<23:16>(v3016)
  t412 = extract<15:8>(v3016)
  t413 = extract<63:56>(v3029)
  t414 = extract<55:48>(v3029)
  t415 = extract<47:40>(v3029)
  t416 = extract<39:32>(v3029)
  t417 = extract<31:24>(v3029)
  t418 = extract<23:16>(v3029)
  t419 = extract<15:8>(v3029)
  t420 = extract<63:56>(v3042)
  t421 = extract<55:48>(v3042)
  t422 = extract<47:40>(v3042)
  t423 = extract<39:32>(v3042)
  t424 = extract<31:24>(v3042)
  t425 = extract<23:16>(v3042)
  t426 = extract<15:8>(v3042)
  t427 = extract<63:56>(v3055)
  t428 = extract<55:48>(v3055)
  t429 = extract<47:40>(v3055)
  t430 = extract<39:32>(v3055)
  t431 = extract<31:24>(v3055)
  t432 = extract<23:16>(v3055)
  t433 = extract<15:8>(v3055)
  t434 = extract<63:56>(v3068)
  t435 = extract<55:48>(v3068)
  t436 = extract<47:40>(v3068)
  t437 = extract<39:32>(v3068)
  t438 = extract<31:24>(v3068)
  t439 = extract<23:16>(v3068)
  t440 = extract<15:8>(v3068)
  t441 = extract<63:56>(v3081)
  t442 = extract<55:48>(v3081)
  t443 = extract<47:40>(v3081)
  t444 = extract<39:32>(v3081)
  t445 = extract<31:24>(v3081)
  t446 = extract<23:16>(v3081)
  t447 = extract<15:8>(v3081)
  t448 = extract<63:56>(v3541)
  t449 = extract<55:48>(v3541)
  t450 = extract<47:40>(v3541)
  t451 = extract<39:32>(v3541)
  t452 = extract<31:24>(v3541)
  t453 = extract<23:16>(v3541)
  t454 = extract<15:8>(v3541)
  t455 = extract<31:0>((0x18 + v5101))
  t456 = (v5103 & 0x3fffffff)
  t457 = extract<63:56>(v5120)
  t458 = extract<55:48>(v5120)
  t459 = extract<47:40>(v5120)
  t460 = extract<39:32>(v5120)
  t461 = extract<31:24>(v5120)
  t462 = extract<23:16>(v5120)
  t463 = extract<15:8>(v5120)
  t464 = (v5108 - 0x18)
  t465 = (extract<31:0>(v5120) + extract<31:0>(v5153))
  t466 = extract<63:56>(v5182)
  t467 = extract<55:48>(v5182)
  t468 = extract<47:40>(v5182)
  t469 = extract<39:32>(v5182)
  t470 = extract<31:24>(v5182)
  t471 = extract<23:16>(v5182)
  t472 = extract<15:8>(v5182)
  t473 = (v5155 & 0x3fffffff)
  t474 = ((((v5147 == 1) ? 0x1 : 0x0) & ((v5205 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5182))
  t475 = zext<?>(v5224)
  t476 = extract<63:56>(v7035)
  t477 = extract<55:48>(v7035)
  t478 = extract<47:40>(v7035)
  t479 = extract<39:32>(v7035)
  t480 = extract<31:24>(v7035)
  t481 = extract<23:16>(v7035)
  t482 = extract<15:8>(v7035)
  t483 = extract<63:56>(v8019)
  t484 = extract<55:48>(v8019)
  t485 = extract<47:40>(v8019)
  t486 = extract<39:32>(v8019)
  t487 = extract<31:24>(v8019)
  t488 = extract<23:16>(v8019)
  t489 = extract<15:8>(v8019)
  t490 = (v8114 - v8121)
  t491 = (extract<31:0>(v8138) & extract<31:0>(v8061))
  t492 = extract<63:56>(v8183)
  t493 = extract<55:48>(v8183)
  t494 = extract<47:40>(v8183)
  t495 = extract<39:32>(v8183)
  t496 = extract<31:24>(v8182)
  t497 = extract<23:16>(v8182)
  t498 = extract<15:8>(v8182)
  t499 = extract<63:56>(v9284)
  t500 = extract<55:48>(v9284)
  t501 = extract<47:40>(v9284)
  t502 = extract<39:32>(v9284)
  t503 = extract<31:24>(v9284)
  t504 = extract<23:16>(v9284)
  t505 = extract<15:8>(v9284)
  t506 = extract<63:56>(v9671)
  t507 = extract<55:48>(v9671)
  t508 = extract<47:40>(v9671)
  t509 = extract<39:32>(v9671)
  t510 = extract<31:24>(v9671)
  t511 = extract<23:16>(v9671)
  t512 = extract<15:8>(v9671)
  t513 = extract<31:0>(v9690)
  t514 = (v9692 & 0x3fffffff)
  t515 = (v9707 & 0x2173281)
  t516 = (v9710 + v9710)
  t517 = (0x2173281 + extract<31:0>(v9690))
  t518 = (v9727 & 0x3fffffff)
  t519 = -(v9718)
  t520 = extract<31:0>((v9690 + v9745))
  t521 = (v9753 + 0x2173281)
  t522 = (v9756 & 0x3fffffff)
  t523 = extract<31:0>(v9775)
  t524 = (v9782 & 0x3fffffff)
  t525 = (extract<31:0>(v9797) & 0x2d6aacbe)
  t526 = (v9765 - v9736)
  t527 = (v9736 - v9697)
  t528 = ((extract<31:0>(v9775) + 0x16b5565f) + zext<?>(v9831))
  t529 = (v9854 - v9804)
  t530 = (v9865 - extract<31:0>(v9827))
  t531 = (v9874 & 0x3fffffff)
  t532 = (v9854 & 0x3fffffff)
  t533 = (v9899 - v9930)
  t534 = extract<63:56>(v9948)
  t535 = extract<55:48>(v9948)
  t536 = extract<47:40>(v9948)
  t537 = extract<39:32>(v9948)
  t538 = extract<31:24>(v9948)
  t539 = extract<23:16>(v9948)
  t540 = extract<15:8>(v9948)
  t541 = (v9804 | extract<31:0>(v9827))
  t542 = -(v9965)
  t543 = (v9973 & 0x3fffffff)
  t544 = (v9930 - v9785)
  t545 = (((extract<7:0>(v9909) + zext<?>(v10014)) - ((((((~(v9821) & ~(v9825)) == 1) ? 0x1 : 0x0) & ((v9987 == 1) ? 0x1 : 0x0)) | (((~(v9940) & ~(v9944)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v9916) & 0xc))) + 0xe)
  t546 = zext<?>(v10044)
  t547 = extract<63:56>(v10087)
  t548 = extract<55:48>(v10087)
  t549 = extract<47:40>(v10087)
  t550 = extract<39:32>(v10087)
  t551 = extract<31:24>(v10087)
  t552 = extract<23:16>(v10087)
  t553 = extract<15:8>(v10087)
  t554 = extract<63:56>(v10119)
  t555 = extract<55:48>(v10119)
  t556 = extract<47:40>(v10119)
  t557 = extract<39:32>(v10119)
  t558 = extract<31:24>(v10119)
  t559 = extract<23:16>(v10119)
  t560 = extract<15:8>(v10119)
  t561 = extract<63:56>(v10064)
  t562 = extract<55:48>(v10064)
  t563 = extract<47:40>(v10064)
  t564 = extract<39:32>(v10064)
  t565 = extract<31:24>(v10064)
  t566 = extract<23:16>(v10064)
  t567 = extract<15:8>(v10064)
  t568 = extract<63:56>(v10197)
  t569 = extract<55:48>(v10197)
  t570 = extract<47:40>(v10197)
  t571 = extract<39:32>(v10197)
  t572 = extract<31:24>(v10197)
  t573 = extract<23:16>(v10197)
  t574 = extract<15:8>(v10197)
  t575 = extract<63:56>(v10073)
  t576 = extract<55:48>(v10073)
  t577 = extract<47:40>(v10073)
  t578 = extract<39:32>(v10073)
  t579 = extract<63:56>(v10341)
  t580 = extract<55:48>(v10341)
  t581 = extract<47:40>(v10341)
  t582 = extract<39:32>(v10341)
  t583 = extract<31:24>(v10341)
  t584 = extract<23:16>(v10341)
  t585 = extract<15:8>(v10341)
  t586 = extract<63:56>(v10465)
  t587 = extract<55:48>(v10465)
  t588 = extract<47:40>(v10465)
  t589 = extract<39:32>(v10465)
  t590 = extract<31:24>(v10465)
  t591 = extract<23:16>(v10465)
  t592 = extract<15:8>(v10465)
  t593 = extract<63:56>(v10565)
  t594 = extract<55:48>(v10565)
  t595 = extract<47:40>(v10565)
  t596 = extract<39:32>(v10565)
  t597 = extract<31:24>(v10565)
  t598 = extract<23:16>(v10565)
  t599 = extract<15:8>(v10565)
  t600 = extract<63:56>(v10957)
  t601 = extract<55:48>(v10957)
  t602 = extract<47:40>(v10957)
  t603 = extract<39:32>(v10957)
  t604 = extract<31:24>(v10957)
  t605 = extract<23:16>(v10957)
  t606 = extract<15:8>(v10957)
  t607 = extract<63:56>(v11653)
  t608 = extract<55:48>(v11653)
  t609 = extract<47:40>(v11653)
  t610 = extract<39:32>(v11653)
  t611 = extract<31:24>(v11653)
  t612 = extract<23:16>(v11653)
  t613 = extract<15:8>(v11653)
  t614 = (extract<31:0>(v12019) + 0x10)
  t615 = (v12021 & 0x3fffffff)
  t616 = (v12030 - 0x10)
  t617 = (extract<31:0>(v12055) + extract<31:0>(v12053))
  t618 = (v12057 & 0x3fffffff)
  t619 = ((((v12047 == 1) ? 0x1 : 0x0) & ((v12087 == 1) ? 0x1 : 0x0)) + v5197)
  t620 = zext<?>(v12113)
  t621 = extract<63:56>(v12209)
  t622 = extract<55:48>(v12209)
  t623 = extract<47:40>(v12209)
  t624 = extract<39:32>(v12209)
  t625 = extract<31:24>(v12209)
  t626 = extract<23:16>(v12209)
  t627 = extract<15:8>(v12209)
  t628 = extract<63:56>(v12362)
  t629 = extract<55:48>(v12362)
  t630 = extract<47:40>(v12362)
  t631 = extract<39:32>(v12362)
  t632 = extract<31:24>(v12362)
  t633 = extract<23:16>(v12362)
  t634 = extract<15:8>(v12362)
  t635 = extract<63:56>(v12398)
  t636 = extract<55:48>(v12398)
  t637 = extract<47:40>(v12398)
  t638 = extract<39:32>(v12398)
  t639 = extract<31:24>(v12398)
  t640 = extract<23:16>(v12398)
  t641 = extract<15:8>(v12398)
  t642 = extract<63:56>(v12787)
  t643 = extract<55:48>(v12787)
  t644 = extract<47:40>(v12787)
  t645 = extract<39:32>(v12787)
  t646 = extract<31:24>(v12787)
  t647 = extract<23:16>(v12787)
  t648 = extract<15:8>(v12787)
  t649 = extract<63:56>(v12800)
  t650 = extract<55:48>(v12800)
  t651 = extract<47:40>(v12800)
  t652 = extract<39:32>(v12800)
  t653 = extract<31:24>(v12800)
  t654 = extract<23:16>(v12800)
  t655 = extract<15:8>(v12800)
  t656 = extract<63:56>(v12813)
  t657 = extract<55:48>(v12813)
  t658 = extract<47:40>(v12813)
  t659 = extract<39:32>(v12813)
  t660 = extract<31:24>(v12813)
  t661 = extract<23:16>(v12813)
  t662 = extract<15:8>(v12813)
  t663 = extract<63:56>(v12826)
  t664 = extract<55:48>(v12826)
  t665 = extract<47:40>(v12826)
  t666 = extract<39:32>(v12826)
  t667 = extract<31:24>(v12826)
  t668 = extract<23:16>(v12826)
  t669 = extract<15:8>(v12826)
  t670 = extract<63:56>(v12839)
  t671 = extract<55:48>(v12839)
  t672 = extract<47:40>(v12839)
  t673 = extract<39:32>(v12839)
  t674 = extract<31:24>(v12839)
  t675 = extract<23:16>(v12839)
  t676 = extract<15:8>(v12839)
  t677 = extract<63:56>(v12852)
  t678 = extract<55:48>(v12852)
  t679 = extract<47:40>(v12852)
  t680 = extract<39:32>(v12852)
  t681 = extract<31:24>(v12852)
  t682 = extract<23:16>(v12852)
  t683 = extract<15:8>(v12852)
  t684 = extract<63:56>(v12865)
  t685 = extract<55:48>(v12865)
  t686 = extract<47:40>(v12865)
  t687 = extract<39:32>(v12865)
  t688 = extract<31:24>(v12865)
  t689 = extract<23:16>(v12865)
  t690 = extract<15:8>(v12865)
  t691 = extract<63:56>(v12878)
  t692 = extract<55:48>(v12878)
  t693 = extract<47:40>(v12878)
  t694 = extract<39:32>(v12878)
  t695 = extract<31:24>(v12878)
  t696 = extract<23:16>(v12878)
  t697 = extract<15:8>(v12878)
  t698 = extract<63:56>(v12011)
  t699 = extract<55:48>(v12011)
  t700 = extract<47:40>(v12011)
  t701 = extract<39:32>(v12011)
  t702 = extract<31:24>(v12011)
  t703 = extract<23:16>(v12011)
  t704 = extract<15:8>(v12011)
  t705 = extract<63:56>(v12902)
  t706 = extract<55:48>(v12902)
  t707 = extract<47:40>(v12902)
  t708 = extract<39:32>(v12902)
  t709 = extract<31:24>(v12902)
  t710 = extract<23:16>(v12902)
  t711 = extract<15:8>(v12902)
  t712 = extract<63:56>(v12915)
  t713 = extract<55:48>(v12915)
  t714 = extract<47:40>(v12915)
  t715 = extract<39:32>(v12915)
  t716 = extract<31:24>(v12915)
  t717 = extract<23:16>(v12915)
  t718 = extract<15:8>(v12915)
  t719 = extract<63:56>(v12936)
  t720 = extract<55:48>(v12936)
  t721 = extract<47:40>(v12936)
  t722 = extract<39:32>(v12936)
  t723 = extract<31:24>(v12936)
  t724 = extract<23:16>(v12936)
  t725 = extract<15:8>(v12936)
  t726 = extract<63:56>(v13064)
  t727 = extract<55:48>(v13064)
  t728 = extract<47:40>(v13064)
  t729 = extract<39:32>(v13064)
  t730 = extract<31:24>(v13064)
  t731 = extract<23:16>(v13064)
  t732 = extract<15:8>(v13064)
  t733 = extract<63:56>(v13173)
  t734 = extract<55:48>(v13173)
  t735 = extract<47:40>(v13173)
  t736 = extract<39:32>(v13173)
  t737 = extract<31:24>(v13173)
  t738 = extract<23:16>(v13173)
  t739 = extract<15:8>(v13173)
  t740 = extract<63:56>(v13314)
  t741 = extract<55:48>(v13314)
  t742 = extract<47:40>(v13314)
  t743 = extract<39:32>(v13314)
  t744 = extract<31:24>(v13314)
  t745 = extract<23:16>(v13314)
  t746 = extract<15:8>(v13314)
  t747 = extract<63:56>(v13425)
  t748 = extract<55:48>(v13425)
  t749 = extract<47:40>(v13425)
  t750 = extract<39:32>(v13425)
  t751 = extract<31:24>(v13425)
  t752 = extract<23:16>(v13425)
  t753 = extract<15:8>(v13425)
  t754 = extract<63:56>(v13679)
  t755 = extract<55:48>(v13679)
  t756 = extract<47:40>(v13679)
  t757 = extract<39:32>(v13679)
  t758 = extract<31:24>(v13679)
  t759 = extract<23:16>(v13679)
  t760 = extract<15:8>(v13679)
  t761 = extract<63:56>(v13687)
  t762 = extract<55:48>(v13687)
  t763 = extract<47:40>(v13687)
  t764 = extract<39:32>(v13687)
  t765 = extract<31:24>(v13687)
  t766 = extract<23:16>(v13687)
  t767 = extract<15:8>(v13687)
  t768 = extract<63:56>(v13719)
  t769 = extract<55:48>(v13719)
  t770 = extract<47:40>(v13719)
  t771 = extract<39:32>(v13719)
  t772 = extract<31:24>(v13719)
  t773 = extract<23:16>(v13719)
  t774 = extract<15:8>(v13719)
  t775 = extract<63:56>(v13717)
  t776 = extract<55:48>(v13717)
  t777 = extract<47:40>(v13717)
  t778 = extract<39:32>(v13717)
  t779 = extract<31:24>(v13717)
  t780 = extract<23:16>(v13717)
  t781 = extract<15:8>(v13717)
  t782 = extract<7:0>(v13865)
  t783 = (0x2 * extract<7:0>(v13865))
  t784 = (0x3 * extract<7:0>(v13865))
  t785 = (0x4 * extract<7:0>(v13865))
  t786 = (0x5 * extract<7:0>(v13865))
  t787 = (0x6 * extract<7:0>(v13865))
  t788 = (0x7 * extract<7:0>(v13865))
  t789 = (0x8 * extract<7:0>(v13865))
  t790 = (0x9 * extract<7:0>(v13865))
  t791 = (0xa * extract<7:0>(v13865))
  t792 = (0xb * extract<7:0>(v13865))
  t793 = (0xc * extract<7:0>(v13865))
  t794 = (0xd * extract<7:0>(v13865))
  t795 = (0xe * extract<7:0>(v13865))
  t796 = (0xf * extract<7:0>(v13865))
  t797 = (0x10 * extract<7:0>(v13865))
  t798 = (0x11 * extract<7:0>(v13865))
  t799 = (0x12 * extract<7:0>(v13865))
  t800 = (0x13 * extract<7:0>(v13865))
  t801 = (0x14 * extract<7:0>(v13865))
  t802 = (0x15 * extract<7:0>(v13865))
  t803 = (0x16 * extract<7:0>(v13865))
  t804 = (0x17 * extract<7:0>(v13865))
  t805 = (0x18 * extract<7:0>(v13865))
  t806 = (0x19 * extract<7:0>(v13865))
  t807 = (0x1a * extract<7:0>(v13865))
  t808 = (0x1b * extract<7:0>(v13865))
  t809 = (0x1c * extract<7:0>(v13865))
  t810 = (0x1d * extract<7:0>(v13865))
  t811 = (0x1e * extract<7:0>(v13865))
  t812 = (0x1f * extract<7:0>(v13865))
  t813 = (0x20 * extract<7:0>(v13865))
  t814 = (0x21 * extract<7:0>(v13865))
  t815 = (0x22 * extract<7:0>(v13865))
  t816 = (0x23 * extract<7:0>(v13865))
  t817 = (0x24 * extract<7:0>(v13865))
  t818 = (0x25 * extract<7:0>(v13865))
  t819 = (0x26 * extract<7:0>(v13865))
  t820 = (0x27 * extract<7:0>(v13865))
  t821 = (0x28 * extract<7:0>(v13865))
  t822 = (0x29 * extract<7:0>(v13865))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142752739: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424d424a: mov rbp, rsp
    rbp = v2770;

    // 0x1424d4254: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424d425f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1424d4268: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1424d4274: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1424d42b1: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1424d42c0: mov rcx, rdi
    rcx = v2879;

    // 0x1424d42df: imul rdx, r10
    rdx = v2899;

    // 0x1424d42f0: mov r14, qword ptr [r12 + 0x50]
    r14 = v2054;

    // 0x1424d42fc: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1424d430b: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1424d431a: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1424d4329: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1424d4338: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1424d4347: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1424d4356: mov r15, qword ptr [r12 + 0x120]
    r15 = v2057;

    // 0x1424d4365: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1424d4374: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1424d4383: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1424d43ad: mov rcx, rdi
    rcx = v2879;

    // 0x1424d43c0: imul rdx, r10
    rdx = v3128;

    // 0x1424d43e5: mov rcx, rdi
    rcx = v2879;

    // 0x1424d43f8: imul rdx, r10
    rdx = v3190;

    // 0x1424d441d: mov rcx, rdi
    rcx = v2879;

    // 0x1424d4430: imul rdx, r10
    rdx = v3252;

    // 0x1424d4455: mov rcx, rdi
    rcx = v2879;

    // 0x1424d4468: imul rdx, r10
    rdx = v3314;

    // 0x1424d448d: mov rcx, rdi
    rcx = v2879;

    // 0x1424d44a0: imul rdx, r10
    rdx = v3376;

    // 0x1424d44c5: mov rcx, rdi
    rcx = v2879;

    // 0x1424d44d8: imul rdx, r10
    rdx = v3438;

    // 0x1424d44fd: mov rcx, rdi
    rcx = v2879;

    // 0x1424d4514: imul rdx, r10
    rdx = v3511;

    // 0x1424d4528: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3055;

    // 0x1424d453d: mov r14, r8
    r14 = v2831;

    // 0x1424d457b: imul rax, r10
    rax = v3624;

    // 0x1424d45cc: mov r8, rbx
    r8 = v3681;

    // 0x1424d45cf: mov r9, rbx
    r9 = v3681;

    // 0x1424d45ea: mov r12, r8
    r12 = v3718;

    // 0x1424d45ed: mov r8, rsi
    r8 = v3758;

    // 0x1424d45f7: mov r13, r9
    r13 = v3716;

    // 0x1424d45fa: mov rbx, r9
    rbx = v3716;

    // 0x1424d462f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2977;

    // 0x1424d4642: imul rdx, r10
    rdx = v3864;

    // 0x1424d466d: imul rsi, r11
    rsi = v3913;

    // 0x1424d4681: mov r9, r14
    r9 = v3556;

    // 0x1424d4694: imul rdx, r10
    rdx = v3970;

    // 0x1424d469b: mov r8, rbx
    r8 = v3780;

    // 0x1424d46c8: mov r14, r13
    r14 = v3782;

    // 0x1424d4704: mov rdx, rsi
    rdx = v4115;

    // 0x1424d470d: imul rdx, rax
    rdx = v4119;

    // 0x1424d4711: mov rax, qword ptr [rdx + rcx]
    rax = v3982;

    // 0x1424d4757: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2875;

    // 0x1424d4783: imul rax, r10
    rax = v4240;

    // 0x1424d4787: mov rcx, rdx
    rcx = v4299;

    // 0x1424d478a: mov rbx, rdx
    rbx = v4299;

    // 0x1424d4793: mov r15, rsi
    r15 = v4115;

    // 0x1424d4796: imul rcx, r11
    rcx = v4315;

    // 0x1424d47a8: mov rcx, rdx
    rcx = v4337;

    // 0x1424d47ab: mov rdi, rdx
    rdi = v4337;

    // 0x1424d47c3: mov rsi, rcx
    rsi = v4389;

    // 0x1424d47ca: or rax, rsi
    rax = v4343;

    // 0x1424d47cd: mov rsi, rdi
    rsi = v4352;

    // 0x1424d47f9: add rax, rcx
    rax = v4464;

    // 0x1424d47fc: mov rdi, r11
    rdi = v3893;

    // 0x1424d4803: imul rax, r11
    rax = v4472;

    // 0x1424d4831: mov rsi, rcx
    rsi = v4548;

    // 0x1424d4859: imul rax, r10
    rax = v4619;

    // 0x1424d485d: mov r9, rbx
    r9 = v4313;

    // 0x1424d4867: mov rcx, rbx
    rcx = v4313;

    // 0x1424d4870: imul rcx, rdi
    rcx = v4646;

    // 0x1424d4881: mov rbx, r8
    rbx = v3990;

    // 0x1424d4892: mov rsi, rcx
    rsi = v4698;

    // 0x1424d48ad: mov r11, r14
    r11 = v4056;

    // 0x1424d48bd: imul rax, r10
    rax = v4771;

    // 0x1424d48ce: mov rdx, rdi
    rdx = v4666;

    // 0x1424d48d1: mov r8, rdi
    r8 = v4666;

    // 0x1424d48ea: mov rdi, rdx
    rdi = v4841;

    // 0x1424d48f1: or rcx, rdi
    rcx = v4795;

    // 0x1424d48f4: mov rdi, r8
    rdi = v4804;

    // 0x1424d4922: add rcx, rdx
    rcx = v4916;

    // 0x1424d4925: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3893;

    // 0x1424d4929: imul rcx, rdi
    rcx = v4924;

    // 0x1424d493d: mov r14, rbx
    r14 = v4672;

    // 0x1424d4955: mov rsi, rcx
    rsi = v4983;

    // 0x1424d497d: imul rax, r10
    rax = v5054;

    // 0x1424d4985: mov rsi, r9
    rsi = v4631;

    // 0x1424d498e: imul rsi, rdi
    rsi = v5079;

    // 0x1424d4992: mov r15, rdi
    r15 = v4932;

    // 0x1424d4995: mov r8, qword ptr [rbp - 0x68]
    r8 = v2805;

    // 0x1424d4999: lea edx, [r8 + 0x18]
    rdx = t1;

    // 0x1424d49a2: and edx, ecx
    rdx = t2;

    // 0x1424d49a4: mov rdi, r8
    rdi = v5101;

    // 0x1424d49a7: mov r9, r8
    r9 = v5101;

    // 0x1424d49aa: shr rdi, 0x1e
    rdi = t3;

    // 0x1424d49ba: setb cl
    rcx = t4;

    // 0x1424d49bd: add edi, ecx
    rdi = t5;

    // 0x1424d49bf: mov r8, rdi
    r8 = v5156;

    // 0x1424d49c2: shl r8, 0x1e
    r8 = t6;

    // 0x1424d49c6: or rdx, r8
    rdx = t7;

    // 0x1424d49c9: mov r8, r9
    r8 = v5118;

    // 0x1424d49cc: shr r8, 0x3c
    r8 = t8;

    // 0x1424d49dd: sete bl
    rbx = t9;

    // 0x1424d49e0: and cl, bl
    rcx = t10;

    // 0x1424d49e2: add cl, r8b
    rcx = t11;

    // 0x1424d49e5: movzx ecx, cl
    rcx = t12;

    // 0x1424d49e8: shl rcx, 0x3c
    rcx = t13;

    // 0x1424d49f6: and rdx, rdi
    rdx = t14;

    // 0x1424d49f9: or rdx, rcx
    rdx = t15;

    // 0x1424d4a35: mov rbx, r11
    rbx = v4747;

    // 0x1424d4a51: sub rcx, rdx
    rcx = t16;

    // 0x1424d4a54: add rcx, rax
    rcx = t17;

    // 0x1424d4a57: imul rcx, r10
    rcx = v5382;

    // 0x1424d4a5b: add rcx, rdx
    rcx = t18;

    // 0x1424d4a5e: mov rdi, rsi
    rdi = v5356;

    // 0x1424d4a72: mov r8, rsi
    r8 = v5356;

    // 0x1424d4a8d: or rax, rsi
    rax = v5417;

    // 0x1424d4a93: mov rsi, r8
    rsi = v5424;

    // 0x1424d4ab5: sub rax, rcx
    rax = t19;

    // 0x1424d4ab8: add rax, rdx
    rax = v5535;

    // 0x1424d4abb: imul rax, r15
    rax = v5543;

    // 0x1424d4acd: mov rdx, r8
    rdx = v5555;

    // 0x1424d4ad0: xor rdx, rax
    rdx = v5557;

    // 0x1424d4ad7: mov rcx, rdx
    rcx = v5568;

    // 0x1424d4ade: mov rsi, rdx
    rsi = v5568;

    // 0x1424d4aeb: mov r9, rsi
    r9 = v5597;

    // 0x1424d4af8: mov rdi, r8
    rdi = v5555;

    // 0x1424d4afb: xor rdi, rsi
    rdi = v5606;

    // 0x1424d4b02: mov rcx, rdi
    rcx = v5617;

    // 0x1424d4b09: mov rdx, rdi
    rdx = v5617;

    // 0x1424d4b2b: mov rax, r8
    rax = v5555;

    // 0x1424d4b2e: xor rax, rdi
    rax = v5668;

    // 0x1424d4b35: mov rcx, rax
    rcx = v5679;

    // 0x1424d4b3c: mov rsi, rax
    rsi = v5679;

    // 0x1424d4b5d: mov r10, r9
    r10 = v5646;

    // 0x1424d4b86: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2977;

    // 0x1424d4ba4: mov r11, rax
    r11 = v5799;

    // 0x1424d4bb9: mov rsi, r8
    rsi = v5555;

    // 0x1424d4bbc: xor rsi, rdx
    rsi = v5825;

    // 0x1424d4bc3: mov rcx, rsi
    rcx = v5836;

    // 0x1424d4bca: mov rdi, rsi
    rdi = v5836;

    // 0x1424d4bf9: mov rsi, r11
    rsi = v5807;

    // 0x1424d4c21: mov rdx, rax
    rdx = v5962;

    // 0x1424d4c5a: sub r11, rsi
    r11 = v6062;

    // 0x1424d4c5d: imul r11, qword ptr [rbp - 0x10]
    r11 = v6070;

    // 0x1424d4c67: mov rdi, r8
    rdi = v5555;

    // 0x1424d4d1f: mov rax, qword ptr [rbp - 0x98]
    rax = v5555;

    // 0x1424d4db3: mov rcx, rsi
    rcx = v6538;

    // 0x1424d4dea: mov rsi, rcx
    rsi = v6575;

    // 0x1424d4e18: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5917;

    // 0x1424d4e1c: sub r13, rdx
    r13 = v6046;

    // 0x1424d4e2f: mov rax, qword ptr [rbp - 0x60]
    rax = v6027;

    // 0x1424d4e33: add rax, rdx
    rax = v6735;

    // 0x1424d4e39: mov r14, qword ptr [rbp - 0x20]
    r14 = v3893;

    // 0x1424d4e3d: imul r13, r14
    r13 = v6727;

    // 0x1424d4e44: mov rcx, rax
    rcx = v6759;

    // 0x1424d4e55: mov r12, qword ptr [rbp - 0x30]
    r12 = v2875;

    // 0x1424d4e6f: mov r11, qword ptr [rbp - 0x48]
    r11 = v5897;

    // 0x1424d4e77: sub rax, rcx
    rax = v6796;

    // 0x1424d4e7a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2879;

    // 0x1424d4e81: mov r15, qword ptr [rbp - 0x10]
    r15 = v2873;

    // 0x1424d4e85: imul rdx, r15
    rdx = v6822;

    // 0x1424d4e96: mov r8, r10
    r8 = v6771;

    // 0x1424d4eb4: or rsi, r8
    rsi = v6847;

    // 0x1424d4eba: mov r8, r10
    r8 = v6771;

    // 0x1424d4ee2: add rax, rsi
    rax = v6964;

    // 0x1424d4ee8: add rcx, r12
    rcx = v6773;

    // 0x1424d4eee: mov r12, r14
    r12 = v6753;

    // 0x1424d4ef1: imul rax, r14
    rax = v6989;

    // 0x1424d4ef5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4938;

    // 0x1424d4efc: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2805;

    // 0x1424d4f00: sub rdx, rsi
    rdx = t20;

    // 0x1424d4f03: imul rdx, r14
    rdx = v7023;

    // 0x1424d4f07: add rdx, rsi
    rdx = t21;

    // 0x1424d4f12: mov rax, qword ptr [rbp - 0xf8]
    rax = v4313;

    // 0x1424d4f19: imul rax, r14
    rax = v7054;

    // 0x1424d4f2b: mov rdx, rcx
    rdx = v7062;

    // 0x1424d4f3d: mov rdi, rdx
    rdi = v7099;

    // 0x1424d4f44: or rax, rdi
    rax = v7066;

    // 0x1424d4f65: mov rsi, r8
    rsi = v7060;

    // 0x1424d4f6b: add rax, rcx
    rax = v7172;

    // 0x1424d4f78: mov r9, qword ptr [rbp - 0x50]
    r9 = v3958;

    // 0x1424d4f7f: mov r14, qword ptr [rbp - 0x80]
    r14 = v4250;

    // 0x1424d4f93: mov r8, rdi
    r8 = v7211;

    // 0x1424d4fa3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2977;

    // 0x1424d4faa: mov rdx, rdi
    rdx = v7230;

    // 0x1424d4fc0: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4953;

    // 0x1424d4fcd: imul rax, r12
    rax = v7180;

    // 0x1424d4fd1: imul r8, r12
    r8 = v7219;

    // 0x1424d4fdc: imul rcx, r12
    rcx = v7252;

    // 0x1424d5001: mov r13, qword ptr [rbp - 0x40]
    r13 = v5770;

    // 0x1424d5016: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3760;

    // 0x1424d502e: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4747;

    // 0x1424d5058: sub rcx, r13
    rcx = v7431;

    // 0x1424d505b: add r13, rdx
    r13 = v7300;

    // 0x1424d505e: imul rcx, r15
    rcx = v7439;

    // 0x1424d5082: mov rdx, r13
    rdx = v7447;

    // 0x1424d508b: imul rsi, r12
    rsi = v7486;

    // 0x1424d50a0: mov rbx, r9
    rbx = v7190;

    // 0x1424d50b6: mov r13, rdx
    r13 = v7556;

    // 0x1424d50be: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6777;

    // 0x1424d50c9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2879;

    // 0x1424d50cd: sub rsi, rdx
    rsi = v7582;

    // 0x1424d50d3: imul rsi, r15
    rsi = v7592;

    // 0x1424d50e4: sub rcx, rdx
    rcx = v7606;

    // 0x1424d50f7: mov r14, r8
    r14 = v7631;

    // 0x1424d50fa: add rdx, qword ptr [rbp - 0x30]
    rdx = v2875;

    // 0x1424d513f: mov r9, rdx
    r9 = v7714;

    // 0x1424d5142: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2990;

    // 0x1424d5149: mov rdx, r8
    rdx = v7724;

    // 0x1424d5156: xor rdx, r10
    rdx = t22;

    // 0x1424d5159: imul rdx, r10
    rdx = t23;

    // 0x1424d515d: mov rcx, rdx
    rcx = v7737;

    // 0x1424d5160: shr rcx, 0x3c
    rcx = t24;

    // 0x1424d5164: mov rdi, rdx
    rdi = v7737;

    // 0x1424d5167: shr rdi, 0x20
    rdi = t25;

    // 0x1424d516b: shr rdi, cl
    rdi = t26;

    // 0x1424d516e: imul rsi, r12
    rsi = v7696;

    // 0x1424d517c: xor rdi, rdx
    rdi = t27;

    // 0x1424d517f: imul rdi, r10
    rdi = t28;

    // 0x1424d5183: mov r11, rdi
    r11 = v7796;

    // 0x1424d5190: mov rdi, r8
    rdi = v7724;

    // 0x1424d5193: mov r15, r8
    r15 = v7724;

    // 0x1424d5196: xor rdi, rsi
    rdi = t29;

    // 0x1424d5199: imul rdi, rsi
    rdi = t30;

    // 0x1424d519d: mov rcx, rdi
    rcx = v7815;

    // 0x1424d51a0: shr rcx, 0x3c
    rcx = t31;

    // 0x1424d51a4: mov rdx, rdi
    rdx = v7815;

    // 0x1424d51a7: shr rdx, 0x20
    rdx = t32;

    // 0x1424d51ab: shr rdx, cl
    rdx = t33;

    // 0x1424d51b8: mov r9, r15
    r9 = v7806;

    // 0x1424d51bb: xor r9, r8
    r9 = t34;

    // 0x1424d51be: imul r9, r8
    r9 = t35;

    // 0x1424d51c2: mov rcx, r9
    rcx = v7855;

    // 0x1424d51c5: shr rcx, 0x3c
    rcx = t36;

    // 0x1424d51c9: mov r10, r9
    r10 = v7855;

    // 0x1424d51cc: shr r10, 0x20
    r10 = t37;

    // 0x1424d51d0: shr r10, cl
    r10 = t38;

    // 0x1424d51d3: xor rdx, rdi
    rdx = t39;

    // 0x1424d51d6: imul rdx, rsi
    rdx = t40;

    // 0x1424d51da: xor r10, r9
    r10 = t41;

    // 0x1424d51dd: imul r10, r8
    r10 = t42;

    // 0x1424d51e1: xor r10, rdx
    r10 = t43;

    // 0x1424d51ee: xor r8, r10
    r8 = t44;

    // 0x1424d51fb: mov rdi, r15
    rdi = v7806;

    // 0x1424d51fe: xor rdi, rsi
    rdi = t45;

    // 0x1424d5201: imul rdi, rsi
    rdi = t46;

    // 0x1424d5205: mov rcx, rdi
    rcx = v7933;

    // 0x1424d5208: shr rcx, 0x3c
    rcx = t47;

    // 0x1424d520c: mov r9, rdi
    r9 = v7933;

    // 0x1424d520f: shr r9, 0x20
    r9 = t48;

    // 0x1424d5213: shr r9, cl
    r9 = t49;

    // 0x1424d5216: xor r9, rdi
    r9 = t50;

    // 0x1424d5219: imul r9, rsi
    r9 = t51;

    // 0x1424d521d: xor r9, rdx
    r9 = t52;

    // 0x1424d522a: xor rcx, r9
    rcx = t53;

    // 0x1424d522d: imul r13, r12
    r13 = v7564;

    // 0x1424d5238: imul r14, r12
    r14 = v7639;

    // 0x1424d5243: xor r11, rdx
    r11 = t54;

    // 0x1424d5257: add rsi, r11
    rsi = t55;

    // 0x1424d525c: or rcx, r8
    rcx = t56;

    // 0x1424d525f: sete dil
    rdi = t57;

    // 0x1424d526d: mov r9, r15
    r9 = v7806;

    // 0x1424d5270: xor r9, r8
    r9 = t58;

    // 0x1424d5273: imul r9, r8
    r9 = t59;

    // 0x1424d5277: mov rcx, r9
    rcx = v8074;

    // 0x1424d527a: shr rcx, 0x3c
    rcx = t60;

    // 0x1424d527e: mov r10, r9
    r10 = v8074;

    // 0x1424d5281: shr r10, 0x20
    r10 = t61;

    // 0x1424d5285: shr r10, cl
    r10 = t62;

    // 0x1424d5288: xor r10, r9
    r10 = t63;

    // 0x1424d528b: imul r10, r8
    r10 = t64;

    // 0x1424d528f: xor r10, rdx
    r10 = t65;

    // 0x1424d52a2: sete r11b
    r11 = t66;

    // 0x1424d52b0: mov r13, qword ptr [rbp - 0x98]
    r13 = v5555;

    // 0x1424d52b7: mov r8, r13
    r8 = v8142;

    // 0x1424d52ba: xor r8, rdx
    r8 = v8140;

    // 0x1424d52c1: mov rcx, r8
    rcx = v8153;

    // 0x1424d52c8: mov r9, r8
    r9 = v8153;

    // 0x1424d52d2: and r11d, edi
    r11 = t67;

    // 0x1424d52eb: imul rsi, r11
    rsi = t68;

    // 0x1424d52ef: mov rcx, r9
    rcx = v8212;

    // 0x1424d52f2: sub rcx, rsi
    rcx = t69;

    // 0x1424d52ff: add r12, rcx
    r12 = t70;

    // 0x1424d5307: add r12, rsi
    r12 = v8230;

    // 0x1424d5314: mov rdi, r13
    rdi = v8142;

    // 0x1424d5317: xor rdi, rdx
    rdi = v8266;

    // 0x1424d531e: mov rcx, rdi
    rcx = v8277;

    // 0x1424d5325: mov rsi, rdi
    rsi = v8277;

    // 0x1424d5339: mov r9, r13
    r9 = v8142;

    // 0x1424d533c: xor r9, r8
    r9 = v8306;

    // 0x1424d5343: mov rcx, r9
    rcx = v8317;

    // 0x1424d534a: mov r10, r9
    r10 = v8317;

    // 0x1424d5372: mov r9, rcx
    r9 = v8377;

    // 0x1424d5386: mov rdi, r13
    rdi = v8142;

    // 0x1424d5389: xor rdi, rdx
    rdi = v8397;

    // 0x1424d5390: mov rcx, rdi
    rcx = v8408;

    // 0x1424d5397: mov r8, rdi
    r8 = v8408;

    // 0x1424d53c1: mov r10, qword ptr [rbp - 0x10]
    r10 = v2873;

    // 0x1424d53d6: sub rdx, r12
    rdx = t71;

    // 0x1424d53d9: imul rdx, rcx
    rdx = v8499;

    // 0x1424d53dd: mov rcx, r9
    rcx = v8384;

    // 0x1424d53f0: mov r8, r13
    r8 = v8142;

    // 0x1424d53f3: xor r8, rdi
    r8 = v8522;

    // 0x1424d53fa: mov rcx, r8
    rcx = v8533;

    // 0x1424d5401: mov r9, r8
    r9 = v8533;

    // 0x1424d5431: mov r9, rcx
    r9 = v8614;

    // 0x1424d543e: mov r8, r13
    r8 = v8142;

    // 0x1424d5441: xor r8, rdi
    r8 = v8618;

    // 0x1424d5448: mov rcx, r8
    rcx = v8629;

    // 0x1424d544f: mov r11, r8
    r11 = v8629;

    // 0x1424d5456: shr r11, cl
    r11 = v8644;

    // 0x1424d5475: mov rcx, r11
    rcx = v8689;

    // 0x1424d5478: sub rcx, r12
    rcx = t72;

    // 0x1424d547b: sub rcx, rdx
    rcx = t73;

    // 0x1424d5488: add r15, rcx
    r15 = t74;

    // 0x1424d548f: lea r13, [rdx + r15]
    r13 = v8507;

    // 0x1424d549d: sub r9, r13
    r9 = t75;

    // 0x1424d54a0: sub r9, r12
    r9 = t76;

    // 0x1424d54b5: mov r8, rax
    r8 = v8761;

    // 0x1424d54b8: mov r14, rax
    r14 = v8761;

    // 0x1424d54bb: xor r8, rdi
    r8 = v8763;

    // 0x1424d54c2: mov rcx, r8
    rcx = v8776;

    // 0x1424d54c9: mov rax, r8
    rax = v8776;

    // 0x1424d54dd: mov r11, r14
    r11 = v8767;

    // 0x1424d54e0: mov rbx, r14
    rbx = v8767;

    // 0x1424d54e3: xor r11, r10
    r11 = v8805;

    // 0x1424d54ea: mov rcx, r11
    rcx = v8818;

    // 0x1424d54f1: mov r14, r11
    r14 = v8818;

    // 0x1424d5523: mov r10, rbx
    r10 = v8809;

    // 0x1424d5526: xor r10, r8
    r10 = v8885;

    // 0x1424d552d: mov rcx, r10
    rcx = v8896;

    // 0x1424d5534: mov r11, r10
    r11 = v8896;

    // 0x1424d5555: mov r10, qword ptr [rbp - 0x20]
    r10 = v3893;

    // 0x1424d555c: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3958;

    // 0x1424d556b: imul r9, r8
    r9 = v8751;

    // 0x1424d5583: mov r10, rbx
    r10 = v8809;

    // 0x1424d558d: xor r10, r8
    r10 = v8998;

    // 0x1424d5594: mov rcx, r10
    rcx = v9020;

    // 0x1424d559b: mov r11, r10
    r11 = v9020;

    // 0x1424d55bf: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3003;

    // 0x1424d55c6: mov r10, qword ptr [rbp - 0xd0]
    r10 = v7268;

    // 0x1424d55d9: mov r14, r8
    r14 = v9094;

    // 0x1424d55e6: mov r10, rbx
    r10 = v8809;

    // 0x1424d55e9: xor r10, r8
    r10 = v9098;

    // 0x1424d55f0: mov rcx, r10
    rcx = v9109;

    // 0x1424d55f7: mov r11, r10
    r11 = v9109;

    // 0x1424d5616: sub r11, r12
    r11 = t77;

    // 0x1424d5619: sub r11, rdx
    r11 = t78;

    // 0x1424d561c: sub r11, r15
    r11 = v9184;

    // 0x1424d561f: sub r11, r9
    r11 = t79;

    // 0x1424d562c: add rax, r11
    rax = t80;

    // 0x1424d562f: add r12, qword ptr [rbp - 0x148]
    r12 = t81;

    // 0x1424d5636: add r12, r13
    r12 = t82;

    // 0x1424d5639: add r12, r9
    r12 = t83;

    // 0x1424d564a: add r12, rcx
    r12 = t84;

    // 0x1424d564d: mov r11, rsi
    r11 = v8956;

    // 0x1424d5659: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6771;

    // 0x1424d5660: add r12, rax
    r12 = v9248;

    // 0x1424d5674: mov r10, qword ptr [rbp - 0x68]
    r10 = v2805;

    // 0x1424d5678: mov rax, r10
    rax = v9305;

    // 0x1424d567b: imul rax, rdx
    rax = t85;

    // 0x1424d567f: sub rax, rsi
    rax = v9309;

    // 0x1424d5682: imul rax, qword ptr [rbp - 0x18]
    rax = t86;

    // 0x1424d5687: add rax, rsi
    rax = v9321;

    // 0x1424d5694: mov r9, qword ptr [rbp - 0x98]
    r9 = v5555;

    // 0x1424d569b: mov r8, r9
    r8 = v9335;

    // 0x1424d569e: xor r8, rsi
    r8 = v9333;

    // 0x1424d56a5: mov rcx, r8
    rcx = v9346;

    // 0x1424d56ac: mov rdi, r8
    rdi = v9346;

    // 0x1424d56c3: xor r9, r8
    r9 = v9382;

    // 0x1424d56ca: mov rcx, r9
    rcx = v9391;

    // 0x1424d56d1: mov rbx, r9
    rbx = v9391;

    // 0x1424d56d8: shr rbx, cl
    rbx = v9406;

    // 0x1424d56fe: sub rcx, rax
    rcx = t87;

    // 0x1424d570b: add rdx, rcx
    rdx = t88;

    // 0x1424d570e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7283;

    // 0x1424d5724: mov r15, qword ptr [rbp - 0x48]
    r15 = v5897;

    // 0x1424d5736: mov r8, r10
    r8 = v9305;

    // 0x1424d5739: imul rsi, r10
    rsi = t89;

    // 0x1424d573d: sub rsi, rax
    rsi = t90;

    // 0x1424d574c: sub rdi, rax
    rdi = t91;

    // 0x1424d574f: sub r8, rax
    r8 = t92;

    // 0x1424d5752: add rax, rdx
    rax = v9325;

    // 0x1424d5755: sub rsi, rdx
    rsi = v9515;

    // 0x1424d5758: sub rdi, rdx
    rdi = v9547;

    // 0x1424d575b: sub r8, rdx
    r8 = v9555;

    // 0x1424d575e: mov r14, qword ptr [rbp - 0x80]
    r14 = v8660;

    // 0x1424d5762: mov rcx, r14
    rcx = v9595;

    // 0x1424d5765: mov r12, qword ptr [rbp - 8]
    r12 = v8479;

    // 0x1424d5769: or rcx, r12
    rcx = v9599;

    // 0x1424d5770: imul rsi, rcx
    rsi = v9571;

    // 0x1424d5774: add rax, rsi
    rax = t93;

    // 0x1424d5777: sub rdi, rsi
    rdi = t94;

    // 0x1424d577a: sub r8, rsi
    r8 = t95;

    // 0x1424d577d: imul rdi, qword ptr [rbp - 0x28]
    rdi = v9631;

    // 0x1424d5782: add rax, rdi
    rax = t96;

    // 0x1424d5785: sub r8, rdi
    r8 = t97;

    // 0x1424d578d: add r8, rax
    r8 = v9651;

    // 0x1424d5797: mov r9, qword ptr [rbp - 0x118]
    r9 = v3081;

    // 0x1424d579e: mov edi, r9d
    rdi = t98;

    // 0x1424d57a6: and edi, esi
    rdi = t99;

    // 0x1424d57ae: mov eax, r9d
    rax = t100;

    // 0x1424d57b1: and eax, r8d
    rax = t101;

    // 0x1424d57b4: add eax, eax
    rax = t102;

    // 0x1424d57b6: add r8d, r9d
    r8 = t103;

    // 0x1424d57b9: and r8d, esi
    r8 = t104;

    // 0x1424d57bc: neg eax
    rax = t105;

    // 0x1424d57be: lea r10d, [r9 + rax]
    r10 = t106;

    // 0x1424d57c2: add r10d, 0x2173281
    r10 = t107;

    // 0x1424d57c9: and r10d, esi
    r10 = t108;

    // 0x1424d57cc: mov rax, r9
    rax = v9690;

    // 0x1424d57cf: shr rax, 0x1e
    rax = t109;

    // 0x1424d57d3: mov ebx, eax
    rbx = t110;

    // 0x1424d57d5: and ebx, esi
    rbx = t111;

    // 0x1424d57dd: mov rsi, r9
    rsi = v9690;

    // 0x1424d57e0: shr rsi, 0x1d
    rsi = t112;

    // 0x1424d57e4: and esi, 0x2d6aacbe
    rsi = t113;

    // 0x1424d57ef: seta dl
    rdx = t114;

    // 0x1424d57ff: mov r8, qword ptr [rbp - 0x40]
    r8 = v7516;

    // 0x1424d580e: adc eax, 0x16b5565f
    rax = t115;

    // 0x1424d5813: mov edi, eax
    rdi = t115;

    // 0x1424d5815: sub edi, esi
    rdi = t116;

    // 0x1424d5817: sub edi, edx
    rdi = t117;

    // 0x1424d5819: mov r8d, edi
    r8 = t117;

    // 0x1424d581c: shl rdi, 0x1e
    rdi = t118;

    // 0x1424d5820: or r10, rdi
    r10 = t119;

    // 0x1424d5823: and r8d, r11d
    r8 = t120;

    // 0x1424d5826: mov rdi, r9
    rdi = v9690;

    // 0x1424d5829: shr rdi, 0x3c
    rdi = t121;

    // 0x1424d582d: shr r9, 0x3b
    r9 = t122;

    // 0x1424d5831: and r9b, 0xc
    r9 = t123;

    // 0x1424d5835: and eax, r11d
    rax = t124;

    // 0x1424d583b: seta r8b
    r8 = t125;

    // 0x1424d583f: mov r11, qword ptr [rbp - 0x110]
    r11 = v3068;

    // 0x1424d5846: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v7989;

    // 0x1424d5855: or esi, edx
    rsi = t126;

    // 0x1424d5857: neg esi
    rsi = t127;

    // 0x1424d585f: sete sil
    rsi = t128;

    // 0x1424d5863: and dl, sil
    rdx = t129;

    // 0x1424d5866: or dl, r8b
    rdx = t130;

    // 0x1424d5869: or dl, r9b
    rdx = t131;

    // 0x1424d586e: adc dil, 0
    rdi = t132;

    // 0x1424d5872: sub dil, dl
    rdi = t133;

    // 0x1424d5875: add dil, 0xe
    rdi = t134;

    // 0x1424d5879: movzx eax, dil
    rax = t135;

    // 0x1424d587d: shl rax, 0x3c
    rax = t136;

    // 0x1424d588b: and r10, rcx
    r10 = t137;

    // 0x1424d588e: or r10, rax
    r10 = t138;

    // 0x1424d5891: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8183;

    // 0x1424d5895: or r15, rbx
    r15 = v10071;

    // 0x1424d5898: or r12, r15
    r12 = t139;

    // 0x1424d589b: or r12, r14
    r12 = v10080;

    // 0x1424d58a2: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2818;

    // 0x1424d58a9: sub rsi, r10
    rsi = t140;

    // 0x1424d58ac: imul r12, rsi
    r12 = t141;

    // 0x1424d58b0: sub r11, r10
    r11 = t142;

    // 0x1424d58c1: sub r11, r12
    r11 = t143;

    // 0x1424d58c4: mov rdx, rsi
    rdx = v10107;

    // 0x1424d58c7: sub rdx, r12
    rdx = t144;

    // 0x1424d58ca: lea rax, [r12 + r10]
    rax = t145;

    // 0x1424d58ce: mov r10, qword ptr [rbp - 0x28]
    r10 = v8965;

    // 0x1424d58d2: imul r11, r10
    r11 = v10149;

    // 0x1424d58d6: add rax, r11
    rax = t146;

    // 0x1424d58d9: sub rdx, r11
    rdx = t147;

    // 0x1424d58dc: mov r14, qword ptr [rbp - 0x10]
    r14 = v9140;

    // 0x1424d58e4: add rdx, rax
    rdx = v10175;

    // 0x1424d58f8: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3958;

    // 0x1424d58ff: mov rax, qword ptr [rbp - 0x130]
    rax = v2907;

    // 0x1424d591a: mov rsi, r15
    rsi = v10073;

    // 0x1424d591d: imul rsi, rax
    rsi = t148;

    // 0x1424d5921: add rcx, rsi
    rcx = t149;

    // 0x1424d5924: mov r9, qword ptr [rbp - 0x70]
    r9 = v5356;

    // 0x1424d5928: sub r9, rcx
    r9 = t150;

    // 0x1424d592b: add r9, rdx
    r9 = t151;

    // 0x1424d592e: sub rax, rsi
    rax = t152;

    // 0x1424d5931: mov r12, qword ptr [rbp - 0x20]
    r12 = v9601;

    // 0x1424d5935: imul r9, r12
    r9 = v10282;

    // 0x1424d5939: sub rax, r9
    rax = t153;

    // 0x1424d593c: add r9, rcx
    r9 = t154;

    // 0x1424d5949: add rdx, r9
    rdx = t155;

    // 0x1424d594c: or r14, r10
    r14 = v10169;

    // 0x1424d594f: imul rax, r14
    rax = v10304;

    // 0x1424d5953: add rdx, rax
    rdx = t156;

    // 0x1424d596a: mov r9, rdi
    r9 = v10218;

    // 0x1424d596d: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2951;

    // 0x1424d5974: sub rdi, rax
    rdi = t157;

    // 0x1424d5981: add rdi, rcx
    rdi = t158;

    // 0x1424d5984: imul r15, rdi
    r15 = t159;

    // 0x1424d5988: add rax, r15
    rax = t160;

    // 0x1424d598b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6771;

    // 0x1424d598f: sub rsi, rax
    rsi = t161;

    // 0x1424d5992: add rsi, rcx
    rsi = t162;

    // 0x1424d5995: sub rdi, r15
    rdi = t163;

    // 0x1424d5998: imul rsi, r12
    rsi = v10413;

    // 0x1424d599c: mov r15, r12
    r15 = v10298;

    // 0x1424d599f: sub rdi, rsi
    rdi = t164;

    // 0x1424d59a2: add rsi, rax
    rsi = t165;

    // 0x1424d59af: add rax, rsi
    rax = t166;

    // 0x1424d59b2: imul rdi, r14
    rdi = v10435;

    // 0x1424d59b6: add rax, rdi
    rax = t167;

    // 0x1424d59c0: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8596;

    // 0x1424d59d3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2964;

    // 0x1424d59da: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4938;

    // 0x1424d59e1: sub rsi, rdi
    rsi = v10497;

    // 0x1424d59e4: mov dl, byte ptr [rbp - 0x90]
    rdx = t168;

    // 0x1424d59fd: or rax, r14
    rax = v10330;

    // 0x1424d5a04: imul rax, rsi
    rax = v10501;

    // 0x1424d5a08: add rax, rdi
    rax = v10561;

    // 0x1424d5a2d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2875;

    // 0x1424d5a31: imul rbx, rsi
    rbx = t169;

    // 0x1424d5a3f: imul r12, rbx
    r12 = t170;

    // 0x1424d5a4d: imul rbx, rcx
    rbx = t171;

    // 0x1424d5a51: add rbx, rsi
    rbx = t172;

    // 0x1424d5a54: mov rcx, r12
    rcx = v10611;

    // 0x1424d5a57: sub rcx, rsi
    rcx = t173;

    // 0x1424d5a71: mov r8, rsi
    r8 = v10603;

    // 0x1424d5a74: mov r13, rsi
    r13 = v10603;

    // 0x1424d5a96: mov rdi, rax
    rdi = v10595;

    // 0x1424d5ab8: mov r8, r13
    r8 = v10670;

    // 0x1424d5b10: add rax, rcx
    rax = t174;

    // 0x1424d5b18: sub r12, rax
    r12 = v10611;

    // 0x1424d5b1b: mov rcx, rax
    rcx = v10897;

    // 0x1424d5b1e: add rcx, rbx
    rcx = v10621;

    // 0x1424d5b2f: add rax, r12
    rax = t175;

    // 0x1424d5b32: imul rax, r15
    rax = v10925;

    // 0x1424d5b36: sub r12, rax
    r12 = t176;

    // 0x1424d5b39: add rcx, rax
    rcx = t177;

    // 0x1424d5b3c: imul r12, r14
    r12 = v10937;

    // 0x1424d5b40: add rcx, r12
    rcx = t178;

    // 0x1424d5b4a: mov r11, qword ptr [rbp - 0x58]
    r11 = v6771;

    // 0x1424d5b54: mov rsi, r11
    rsi = v10976;

    // 0x1424d5b98: or r11, r9
    r11 = v11080;

    // 0x1424d5bea: or r11, rax
    r11 = v11209;

    // 0x1424d5bed: mov rsi, qword ptr [rbp - 0x150]
    rsi = v9488;

    // 0x1424d5bf6: mov r14, qword ptr [rbp - 0x130]
    r14 = v2907;

    // 0x1424d5c09: mov rax, qword ptr [rbp - 0xa0]
    rax = v2990;

    // 0x1424d5c10: sub rax, r11
    rax = v11257;

    // 0x1424d5c13: mov r15, rax
    r15 = v11259;

    // 0x1424d5c16: mov r13, rax
    r13 = v11259;

    // 0x1424d5c19: imul r15, qword ptr [rbp - 8]
    r15 = t179;

    // 0x1424d5c33: mov rax, r14
    rax = v11236;

    // 0x1424d5c3a: mov rdx, rsi
    rdx = v11232;

    // 0x1424d5c6f: or rbx, rdi
    rbx = v11400;

    // 0x1424d5cdb: sub rbx, r11
    rbx = v11586;

    // 0x1424d5cde: sub rbx, r15
    rbx = t180;

    // 0x1424d5ce1: add rbx, rax
    rbx = v11601;

    // 0x1424d5ce4: lea rax, [r15 + r11]
    rax = v11271;

    // 0x1424d5ce8: mov rcx, r13
    rcx = v11269;

    // 0x1424d5ceb: sub rcx, r15
    rcx = t181;

    // 0x1424d5cee: imul rbx, qword ptr [rbp - 0x28]
    rbx = v11609;

    // 0x1424d5cf3: add rax, rbx
    rax = t182;

    // 0x1424d5cf6: sub rcx, rbx
    rcx = t183;

    // 0x1424d5cfe: add rcx, rax
    rcx = v11633;

    // 0x1424d5d2d: mov r9, qword ptr [rbp - 0x138]
    r9 = v3003;

    // 0x1424d5d34: mov r13, r9
    r13 = v11693;

    // 0x1424d5d3b: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3586;

    // 0x1424d5d42: mov rax, qword ptr [rbp - 0x30]
    rax = v2875;

    // 0x1424d5d49: add r13, r10
    r13 = v11705;

    // 0x1424d5d4c: imul r13, qword ptr [rbp - 0x18]
    r13 = t184;

    // 0x1424d5d5d: mov r8, rsi
    r8 = v11683;

    // 0x1424d5d70: mov r11, qword ptr [rbp - 0x60]
    r11 = v7649;

    // 0x1424d5d74: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v7770;

    // 0x1424d5d7b: mov r14, qword ptr [rbp - 0x170]
    r14 = v8004;

    // 0x1424d5d8d: mov rax, qword ptr [rbp - 0xc0]
    rax = v10672;

    // 0x1424d5de5: or rdx, rsi
    rdx = v11889;

    // 0x1424d5dec: mov rdi, r10
    rdi = v11705;

    // 0x1424d5def: sub rdi, r13
    rdi = t185;

    // 0x1424d5df2: add rdx, rdi
    rdx = t186;

    // 0x1424d5e03: add rcx, rdi
    rcx = v11909;

    // 0x1424d5e06: add rdi, r9
    rdi = v11909;

    // 0x1424d5e09: add r13, qword ptr [rbp - 0x198]
    r13 = t187;

    // 0x1424d5e15: sub rcx, rdx
    rcx = v11931;

    // 0x1424d5e18: sub rdi, rdx
    rdi = v11939;

    // 0x1424d5e1b: add r13, rdx
    r13 = v11947;

    // 0x1424d5e1e: mov r10, qword ptr [rbp - 0x20]
    r10 = v9601;

    // 0x1424d5e22: imul rcx, r10
    rcx = v11959;

    // 0x1424d5e26: sub rdi, rcx
    rdi = t188;

    // 0x1424d5e29: add r13, rcx
    r13 = t189;

    // 0x1424d5e2c: mov r9, qword ptr [rbp - 0x70]
    r9 = v10330;

    // 0x1424d5e30: imul rdi, r9
    rdi = v11989;

    // 0x1424d5e34: add r13, rdi
    r13 = t190;

    // 0x1424d5e37: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2805;

    // 0x1424d5e3b: add ecx, 0x10
    rcx = t191;

    // 0x1424d5e3e: and ecx, eax
    rcx = t192;

    // 0x1424d5e45: setb dl
    rdx = t193;

    // 0x1424d5e48: mov rdi, qword ptr [rbp - 0x188]
    rdi = v5120;

    // 0x1424d5e4f: add edi, edx
    rdi = t194;

    // 0x1424d5e51: mov rsi, rdi
    rsi = v12058;

    // 0x1424d5e54: shl rsi, 0x1e
    rsi = t195;

    // 0x1424d5e58: or rcx, rsi
    rcx = t196;

    // 0x1424d5e61: sete bl
    rbx = t197;

    // 0x1424d5e64: and dl, bl
    rdx = t198;

    // 0x1424d5e66: add dl, byte ptr [rbp - 0x180]
    rdx = t199;

    // 0x1424d5e6c: and rcx, r8
    rcx = t200;

    // 0x1424d5e6f: movzx edx, dl
    rdx = t201;

    // 0x1424d5e72: shl rdx, 0x3c
    rdx = t202;

    // 0x1424d5e76: or rcx, rdx
    rcx = t203;

    // 0x1424d5e79: mov rax, qword ptr [rbp - 0x128]
    rax = v3016;

    // 0x1424d5e80: sub rax, rcx
    rax = t204;

    // 0x1424d5e83: mov r8, qword ptr [rbp - 0x40]
    r8 = v10073;

    // 0x1424d5e87: mov rdx, r8
    rdx = v12141;

    // 0x1424d5e8a: imul rdx, rax
    rdx = t205;

    // 0x1424d5e8e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5555;

    // 0x1424d5e95: sub rsi, rcx
    rsi = t206;

    // 0x1424d5e98: add rcx, rdx
    rcx = t207;

    // 0x1424d5e9b: sub rsi, rdx
    rsi = t208;

    // 0x1424d5e9e: sub rax, rdx
    rax = t209;

    // 0x1424d5ea1: imul rsi, r10
    rsi = v12167;

    // 0x1424d5ea5: add rcx, rsi
    rcx = t210;

    // 0x1424d5ea8: sub rax, rsi
    rax = t211;

    // 0x1424d5eab: mov rdx, r9
    rdx = v12005;

    // 0x1424d5eae: imul rax, r9
    rax = v12195;

    // 0x1424d5eb2: add rax, rcx
    rax = t212;

    // 0x1424d5ebc: mov rcx, qword ptr [rbp - 0x1c0]
    rcx = v3029;

    // 0x1424d5ec3: mov r9, qword ptr [rbp - 0x118]
    r9 = v3081;

    // 0x1424d5eca: sub rcx, r9
    rcx = t213;

    // 0x1424d5ecd: mov rsi, qword ptr [rbp - 8]
    rsi = v10087;

    // 0x1424d5ed1: or rsi, rdx
    rsi = t214;

    // 0x1424d5ed4: mov rax, rdx
    rax = v12203;

    // 0x1424d5ed7: imul rsi, rcx
    rsi = t215;

    // 0x1424d5edb: mov r11, rsi
    r11 = v12251;

    // 0x1424d5eec: mov rdi, qword ptr [rbp - 0x1b8]
    rdi = v3042;

    // 0x1424d5ef3: sub rdi, rcx
    rdi = t216;

    // 0x1424d5f00: add rdi, rdx
    rdi = t217;

    // 0x1424d5f03: mov rsi, r8
    rsi = v12141;

    // 0x1424d5f06: imul rsi, rdi
    rsi = t218;

    // 0x1424d5f0a: add rcx, rsi
    rcx = t219;

    // 0x1424d5f0d: mov r8, qword ptr [rbp - 0x190]
    r8 = v4337;

    // 0x1424d5f14: sub r8, rcx
    r8 = t220;

    // 0x1424d5f17: add r8, rdx
    r8 = t221;

    // 0x1424d5f1a: sub rdi, rsi
    rdi = t222;

    // 0x1424d5f1d: mov rdx, r10
    rdx = v11983;

    // 0x1424d5f20: imul r8, r10
    r8 = v12310;

    // 0x1424d5f24: sub rdi, r8
    rdi = t223;

    // 0x1424d5f27: add r8, rcx
    r8 = t224;

    // 0x1424d5f34: add rcx, r8
    rcx = t225;

    // 0x1424d5f37: imul rdi, rax
    rdi = v12332;

    // 0x1424d5f3b: add rcx, rdi
    rcx = t226;

    // 0x1424d5f47: mov r10, qword ptr [rbp - 0x168]
    r10 = v8809;

    // 0x1424d5f5b: add r11, r9
    r11 = t227;

    // 0x1424d5f62: mov r15, qword ptr [rbp - 0x140]
    r15 = v3055;

    // 0x1424d5f69: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v4133;

    // 0x1424d5f70: sub r12, r15
    r12 = t228;

    // 0x1424d5f73: imul r12, rdx
    r12 = v12421;

    // 0x1424d5f77: add r15, r12
    r15 = t229;

    // 0x1424d5f89: mov rdx, r10
    rdx = v12383;

    // 0x1424d5f9f: mov r8, r10
    r8 = v12383;

    // 0x1424d6041: mov r9, qword ptr [rbp - 0x178]
    r9 = v2673;

    // 0x1424d6048: mov r11, qword ptr [rbp - 0xd0]
    r11 = v9284;

    // 0x1424d6052: mov rdi, qword ptr [rbp - 0x160]
    rdi = v9671;

    // 0x1424d605d: mov rdi, qword ptr [rbp - 0x120]
    rdi = v10197;

    // 0x1424d6068: mov rdi, qword ptr [rbp - 0x158]
    rdi = v10341;

    // 0x1424d6073: mov rdi, qword ptr [rbp - 0x108]
    rdi = v10465;

    // 0x1424d607e: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10565;

    // 0x1424d608c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10957;

    // 0x1424d609a: mov rax, qword ptr [rbp - 0xa0]
    rax = v11653;

    // 0x1424d60af: mov rax, qword ptr [rbp - 0x128]
    rax = v12209;

    // 0x1424d60bd: mov rax, qword ptr [rbp - 8]
    rax = v12398;

    // 0x1424d60cb: mov rax, qword ptr [rbp - 0x30]
    rax = v12362;

    // 0x1424d6122: sub rax, r15
    rax = t230;

    // 0x1424d6125: mov r13, qword ptr [rbp - 0x28]
    r13 = v8965;

    // 0x1424d6129: imul rax, r13
    rax = v13020;

    // 0x1424d612d: add r15, rax
    r15 = t231;

    // 0x1424d6130: add rax, r12
    rax = t232;

    // 0x1424d6133: neg rax
    rax = t233;

    // 0x1424d6136: mov r12, qword ptr [rbp - 0x10]
    r12 = v9140;

    // 0x1424d613e: add rax, r15
    rax = v13034;

    // 0x1424d6159: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10073;

    // 0x1424d615d: imul r10, rcx
    r10 = t234;

    // 0x1424d616b: imul rax, rcx
    rax = t235;

    // 0x1424d616f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10119;

    // 0x1424d6176: imul rcx, rsi
    rcx = t236;

    // 0x1424d617a: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v4666;

    // 0x1424d6181: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v10064;

    // 0x1424d6188: sub rdi, rdx
    rdi = t237;

    // 0x1424d618b: add rdx, rcx
    rdx = t238;

    // 0x1424d618e: sub rdi, rcx
    rdi = t239;

    // 0x1424d6191: sub rsi, rcx
    rsi = t240;

    // 0x1424d6194: mov rbx, qword ptr [rbp - 0x20]
    rbx = v9601;

    // 0x1424d6198: imul rdi, rbx
    rdi = v13131;

    // 0x1424d619c: add rdx, rdi
    rdx = t241;

    // 0x1424d619f: sub rsi, rdi
    rsi = t242;

    // 0x1424d61a2: imul rsi, qword ptr [rbp - 0x70]
    rsi = v13161;

    // 0x1424d61a7: add rsi, rdx
    rsi = t243;

    // 0x1424d61b1: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3081;

    // 0x1424d61b8: mov r14, qword ptr [rbp - 0xd8]
    r14 = v9841;

    // 0x1424d61bf: sub rdi, r14
    rdi = v13192;

    // 0x1424d61c2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8183;

    // 0x1424d61c6: imul rcx, rdi
    rcx = t244;

    // 0x1424d61ca: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2805;

    // 0x1424d61ce: sub rsi, r14
    rsi = v13210;

    // 0x1424d61d1: sub rsi, rcx
    rsi = t245;

    // 0x1424d61d4: mov r8, qword ptr [rbp - 0x48]
    r8 = v5897;

    // 0x1424d61dc: add rsi, rcx
    rsi = v13206;

    // 0x1424d61df: sub rdi, rsi
    rdi = t246;

    // 0x1424d61e2: mov rcx, rdi
    rcx = v13242;

    // 0x1424d61e5: imul rcx, rbx
    rcx = v13250;

    // 0x1424d61e9: lea rdx, [rsi + r14]
    rdx = v13234;

    // 0x1424d61ed: add rdx, rcx
    rdx = t247;

    // 0x1424d61f0: add rsi, rcx
    rsi = t248;

    // 0x1424d61f3: sub rdi, rcx
    rdi = t249;

    // 0x1424d61f6: neg rsi
    rsi = t250;

    // 0x1424d61f9: imul rsi, r13
    rsi = v13282;

    // 0x1424d61fd: add rdx, rsi
    rdx = t251;

    // 0x1424d6200: sub rdi, rsi
    rdi = t252;

    // 0x1424d6207: add rdi, rdx
    rdi = v13294;

    // 0x1424d6211: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8019;

    // 0x1424d6218: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8212;

    // 0x1424d621f: sub rdx, rdi
    rdx = t253;

    // 0x1424d622c: add rcx, rdx
    rcx = t254;

    // 0x1424d6233: sub r14, rdi
    r14 = t255;

    // 0x1424d6236: mov rsi, qword ptr [rbp - 0x148]
    rsi = v2792;

    // 0x1424d623d: sub r14, rcx
    r14 = v13359;

    // 0x1424d6240: sub r14, rsi
    r14 = t256;

    // 0x1424d624d: add rdx, r14
    rdx = t257;

    // 0x1424d6250: add rdi, rsi
    rdi = t258;

    // 0x1424d6253: add rdi, rcx
    rdi = v13395;

    // 0x1424d6260: add rcx, rdi
    rcx = t259;

    // 0x1424d6263: imul rdx, rbx
    rdx = v13387;

    // 0x1424d6267: add rcx, rdx
    rcx = t260;

    // 0x1424d62a9: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2977;

    // 0x1424d62c0: add rdx, rcx
    rdx = v13500;

    // 0x1424d62d4: add rcx, rax
    rcx = t261;

    // 0x1424d62d7: imul rcx, rbx
    rcx = v13529;

    // 0x1424d62db: sub rax, rcx
    rax = t262;

    // 0x1424d62e8: add rdx, rax
    rdx = t263;

    // 0x1424d62eb: imul rdx, r13
    rdx = v13551;

    // 0x1424d62ef: sub rax, rdx
    rax = t264;

    // 0x1424d62fc: add rsi, rax
    rsi = t265;

    // 0x1424d6303: mov rax, r10
    rax = v13095;

    // 0x1424d6306: add rax, rdi
    rax = t266;

    // 0x1424d6309: add rax, rcx
    rax = t267;

    // 0x1424d630c: add rax, rdx
    rax = t268;

    // 0x1424d630f: add rax, rsi
    rax = v13603;

    // 0x1424d6312: mov rcx, rax
    rcx = v13611;

    // 0x1424d631f: add rax, rcx
    rax = t269;

    // 0x1424d6322: add rax, r11
    rax = t270;

    // 0x1424d6325: mov r12, r9
    r12 = v12785;

    // 0x1424d632f: pop rbp
    rbp = v2057;

    // 0x1403b095a: mov rsp, r12
    rsp = v13639;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12800;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12813;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12826;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12839;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12852;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12878;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12011;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12902;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12915;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12936;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13064;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13173;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13314;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13673;

    // 0x14014ff7b: mov rax, rcx
    rax = v13667;

    // 0x14014ff88: mov r10, rsi
    r10 = v13801;

    // 0x14014ff8b: imul r10, r8
    r10 = t271;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13809;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t272;

    // 0x14014ff96: mov rcx, r10
    rcx = v13809;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t273;

    // 0x14014ff9d: shr rbx, cl
    rbx = t274;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13723;

    // 0x14014ffa3: xor rbx, r10
    rbx = t275;

    // 0x14014ffa6: imul rbx, r8
    rbx = t276;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t277;

    // 0x14014ffad: shl rax, 0x30
    rax = t278;

    // 0x14014ffb1: or rax, r9
    rax = t279;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t280;

    // 0x14014ffc9: neg rcx
    rcx = t281;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t282;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t283;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t284;

    // 0x14014fff8: imul rdx, rbx
    rdx = t285;

    // 0x140150003: sub r9, rdx
    r9 = t286;

    // 0x140150006: mov rdx, rax
    rdx = v13865;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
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
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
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
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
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
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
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
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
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

    // 0x1403c4e4c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14275274a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14275275b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424d4249: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424d4258: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x1e;
    *(uint8_t*)0x7fff001fecee = 0xa8;
    *(uint8_t*)0x7fff001feced = 0xa1;
    *(uint8_t*)0x7fff001fecec = 0x9a;
    *(uint8_t*)0x7fff001feceb = 0xc1;
    *(uint8_t*)0x7fff001fecea = 0x8a;
    *(uint8_t*)0x7fff001fece9 = 0xb3;
    *(uint64_t*)0x7fff001fece8 = v2792;

    // 0x1424d4264: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t371;
    *(uint8_t*)0x7fff001fedce = t372;
    *(uint8_t*)0x7fff001fedcd = t373;
    *(uint8_t*)0x7fff001fedcc = t374;
    *(uint8_t*)0x7fff001fedcb = t375;
    *(uint8_t*)0x7fff001fedca = t376;
    *(uint8_t*)0x7fff001fedc9 = t377;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x1424d426d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t378;
    *(uint8_t*)0x7fff001fed16 = t379;
    *(uint8_t*)0x7fff001fed15 = t380;
    *(uint8_t*)0x7fff001fed14 = t381;
    *(uint8_t*)0x7fff001fed13 = t382;
    *(uint8_t*)0x7fff001fed12 = t383;
    *(uint8_t*)0x7fff001fed11 = t384;
    *(uint64_t*)0x7fff001fed10 = v2818;

    // 0x1424d4293: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6e27c94d8bd1c291;

    // 0x1424d42aa: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6e27c94d8bd1c292;

    // 0x1424d42d8: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v2907;

    // 0x1424d42e9: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x1424d42f5: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t385;
    *(uint8_t*)0x7fff001fed2e = t386;
    *(uint8_t*)0x7fff001fed2d = t387;
    *(uint8_t*)0x7fff001fed2c = t388;
    *(uint8_t*)0x7fff001fed2b = t389;
    *(uint8_t*)0x7fff001fed2a = t390;
    *(uint8_t*)0x7fff001fed29 = t391;
    *(uint64_t*)0x7fff001fed28 = v2951;

    // 0x1424d4304: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t392;
    *(uint8_t*)0x7fff001fed36 = t393;
    *(uint8_t*)0x7fff001fed35 = t394;
    *(uint8_t*)0x7fff001fed34 = t395;
    *(uint8_t*)0x7fff001fed33 = t396;
    *(uint8_t*)0x7fff001fed32 = t397;
    *(uint8_t*)0x7fff001fed31 = t398;
    *(uint64_t*)0x7fff001fed30 = v2964;

    // 0x1424d4313: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2977;

    // 0x1424d4322: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t399;
    *(uint8_t*)0x7fff001fed96 = t400;
    *(uint8_t*)0x7fff001fed95 = t401;
    *(uint8_t*)0x7fff001fed94 = t402;
    *(uint8_t*)0x7fff001fed93 = t403;
    *(uint8_t*)0x7fff001fed92 = t404;
    *(uint8_t*)0x7fff001fed91 = t405;
    *(uint64_t*)0x7fff001fed90 = v2990;

    // 0x1424d4331: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3003;

    // 0x1424d4340: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t406;
    *(uint8_t*)0x7fff001fed0e = t407;
    *(uint8_t*)0x7fff001fed0d = t408;
    *(uint8_t*)0x7fff001fed0c = t409;
    *(uint8_t*)0x7fff001fed0b = t410;
    *(uint8_t*)0x7fff001fed0a = t411;
    *(uint8_t*)0x7fff001fed09 = t412;
    *(uint64_t*)0x7fff001fed08 = v3016;

    // 0x1424d434f: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t413;
    *(uint8_t*)0x7fff001fec76 = t414;
    *(uint8_t*)0x7fff001fec75 = t415;
    *(uint8_t*)0x7fff001fec74 = t416;
    *(uint8_t*)0x7fff001fec73 = t417;
    *(uint8_t*)0x7fff001fec72 = t418;
    *(uint8_t*)0x7fff001fec71 = t419;
    *(uint64_t*)0x7fff001fec70 = v3029;

    // 0x1424d435e: mov qword ptr [rbp - 0x1b8], r15
    *(uint8_t*)0x7fff001fec7f = t420;
    *(uint8_t*)0x7fff001fec7e = t421;
    *(uint8_t*)0x7fff001fec7d = t422;
    *(uint8_t*)0x7fff001fec7c = t423;
    *(uint8_t*)0x7fff001fec7b = t424;
    *(uint8_t*)0x7fff001fec7a = t425;
    *(uint8_t*)0x7fff001fec79 = t426;
    *(uint64_t*)0x7fff001fec78 = v3042;

    // 0x1424d436d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t427;
    *(uint8_t*)0x7fff001fecf6 = t428;
    *(uint8_t*)0x7fff001fecf5 = t429;
    *(uint8_t*)0x7fff001fecf4 = t430;
    *(uint8_t*)0x7fff001fecf3 = t431;
    *(uint8_t*)0x7fff001fecf2 = t432;
    *(uint8_t*)0x7fff001fecf1 = t433;
    *(uint64_t*)0x7fff001fecf0 = v3055;

    // 0x1424d437c: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = t434;
    *(uint8_t*)0x7fff001fed26 = t435;
    *(uint8_t*)0x7fff001fed25 = t436;
    *(uint8_t*)0x7fff001fed24 = t437;
    *(uint8_t*)0x7fff001fed23 = t438;
    *(uint8_t*)0x7fff001fed22 = t439;
    *(uint8_t*)0x7fff001fed21 = t440;
    *(uint64_t*)0x7fff001fed20 = v3068;

    // 0x1424d438b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t441;
    *(uint8_t*)0x7fff001fed1e = t442;
    *(uint8_t*)0x7fff001fed1d = t443;
    *(uint8_t*)0x7fff001fed1c = t444;
    *(uint8_t*)0x7fff001fed1b = t445;
    *(uint8_t*)0x7fff001fed1a = t446;
    *(uint8_t*)0x7fff001fed19 = t447;
    *(uint64_t*)0x7fff001fed18 = v3081;

    // 0x1424d439c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedff = t413;
    *(uint8_t*)0x7fff001fedfe = t414;
    *(uint8_t*)0x7fff001fedfd = t415;
    *(uint8_t*)0x7fff001fedfc = t416;
    *(uint8_t*)0x7fff001fedfb = t417;
    *(uint8_t*)0x7fff001fedfa = t418;
    *(uint8_t*)0x7fff001fedf9 = t419;
    *(uint64_t*)0x7fff001fedf8 = v3029;

    // 0x1424d43d4: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fedff = t385;
    *(uint8_t*)0x7fff001fedfe = t386;
    *(uint8_t*)0x7fff001fedfd = t387;
    *(uint8_t*)0x7fff001fedfc = t388;
    *(uint8_t*)0x7fff001fedfb = t389;
    *(uint8_t*)0x7fff001fedfa = t390;
    *(uint8_t*)0x7fff001fedf9 = t391;
    *(uint64_t*)0x7fff001fedf8 = v2951;

    // 0x1424d440c: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fedff = t406;
    *(uint8_t*)0x7fff001fedfe = t407;
    *(uint8_t*)0x7fff001fedfd = t408;
    *(uint8_t*)0x7fff001fedfc = t409;
    *(uint8_t*)0x7fff001fedfb = t410;
    *(uint8_t*)0x7fff001fedfa = t411;
    *(uint8_t*)0x7fff001fedf9 = t412;
    *(uint64_t*)0x7fff001fedf8 = v3016;

    // 0x1424d4444: mov qword ptr [rcx + rax], r11
    *(uint64_t*)0x7fff001fedf8 = v2907;

    // 0x1424d447c: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fedff = t392;
    *(uint8_t*)0x7fff001fedfe = t393;
    *(uint8_t*)0x7fff001fedfd = t394;
    *(uint8_t*)0x7fff001fedfc = t395;
    *(uint8_t*)0x7fff001fedfb = t396;
    *(uint8_t*)0x7fff001fedfa = t397;
    *(uint8_t*)0x7fff001fedf9 = t398;
    *(uint64_t*)0x7fff001fedf8 = v2964;

    // 0x1424d44b4: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fedff = t434;
    *(uint8_t*)0x7fff001fedfe = t435;
    *(uint8_t*)0x7fff001fedfd = t436;
    *(uint8_t*)0x7fff001fedfc = t437;
    *(uint8_t*)0x7fff001fedfb = t438;
    *(uint8_t*)0x7fff001fedfa = t439;
    *(uint8_t*)0x7fff001fedf9 = t440;
    *(uint64_t*)0x7fff001fedf8 = v3068;

    // 0x1424d44ec: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fedff = t420;
    *(uint8_t*)0x7fff001fedfe = t421;
    *(uint8_t*)0x7fff001fedfd = t422;
    *(uint8_t*)0x7fff001fedfc = t423;
    *(uint8_t*)0x7fff001fedfb = t424;
    *(uint8_t*)0x7fff001fedfa = t425;
    *(uint8_t*)0x7fff001fedf9 = t426;
    *(uint64_t*)0x7fff001fedf8 = v3042;

    // 0x1424d4500: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2879;

    // 0x1424d452f: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fedff = t448;
    *(uint8_t*)0x7fff001fedfe = t449;
    *(uint8_t*)0x7fff001fedfd = t450;
    *(uint8_t*)0x7fff001fedfc = t451;
    *(uint8_t*)0x7fff001fedfb = t452;
    *(uint8_t*)0x7fff001fedfa = t453;
    *(uint8_t*)0x7fff001fedf9 = t454;
    *(uint64_t*)0x7fff001fedf8 = v3541;

    // 0x1424d456a: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x6e;
    *(uint8_t*)0x7fff001fec96 = 0xf1;
    *(uint8_t*)0x7fff001fec95 = 0x40;
    *(uint8_t*)0x7fff001fec94 = 0xe1;
    *(uint8_t*)0x7fff001fec93 = 0xaf;
    *(uint8_t*)0x7fff001fec92 = 0x7d;
    *(uint8_t*)0x7fff001fec91 = 0x6a;
    *(uint64_t*)0x7fff001fec90 = v3586;

    // 0x1424d4571: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2875;

    // 0x1424d458c: mov qword ptr [rax + r15], rdx
    *(uint64_t*)0x7fff001fedf8 = v3567;

    // 0x1424d4590: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x91;
    *(uint8_t*)0x7fff001fec9e = 0xf;
    *(uint8_t*)0x7fff001fec9d = 0x3f;
    *(uint8_t*)0x7fff001fec9c = 0x1d;
    *(uint8_t*)0x7fff001fec9b = 0x50;
    *(uint8_t*)0x7fff001fec9a = 0xa2;
    *(uint8_t*)0x7fff001fec99 = 0x85;
    *(uint64_t*)0x7fff001fec98 = v3638;

    // 0x1424d45bf: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x705f000;

    // 0x1424d45db: mov dword ptr [rbp - 8], ebx
    *(uint32_t*)0x7fff001fee28 = 0x4336321;

    // 0x1424d45e0: cmp edx, esi
    *(bytes<0>*)<sym> = 0x705f000;

    // 0x1424d4604: test esi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x4336321;

    // 0x1424d4653: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xe18afa75ea3f3aa;

    // 0x1424d46af: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x88;

    // 0x1424d46c6: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d46dc: mov qword ptr [rdi + rax], rdx
    *(uint8_t*)0x7fff001fedff = 0xe4;
    *(uint8_t*)0x7fff001fedfe = 0x38;
    *(uint8_t*)0x7fff001fedfd = 0x49;
    *(uint8_t*)0x7fff001fedfc = 0x98;
    *(uint8_t*)0x7fff001fedfb = 0x22;
    *(uint8_t*)0x7fff001fedfa = 0x6c;
    *(uint8_t*)0x7fff001fedf9 = 0x93;
    *(uint64_t*)0x7fff001fedf8 = v3982;

    // 0x1424d4715: mov qword ptr [rbp - 0x1a8], rax
    *(uint8_t*)0x7fff001fec8f = 0xe4;
    *(uint8_t*)0x7fff001fec8e = 0x38;
    *(uint8_t*)0x7fff001fec8d = 0x49;
    *(uint8_t*)0x7fff001fec8c = 0x98;
    *(uint8_t*)0x7fff001fec8b = 0x22;
    *(uint8_t*)0x7fff001fec8a = 0x6c;
    *(uint8_t*)0x7fff001fec89 = 0x93;
    *(uint64_t*)0x7fff001fec88 = v4133;

    // 0x1424d472a: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x90;

    // 0x1424d473e: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d475e: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4250;

    // 0x1424d476c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xf1;
    *(uint8_t*)0x7fff001fede6 = 0x4b;
    *(uint8_t*)0x7fff001fede5 = 0x3;
    *(uint8_t*)0x7fff001fede4 = 0xa1;
    *(uint8_t*)0x7fff001fede3 = 0x4a;
    *(uint8_t*)0x7fff001fede2 = 0x1d;
    *(uint8_t*)0x7fff001fede1 = 0x5c;
    *(uint64_t*)0x7fff001fede0 = v3958;

    // 0x1424d47ae: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4337;

    // 0x1424d47bb: cmp eax, 0x14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d47d4: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d47ff: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3893;

    // 0x1424d4810: mov byte ptr [rax + r15], cl
    *(uint8_t*)0x14 = 0x1;

    // 0x1424d4828: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x705f000;

    // 0x1424d483d: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x4336321;

    // 0x1424d4860: mov qword ptr [rbp - 0xf8], rbx
    *(uint64_t*)0x7fff001fed38 = v4313;

    // 0x1424d4889: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x705f000;

    // 0x1424d489e: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x4336321;

    // 0x1424d48d4: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v4666;

    // 0x1424d48e1: cmp ecx, 0x60
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d48fb: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4931: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4938;

    // 0x1424d494c: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x705f000;

    // 0x1424d4961: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x4336321;

    // 0x1424d4981: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2873;

    // 0x1424d4999: lea edx, [r8 + 0x18]
    *(bytes<0>*)<sym> = t455;

    // 0x1424d49a2: and edx, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x1424d49ae: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t457;
    *(uint8_t*)0x7fff001fecae = t458;
    *(uint8_t*)0x7fff001fecad = t459;
    *(uint8_t*)0x7fff001fecac = t460;
    *(uint8_t*)0x7fff001fecab = t461;
    *(uint8_t*)0x7fff001fecaa = t462;
    *(uint8_t*)0x7fff001feca9 = t463;
    *(uint64_t*)0x7fff001feca8 = v5120;

    // 0x1424d49b7: cmp edx, 0x18
    *(bytes<0>*)<sym> = t464;

    // 0x1424d49bd: add edi, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x1424d49d0: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t466;
    *(uint8_t*)0x7fff001fecb6 = t467;
    *(uint8_t*)0x7fff001fecb5 = t468;
    *(uint8_t*)0x7fff001fecb4 = t469;
    *(uint8_t*)0x7fff001fecb3 = t470;
    *(uint8_t*)0x7fff001fecb2 = t471;
    *(uint8_t*)0x7fff001fecb1 = t472;
    *(uint64_t*)0x7fff001fecb0 = v5182;

    // 0x1424d49d7: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t473;

    // 0x1424d49e5: movzx ecx, cl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x1424d4a03: mov qword ptr [rbp - 0xe8], r14
    *(uint64_t*)0x7fff001fed48 = v4953;

    // 0x1424d4a13: cmp ecx, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xb0;

    // 0x1424d4a19: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v3760;

    // 0x1424d4a2f: cmp ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4a38: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v4747;

    // 0x1424d4a75: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v5356;

    // 0x1424d4a82: cmp eax, edx
    *(bytes<0>*)<sym> = 0x18;

    // 0x1424d4a9a: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4b60: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v5646;

    // 0x1424d4b90: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5770;

    // 0x1424d4be8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5367e414e21542a9;

    // 0x1424d4bf5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5897;

    // 0x1424d4c00: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5917;

    // 0x1424d4c17: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x705f000;

    // 0x1424d4c2d: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x4336321;

    // 0x1424d4c4d: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v6027;

    // 0x1424d4c6a: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5555;

    // 0x1424d4cbe: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x38f5f4e7;

    // 0x1424d4cc7: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4cf2: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x8f54beb2;

    // 0x1424d4d30: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4d37: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4d49: cmp r14d, 0x565c2777
    *(bytes<0>*)<sym> = 0xeb5103ac;

    // 0x1424d4d53: cmp r12d, 0x14aefc54
    *(bytes<0>*)<sym> = 0xeb5103ac;

    // 0x1424d4d73: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7b5ff9b8;

    // 0x1424d4d7f: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0xfb5ff9b8;

    // 0x1424d4dfb: cmp eax, edx
    *(bytes<0>*)<sym> = 0x30;

    // 0x1424d4e10: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4e63: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6777;

    // 0x1424d4e99: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6771;

    // 0x1424d4ea7: cmp esi, edi
    *(bytes<0>*)<sym> = 0x8;

    // 0x1424d4ec1: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4f0a: mov qword ptr [rax + rcx - 0xa0], rdx
    *(uint8_t*)0xf = t476;
    *(uint8_t*)0xe = t477;
    *(uint8_t*)0xd = t478;
    *(uint8_t*)0xc = t479;
    *(uint8_t*)0xb = t480;
    *(uint8_t*)0xa = t481;
    *(uint8_t*)0x9 = t482;
    *(uint64_t*)0x8 = v7035;

    // 0x1424d4f34: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4f4b: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d4fd5: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v7268;

    // 0x1424d4fe0: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v7283;

    // 0x1424d5013: cmp esi, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = 0xc0;

    // 0x1424d502b: cmp ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d5092: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7516;

    // 0x1424d5101: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v7649;

    // 0x1424d5175: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v7770;

    // 0x1424d5231: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v7989;

    // 0x1424d523c: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x2;
    *(uint64_t*)0x7fff001fecc0 = v8004;

    // 0x1424d5246: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t483;
    *(uint8_t*)0x7fff001fed3e = t484;
    *(uint8_t*)0x7fff001fed3d = t485;
    *(uint8_t*)0x7fff001fed3c = t486;
    *(uint8_t*)0x7fff001fed3b = t487;
    *(uint8_t*)0x7fff001fed3a = t488;
    *(uint8_t*)0x7fff001fed39 = t489;
    *(uint64_t*)0x7fff001fed38 = v8019;

    // 0x1424d529f: cmp r10, rcx
    *(bytes<0>*)<sym> = t490;

    // 0x1424d52d2: and r11d, edi
    *(bytes<0>*)<sym> = t491;

    // 0x1424d52d5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t492;
    *(uint8_t*)0x7fff001fee1e = t493;
    *(uint8_t*)0x7fff001fee1d = t494;
    *(uint8_t*)0x7fff001fee1c = t495;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v8183;

    // 0x1424d52e4: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x8a;
    *(uint8_t*)0x7fff001fed46 = 0xd2;
    *(uint8_t*)0x7fff001fed45 = 0xd6;
    *(uint8_t*)0x7fff001fed44 = 0xf7;
    *(uint8_t*)0x7fff001fed43 = 0x37;
    *(uint8_t*)0x7fff001fed42 = 0x44;
    *(uint8_t*)0x7fff001fed41 = 0x42;
    *(uint64_t*)0x7fff001fed40 = v8212;

    // 0x1424d5375: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8377;

    // 0x1424d53b8: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x9;
    *(uint8_t*)0x7fff001fed7e = 0x62;
    *(uint8_t*)0x7fff001fed7d = 0x46;
    *(uint8_t*)0x7fff001fed7c = 0x1e;
    *(uint64_t*)0x7fff001fed78 = v8457;

    // 0x1424d53c8: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8479;

    // 0x1424d5427: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v8596;

    // 0x1424d5460: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8660;

    // 0x1424d546e: mov qword ptr [rbp - 0xe8], r11
    *(uint8_t*)0x7fff001fed4f = 0x6d;
    *(uint8_t*)0x7fff001fed4e = 0xbb;
    *(uint8_t*)0x7fff001fed4d = 0xeb;
    *(uint8_t*)0x7fff001fed4c = 0x9c;
    *(uint8_t*)0x7fff001fed4b = 0x19;
    *(uint8_t*)0x7fff001fed4a = 0x25;
    *(uint8_t*)0x7fff001fed49 = 0xf1;
    *(uint64_t*)0x7fff001fed48 = v8689;

    // 0x1424d5567: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8965;

    // 0x1424d5586: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8809;

    // 0x1424d55bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7ccb4f18a6c850b9;

    // 0x1424d55d1: mov byte ptr [r10 + r11], cl
    *(uint8_t*)0x7fff001ff026 = 0x0;

    // 0x1424d5608: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9140;

    // 0x1424d5663: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = t499;
    *(uint8_t*)0x7fff001fed66 = t500;
    *(uint8_t*)0x7fff001fed65 = t501;
    *(uint8_t*)0x7fff001fed64 = t502;
    *(uint8_t*)0x7fff001fed63 = t503;
    *(uint8_t*)0x7fff001fed62 = t504;
    *(uint8_t*)0x7fff001fed61 = t505;
    *(uint64_t*)0x7fff001fed60 = v9284;

    // 0x1424d56e9: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x51;
    *(uint8_t*)0x7fff001fedbe = 0xb8;
    *(uint8_t*)0x7fff001fedbd = 0x2d;
    *(uint8_t*)0x7fff001fedbc = 0x4d;
    *(uint8_t*)0x7fff001fedbb = 0xec;
    *(uint8_t*)0x7fff001fedba = 0x30;
    *(uint8_t*)0x7fff001fedb9 = 0xd3;
    *(uint64_t*)0x7fff001fedb8 = v9435;

    // 0x1424d571d: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9488;

    // 0x1424d576c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9601;

    // 0x1424d5790: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t506;
    *(uint8_t*)0x7fff001fecd6 = t507;
    *(uint8_t*)0x7fff001fecd5 = t508;
    *(uint8_t*)0x7fff001fecd4 = t509;
    *(uint8_t*)0x7fff001fecd3 = t510;
    *(uint8_t*)0x7fff001fecd2 = t511;
    *(uint8_t*)0x7fff001fecd1 = t512;
    *(uint64_t*)0x7fff001fecd0 = v9671;

    // 0x1424d579e: mov edi, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x1424d57a6: and edi, esi
    *(bytes<0>*)<sym> = t514;

    // 0x1424d57ae: mov eax, r9d
    *(bytes<0>*)<sym> = t513;

    // 0x1424d57b1: and eax, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x1424d57b4: add eax, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1424d57b6: add r8d, r9d
    *(bytes<0>*)<sym> = t517;

    // 0x1424d57b9: and r8d, esi
    *(bytes<0>*)<sym> = t518;

    // 0x1424d57bc: neg eax
    *(bytes<0>*)<sym> = t519;

    // 0x1424d57be: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t520;

    // 0x1424d57c2: add r10d, 0x2173281
    *(bytes<0>*)<sym> = t521;

    // 0x1424d57c9: and r10d, esi
    *(bytes<0>*)<sym> = t522;

    // 0x1424d57d3: mov ebx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x1424d57d5: and ebx, esi
    *(bytes<0>*)<sym> = t524;

    // 0x1424d57e4: and esi, 0x2d6aacbe
    *(bytes<0>*)<sym> = t525;

    // 0x1424d57ec: cmp r10d, r8d
    *(bytes<0>*)<sym> = t526;

    // 0x1424d57f2: cmp r8d, edi
    *(bytes<0>*)<sym> = t527;

    // 0x1424d5807: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9841;

    // 0x1424d580e: adc eax, 0x16b5565f
    *(bytes<0>*)<sym> = t528;

    // 0x1424d5815: sub edi, esi
    *(bytes<0>*)<sym> = t529;

    // 0x1424d5817: sub edi, edx
    *(bytes<0>*)<sym> = t530;

    // 0x1424d5823: and r8d, r11d
    *(bytes<0>*)<sym> = t531;

    // 0x1424d5835: and eax, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x1424d5838: cmp r8d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x1424d5851: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001ff037 = t534;
    *(uint8_t*)0x7fff001ff036 = t535;
    *(uint8_t*)0x7fff001ff035 = t536;
    *(uint8_t*)0x7fff001ff034 = t537;
    *(uint8_t*)0x7fff001ff033 = t538;
    *(uint8_t*)0x7fff001ff032 = t539;
    *(uint8_t*)0x7fff001ff031 = t540;
    *(uint64_t*)0x7fff001ff030 = v9948;

    // 0x1424d5855: or esi, edx
    *(bytes<0>*)<sym> = t541;

    // 0x1424d5857: neg esi
    *(bytes<0>*)<sym> = t542;

    // 0x1424d5859: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t543;

    // 0x1424d586c: cmp eax, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x1424d5879: movzx eax, dil
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x1424d589e: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = t547;
    *(uint8_t*)0x7fff001fee2e = t548;
    *(uint8_t*)0x7fff001fee2d = t549;
    *(uint8_t*)0x7fff001fee2c = t550;
    *(uint8_t*)0x7fff001fee2b = t551;
    *(uint8_t*)0x7fff001fee2a = t552;
    *(uint8_t*)0x7fff001fee29 = t553;
    *(uint64_t*)0x7fff001fee28 = v10087;

    // 0x1424d58b3: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = t554;
    *(uint8_t*)0x7fff001fed26 = t555;
    *(uint8_t*)0x7fff001fed25 = t556;
    *(uint8_t*)0x7fff001fed24 = t557;
    *(uint8_t*)0x7fff001fed23 = t558;
    *(uint8_t*)0x7fff001fed22 = t559;
    *(uint8_t*)0x7fff001fed21 = t560;
    *(uint64_t*)0x7fff001fed20 = v10119;

    // 0x1424d58ba: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t561;
    *(uint8_t*)0x7fff001fed6e = t562;
    *(uint8_t*)0x7fff001fed6d = t563;
    *(uint8_t*)0x7fff001fed6c = t564;
    *(uint8_t*)0x7fff001fed6b = t565;
    *(uint8_t*)0x7fff001fed6a = t566;
    *(uint8_t*)0x7fff001fed69 = t567;
    *(uint64_t*)0x7fff001fed68 = v10064;

    // 0x1424d58e7: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t568;
    *(uint8_t*)0x7fff001fed16 = t569;
    *(uint8_t*)0x7fff001fed15 = t570;
    *(uint8_t*)0x7fff001fed14 = t571;
    *(uint8_t*)0x7fff001fed13 = t572;
    *(uint8_t*)0x7fff001fed12 = t573;
    *(uint8_t*)0x7fff001fed11 = t574;
    *(uint64_t*)0x7fff001fed10 = v10197;

    // 0x1424d5916: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t575;
    *(uint8_t*)0x7fff001fedf6 = t576;
    *(uint8_t*)0x7fff001fedf5 = t577;
    *(uint8_t*)0x7fff001fedf4 = t578;
    *(uint8_t*)0x7fff001fedf3 = t496;
    *(uint8_t*)0x7fff001fedf2 = t497;
    *(uint8_t*)0x7fff001fedf1 = t498;
    *(uint64_t*)0x7fff001fedf0 = v10073;

    // 0x1424d5956: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t579;
    *(uint8_t*)0x7fff001fecde = t580;
    *(uint8_t*)0x7fff001fecdd = t581;
    *(uint8_t*)0x7fff001fecdc = t582;
    *(uint8_t*)0x7fff001fecdb = t583;
    *(uint8_t*)0x7fff001fecda = t584;
    *(uint8_t*)0x7fff001fecd9 = t585;
    *(uint64_t*)0x7fff001fecd8 = v10341;

    // 0x1424d59b9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t586;
    *(uint8_t*)0x7fff001fed2e = t587;
    *(uint8_t*)0x7fff001fed2d = t588;
    *(uint8_t*)0x7fff001fed2c = t589;
    *(uint8_t*)0x7fff001fed2b = t590;
    *(uint8_t*)0x7fff001fed2a = t591;
    *(uint8_t*)0x7fff001fed29 = t592;
    *(uint64_t*)0x7fff001fed28 = v10465;

    // 0x1424d5a00: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10330;

    // 0x1424d5a0b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t593;
    *(uint8_t*)0x7fff001feda6 = t594;
    *(uint8_t*)0x7fff001feda5 = t595;
    *(uint8_t*)0x7fff001feda4 = t596;
    *(uint8_t*)0x7fff001feda3 = t597;
    *(uint8_t*)0x7fff001feda2 = t598;
    *(uint8_t*)0x7fff001feda1 = t599;
    *(uint64_t*)0x7fff001feda0 = v10565;

    // 0x1424d5a66: mov dword ptr [rbp - 0x100], edx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint32_t*)0x7fff001fed30 = 0x1ff000;

    // 0x1424d5a7e: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1;
    *(uint8_t*)0x7fff001fed71 = 0xff;
    *(uint64_t*)0x7fff001fed70 = v10672;

    // 0x1424d5a8a: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint32_t*)0x7fff001fed78 = 0x1fffc;

    // 0x1424d5a9f: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xc2bf9bf2;

    // 0x1424d5abf: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10777;

    // 0x1424d5acd: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0xd401fbc3;

    // 0x1424d5ad4: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2bfe043d;

    // 0x1424d5b43: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t600;
    *(uint8_t*)0x7fff001fedae = t601;
    *(uint8_t*)0x7fff001fedad = t602;
    *(uint8_t*)0x7fff001fedac = t603;
    *(uint8_t*)0x7fff001fedab = t604;
    *(uint8_t*)0x7fff001fedaa = t605;
    *(uint8_t*)0x7fff001feda9 = t606;
    *(uint64_t*)0x7fff001feda8 = v10957;

    // 0x1424d5b6d: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d5b75: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x1424d5ba7: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d5bad: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d5bc1: test ecx, 0x3ffc0001
    *(bytes<0>*)<sym> = 0x3ffc0001;

    // 0x1424d5bcc: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x1424d5c4e: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1424d5c57: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1424d5c8a: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0xffff4000;

    // 0x1424d5c93: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = 0xc000;

    // 0x1424d5ca0: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0xffff4000;

    // 0x1424d5cab: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7fff4000;

    // 0x1424d5d01: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t607;
    *(uint8_t*)0x7fff001fed96 = t608;
    *(uint8_t*)0x7fff001fed95 = t609;
    *(uint8_t*)0x7fff001fed94 = t610;
    *(uint8_t*)0x7fff001fed93 = t611;
    *(uint8_t*)0x7fff001fed92 = t612;
    *(uint8_t*)0x7fff001fed91 = t613;
    *(uint64_t*)0x7fff001fed90 = v11653;

    // 0x1424d5d66: cmp dword ptr [rbp - 0x100], edx
    *(bytes<0>*)<sym> = 0xfd3fdc9e;

    // 0x1424d5d82: mov qword ptr [r14 + r11 - 0xc0], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11764;

    // 0x1424d5db3: cmp dword ptr [rbp - 0xb8], ebx
    *(bytes<0>*)<sym> = 0xcbfdfbc2;

    // 0x1424d5dbc: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3402043e;

    // 0x1424d5e3b: add ecx, 0x10
    *(bytes<0>*)<sym> = t614;

    // 0x1424d5e3e: and ecx, eax
    *(bytes<0>*)<sym> = t615;

    // 0x1424d5e42: cmp ecx, 0x10
    *(bytes<0>*)<sym> = t616;

    // 0x1424d5e4f: add edi, edx
    *(bytes<0>*)<sym> = t617;

    // 0x1424d5e5b: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t618;

    // 0x1424d5e6f: movzx edx, dl
    *(bytes<0>*)<sym> = t619;
    *(bytes<0>*)<sym> = t620;

    // 0x1424d5eb5: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t621;
    *(uint8_t*)0x7fff001fed0e = t622;
    *(uint8_t*)0x7fff001fed0d = t623;
    *(uint8_t*)0x7fff001fed0c = t624;
    *(uint8_t*)0x7fff001fed0b = t625;
    *(uint8_t*)0x7fff001fed0a = t626;
    *(uint8_t*)0x7fff001fed09 = t627;
    *(uint64_t*)0x7fff001fed08 = v12209;

    // 0x1424d5f3e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t628;
    *(uint8_t*)0x7fff001fee06 = t629;
    *(uint8_t*)0x7fff001fee05 = t630;
    *(uint8_t*)0x7fff001fee04 = t631;
    *(uint8_t*)0x7fff001fee03 = t632;
    *(uint8_t*)0x7fff001fee02 = t633;
    *(uint8_t*)0x7fff001fee01 = t634;
    *(uint64_t*)0x7fff001fee00 = v12362;

    // 0x1424d5f5e: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t635;
    *(uint8_t*)0x7fff001fee2e = t636;
    *(uint8_t*)0x7fff001fee2d = t637;
    *(uint8_t*)0x7fff001fee2c = t638;
    *(uint8_t*)0x7fff001fee2b = t639;
    *(uint8_t*)0x7fff001fee2a = t640;
    *(uint8_t*)0x7fff001fee29 = t641;
    *(uint64_t*)0x7fff001fee28 = v12398;

    // 0x1424d5fa9: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d5faf: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x3f55a2b7;

    // 0x1424d5fd2: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x8f54beb2;

    // 0x1424d5ffb: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d6009: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424d6028: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x7b5ff9b8;

    // 0x1424d6033: cmp eax, r9d
    *(bytes<0>*)<sym> = 0xfb5ff9b8;

    // 0x1424d603e: cmp r9d, edi
    *(bytes<0>*)<sym> = 0xd65c2777;

    // 0x1424d604f: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t642;
    *(uint8_t*)0x7fff001fee46 = t643;
    *(uint8_t*)0x7fff001fee45 = t644;
    *(uint8_t*)0x7fff001fee44 = t645;
    *(uint8_t*)0x7fff001fee43 = t646;
    *(uint8_t*)0x7fff001fee42 = t647;
    *(uint8_t*)0x7fff001fee41 = t648;
    *(uint64_t*)0x7fff001fee40 = v12787;

    // 0x1424d6059: mov qword ptr [r9 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t649;
    *(uint8_t*)0x7fff001fee4e = t650;
    *(uint8_t*)0x7fff001fee4d = t651;
    *(uint8_t*)0x7fff001fee4c = t652;
    *(uint8_t*)0x7fff001fee4b = t653;
    *(uint8_t*)0x7fff001fee4a = t654;
    *(uint8_t*)0x7fff001fee49 = t655;
    *(uint64_t*)0x7fff001fee48 = v12800;

    // 0x1424d6064: mov qword ptr [r9 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t656;
    *(uint8_t*)0x7fff001fee76 = t657;
    *(uint8_t*)0x7fff001fee75 = t658;
    *(uint8_t*)0x7fff001fee74 = t659;
    *(uint8_t*)0x7fff001fee73 = t660;
    *(uint8_t*)0x7fff001fee72 = t661;
    *(uint8_t*)0x7fff001fee71 = t662;
    *(uint64_t*)0x7fff001fee70 = v12813;

    // 0x1424d606f: mov qword ptr [r9 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t663;
    *(uint8_t*)0x7fff001fee8e = t664;
    *(uint8_t*)0x7fff001fee8d = t665;
    *(uint8_t*)0x7fff001fee8c = t666;
    *(uint8_t*)0x7fff001fee8b = t667;
    *(uint8_t*)0x7fff001fee8a = t668;
    *(uint8_t*)0x7fff001fee89 = t669;
    *(uint64_t*)0x7fff001fee88 = v12826;

    // 0x1424d607a: mov qword ptr [r9 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t670;
    *(uint8_t*)0x7fff001fee96 = t671;
    *(uint8_t*)0x7fff001fee95 = t672;
    *(uint8_t*)0x7fff001fee94 = t673;
    *(uint8_t*)0x7fff001fee93 = t674;
    *(uint8_t*)0x7fff001fee92 = t675;
    *(uint8_t*)0x7fff001fee91 = t676;
    *(uint64_t*)0x7fff001fee90 = v12839;

    // 0x1424d6085: mov qword ptr [r9 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t677;
    *(uint8_t*)0x7fff001feece = t678;
    *(uint8_t*)0x7fff001feecd = t679;
    *(uint8_t*)0x7fff001feecc = t680;
    *(uint8_t*)0x7fff001feecb = t681;
    *(uint8_t*)0x7fff001feeca = t682;
    *(uint8_t*)0x7fff001feec9 = t683;
    *(uint64_t*)0x7fff001feec8 = v12852;

    // 0x1424d6093: mov qword ptr [r9 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t684;
    *(uint8_t*)0x7fff001feeee = t685;
    *(uint8_t*)0x7fff001feeed = t686;
    *(uint8_t*)0x7fff001feeec = t687;
    *(uint8_t*)0x7fff001feeeb = t688;
    *(uint8_t*)0x7fff001feeea = t689;
    *(uint8_t*)0x7fff001feee9 = t690;
    *(uint64_t*)0x7fff001feee8 = v12865;

    // 0x1424d60a1: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t691;
    *(uint8_t*)0x7fff001fef2e = t692;
    *(uint8_t*)0x7fff001fef2d = t693;
    *(uint8_t*)0x7fff001fef2c = t694;
    *(uint8_t*)0x7fff001fef2b = t695;
    *(uint8_t*)0x7fff001fef2a = t696;
    *(uint8_t*)0x7fff001fef29 = t697;
    *(uint64_t*)0x7fff001fef28 = v12878;

    // 0x1424d60a8: mov qword ptr [r9 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t698;
    *(uint8_t*)0x7fff001fef36 = t699;
    *(uint8_t*)0x7fff001fef35 = t700;
    *(uint8_t*)0x7fff001fef34 = t701;
    *(uint8_t*)0x7fff001fef33 = t702;
    *(uint8_t*)0x7fff001fef32 = t703;
    *(uint8_t*)0x7fff001fef31 = t704;
    *(uint64_t*)0x7fff001fef30 = v12011;

    // 0x1424d60b6: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t705;
    *(uint8_t*)0x7fff001fef3e = t706;
    *(uint8_t*)0x7fff001fef3d = t707;
    *(uint8_t*)0x7fff001fef3c = t708;
    *(uint8_t*)0x7fff001fef3b = t709;
    *(uint8_t*)0x7fff001fef3a = t710;
    *(uint8_t*)0x7fff001fef39 = t711;
    *(uint64_t*)0x7fff001fef38 = v12902;

    // 0x1424d60c1: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t712;
    *(uint8_t*)0x7fff001fef46 = t713;
    *(uint8_t*)0x7fff001fef45 = t714;
    *(uint8_t*)0x7fff001fef44 = t715;
    *(uint8_t*)0x7fff001fef43 = t716;
    *(uint8_t*)0x7fff001fef42 = t717;
    *(uint8_t*)0x7fff001fef41 = t718;
    *(uint64_t*)0x7fff001fef40 = v12915;

    // 0x1424d60cf: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t719;
    *(uint8_t*)0x7fff001fef66 = t720;
    *(uint8_t*)0x7fff001fef65 = t721;
    *(uint8_t*)0x7fff001fef64 = t722;
    *(uint8_t*)0x7fff001fef63 = t723;
    *(uint8_t*)0x7fff001fef62 = t724;
    *(uint8_t*)0x7fff001fef61 = t725;
    *(uint64_t*)0x7fff001fef60 = v12936;

    // 0x1424d6141: mov qword ptr [r9 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t726;
    *(uint8_t*)0x7fff001fef96 = t727;
    *(uint8_t*)0x7fff001fef95 = t728;
    *(uint8_t*)0x7fff001fef94 = t729;
    *(uint8_t*)0x7fff001fef93 = t730;
    *(uint8_t*)0x7fff001fef92 = t731;
    *(uint8_t*)0x7fff001fef91 = t732;
    *(uint64_t*)0x7fff001fef90 = v13064;

    // 0x1424d61aa: mov qword ptr [r9 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t733;
    *(uint8_t*)0x7fff001fef9e = t734;
    *(uint8_t*)0x7fff001fef9d = t735;
    *(uint8_t*)0x7fff001fef9c = t736;
    *(uint8_t*)0x7fff001fef9b = t737;
    *(uint8_t*)0x7fff001fef9a = t738;
    *(uint8_t*)0x7fff001fef99 = t739;
    *(uint64_t*)0x7fff001fef98 = v13173;

    // 0x1424d620a: mov qword ptr [r9 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t740;
    *(uint8_t*)0x7fff001fefb6 = t741;
    *(uint8_t*)0x7fff001fefb5 = t742;
    *(uint8_t*)0x7fff001fefb4 = t743;
    *(uint8_t*)0x7fff001fefb3 = t744;
    *(uint8_t*)0x7fff001fefb2 = t745;
    *(uint8_t*)0x7fff001fefb1 = t746;
    *(uint64_t*)0x7fff001fefb0 = v13314;

    // 0x1424d626a: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t747;
    *(uint8_t*)0x7fff001fefde = t748;
    *(uint8_t*)0x7fff001fefdd = t749;
    *(uint8_t*)0x7fff001fefdc = t750;
    *(uint8_t*)0x7fff001fefdb = t751;
    *(uint8_t*)0x7fff001fefda = t752;
    *(uint8_t*)0x7fff001fefd9 = t753;
    *(uint64_t*)0x7fff001fefd8 = v13425;

    // 0x1424d628c: mov qword ptr [r9 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v13455;

    // 0x1424d62c3: mov qword ptr [r9 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v13508;

    // 0x1403b095d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1403b0962;

    // 0x1403b096a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x1403b096e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t754;
    *(uint8_t*)0x7fff001feff6 = t755;
    *(uint8_t*)0x7fff001feff5 = t756;
    *(uint8_t*)0x7fff001feff4 = t757;
    *(uint8_t*)0x7fff001feff3 = t758;
    *(uint8_t*)0x7fff001feff2 = t759;
    *(uint8_t*)0x7fff001feff1 = t760;
    *(uint64_t*)0x7fff001feff0 = v13679;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t761;
    *(uint8_t*)0x7fff001fefee = t762;
    *(uint8_t*)0x7fff001fefed = t763;
    *(uint8_t*)0x7fff001fefec = t764;
    *(uint8_t*)0x7fff001fefeb = t765;
    *(uint8_t*)0x7fff001fefea = t766;
    *(uint8_t*)0x7fff001fefe9 = t767;
    *(uint64_t*)0x7fff001fefe8 = v13687;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t768;
    *(uint8_t*)0x7fff001fefe6 = t769;
    *(uint8_t*)0x7fff001fefe5 = t770;
    *(uint8_t*)0x7fff001fefe4 = t771;
    *(uint8_t*)0x7fff001fefe3 = t772;
    *(uint8_t*)0x7fff001fefe2 = t773;
    *(uint8_t*)0x7fff001fefe1 = t774;
    *(uint64_t*)0x7fff001fefe0 = v13719;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t775;
    *(uint8_t*)0x7fff001fefde = t776;
    *(uint8_t*)0x7fff001fefdd = t777;
    *(uint8_t*)0x7fff001fefdc = t778;
    *(uint8_t*)0x7fff001fefdb = t779;
    *(uint8_t*)0x7fff001fefda = t780;
    *(uint8_t*)0x7fff001fefd9 = t781;
    *(uint64_t*)0x7fff001fefd8 = v13717;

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
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t786;
    *(uint8_t*)0x0 = t786;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t787;
    *(uint8_t*)0x0 = t787;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;
```
