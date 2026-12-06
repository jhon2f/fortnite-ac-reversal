# Devirtualized pseudocode — chain driver_1403cc30c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cc30c` |
| seed | `0xca27070b821c312e` |
| insns_emulated | `3330` |
| expected_insns | `3269` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140437f65` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2961 |
| raw mem_writes | 3015 |
| stmts after lifting | 5976 |
| constant-only writes before fold | 3880 |
| constant-only writes after fold  | 3880 |
| byte-stores coalesced | 305 |
| stmts killed by DCE | 2808 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff190
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5036 * v3807)
    t2 = zext<?>(v5044)
    t3 = zext<?>(v5047)
    t4 = zext<?>(v5055)
    t5 = zext<?>(v5058)
    t6 = zext<?>(v5066)
    t7 = zext<?>(v5069)
    t8 = zext<?>(v5078)
    t9 = (v5095 >> 0x1e)
   t10 = zext<?>(v5115)
   t11 = zext<?>(v5118)
   t12 = zext<?>(v5151)
   t13 = zext<?>(v5156)
   t14 = concat(0x0, ((v5173 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v5181)
   t16 = (v5190 << 0x1e)
   t17 = (v5079 | v5192)
   t18 = (v5213 >> 0x3c)
   t19 = concat(0x0, extract<7:0>(v5215))
   t20 = concat(extract<63:8>(v5119), 0x0)
   t21 = concat(0x0, ((v5268 == 1) ? 0x1 : 0x0))
   t22 = concat(0x0, (((v5173 == 1) ? 0x1 : 0x0) & ((v5268 == 1) ? 0x1 : 0x0)))
   t23 = concat(0x0, ((((v5173 == 1) ? 0x1 : 0x0) & ((v5268 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5215)))
   t24 = zext<?>(v5296)
   t25 = (v5297 << 0x3c)
   t26 = (v5199 & v5306)
   t27 = (v5308 | v5299)
   t28 = (v5344 - v5315)
   t29 = zext<?>(v5511)
   t30 = zext<?>(v5514)
   t31 = zext<?>(v5522)
   t32 = zext<?>(v5525)
   t33 = zext<?>(v5534)
   t34 = concat(0x0, (((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v5590)
   t36 = zext<?>(v5607)
   t37 = concat(0x0, ((v5624 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5632)
   t39 = (v5641 << 0x1e)
   t40 = (v5535 | v5643)
   t41 = concat(0x0, (((~(v5676) & ~(v5680)) == 1) ? 0x1 : 0x0))
   t42 = concat(extract<63:8>(v5608), ((v5689 == 1) ? 0x1 : 0x0))
   t43 = concat(0x0, ((((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0) & ((v5689 == 1) ? 0x1 : 0x0)))
   t44 = concat(0x0, (((((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0) & ((v5689 == 1) ? 0x1 : 0x0)) | (((~(v5676) & ~(v5680)) == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((v5712 == 1) ? 0x1 : 0x0))
   t46 = concat(0x0, (((v5624 == 1) ? 0x1 : 0x0) & ((v5712 == 1) ? 0x1 : 0x0)))
   t47 = concat(0x0, ((((v5624 == 1) ? 0x1 : 0x0) & ((v5712 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5215)))
   t48 = concat(0x0, (((((v5624 == 1) ? 0x1 : 0x0) & ((v5712 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5215)) + (((((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0) & ((v5689 == 1) ? 0x1 : 0x0)) | (((~(v5676) & ~(v5680)) == 1) ? 0x1 : 0x0))))
   t49 = (v5650 & v5739)
   t50 = zext<?>(v5749)
   t51 = (v5750 << 0x3c)
   t52 = (v5741 | v5752)
   t53 = (v5777 - v5759)
   t54 = concat(extract<63:8>(v5759), 0x0)
   t55 = (v6222 ^ v6218)
   t56 = (v6224 * v6218)
   t57 = (v6235 >> 0x3c)
   t58 = (v6244 >> 0x20)
   t59 = (v6246 >> (zext<64>(extract<7:0>(v6237)) & 0x3f))
   t60 = (v6253 ^ v6231)
   t61 = (v6270 * v6218)
   t62 = (v6283 ^ v6281)
   t63 = (v6285 * v6281)
   t64 = (v6296 >> 0x3c)
   t65 = (v6305 >> 0x20)
   t66 = (v6307 >> (zext<64>(extract<7:0>(v6298)) & 0x3f))
   t67 = (v6314 ^ v6292)
   t68 = (v6321 * v6281)
   t69 = (v6328 ^ v6277)
   t70 = (v6220 ^ v6339)
   t71 = (v6343 * v6339)
   t72 = (v6354 >> 0x3c)
   t73 = (v6363 >> 0x20)
   t74 = (v6365 >> (zext<64>(extract<7:0>(v6356)) & 0x3f))
   t75 = (v6379 ^ v6332)
   t76 = (v6372 ^ v6350)
   t77 = (v6388 * v6339)
   t78 = (v6395 ^ v6277)
   t79 = (v6417 ^ v6399)
   t80 = (v6419 | v6381)
   t81 = concat(0x0, ((v6483 == 1) ? 0x1 : 0x0))
   t82 = (v6341 ^ v6498)
   t83 = (v6500 * v6498)
   t84 = (v6511 >> 0x3c)
   t85 = (v6520 >> 0x20)
   t86 = (v6522 >> (zext<64>(extract<7:0>(v6513)) & 0x3f))
   t87 = (v6529 ^ v6507)
   t88 = (v6544 * v6498)
   t89 = (v6551 ^ v6277)
   t90 = (v6562 ^ v6555)
   t91 = concat(0x0, ((v6569 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v6586)
   t93 = (v6262 * v6587)
   t94 = (v6605 + v6465)
   t95 = (v6609 - v6467)
   t96 = (v7163 * v7179)
   t97 = (v7181 + v7136)
   t98 = (v7185 - v7175)
   t99 = (v7515 ^ v7513)
  t100 = (v7517 * v7513)
  t101 = (v7528 >> 0x3c)
  t102 = (v7537 >> 0x20)
  t103 = (v7539 >> (zext<64>(extract<7:0>(v7530)) & 0x3f))
  t104 = (v7546 ^ v7524)
  t105 = (v7553 * v7513)
  t106 = (v7560 ^ v6277)
  t107 = (v7564 - v7623)
  t108 = (v7639 + v7631)
  t109 = (v8743 ^ v8751)
  t110 = (v8760 - v8753)
  t111 = (v8753 + v8772)
  t112 = (v8762 - v8772)
  t113 = (v8803 ^ v8751)
  t114 = (v8820 - v8776)
  t115 = (v8822 + v4805)
  t116 = (v8838 + v8784)
  t117 = (v8811 - v8776)
  t118 = (v8874 - v8776)
  t119 = (v8938 + v8930)
  t120 = (v9062 - v9055)
  t121 = (v9072 + v9064)
  t122 = (v9082 | v6478)
  t123 = concat(0xdfaee2ff26fb3e, ((v9089 == 0) ? 0x1 : 0x0))
  t124 = concat(0xdfaee2ff26fb3e, (((v9089 == 0) ? 0x1 : 0x0) | 0x1))
  t125 = zext<?>(v9156)
  t126 = (v9166 * v9074)
  t127 = (v9179 - v9173)
  t128 = (v9197 + v9195)
  t129 = (v9074 - v9173)
  t130 = (v9173 + v9055)
  t131 = (v9243 + v9235)
  t132 = (v9285 - v8818)
  t133 = (v9287 - v9278)
  t134 = (v9316 + v9308)
  t135 = (v9318 * v9326)
  t136 = (v9339 + v9333)
  t137 = (v9368 - v9366)
  t138 = (v9370 * v9326)
  t139 = (v9378 + v9366)
  t140 = (v9993 - v9986)
  t141 = (v10003 + v9995)
  t142 = (v10005 * v9326)
  t143 = (v10019 + v10013)
  t144 = (v10215 - v10208)
  t145 = (v10217 + v10225)
  t146 = (v10208 + v10248)
  t147 = (v10260 - v10252)
  t148 = (v10270 + v10262)
  t149 = (v10227 - v10284)
  t150 = (v10306 - v10252)
  t151 = (v10324 + v10225)
  t152 = (v10388 + v10380)
  t153 = (v11040 * v11954)
  t154 = concat(extract<63:8>(v11962), 0x0)
  t155 = (v12914 ^ v12910)
  t156 = (v12916 * v12910)
  t157 = (v12927 >> 0x3c)
  t158 = (v12936 >> 0x20)
  t159 = (v12938 >> (zext<64>(extract<7:0>(v12929)) & 0x3f))
  t160 = (v12954 ^ v12952)
  t161 = (v12958 * v12952)
  t162 = (v12969 >> 0x3c)
  t163 = (v12978 >> 0x20)
  t164 = (v12980 >> (zext<64>(extract<7:0>(v12971)) & 0x3f))
  t165 = (v12945 ^ v12923)
  t166 = (v12994 * v12910)
  t167 = (v12987 ^ v12965)
  t168 = (v13005 * v12952)
  t169 = (v13012 ^ v13001)
  t170 = concat(0x9d2eb4023535ec, ((v13095 == 1) ? 0x1 : 0x0))
  t171 = (v13105 ^ v13103)
  t172 = (v13107 * v13103)
  t173 = (v13118 >> 0x3c)
  t174 = (v13127 >> 0x20)
  t175 = (v13129 >> (zext<64>(extract<7:0>(v13120)) & 0x3f))
  t176 = (v13136 ^ v13114)
  t177 = (v13143 * v13103)
  t178 = (v13150 ^ v13001)
  t179 = concat(0x0, ((v13176 == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v13180)
  t181 = (v13192 ^ v13190)
  t182 = (v13194 * v13190)
  t183 = (v13205 >> 0x3c)
  t184 = (v13214 >> 0x20)
  t185 = (v13216 >> (zext<64>(extract<7:0>(v13207)) & 0x3f))
  t186 = (v13223 ^ v13201)
  t187 = (v13230 * v13190)
  t188 = concat(0x9d2eb4023535ec, (((v13095 == 1) ? 0x1 : 0x0) & ((v13176 == 1) ? 0x1 : 0x0)))
  t189 = (v13237 ^ v13001)
  t190 = concat(0x0, ((v13277 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v13281)
  t192 = (v13293 ^ v13291)
  t193 = (v13295 * v13291)
  t194 = (v13306 >> 0x3c)
  t195 = (v13315 >> 0x20)
  t196 = (v13317 >> (zext<64>(extract<7:0>(v13308)) & 0x3f))
  t197 = (v13324 ^ v13302)
  t198 = (v13331 * v13291)
  t199 = (v13338 ^ v13001)
  t200 = (v13360 - v12902)
  t201 = (v13429 + v13370)
  t202 = (v13967 - v13969)
  t203 = (v14025 ^ v11105)
  t204 = (v14034 - v13969)
  t205 = (v14021 + v13969)
  t206 = (v14036 - v14021)
  t207 = (v13971 - v14021)
  t208 = (v14144 - v14137)
  t209 = (v14154 + v14146)
  t210 = (v14204 + v14198)
  t211 = (v14231 * v14233)
  t212 = (v14241 * v14233)
  t213 = (v14235 + v14263)
  t214 = (v14248 - v14263)
  t215 = (v14348 - v11349)
  t216 = (v14350 + v14358)
  t217 = (v14400 - v14416)
  t218 = zext<?>(v14485)
  t219 = concat(extract<63:8>(v14486), (((v13277 == 1) ? 0x1 : 0x0) & ((v13095 == 1) ? 0x1 : 0x0)))
  t220 = concat(extract<63:8>(v14486), 0x0)
  t221 = zext<?>(v14506)
  t222 = (v15016 - v15008)
  t223 = (v15018 + v15026)
  t224 = (v15042 - v15008)
  t225 = (v15044 - v15038)
  t226 = (v15052 + v15026)
  t227 = (v15028 - v15038)
  t228 = (v15038 + v15008)
  t229 = (v15108 + v15100)
  t230 = (v15282 + v13342)
  t231 = (v15320 + v15312)
  t232 = zext<?>(v15626)
  t233 = zext<?>(v15777)
  t234 = zext<?>(v15838)
  t235 = zext<?>(v15869)
  t236 = zext<?>(v15900)
  t237 = zext<?>(v16171)
  t238 = zext<?>(v16232)
  t239 = zext<?>(v16323)
  t240 = (v19233 - v19235)
  t241 = (v19251 * v19235)
  t242 = (v19271 - v19235)
  t243 = (v19405 * v19407)
  t244 = (v19421 * v19419)
  t245 = (v19423 + v19409)
  t246 = (v19415 * v19403)
  t247 = (v19439 * v19407)
  t248 = (v19407 * v19419)
  t249 = (v19451 + v19435)
  t250 = (v19445 + v19435)
  t251 = (v19645 - v19647)
  t252 = (v19688 - v19647)
  t253 = (v19690 - v19684)
  t254 = (v19946 + v19684)
  t255 = extract<63:56>(v2048)
  t256 = extract<55:48>(v2048)
  t257 = extract<47:40>(v2048)
  t258 = extract<39:32>(v2048)
  t259 = extract<31:24>(v2048)
  t260 = extract<23:16>(v2048)
  t261 = extract<15:8>(v2048)
  t262 = extract<63:56>(v2050)
  t263 = extract<55:48>(v2050)
  t264 = extract<47:40>(v2050)
  t265 = extract<39:32>(v2050)
  t266 = extract<31:24>(v2050)
  t267 = extract<23:16>(v2050)
  t268 = extract<15:8>(v2050)
  t269 = extract<63:56>(v2054)
  t270 = extract<55:48>(v2054)
  t271 = extract<47:40>(v2054)
  t272 = extract<39:32>(v2054)
  t273 = extract<31:24>(v2054)
  t274 = extract<23:16>(v2054)
  t275 = extract<15:8>(v2054)
  t276 = extract<63:56>(v2058)
  t277 = extract<55:48>(v2058)
  t278 = extract<47:40>(v2058)
  t279 = extract<39:32>(v2058)
  t280 = extract<31:24>(v2058)
  t281 = extract<23:16>(v2058)
  t282 = extract<15:8>(v2058)
  t283 = extract<63:56>(v2056)
  t284 = extract<55:48>(v2056)
  t285 = extract<47:40>(v2056)
  t286 = extract<39:32>(v2056)
  t287 = extract<31:24>(v2056)
  t288 = extract<23:16>(v2056)
  t289 = extract<15:8>(v2056)
  t290 = extract<63:56>(v2051)
  t291 = extract<55:48>(v2051)
  t292 = extract<47:40>(v2051)
  t293 = extract<39:32>(v2051)
  t294 = extract<31:24>(v2051)
  t295 = extract<23:16>(v2051)
  t296 = extract<15:8>(v2051)
  t297 = extract<63:56>(v2053)
  t298 = extract<55:48>(v2053)
  t299 = extract<47:40>(v2053)
  t300 = extract<39:32>(v2053)
  t301 = extract<31:24>(v2053)
  t302 = extract<23:16>(v2053)
  t303 = extract<15:8>(v2053)
  t304 = extract<63:56>(v2055)
  t305 = extract<55:48>(v2055)
  t306 = extract<47:40>(v2055)
  t307 = extract<39:32>(v2055)
  t308 = extract<31:24>(v2055)
  t309 = extract<23:16>(v2055)
  t310 = extract<15:8>(v2055)
  t311 = extract<63:56>(v2057)
  t312 = extract<55:48>(v2057)
  t313 = extract<47:40>(v2057)
  t314 = extract<39:32>(v2057)
  t315 = extract<31:24>(v2057)
  t316 = extract<23:16>(v2057)
  t317 = extract<15:8>(v2057)
  t318 = extract<63:56>(v2403)
  t319 = extract<55:48>(v2403)
  t320 = extract<47:40>(v2403)
  t321 = extract<39:32>(v2403)
  t322 = extract<31:24>(v2403)
  t323 = extract<23:16>(v2403)
  t324 = extract<15:8>(v2403)
  t325 = extract<63:56>(v2059)
  t326 = extract<55:48>(v2059)
  t327 = extract<47:40>(v2059)
  t328 = extract<39:32>(v2059)
  t329 = extract<31:24>(v2059)
  t330 = extract<23:16>(v2059)
  t331 = extract<15:8>(v2059)
  t332 = extract<63:56>(v2049)
  t333 = extract<55:48>(v2049)
  t334 = extract<47:40>(v2049)
  t335 = extract<39:32>(v2049)
  t336 = extract<31:24>(v2049)
  t337 = extract<23:16>(v2049)
  t338 = extract<15:8>(v2049)
  t339 = extract<63:56>(v3807)
  t340 = extract<55:48>(v3807)
  t341 = extract<47:40>(v3807)
  t342 = extract<39:32>(v3807)
  t343 = extract<31:24>(v3807)
  t344 = extract<23:16>(v3807)
  t345 = extract<15:8>(v3807)
  t346 = extract<63:56>(v3820)
  t347 = extract<55:48>(v3820)
  t348 = extract<47:40>(v3820)
  t349 = extract<39:32>(v3820)
  t350 = extract<31:24>(v3820)
  t351 = extract<23:16>(v3820)
  t352 = extract<15:8>(v3820)
  t353 = extract<63:56>(v3833)
  t354 = extract<55:48>(v3833)
  t355 = extract<47:40>(v3833)
  t356 = extract<39:32>(v3833)
  t357 = extract<31:24>(v3833)
  t358 = extract<23:16>(v3833)
  t359 = extract<15:8>(v3833)
  t360 = extract<63:56>(v3846)
  t361 = extract<55:48>(v3846)
  t362 = extract<47:40>(v3846)
  t363 = extract<39:32>(v3846)
  t364 = extract<31:24>(v3846)
  t365 = extract<23:16>(v3846)
  t366 = extract<15:8>(v3846)
  t367 = extract<63:56>(v3859)
  t368 = extract<55:48>(v3859)
  t369 = extract<47:40>(v3859)
  t370 = extract<39:32>(v3859)
  t371 = extract<31:24>(v3859)
  t372 = extract<23:16>(v3859)
  t373 = extract<15:8>(v3859)
  t374 = extract<63:56>(v3872)
  t375 = extract<55:48>(v3872)
  t376 = extract<47:40>(v3872)
  t377 = extract<39:32>(v3872)
  t378 = extract<31:24>(v3872)
  t379 = extract<23:16>(v3872)
  t380 = extract<15:8>(v3872)
  t381 = extract<63:56>(v3885)
  t382 = extract<55:48>(v3885)
  t383 = extract<47:40>(v3885)
  t384 = extract<39:32>(v3885)
  t385 = extract<31:24>(v3885)
  t386 = extract<23:16>(v3885)
  t387 = extract<15:8>(v3885)
  t388 = extract<63:56>(v3898)
  t389 = extract<55:48>(v3898)
  t390 = extract<47:40>(v3898)
  t391 = extract<39:32>(v3898)
  t392 = extract<31:24>(v3898)
  t393 = extract<23:16>(v3898)
  t394 = extract<15:8>(v3898)
  t395 = extract<63:56>(v3937)
  t396 = extract<55:48>(v3937)
  t397 = extract<47:40>(v3937)
  t398 = extract<39:32>(v3937)
  t399 = extract<31:24>(v3937)
  t400 = extract<23:16>(v3937)
  t401 = extract<15:8>(v3937)
  t402 = extract<31:0>(v5038)
  t403 = (v5044 & 0x3fffffff)
  t404 = (v5055 & 0x3fffffff)
  t405 = (v5066 + 0x1c)
  t406 = (v5069 & 0x3fffffff)
  t407 = extract<63:56>(v5038)
  t408 = extract<55:48>(v5038)
  t409 = extract<47:40>(v5038)
  t410 = extract<39:32>(v5038)
  t411 = extract<31:24>(v5038)
  t412 = extract<23:16>(v5038)
  t413 = extract<15:8>(v5038)
  t414 = extract<31:0>(v5108)
  t415 = (v5115 & 0x3fffffff)
  t416 = (v5151 & 0x3fffffff)
  t417 = (v5078 - 0x1c)
  t418 = (v5151 + extract<31:0>(v5179))
  t419 = (v5181 & 0x3fffffff)
  t420 = ((((v5173 == 1) ? 0x1 : 0x0) & ((v5268 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5215))
  t421 = zext<?>(v5295)
  t422 = extract<31:0>(v5509)
  t423 = (v5511 & 0x3fffffff)
  t424 = (v5522 + 0x1c)
  t425 = (v5525 & 0x3fffffff)
  t426 = -(v5514)
  t427 = (extract<31:0>(v5108) + extract<31:0>(v5588))
  t428 = (0x3fffffff & v5590)
  t429 = (v5534 - 0x1c)
  t430 = (v5590 + extract<31:0>(v5630))
  t431 = -(v5607)
  t432 = (v5590 & 0x3fffffff)
  t433 = (v5632 & 0x3fffffff)
  t434 = (((((v5624 == 1) ? 0x1 : 0x0) & ((v5712 == 1) ? 0x1 : 0x0)) + extract<7:0>(v5215)) + (((((~(v5582) & ~(v5586)) == 1) ? 0x1 : 0x0) & ((v5689 == 1) ? 0x1 : 0x0)) | (((~(v5676) & ~(v5680)) == 1) ? 0x1 : 0x0)))
  t435 = zext<?>(v5748)
  t436 = extract<63:56>(v5759)
  t437 = extract<55:48>(v5759)
  t438 = extract<47:40>(v5759)
  t439 = extract<39:32>(v5759)
  t440 = extract<31:24>(v5759)
  t441 = extract<23:16>(v5759)
  t442 = extract<15:8>(v5759)
  t443 = extract<63:56>(v5787)
  t444 = extract<55:48>(v5787)
  t445 = extract<47:40>(v5787)
  t446 = extract<39:32>(v5787)
  t447 = extract<31:24>(v5787)
  t448 = extract<23:16>(v5787)
  t449 = extract<15:8>(v5787)
  t450 = extract<63:56>(v6277)
  t451 = extract<55:48>(v6277)
  t452 = extract<47:40>(v6277)
  t453 = extract<39:32>(v6277)
  t454 = extract<31:24>(v6277)
  t455 = extract<23:16>(v6277)
  t456 = extract<15:8>(v6277)
  t457 = extract<63:56>(v6478)
  t458 = extract<55:48>(v6478)
  t459 = extract<47:40>(v6478)
  t460 = extract<39:32>(v6478)
  t461 = extract<31:24>(v6478)
  t462 = extract<23:16>(v6478)
  t463 = extract<15:8>(v6478)
  t464 = extract<63:56>(v6564)
  t465 = extract<55:48>(v6564)
  t466 = extract<47:40>(v6564)
  t467 = extract<39:32>(v6564)
  t468 = extract<31:24>(v6564)
  t469 = extract<23:16>(v6564)
  t470 = extract<15:8>(v6564)
  t471 = (extract<31:0>(v6584) & extract<31:0>(v6496))
  t472 = extract<63:56>(v6587)
  t473 = extract<55:48>(v6587)
  t474 = extract<47:40>(v6587)
  t475 = extract<39:32>(v6587)
  t476 = extract<31:24>(v6586)
  t477 = extract<23:16>(v6586)
  t478 = extract<15:8>(v6586)
  t479 = extract<63:56>(v9045)
  t480 = extract<55:48>(v9045)
  t481 = extract<47:40>(v9045)
  t482 = extract<39:32>(v9045)
  t483 = extract<31:24>(v9045)
  t484 = extract<23:16>(v9045)
  t485 = extract<15:8>(v9045)
  t486 = (((v9089 == 0) ? 0x1 : 0x0) | 0x1)
  t487 = zext<?>(v9155)
  t488 = extract<63:56>(v9257)
  t489 = extract<55:48>(v9257)
  t490 = extract<47:40>(v9257)
  t491 = extract<39:32>(v9257)
  t492 = extract<31:24>(v9257)
  t493 = extract<23:16>(v9257)
  t494 = extract<15:8>(v9257)
  t495 = extract<63:56>(v9347)
  t496 = extract<55:48>(v9347)
  t497 = extract<47:40>(v9347)
  t498 = extract<39:32>(v9347)
  t499 = extract<31:24>(v9347)
  t500 = extract<23:16>(v9347)
  t501 = extract<15:8>(v9347)
  t502 = extract<63:56>(v9382)
  t503 = extract<55:48>(v9382)
  t504 = extract<47:40>(v9382)
  t505 = extract<39:32>(v9382)
  t506 = extract<31:24>(v9382)
  t507 = extract<23:16>(v9382)
  t508 = extract<15:8>(v9382)
  t509 = extract<63:56>(v10027)
  t510 = extract<55:48>(v10027)
  t511 = extract<47:40>(v10027)
  t512 = extract<39:32>(v10027)
  t513 = extract<31:24>(v10027)
  t514 = extract<23:16>(v10027)
  t515 = extract<15:8>(v10027)
  t516 = extract<63:56>(v10398)
  t517 = extract<55:48>(v10398)
  t518 = extract<47:40>(v10398)
  t519 = extract<39:32>(v10398)
  t520 = extract<31:24>(v10398)
  t521 = extract<23:16>(v10398)
  t522 = extract<15:8>(v10398)
  t523 = extract<63:56>(v10734)
  t524 = extract<55:48>(v10734)
  t525 = extract<47:40>(v10734)
  t526 = extract<39:32>(v10734)
  t527 = extract<31:24>(v10734)
  t528 = extract<23:16>(v10734)
  t529 = extract<15:8>(v10734)
  t530 = extract<63:56>(v11014)
  t531 = extract<55:48>(v11014)
  t532 = extract<47:40>(v11014)
  t533 = extract<39:32>(v11014)
  t534 = extract<31:24>(v11014)
  t535 = extract<23:16>(v11014)
  t536 = extract<15:8>(v11014)
  t537 = extract<63:56>(v11027)
  t538 = extract<55:48>(v11027)
  t539 = extract<47:40>(v11027)
  t540 = extract<39:32>(v11027)
  t541 = extract<31:24>(v11027)
  t542 = extract<23:16>(v11027)
  t543 = extract<15:8>(v11027)
  t544 = extract<63:56>(v11040)
  t545 = extract<55:48>(v11040)
  t546 = extract<47:40>(v11040)
  t547 = extract<39:32>(v11040)
  t548 = extract<31:24>(v11040)
  t549 = extract<23:16>(v11040)
  t550 = extract<15:8>(v11040)
  t551 = extract<63:56>(v11053)
  t552 = extract<55:48>(v11053)
  t553 = extract<47:40>(v11053)
  t554 = extract<39:32>(v11053)
  t555 = extract<31:24>(v11053)
  t556 = extract<23:16>(v11053)
  t557 = extract<15:8>(v11053)
  t558 = extract<63:56>(v11092)
  t559 = extract<55:48>(v11092)
  t560 = extract<47:40>(v11092)
  t561 = extract<39:32>(v11092)
  t562 = extract<31:24>(v11092)
  t563 = extract<23:16>(v11092)
  t564 = extract<15:8>(v11092)
  t565 = extract<63:56>(v11105)
  t566 = extract<55:48>(v11105)
  t567 = extract<47:40>(v11105)
  t568 = extract<39:32>(v11105)
  t569 = extract<31:24>(v11105)
  t570 = extract<23:16>(v11105)
  t571 = extract<15:8>(v11105)
  t572 = extract<63:56>(v11118)
  t573 = extract<55:48>(v11118)
  t574 = extract<47:40>(v11118)
  t575 = extract<39:32>(v11118)
  t576 = extract<31:24>(v11118)
  t577 = extract<23:16>(v11118)
  t578 = extract<15:8>(v11118)
  t579 = extract<63:56>(v11157)
  t580 = extract<55:48>(v11157)
  t581 = extract<47:40>(v11157)
  t582 = extract<39:32>(v11157)
  t583 = extract<31:24>(v11157)
  t584 = extract<23:16>(v11157)
  t585 = extract<15:8>(v11157)
  t586 = extract<63:56>(v11962)
  t587 = extract<55:48>(v11962)
  t588 = extract<47:40>(v11962)
  t589 = extract<39:32>(v11962)
  t590 = extract<31:24>(v11962)
  t591 = extract<23:16>(v11962)
  t592 = extract<15:8>(v11962)
  t593 = (v13080 - v13087)
  t594 = ((v13095 == 1) ? 0x1 : 0x0)
  t595 = (v13154 - v13161)
  t596 = extract<31:0>(v13178)
  t597 = (v13255 - v13262)
  t598 = extract<31:0>(v13279)
  t599 = ((v13277 == 1) ? 0x1 : 0x0)
  t600 = extract<63:56>(v13342)
  t601 = extract<55:48>(v13342)
  t602 = extract<47:40>(v13342)
  t603 = extract<39:32>(v13342)
  t604 = extract<31:24>(v13342)
  t605 = extract<23:16>(v13342)
  t606 = extract<15:8>(v13342)
  t607 = extract<63:56>(v14101)
  t608 = extract<55:48>(v14101)
  t609 = extract<47:40>(v14101)
  t610 = extract<39:32>(v14101)
  t611 = extract<31:24>(v14101)
  t612 = extract<23:16>(v14101)
  t613 = extract<15:8>(v14101)
  t614 = extract<63:56>(v14212)
  t615 = extract<55:48>(v14212)
  t616 = extract<47:40>(v14212)
  t617 = extract<39:32>(v14212)
  t618 = extract<31:24>(v14212)
  t619 = extract<23:16>(v14212)
  t620 = extract<15:8>(v14212)
  t621 = extract<63:56>(v14327)
  t622 = extract<55:48>(v14327)
  t623 = extract<47:40>(v14327)
  t624 = extract<39:32>(v14327)
  t625 = extract<31:24>(v14327)
  t626 = extract<23:16>(v14327)
  t627 = extract<15:8>(v14327)
  t628 = extract<63:56>(v15118)
  t629 = extract<55:48>(v15118)
  t630 = extract<47:40>(v15118)
  t631 = extract<39:32>(v15118)
  t632 = extract<31:24>(v15118)
  t633 = extract<23:16>(v15118)
  t634 = extract<15:8>(v15118)
  t635 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v15127, v15128, v15129, v15130, v15131, v15132, v15133, v15134)
  t636 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t637 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t638 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v14759, v14760, v14761, v14762, v14763, v14764, v14765, v14766)
  t639 = concat(v9391, v9392, v9393, v9394, v9395, v9396, v9397, v9398, v14712, v14713, v14714, v14715, v14716, v14717, v14718, v14719)
  t640 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v14336, v14337, v14338, v14339, v14340, v14341, v14342, v14343)
  t641 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v14221, v14222, v14223, v14224, v14225, v14226, v14227, v14228)
  t642 = concat(v14123, v14124, v14125, v14126, v14127, v14128, v14129, v14130, v14112, v14113, v14114, v14115, v14116, v14117, v14118, v14119)
  t643 = extract<63:56>(v15536)
  t644 = extract<55:48>(v15536)
  t645 = extract<47:40>(v15536)
  t646 = extract<39:32>(v15536)
  t647 = extract<31:24>(v15536)
  t648 = extract<23:16>(v15536)
  t649 = extract<15:8>(v15536)
  t650 = extract<63:56>(v17750)
  t651 = extract<55:48>(v17750)
  t652 = extract<47:40>(v17750)
  t653 = extract<39:32>(v17750)
  t654 = extract<31:24>(v17750)
  t655 = extract<23:16>(v17750)
  t656 = extract<15:8>(v17750)
  t657 = extract<63:56>(v17763)
  t658 = extract<55:48>(v17763)
  t659 = extract<47:40>(v17763)
  t660 = extract<39:32>(v17763)
  t661 = extract<31:24>(v17763)
  t662 = extract<23:16>(v17763)
  t663 = extract<15:8>(v17763)
  t664 = extract<63:56>(v17776)
  t665 = extract<55:48>(v17776)
  t666 = extract<47:40>(v17776)
  t667 = extract<39:32>(v17776)
  t668 = extract<31:24>(v17776)
  t669 = extract<23:16>(v17776)
  t670 = extract<15:8>(v17776)
  t671 = extract<63:56>(v17815)
  t672 = extract<55:48>(v17815)
  t673 = extract<47:40>(v17815)
  t674 = extract<39:32>(v17815)
  t675 = extract<31:24>(v17815)
  t676 = extract<23:16>(v17815)
  t677 = extract<15:8>(v17815)
  t678 = extract<63:56>(v17828)
  t679 = extract<55:48>(v17828)
  t680 = extract<47:40>(v17828)
  t681 = extract<39:32>(v17828)
  t682 = extract<31:24>(v17828)
  t683 = extract<23:16>(v17828)
  t684 = extract<15:8>(v17828)
  t685 = extract<63:56>(v19369)
  t686 = extract<55:48>(v19369)
  t687 = extract<47:40>(v19369)
  t688 = extract<39:32>(v19369)
  t689 = extract<31:24>(v19369)
  t690 = extract<23:16>(v19369)
  t691 = extract<15:8>(v19369)
  t692 = extract<63:56>(v19501)
  t693 = extract<55:48>(v19501)
  t694 = extract<47:40>(v19501)
  t695 = extract<39:32>(v19501)
  t696 = extract<31:24>(v19501)
  t697 = extract<23:16>(v19501)
  t698 = extract<15:8>(v19501)
  t699 = extract<63:56>(v19649)
  t700 = extract<55:48>(v19649)
  t701 = extract<47:40>(v19649)
  t702 = extract<39:32>(v19649)
  t703 = extract<31:24>(v19649)
  t704 = extract<23:16>(v19649)
  t705 = extract<15:8>(v19649)
  t706 = extract<63:56>(v19986)
  t707 = extract<55:48>(v19986)
  t708 = extract<47:40>(v19986)
  t709 = extract<39:32>(v19986)
  t710 = extract<31:24>(v19986)
  t711 = extract<23:16>(v19986)
  t712 = extract<15:8>(v19986)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a4253b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141a3b09a: mov rbp, rsp
    rbp = v2770;

    // 0x141a3b0a4: mov r13, r12
    r13 = v2673;

    // 0x141a3b0ae: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141a3b0b6: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x141a3b0be: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141a3b0e1: mov rdx, rcx
    rdx = v2820;

    // 0x141a3b0e4: mov rdi, rcx
    rdi = v2820;

    // 0x141a3b0e7: xor rdx, rax
    rdx = v2822;

    // 0x141a3b0ee: mov rcx, rdx
    rcx = v2835;

    // 0x141a3b0f5: mov r8, rdx
    r8 = v2835;

    // 0x141a3b10d: mov rsi, r8
    rsi = v2873;

    // 0x141a3b11a: mov rdx, rdi
    rdx = v2826;

    // 0x141a3b11d: mov r9, rdi
    r9 = v2826;

    // 0x141a3b120: xor rdx, rax
    rdx = v2879;

    // 0x141a3b127: mov rcx, rdx
    rcx = v2892;

    // 0x141a3b12e: mov r8, rdx
    r8 = v2892;

    // 0x141a3b159: mov rdx, r9
    rdx = v2883;

    // 0x141a3b163: xor rdx, rax
    rdx = v2948;

    // 0x141a3b16a: mov rcx, rdx
    rcx = v2970;

    // 0x141a3b171: mov r8, rdx
    r8 = v2970;

    // 0x141a3b17b: mov rcx, r14
    rcx = v2864;

    // 0x141a3b17e: mov r15, r14
    r15 = v2864;

    // 0x141a3b184: mov r14, rcx
    r14 = v3003;

    // 0x141a3b1b5: or rcx, rdi
    rcx = v2941;

    // 0x141a3b1c5: mov r8, r9
    r8 = v2883;

    // 0x141a3b1c8: xor r8, rdi
    r8 = v3088;

    // 0x141a3b1cf: mov rcx, r8
    rcx = v3099;

    // 0x141a3b1d6: mov r9, r8
    r9 = v3099;

    // 0x141a3b20a: imul rcx, rsi
    rcx = v3156;

    // 0x141a3b232: mov rsi, rdi
    rsi = v3215;

    // 0x141a3b29e: sub rdx, rdi
    rdx = v3345;

    // 0x141a3b2aa: add r12, rdi
    r12 = v3377;

    // 0x141a3b2b1: add r12, rdx
    r12 = v3385;

    // 0x141a3b2c1: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x141a3b2cf: mov rcx, r15
    rcx = v3001;

    // 0x141a3b2f3: mov rbx, r11
    rbx = v2807;

    // 0x141a3b2f6: mov rdi, r11
    rdi = v2807;

    // 0x141a3b2f9: xor rdi, rdx
    rdi = v3466;

    // 0x141a3b300: mov rcx, rdi
    rcx = v3479;

    // 0x141a3b307: mov r10, rdi
    r10 = v3479;

    // 0x141a3b314: mov r15, r10
    r15 = v3508;

    // 0x141a3b321: mov r10, r11
    r10 = v2807;

    // 0x141a3b324: xor r10, rdi
    r10 = v3517;

    // 0x141a3b32b: mov rcx, r10
    rcx = v3528;

    // 0x141a3b332: mov r11, r10
    r11 = v3528;

    // 0x141a3b36f: mov rdi, rbx
    rdi = v3468;

    // 0x141a3b372: xor rdi, rdx
    rdi = v3607;

    // 0x141a3b379: mov rcx, rdi
    rcx = v3618;

    // 0x141a3b380: mov r10, rdi
    r10 = v3618;

    // 0x141a3b391: mov rax, r15
    rax = v3557;

    // 0x141a3b3c3: mov rdi, rbx
    rdi = v3468;

    // 0x141a3b3cd: xor rdi, rdx
    rdi = v3706;

    // 0x141a3b3d4: mov rcx, rdi
    rcx = v3728;

    // 0x141a3b3db: mov r10, rdi
    r10 = v3728;

    // 0x141a3b407: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141a3b412: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x141a3b41a: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x141a3b425: mov rcx, qword ptr [r13 + 0x50]
    rcx = v2054;

    // 0x141a3b430: mov rcx, qword ptr [r13 + 0x88]
    rcx = v2058;

    // 0x141a3b43e: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x141a3b44c: mov rax, qword ptr [r13 + 0x100]
    rax = v2055;

    // 0x141a3b457: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x141a3b465: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x141a3b48f: mov rdx, qword ptr [r13 + 0x170]
    rdx = v2049;

    // 0x141a3b4bf: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3414;

    // 0x141a3b4c6: mov rdx, r12
    rdx = v3980;

    // 0x141a3b4e6: imul r9, r15
    r9 = v3458;

    // 0x141a3b4ff: mov rax, qword ptr [rbp - 0x48]
    rax = v2809;

    // 0x141a3b506: mov r10, qword ptr [rbp - 0x18]
    r10 = v3003;

    // 0x141a3b50a: mov rsi, r10
    rsi = v4057;

    // 0x141a3b51d: mov r13, qword ptr [rbp - 0x28]
    r13 = v2805;

    // 0x141a3b52b: mov rsi, r8
    rsi = v4081;

    // 0x141a3b53e: imul rdi, r15
    rdi = v4071;

    // 0x141a3b55b: mov rsi, r10
    rsi = v4057;

    // 0x141a3b56e: mov rsi, r13
    rsi = v4079;

    // 0x141a3b584: imul r8, r15
    r8 = v4176;

    // 0x141a3b5ae: mov r11, rax
    r11 = v4048;

    // 0x141a3b5b1: mov rax, qword ptr [rbp - 0x20]
    rax = v3429;

    // 0x141a3b5b5: mov r8, rax
    r8 = v4263;

    // 0x141a3b5d8: imul r9, r15
    r9 = v4277;

    // 0x141a3b5f5: mov r8, r10
    r8 = v4057;

    // 0x141a3b618: imul r9, r15
    r9 = v4342;

    // 0x141a3b635: mov r8, rax
    r8 = v4263;

    // 0x141a3b658: imul r9, r15
    r9 = v4424;

    // 0x141a3b675: mov r8, r10
    r8 = v4057;

    // 0x141a3b698: imul r9, r15
    r9 = v4489;

    // 0x141a3b6b5: mov r8, rax
    r8 = v4263;

    // 0x141a3b6b8: mov rbx, rax
    rbx = v4263;

    // 0x141a3b6db: imul r9, r15
    r9 = v4573;

    // 0x141a3b6f8: mov rdi, r10
    rdi = v4057;

    // 0x141a3b71b: imul r8, r15
    r8 = v4638;

    // 0x141a3b738: mov rdi, r10
    rdi = v4057;

    // 0x141a3b75b: imul r8, r15
    r8 = v4720;

    // 0x141a3b7ca: imul rdx, qword ptr [rbp - 0x38]
    rdx = v4860;

    // 0x141a3b7db: mov r8, r13
    r8 = v4079;

    // 0x141a3b7e8: imul rdi, r15
    rdi = v4833;

    // 0x141a3b7f5: mov r13, qword ptr [rbp - 0x58]
    r13 = v3215;

    // 0x141a3b7fd: sub rdi, rsi
    rdi = v4939;

    // 0x141a3b810: add rdx, rsi
    rdx = v4971;

    // 0x141a3b817: add rdx, r8
    rdx = v4979;

    // 0x141a3b81a: mov r15, qword ptr [rbp - 0x40]
    r15 = v3952;

    // 0x141a3b81e: mov rax, qword ptr [rbp - 0x10]
    rax = v3872;

    // 0x141a3b822: sub rax, r15
    rax = v5001;

    // 0x141a3b829: add rax, r15
    rax = v4999;

    // 0x141a3b844: imul rax, qword ptr [rbp - 0x68]
    rax = t1;

    // 0x141a3b84e: mov esi, eax
    rsi = t2;

    // 0x141a3b850: and esi, edx
    rsi = t3;

    // 0x141a3b852: lea ebx, [r15 + rax]
    rbx = t4;

    // 0x141a3b856: and ebx, edx
    rbx = t5;

    // 0x141a3b858: lea ecx, [r15 + rax]
    rcx = t6;

    // 0x141a3b85c: add ecx, 0x1c
    rcx = t7;

    // 0x141a3b85f: and ecx, edx
    rcx = t8;

    // 0x141a3b861: mov r8, r15
    r8 = v4999;

    // 0x141a3b868: mov r12, rax
    r12 = v5038;

    // 0x141a3b86f: shr r12, 0x1e
    r12 = t9;

    // 0x141a3b873: mov r9d, r12d
    r9 = t10;

    // 0x141a3b876: and r9d, edx
    r9 = t11;

    // 0x141a3b884: lea r10d, [r8 + r12]
    r10 = t12;

    // 0x141a3b888: mov r11d, r10d
    r11 = t12;

    // 0x141a3b88b: and r11d, edx
    r11 = t13;

    // 0x141a3b893: setb bl
    rbx = t14;

    // 0x141a3b896: add r10d, ebx
    r10 = t15;

    // 0x141a3b899: mov rsi, r10
    rsi = v5182;

    // 0x141a3b89c: shl rsi, 0x1e
    rsi = t16;

    // 0x141a3b8a0: or rcx, rsi
    rcx = t17;

    // 0x141a3b8a7: mov rsi, rax
    rsi = v5038;

    // 0x141a3b8aa: shr rsi, 0x3c
    rsi = t18;

    // 0x141a3b8ae: add r15b, sil
    r15 = t19;

    // 0x141a3b8b4: seta r9b
    r9 = t20;

    // 0x141a3b8d0: sete r8b
    r8 = t21;

    // 0x141a3b8d4: and bl, r8b
    rbx = t22;

    // 0x141a3b8d7: add bl, r15b
    rbx = t23;

    // 0x141a3b8da: add bl, dil
    rbx = t23;

    // 0x141a3b8dd: movzx r8d, bl
    r8 = t24;

    // 0x141a3b8e1: shl r8, 0x3c
    r8 = t25;

    // 0x141a3b8ef: and rcx, rax
    rcx = t26;

    // 0x141a3b8f2: or rcx, r8
    rcx = t27;

    // 0x141a3b909: mov r8, r15
    r8 = v5342;

    // 0x141a3b90c: sub r8, rcx
    r8 = t28;

    // 0x141a3b913: imul r8, r9
    r8 = v5346;

    // 0x141a3b925: mov rax, qword ptr [rbp - 0x48]
    rax = v2809;

    // 0x141a3b939: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3003;

    // 0x141a3b940: imul rcx, qword ptr [rbp - 0x38]
    rcx = v5385;

    // 0x141a3b970: sub r10, rbx
    r10 = v5432;

    // 0x141a3b97d: add r8, rbx
    r8 = v5468;

    // 0x141a3b984: add r8, r10
    r8 = v5476;

    // 0x141a3b991: mov rax, qword ptr [rax + r8]
    rax = v5015;

    // 0x141a3b999: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5038;

    // 0x141a3b99d: lea r11d, [rax + rcx]
    r11 = t29;

    // 0x141a3b9a1: and r11d, edx
    r11 = t30;

    // 0x141a3b9a4: lea r14d, [rax + rcx]
    r14 = t31;

    // 0x141a3b9a8: add r14d, 0x1c
    r14 = t32;

    // 0x141a3b9ac: and r14d, edx
    r14 = t33;

    // 0x141a3b9af: mov r10, rax
    r10 = v5498;

    // 0x141a3b9b2: mov r8, rax
    r8 = v5498;

    // 0x141a3b9ca: seta al
    rax = t34;

    // 0x141a3b9cd: add r12d, eax
    r12 = t35;

    // 0x141a3b9d0: add r10d, r12d
    r10 = t35;

    // 0x141a3b9d3: and edx, r10d
    rdx = t36;

    // 0x141a3b9dc: setb bl
    rbx = t37;

    // 0x141a3b9df: add r10d, ebx
    r10 = t38;

    // 0x141a3b9e2: mov r11, r10
    r11 = v5633;

    // 0x141a3b9e5: shl r11, 0x1e
    r11 = t39;

    // 0x141a3b9e9: or r14, r11
    r14 = t40;

    // 0x141a3b9ec: mov r11, r8
    r11 = v5544;

    // 0x141a3b9f3: add r11b, sil
    r11 = t19;

    // 0x141a3b9f8: seta cl
    rcx = t41;

    // 0x141a3ba02: sete dl
    rdx = t42;

    // 0x141a3ba05: and al, dl
    rax = t43;

    // 0x141a3ba07: or al, cl
    rax = t44;

    // 0x141a3ba10: sete cl
    rcx = t45;

    // 0x141a3ba13: and bl, cl
    rbx = t46;

    // 0x141a3ba15: add bl, r11b
    rbx = t47;

    // 0x141a3ba18: add bl, al
    rbx = t48;

    // 0x141a3ba24: and r14, rax
    r14 = t49;

    // 0x141a3ba27: movzx eax, bl
    rax = t50;

    // 0x141a3ba2a: shl rax, 0x3c
    rax = t51;

    // 0x141a3ba2e: or r14, rax
    r14 = t52;

    // 0x141a3ba38: mov rax, r15
    rax = v5342;

    // 0x141a3ba3b: sub rax, r14
    rax = t53;

    // 0x141a3ba3e: imul rax, r9
    rax = v5779;

    // 0x141a3ba61: mov r15, rdi
    r15 = v5360;

    // 0x141a3ba64: mov r9, rax
    r9 = v5804;

    // 0x141a3ba98: mov r13, r9
    r13 = v5821;

    // 0x141a3baac: seta r14b
    r14 = t54;

    // 0x141a3bb1e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2809;

    // 0x141a3bb25: mov rax, qword ptr [rbp - 0x20]
    rax = v3429;

    // 0x141a3bb3d: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2805;

    // 0x141a3bb69: mov rax, qword ptr [rbp - 0x10]
    rax = v5038;

    // 0x141a3bb6d: mov r12, rax
    r12 = v6220;

    // 0x141a3bb70: xor r12, r11
    r12 = t55;

    // 0x141a3bb73: imul r12, r11
    r12 = t56;

    // 0x141a3bb77: mov rcx, r12
    rcx = v6231;

    // 0x141a3bb7a: shr rcx, 0x3c
    rcx = t57;

    // 0x141a3bb7e: mov r9, r12
    r9 = v6231;

    // 0x141a3bb81: shr r9, 0x20
    r9 = t58;

    // 0x141a3bb85: shr r9, cl
    r9 = t59;

    // 0x141a3bb95: xor r9, r12
    r9 = t60;

    // 0x141a3bb98: imul r9, r11
    r9 = t61;

    // 0x141a3bba6: mov r12, rax
    r12 = v6220;

    // 0x141a3bba9: xor r12, r8
    r12 = t62;

    // 0x141a3bbac: imul r12, r8
    r12 = t63;

    // 0x141a3bbb0: mov rcx, r12
    rcx = v6292;

    // 0x141a3bbb3: shr rcx, 0x3c
    rcx = t64;

    // 0x141a3bbb7: mov r11, r12
    r11 = v6292;

    // 0x141a3bbba: shr r11, 0x20
    r11 = t65;

    // 0x141a3bbbe: shr r11, cl
    r11 = t66;

    // 0x141a3bbc1: xor r11, r12
    r11 = t67;

    // 0x141a3bbc4: imul r11, r8
    r11 = t68;

    // 0x141a3bbc8: xor r11, r9
    r11 = t69;

    // 0x141a3bbd5: mov r8, rax
    r8 = v6220;

    // 0x141a3bbd8: xor rax, r15
    rax = t70;

    // 0x141a3bbdb: imul rax, r15
    rax = t71;

    // 0x141a3bbdf: mov rcx, rax
    rcx = v6350;

    // 0x141a3bbe2: shr rcx, 0x3c
    rcx = t72;

    // 0x141a3bbe6: mov r12, rax
    r12 = v6350;

    // 0x141a3bbe9: shr r12, 0x20
    r12 = t73;

    // 0x141a3bbed: shr r12, cl
    r12 = t74;

    // 0x141a3bbfa: xor rcx, r11
    rcx = t75;

    // 0x141a3bbfd: xor r12, rax
    r12 = t76;

    // 0x141a3bc00: imul r12, r15
    r12 = t77;

    // 0x141a3bc04: xor r12, r9
    r12 = t78;

    // 0x141a3bc15: xor rax, r12
    rax = t79;

    // 0x141a3bc27: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3162;

    // 0x141a3bc2b: mov r15, qword ptr [rbp - 0x78]
    r15 = v6159;

    // 0x141a3bc2f: imul rdx, r15
    rdx = v6465;

    // 0x141a3bc35: or rax, rcx
    rax = t80;

    // 0x141a3bc3f: sete dil
    rdi = t81;

    // 0x141a3bc4d: xor r8, rax
    r8 = t82;

    // 0x141a3bc50: imul r8, rax
    r8 = t83;

    // 0x141a3bc54: mov rcx, r8
    rcx = v6507;

    // 0x141a3bc57: shr rcx, 0x3c
    rcx = t84;

    // 0x141a3bc5b: mov r11, r8
    r11 = v6507;

    // 0x141a3bc5e: shr r11, 0x20
    r11 = t85;

    // 0x141a3bc62: shr r11, cl
    r11 = t86;

    // 0x141a3bc65: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5759;

    // 0x141a3bc6c: mov rbx, qword ptr [rbp - 0x80]
    rbx = v5787;

    // 0x141a3bc74: xor r11, r8
    r11 = t87;

    // 0x141a3bc77: imul r11, rax
    r11 = t88;

    // 0x141a3bc7b: xor r11, r9
    r11 = t89;

    // 0x141a3bc88: xor rax, r11
    rax = t90;

    // 0x141a3bc94: sete al
    rax = t91;

    // 0x141a3bc97: and eax, edi
    rax = t92;

    // 0x141a3bc9d: imul r14, rax
    r14 = t93;

    // 0x141a3bca1: add r14, r15
    r14 = t94;

    // 0x141a3bcae: mov r12, qword ptr [rbp - 0x48]
    r12 = v2809;

    // 0x141a3bcb5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3003;

    // 0x141a3bcd0: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4012;

    // 0x141a3bcd4: imul rsi, rcx
    rsi = v6640;

    // 0x141a3bcde: sub r14, rdx
    r14 = t95;

    // 0x141a3bce1: mov r13, qword ptr [rbp - 0x58]
    r13 = v3215;

    // 0x141a3bcec: sub rax, r14
    rax = v6692;

    // 0x141a3bcfc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v3414;

    // 0x141a3bd09: add r10, r14
    r10 = v6728;

    // 0x141a3bd0c: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3311;

    // 0x141a3bd17: add r10, rcx
    r10 = v6736;

    // 0x141a3bd1f: mov r11, qword ptr [rbp - 0x40]
    r11 = v3952;

    // 0x141a3bd28: mov rax, qword ptr [rbp - 0x90]
    rax = v5498;

    // 0x141a3bd36: mov rdi, rax
    rdi = v6771;

    // 0x141a3bd3d: mov r8, r11
    r8 = v6760;

    // 0x141a3bd5d: or r9, r8
    r9 = v6849;

    // 0x141a3bd60: mov rsi, r11
    rsi = v6760;

    // 0x141a3bd96: or rdx, rax
    rdx = v6939;

    // 0x141a3bda9: mov rbx, r15
    rbx = v6718;

    // 0x141a3bdac: sub rax, rdx
    rax = v6962;

    // 0x141a3bdd4: mov rdi, r12
    rdi = v6619;

    // 0x141a3bdd7: mov r8, qword ptr [rbp - 0x28]
    r8 = v2805;

    // 0x141a3bdde: sub rax, rdx
    rax = v7025;

    // 0x141a3bdf5: mov rax, rcx
    rax = v6993;

    // 0x141a3bdfc: mov rcx, rsi
    rcx = v7043;

    // 0x141a3bdff: sub rcx, rax
    rcx = v7068;

    // 0x141a3be02: add rax, rdx
    rax = v6946;

    // 0x141a3be05: mov r15, r14
    r15 = v6744;

    // 0x141a3be0c: add rcx, rax
    rcx = v7078;

    // 0x141a3be2a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3003;

    // 0x141a3be2e: mov rax, rsi
    rax = v7122;

    // 0x141a3be5f: mov r11, qword ptr [rbp - 0x38]
    r11 = v3162;

    // 0x141a3be63: mov rcx, r11
    rcx = v7171;

    // 0x141a3be66: imul rcx, rdx
    rcx = v7136;

    // 0x141a3be6a: mov r12, qword ptr [rbp - 0x20]
    r12 = v6587;

    // 0x141a3be6e: imul rax, r12
    rax = t96;

    // 0x141a3be72: add rax, rdx
    rax = t97;

    // 0x141a3be85: mov r10, rsi
    r10 = v7202;

    // 0x141a3be95: imul rsi, qword ptr [rbp - 0x30]
    rsi = v7214;

    // 0x141a3bea0: sub rax, rcx
    rax = t98;

    // 0x141a3beaa: sub rdx, rax
    rdx = v7254;

    // 0x141a3bec0: add r14, rax
    r14 = v7288;

    // 0x141a3bec7: add r14, rsi
    r14 = v7296;

    // 0x141a3bef8: mov r10, r13
    r10 = v6686;

    // 0x141a3bf0b: sub rcx, rdx
    rcx = v7367;

    // 0x141a3bf1e: add rax, rdx
    rax = v7393;

    // 0x141a3bf32: add rcx, rsi
    rcx = v7411;

    // 0x141a3bf43: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2883;

    // 0x141a3bf4a: xor rdx, rax
    rdx = v7442;

    // 0x141a3bf51: mov rcx, rdx
    rcx = v7453;

    // 0x141a3bf58: mov rsi, rdx
    rsi = v7453;

    // 0x141a3bf6d: mov r8, rsi
    r8 = v7493;

    // 0x141a3bf81: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5038;

    // 0x141a3bf85: xor rdx, rax
    rdx = t99;

    // 0x141a3bf88: imul rdx, rax
    rdx = t100;

    // 0x141a3bf8c: mov rcx, rdx
    rcx = v7524;

    // 0x141a3bf8f: shr rcx, 0x3c
    rcx = t101;

    // 0x141a3bf93: mov rsi, rdx
    rsi = v7524;

    // 0x141a3bf96: shr rsi, 0x20
    rsi = t102;

    // 0x141a3bf9a: shr rsi, cl
    rsi = t103;

    // 0x141a3bf9d: xor rsi, rdx
    rsi = t104;

    // 0x141a3bfa0: imul rsi, rax
    rsi = t105;

    // 0x141a3bfa4: xor rsi, qword ptr [rbp - 0x70]
    rsi = t106;

    // 0x141a3bfb5: imul rcx, r11
    rcx = v7573;

    // 0x141a3bfbf: mov r15, rdi
    r15 = v7021;

    // 0x141a3bfda: add rax, rcx
    rax = v7581;

    // 0x141a3bfdd: sub rsi, rax
    rsi = t107;

    // 0x141a3bfea: add r13, rsi
    r13 = t108;

    // 0x141a3bff7: mov r11, qword ptr [rbp - 0x40]
    r11 = v3952;

    // 0x141a3bffb: mov rdx, r11
    rdx = v7651;

    // 0x141a3bffe: xor rdx, rdi
    rdx = v7649;

    // 0x141a3c005: mov rcx, rdx
    rcx = v7662;

    // 0x141a3c00c: mov rsi, rdx
    rsi = v7662;

    // 0x141a3c023: mov r9, r11
    r9 = v7651;

    // 0x141a3c026: xor r9, r8
    r9 = v7698;

    // 0x141a3c02d: mov rcx, r9
    rcx = v7709;

    // 0x141a3c034: mov rdx, r9
    rdx = v7709;

    // 0x141a3c056: mov r8, r11
    r8 = v7651;

    // 0x141a3c059: xor r8, rdi
    r8 = v7760;

    // 0x141a3c060: mov rcx, r8
    rcx = v7771;

    // 0x141a3c067: mov r9, r8
    r9 = v7771;

    // 0x141a3c095: mov rdi, r10
    rdi = v7356;

    // 0x141a3c098: mov r8, r12
    r8 = v7179;

    // 0x141a3c0b9: mov rdi, r11
    rdi = v7651;

    // 0x141a3c0bc: xor rdi, rsi
    rdi = v7878;

    // 0x141a3c0c3: mov rcx, rdi
    rcx = v7889;

    // 0x141a3c0ca: mov r8, rdi
    r8 = v7889;

    // 0x141a3c0f9: mov r9, rsi
    r9 = v7952;

    // 0x141a3c10a: mov r8, r11
    r8 = v7651;

    // 0x141a3c10d: xor r8, rsi
    r8 = v7972;

    // 0x141a3c114: mov rcx, r8
    rcx = v7983;

    // 0x141a3c11b: mov rdi, r8
    rdi = v7983;

    // 0x141a3c12f: add r13, rax
    r13 = v7623;

    // 0x141a3c14c: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3468;

    // 0x141a3c153: mov rdx, rdi
    rdx = v8058;

    // 0x141a3c156: xor rdx, rax
    rdx = v8056;

    // 0x141a3c15d: mov rcx, rdx
    rcx = v8069;

    // 0x141a3c164: mov rsi, rdx
    rsi = v8069;

    // 0x141a3c187: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3311;

    // 0x141a3c19b: lea rbx, [r11 + r13]
    rbx = v8030;

    // 0x141a3c1b7: mov rax, rsi
    rax = v8109;

    // 0x141a3c1bd: sub rax, r11
    rax = v8184;

    // 0x141a3c1c0: sub rax, r8
    rax = v8192;

    // 0x141a3c1da: mov r15, rdi
    r15 = v8058;

    // 0x141a3c1dd: xor r15, rsi
    r15 = v8218;

    // 0x141a3c1e4: mov rcx, r15
    rcx = v8229;

    // 0x141a3c1eb: mov rdx, r15
    rdx = v8229;

    // 0x141a3c1ff: mov rax, rdi
    rax = v8058;

    // 0x141a3c202: xor rax, r12
    rax = v8258;

    // 0x141a3c209: mov rcx, rax
    rcx = v8269;

    // 0x141a3c210: mov r13, rax
    r13 = v8269;

    // 0x141a3c228: mov rax, qword ptr [rbp - 0x30]
    rax = v4012;

    // 0x141a3c22c: mov rsi, r10
    rsi = v8131;

    // 0x141a3c24e: mov r15, rcx
    r15 = v8370;

    // 0x141a3c262: mov r10, rdi
    r10 = v8058;

    // 0x141a3c265: xor r10, rax
    r10 = v8385;

    // 0x141a3c26c: mov rcx, r10
    rcx = v8396;

    // 0x141a3c273: mov r12, r10
    r12 = v8396;

    // 0x141a3c2ac: mov r12, rdi
    r12 = v8058;

    // 0x141a3c2af: mov r15, rdi
    r15 = v8058;

    // 0x141a3c2b2: xor r12, r10
    r12 = v8478;

    // 0x141a3c2b9: mov rcx, r12
    rcx = v8491;

    // 0x141a3c2c0: mov r13, r12
    r13 = v8491;

    // 0x141a3c2d4: mov rdi, qword ptr [rbp - 0x50]
    rdi = v7423;

    // 0x141a3c305: mov rsi, rcx
    rsi = v8583;

    // 0x141a3c312: mov r10, r15
    r10 = v8482;

    // 0x141a3c315: xor r10, rax
    r10 = v8592;

    // 0x141a3c31c: mov rcx, r10
    rcx = v8603;

    // 0x141a3c323: mov r14, r10
    r14 = v8603;

    // 0x141a3c33e: sub r14, r11
    r14 = v8650;

    // 0x141a3c341: sub r14, r8
    r14 = v8658;

    // 0x141a3c344: sub r14, r9
    r14 = v8666;

    // 0x141a3c35b: add rbx, r8
    rbx = v8692;

    // 0x141a3c35e: add rbx, r9
    rbx = v8700;

    // 0x141a3c365: mov r15, rsi
    r15 = v8590;

    // 0x141a3c368: add rbx, rax
    rbx = v8708;

    // 0x141a3c375: mov r14, qword ptr [rbp - 0x48]
    r14 = v2809;

    // 0x141a3c389: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3885;

    // 0x141a3c390: xor rax, rsi
    rax = t109;

    // 0x141a3c393: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3807;

    // 0x141a3c397: sub rdi, rax
    rdi = t110;

    // 0x141a3c39a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3162;

    // 0x141a3c39e: imul rcx, rdi
    rcx = v8762;

    // 0x141a3c3a2: add rax, rcx
    rax = t111;

    // 0x141a3c3a5: sub rdi, rcx
    rdi = t112;

    // 0x141a3c3c2: xor rcx, rsi
    rcx = t113;

    // 0x141a3c3c5: mov r11, qword ptr [rbp - 0x28]
    r11 = v2805;

    // 0x141a3c3c9: mov rdx, r11
    rdx = v8818;

    // 0x141a3c3cc: sub rdx, rax
    rdx = t114;

    // 0x141a3c3cf: add rdx, qword ptr [rbp - 0x108]
    rdx = t115;

    // 0x141a3c3e0: add rsi, rdi
    rsi = t116;

    // 0x141a3c3e3: mov r13, qword ptr [rbp - 0x18]
    r13 = v7606;

    // 0x141a3c3eb: sub rcx, rax
    rcx = t117;

    // 0x141a3c3ee: sub rcx, rsi
    rcx = v8854;

    // 0x141a3c3f6: mov r8, qword ptr [rbp - 0x10]
    r8 = v5038;

    // 0x141a3c3fa: sub r8, rax
    r8 = t118;

    // 0x141a3c3fd: sub r8, rsi
    r8 = v8876;

    // 0x141a3c400: sub rdx, rsi
    rdx = v8830;

    // 0x141a3c403: add rsi, rcx
    rsi = v8870;

    // 0x141a3c406: sub r8, rcx
    r8 = v8884;

    // 0x141a3c409: sub rdx, rcx
    rdx = v8892;

    // 0x141a3c40c: mov r10, qword ptr [rbp - 0x60]
    r10 = v7952;

    // 0x141a3c414: sub rdx, r8
    rdx = v8916;

    // 0x141a3c421: add rcx, rdx
    rcx = t119;

    // 0x141a3c424: add rax, rsi
    rax = v8776;

    // 0x141a3c427: mov rdx, rdi
    rdx = v8784;

    // 0x141a3c42a: sub rdx, rsi
    rdx = v8956;

    // 0x141a3c42d: add rax, r8
    rax = v8948;

    // 0x141a3c430: sub rdx, r8
    rdx = v8958;

    // 0x141a3c433: mov r9, qword ptr [rbp - 0x58]
    r9 = v8165;

    // 0x141a3c43b: add rax, rcx
    rax = v8966;

    // 0x141a3c43e: sub rdx, rcx
    rdx = v8974;

    // 0x141a3c441: mov r8, r15
    r8 = v8720;

    // 0x141a3c448: mov rcx, r15
    rcx = v8720;

    // 0x141a3c44b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8324;

    // 0x141a3c44f: or rcx, rdi
    rcx = v9019;

    // 0x141a3c456: mov r15, rcx
    r15 = v9021;

    // 0x141a3c45d: add rdx, rax
    rdx = v8988;

    // 0x141a3c46d: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3820;

    // 0x141a3c474: sub rsi, rcx
    rsi = t120;

    // 0x141a3c481: add rax, rsi
    rax = t121;

    // 0x141a3c484: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6564;

    // 0x141a3c488: or rsi, qword ptr [rbp - 0xf8]
    rsi = t122;

    // 0x141a3c4a5: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x141a3c4b5: setne sil
    rsi = t123;

    // 0x141a3c4b9: or sil, byte ptr [rbp - 1]
    rsi = t124;

    // 0x141a3c4bd: mov rdx, r9
    rdx = v8982;

    // 0x141a3c4c0: or rdx, rdi
    rdx = v9019;

    // 0x141a3c4c3: or rdx, r8
    rdx = v9004;

    // 0x141a3c4c6: movzx esi, sil
    rsi = t125;

    // 0x141a3c4ca: or rdx, rsi
    rdx = v9157;

    // 0x141a3c4cd: or rsi, r10
    rsi = v9157;

    // 0x141a3c4d0: imul rsi, rax
    rsi = t126;

    // 0x141a3c4d4: mov rdi, qword ptr [rbp - 0x120]
    rdi = v4081;

    // 0x141a3c4de: sub rdi, rsi
    rdi = t127;

    // 0x141a3c4e1: mov r8, rdi
    r8 = v9187;

    // 0x141a3c4ee: add rdi, r8
    rdi = t128;

    // 0x141a3c4f1: sub rax, rsi
    rax = t129;

    // 0x141a3c4f4: add rsi, rcx
    rsi = t130;

    // 0x141a3c4fb: sub rax, rdi
    rax = v9207;

    // 0x141a3c4fe: add rsi, rdi
    rsi = v9215;

    // 0x141a3c50b: add rcx, rsi
    rcx = t131;

    // 0x141a3c512: add rcx, rax
    rcx = v9245;

    // 0x141a3c527: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3833;

    // 0x141a3c52e: sub rcx, r11
    rcx = t132;

    // 0x141a3c539: sub rcx, rax
    rcx = t133;

    // 0x141a3c546: add rax, rcx
    rax = t134;

    // 0x141a3c549: or rdx, r10
    rdx = v9159;

    // 0x141a3c54c: imul rax, rdx
    rax = t135;

    // 0x141a3c55d: add rcx, rax
    rcx = t136;

    // 0x141a3c565: mov rax, qword ptr [rbp - 0x130]
    rax = v3846;

    // 0x141a3c56c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3859;

    // 0x141a3c573: sub rcx, rax
    rcx = t137;

    // 0x141a3c576: imul rcx, rdx
    rcx = t138;

    // 0x141a3c57a: add rcx, rax
    rcx = t139;

    // 0x141a3c58f: mov r9, qword ptr [rbp - 0xd8]
    r9 = v2883;

    // 0x141a3c596: mov rdi, r9
    rdi = v9403;

    // 0x141a3c599: xor rdi, rax
    rdi = v9401;

    // 0x141a3c5a0: mov rcx, rdi
    rcx = v9414;

    // 0x141a3c5a7: mov r8, rdi
    r8 = v9414;

    // 0x141a3c5c2: mov rdi, r9
    rdi = v9403;

    // 0x141a3c5c5: xor rdi, rax
    rdi = v9454;

    // 0x141a3c5cc: mov rcx, rdi
    rcx = v9465;

    // 0x141a3c5cf: mov r9, rdi
    r9 = v9465;

    // 0x141a3c602: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6946;

    // 0x141a3c606: sub r8, rbx
    r8 = v9523;

    // 0x141a3c612: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5821;

    // 0x141a3c642: sub r8, rdi
    r8 = v9577;

    // 0x141a3c653: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3468;

    // 0x141a3c65a: mov r14, rsi
    r14 = v9601;

    // 0x141a3c65d: xor r14, r10
    r14 = v9599;

    // 0x141a3c664: mov rcx, r14
    rcx = v9612;

    // 0x141a3c66b: mov r9, r14
    r9 = v9612;

    // 0x141a3c675: add rdi, r8
    rdi = v9595;

    // 0x141a3c678: add r8, rax
    r8 = v9581;

    // 0x141a3c68c: mov r10, rsi
    r10 = v9601;

    // 0x141a3c68f: xor r10, rax
    r10 = v9668;

    // 0x141a3c696: mov rcx, r10
    rcx = v9679;

    // 0x141a3c69d: mov r14, r10
    r14 = v9679;

    // 0x141a3c6c2: mov r9, qword ptr [rbp - 0x88]
    r9 = v6993;

    // 0x141a3c6c9: sub r9, r8
    r9 = v9739;

    // 0x141a3c6cc: mov r15, qword ptr [rbp - 0x20]
    r15 = v7840;

    // 0x141a3c6d4: mov rcx, r11
    rcx = v9554;

    // 0x141a3c6d7: sub rcx, r8
    rcx = v9755;

    // 0x141a3c6da: mov r11, rbx
    r11 = v9527;

    // 0x141a3c6dd: sub rcx, rbx
    rcx = v9757;

    // 0x141a3c6e0: sub rcx, r9
    rcx = v9767;

    // 0x141a3c6e3: mov rbx, qword ptr [rbp - 0x60]
    rbx = v7952;

    // 0x141a3c6eb: mov r14, qword ptr [rbp - 0x90]
    r14 = v7043;

    // 0x141a3c6f2: sub r14, r8
    r14 = v9789;

    // 0x141a3c6f5: sub r14, r9
    r14 = v9791;

    // 0x141a3c6f8: mov r10, r9
    r10 = v9751;

    // 0x141a3c6fb: sub r14, rcx
    r14 = v9799;

    // 0x141a3c6fe: mov r9, rcx
    r9 = v9785;

    // 0x141a3c701: mov r13, qword ptr [rbp - 0x58]
    r13 = v8165;

    // 0x141a3c709: sub rax, r8
    rax = v9735;

    // 0x141a3c70c: sub rax, r11
    rax = v9825;

    // 0x141a3c70f: sub rax, r10
    rax = v9833;

    // 0x141a3c712: sub rax, rcx
    rax = v9841;

    // 0x141a3c715: sub rax, r14
    rax = v9849;

    // 0x141a3c725: sub rsi, r8
    rsi = v9601;

    // 0x141a3c728: sub rsi, r11
    rsi = v9875;

    // 0x141a3c72b: add rdi, r10
    rdi = v9807;

    // 0x141a3c72e: sub rsi, r10
    rsi = v9883;

    // 0x141a3c731: add rdi, r9
    rdi = v9817;

    // 0x141a3c734: sub rsi, r9
    rsi = v9899;

    // 0x141a3c737: add rdi, r14
    rdi = v9821;

    // 0x141a3c73a: sub rsi, r14
    rsi = v9915;

    // 0x141a3c742: add rdi, rcx
    rdi = v9939;

    // 0x141a3c745: sub rsi, rcx
    rsi = v9931;

    // 0x141a3c74d: add rsi, rdi
    rsi = v9943;

    // 0x141a3c762: mov r10, qword ptr [rbp - 0x48]
    r10 = v2809;

    // 0x141a3c769: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3898;

    // 0x141a3c770: sub rdi, rax
    rdi = t140;

    // 0x141a3c77d: add rcx, rdi
    rcx = t141;

    // 0x141a3c780: imul rcx, rdx
    rcx = t142;

    // 0x141a3c791: add rdx, rcx
    rdx = t143;

    // 0x141a3c79e: mov r8, qword ptr [rbp - 0x140]
    r8 = v3924;

    // 0x141a3c7ad: mov r9, qword ptr [rbp - 0x148]
    r9 = v3911;

    // 0x141a3c7bf: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8370;

    // 0x141a3c7c9: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3311;

    // 0x141a3c7e5: or rsi, rdx
    rsi = v10112;

    // 0x141a3c7f0: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3967;

    // 0x141a3c7ff: or rdi, rsi
    rdi = v10119;

    // 0x141a3c802: mov rdx, r9
    rdx = v10053;

    // 0x141a3c805: imul rdx, rdi
    rdx = v10158;

    // 0x141a3c809: imul rdi, r8
    rdi = v10041;

    // 0x141a3c830: mov r9, qword ptr [rbp - 0x158]
    r9 = v3937;

    // 0x141a3c837: sub r9, rax
    r9 = t144;

    // 0x141a3c844: add r9, rdx
    r9 = t145;

    // 0x141a3c847: mov r8, qword ptr [rbp - 0x38]
    r8 = v3162;

    // 0x141a3c84b: mov rdi, r8
    rdi = v10235;

    // 0x141a3c84e: mov r10, qword ptr [rbp - 0x18]
    r10 = v7606;

    // 0x141a3c852: or rdi, r10
    rdi = v10237;

    // 0x141a3c855: imul rdi, r9
    rdi = v10227;

    // 0x141a3c859: add rax, rdi
    rax = t146;

    // 0x141a3c85c: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9295;

    // 0x141a3c860: sub rsi, rax
    rsi = t147;

    // 0x141a3c86d: add rcx, rsi
    rcx = t148;

    // 0x141a3c874: add rdi, rcx
    rdi = v10248;

    // 0x141a3c877: sub r9, rdi
    r9 = t149;

    // 0x141a3c87a: mov rsi, r9
    rsi = v10292;

    // 0x141a3c881: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3833;

    // 0x141a3c888: sub rdi, rax
    rdi = t150;

    // 0x141a3c88b: sub rdi, rcx
    rdi = v10308;

    // 0x141a3c88e: sub rdi, rsi
    rdi = v10316;

    // 0x141a3c891: add rdi, rdx
    rdi = t151;

    // 0x141a3c898: sub r9, rsi
    r9 = v10292;

    // 0x141a3c89b: sub r9, rdi
    r9 = v10344;

    // 0x141a3c8a3: add rcx, rax
    rcx = v10252;

    // 0x141a3c8a6: add rcx, rsi
    rcx = v10364;

    // 0x141a3c8a9: add rcx, rdi
    rcx = v10372;

    // 0x141a3c8b6: add rax, rcx
    rax = t152;

    // 0x141a3c8b9: add rax, r9
    rax = v10390;

    // 0x141a3c8ce: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7493;

    // 0x141a3c8dc: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8109;

    // 0x141a3c8e6: sub rcx, rax
    rcx = v10435;

    // 0x141a3c8e9: mov rsi, rcx
    rsi = v10443;

    // 0x141a3c900: add rdx, rax
    rdx = v10463;

    // 0x141a3c910: mov r9, qword ptr [rbp - 0x30]
    r9 = v8324;

    // 0x141a3c918: add rax, rcx
    rax = v10481;

    // 0x141a3c92d: mov rax, r8
    rax = v10235;

    // 0x141a3c930: imul rcx, r8
    rcx = v10514;

    // 0x141a3c945: sub rcx, rdx
    rcx = v10518;

    // 0x141a3c948: mov r10, rdx
    r10 = v10532;

    // 0x141a3c95c: sub rcx, rdx
    rcx = v10536;

    // 0x141a3c970: sub rcx, rsi
    rcx = v10560;

    // 0x141a3c98e: imul rax, r8
    rax = v10604;

    // 0x141a3c992: sub rcx, rdi
    rcx = v10582;

    // 0x141a3c99c: sub rcx, r8
    rcx = v10610;

    // 0x141a3c9b8: add rax, r10
    rax = v10652;

    // 0x141a3c9bb: add rax, rdx
    rax = v10660;

    // 0x141a3c9be: add rax, rsi
    rax = v10668;

    // 0x141a3c9c1: add rax, rdi
    rax = v10676;

    // 0x141a3c9c4: add rax, r8
    rax = v10684;

    // 0x141a3c9c7: add rax, r9
    rax = v10692;

    // 0x141a3c9e2: pop rbp
    rbp = v2057;

    // 0x14293a5c7: mov rbp, rsp
    rbp = v10739;

    // 0x14293a5d1: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x14293a5d9: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x14293a5e1: mov r14, qword ptr [r12 + 0x198]
    r14 = v10495;

    // 0x14293a61c: mov rdx, r13
    rdx = v10761;

    // 0x14293a642: imul r8, rsi
    r8 = v10848;

    // 0x14293a661: mov rdi, rax
    rdi = v10879;

    // 0x14293a667: mov r9, rdi
    r9 = v10883;

    // 0x14293a683: mov r9, qword ptr [r12 + 0xf0]
    r9 = v9963;

    // 0x14293a68f: add rcx, r10
    rcx = v10927;

    // 0x14293a69f: mov r10, r9
    r10 = v10935;

    // 0x14293a6a6: sub r8, r9
    r8 = v10951;

    // 0x14293a6ba: add r9, r10
    r9 = v10958;

    // 0x14293a6bd: mov r8, qword ptr [r12]
    r8 = v9093;

    // 0x14293a6c8: mov r8, qword ptr [r12 + 8]
    r8 = v9045;

    // 0x14293a6d1: mov r8, qword ptr [r12 + 0x30]
    r8 = v9257;

    // 0x14293a6da: mov r10, qword ptr [r12 + 0x50]
    r10 = v9347;

    // 0x14293a6e6: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x14293a713: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x14293a71f: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x14293a72e: mov r8, qword ptr [r12 + 0x158]
    r8 = v10027;

    // 0x14293a73d: mov r8, qword ptr [r12 + 0x160]
    r8 = v10168;

    // 0x14293a74c: mov r8, qword ptr [r12 + 0x168]
    r8 = v10176;

    // 0x14293a75b: mov r8, qword ptr [r12 + 0x170]
    r8 = v10398;

    // 0x14293a7a5: imul r8, rsi
    r8 = v11219;

    // 0x14293a7d4: add rdx, rcx
    rdx = v11276;

    // 0x14293a817: imul rcx, rsi
    rcx = v11368;

    // 0x14293a841: mov rdx, rax
    rdx = v11320;

    // 0x14293a854: imul rdi, rsi
    rdi = v11441;

    // 0x14293a887: mov rdx, rax
    rdx = v11320;

    // 0x14293a89a: imul rdi, rsi
    rdi = v11516;

    // 0x14293a8b2: mov r9, r8
    r9 = v11545;

    // 0x14293a8e6: add rcx, r8
    rcx = v11592;

    // 0x14293a927: add rdi, r8
    rdi = v11669;

    // 0x14293a945: mov rcx, rax
    rcx = v11320;

    // 0x14293a967: add rdx, rdi
    rdx = v11746;

    // 0x14293a98c: mov rdi, rax
    rdi = v11320;

    // 0x14293a9a6: add rdx, r8
    rdx = v11810;

    // 0x14293a9cb: mov rdi, rax
    rdi = v11320;

    // 0x14293a9e5: add rdx, r8
    rdx = v11874;

    // 0x14293aa03: mov rdi, rax
    rdi = v11320;

    // 0x14293aa24: add rdx, r8
    rdx = v11927;

    // 0x14293aa31: imul r10, rdi
    r10 = t153;

    // 0x14293aa3f: add r10, qword ptr [rdi + rdx]
    r10 = v11956;

    // 0x14293aa6e: add rdi, rdx
    rdi = v12012;

    // 0x14293aa7f: mov r11, qword ptr [rbp - 0x60]
    r11 = v10935;

    // 0x14293aa83: mov rdx, r11
    rdx = v12041;

    // 0x14293aa86: xor rdx, rax
    rdx = v12039;

    // 0x14293aa8d: mov rcx, rdx
    rcx = v12052;

    // 0x14293aa94: mov rdi, rdx
    rdi = v12052;

    // 0x14293aaa1: mov r9, rdi
    r9 = v12081;

    // 0x14293aaae: mov r8, r11
    r8 = v12041;

    // 0x14293aab1: xor r8, rdi
    r8 = v12090;

    // 0x14293aab8: mov rcx, r8
    rcx = v12101;

    // 0x14293aabf: mov rdx, r8
    rdx = v12101;

    // 0x14293aade: mov rdi, r11
    rdi = v12041;

    // 0x14293aae1: xor rdi, rax
    rdi = v12145;

    // 0x14293aae8: mov rcx, rdi
    rcx = v12156;

    // 0x14293aaef: mov r8, rdi
    r8 = v12156;

    // 0x14293ab27: sete r10b
    r10 = t154;

    // 0x14293ab39: mov r8, r11
    r8 = v12041;

    // 0x14293ab3c: xor r8, rdi
    r8 = v12247;

    // 0x14293ab43: mov rcx, r8
    rcx = v12258;

    // 0x14293ab4a: mov r9, r8
    r9 = v12258;

    // 0x14293ab7d: mov r8, r11
    r8 = v12041;

    // 0x14293ab80: xor r8, rdi
    r8 = v12321;

    // 0x14293ab87: mov rcx, r8
    rcx = v12332;

    // 0x14293ab8e: mov r9, r8
    r9 = v12332;

    // 0x14293abcb: mov r9, rbx
    r9 = v11892;

    // 0x14293abce: xor r9, rdi
    r9 = v12416;

    // 0x14293abd5: mov rcx, r9
    rcx = v12427;

    // 0x14293abdc: mov r8, r9
    r8 = v12427;

    // 0x14293abf7: mov r10, rbx
    r10 = v11892;

    // 0x14293abfa: mov r13, rbx
    r13 = v11892;

    // 0x14293abfd: xor r10, r9
    r10 = v12467;

    // 0x14293ac04: mov rcx, r10
    rcx = v12480;

    // 0x14293ac0b: mov rdi, r10
    rdi = v12480;

    // 0x14293ac3c: sub rdx, rax
    rdx = v12553;

    // 0x14293ac46: imul rdx, rcx
    rdx = v12555;

    // 0x14293ac68: mov r10, rbx
    r10 = v11892;

    // 0x14293ac6b: xor r10, r8
    r10 = v12600;

    // 0x14293ac72: mov rcx, r10
    rcx = v12611;

    // 0x14293ac79: mov rbx, r10
    rbx = v12611;

    // 0x14293acb8: mov r8, r13
    r8 = v12471;

    // 0x14293acbb: xor r8, rsi
    r8 = v12687;

    // 0x14293acc2: mov rcx, r8
    rcx = v12709;

    // 0x14293acc9: mov r9, r8
    r9 = v12709;

    // 0x14293acf0: mov r10, rsi
    r10 = v12773;

    // 0x14293ad01: mov r8, r13
    r8 = v12471;

    // 0x14293ad04: xor r8, rsi
    r8 = v12781;

    // 0x14293ad0b: mov rcx, r8
    rcx = v12792;

    // 0x14293ad12: mov r9, r8
    r9 = v12792;

    // 0x14293ad37: add rdx, rax
    rdx = v12576;

    // 0x14293ad3a: mov rax, r9
    rax = v12852;

    // 0x14293ad51: add r13, rdx
    r13 = v12870;

    // 0x14293ad5e: mov r9, qword ptr [rbp - 0x90]
    r9 = v11157;

    // 0x14293ad65: mov rsi, r9
    rsi = v12912;

    // 0x14293ad68: xor rsi, rdx
    rsi = t155;

    // 0x14293ad6b: imul rsi, rdx
    rsi = t156;

    // 0x14293ad6f: mov rcx, rsi
    rcx = v12923;

    // 0x14293ad72: shr rcx, 0x3c
    rcx = t157;

    // 0x14293ad76: mov rax, rsi
    rax = v12923;

    // 0x14293ad79: shr rax, 0x20
    rax = t158;

    // 0x14293ad7d: shr rax, cl
    rax = t159;

    // 0x14293ad8a: mov r8, r9
    r8 = v12912;

    // 0x14293ad8d: mov r10, r9
    r10 = v12912;

    // 0x14293ad90: xor r8, rdi
    r8 = t160;

    // 0x14293ad93: imul r8, rdi
    r8 = t161;

    // 0x14293ad97: mov rcx, r8
    rcx = v12965;

    // 0x14293ad9a: shr rcx, 0x3c
    rcx = t162;

    // 0x14293ad9e: mov r9, r8
    r9 = v12965;

    // 0x14293ada1: shr r9, 0x20
    r9 = t163;

    // 0x14293ada5: shr r9, cl
    r9 = t164;

    // 0x14293ada8: xor rax, rsi
    rax = t165;

    // 0x14293adab: imul rax, rdx
    rax = t166;

    // 0x14293adaf: xor r9, r8
    r9 = t167;

    // 0x14293adb2: imul r9, rdi
    r9 = t168;

    // 0x14293adc6: mov r8, qword ptr [rbp - 0x88]
    r8 = v10877;

    // 0x14293ade8: mov r15, rdx
    r15 = v13074;

    // 0x14293adeb: xor r9, rax
    r9 = t169;

    // 0x14293adfb: sete bl
    rbx = t170;

    // 0x14293ae0b: mov rsi, r10
    rsi = v12956;

    // 0x14293ae0e: xor rsi, rdx
    rsi = t171;

    // 0x14293ae11: imul rsi, rdx
    rsi = t172;

    // 0x14293ae15: mov rcx, rsi
    rcx = v13114;

    // 0x14293ae18: shr rcx, 0x3c
    rcx = t173;

    // 0x14293ae1c: mov rdi, rsi
    rdi = v13114;

    // 0x14293ae1f: shr rdi, 0x20
    rdi = t174;

    // 0x14293ae23: shr rdi, cl
    rdi = t175;

    // 0x14293ae26: xor rdi, rsi
    rdi = t176;

    // 0x14293ae29: imul rdi, rdx
    rdi = t177;

    // 0x14293ae2d: xor rdi, rax
    rdi = t178;

    // 0x14293ae3f: sete dl
    rdx = t179;

    // 0x14293ae42: mov r14d, edx
    r14 = t180;

    // 0x14293ae52: mov rsi, r10
    rsi = v12956;

    // 0x14293ae55: xor rsi, rdx
    rsi = t181;

    // 0x14293ae58: imul rsi, rdx
    rsi = t182;

    // 0x14293ae5c: mov rcx, rsi
    rcx = v13201;

    // 0x14293ae5f: shr rcx, 0x3c
    rcx = t183;

    // 0x14293ae63: mov rdi, rsi
    rdi = v13201;

    // 0x14293ae66: shr rdi, 0x20
    rdi = t184;

    // 0x14293ae6a: shr rdi, cl
    rdi = t185;

    // 0x14293ae6d: xor rdi, rsi
    rdi = t186;

    // 0x14293ae70: imul rdi, rdx
    rdi = t187;

    // 0x14293ae74: and bl, r14b
    rbx = t188;

    // 0x14293ae7a: xor rdi, rax
    rdi = t189;

    // 0x14293ae8c: sete dl
    rdx = t190;

    // 0x14293ae8f: mov r8d, edx
    r8 = t191;

    // 0x14293ae9f: mov rdi, r10
    rdi = v12956;

    // 0x14293aea2: xor rdi, rsi
    rdi = t192;

    // 0x14293aea5: imul rdi, rsi
    rdi = t193;

    // 0x14293aea9: mov rcx, rdi
    rcx = v13302;

    // 0x14293aeac: shr rcx, 0x3c
    rcx = t194;

    // 0x14293aeb0: mov rdx, rdi
    rdx = v13302;

    // 0x14293aeb3: shr rdx, 0x20
    rdx = t195;

    // 0x14293aeb7: shr rdx, cl
    rdx = t196;

    // 0x14293aeba: xor rdx, rdi
    rdx = t197;

    // 0x14293aebd: imul rdx, rsi
    rdx = t198;

    // 0x14293aec1: xor rdx, rax
    rdx = t199;

    // 0x14293aecb: mov rax, rdx
    rax = v13342;

    // 0x14293aece: sub rax, r13
    rax = t200;

    // 0x14293aed1: sub rax, r15
    rax = v13362;

    // 0x14293aee2: mov r10, r11
    r10 = v12041;

    // 0x14293aee5: xor r10, rsi
    r10 = v13389;

    // 0x14293aeec: mov rcx, r10
    rcx = v13400;

    // 0x14293aef3: mov r9, r10
    r9 = v13400;

    // 0x14293af07: add r14, rax
    r14 = t201;

    // 0x14293af1b: mov r10, r11
    r10 = v12041;

    // 0x14293af1e: mov rdx, r11
    rdx = v12041;

    // 0x14293af21: xor r10, rax
    r10 = v13450;

    // 0x14293af28: mov rcx, r10
    rcx = v13463;

    // 0x14293af2f: mov rsi, r10
    rsi = v13463;

    // 0x14293af4e: mov rax, qword ptr [rbp - 0x68]
    rax = v10765;

    // 0x14293af54: mov rax, qword ptr [rbp - 0x98]
    rax = v11547;

    // 0x14293af61: add rdi, r13
    rdi = v12902;

    // 0x14293af9e: mov r10, rdx
    r10 = v13454;

    // 0x14293afa1: xor r10, r9
    r10 = v13600;

    // 0x14293afa8: mov rcx, r10
    rcx = v13611;

    // 0x14293afaf: mov rbx, r10
    rbx = v13611;

    // 0x14293afde: mov r9, r8
    r9 = v13686;

    // 0x14293aff2: mov r8, rdx
    r8 = v13454;

    // 0x14293aff5: xor r8, r10
    r8 = v13701;

    // 0x14293affc: mov rcx, r8
    rcx = v13712;

    // 0x14293b003: mov rbx, r8
    rbx = v13712;

    // 0x14293b03b: xor rdx, rbx
    rdx = v13792;

    // 0x14293b042: mov rcx, rdx
    rcx = v13801;

    // 0x14293b049: mov rax, rdx
    rax = v13801;

    // 0x14293b05d: mov r8, qword ptr [rbp - 0x28]
    r8 = v12020;

    // 0x14293b079: sub rax, qword ptr [rbp - 0x20]
    rax = v13865;

    // 0x14293b07d: sub rax, r14
    rax = v13873;

    // 0x14293b080: sub rax, r11
    rax = v13881;

    // 0x14293b097: add rdi, r11
    rdi = v13907;

    // 0x14293b0b2: add rax, rcx
    rax = v13925;

    // 0x14293b0b5: mov r13, rax
    r13 = v13946;

    // 0x14293b0bc: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11014;

    // 0x14293b0c0: mov r8, qword ptr [rbp - 0x30]
    r8 = v11092;

    // 0x14293b0c4: sub rdi, r8
    rdi = t202;

    // 0x14293b0c7: mov r14, qword ptr [rbp - 0x70]
    r14 = v13061;

    // 0x14293b0cb: mov rax, r14
    rax = v13979;

    // 0x14293b0ce: or rax, qword ptr [rbp - 0x18]
    rax = v12563;

    // 0x14293b0d2: mov rbx, qword ptr [rbp - 0x78]
    rbx = v13505;

    // 0x14293b0d6: or rax, rbx
    rax = v13983;

    // 0x14293b0d9: mov rdx, rax
    rdx = v13992;

    // 0x14293b0dc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v12823;

    // 0x14293b0e0: or rdx, rcx
    rdx = v13999;

    // 0x14293b0e7: imul rdx, rdi
    rdx = v13971;

    // 0x14293b0eb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v11118;

    // 0x14293b0f2: xor r11, qword ptr [rbp - 0xb0]
    r11 = t203;

    // 0x14293b0f9: mov rsi, r11
    rsi = v14027;

    // 0x14293b0fc: sub rsi, r8
    rsi = t204;

    // 0x14293b0ff: lea r10, [rdx + r8]
    r10 = t205;

    // 0x14293b103: sub rsi, rdx
    rsi = t206;

    // 0x14293b106: sub rdi, rdx
    rdi = t207;

    // 0x14293b109: mov r8, qword ptr [rbp - 0x58]
    r8 = v13560;

    // 0x14293b111: add r10, rsi
    r10 = v14044;

    // 0x14293b114: mov rdx, rdi
    rdx = v14054;

    // 0x14293b117: sub rdx, rsi
    rdx = v14076;

    // 0x14293b122: add rdx, r10
    rdx = v14068;

    // 0x14293b125: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9106;

    // 0x14293b13d: mov r10, qword ptr [rbp - 0x68]
    r10 = v10765;

    // 0x14293b144: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11027;

    // 0x14293b148: sub rdi, rdx
    rdi = t208;

    // 0x14293b155: add rsi, rdi
    rsi = t209;

    // 0x14293b158: or r15, r8
    r15 = v14062;

    // 0x14293b15b: or rax, r15
    rax = v13992;

    // 0x14293b15e: mov r13, r15
    r13 = v14164;

    // 0x14293b165: or rax, rcx
    rax = v14171;

    // 0x14293b168: imul rax, rsi
    rax = v14156;

    // 0x14293b179: add rsi, rax
    rsi = t210;

    // 0x14293b18a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11040;

    // 0x14293b191: imul rax, rdx
    rax = t211;

    // 0x14293b1a2: imul r8, rdx
    r8 = t212;

    // 0x14293b1a6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12563;

    // 0x14293b1aa: or rdx, rcx
    rdx = v14252;

    // 0x14293b1ad: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11962;

    // 0x14293b1b4: imul rsi, rdx
    rsi = v14261;

    // 0x14293b1b8: mov r15, rdx
    r15 = v14254;

    // 0x14293b1bf: add rax, rsi
    rax = t213;

    // 0x14293b1c2: sub r8, rsi
    r8 = t214;

    // 0x14293b1c5: or r14, rbx
    r14 = v13990;

    // 0x14293b1cc: mov rsi, r13
    rsi = v14178;

    // 0x14293b1cf: or rsi, r14
    rsi = v14296;

    // 0x14293b1d6: add r8, rax
    r8 = v14280;

    // 0x14293b1dd: mov r14, r9
    r14 = v14109;

    // 0x14293b1e0: mov rax, qword ptr [rbp - 0xa8]
    rax = v11053;

    // 0x14293b1e7: sub rax, qword ptr [rbp - 0x118]
    rax = t215;

    // 0x14293b1f8: add rax, rdx
    rax = t216;

    // 0x14293b1fb: mov rdi, qword ptr [rbp - 0x120]
    rdi = v11330;

    // 0x14293b209: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12522;

    // 0x14293b214: sub rdi, rdx
    rdi = v14370;

    // 0x14293b217: add rdi, qword ptr [rbp - 0xe0]
    rdi = v14384;

    // 0x14293b21e: sub rax, rdx
    rax = v14360;

    // 0x14293b221: add rdx, qword ptr [rbp - 0x128]
    rdx = v11382;

    // 0x14293b228: imul rdi, r15
    rdi = v14392;

    // 0x14293b22c: sub rax, rdi
    rax = t217;

    // 0x14293b236: add rdx, rax
    rdx = v14436;

    // 0x14293b24a: mov rdi, qword ptr [rbp - 0x140]
    rdi = v11079;

    // 0x14293b251: sub rdi, r13
    rdi = v14463;

    // 0x14293b259: mov r8, qword ptr [rbp - 0x148]
    r8 = v11066;

    // 0x14293b260: sbb r8, rcx
    r8 = v14475;

    // 0x14293b263: mov eax, dword ptr [rbp - 0x44]
    rax = t218;

    // 0x14293b266: and al, byte ptr [rbp - 2]
    rax = t219;

    // 0x14293b269: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10877;

    // 0x14293b270: and al, dl
    rax = t220;

    // 0x14293b275: mov ebx, dword ptr [rbp - 0x48]
    rbx = t221;

    // 0x14293b27c: mov r15, r10
    r15 = v14135;

    // 0x14293b288: mov rdx, qword ptr [rbp - 0x98]
    rdx = v11547;

    // 0x14293b296: mov r12, qword ptr [rbp - 0xd0]
    r12 = v13686;

    // 0x14293b2e9: add rdx, r8
    rdx = v14667;

    // 0x14293b2ec: add rax, r13
    rax = v14461;

    // 0x14293b306: or rsi, rax
    rsi = v14729;

    // 0x14293b321: add r8, rdx
    r8 = v14744;

    // 0x14293b330: mov r8, qword ptr [rbp - 0xb0]
    r8 = v11105;

    // 0x14293b337: mov rdx, qword ptr [rbp - 0x130]
    rdx = v11764;

    // 0x14293b33e: sub r8, rdx
    r8 = v14769;

    // 0x14293b341: mov r9, qword ptr [rbp - 0x30]
    r9 = v14296;

    // 0x14293b345: or rax, r9
    rax = v14781;

    // 0x14293b34c: sub r11, rdx
    r11 = v14027;

    // 0x14293b34f: add rdx, rax
    rdx = v14790;

    // 0x14293b352: sub r11, rax
    r11 = v14794;

    // 0x14293b355: sub r8, rax
    r8 = v14773;

    // 0x14293b358: mov rbx, qword ptr [rbp - 0x58]
    rbx = v13560;

    // 0x14293b360: add rdx, r11
    rdx = v14828;

    // 0x14293b363: mov rax, r8
    rax = v14818;

    // 0x14293b366: sub rax, r11
    rax = v14840;

    // 0x14293b369: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13935;

    // 0x14293b371: add rax, rdx
    rax = v14832;

    // 0x14293b37b: mov rax, qword ptr [rbp - 0xb8]
    rax = v11118;

    // 0x14293b382: mov rcx, qword ptr [rbp - 0x138]
    rcx = v11828;

    // 0x14293b389: sub rax, rcx
    rax = v14875;

    // 0x14293b390: add rax, rcx
    rax = v14877;

    // 0x14293b393: mov r8, rax
    r8 = v14891;

    // 0x14293b396: mov r11, qword ptr [rbp - 0x158]
    r11 = v11131;

    // 0x14293b39d: mov rax, r11
    rax = v14901;

    // 0x14293b3bf: mov r10, qword ptr [rbp - 0x160]
    r10 = v11144;

    // 0x14293b3ce: add rsi, rdx
    rsi = v14918;

    // 0x14293b3d1: add rsi, rcx
    rsi = v14911;

    // 0x14293b3d4: add rax, r11
    rax = v14901;

    // 0x14293b3fc: mov r8, qword ptr [rbp - 0x150]
    r8 = v10763;

    // 0x14293b406: mov rsi, qword ptr [rbp - 0x90]
    rsi = v11157;

    // 0x14293b40d: sub rsi, rax
    rsi = t222;

    // 0x14293b41a: add rsi, rcx
    rsi = t223;

    // 0x14293b41d: mov r10, qword ptr [rbp - 0x38]
    r10 = v14003;

    // 0x14293b421: imul r10, rsi
    r10 = v15028;

    // 0x14293b425: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11053;

    // 0x14293b42c: sub rdx, rax
    rdx = t224;

    // 0x14293b42f: sub rdx, r10
    rdx = t225;

    // 0x14293b432: add rdx, rcx
    rdx = t226;

    // 0x14293b439: sub rsi, r10
    rsi = t227;

    // 0x14293b43c: sub rsi, rdx
    rsi = v15072;

    // 0x14293b443: add r10, rax
    r10 = t228;

    // 0x14293b446: add r10, rdx
    r10 = v15092;

    // 0x14293b453: add rax, r10
    rax = t229;

    // 0x14293b456: add rax, rsi
    rax = v15110;

    // 0x14293b460: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v11001;

    // 0x14293b467: mov rax, qword ptr [rbp - 0x110]
    rax = v12196;

    // 0x14293b471: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v13834;

    // 0x14293b47b: mov rdi, rax
    rdi = v15141;

    // 0x14293b48b: mov r10, qword ptr [rbp - 0x18]
    r10 = v14254;

    // 0x14293b48f: imul rax, r10
    rax = v15163;

    // 0x14293b4c7: add rcx, rdx
    rcx = v15230;

    // 0x14293b4e1: mov rdx, rsi
    rdx = v15262;

    // 0x14293b506: add rdx, qword ptr [rbp - 0xe8]
    rdx = t230;

    // 0x14293b50d: sub rdx, rsi
    rdx = v15304;

    // 0x14293b51a: add rdi, rdx
    rdi = t231;

    // 0x14293b522: add rsi, rax
    rsi = v15255;

    // 0x14293b532: add rax, rdi
    rax = v15344;

    // 0x14293b552: add rcx, rax
    rcx = v15274;

    // 0x14293b566: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12522;

    // 0x14293b589: add rdx, rcx
    rdx = v15418;

    // 0x14293b58c: imul rdx, r10
    rdx = v15420;

    // 0x14293b5a4: sub rcx, rsi
    rcx = v15432;

    // 0x14293b5b9: add rax, r8
    rax = v15006;

    // 0x14293b5bf: add rax, rsi
    rax = v15484;

    // 0x14293b5c2: add rax, rdi
    rax = v15492;

    // 0x14293b5d6: mov r12, r14
    r12 = v14346;

    // 0x14293b5e0: pop rbp
    rbp = v10734;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v15352;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v15385;

    // 0x14038d65a: mov rsp, r12
    rsp = v15526;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t232;
    zmm0 = t233;
    zmm0 = t234;
    zmm0 = t235;
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;
    zmm0 = t239;

    // 0x14038d691: mov r12, rsp
    r12 = v16346;

    // 0x1419d37e4: mov rbp, rsp
    rbp = v16438;

    // 0x1419d3802: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v16399;

    // 0x1419d3886: mov rsi, r13
    rsi = v16473;

    // 0x1419d3889: xor rsi, r8
    rsi = v16603;

    // 0x1419d3890: mov rcx, rsi
    rcx = v16614;

    // 0x1419d3897: mov rdi, rsi
    rdi = v16614;

    // 0x1419d38ae: mov r10, r13
    r10 = v16473;

    // 0x1419d38b1: xor r10, r9
    r10 = v16650;

    // 0x1419d38b8: mov rcx, r10
    rcx = v16661;

    // 0x1419d38bf: mov rax, r10
    rax = v16661;

    // 0x1419d38d7: mov rsi, rax
    rsi = v16701;

    // 0x1419d38fe: mov r8, r13
    r8 = v16473;

    // 0x1419d3901: xor r8, rdi
    r8 = v16754;

    // 0x1419d3908: mov rcx, r8
    rcx = v16765;

    // 0x1419d390f: mov r9, r8
    r9 = v16765;

    // 0x1419d3951: mov r8, r13
    r8 = v16473;

    // 0x1419d3954: xor r8, rdi
    r8 = v16863;

    // 0x1419d395b: mov rcx, r8
    rcx = v16874;

    // 0x1419d3962: mov r9, r8
    r9 = v16874;

    // 0x1419d39a9: mov r9, rax
    r9 = v16971;

    // 0x1419d39ac: xor r9, r8
    r9 = v16973;

    // 0x1419d39b3: mov rcx, r9
    rcx = v16984;

    // 0x1419d39ba: mov rdi, r9
    rdi = v16984;

    // 0x1419d39ce: mov r11, rax
    r11 = v16971;

    // 0x1419d39d1: xor r11, r10
    r11 = v17013;

    // 0x1419d39d8: mov rcx, r11
    rcx = v17024;

    // 0x1419d39df: mov r14, r11
    r14 = v17024;

    // 0x1419d3a15: mov r9, rax
    r9 = v16971;

    // 0x1419d3a18: xor r9, rdi
    r9 = v17091;

    // 0x1419d3a1f: mov rcx, r9
    rcx = v17113;

    // 0x1419d3a26: mov r10, r9
    r10 = v17113;

    // 0x1419d3a68: xor rax, r9
    rax = v17200;

    // 0x1419d3a6f: mov rcx, rax
    rcx = v17209;

    // 0x1419d3a76: mov r11, rax
    r11 = v17209;

    // 0x1419d3aab: mov rax, r9
    rax = v17279;

    // 0x1419d3abf: mov r9, r13
    r9 = v16473;

    // 0x1419d3ac2: xor r9, r8
    r9 = v17299;

    // 0x1419d3ac9: mov rcx, r9
    rcx = v17310;

    // 0x1419d3ad0: mov r11, r9
    r11 = v17310;

    // 0x1419d3ae4: mov r14, r13
    r14 = v16473;

    // 0x1419d3ae7: xor r14, r10
    r14 = v17339;

    // 0x1419d3aee: mov rcx, r14
    rcx = v17350;

    // 0x1419d3af9: mov r12, r14
    r12 = v17350;

    // 0x1419d3b2b: mov r10, r13
    r10 = v16473;

    // 0x1419d3b2e: xor r10, r8
    r10 = v17428;

    // 0x1419d3b35: mov rcx, r10
    rcx = v17439;

    // 0x1419d3b3c: mov r14, r10
    r14 = v17439;

    // 0x1419d3b60: mov rsi, qword ptr [rbp - 0x98]
    rsi = v16494;

    // 0x1419d3b7b: mov r14, r13
    r14 = v16473;

    // 0x1419d3b7e: xor r14, r10
    r14 = v17515;

    // 0x1419d3b85: mov rcx, r14
    rcx = v17526;

    // 0x1419d3b8c: mov r12, r14
    r12 = v17526;

    // 0x1419d3bd0: mov rdi, rcx
    rdi = v17614;

    // 0x1419d3bd3: mov r9, qword ptr [rbp - 0x70]
    r9 = v16590;

    // 0x1419d3bd7: or rdi, r9
    rdi = v17629;

    // 0x1419d3bec: or rcx, qword ptr [rbp - 0x18]
    rcx = v16958;

    // 0x1419d3bf4: or rcx, qword ptr [rbp - 0x20]
    rcx = v17669;

    // 0x1419d3bf8: or rcx, r10
    rcx = v17676;

    // 0x1419d3bfb: or rdi, rax
    rdi = v17631;

    // 0x1419d3c0b: imul rcx, rdi
    rcx = v17704;

    // 0x1419d3c1c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16355;

    // 0x1419d3c2f: mov rdi, qword ptr [rcx]
    rdi = v16378;

    // 0x1419d3c39: mov rax, qword ptr [rcx + 8]
    rax = v14101;

    // 0x1419d3c44: mov rax, qword ptr [rcx + 0x30]
    rax = v14212;

    // 0x1419d3c4f: mov rax, qword ptr [rcx + 0x50]
    rax = v14327;

    // 0x1419d3c73: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x1419d3c7e: mov rax, qword ptr [rcx + 0x170]
    rax = v15118;

    // 0x1419d3ca8: mov rdi, qword ptr [rbp - 0x30]
    rdi = v16460;

    // 0x1419d3cac: mov rdx, rdi
    rdx = v17874;

    // 0x1419d3cfb: mov r10, rdi
    r10 = v17874;

    // 0x1419d3d2b: imul rdi, rdx
    rdi = v17986;

    // 0x1419d3d59: add rcx, r8
    rcx = v18071;

    // 0x1419d3d66: mov r9, rbx
    r9 = v16475;

    // 0x1419d3d9d: add rdi, r8
    rdi = v18143;

    // 0x1419d3db8: mov r8, r13
    r8 = v16473;

    // 0x1419d3dbb: xor r8, rdi
    r8 = v18172;

    // 0x1419d3dc2: mov rcx, r8
    rcx = v18183;

    // 0x1419d3dc9: mov rdx, r8
    rdx = v18183;

    // 0x1419d3de0: mov r14, r13
    r14 = v16473;

    // 0x1419d3de3: xor r14, rbx
    r14 = v18219;

    // 0x1419d3dea: mov rcx, r14
    rcx = v18230;

    // 0x1419d3df1: mov r8, r14
    r8 = v18230;

    // 0x1419d3e13: mov r14, r13
    r14 = v16473;

    // 0x1419d3e16: xor r14, rbx
    r14 = v18281;

    // 0x1419d3e1d: mov rcx, r14
    rcx = v18292;

    // 0x1419d3e24: mov r12, r14
    r12 = v18292;

    // 0x1419d3e5c: mov r14, r13
    r14 = v16473;

    // 0x1419d3e5f: xor r14, rbx
    r14 = v18358;

    // 0x1419d3e66: mov rcx, r14
    rcx = v18369;

    // 0x1419d3e6d: mov r12, r14
    r12 = v18369;

    // 0x1419d3ea0: mov r14, r13
    r14 = v16473;

    // 0x1419d3ea3: xor r14, r8
    r14 = v18441;

    // 0x1419d3eaa: mov rcx, r14
    rcx = v18452;

    // 0x1419d3eb1: mov r12, r14
    r12 = v18452;

    // 0x1419d3ef0: sub rdi, rdx
    rdi = v18549;

    // 0x1419d3efe: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v16832;

    // 0x1419d3f11: mov r10, qword ptr [rbp - 0x40]
    r10 = v16945;

    // 0x1419d3f26: mov r8, r13
    r8 = v16473;

    // 0x1419d3f29: xor r8, rax
    r8 = v18611;

    // 0x1419d3f30: mov rcx, r8
    rcx = v18622;

    // 0x1419d3f37: mov rsi, r8
    rsi = v18622;

    // 0x1419d3f53: add rdi, rdx
    rdi = v18525;

    // 0x1419d3f56: mov rax, rsi
    rax = v18662;

    // 0x1419d3f59: sub rax, rdi
    rax = v18688;

    // 0x1419d3f6d: add rsi, rdi
    rsi = v18680;

    // 0x1419d3f91: mov rdx, qword ptr [rbp - 0x38]
    rdx = v16971;

    // 0x1419d3f95: xor rcx, rdx
    rcx = v18742;

    // 0x1419d3fa6: xor rdx, rdi
    rdx = v18770;

    // 0x1419d3fad: mov rcx, rdx
    rcx = v18779;

    // 0x1419d3fb4: mov rax, rdx
    rax = v18779;

    // 0x1419d3fd6: sub rdx, rsi
    rdx = v18826;

    // 0x1419d3fd9: mov r10, qword ptr [rbp - 0xc0]
    r10 = v17614;

    // 0x1419d3fe4: mov rdi, rax
    rdi = v18819;

    // 0x1419d3fe7: sub rdi, rsi
    rdi = v18842;

    // 0x1419d3fea: sub rdi, rdx
    rdi = v18844;

    // 0x1419d3ff7: mov r12, r13
    r12 = v16473;

    // 0x1419d3ffa: mov r14, r13
    r14 = v16473;

    // 0x1419d3ffd: xor r14, r8
    r14 = v18860;

    // 0x1419d4004: mov rcx, r14
    rcx = v18873;

    // 0x1419d400b: mov r15, r14
    r15 = v18873;

    // 0x1419d402c: mov r8, qword ptr [rbp - 0xb8]
    r8 = v17279;

    // 0x1419d403b: add rdi, rsi
    rdi = v18712;

    // 0x1419d403e: sub r15, rsi
    r15 = v18923;

    // 0x1419d4041: sub r15, rdx
    r15 = v18946;

    // 0x1419d4044: sub r15, rcx
    r15 = v18954;

    // 0x1419d4051: sub rcx, rdi
    rcx = v18970;

    // 0x1419d4054: mov r11, qword ptr [rbp - 0xc8]
    r11 = v17649;

    // 0x1419d405f: sub r15, rcx
    r15 = v18962;

    // 0x1419d406f: add rdi, qword ptr [rbp - 0x88]
    rdi = v17737;

    // 0x1419d4076: add rdi, rcx
    rdi = v19004;

    // 0x1419d4086: mov rbx, qword ptr [rbp - 0x68]
    rbx = v17596;

    // 0x1419d408e: add r13, rdx
    r13 = v19022;

    // 0x1419d4095: mov rcx, qword ptr [rbp - 0x28]
    rcx = v16741;

    // 0x1419d409d: mov r14, qword ptr [rbp - 0xd0]
    r14 = v17631;

    // 0x1419d40a8: or r14, rcx
    r14 = v19066;

    // 0x1419d40b8: sub rcx, r12
    rcx = v19082;

    // 0x1419d40d6: mov rdx, qword ptr [rbp - 8]
    rdx = v18662;

    // 0x1419d40e8: sub rax, rdi
    rax = v19145;

    // 0x1419d40f8: or r14, r8
    r14 = v19073;

    // 0x1419d410d: sub rdi, r15
    rdi = v19184;

    // 0x1419d4120: or r8, r10
    r8 = v18836;

    // 0x1419d4123: mov rax, qword ptr [rbp - 0x80]
    rax = v17815;

    // 0x1419d4127: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v17750;

    // 0x1419d412e: sub rax, rsi
    rax = t240;

    // 0x1419d4131: mov r10, qword ptr [rbp - 0x30]
    r10 = v18531;

    // 0x1419d4143: imul rdx, rsi
    rdx = t241;

    // 0x1419d4147: sub rdx, rax
    rdx = v19253;

    // 0x1419d414a: mov r12, qword ptr [rbp - 0x40]
    r12 = v18593;

    // 0x1419d4152: mov rcx, qword ptr [rbp - 0x108]
    rcx = v16526;

    // 0x1419d4159: sub rcx, rsi
    rcx = t242;

    // 0x1419d415c: sub rcx, rax
    rcx = v19273;

    // 0x1419d415f: add rax, rdx
    rax = v19267;

    // 0x1419d4162: sub rcx, rdx
    rcx = v19281;

    // 0x1419d4165: lea rdx, [rax + rsi]
    rdx = v19235;

    // 0x1419d416c: mov rsi, rax
    rsi = v19307;

    // 0x1419d4173: add rdx, rsi
    rdx = v19305;

    // 0x1419d4176: sub rcx, rsi
    rcx = v19297;

    // 0x1419d4179: sub rax, rsi
    rax = v19307;

    // 0x1419d4180: add rdx, rcx
    rdx = v19321;

    // 0x1419d4183: sub rax, rcx
    rax = v19337;

    // 0x1419d418a: add rax, rdx
    rax = v19349;

    // 0x1419d418d: mov rcx, qword ptr [rbp - 0x48]
    rcx = v16355;

    // 0x1419d4198: mov r13, rcx
    r13 = v19377;

    // 0x1419d41a9: mov r9, qword ptr [rbp - 0xb0]
    r9 = v17763;

    // 0x1419d41b0: imul rdx, r9
    rdx = t243;

    // 0x1419d41b4: mov rcx, r14
    rcx = v19171;

    // 0x1419d41b7: imul rcx, r9
    rcx = v19407;

    // 0x1419d41c5: mov r14, rcx
    r14 = v19415;

    // 0x1419d41c8: imul r14, rsi
    r14 = t244;

    // 0x1419d41cc: add r14, rdx
    r14 = t245;

    // 0x1419d41cf: imul rcx, rax
    rcx = t246;

    // 0x1419d41d7: imul rax, r9
    rax = t247;

    // 0x1419d41db: imul r9, rsi
    r9 = t248;

    // 0x1419d41df: mov rsi, qword ptr [rbp - 0x78]
    rsi = v17789;

    // 0x1419d41e3: add rax, rsi
    rax = v19441;

    // 0x1419d41e6: add rax, rcx
    rax = t249;

    // 0x1419d41e9: add r9, rcx
    r9 = t250;

    // 0x1419d41f0: mov rcx, r11
    rcx = v18980;

    // 0x1419d41f3: add r14, rax
    r14 = v19427;

    // 0x1419d41f6: sub r9, rax
    r9 = v19467;

    // 0x1419d41fd: add r9, r14
    r9 = v19481;

    // 0x1419d4204: mov r11, qword ptr [rbp - 0x60]
    r11 = v18862;

    // 0x1419d420b: mov r9, rsi
    r9 = v19449;

    // 0x1419d420e: sub rdx, rsi
    rdx = v19522;

    // 0x1419d4211: mov rsi, r10
    rsi = v19245;

    // 0x1419d4226: sub rax, rdx
    rax = v19542;

    // 0x1419d422d: add rax, rdx
    rax = v19536;

    // 0x1419d4230: mov rdx, qword ptr [rbp - 0x90]
    rdx = v18093;

    // 0x1419d4241: or r10, qword ptr [rbp - 0x70]
    r10 = v16590;

    // 0x1419d424f: mov rdx, rsi
    rdx = v19534;

    // 0x1419d4256: mov r14, rsi
    r14 = v19534;

    // 0x1419d4267: mov rsi, rdx
    rsi = v19598;

    // 0x1419d426a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v17923;

    // 0x1419d426e: sub rdx, r11
    rdx = v19604;

    // 0x1419d4271: sub rdx, r15
    rdx = v19606;

    // 0x1419d4274: sub rdx, rdi
    rdx = v19614;

    // 0x1419d427f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17828;

    // 0x1419d4283: mov rbx, qword ptr [rbp - 0x10]
    rbx = v18752;

    // 0x1419d4287: sub rdx, rbx
    rdx = t251;

    // 0x1419d428e: mov r15, r12
    r15 = v19265;

    // 0x1419d4291: or r10, r12
    r10 = v19579;

    // 0x1419d4294: or r10, r8
    r10 = v19670;

    // 0x1419d4297: imul r10, rdx
    r10 = v19649;

    // 0x1419d429b: mov r12, qword ptr [rbp - 0xf0]
    r12 = v17776;

    // 0x1419d42a2: sub r12, rbx
    r12 = t252;

    // 0x1419d42a5: sub r12, r10
    r12 = t253;

    // 0x1419d42b6: add r11, rsi
    r11 = v19710;

    // 0x1419d42bd: sub rsi, r11
    rsi = v19602;

    // 0x1419d42ca: add r13, rsi
    r13 = v19732;

    // 0x1419d42d1: sub rsi, r13
    rsi = v19724;

    // 0x1419d42de: add rdx, rsi
    rdx = v19754;

    // 0x1419d42e5: mov rbx, qword ptr [rbp - 0x68]
    rbx = v17596;

    // 0x1419d42e9: or rcx, rbx
    rcx = v19768;

    // 0x1419d42ec: or rcx, r8
    rcx = v19226;

    // 0x1419d42ef: mov r8, qword ptr [rbp - 0x78]
    r8 = v17789;

    // 0x1419d42f3: add r8, rax
    r8 = v19558;

    // 0x1419d42fd: add rax, r8
    rax = v19786;

    // 0x1419d4300: mov r8, qword ptr [rbp - 0x48]
    r8 = v16355;

    // 0x1419d430b: add rdi, qword ptr [rbp - 0x18]
    rdi = v19178;

    // 0x1419d430f: add rdi, qword ptr [rbp - 0x50]
    rdi = v19630;

    // 0x1419d4313: mov rax, qword ptr [rbp - 0x60]
    rax = v18862;

    // 0x1419d4317: add rax, rdi
    rax = v19835;

    // 0x1419d4321: add rdi, rax
    rdi = v19845;

    // 0x1419d432b: or r14, r15
    r14 = v19668;

    // 0x1419d432e: or r14, rcx
    r14 = v19777;

    // 0x1419d4331: mov rax, qword ptr [rbp - 0x80]
    rax = v17815;

    // 0x1419d4335: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v17841;

    // 0x1419d433c: sub rax, rcx
    rax = v19898;

    // 0x1419d4343: add r14, rcx
    r14 = v19900;

    // 0x1419d434d: mov rax, qword ptr [rbp - 0x100]
    rax = v17722;

    // 0x1419d435b: mov rax, qword ptr [rbp - 0x10]
    rax = v18752;

    // 0x1419d435f: add rax, r10
    rax = t254;

    // 0x1419d4362: mov rcx, qword ptr [rbp - 0x58]
    rcx = v19649;

    // 0x1419d4369: add rax, r12
    rax = v19948;

    // 0x1419d436c: sub rcx, r12
    rcx = v19958;

    // 0x1419d4373: add rcx, rax
    rcx = v19966;

    // 0x1419d437d: mov rax, qword ptr [rbp - 8]
    rax = v18662;

    // 0x1419d4388: add rax, qword ptr [rbp - 0x28]
    rax = v20007;

    // 0x1419d438c: mov rcx, rax
    rcx = v20015;

    // 0x1419d439c: add rax, qword ptr [rbp - 0x20]
    rax = v20027;

    // 0x1419d43a7: mov r12, r8
    r12 = v19814;

    // 0x1419d43aa: sub rsi, rdx
    rsi = v19746;

    // 0x1419d43b7: add rax, rsi
    rax = v20064;

    // 0x1419d43be: add r9, qword ptr [rbp - 0xe8]
    r9 = v17802;

    // 0x1419d43c5: add r9, r11
    r9 = v20078;

    // 0x1419d43c8: add r9, r13
    r9 = v20086;

    // 0x1419d43cb: add r9, rdx
    r9 = v20094;

    // 0x1419d43ce: add r9, rax
    r9 = v20102;

    // 0x1419d43e9: pop rbp
    rbp = v15536;

    // 0x140437f55: mov rsp, r12
    rsp = v20054;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19369;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19501;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14327;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v19806;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9382;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19865;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v19914;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v19933;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19986;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140437f65: ret
    rsp = 0x7fff001ff190;

    // 0x1403cc314: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xc3;
    *(uint64_t*)0x7fff001fee38 = 0x1403cc319;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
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
    *(uint8_t*)0x7fff001fee77 = t262;
    *(uint8_t*)0x7fff001fee76 = t263;
    *(uint8_t*)0x7fff001fee75 = t264;
    *(uint8_t*)0x7fff001fee74 = t265;
    *(uint8_t*)0x7fff001fee73 = t266;
    *(uint8_t*)0x7fff001fee72 = t267;
    *(uint8_t*)0x7fff001fee71 = t268;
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
    *(uint8_t*)0x7fff001fee97 = t269;
    *(uint8_t*)0x7fff001fee96 = t270;
    *(uint8_t*)0x7fff001fee95 = t271;
    *(uint8_t*)0x7fff001fee94 = t272;
    *(uint8_t*)0x7fff001fee93 = t273;
    *(uint8_t*)0x7fff001fee92 = t274;
    *(uint8_t*)0x7fff001fee91 = t275;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t276;
    *(uint8_t*)0x7fff001feece = t277;
    *(uint8_t*)0x7fff001feecd = t278;
    *(uint8_t*)0x7fff001feecc = t279;
    *(uint8_t*)0x7fff001feecb = t280;
    *(uint8_t*)0x7fff001feeca = t281;
    *(uint8_t*)0x7fff001feec9 = t282;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t283;
    *(uint8_t*)0x7fff001fee26 = t284;
    *(uint8_t*)0x7fff001fee25 = t285;
    *(uint8_t*)0x7fff001fee24 = t286;
    *(uint8_t*)0x7fff001fee23 = t287;
    *(uint8_t*)0x7fff001fee22 = t288;
    *(uint8_t*)0x7fff001fee21 = t289;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t290;
    *(uint8_t*)0x7fff001fef2e = t291;
    *(uint8_t*)0x7fff001fef2d = t292;
    *(uint8_t*)0x7fff001fef2c = t293;
    *(uint8_t*)0x7fff001fef2b = t294;
    *(uint8_t*)0x7fff001fef2a = t295;
    *(uint8_t*)0x7fff001fef29 = t296;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t297;
    *(uint8_t*)0x7fff001fef3e = t298;
    *(uint8_t*)0x7fff001fef3d = t299;
    *(uint8_t*)0x7fff001fef3c = t300;
    *(uint8_t*)0x7fff001fef3b = t301;
    *(uint8_t*)0x7fff001fef3a = t302;
    *(uint8_t*)0x7fff001fef39 = t303;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t304;
    *(uint8_t*)0x7fff001fef46 = t305;
    *(uint8_t*)0x7fff001fef45 = t306;
    *(uint8_t*)0x7fff001fef44 = t307;
    *(uint8_t*)0x7fff001fef43 = t308;
    *(uint8_t*)0x7fff001fef42 = t309;
    *(uint8_t*)0x7fff001fef41 = t310;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t311;
    *(uint8_t*)0x7fff001fef66 = t312;
    *(uint8_t*)0x7fff001fef65 = t313;
    *(uint8_t*)0x7fff001fef64 = t314;
    *(uint8_t*)0x7fff001fef63 = t315;
    *(uint8_t*)0x7fff001fef62 = t316;
    *(uint8_t*)0x7fff001fef61 = t317;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t318;
    *(uint8_t*)0x7fff001fef96 = t319;
    *(uint8_t*)0x7fff001fef95 = t320;
    *(uint8_t*)0x7fff001fef94 = t321;
    *(uint8_t*)0x7fff001fef93 = t322;
    *(uint8_t*)0x7fff001fef92 = t323;
    *(uint8_t*)0x7fff001fef91 = t324;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t325;
    *(uint8_t*)0x7fff001fef9e = t326;
    *(uint8_t*)0x7fff001fef9d = t327;
    *(uint8_t*)0x7fff001fef9c = t328;
    *(uint8_t*)0x7fff001fef9b = t329;
    *(uint8_t*)0x7fff001fef9a = t330;
    *(uint8_t*)0x7fff001fef99 = t331;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t332;
    *(uint8_t*)0x7fff001fefb6 = t333;
    *(uint8_t*)0x7fff001fefb5 = t334;
    *(uint8_t*)0x7fff001fefb4 = t335;
    *(uint8_t*)0x7fff001fefb3 = t336;
    *(uint8_t*)0x7fff001fefb2 = t337;
    *(uint8_t*)0x7fff001fefb1 = t338;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1403cc323: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a4254c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a4255d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141a3b099: push rbp
    *(uint8_t*)0x7fff001fee37 = t311;
    *(uint8_t*)0x7fff001fee36 = t312;
    *(uint8_t*)0x7fff001fee35 = t313;
    *(uint8_t*)0x7fff001fee34 = t314;
    *(uint8_t*)0x7fff001fee33 = t315;
    *(uint8_t*)0x7fff001fee32 = t316;
    *(uint8_t*)0x7fff001fee31 = t317;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141a3b0a7: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x141a3b15c: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v2883;

    // 0x141a3b187: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3003;

    // 0x141a3b1a2: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v2877;

    // 0x141a3b1f4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3b206: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3162;

    // 0x141a3b218: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaa611ee3ce396df3;

    // 0x141a3b22b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xaa611ee3ce396df4;

    // 0x141a3b235: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3215;

    // 0x141a3b267: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7e7d58e17d2d045d;

    // 0x141a3b27b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7e7d58e17d2d045e;

    // 0x141a3b27e: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x141a3b28d: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141a3b294: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3326;

    // 0x141a3b2c8: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3414;

    // 0x141a3b2d5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3429;

    // 0x141a3b356: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3b35f: mov dword ptr [rbp - 0xc8], edx
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x141a3b394: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v3557;

    // 0x141a3b3aa: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3b3b3: mov dword ptr [rbp - 0xc4], edx
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x141a3b3c6: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3468;

    // 0x141a3b3fc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3b40b: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3794;

    // 0x141a3b416: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t339;
    *(uint8_t*)0x7fff001fedce = t340;
    *(uint8_t*)0x7fff001fedcd = t341;
    *(uint8_t*)0x7fff001fedcc = t342;
    *(uint8_t*)0x7fff001fedcb = t343;
    *(uint8_t*)0x7fff001fedca = t344;
    *(uint8_t*)0x7fff001fedc9 = t345;
    *(uint64_t*)0x7fff001fedc8 = v3807;

    // 0x141a3b41e: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t346;
    *(uint8_t*)0x7fff001fed1e = t347;
    *(uint8_t*)0x7fff001fed1d = t348;
    *(uint8_t*)0x7fff001fed1c = t349;
    *(uint8_t*)0x7fff001fed1b = t350;
    *(uint8_t*)0x7fff001fed1a = t351;
    *(uint8_t*)0x7fff001fed19 = t352;
    *(uint64_t*)0x7fff001fed18 = v3820;

    // 0x141a3b429: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t353;
    *(uint8_t*)0x7fff001fed66 = t354;
    *(uint8_t*)0x7fff001fed65 = t355;
    *(uint8_t*)0x7fff001fed64 = t356;
    *(uint8_t*)0x7fff001fed63 = t357;
    *(uint8_t*)0x7fff001fed62 = t358;
    *(uint8_t*)0x7fff001fed61 = t359;
    *(uint64_t*)0x7fff001fed60 = v3833;

    // 0x141a3b437: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t360;
    *(uint8_t*)0x7fff001fed06 = t361;
    *(uint8_t*)0x7fff001fed05 = t362;
    *(uint8_t*)0x7fff001fed04 = t363;
    *(uint8_t*)0x7fff001fed03 = t364;
    *(uint8_t*)0x7fff001fed02 = t365;
    *(uint8_t*)0x7fff001fed01 = t366;
    *(uint64_t*)0x7fff001fed00 = v3846;

    // 0x141a3b445: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t367;
    *(uint8_t*)0x7fff001fed0e = t368;
    *(uint8_t*)0x7fff001fed0d = t369;
    *(uint8_t*)0x7fff001fed0c = t370;
    *(uint8_t*)0x7fff001fed0b = t371;
    *(uint8_t*)0x7fff001fed0a = t372;
    *(uint8_t*)0x7fff001fed09 = t373;
    *(uint64_t*)0x7fff001fed08 = v3859;

    // 0x141a3b453: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
    *(uint64_t*)0x7fff001fee20 = v3872;

    // 0x141a3b45e: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t381;
    *(uint8_t*)0x7fff001fed26 = t382;
    *(uint8_t*)0x7fff001fed25 = t383;
    *(uint8_t*)0x7fff001fed24 = t384;
    *(uint8_t*)0x7fff001fed23 = t385;
    *(uint8_t*)0x7fff001fed22 = t386;
    *(uint8_t*)0x7fff001fed21 = t387;
    *(uint64_t*)0x7fff001fed20 = v3885;

    // 0x141a3b46c: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t388;
    *(uint8_t*)0x7fff001fecfe = t389;
    *(uint8_t*)0x7fff001fecfd = t390;
    *(uint8_t*)0x7fff001fecfc = t391;
    *(uint8_t*)0x7fff001fecfb = t392;
    *(uint8_t*)0x7fff001fecfa = t393;
    *(uint8_t*)0x7fff001fecf9 = t394;
    *(uint64_t*)0x7fff001fecf8 = v3898;

    // 0x141a3b47a: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fece8 = v3911;

    // 0x141a3b488: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fecf0 = v3924;

    // 0x141a3b496: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t395;
    *(uint8_t*)0x7fff001fecde = t396;
    *(uint8_t*)0x7fff001fecdd = t397;
    *(uint8_t*)0x7fff001fecdc = t398;
    *(uint8_t*)0x7fff001fecdb = t399;
    *(uint8_t*)0x7fff001fecda = t400;
    *(uint8_t*)0x7fff001fecd9 = t401;
    *(uint64_t*)0x7fff001fecd8 = v3937;

    // 0x141a3b4ab: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3952;

    // 0x141a3b4b8: mov qword ptr [rbp - 0x150], rdi
    *(uint64_t*)0x7fff001fece0 = v3967;

    // 0x141a3b4f1: mov qword ptr [rsi + rcx], rbx
    *(uint64_t*)0x7fff001fecc0 = v3468;

    // 0x141a3b524: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v4081;

    // 0x141a3b75f: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4012;

    // 0x141a3b784: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fecc0 = v4780;

    // 0x141a3b798: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v4805;

    // 0x141a3b7e1: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4900;

    // 0x141a3b836: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fecb0 = v5015;

    // 0x141a3b84e: mov esi, eax
    *(bytes<0>*)<sym> = t402;

    // 0x141a3b850: and esi, edx
    *(bytes<0>*)<sym> = t403;

    // 0x141a3b852: lea ebx, [r15 + rax]
    *(bytes<0>*)<sym> = t402;

    // 0x141a3b856: and ebx, edx
    *(bytes<0>*)<sym> = t404;

    // 0x141a3b858: lea ecx, [r15 + rax]
    *(bytes<0>*)<sym> = t402;

    // 0x141a3b85c: add ecx, 0x1c
    *(bytes<0>*)<sym> = t405;

    // 0x141a3b85f: and ecx, edx
    *(bytes<0>*)<sym> = t406;

    // 0x141a3b86b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t407;
    *(uint8_t*)0x7fff001fee26 = t408;
    *(uint8_t*)0x7fff001fee25 = t409;
    *(uint8_t*)0x7fff001fee24 = t410;
    *(uint8_t*)0x7fff001fee23 = t411;
    *(uint8_t*)0x7fff001fee22 = t412;
    *(uint8_t*)0x7fff001fee21 = t413;
    *(uint64_t*)0x7fff001fee20 = v5038;

    // 0x141a3b873: mov r9d, r12d
    *(bytes<0>*)<sym> = t414;

    // 0x141a3b876: and r9d, edx
    *(bytes<0>*)<sym> = t415;

    // 0x141a3b87b: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3b884: lea r10d, [r8 + r12]
    *(bytes<0>*)<sym> = t414;

    // 0x141a3b88b: and r11d, edx
    *(bytes<0>*)<sym> = t416;

    // 0x141a3b890: cmp ecx, 0x1c
    *(bytes<0>*)<sym> = t417;

    // 0x141a3b896: add r10d, ebx
    *(bytes<0>*)<sym> = t418;

    // 0x141a3b8b1: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3b8b8: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3b8c9: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t419;

    // 0x141a3b8dd: movzx r8d, bl
    *(bytes<0>*)<sym> = t420;
    *(bytes<0>*)<sym> = t421;

    // 0x141a3b8f8: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v3311;

    // 0x141a3b99d: lea r11d, [rax + rcx]
    *(bytes<0>*)<sym> = t422;

    // 0x141a3b9a1: and r11d, edx
    *(bytes<0>*)<sym> = t423;

    // 0x141a3b9a4: lea r14d, [rax + rcx]
    *(bytes<0>*)<sym> = t422;

    // 0x141a3b9a8: add r14d, 0x1c
    *(bytes<0>*)<sym> = t424;

    // 0x141a3b9ac: and r14d, edx
    *(bytes<0>*)<sym> = t425;

    // 0x141a3b9b5: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5498;

    // 0x141a3b9c7: cmp ebx, r11d
    *(bytes<0>*)<sym> = t426;

    // 0x141a3b9cd: add r12d, eax
    *(bytes<0>*)<sym> = t427;

    // 0x141a3b9d3: and edx, r10d
    *(bytes<0>*)<sym> = t428;

    // 0x141a3b9d8: cmp r14d, 0x1c
    *(bytes<0>*)<sym> = t429;

    // 0x141a3b9df: add r10d, ebx
    *(bytes<0>*)<sym> = t430;

    // 0x141a3b9f6: cmp ecx, edx
    *(bytes<0>*)<sym> = t431;

    // 0x141a3b9fb: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t432;

    // 0x141a3ba09: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t433;

    // 0x141a3ba27: movzx eax, bl
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x141a3ba31: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t436;
    *(uint8_t*)0x7fff001fedae = t437;
    *(uint8_t*)0x7fff001fedad = t438;
    *(uint8_t*)0x7fff001fedac = t439;
    *(uint8_t*)0x7fff001fedab = t440;
    *(uint8_t*)0x7fff001fedaa = t441;
    *(uint8_t*)0x7fff001feda9 = t442;
    *(uint64_t*)0x7fff001feda8 = v5759;

    // 0x141a3ba42: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t443;
    *(uint8_t*)0x7fff001fedb6 = t444;
    *(uint8_t*)0x7fff001fedb5 = t445;
    *(uint8_t*)0x7fff001fedb4 = t446;
    *(uint8_t*)0x7fff001fedb3 = t447;
    *(uint8_t*)0x7fff001fedb2 = t448;
    *(uint8_t*)0x7fff001fedb1 = t449;
    *(uint64_t*)0x7fff001fedb0 = v5787;

    // 0x141a3ba9b: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v5821;

    // 0x141a3baa9: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3bab3: cmp dl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3bae1: cmp r8b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3baeb: test r10b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3baf9: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3bb03: test bl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3bb39: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6159;

    // 0x141a3bb4b: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v6182;

    // 0x141a3bc07: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t450;
    *(uint8_t*)0x7fff001fedc6 = t451;
    *(uint8_t*)0x7fff001fedc5 = t452;
    *(uint8_t*)0x7fff001fedc4 = t453;
    *(uint8_t*)0x7fff001fedc3 = t454;
    *(uint8_t*)0x7fff001fedc2 = t455;
    *(uint8_t*)0x7fff001fedc1 = t456;
    *(uint64_t*)0x7fff001fedc0 = v6277;

    // 0x141a3bc38: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t457;
    *(uint8_t*)0x7fff001fed3e = t458;
    *(uint8_t*)0x7fff001fed3d = t459;
    *(uint8_t*)0x7fff001fed3c = t460;
    *(uint8_t*)0x7fff001fed3b = t461;
    *(uint8_t*)0x7fff001fed3a = t462;
    *(uint8_t*)0x7fff001fed39 = t463;
    *(uint64_t*)0x7fff001fed38 = v6478;

    // 0x141a3bc8b: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t464;
    *(uint8_t*)0x7fff001fedb6 = t465;
    *(uint8_t*)0x7fff001fedb5 = t466;
    *(uint8_t*)0x7fff001fedb4 = t467;
    *(uint8_t*)0x7fff001fedb3 = t468;
    *(uint8_t*)0x7fff001fedb2 = t469;
    *(uint8_t*)0x7fff001fedb1 = t470;
    *(uint64_t*)0x7fff001fedb0 = v6564;

    // 0x141a3bc97: and eax, edi
    *(bytes<0>*)<sym> = t471;

    // 0x141a3bc99: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t472;
    *(uint8_t*)0x7fff001fee16 = t473;
    *(uint8_t*)0x7fff001fee15 = t474;
    *(uint8_t*)0x7fff001fee14 = t475;
    *(uint8_t*)0x7fff001fee13 = t476;
    *(uint8_t*)0x7fff001fee12 = t477;
    *(uint8_t*)0x7fff001fee11 = t478;
    *(uint64_t*)0x7fff001fee10 = v6587;

    // 0x141a3bd4b: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3bd6e: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3bd73: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a3bdaf: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6946;

    // 0x141a3bdc0: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6993;

    // 0x141a3bdee: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v7043;

    // 0x141a3be19: mov qword ptr [rax + r10], rcx
    *(uint64_t*)0x7fff001fecb0 = v7092;

    // 0x141a3bf35: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v7423;

    // 0x141a3bf70: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v7493;

    // 0x141a3bfd2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7606;

    // 0x141a3c09e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7840;

    // 0x141a3c0e8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x20cc4102c5b37ed7;

    // 0x141a3c0fc: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v7952;

    // 0x141a3c17c: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v8109;

    // 0x141a3c194: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v8030;

    // 0x141a3c1af: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8165;

    // 0x141a3c231: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8324;

    // 0x141a3c248: cmp r13, rax
    *(bytes<0>*)<sym> = 0x33e793be2cac5e94;

    // 0x141a3c251: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v8370;

    // 0x141a3c298: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7be4751b7ccc4ab5;

    // 0x141a3c29f: mov dword ptr [rbp - 0x70], esi
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x141a3c2d8: mov qword ptr [rcx + r14], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x1b;
    *(uint8_t*)0x7fff001fecb1 = 0x8;
    *(uint64_t*)0x7fff001fecb0 = v8522;

    // 0x141a3c2f0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x6a724df4597a0fba;

    // 0x141a3c2fc: mov dword ptr [rbp - 0x50], edi
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x141a3c444: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v8720;

    // 0x141a3c459: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v9021;

    // 0x141a3c4a1: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee26 = 0xae;
    *(uint8_t*)0x7fff001fee25 = 0xe2;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x26;
    *(uint8_t*)0x7fff001fee22 = 0xfb;
    *(uint8_t*)0x7fff001fee21 = 0x3e;
    *(uint64_t*)0x7fff001fee20 = v9093;

    // 0x141a3c4ac: mov qword ptr [r12], rsi
    *(uint64_t*)0x7fff001fee40 = v9093;

    // 0x141a3c4b0: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t479;
    *(uint8_t*)0x7fff001fee4e = t480;
    *(uint8_t*)0x7fff001fee4d = t481;
    *(uint8_t*)0x7fff001fee4c = t482;
    *(uint8_t*)0x7fff001fee4b = t483;
    *(uint8_t*)0x7fff001fee4a = t484;
    *(uint8_t*)0x7fff001fee49 = t485;
    *(uint64_t*)0x7fff001fee48 = v9045;

    // 0x141a3c4c6: movzx esi, sil
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x141a3c515: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t488;
    *(uint8_t*)0x7fff001fee76 = t489;
    *(uint8_t*)0x7fff001fee75 = t490;
    *(uint8_t*)0x7fff001fee74 = t491;
    *(uint8_t*)0x7fff001fee73 = t492;
    *(uint8_t*)0x7fff001fee72 = t493;
    *(uint8_t*)0x7fff001fee71 = t494;
    *(uint64_t*)0x7fff001fee70 = v9257;

    // 0x141a3c535: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9295;

    // 0x141a3c560: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t495;
    *(uint8_t*)0x7fff001fee96 = t496;
    *(uint8_t*)0x7fff001fee95 = t497;
    *(uint8_t*)0x7fff001fee94 = t498;
    *(uint8_t*)0x7fff001fee93 = t499;
    *(uint8_t*)0x7fff001fee92 = t500;
    *(uint8_t*)0x7fff001fee91 = t501;
    *(uint64_t*)0x7fff001fee90 = v9347;

    // 0x141a3c57d: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t502;
    *(uint8_t*)0x7fff001fef2e = t503;
    *(uint8_t*)0x7fff001fef2d = t504;
    *(uint8_t*)0x7fff001fef2c = t505;
    *(uint8_t*)0x7fff001fef2b = t506;
    *(uint8_t*)0x7fff001fef2a = t507;
    *(uint8_t*)0x7fff001fef29 = t508;
    *(uint64_t*)0x7fff001fef28 = v9382;

    // 0x141a3c750: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v9963;

    // 0x141a3c7b7: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t509;
    *(uint8_t*)0x7fff001fef9e = t510;
    *(uint8_t*)0x7fff001fef9d = t511;
    *(uint8_t*)0x7fff001fef9c = t512;
    *(uint8_t*)0x7fff001fef9b = t513;
    *(uint8_t*)0x7fff001fef9a = t514;
    *(uint8_t*)0x7fff001fef99 = t515;
    *(uint64_t*)0x7fff001fef98 = v10027;

    // 0x141a3c813: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v10176;

    // 0x141a3c81b: mov qword ptr [r12 + 0x160], rdi
    *(uint64_t*)0x7fff001fefa0 = v10168;

    // 0x141a3c8bc: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t520;
    *(uint8_t*)0x7fff001fefb2 = t521;
    *(uint8_t*)0x7fff001fefb1 = t522;
    *(uint64_t*)0x7fff001fefb0 = v10398;

    // 0x141a3c91b: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10495;

    // 0x14293a5c6: push rbp
    *(uint8_t*)0x7fff001fee37 = t523;
    *(uint8_t*)0x7fff001fee36 = t524;
    *(uint8_t*)0x7fff001fee35 = t525;
    *(uint8_t*)0x7fff001fee34 = t526;
    *(uint8_t*)0x7fff001fee33 = t527;
    *(uint8_t*)0x7fff001fee32 = t528;
    *(uint8_t*)0x7fff001fee31 = t529;
    *(uint64_t*)0x7fff001fee30 = v10734;

    // 0x14293a600: cmp r14, rax
    *(bytes<0>*)<sym> = 0x939e6653cba8021;

    // 0x14293a606: mov byte ptr [rbp - 9], bl
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x14293a615: cmp r14, rax
    *(bytes<0>*)<sym> = 0x939e6653cba8022;

    // 0x14293a653: cmp r14, rax
    *(bytes<0>*)<sym> = 0xd82f7ed26c86f03a;

    // 0x14293a6a2: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10935;

    // 0x14293a6c1: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xdf;
    *(uint8_t*)0x7fff001fed76 = 0xae;
    *(uint8_t*)0x7fff001fed75 = 0xe2;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x26;
    *(uint8_t*)0x7fff001fed72 = 0xfb;
    *(uint8_t*)0x7fff001fed71 = 0x3e;
    *(uint64_t*)0x7fff001fed70 = v11001;

    // 0x14293a6cd: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t530;
    *(uint8_t*)0x7fff001fedfe = t531;
    *(uint8_t*)0x7fff001fedfd = t532;
    *(uint8_t*)0x7fff001fedfc = t533;
    *(uint8_t*)0x7fff001fedfb = t534;
    *(uint8_t*)0x7fff001fedfa = t535;
    *(uint8_t*)0x7fff001fedf9 = t536;
    *(uint64_t*)0x7fff001fedf8 = v11014;

    // 0x14293a6d6: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t537;
    *(uint8_t*)0x7fff001fedf6 = t538;
    *(uint8_t*)0x7fff001fedf5 = t539;
    *(uint8_t*)0x7fff001fedf4 = t540;
    *(uint8_t*)0x7fff001fedf3 = t541;
    *(uint8_t*)0x7fff001fedf2 = t542;
    *(uint8_t*)0x7fff001fedf1 = t543;
    *(uint64_t*)0x7fff001fedf0 = v11027;

    // 0x14293a6df: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t544;
    *(uint8_t*)0x7fff001fed46 = t545;
    *(uint8_t*)0x7fff001fed45 = t546;
    *(uint8_t*)0x7fff001fed44 = t547;
    *(uint8_t*)0x7fff001fed43 = t548;
    *(uint8_t*)0x7fff001fed42 = t549;
    *(uint8_t*)0x7fff001fed41 = t550;
    *(uint64_t*)0x7fff001fed40 = v11040;

    // 0x14293a6ee: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t551;
    *(uint8_t*)0x7fff001fed8e = t552;
    *(uint8_t*)0x7fff001fed8d = t553;
    *(uint8_t*)0x7fff001fed8c = t554;
    *(uint8_t*)0x7fff001fed8b = t555;
    *(uint8_t*)0x7fff001fed8a = t556;
    *(uint8_t*)0x7fff001fed89 = t557;
    *(uint64_t*)0x7fff001fed88 = v11053;

    // 0x14293a6fd: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11066;

    // 0x14293a70c: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v11079;

    // 0x14293a71b: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t558;
    *(uint8_t*)0x7fff001fee06 = t559;
    *(uint8_t*)0x7fff001fee05 = t560;
    *(uint8_t*)0x7fff001fee04 = t561;
    *(uint8_t*)0x7fff001fee03 = t562;
    *(uint8_t*)0x7fff001fee02 = t563;
    *(uint8_t*)0x7fff001fee01 = t564;
    *(uint64_t*)0x7fff001fee00 = v11092;

    // 0x14293a727: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t565;
    *(uint8_t*)0x7fff001fed86 = t566;
    *(uint8_t*)0x7fff001fed85 = t567;
    *(uint8_t*)0x7fff001fed84 = t568;
    *(uint8_t*)0x7fff001fed83 = t569;
    *(uint8_t*)0x7fff001fed82 = t570;
    *(uint8_t*)0x7fff001fed81 = t571;
    *(uint64_t*)0x7fff001fed80 = v11105;

    // 0x14293a736: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t572;
    *(uint8_t*)0x7fff001fed7e = t573;
    *(uint8_t*)0x7fff001fed7d = t574;
    *(uint8_t*)0x7fff001fed7c = t575;
    *(uint8_t*)0x7fff001fed7b = t576;
    *(uint8_t*)0x7fff001fed7a = t577;
    *(uint8_t*)0x7fff001fed79 = t578;
    *(uint64_t*)0x7fff001fed78 = v11118;

    // 0x14293a745: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v11131;

    // 0x14293a754: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v11144;

    // 0x14293a763: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t579;
    *(uint8_t*)0x7fff001feda6 = t580;
    *(uint8_t*)0x7fff001feda5 = t581;
    *(uint8_t*)0x7fff001feda4 = t582;
    *(uint8_t*)0x7fff001feda3 = t583;
    *(uint8_t*)0x7fff001feda2 = t584;
    *(uint8_t*)0x7fff001feda1 = t585;
    *(uint64_t*)0x7fff001feda0 = v11157;

    // 0x14293a774: mov qword ptr [r8 + rcx], r9
    *(uint64_t*)0x7fff001ff148 = v10993;

    // 0x14293a7bf: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v10763;

    // 0x14293a7cd: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10877;

    // 0x14293a803: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xfb;
    *(uint8_t*)0x7fff001fed16 = 0xc3;
    *(uint8_t*)0x7fff001fed15 = 0xf3;
    *(uint8_t*)0x7fff001fed14 = 0xbf;
    *(uint8_t*)0x7fff001fed13 = 0x5d;
    *(uint8_t*)0x7fff001fed12 = 0x85;
    *(uint8_t*)0x7fff001fed11 = 0x8d;
    *(uint64_t*)0x7fff001fed10 = v11330;

    // 0x14293a80d: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x30;
    *(uint8_t*)0x7fff001fed1e = 0xd5;
    *(uint8_t*)0x7fff001fed1d = 0x5c;
    *(uint8_t*)0x7fff001fed1c = 0xb5;
    *(uint8_t*)0x7fff001fed1b = 0x69;
    *(uint8_t*)0x7fff001fed1a = 0xb9;
    *(uint8_t*)0x7fff001fed19 = 0xb2;
    *(uint64_t*)0x7fff001fed18 = v11349;

    // 0x14293a828: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x4;
    *(uint8_t*)0x7fff001fed0e = 0x3c;
    *(uint8_t*)0x7fff001fed0d = 0x8c;
    *(uint8_t*)0x7fff001fed0c = 0x3f;
    *(uint8_t*)0x7fff001fed0b = 0xa2;
    *(uint8_t*)0x7fff001fed0a = 0x9a;
    *(uint8_t*)0x7fff001fed09 = 0x62;
    *(uint64_t*)0x7fff001fed08 = v11382;

    // 0x14293a82f: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x14293a877: mov dword ptr [rdi + rcx], edx
    *(uint32_t*)0x7fff001fecc0 = 0x84e07db5;

    // 0x14293a8ab: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xa24405c5dfdd118a;

    // 0x14293a8df: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11547;

    // 0x14293a934: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fecc7 = 0xf4;
    *(uint8_t*)0x7fff001fecc6 = 0x44;
    *(uint8_t*)0x7fff001fecc5 = 0x4;
    *(uint8_t*)0x7fff001fecc4 = 0xbd;
    *(uint8_t*)0x7fff001fecc3 = 0xd5;
    *(uint8_t*)0x7fff001fecc2 = 0xa5;
    *(uint8_t*)0x7fff001fecc1 = 0x39;
    *(uint64_t*)0x7fff001fecc0 = v11681;

    // 0x14293a978: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11764;

    // 0x14293a9b7: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v11828;

    // 0x14293aa1d: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v10761;

    // 0x14293aa43: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t586;
    *(uint8_t*)0x7fff001fed3e = t587;
    *(uint8_t*)0x7fff001fed3d = t588;
    *(uint8_t*)0x7fff001fed3c = t589;
    *(uint8_t*)0x7fff001fed3b = t590;
    *(uint8_t*)0x7fff001fed3a = t591;
    *(uint8_t*)0x7fff001fed39 = t592;
    *(uint64_t*)0x7fff001fed38 = v11962;

    // 0x14293aa71: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v12020;

    // 0x14293ab03: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xa8;
    *(uint8_t*)0x7fff001fed26 = 0x39;
    *(uint8_t*)0x7fff001fed25 = 0x3c;
    *(uint8_t*)0x7fff001fed24 = 0xa0;
    *(uint8_t*)0x7fff001fed23 = 0xd2;
    *(uint8_t*)0x7fff001fed22 = 0x91;
    *(uint8_t*)0x7fff001fed21 = 0x99;
    *(uint64_t*)0x7fff001fed20 = v12196;

    // 0x14293ab24: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2acb34896b4fd056;

    // 0x14293ab68: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9aa1ff458ed51043;

    // 0x14293ab6f: mov byte ptr [rbp - 7], r15b
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x14293abb4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe00f20f201914ce1;

    // 0x14293abbe: mov dword ptr [rbp - 0x4c], edi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x14293ac22: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12522;

    // 0x14293ac42: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12563;

    // 0x14293ac5a: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x14293ac9a: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14293acb1: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12471;

    // 0x14293ace9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6f7a8c5557d51d6a;

    // 0x14293acf3: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14293ad22: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12823;

    // 0x14293ad30: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0xf8;
    *(uint8_t*)0x7fff001fed2e = 0xeb;
    *(uint8_t*)0x7fff001fed2d = 0xc4;
    *(uint8_t*)0x7fff001fed2c = 0xc;
    *(uint8_t*)0x7fff001fed2b = 0x6a;
    *(uint8_t*)0x7fff001fed2a = 0x93;
    *(uint8_t*)0x7fff001fed29 = 0xb7;
    *(uint64_t*)0x7fff001fed28 = v12852;

    // 0x14293adb6: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x55;
    *(uint8_t*)0x7fff001fedce = 0xfc;
    *(uint8_t*)0x7fff001fedcd = 0x9c;
    *(uint8_t*)0x7fff001fedcc = 0xaa;
    *(uint8_t*)0x7fff001fedcb = 0xe8;
    *(uint8_t*)0x7fff001fedca = 0xd1;
    *(uint8_t*)0x7fff001fedc9 = 0xff;
    *(uint64_t*)0x7fff001fedc8 = v10765;

    // 0x14293adc0: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x58;

    // 0x14293ade0: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13061;

    // 0x14293adf8: cmp r9, rcx
    *(bytes<0>*)<sym> = t593;

    // 0x14293adfe: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t594;
    *(uint8_t*)0x7fff001fee2e = t594;

    // 0x14293ae3c: cmp rdi, rcx
    *(bytes<0>*)<sym> = t595;

    // 0x14293ae42: mov r14d, edx
    *(bytes<0>*)<sym> = t596;

    // 0x14293ae45: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t596;

    // 0x14293ae89: cmp rdi, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x14293ae8f: mov r8d, edx
    *(bytes<0>*)<sym> = t598;

    // 0x14293ae92: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t599;
    *(uint32_t*)0x7fff001fedec = t598;

    // 0x14293aec4: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t600;
    *(uint8_t*)0x7fff001fed4e = t601;
    *(uint8_t*)0x7fff001fed4d = t602;
    *(uint8_t*)0x7fff001fed4c = t603;
    *(uint8_t*)0x7fff001fed4b = t604;
    *(uint8_t*)0x7fff001fed4a = t605;
    *(uint8_t*)0x7fff001fed49 = t606;
    *(uint64_t*)0x7fff001fed48 = v13342;

    // 0x14293aed4: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v13078;

    // 0x14293af46: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13505;

    // 0x14293af74: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13560;

    // 0x14293af89: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd520bd14bc5ba66c;

    // 0x14293af90: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14293afcd: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v9106;

    // 0x14293afd7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x15f09ba0f28553de;

    // 0x14293afe1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v13686;

    // 0x14293b02a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9f122dd48ecb1413;

    // 0x14293b065: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13834;

    // 0x14293b0b8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x3d;
    *(uint8_t*)0x7fff001fee0e = 0x77;
    *(uint8_t*)0x7fff001fee0d = 0xb5;
    *(uint8_t*)0x7fff001fee0c = 0x97;
    *(uint8_t*)0x7fff001fee0b = 0x58;
    *(uint8_t*)0x7fff001fee0a = 0xde;
    *(uint8_t*)0x7fff001fee09 = 0x1c;
    *(uint64_t*)0x7fff001fee08 = v13946;

    // 0x14293b0e3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14003;

    // 0x14293b11a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13935;

    // 0x14293b12c: mov qword ptr [r9], r13
    *(uint8_t*)0x7fff001fee47 = 0x3d;
    *(uint8_t*)0x7fff001fee46 = 0x77;
    *(uint8_t*)0x7fff001fee45 = 0xb5;
    *(uint8_t*)0x7fff001fee44 = 0x97;
    *(uint8_t*)0x7fff001fee43 = 0x58;
    *(uint8_t*)0x7fff001fee42 = 0xde;
    *(uint8_t*)0x7fff001fee41 = 0x1c;
    *(uint64_t*)0x7fff001fee40 = v13954;

    // 0x14293b12f: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t607;
    *(uint8_t*)0x7fff001fee4e = t608;
    *(uint8_t*)0x7fff001fee4d = t609;
    *(uint8_t*)0x7fff001fee4c = t610;
    *(uint8_t*)0x7fff001fee4b = t611;
    *(uint8_t*)0x7fff001fee4a = t612;
    *(uint8_t*)0x7fff001fee49 = t613;
    *(uint64_t*)0x7fff001fee48 = v14101;

    // 0x14293b161: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14164;

    // 0x14293b17c: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t614;
    *(uint8_t*)0x7fff001fee76 = t615;
    *(uint8_t*)0x7fff001fee75 = t616;
    *(uint8_t*)0x7fff001fee74 = t617;
    *(uint8_t*)0x7fff001fee73 = t618;
    *(uint8_t*)0x7fff001fee72 = t619;
    *(uint8_t*)0x7fff001fee71 = t620;
    *(uint64_t*)0x7fff001fee70 = v14212;

    // 0x14293b1bb: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14254;

    // 0x14293b1c8: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14296;

    // 0x14293b1d9: mov qword ptr [r9 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t621;
    *(uint8_t*)0x7fff001fee96 = t622;
    *(uint8_t*)0x7fff001fee95 = t623;
    *(uint8_t*)0x7fff001fee94 = t624;
    *(uint8_t*)0x7fff001fee93 = t625;
    *(uint8_t*)0x7fff001fee92 = t626;
    *(uint8_t*)0x7fff001fee91 = t627;
    *(uint64_t*)0x7fff001fee90 = v14327;

    // 0x14293b239: mov qword ptr [r9 + 0x88], rdx
    *(uint64_t*)0x7fff001feec8 = v14440;

    // 0x14293b263: mov eax, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t598;

    // 0x14293b275: mov ebx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t596;

    // 0x14293b2f2: mov qword ptr [r14 + 0xd8], rax
    *(uint64_t*)0x7fff001fef18 = v14684;

    // 0x14293b2f9: mov qword ptr [r14 + 0xe0], rdx
    *(uint64_t*)0x7fff001fef20 = v14692;

    // 0x14293b329: mov qword ptr [r14 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v14754;

    // 0x14293b374: mov qword ptr [r14 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v14856;

    // 0x14293b3da: mov qword ptr [r14 + 0x158], r8
    *(uint64_t*)0x7fff001fef98 = v14899;

    // 0x14293b3e1: mov qword ptr [r14 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v14948;

    // 0x14293b3e8: mov qword ptr [r14 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v14956;

    // 0x14293b459: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t628;
    *(uint8_t*)0x7fff001fefb6 = t629;
    *(uint8_t*)0x7fff001fefb5 = t630;
    *(uint8_t*)0x7fff001fefb4 = t631;
    *(uint8_t*)0x7fff001fefb3 = t632;
    *(uint8_t*)0x7fff001fefb2 = t633;
    *(uint8_t*)0x7fff001fefb1 = t634;
    *(uint64_t*)0x7fff001fefb0 = v15118;

    // 0x14293b4ca: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v15234;

    // 0x14293b535: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15352;

    // 0x14293b555: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v15385;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v15540;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t635;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff147 = v2644;
    *(uint8_t*)0x7fff001ff146 = v2645;
    *(uint8_t*)0x7fff001ff145 = v2646;
    *(uint8_t*)0x7fff001ff144 = v2647;
    *(uint8_t*)0x7fff001ff143 = v2648;
    *(uint8_t*)0x7fff001ff142 = v2649;
    *(uint8_t*)0x7fff001ff141 = v2650;
    *(uint8_t*)0x7fff001ff140 = v2651;
    *(uint8_t*)0x7fff001ff13f = v15127;
    *(uint8_t*)0x7fff001ff13e = v15128;
    *(uint8_t*)0x7fff001ff13d = v15129;
    *(uint8_t*)0x7fff001ff13c = v15130;
    *(uint8_t*)0x7fff001ff13b = v15131;
    *(uint8_t*)0x7fff001ff13a = v15132;
    *(uint8_t*)0x7fff001ff139 = v15133;
    *(uint128_t*)0x7fff001ff138 = v15626;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t636;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0f7 = v2535;
    *(uint8_t*)0x7fff001ff0f6 = v2536;
    *(uint8_t*)0x7fff001ff0f5 = v2537;
    *(uint8_t*)0x7fff001ff0f4 = v2538;
    *(uint8_t*)0x7fff001ff0f3 = v2539;
    *(uint8_t*)0x7fff001ff0f2 = v2540;
    *(uint8_t*)0x7fff001ff0f1 = v2541;
    *(uint8_t*)0x7fff001ff0f0 = v2542;
    *(uint8_t*)0x7fff001ff0ef = v2524;
    *(uint8_t*)0x7fff001ff0ee = v2525;
    *(uint8_t*)0x7fff001ff0ed = v2526;
    *(uint8_t*)0x7fff001ff0ec = v2527;
    *(uint8_t*)0x7fff001ff0eb = v2528;
    *(uint8_t*)0x7fff001ff0ea = v2529;
    *(uint8_t*)0x7fff001ff0e9 = v2530;
    *(uint128_t*)0x7fff001ff0e8 = v15777;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t637;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0d7 = v2494;
    *(uint8_t*)0x7fff001ff0d6 = v2495;
    *(uint8_t*)0x7fff001ff0d5 = v2496;
    *(uint8_t*)0x7fff001ff0d4 = v2497;
    *(uint8_t*)0x7fff001ff0d3 = v2498;
    *(uint8_t*)0x7fff001ff0d2 = v2499;
    *(uint8_t*)0x7fff001ff0d1 = v2500;
    *(uint8_t*)0x7fff001ff0d0 = v2501;
    *(uint8_t*)0x7fff001ff0cf = v2483;
    *(uint8_t*)0x7fff001ff0ce = v2484;
    *(uint8_t*)0x7fff001ff0cd = v2485;
    *(uint8_t*)0x7fff001ff0cc = v2486;
    *(uint8_t*)0x7fff001ff0cb = v2487;
    *(uint8_t*)0x7fff001ff0ca = v2488;
    *(uint8_t*)0x7fff001ff0c9 = v2489;
    *(uint128_t*)0x7fff001ff0c8 = v15838;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t638;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = v2472;
    *(uint8_t*)0x7fff001ff0c6 = v2473;
    *(uint8_t*)0x7fff001ff0c5 = v2474;
    *(uint8_t*)0x7fff001ff0c4 = v2475;
    *(uint8_t*)0x7fff001ff0c3 = v2476;
    *(uint8_t*)0x7fff001ff0c2 = v2477;
    *(uint8_t*)0x7fff001ff0c1 = v2478;
    *(uint8_t*)0x7fff001ff0c0 = v2479;
    *(uint8_t*)0x7fff001ff0bf = v14759;
    *(uint8_t*)0x7fff001ff0be = v14760;
    *(uint8_t*)0x7fff001ff0bd = v14761;
    *(uint8_t*)0x7fff001ff0bc = v14762;
    *(uint8_t*)0x7fff001ff0bb = v14763;
    *(uint8_t*)0x7fff001ff0ba = v14764;
    *(uint8_t*)0x7fff001ff0b9 = v14765;
    *(uint128_t*)0x7fff001ff0b8 = v15869;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t639;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0b7 = v9391;
    *(uint8_t*)0x7fff001ff0b6 = v9392;
    *(uint8_t*)0x7fff001ff0b5 = v9393;
    *(uint8_t*)0x7fff001ff0b4 = v9394;
    *(uint8_t*)0x7fff001ff0b3 = v9395;
    *(uint8_t*)0x7fff001ff0b2 = v9396;
    *(uint8_t*)0x7fff001ff0b1 = v9397;
    *(uint8_t*)0x7fff001ff0b0 = v9398;
    *(uint8_t*)0x7fff001ff0af = v14712;
    *(uint8_t*)0x7fff001ff0ae = v14713;
    *(uint8_t*)0x7fff001ff0ad = v14714;
    *(uint8_t*)0x7fff001ff0ac = v14715;
    *(uint8_t*)0x7fff001ff0ab = v14716;
    *(uint8_t*)0x7fff001ff0aa = v14717;
    *(uint8_t*)0x7fff001ff0a9 = v14718;
    *(uint128_t*)0x7fff001ff0a8 = v15900;
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint128_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x1;
    *(uint8_t*)0x7fff001ff08b = 0x40;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x3d;
    *(uint128_t*)0x7fff001ff088 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x7f;
    *(uint8_t*)0x7fff001ff074 = 0xff;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x1f;
    *(uint8_t*)0x7fff001ff071 = 0xf0;
    *(uint8_t*)0x7fff001ff070 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x2;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint128_t*)0x7fff001ff048 = 0x0;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t640;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2184;
    *(uint8_t*)0x7fff001ff026 = v2185;
    *(uint8_t*)0x7fff001ff025 = v2186;
    *(uint8_t*)0x7fff001ff024 = v2187;
    *(uint8_t*)0x7fff001ff023 = v2188;
    *(uint8_t*)0x7fff001ff022 = v2189;
    *(uint8_t*)0x7fff001ff021 = v2190;
    *(uint8_t*)0x7fff001ff020 = v2191;
    *(uint8_t*)0x7fff001ff01f = v14336;
    *(uint8_t*)0x7fff001ff01e = v14337;
    *(uint8_t*)0x7fff001ff01d = v14338;
    *(uint8_t*)0x7fff001ff01c = v14339;
    *(uint8_t*)0x7fff001ff01b = v14340;
    *(uint8_t*)0x7fff001ff01a = v14341;
    *(uint8_t*)0x7fff001ff019 = v14342;
    *(uint128_t*)0x7fff001ff018 = v16171;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x60;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x4;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t641;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2143;
    *(uint8_t*)0x7fff001ff006 = v2144;
    *(uint8_t*)0x7fff001ff005 = v2145;
    *(uint8_t*)0x7fff001ff004 = v2146;
    *(uint8_t*)0x7fff001ff003 = v2147;
    *(uint8_t*)0x7fff001ff002 = v2148;
    *(uint8_t*)0x7fff001ff001 = v2149;
    *(uint8_t*)0x7fff001ff000 = v2150;
    *(uint8_t*)0x7fff001fefff = v14221;
    *(uint8_t*)0x7fff001feffe = v14222;
    *(uint8_t*)0x7fff001feffd = v14223;
    *(uint8_t*)0x7fff001feffc = v14224;
    *(uint8_t*)0x7fff001feffb = v14225;
    *(uint8_t*)0x7fff001feffa = v14226;
    *(uint8_t*)0x7fff001feff9 = v14227;
    *(uint128_t*)0x7fff001feff8 = v16232;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t642;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v14123;
    *(uint8_t*)0x7fff001fefd6 = v14124;
    *(uint8_t*)0x7fff001fefd5 = v14125;
    *(uint8_t*)0x7fff001fefd4 = v14126;
    *(uint8_t*)0x7fff001fefd3 = v14127;
    *(uint8_t*)0x7fff001fefd2 = v14128;
    *(uint8_t*)0x7fff001fefd1 = v14129;
    *(uint8_t*)0x7fff001fefcf = v14112;
    *(uint8_t*)0x7fff001fefce = v14113;
    *(uint8_t*)0x7fff001fefcd = v14114;
    *(uint8_t*)0x7fff001fefcc = v14115;
    *(uint8_t*)0x7fff001fefcb = v14116;
    *(uint8_t*)0x7fff001fefca = v14117;
    *(uint8_t*)0x7fff001fefc9 = v14118;
    *(uint128_t*)0x7fff001fefc8 = v16323;

    // 0x14016b893: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fefc8 = v16378;

    // 0x14016b8a4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff16f = 0x13;
    *(uint8_t*)0x7fff001ff16e = 0xbd;
    *(uint8_t*)0x7fff001ff16d = 0x99;
    *(uint8_t*)0x7fff001ff16c = 0xc2;
    *(uint8_t*)0x7fff001ff16b = 0xd9;
    *(uint8_t*)0x7fff001ff16a = 0x27;
    *(uint8_t*)0x7fff001ff169 = 0x6b;
    *(uint64_t*)0x7fff001ff168 = v16399;

    // 0x1419d37e3: push rbp
    *(uint8_t*)0x7fff001fefb7 = t643;
    *(uint8_t*)0x7fff001fefb6 = t644;
    *(uint8_t*)0x7fff001fefb5 = t645;
    *(uint8_t*)0x7fff001fefb4 = t646;
    *(uint8_t*)0x7fff001fefb3 = t647;
    *(uint8_t*)0x7fff001fefb2 = t648;
    *(uint8_t*)0x7fff001fefb1 = t649;
    *(uint64_t*)0x7fff001fefb0 = v15536;

    // 0x1419d37f6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fef80 = v16460;

    // 0x1419d3816: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7bc8af9895827aaa;

    // 0x1419d381c: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v16494;

    // 0x1419d3840: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001feeaf = 0x6e;
    *(uint8_t*)0x7fff001feeae = 0xe3;
    *(uint8_t*)0x7fff001feead = 0x4;
    *(uint8_t*)0x7fff001feeac = 0xb1;
    *(uint8_t*)0x7fff001feeab = 0x7d;
    *(uint8_t*)0x7fff001feeaa = 0x39;
    *(uint8_t*)0x7fff001feea9 = 0x55;
    *(uint64_t*)0x7fff001feea8 = v16526;

    // 0x1419d385f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd4624ab7fa0b8776;

    // 0x1419d3872: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xf58f14fc0eb75ec1;

    // 0x1419d3878: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v16590;

    // 0x1419d38e9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fefa0 = v16723;

    // 0x1419d38f0: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fef88 = v16741;

    // 0x1419d3923: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fef17 = 0x13;
    *(uint8_t*)0x7fff001fef16 = 0xc4;
    *(uint8_t*)0x7fff001fef15 = 0xb6;
    *(uint8_t*)0x7fff001fef14 = 0xac;
    *(uint8_t*)0x7fff001fef13 = 0x84;
    *(uint8_t*)0x7fff001fef12 = 0x6e;
    *(uint8_t*)0x7fff001fef11 = 0x86;
    *(uint64_t*)0x7fff001fef10 = v16712;

    // 0x1419d3939: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fef0f = 0xe9;
    *(uint8_t*)0x7fff001fef0e = 0x1d;
    *(uint8_t*)0x7fff001fef0d = 0xb9;
    *(uint8_t*)0x7fff001fef0c = 0x7c;
    *(uint8_t*)0x7fff001fef0b = 0xe5;
    *(uint8_t*)0x7fff001fef0a = 0x8d;
    *(uint8_t*)0x7fff001fef09 = 0xac;
    *(uint64_t*)0x7fff001fef08 = v16832;

    // 0x1419d3943: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fef90 = v16850;

    // 0x1419d3985: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7964bc1bc6bbd0e4;

    // 0x1419d398b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fef70 = v16945;

    // 0x1419d3993: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fef98 = v16958;

    // 0x1419d3a11: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fef78 = v16971;

    // 0x1419d3a3a: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001feed7 = 0x9c;
    *(uint8_t*)0x7fff001feed6 = 0xbd;
    *(uint8_t*)0x7fff001feed5 = 0xa2;
    *(uint8_t*)0x7fff001feed4 = 0x34;
    *(uint8_t*)0x7fff001feed3 = 0x8d;
    *(uint8_t*)0x7fff001feed2 = 0xeb;
    *(uint8_t*)0x7fff001feed1 = 0x96;
    *(uint64_t*)0x7fff001feed0 = v17071;

    // 0x1419d3a97: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9262dc50523e8d8e;

    // 0x1419d3aae: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v17279;

    // 0x1419d3af5: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x7f;
    *(uint8_t*)0x7fff001fef6c = 0xff;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x1f;
    *(uint8_t*)0x7fff001fef69 = 0xef;
    *(uint64_t*)0x7fff001fef68 = v16355;

    // 0x1419d3bad: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfa6d834e02bafe37;

    // 0x1419d3bc1: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v17596;

    // 0x1419d3bc9: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v17614;

    // 0x1419d3bda: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v17631;

    // 0x1419d3be5: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v17649;

    // 0x1419d3c28: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v17722;

    // 0x1419d3c32: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fef2f = 0xbb;
    *(uint8_t*)0x7fff001fef2e = 0xe5;
    *(uint8_t*)0x7fff001fef2d = 0x9;
    *(uint8_t*)0x7fff001fef2c = 0x2c;
    *(uint8_t*)0x7fff001fef2b = 0xf4;
    *(uint8_t*)0x7fff001fef2a = 0xec;
    *(uint8_t*)0x7fff001fef29 = 0xbb;
    *(uint64_t*)0x7fff001fef28 = v17737;

    // 0x1419d3c3d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001feedf = t650;
    *(uint8_t*)0x7fff001feede = t651;
    *(uint8_t*)0x7fff001feedd = t652;
    *(uint8_t*)0x7fff001feedc = t653;
    *(uint8_t*)0x7fff001feedb = t654;
    *(uint8_t*)0x7fff001feeda = t655;
    *(uint8_t*)0x7fff001feed9 = t656;
    *(uint64_t*)0x7fff001feed8 = v17750;

    // 0x1419d3c48: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fef07 = t657;
    *(uint8_t*)0x7fff001fef06 = t658;
    *(uint8_t*)0x7fff001fef05 = t659;
    *(uint8_t*)0x7fff001fef04 = t660;
    *(uint8_t*)0x7fff001fef03 = t661;
    *(uint8_t*)0x7fff001fef02 = t662;
    *(uint8_t*)0x7fff001fef01 = t663;
    *(uint64_t*)0x7fff001fef00 = v17763;

    // 0x1419d3c53: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001feec7 = t664;
    *(uint8_t*)0x7fff001feec6 = t665;
    *(uint8_t*)0x7fff001feec5 = t666;
    *(uint8_t*)0x7fff001feec4 = t667;
    *(uint8_t*)0x7fff001feec3 = t668;
    *(uint8_t*)0x7fff001feec2 = t669;
    *(uint8_t*)0x7fff001feec1 = t670;
    *(uint64_t*)0x7fff001feec0 = v17776;

    // 0x1419d3c61: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v17789;

    // 0x1419d3c6c: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x40;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x3d;
    *(uint64_t*)0x7fff001feec8 = v17802;

    // 0x1419d3c7a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fef37 = t671;
    *(uint8_t*)0x7fff001fef36 = t672;
    *(uint8_t*)0x7fff001fef35 = t673;
    *(uint8_t*)0x7fff001fef34 = t674;
    *(uint8_t*)0x7fff001fef33 = t675;
    *(uint8_t*)0x7fff001fef32 = t676;
    *(uint8_t*)0x7fff001fef31 = t677;
    *(uint64_t*)0x7fff001fef30 = v17815;

    // 0x1419d3c85: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fef5f = t678;
    *(uint8_t*)0x7fff001fef5e = t679;
    *(uint8_t*)0x7fff001fef5d = t680;
    *(uint8_t*)0x7fff001fef5c = t681;
    *(uint8_t*)0x7fff001fef5b = t682;
    *(uint8_t*)0x7fff001fef5a = t683;
    *(uint8_t*)0x7fff001fef59 = t684;
    *(uint64_t*)0x7fff001fef58 = v17828;

    // 0x1419d3c90: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v17841;

    // 0x1419d3c97: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7fff001feea7 = t671;
    *(uint8_t*)0x7fff001feea6 = t672;
    *(uint8_t*)0x7fff001feea5 = t673;
    *(uint8_t*)0x7fff001feea4 = t674;
    *(uint8_t*)0x7fff001feea3 = t675;
    *(uint8_t*)0x7fff001feea2 = t676;
    *(uint8_t*)0x7fff001feea1 = t677;
    *(uint64_t*)0x7fff001feea0 = v17815;

    // 0x1419d3cdf: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fef60 = v17923;

    // 0x1419d3ce7: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001feea0 = v17923;

    // 0x1419d3d1a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf58f14fc0eb75ec2;

    // 0x1419d3daa: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001feea7 = 0x19;
    *(uint8_t*)0x7fff001feea6 = 0x7a;
    *(uint8_t*)0x7fff001feea5 = 0xa1;
    *(uint8_t*)0x7fff001feea4 = 0x81;
    *(uint8_t*)0x7fff001feea3 = 0x24;
    *(uint8_t*)0x7fff001feea2 = 0xb9;
    *(uint8_t*)0x7fff001feea1 = 0xb2;
    *(uint64_t*)0x7fff001feea0 = v18151;

    // 0x1419d3ed1: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2430fba96394995f;

    // 0x1419d3ee2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v18531;

    // 0x1419d3f18: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v18593;

    // 0x1419d3f4f: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fefaf = 0x5;
    *(uint8_t*)0x7fff001fefae = 0x4;
    *(uint8_t*)0x7fff001fefad = 0x82;
    *(uint8_t*)0x7fff001fefac = 0x6c;
    *(uint8_t*)0x7fff001fefab = 0x9c;
    *(uint8_t*)0x7fff001fefaa = 0x53;
    *(uint8_t*)0x7fff001fefa9 = 0x28;
    *(uint64_t*)0x7fff001fefa8 = v18662;

    // 0x1419d3f7a: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fef27 = 0x13;
    *(uint8_t*)0x7fff001fef26 = 0xbd;
    *(uint8_t*)0x7fff001fef25 = 0x99;
    *(uint8_t*)0x7fff001fef24 = 0xc2;
    *(uint8_t*)0x7fff001fef23 = 0xd9;
    *(uint8_t*)0x7fff001fef22 = 0x27;
    *(uint8_t*)0x7fff001fef21 = 0x6b;
    *(uint64_t*)0x7fff001fef20 = v18093;

    // 0x1419d3f98: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x6e;
    *(uint8_t*)0x7fff001fefa6 = 0x76;
    *(uint8_t*)0x7fff001fefa5 = 0xba;
    *(uint8_t*)0x7fff001fefa4 = 0xe7;
    *(uint8_t*)0x7fff001fefa3 = 0x75;
    *(uint8_t*)0x7fff001fefa2 = 0x3;
    *(uint8_t*)0x7fff001fefa1 = 0x5c;
    *(uint64_t*)0x7fff001fefa0 = v18752;

    // 0x1419d4091: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fef7f = 0xb2;
    *(uint8_t*)0x7fff001fef7e = 0x60;
    *(uint8_t*)0x7fff001fef7d = 0x83;
    *(uint8_t*)0x7fff001fef7c = 0xb;
    *(uint8_t*)0x7fff001fef7b = 0x7a;
    *(uint8_t*)0x7fff001fef7a = 0xe8;
    *(uint8_t*)0x7fff001fef79 = 0x8;
    *(uint64_t*)0x7fff001fef78 = v19036;

    // 0x1419d40bb: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v18862;

    // 0x1419d40e1: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v19130;

    // 0x1419d4110: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v19178;

    // 0x1419d411c: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v19211;

    // 0x1419d4191: mov qword ptr [rcx], r13
    *(uint8_t*)0x7fff001fefcf = 0xb2;
    *(uint8_t*)0x7fff001fefce = 0x60;
    *(uint8_t*)0x7fff001fefcd = 0x83;
    *(uint8_t*)0x7fff001fefcc = 0xb;
    *(uint8_t*)0x7fff001fefcb = 0x7a;
    *(uint8_t*)0x7fff001fefca = 0xe8;
    *(uint8_t*)0x7fff001fefc9 = 0x8;
    *(uint64_t*)0x7fff001fefc8 = v19036;

    // 0x1419d4194: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fefd7 = t685;
    *(uint8_t*)0x7fff001fefd6 = t686;
    *(uint8_t*)0x7fff001fefd5 = t687;
    *(uint8_t*)0x7fff001fefd4 = t688;
    *(uint8_t*)0x7fff001fefd3 = t689;
    *(uint8_t*)0x7fff001fefd2 = t690;
    *(uint8_t*)0x7fff001fefd1 = t691;
    *(uint64_t*)0x7fff001fefd0 = v19369;

    // 0x1419d4200: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fefff = t692;
    *(uint8_t*)0x7fff001feffe = t693;
    *(uint8_t*)0x7fff001feffd = t694;
    *(uint8_t*)0x7fff001feffc = t695;
    *(uint8_t*)0x7fff001feffb = t696;
    *(uint8_t*)0x7fff001feffa = t697;
    *(uint8_t*)0x7fff001feff9 = t698;
    *(uint64_t*)0x7fff001feff8 = v19501;

    // 0x1419d427b: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v19630;

    // 0x1419d428a: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fef5f = t699;
    *(uint8_t*)0x7fff001fef5e = t700;
    *(uint8_t*)0x7fff001fef5d = t701;
    *(uint8_t*)0x7fff001fef5c = t702;
    *(uint8_t*)0x7fff001fef5b = t703;
    *(uint8_t*)0x7fff001fef5a = t704;
    *(uint8_t*)0x7fff001fef59 = t705;
    *(uint64_t*)0x7fff001fef58 = v19649;

    // 0x1419d4304: mov qword ptr [r8 + 0x88], rax
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint64_t*)0x7fff001ff050 = v19806;

    // 0x1419d4324: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v19865;

    // 0x1419d4346: mov qword ptr [r8 + 0x100], r14
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint64_t*)0x7fff001ff0c8 = v19914;

    // 0x1419d4354: mov qword ptr [r8 + 0x158], rax
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v19933;

    // 0x1419d4376: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001ff13f = t706;
    *(uint8_t*)0x7fff001ff13e = t707;
    *(uint8_t*)0x7fff001ff13d = t708;
    *(uint8_t*)0x7fff001ff13c = t709;
    *(uint8_t*)0x7fff001ff13b = t710;
    *(uint8_t*)0x7fff001ff13a = t711;
    *(uint8_t*)0x7fff001ff139 = t712;
    *(uint64_t*)0x7fff001ff138 = v19986;

    // 0x1419d43a0: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001ff167 = 0x87;
    *(uint8_t*)0x7fff001ff166 = 0xe5;
    *(uint8_t*)0x7fff001ff165 = 0x37;
    *(uint8_t*)0x7fff001ff164 = 0xeb;
    *(uint8_t*)0x7fff001ff163 = 0x31;
    *(uint8_t*)0x7fff001ff162 = 0xa4;
    *(uint8_t*)0x7fff001ff161 = 0xa2;
    *(uint64_t*)0x7fff001ff160 = v20035;

    // 0x140437f58: call 0x14038d18e
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x1;
    *(uint8_t*)0x7fff001fefc3 = 0x40;
    *(uint8_t*)0x7fff001fefc2 = 0x43;
    *(uint8_t*)0x7fff001fefc1 = 0x7f;
    *(uint64_t*)0x7fff001fefc0 = 0x140437f5d;
```
