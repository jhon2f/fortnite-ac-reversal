# Devirtualized pseudocode — chain bdll_1803d5c6c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d5c6c` |
| seed | `0x1cc888c6230a573` |
| insns_emulated | `4000` |
| expected_insns | `1673` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x181112fc9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3599 |
| raw mem_writes | 2754 |
| stmts after lifting | 6353 |
| constant-only writes before fold | 4161 |
| constant-only writes after fold  | 4161 |
| byte-stores coalesced | 287 |
| stmts killed by DCE | 3300 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffff8000ffe01350
   rdx = 0x0
   r12 = 0xe6
   r13 = 0x316
   rsp = 0x7fff001feb40
   rip = 0x181112fcd
```

## CSE common sub-expressions

```
    t1 = (v4136 ^ v4132)
    t2 = (v4138 * v4132)
    t3 = (v4149 >> 0x3c)
    t4 = (v4158 >> 0x20)
    t5 = (v4160 >> (zext<64>(extract<7:0>(v4151)) & 0x3f))
    t6 = (v4167 ^ v4145)
    t7 = (v4183 ^ v4181)
    t8 = (v4185 * v4181)
    t9 = (v4196 >> 0x3c)
   t10 = (v4205 >> 0x20)
   t11 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t12 = (v4174 * v4132)
   t13 = (v4214 ^ v4192)
   t14 = (v4225 * v4181)
   t15 = (v4221 ^ v4232)
   t16 = (v4245 ^ v4243)
   t17 = (v4258 * v4243)
   t18 = (v4269 >> 0x3c)
   t19 = (v4278 >> 0x20)
   t20 = (v4280 >> (zext<64>(extract<7:0>(v4271)) & 0x3f))
   t21 = (v4294 ^ v4236)
   t22 = (v4287 ^ v4265)
   t23 = (v4303 * v4243)
   t24 = (v4310 ^ v4232)
   t25 = (v4321 ^ v4314)
   t26 = (v4323 | v4296)
   t27 = (v4339 ^ v4337)
   t28 = (v4341 * v4337)
   t29 = (v4352 >> 0x3c)
   t30 = (v4361 >> 0x20)
   t31 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t32 = (v4370 ^ v4348)
   t33 = (v4377 * v4337)
   t34 = (v4384 ^ v4232)
   t35 = (v4397 ^ v4390)
   t36 = (v4399 | v4330)
   t37 = concat(0x0, ((v4418 == 1) ? 0x1 : 0x0))
   t38 = (v4435 & 0xffffffffffffff00)
   t39 = (v4422 | v4437)
   t40 = (v4451 * v4444)
   t41 = (v4453 - v4388)
   t42 = (v4444 - v4388)
   t43 = (v4471 - v4467)
   t44 = (v4765 + v4493)
   t45 = -(v4493)
   t46 = (v5194 & v5192)
   t47 = (0x8c8 + v5190)
   t48 = (v5214 & v5192)
   t49 = (v5223 >> 0x21)
   t50 = zext<?>(v5251)
   t51 = zext<?>(v5254)
   t52 = (v5151 + v5190)
   t53 = (v5216 - v5263)
   t54 = (v5279 + v5271)
   t55 = (v5255 << 0x21)
   t56 = (v5281 + v5302)
   t57 = (v5679 - v5190)
   t58 = (v5713 + v5681)
   t59 = (0x8b0 + v5190)
   t60 = (v5965 & v5967)
   t61 = zext<?>(v5986)
   t62 = (v5987 << 0x21)
   t63 = (v6035 | v5969)
   t64 = (v6270 - v6042)
   t65 = (v5713 - v6481)
   t66 = (v6483 + v6042)
   t67 = (v6491 + v6519)
   t68 = (v6523 - v5961)
   t69 = (v5672 + v6481)
   t70 = (v6539 + v5961)
   t71 = (v8159 + v8151)
   t72 = (0x920 + v8173)
   t73 = (v8175 & v7930)
   t74 = zext<?>(v8194)
   t75 = (v8195 << 0x21)
   t76 = (v8205 | v8177)
   t77 = (v8219 - v8212)
   t78 = (v8151 - v8173)
   t79 = (v8229 + v8212)
   t80 = (v8237 + v8245)
   t81 = (v8142 + v8173)
   t82 = (v8249 - v8169)
   t83 = (v8257 + v8169)
   t84 = -(v9630)
   t85 = (v9620 - v9630)
   t86 = (v10094 - v10062)
   t87 = (v10062 + v10130)
   t88 = -(v10130)
   t89 = (v10369 - v10362)
   t90 = (v10371 - v10431)
   t91 = (v10510 - v10449)
   t92 = (v10439 - v10449)
   t93 = (v10583 - v10449)
   t94 = (v10573 + v10449)
   t95 = (v10749 * v5355)
   t96 = -(v10894)
   t97 = (v10884 - v10894)
   t98 = (v11573 - v11560)
   t99 = (v11605 - v11566)
  t100 = (v11676 + v11607)
  t101 = (v12692 - v12645)
  t102 = (v12708 + v12700)
  t103 = (v11566 + v11560)
  t104 = (v12718 + v12645)
  t105 = (v12726 + v12734)
  t106 = (v12926 - v12917)
  t107 = (v12936 + v12928)
  t108 = (v12955 - v12948)
  t109 = (v12965 + v12957)
  t110 = (v13414 - v13236)
  t111 = (v13430 + v13422)
  t112 = (v13432 + v13460)
  t113 = (v12917 + v11560)
  t114 = (v13472 + v13236)
  t115 = (v13480 + v13490)
  t116 = (v13658 + v13630)
  t117 = (v14752 - v14750)
  t118 = (v14754 + v13750)
  t119 = (v14762 - v14770)
  t120 = (v14772 + v14746)
  t121 = (v14788 + v14750)
  t122 = (v14790 + v14770)
  t123 = (v14798 + v14808)
  t124 = (v14844 - v14835)
  t125 = (v14854 + v14846)
  t126 = (v14842 - v14870)
  t127 = (v14885 + v14877)
  t128 = (v14895 - v14864)
  t129 = (v14911 + v14903)
  t130 = (v14913 + v14921)
  t131 = (v14835 + v14750)
  t132 = (v14933 + v14864)
  t133 = (v14941 + v14949)
  t134 = (v16190 * v16192)
  t135 = (v16192 * v16229)
  t136 = (v16525 + v16231)
  t137 = (v16532 + v16516)
  t138 = (v16668 + v16680)
  t139 = (v16801 - v16696)
  t140 = (v16923 * v12818)
  t141 = (v16934 - v16696)
  t142 = (v16915 - v16696)
  t143 = (v16964 + v16696)
  t144 = (v16972 - v16813)
  t145 = (v16942 - v16813)
  t146 = (v16956 - v16813)
  t147 = (v16980 + v16813)
  t148 = (v16996 - v17020)
  t149 = (v17004 - v17020)
  t150 = (v17012 + v17020)
  t151 = (v17032 - v17048)
  t152 = (v17040 + v17048)
  t153 = (v17112 - v17114)
  t154 = (v17138 - v17128)
  t155 = (v17153 + v17145)
  t156 = zext<?>(v17205)
  t157 = zext<?>(v17208)
  t158 = (v17216 >> 0x1d)
  t159 = concat(0x0, (((~(v17254) & ~(v17258)) == 1) ? 0x1 : 0x0))
  t160 = zext<?>(v17262)
  t161 = zext<?>(v17279)
  t162 = (v17271 << 0x1d)
  t163 = (v17209 | v17287)
  t164 = (v17218 >> 0x3a)
  t165 = concat(0x0, extract<7:0>(v17301))
  t166 = concat(extract<63:8>(v17333), (((~(v17325) & ~(v17329)) == 1) ? 0x1 : 0x0))
  t167 = concat(extract<63:8>(v17263), ((v17344 == 1) ? 0x1 : 0x0))
  t168 = concat(0x0, ((((~(v17254) & ~(v17258)) == 1) ? 0x1 : 0x0) & ((v17344 == 1) ? 0x1 : 0x0)))
  t169 = concat(0x0, (((((~(v17254) & ~(v17258)) == 1) ? 0x1 : 0x0) & ((v17344 == 1) ? 0x1 : 0x0)) | (((~(v17325) & ~(v17329)) == 1) ? 0x1 : 0x0)))
  t170 = concat(0x0, ((((((~(v17254) & ~(v17258)) == 1) ? 0x1 : 0x0) & ((v17344 == 1) ? 0x1 : 0x0)) | (((~(v17325) & ~(v17329)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17301)))
  t171 = (v17294 & v17370)
  t172 = zext<?>(v17380)
  t173 = (v17381 << 0x3a)
  t174 = (v17372 | v17383)
  t175 = (v17444 - v17186)
  t176 = (v17562 - v17186)
  t177 = (v17579 - v17186)
  t178 = (v17186 + v17456)
  t179 = (v17583 - v17456)
  t180 = (v17591 - v17456)
  t181 = (v17599 + v17625)
  t182 = (v17609 + v17625)
  t183 = (v17617 - v17625)
  t184 = -(v17637)
  t185 = (v17629 + v17663)
  t186 = (v17645 - v17663)
  t187 = (v17721 * v17717)
  t188 = (v17104 + v17723)
  t189 = (v17739 + v17699)
  t190 = (v17763 + v17771)
  t191 = (v17822 * v17719)
  t192 = (v17828 + v17785)
  t193 = (v17893 * v17719)
  t194 = (v17739 - v17785)
  t195 = (v17900 - v17785)
  t196 = (v17885 + v17904)
  t197 = (v17949 + v17904)
  t198 = (v17904 + v17869)
  t199 = (v17836 + v17969)
  t200 = (v17928 - v17969)
  t201 = (v17920 - v17969)
  t202 = (v17953 - v17969)
  t203 = (v17973 + v18009)
  t204 = (v17989 - v18009)
  t205 = (v17997 - v18009)
  t206 = (v18013 + v18037)
  t207 = (v18029 - v18037)
  t208 = (v18071 * v18078)
  t209 = (v18088 * v18084)
  t210 = (v18136 * v18078)
  t211 = (v18142 + v17390)
  t212 = (v18078 * v18114)
  t213 = (v18122 + v18172)
  t214 = (v18162 - v18172)
  t215 = (v18219 + v18176)
  t216 = (v18242 * v18086)
  t217 = (v18248 * v18086)
  t218 = (v18317 - v18285)
  t219 = (v18285 + v18327)
  t220 = (v18259 + v18331)
  t221 = (v18267 - v18331)
  t222 = (v18368 - v18285)
  t223 = (v18376 - v18285)
  t224 = (v18384 - v18327)
  t225 = (v18392 - v18327)
  t226 = (v18333 + v18418)
  t227 = (v18341 - v18418)
  t228 = (v18408 - v18418)
  t229 = (v18422 + v18448)
  t230 = (v18438 - v18448)
  t231 = (v19180 + v19220)
  t232 = (v19230 - v19222)
  t233 = (v19240 + v19232)
  t234 = (v19258 ^ v19256)
  t235 = (v19260 * v19256)
  t236 = (v19271 >> 0x3c)
  t237 = (v19280 >> 0x20)
  t238 = (v19282 >> (zext<64>(extract<7:0>(v19273)) & 0x3f))
  t239 = (v19289 ^ v19267)
  t240 = (v19304 * v19256)
  t241 = (v19321 ^ v19317)
  t242 = (v19323 * v19317)
  t243 = (v19334 >> 0x3c)
  t244 = (v19343 >> 0x20)
  t245 = (v19345 >> (zext<64>(extract<7:0>(v19336)) & 0x3f))
  t246 = (v19352 ^ v19330)
  t247 = (v19368 ^ v19366)
  t248 = (v19381 * v19366)
  t249 = (v19392 >> 0x3c)
  t250 = (v19401 >> 0x20)
  t251 = (v19403 >> (zext<64>(extract<7:0>(v19394)) & 0x3f))
  t252 = (v19359 * v19317)
  t253 = (v19410 ^ v19388)
  t254 = (v19421 * v19366)
  t255 = (v19434 ^ v19432)
  t256 = (v19436 * v19432)
  t257 = (v19447 >> 0x3c)
  t258 = (v19456 >> 0x20)
  t259 = (v19458 >> (zext<64>(extract<7:0>(v19449)) & 0x3f))
  t260 = (v19465 ^ v19443)
  t261 = (v19472 * v19432)
  t262 = (v19417 ^ v19315)
  t263 = (v19428 ^ v19315)
  t264 = (v19479 ^ v19315)
  t265 = concat(0x0, ((v19593 == 0) ? 0x1 : 0x0))
  t266 = concat(0x0, ((v19593 == 1) ? 0x1 : 0x0))
  t267 = (v19610 ^ v19557)
  t268 = concat(0x0, ((v19624 == 0) ? 0x1 : 0x0))
  t269 = (v19639 ^ v19550)
  t270 = concat(0x0, ((v19653 == 0) ? 0x1 : 0x0))
  t271 = (v19648 | v19619)
  t272 = concat(0x0, ((v19680 == 1) ? 0x1 : 0x0))
  t273 = zext<?>(v19684)
  t274 = (v19703 * v19685)
  t275 = (v19705 + v2234)
  t276 = (v19897 & v19895)
  t277 = (0x928 + v19220)
  t278 = (v19906 & v19895)
  t279 = (v19915 >> 0x2a)
  t280 = zext<?>(v19954)
  t281 = zext<?>(v19970)
  t282 = (v19971 << 0x2a)
  t283 = (v19979 | v19908)
  t284 = (v20004 - v20006)
  t285 = (0x934 + v19220)
  t286 = (v20042 & v19895)
  t287 = zext<?>(v20059)
  t288 = zext<?>(v20062)
  t289 = (v20063 << 0x2a)
  t290 = (v20071 | v20044)
  t291 = (v20367 - v20078)
  t292 = (v20078 - v20006)
  t293 = concat(extract<63:8>(v20377), 0x1)
  t294 = zext<?>(v20743)
  t295 = concat(extract<63:8>(v20744), 0x1)
  t296 = zext<?>(v20764)
  t297 = concat(extract<63:8>(v20767), (extract<7:0>((0x3 + v20746)) - 0x1))
  t298 = concat(extract<63:8>(v20767), ((extract<7:0>((0x3 + v20746)) - 0x1) + 0x5))
  t299 = zext<?>(v20785)
  t300 = concat(extract<63:8>(v20767), (((extract<7:0>((0x3 + v20746)) - 0x1) + 0x5) << 0x3))
  t301 = concat(extract<63:8>(v20767), ((((extract<7:0>((0x3 + v20746)) - 0x1) + 0x5) << 0x3) | 0x5))
  t302 = concat(extract<63:8>(v20786), (((extract<7:0>((0x3 + v20746)) - 0x1) + 0x5) & 0x7))
  t303 = concat(extract<63:8>(v20377), ((v20827 == 1) ? 0x1 : 0x0))
  t304 = concat(0x0, (((~(v20861) & ~(v20865)) == 1) ? 0x1 : 0x0))
  t305 = concat(extract<63:8>(v20377), (((v20827 == 1) ? 0x1 : 0x0) - (((~(v20861) & ~(v20865)) == 1) ? 0x1 : 0x0)))
  t306 = concat(extract<63:8>(v20377), ((((v20827 == 1) ? 0x1 : 0x0) - (((~(v20861) & ~(v20865)) == 1) ? 0x1 : 0x0)) << 0x6))
  t307 = concat(extract<63:8>(v20767), (((((extract<7:0>((0x3 + v20746)) - 0x1) + 0x5) << 0x3) | 0x5) & 0x3f))
  t308 = concat(extract<63:8>(v20767), ((((((extract<7:0>((0x3 + v20746)) - 0x1) + 0x5) << 0x3) | 0x5) & 0x3f) | ((((v20827 == 1) ? 0x1 : 0x0) - (((~(v20861) & ~(v20865)) == 1) ? 0x1 : 0x0)) << 0x6)))
  t309 = (v23852 * v19843)
  t310 = (v23858 + v23854)
  t311 = (v23881 & v23883)
  t312 = (v23860 + v23892)
  t313 = (v23894 & v23883)
  t314 = (v23909 >> 0x2a)
  t315 = zext<?>(v23918)
  t316 = concat(0x0, (((~(v23936) & ~(v23940)) == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v23952)
  t318 = (v23953 << 0x2a)
  t319 = (v23961 | v23902)
  t320 = (v23977 - v23968)
  t321 = (v23968 - v23987)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2049)
  t351 = extract<55:48>(v2049)
  t352 = extract<47:40>(v2049)
  t353 = extract<39:32>(v2049)
  t354 = extract<31:24>(v2049)
  t355 = extract<23:16>(v2049)
  t356 = extract<15:8>(v2049)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2054)
  t365 = extract<55:48>(v2054)
  t366 = extract<47:40>(v2054)
  t367 = extract<39:32>(v2054)
  t368 = extract<31:24>(v2054)
  t369 = extract<23:16>(v2054)
  t370 = extract<15:8>(v2054)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2247)
  t379 = extract<55:48>(v2247)
  t380 = extract<47:40>(v2247)
  t381 = extract<39:32>(v2247)
  t382 = extract<31:24>(v2247)
  t383 = extract<23:16>(v2247)
  t384 = extract<15:8>(v2247)
  t385 = extract<63:56>(v2058)
  t386 = extract<55:48>(v2058)
  t387 = extract<47:40>(v2058)
  t388 = extract<39:32>(v2058)
  t389 = extract<31:24>(v2058)
  t390 = extract<23:16>(v2058)
  t391 = extract<15:8>(v2058)
  t392 = extract<63:56>(v2053)
  t393 = extract<55:48>(v2053)
  t394 = extract<47:40>(v2053)
  t395 = extract<39:32>(v2053)
  t396 = extract<31:24>(v2053)
  t397 = extract<23:16>(v2053)
  t398 = extract<15:8>(v2053)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v4134)
  t407 = extract<55:48>(v4134)
  t408 = extract<47:40>(v4134)
  t409 = extract<39:32>(v4134)
  t410 = extract<31:24>(v4134)
  t411 = extract<23:16>(v4134)
  t412 = extract<15:8>(v4134)
  t413 = extract<63:56>(v4388)
  t414 = extract<55:48>(v4388)
  t415 = extract<47:40>(v4388)
  t416 = extract<39:32>(v4388)
  t417 = extract<31:24>(v4388)
  t418 = extract<23:16>(v4388)
  t419 = extract<15:8>(v4388)
  t420 = extract<63:56>(v4787)
  t421 = extract<55:48>(v4787)
  t422 = extract<47:40>(v4787)
  t423 = extract<39:32>(v4787)
  t424 = extract<31:24>(v4787)
  t425 = extract<23:16>(v4787)
  t426 = extract<15:8>(v4787)
  t427 = extract<63:56>(v4860)
  t428 = extract<55:48>(v4860)
  t429 = extract<47:40>(v4860)
  t430 = extract<39:32>(v4860)
  t431 = extract<31:24>(v4860)
  t432 = extract<23:16>(v4860)
  t433 = extract<15:8>(v4860)
  t434 = extract<63:56>(v5094)
  t435 = extract<55:48>(v5094)
  t436 = extract<47:40>(v5094)
  t437 = extract<39:32>(v5094)
  t438 = extract<31:24>(v5094)
  t439 = extract<23:16>(v5094)
  t440 = extract<15:8>(v5094)
  t441 = extract<63:56>(v5134)
  t442 = extract<55:48>(v5134)
  t443 = extract<47:40>(v5134)
  t444 = extract<39:32>(v5134)
  t445 = extract<31:24>(v5134)
  t446 = extract<23:16>(v5134)
  t447 = extract<15:8>(v5134)
  t448 = extract<63:56>(v5196)
  t449 = extract<55:48>(v5196)
  t450 = extract<47:40>(v5196)
  t451 = extract<39:32>(v5196)
  t452 = extract<31:24>(v5196)
  t453 = extract<23:16>(v5196)
  t454 = extract<15:8>(v5196)
  t455 = extract<63:56>(v5225)
  t456 = extract<55:48>(v5225)
  t457 = extract<47:40>(v5225)
  t458 = extract<39:32>(v5225)
  t459 = extract<31:24>(v5225)
  t460 = extract<23:16>(v5225)
  t461 = extract<15:8>(v5225)
  t462 = (v5216 - v5196)
  t463 = extract<31:0>(v5225)
  t464 = (v5251 + zext<?>(v5245))
  t465 = extract<63:56>(v5317)
  t466 = extract<55:48>(v5317)
  t467 = extract<47:40>(v5317)
  t468 = extract<39:32>(v5317)
  t469 = extract<31:24>(v5317)
  t470 = extract<23:16>(v5317)
  t471 = extract<15:8>(v5317)
  t472 = extract<63:56>(v5342)
  t473 = extract<55:48>(v5342)
  t474 = extract<47:40>(v5342)
  t475 = extract<39:32>(v5342)
  t476 = extract<31:24>(v5342)
  t477 = extract<23:16>(v5342)
  t478 = extract<15:8>(v5342)
  t479 = extract<63:56>(v5355)
  t480 = extract<55:48>(v5355)
  t481 = extract<47:40>(v5355)
  t482 = extract<39:32>(v5355)
  t483 = extract<31:24>(v5355)
  t484 = extract<23:16>(v5355)
  t485 = extract<15:8>(v5355)
  t486 = extract<63:56>(v5368)
  t487 = extract<55:48>(v5368)
  t488 = extract<47:40>(v5368)
  t489 = extract<39:32>(v5368)
  t490 = extract<31:24>(v5368)
  t491 = extract<23:16>(v5368)
  t492 = extract<15:8>(v5368)
  t493 = extract<63:56>(v5190)
  t494 = extract<55:48>(v5190)
  t495 = extract<47:40>(v5190)
  t496 = extract<39:32>(v5190)
  t497 = extract<31:24>(v5190)
  t498 = extract<23:16>(v5190)
  t499 = extract<15:8>(v5190)
  t500 = extract<63:56>(v5681)
  t501 = extract<55:48>(v5681)
  t502 = extract<47:40>(v5681)
  t503 = extract<39:32>(v5681)
  t504 = extract<31:24>(v5681)
  t505 = extract<23:16>(v5681)
  t506 = extract<15:8>(v5681)
  t507 = (v5969 - v5196)
  t508 = (extract<31:0>(v5984) + zext<?>(v5978))
  t509 = (v8177 - v5196)
  t510 = (extract<31:0>(v8192) + zext<?>(v8186))
  t511 = extract<63:56>(v9875)
  t512 = extract<55:48>(v9875)
  t513 = extract<47:40>(v9875)
  t514 = extract<39:32>(v9875)
  t515 = extract<31:24>(v9875)
  t516 = extract<23:16>(v9875)
  t517 = extract<15:8>(v9875)
  t518 = extract<63:56>(v10287)
  t519 = extract<55:48>(v10287)
  t520 = extract<47:40>(v10287)
  t521 = extract<39:32>(v10287)
  t522 = extract<31:24>(v10287)
  t523 = extract<23:16>(v10287)
  t524 = extract<15:8>(v10287)
  t525 = extract<63:56>(v10658)
  t526 = extract<55:48>(v10658)
  t527 = extract<47:40>(v10658)
  t528 = extract<39:32>(v10658)
  t529 = extract<31:24>(v10658)
  t530 = extract<23:16>(v10658)
  t531 = extract<15:8>(v10658)
  t532 = extract<63:56>(v10757)
  t533 = extract<55:48>(v10757)
  t534 = extract<47:40>(v10757)
  t535 = extract<39:32>(v10757)
  t536 = extract<31:24>(v10757)
  t537 = extract<23:16>(v10757)
  t538 = extract<15:8>(v10757)
  t539 = extract<63:56>(v11059)
  t540 = extract<55:48>(v11059)
  t541 = extract<47:40>(v11059)
  t542 = extract<39:32>(v11059)
  t543 = extract<31:24>(v11059)
  t544 = extract<23:16>(v11059)
  t545 = extract<15:8>(v11059)
  t546 = extract<63:56>(v11520)
  t547 = extract<55:48>(v11520)
  t548 = extract<47:40>(v11520)
  t549 = extract<39:32>(v11520)
  t550 = extract<31:24>(v11520)
  t551 = extract<23:16>(v11520)
  t552 = extract<15:8>(v11520)
  t553 = extract<63:56>(v11575)
  t554 = extract<55:48>(v11575)
  t555 = extract<47:40>(v11575)
  t556 = extract<39:32>(v11575)
  t557 = extract<31:24>(v11575)
  t558 = extract<23:16>(v11575)
  t559 = extract<15:8>(v11575)
  t560 = extract<63:56>(v11560)
  t561 = extract<55:48>(v11560)
  t562 = extract<47:40>(v11560)
  t563 = extract<39:32>(v11560)
  t564 = extract<31:24>(v11560)
  t565 = extract<23:16>(v11560)
  t566 = extract<15:8>(v11560)
  t567 = extract<63:56>(v12818)
  t568 = extract<55:48>(v12818)
  t569 = extract<47:40>(v12818)
  t570 = extract<39:32>(v12818)
  t571 = extract<31:24>(v12818)
  t572 = extract<23:16>(v12818)
  t573 = extract<15:8>(v12818)
  t574 = extract<63:56>(v12831)
  t575 = extract<55:48>(v12831)
  t576 = extract<47:40>(v12831)
  t577 = extract<39:32>(v12831)
  t578 = extract<31:24>(v12831)
  t579 = extract<23:16>(v12831)
  t580 = extract<15:8>(v12831)
  t581 = extract<63:56>(v12844)
  t582 = extract<55:48>(v12844)
  t583 = extract<47:40>(v12844)
  t584 = extract<39:32>(v12844)
  t585 = extract<31:24>(v12844)
  t586 = extract<23:16>(v12844)
  t587 = extract<15:8>(v12844)
  t588 = extract<63:56>(v12857)
  t589 = extract<55:48>(v12857)
  t590 = extract<47:40>(v12857)
  t591 = extract<39:32>(v12857)
  t592 = extract<31:24>(v12857)
  t593 = extract<23:16>(v12857)
  t594 = extract<15:8>(v12857)
  t595 = extract<63:56>(v12883)
  t596 = extract<55:48>(v12883)
  t597 = extract<47:40>(v12883)
  t598 = extract<39:32>(v12883)
  t599 = extract<31:24>(v12883)
  t600 = extract<23:16>(v12883)
  t601 = extract<15:8>(v12883)
  t602 = extract<63:56>(v13668)
  t603 = extract<55:48>(v13668)
  t604 = extract<47:40>(v13668)
  t605 = extract<39:32>(v13668)
  t606 = extract<31:24>(v13668)
  t607 = extract<23:16>(v13668)
  t608 = extract<15:8>(v13668)
  t609 = extract<63:56>(v14812)
  t610 = extract<55:48>(v14812)
  t611 = extract<47:40>(v14812)
  t612 = extract<39:32>(v14812)
  t613 = extract<31:24>(v14812)
  t614 = extract<23:16>(v14812)
  t615 = extract<15:8>(v14812)
  t616 = extract<63:56>(v14953)
  t617 = extract<55:48>(v14953)
  t618 = extract<47:40>(v14953)
  t619 = extract<39:32>(v14953)
  t620 = extract<31:24>(v14953)
  t621 = extract<23:16>(v14953)
  t622 = extract<15:8>(v14953)
  t623 = extract<63:56>(v16194)
  t624 = extract<55:48>(v16194)
  t625 = extract<47:40>(v16194)
  t626 = extract<39:32>(v16194)
  t627 = extract<31:24>(v16194)
  t628 = extract<23:16>(v16194)
  t629 = extract<15:8>(v16194)
  t630 = extract<63:56>(v17072)
  t631 = extract<55:48>(v17072)
  t632 = extract<47:40>(v17072)
  t633 = extract<39:32>(v17072)
  t634 = extract<31:24>(v17072)
  t635 = extract<23:16>(v17072)
  t636 = extract<15:8>(v17072)
  t637 = extract<31:0>((v17203 + v17174))
  t638 = (v17205 & 0x1fffffff)
  t639 = (0x350 - v17208)
  t640 = (extract<31:0>(v17220) + extract<31:0>(v17260))
  t641 = (0x1fffffff & v17262)
  t642 = -(v17279)
  t643 = (v17262 & 0x1fffffff)
  t644 = ((((((~(v17254) & ~(v17258)) == 1) ? 0x1 : 0x0) & ((v17344 == 1) ? 0x1 : 0x0)) | (((~(v17325) & ~(v17329)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17301))
  t645 = zext<?>(v17379)
  t646 = extract<63:56>(v18223)
  t647 = extract<55:48>(v18223)
  t648 = extract<47:40>(v18223)
  t649 = extract<39:32>(v18223)
  t650 = extract<31:24>(v18223)
  t651 = extract<23:16>(v18223)
  t652 = extract<15:8>(v18223)
  t653 = extract<63:56>(v18551)
  t654 = extract<55:48>(v18551)
  t655 = extract<47:40>(v18551)
  t656 = extract<39:32>(v18551)
  t657 = extract<31:24>(v18551)
  t658 = extract<23:16>(v18551)
  t659 = extract<15:8>(v18551)
  t660 = extract<63:56>(v17689)
  t661 = extract<55:48>(v17689)
  t662 = extract<47:40>(v17689)
  t663 = extract<39:32>(v17689)
  t664 = extract<31:24>(v17689)
  t665 = extract<23:16>(v17689)
  t666 = extract<15:8>(v17689)
  t667 = extract<63:56>(v18061)
  t668 = extract<55:48>(v18061)
  t669 = extract<47:40>(v18061)
  t670 = extract<39:32>(v18061)
  t671 = extract<31:24>(v18061)
  t672 = extract<23:16>(v18061)
  t673 = extract<15:8>(v18061)
  t674 = extract<63:56>(v18586)
  t675 = extract<55:48>(v18586)
  t676 = extract<47:40>(v18586)
  t677 = extract<39:32>(v18586)
  t678 = extract<31:24>(v18586)
  t679 = extract<23:16>(v18586)
  t680 = extract<15:8>(v18586)
  t681 = extract<63:56>(v18472)
  t682 = extract<55:48>(v18472)
  t683 = extract<47:40>(v18472)
  t684 = extract<39:32>(v18472)
  t685 = extract<31:24>(v18472)
  t686 = extract<23:16>(v18472)
  t687 = extract<15:8>(v18472)
  t688 = extract<63:56>(v19147)
  t689 = extract<55:48>(v19147)
  t690 = extract<47:40>(v19147)
  t691 = extract<39:32>(v19147)
  t692 = extract<31:24>(v19147)
  t693 = extract<23:16>(v19147)
  t694 = extract<15:8>(v19147)
  t695 = extract<63:56>(v19319)
  t696 = extract<55:48>(v19319)
  t697 = extract<47:40>(v19319)
  t698 = extract<39:32>(v19319)
  t699 = extract<31:24>(v19319)
  t700 = extract<23:16>(v19319)
  t701 = extract<15:8>(v19319)
  t702 = extract<63:56>(v19315)
  t703 = extract<55:48>(v19315)
  t704 = extract<47:40>(v19315)
  t705 = extract<39:32>(v19315)
  t706 = extract<31:24>(v19315)
  t707 = extract<23:16>(v19315)
  t708 = extract<15:8>(v19315)
  t709 = (v19564 - v19571)
  t710 = (extract<31:0>(v19608) & extract<31:0>(v19682))
  t711 = extract<63:56>(v19685)
  t712 = extract<55:48>(v19685)
  t713 = extract<47:40>(v19685)
  t714 = extract<39:32>(v19685)
  t715 = extract<31:24>(v19684)
  t716 = extract<23:16>(v19684)
  t717 = extract<15:8>(v19684)
  t718 = extract<63:56>(v19720)
  t719 = extract<55:48>(v19720)
  t720 = extract<47:40>(v19720)
  t721 = extract<39:32>(v19720)
  t722 = extract<31:24>(v19720)
  t723 = extract<23:16>(v19720)
  t724 = extract<15:8>(v19720)
  t725 = extract<63:56>(v19752)
  t726 = extract<55:48>(v19752)
  t727 = extract<47:40>(v19752)
  t728 = extract<39:32>(v19752)
  t729 = extract<31:24>(v19752)
  t730 = extract<23:16>(v19752)
  t731 = extract<15:8>(v19752)
  t732 = extract<63:56>(v19765)
  t733 = extract<55:48>(v19765)
  t734 = extract<47:40>(v19765)
  t735 = extract<39:32>(v19765)
  t736 = extract<31:24>(v19765)
  t737 = extract<23:16>(v19765)
  t738 = extract<15:8>(v19765)
  t739 = extract<63:56>(v19791)
  t740 = extract<55:48>(v19791)
  t741 = extract<47:40>(v19791)
  t742 = extract<39:32>(v19791)
  t743 = extract<31:24>(v19791)
  t744 = extract<23:16>(v19791)
  t745 = extract<15:8>(v19791)
  t746 = extract<63:56>(v19804)
  t747 = extract<55:48>(v19804)
  t748 = extract<47:40>(v19804)
  t749 = extract<39:32>(v19804)
  t750 = extract<31:24>(v19804)
  t751 = extract<23:16>(v19804)
  t752 = extract<15:8>(v19804)
  t753 = extract<63:56>(v19817)
  t754 = extract<55:48>(v19817)
  t755 = extract<47:40>(v19817)
  t756 = extract<39:32>(v19817)
  t757 = extract<31:24>(v19817)
  t758 = extract<23:16>(v19817)
  t759 = extract<15:8>(v19817)
  t760 = extract<63:56>(v19843)
  t761 = extract<55:48>(v19843)
  t762 = extract<47:40>(v19843)
  t763 = extract<39:32>(v19843)
  t764 = extract<31:24>(v19843)
  t765 = extract<23:16>(v19843)
  t766 = extract<15:8>(v19843)
  t767 = extract<63:56>(v19220)
  t768 = extract<55:48>(v19220)
  t769 = extract<47:40>(v19220)
  t770 = extract<39:32>(v19220)
  t771 = extract<31:24>(v19220)
  t772 = extract<23:16>(v19220)
  t773 = extract<15:8>(v19220)
  t774 = (v19908 - v19899)
  t775 = extract<63:56>(v19899)
  t776 = extract<55:48>(v19899)
  t777 = extract<47:40>(v19899)
  t778 = extract<39:32>(v19899)
  t779 = extract<31:24>(v19899)
  t780 = extract<23:16>(v19899)
  t781 = extract<15:8>(v19899)
  t782 = extract<31:0>(v19928)
  t783 = extract<63:56>(v19928)
  t784 = extract<55:48>(v19928)
  t785 = extract<47:40>(v19928)
  t786 = extract<39:32>(v19928)
  t787 = extract<31:24>(v19928)
  t788 = extract<23:16>(v19928)
  t789 = extract<15:8>(v19928)
  t790 = (v19954 + zext<?>(v19937))
  t791 = extract<63:56>(v19986)
  t792 = extract<55:48>(v19986)
  t793 = extract<47:40>(v19986)
  t794 = extract<39:32>(v19986)
  t795 = extract<31:24>(v19986)
  t796 = extract<23:16>(v19986)
  t797 = extract<15:8>(v19986)
  t798 = extract<63:56>(v20008)
  t799 = extract<55:48>(v20008)
  t800 = extract<47:40>(v20008)
  t801 = extract<39:32>(v20008)
  t802 = extract<31:24>(v20008)
  t803 = extract<23:16>(v20008)
  t804 = extract<15:8>(v20008)
  t805 = (v20044 - v19899)
  t806 = extract<31:0>(v19957)
  t807 = (v20059 + zext<?>(v20053))
  t808 = extract<31:0>(v20733)
  t809 = extract<31:0>((0x3 + v20746))
  t810 = extract<31:0>(v20777)
  t811 = (extract<7:0>((0x3 + v20746)) - 0x3)
  t812 = ((((extract<7:0>((0x3 + v20746)) - 0x1) + 0x5) & 0x7) - extract<7:0>((0x3 + v20746)))
  t813 = extract<63:56>(v23854)
  t814 = extract<55:48>(v23854)
  t815 = extract<47:40>(v23854)
  t816 = extract<39:32>(v23854)
  t817 = extract<31:24>(v23854)
  t818 = extract<23:16>(v23854)
  t819 = extract<15:8>(v23854)
  t820 = (extract<31:0>(v23911) + extract<31:0>(v19928))
  t821 = (v19899 - v23885)
  t822 = (v23902 - v23885)
  t823 = ((extract<31:0>(v23942) + v23918) + zext<?>(v23946))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ef44b4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d7d320: mov rax, r12
    rax = v2673;

    // 0x180d7d323: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x180d7d32b: mov r8, qword ptr [rax + 0x1a8]
    r8 = v2757;

    // 0x180d7d332: mov r13, rax
    r13 = v2816;

    // 0x180d7d344: mov rdi, r12
    rdi = v2818;

    // 0x180d7d347: xor rdi, rsi
    rdi = v2835;

    // 0x180d7d34e: mov rcx, rdi
    rcx = v2846;

    // 0x180d7d355: mov rdx, rdi
    rdx = v2846;

    // 0x180d7d369: mov r10, r12
    r10 = v2818;

    // 0x180d7d36c: xor r10, r9
    r10 = v2875;

    // 0x180d7d373: mov rcx, r10
    rcx = v2886;

    // 0x180d7d37a: mov rax, r10
    rax = v2886;

    // 0x180d7d3ac: mov rsi, r12
    rsi = v2818;

    // 0x180d7d3af: xor rsi, rdx
    rsi = v2954;

    // 0x180d7d3b6: mov rcx, rsi
    rcx = v2965;

    // 0x180d7d3bd: mov rdi, rsi
    rdi = v2965;

    // 0x180d7d3c4: shr rdi, cl
    rdi = v2980;

    // 0x180d7d3e8: mov rdi, r12
    rdi = v2818;

    // 0x180d7d3eb: xor rdi, rdx
    rdi = v3021;

    // 0x180d7d3f2: mov rcx, rdi
    rcx = v3032;

    // 0x180d7d3f9: mov r10, rdi
    r10 = v3032;

    // 0x180d7d42c: mov rdi, r12
    rdi = v2818;

    // 0x180d7d42f: xor rdi, rsi
    rdi = v3104;

    // 0x180d7d436: mov rcx, rdi
    rcx = v3115;

    // 0x180d7d43d: mov r10, rdi
    r10 = v3115;

    // 0x180d7d497: sub r14, r9
    r14 = v3237;

    // 0x180d7d49a: imul r14, rax
    r14 = v3239;

    // 0x180d7d4a8: mov rsi, r12
    rsi = v2818;

    // 0x180d7d4ab: xor rsi, rdx
    rsi = v3251;

    // 0x180d7d4b2: mov rcx, rsi
    rcx = v3262;

    // 0x180d7d4b9: mov rax, rsi
    rax = v3262;

    // 0x180d7d4cd: mov r11, r12
    r11 = v2818;

    // 0x180d7d4d0: xor r11, rdi
    r11 = v3291;

    // 0x180d7d4d7: mov rcx, r11
    rcx = v3302;

    // 0x180d7d4de: mov r15, r11
    r15 = v3302;

    // 0x180d7d4e5: mov r10, qword ptr [r13 + 0x1a0]
    r10 = v2742;

    // 0x180d7d4ec: shr r15, cl
    r15 = v3317;

    // 0x180d7d517: mov rdi, r12
    rdi = v2818;

    // 0x180d7d51a: xor rdi, rsi
    rdi = v3371;

    // 0x180d7d521: mov rcx, rdi
    rcx = v3382;

    // 0x180d7d528: mov r11, rdi
    r11 = v3382;

    // 0x180d7d55b: mov rsi, r12
    rsi = v2818;

    // 0x180d7d55e: xor rsi, rdx
    rsi = v3454;

    // 0x180d7d565: mov rcx, rsi
    rcx = v3465;

    // 0x180d7d56c: mov rdi, rsi
    rdi = v3465;

    // 0x180d7d59a: mov r11, rdx
    r11 = v3528;

    // 0x180d7d5ac: mov rsi, r12
    rsi = v2818;

    // 0x180d7d5af: xor rsi, rdx
    rsi = v3548;

    // 0x180d7d5b6: mov rcx, rsi
    rcx = v3559;

    // 0x180d7d5bd: mov rdi, rsi
    rdi = v3559;

    // 0x180d7d5d1: add r14, r9
    r14 = v3247;

    // 0x180d7d605: sub rbp, r13
    rbp = v3650;

    // 0x180d7d612: mov rax, r10
    rax = v3324;

    // 0x180d7d61c: mov rcx, rax
    rcx = v3677;

    // 0x180d7d623: mov rdx, rax
    rdx = v3677;

    // 0x180d7d63a: mov r9, r10
    r9 = v3324;

    // 0x180d7d644: mov rcx, r9
    rcx = v3724;

    // 0x180d7d64b: mov rax, r9
    rax = v3724;

    // 0x180d7d66d: mov rdi, r10
    rdi = v3324;

    // 0x180d7d677: mov rcx, rdi
    rcx = v3786;

    // 0x180d7d67e: mov r9, rdi
    r9 = v3786;

    // 0x180d7d6c7: mov rdi, r10
    rdi = v3324;

    // 0x180d7d6d1: mov rcx, rdi
    rcx = v3884;

    // 0x180d7d6d8: mov r8, rdi
    r8 = v3884;

    // 0x180d7d711: mov rcx, r10
    rcx = v3966;

    // 0x180d7d718: mov r15, r10
    r15 = v3966;

    // 0x180d7d727: mov r9, qword ptr [rsp + 8]
    r9 = v2816;

    // 0x180d7d72c: mov rdx, qword ptr [r9]
    rdx = v2710;

    // 0x180d7d736: mov rdi, qword ptr [r9 + 0x120]
    rdi = v2058;

    // 0x180d7d744: mov rax, r15
    rax = v4032;

    // 0x180d7d74a: sub rax, r13
    rax = v4041;

    // 0x180d7d74d: sub rax, rbp
    rax = v4049;

    // 0x180d7d764: add r14, r13
    r14 = v4079;

    // 0x180d7d767: add r14, rbp
    r14 = v4087;

    // 0x180d7d777: add rax, rcx
    rax = v4105;

    // 0x180d7d789: mov r14, rdi
    r14 = v4026;

    // 0x180d7d78c: mov rax, rdi
    rax = v4026;

    // 0x180d7d78f: xor rax, rsi
    rax = t1;

    // 0x180d7d792: imul rax, rsi
    rax = t2;

    // 0x180d7d796: mov rcx, rax
    rcx = v4145;

    // 0x180d7d799: shr rcx, 0x3c
    rcx = t3;

    // 0x180d7d79d: mov rdx, rax
    rdx = v4145;

    // 0x180d7d7a0: shr rdx, 0x20
    rdx = t4;

    // 0x180d7d7a4: shr rdx, cl
    rdx = t5;

    // 0x180d7d7a7: xor rdx, rax
    rdx = t6;

    // 0x180d7d7b4: mov r8, r14
    r8 = v4134;

    // 0x180d7d7b7: xor r8, rdi
    r8 = t7;

    // 0x180d7d7ba: imul r8, rdi
    r8 = t8;

    // 0x180d7d7be: mov rcx, r8
    rcx = v4192;

    // 0x180d7d7c1: shr rcx, 0x3c
    rcx = t9;

    // 0x180d7d7c5: mov rax, r8
    rax = v4192;

    // 0x180d7d7c8: shr rax, 0x20
    rax = t10;

    // 0x180d7d7cc: shr rax, cl
    rax = t11;

    // 0x180d7d7cf: imul rdx, rsi
    rdx = t12;

    // 0x180d7d7d3: xor rax, r8
    rax = t13;

    // 0x180d7d7d6: imul rax, rdi
    rax = t14;

    // 0x180d7d7da: xor rdx, rax
    rdx = t15;

    // 0x180d7d7e7: mov rdi, r14
    rdi = v4134;

    // 0x180d7d7ef: xor rdi, rsi
    rdi = t16;

    // 0x180d7d7f2: imul rdi, rsi
    rdi = t17;

    // 0x180d7d7f6: mov rcx, rdi
    rcx = v4265;

    // 0x180d7d7f9: shr rcx, 0x3c
    rcx = t18;

    // 0x180d7d7fd: mov r8, rdi
    r8 = v4265;

    // 0x180d7d800: shr r8, 0x20
    r8 = t19;

    // 0x180d7d804: shr r8, cl
    r8 = t20;

    // 0x180d7d811: xor rcx, rdx
    rcx = t21;

    // 0x180d7d814: xor r8, rdi
    r8 = t22;

    // 0x180d7d817: imul r8, rsi
    r8 = t23;

    // 0x180d7d81b: xor r8, rax
    r8 = t24;

    // 0x180d7d828: xor rdx, r8
    rdx = t25;

    // 0x180d7d82b: or rdx, rcx
    rdx = t26;

    // 0x180d7d838: mov rdi, r14
    rdi = v4134;

    // 0x180d7d83b: xor rdi, rsi
    rdi = t27;

    // 0x180d7d83e: imul rdi, rsi
    rdi = t28;

    // 0x180d7d842: mov rcx, rdi
    rcx = v4348;

    // 0x180d7d845: shr rcx, 0x3c
    rcx = t29;

    // 0x180d7d849: mov r8, rdi
    r8 = v4348;

    // 0x180d7d84c: shr r8, 0x20
    r8 = t30;

    // 0x180d7d850: shr r8, cl
    r8 = t31;

    // 0x180d7d853: xor r8, rdi
    r8 = t32;

    // 0x180d7d856: imul r8, rsi
    r8 = t33;

    // 0x180d7d85a: mov rsi, qword ptr [r9 + 0xa0]
    rsi = v2055;

    // 0x180d7d861: xor r8, rax
    r8 = t34;

    // 0x180d7d86e: xor rax, r8
    rax = t35;

    // 0x180d7d874: or rax, rdx
    rax = t36;

    // 0x180d7d877: mov rax, qword ptr [r9 + 0x198]
    rax = v2729;

    // 0x180d7d87e: sete r14b
    r14 = t37;

    // 0x180d7d887: mov rcx, rsi
    rcx = v4388;

    // 0x180d7d88a: and rcx, 0xffffffffffffff00
    rcx = t38;

    // 0x180d7d891: or r14, rcx
    r14 = t39;

    // 0x180d7d89e: imul rcx, r14
    rcx = t40;

    // 0x180d7d8a2: sub rcx, rsi
    rcx = t41;

    // 0x180d7d8a5: mov rdx, qword ptr [rsp + 0x20]
    rdx = v3219;

    // 0x180d7d8aa: imul rcx, rdx
    rcx = v4457;

    // 0x180d7d8ae: sub r14, rsi
    r14 = t42;

    // 0x180d7d8b1: sub r14, rcx
    r14 = t43;

    // 0x180d7d8b4: mov r10, qword ptr [rsp + 0x10]
    r10 = v3528;

    // 0x180d7d8bd: add r14, rcx
    r14 = v4467;

    // 0x180d7d8c0: mov rsi, r11
    rsi = v3838;

    // 0x180d7d8c3: mov rdi, r11
    rdi = v3838;

    // 0x180d7d8d4: sub rax, r12
    rax = v4420;

    // 0x180d7d8e5: add rbp, rax
    rbp = v4531;

    // 0x180d7d8f2: mov r9, qword ptr [rsp]
    r9 = v4006;

    // 0x180d7d8f9: imul rax, rdx
    rax = v4557;

    // 0x180d7d90e: add r12, rax
    r12 = v4565;

    // 0x180d7d928: mov r11, qword ptr [rsp + 0x50]
    r11 = v3176;

    // 0x180d7d93b: add r15, rax
    r15 = v4609;

    // 0x180d7d93e: imul r15, rdx
    r15 = v4611;

    // 0x180d7d956: sub rax, r8
    rax = v4623;

    // 0x180d7d96a: sub rax, rdi
    rax = v4645;

    // 0x180d7d99c: mov rax, rsi
    rax = v4501;

    // 0x180d7d9ad: sub rsi, rcx
    rsi = v4719;

    // 0x180d7d9cf: or rbx, rax
    rbx = v4713;

    // 0x180d7d9d2: mov rax, qword ptr [rsp + 0x30]
    rax = v4388;

    // 0x180d7d9d7: add rax, r14
    rax = t44;

    // 0x180d7d9da: neg r14
    r14 = t45;

    // 0x180d7d9e1: add r14, rax
    r14 = v4767;

    // 0x180d7d9e4: mov r13, qword ptr [rsp + 0x18]
    r13 = v4113;

    // 0x180d7d9e9: mov rax, qword ptr [rsp + 8]
    rax = v2816;

    // 0x180d7d9f8: mov r14, qword ptr [rsp + 0x20]
    r14 = v3219;

    // 0x180d7d9fd: or r14, r11
    r14 = v4821;

    // 0x180d7da00: or r14, qword ptr [rsp + 0x10]
    r14 = v4823;

    // 0x180d7da05: or r14, rbx
    r14 = v4830;

    // 0x180d7da12: imul rbx, r14
    rbx = v4844;

    // 0x180d7da23: imul r14, qword ptr [rsp + 0x48]
    r14 = v4134;

    // 0x180d7da40: add rbx, qword ptr [rsp + 0x40]
    rbx = v2818;

    // 0x180d7da45: add rbp, rbx
    rbp = v4881;

    // 0x180d7da48: mov r14, rax
    r14 = v4797;

    // 0x180d7da5f: add rbx, rdx
    rbx = v4912;

    // 0x180d7da73: add rdx, rcx
    rdx = v4939;

    // 0x180d7da76: add rdx, rsi
    rdx = v4941;

    // 0x180d7da8a: add rax, r9
    rax = v4968;

    // 0x180d7daa2: add rax, qword ptr [rsp + 0x28]
    rax = v4991;

    // 0x180d7daae: mov r12, r14
    r12 = v4897;

    // 0x180d7dabf: add r15, rax
    r15 = v4619;

    // 0x180d7dac2: add r15, r8
    r15 = v5026;

    // 0x180d7dac5: add r15, rdi
    r15 = v5034;

    // 0x180d7dac8: add r15, r10
    r15 = v5042;

    // 0x180d7dad8: mov rcx, qword ptr [rsp + 0x18]
    rcx = v4113;

    // 0x180d7dae8: pop rbp
    rbp = v2057;

    // 0x18145d9e4: mov rbp, rsp
    rbp = v5099;

    // 0x18145d9ee: mov rax, qword ptr [r12]
    rax = v4795;

    // 0x18145d9f9: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18145da02: mov r10, qword ptr [r12 + 0x198]
    r10 = v4920;

    // 0x18145da2a: mov r8, rsi
    r8 = v5175;

    // 0x18145da31: mov rbx, qword ptr [r12 + 0x178]
    rbx = v2057;

    // 0x18145da43: mov rsi, rbx
    rsi = v5190;

    // 0x18145da46: and rsi, rdi
    rsi = t46;

    // 0x18145da4d: lea rcx, [rbx + 0x8c8]
    rcx = t47;

    // 0x18145da54: and rcx, rdi
    rcx = t48;

    // 0x18145da57: mov rdi, rbx
    rdi = v5190;

    // 0x18145da5a: shr rdi, 0x21
    rdi = t49;

    // 0x18145da65: mov edx, edi
    rdx = t50;

    // 0x18145da67: adc edx, 0
    rdx = t51;

    // 0x18145da6a: add rax, rbx
    rax = t52;

    // 0x18145da6d: sub rcx, rax
    rcx = t53;

    // 0x18145da7a: add rsi, rcx
    rsi = t54;

    // 0x18145da7d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18145da89: shl rdx, 0x21
    rdx = t55;

    // 0x18145da8d: add rsi, rdx
    rsi = t56;

    // 0x18145da90: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18145daa0: add rsi, rax
    rsi = v5263;

    // 0x18145daa3: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x18145dab2: mov rax, qword ptr [r12 + 0xa0]
    rax = v4787;

    // 0x18145dac1: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x18145dad0: mov rax, qword ptr [r12 + 0x170]
    rax = v4889;

    // 0x18145daf4: mov rdx, r11
    rdx = v5396;

    // 0x18145daf7: xor rdx, rax
    rdx = v5398;

    // 0x18145dafe: mov rcx, rdx
    rcx = v5409;

    // 0x18145db05: mov rsi, rdx
    rsi = v5409;

    // 0x18145db20: mov rdi, r11
    rdi = v5396;

    // 0x18145db23: xor rdi, rdx
    rdi = v5449;

    // 0x18145db2a: mov rcx, rdi
    rcx = v5460;

    // 0x18145db31: mov rax, rdi
    rax = v5460;

    // 0x18145db5c: mov r8, r11
    r8 = v5396;

    // 0x18145db5f: xor r8, rdi
    r8 = v5516;

    // 0x18145db66: mov rcx, r8
    rcx = v5527;

    // 0x18145db6d: mov rsi, r8
    rsi = v5527;

    // 0x18145db8b: mov r8, r11
    r8 = v5396;

    // 0x18145db8e: xor r8, rdi
    r8 = v5574;

    // 0x18145db95: mov rcx, r8
    rcx = v5585;

    // 0x18145db9c: mov r9, r8
    r9 = v5585;

    // 0x18145dbd7: mov rdi, r10
    rdi = v5147;

    // 0x18145dbeb: sub r8, rbx
    r8 = t57;

    // 0x18145dc0a: mov rax, r11
    rax = v5396;

    // 0x18145dc1f: mov rcx, r11
    rcx = v5396;

    // 0x18145dc29: mov rcx, r11
    rcx = v5396;

    // 0x18145dc3b: sub rdx, r11
    rdx = v5800;

    // 0x18145dc3e: mov r15, r11
    r15 = v5396;

    // 0x18145dc83: lea r13, [r10 + r8]
    r13 = t58;

    // 0x18145dc87: imul r13, rax
    r13 = v5959;

    // 0x18145dc8b: lea rax, [rbx + 0x8b0]
    rax = t59;

    // 0x18145dc9c: and rax, r8
    rax = t60;

    // 0x18145dca3: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5225;

    // 0x18145dca7: adc ebx, 0
    rbx = t61;

    // 0x18145dcb4: mov rdi, r15
    rdi = v5810;

    // 0x18145dcb7: xor rdi, rsi
    rdi = v5995;

    // 0x18145dcbe: mov rcx, rdi
    rcx = v6006;

    // 0x18145dcc5: mov rdx, rdi
    rdx = v6006;

    // 0x18145dccf: shl rbx, 0x21
    rbx = t62;

    // 0x18145dcd3: or rbx, rax
    rbx = t63;

    // 0x18145dce7: mov rdi, r15
    rdi = v5810;

    // 0x18145dcea: xor rdi, rsi
    rdi = v6060;

    // 0x18145dcf1: mov rcx, rdi
    rcx = v6071;

    // 0x18145dcf8: mov rax, rdi
    rax = v6071;

    // 0x18145dd16: mov rdi, r15
    rdi = v5810;

    // 0x18145dd19: xor rdi, rsi
    rdi = v6118;

    // 0x18145dd20: mov rcx, rdi
    rcx = v6129;

    // 0x18145dd27: mov r14, rdi
    r14 = v6129;

    // 0x18145dd62: mov rdi, r15
    rdi = v5810;

    // 0x18145dd65: xor rdi, rsi
    rdi = v6201;

    // 0x18145dd6c: mov rcx, rdi
    rcx = v6212;

    // 0x18145dd73: mov r14, rdi
    r14 = v6212;

    // 0x18145dd9b: mov rcx, r14
    rcx = v6268;

    // 0x18145dd9e: sub rcx, rbx
    rcx = t64;

    // 0x18145dda7: mov rdx, r15
    rdx = v5810;

    // 0x18145ddae: mov rdi, rdx
    rdi = v6291;

    // 0x18145ddb5: mov rdx, r15
    rdx = v5810;

    // 0x18145ddb8: mov rsi, r8
    rsi = v5967;

    // 0x18145ddc2: mov r8, qword ptr [rbp - 8]
    r8 = v5774;

    // 0x18145ddd2: sub rdx, r15
    rdx = v6353;

    // 0x18145de10: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5190;

    // 0x18145de14: sub r10, rdx
    r10 = t65;

    // 0x18145de17: add r10, rbx
    r10 = t66;

    // 0x18145de24: imul rcx, rax
    rcx = v6272;

    // 0x18145de28: add r10, rcx
    r10 = t67;

    // 0x18145de2b: sub r10, r13
    r10 = t68;

    // 0x18145de2e: add r9, rdx
    r9 = t69;

    // 0x18145de31: add r9, r13
    r9 = t70;

    // 0x18145de39: add r9, r10
    r9 = v6547;

    // 0x18145de58: mov rsi, rcx
    rsi = v6569;

    // 0x18145de69: add rcx, rax
    rcx = v6602;

    // 0x18145de86: mov rdx, rsi
    rdx = v6644;

    // 0x18145de8d: mov r12, r15
    r12 = v5810;

    // 0x18145de9a: mov r10, r13
    r10 = v6668;

    // 0x18145dea1: mov r9, r10
    r9 = v6677;

    // 0x18145dea4: sub r9, r13
    r9 = v6684;

    // 0x18145dea7: sub r9, r13
    r9 = v6686;

    // 0x18145deaa: mov r11, qword ptr [rbp - 0x10]
    r11 = v5754;

    // 0x18145debf: mov rsi, r8
    rsi = v6713;

    // 0x18145dec2: sub rsi, r11
    rsi = v6720;

    // 0x18145dec5: sub rsi, r11
    rsi = v6722;

    // 0x18145ded2: sub r10, r13
    r10 = v6677;

    // 0x18145ded5: mov rdi, r10
    rdi = v6757;

    // 0x18145dedc: add rdi, r9
    rdi = v6694;

    // 0x18145dedf: mov rcx, rsi
    rcx = v6730;

    // 0x18145df08: sub r8, r11
    r8 = v6713;

    // 0x18145df0b: mov rcx, r10
    rcx = v6757;

    // 0x18145df16: add r10, r8
    r10 = v6826;

    // 0x18145df1d: mov r15, qword ptr [rbp - 0x48]
    r15 = v5732;

    // 0x18145df37: add rax, r10
    rax = v6850;

    // 0x18145df3a: add rax, rcx
    rax = v6836;

    // 0x18145df3d: add r8, rsi
    r8 = v6843;

    // 0x18145df40: add r8, rax
    r8 = v6903;

    // 0x18145df43: mov rax, r12
    rax = v6664;

    // 0x18145df4f: sub r8, rax
    r8 = v6919;

    // 0x18145df52: mov rcx, rax
    rcx = v6936;

    // 0x18145df59: sub r8, rax
    r8 = v6943;

    // 0x18145df9d: mov rdx, rax
    rdx = v7055;

    // 0x18145dfa7: mov rax, qword ptr [rbp - 0x10]
    rax = v5754;

    // 0x18145dfe9: or r8, r14
    r8 = v6812;

    // 0x18145e001: mov rdi, r8
    rdi = v7189;

    // 0x18145e004: xor rdi, rdx
    rdi = v7219;

    // 0x18145e00b: mov rcx, rdi
    rcx = v7230;

    // 0x18145e012: mov rsi, rdi
    rsi = v7230;

    // 0x18145e030: mov r9, r8
    r9 = v7189;

    // 0x18145e033: xor r9, rdx
    r9 = v7277;

    // 0x18145e03a: mov rcx, r9
    rcx = v7288;

    // 0x18145e041: mov rdi, r9
    rdi = v7288;

    // 0x18145e06c: mov r9, r8
    r9 = v7189;

    // 0x18145e06f: xor r9, rsi
    r9 = v7344;

    // 0x18145e076: mov rcx, r9
    rcx = v7355;

    // 0x18145e07d: mov r10, r9
    r10 = v7355;

    // 0x18145e0a8: xor r8, r9
    r8 = v7411;

    // 0x18145e0af: mov rcx, r8
    rcx = v7420;

    // 0x18145e0b6: mov r10, r8
    r10 = v7420;

    // 0x18145e0bd: shr r10, cl
    r10 = v7435;

    // 0x18145e0f7: mov r11, qword ptr [rbp - 0x50]
    r11 = v5946;

    // 0x18145e0fe: imul r8, qword ptr [rbp - 0x88]
    r8 = v6738;

    // 0x18145e110: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6569;

    // 0x18145e117: add rdx, rdi
    rdx = v7552;

    // 0x18145e12b: mov rax, rdx
    rax = v7573;

    // 0x18145e144: mov r9, r12
    r9 = v6664;

    // 0x18145e147: xor r9, rsi
    r9 = v7605;

    // 0x18145e14e: mov rcx, r9
    rcx = v7616;

    // 0x18145e155: mov rax, r9
    rax = v7616;

    // 0x18145e177: mov r9, r12
    r9 = v6664;

    // 0x18145e17a: mov r14, r12
    r14 = v6664;

    // 0x18145e17d: xor r9, rsi
    r9 = v7670;

    // 0x18145e184: mov rcx, r9
    rcx = v7683;

    // 0x18145e18b: mov rdx, r9
    rdx = v7683;

    // 0x18145e1a9: mov r9, r12
    r9 = v6664;

    // 0x18145e1ac: xor r9, rsi
    r9 = v7730;

    // 0x18145e1b3: mov rcx, r9
    rcx = v7741;

    // 0x18145e1ba: mov r10, r9
    r10 = v7741;

    // 0x18145e1f5: mov r9, r12
    r9 = v6664;

    // 0x18145e1f8: xor r9, rsi
    r9 = v7813;

    // 0x18145e1ff: mov rcx, r9
    rcx = v7824;

    // 0x18145e206: mov r10, r9
    r10 = v7824;

    // 0x18145e231: mov r12, qword ptr [rbp - 0x60]
    r12 = v6644;

    // 0x18145e24a: sub rdx, r14
    rdx = v7909;

    // 0x18145e24d: mov r9, r15
    r9 = v7571;

    // 0x18145e27d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6291;

    // 0x18145e2ac: mov r10, qword ptr [rbp - 0x20]
    r10 = v6506;

    // 0x18145e2b6: imul rsi, rcx
    rsi = v7882;

    // 0x18145e2ba: add rsi, rdi
    rsi = v8110;

    // 0x18145e2c4: mov r15, qword ptr [rbp - 0x28]
    r15 = v5175;

    // 0x18145e2d6: mov r12, qword ptr [rbp - 0xb0]
    r12 = v5147;

    // 0x18145e2ed: mov r14, qword ptr [rbp - 0x70]
    r14 = v5681;

    // 0x18145e2f1: add r14, rdx
    r14 = t71;

    // 0x18145e2f4: imul r14, r11
    r14 = v8161;

    // 0x18145e2f8: mov r11, qword ptr [rbp - 0x30]
    r11 = v5190;

    // 0x18145e2fc: lea rdi, [r11 + 0x920]
    rdi = t72;

    // 0x18145e303: and rdi, r9
    rdi = t73;

    // 0x18145e30a: mov r8, qword ptr [rbp - 0x18]
    r8 = v5225;

    // 0x18145e30e: adc r8d, 0
    r8 = t74;

    // 0x18145e316: shl r8, 0x21
    r8 = t75;

    // 0x18145e31a: or r8, rdi
    r8 = t76;

    // 0x18145e324: sub rcx, r8
    rcx = t77;

    // 0x18145e327: sub rdx, r11
    rdx = t78;

    // 0x18145e32a: add rdx, r8
    rdx = t79;

    // 0x18145e32d: imul rcx, r10
    rcx = v8221;

    // 0x18145e331: add rdx, rcx
    rdx = t80;

    // 0x18145e334: add rbx, r11
    rbx = t81;

    // 0x18145e337: sub rdx, r14
    rdx = t82;

    // 0x18145e33a: add rbx, r14
    rbx = t83;

    // 0x18145e34b: mov r8, r9
    r8 = v8203;

    // 0x18145e34e: xor r8, rdi
    r8 = v8285;

    // 0x18145e355: mov rcx, r8
    rcx = v8296;

    // 0x18145e35c: mov rsi, r8
    rsi = v8296;

    // 0x18145e366: add rbx, rdx
    rbx = v8273;

    // 0x18145e37a: mov rdx, r9
    rdx = v8203;

    // 0x18145e37d: mov r8, r9
    r8 = v8203;

    // 0x18145e380: xor r8, rdi
    r8 = v8344;

    // 0x18145e387: mov rcx, r8
    rcx = v8357;

    // 0x18145e38e: mov r11, r8
    r11 = v8357;

    // 0x18145e3a5: xor r9, r8
    r9 = v8393;

    // 0x18145e3ac: mov rcx, r9
    rcx = v8402;

    // 0x18145e3b3: mov r10, r9
    r10 = v8402;

    // 0x18145e3fb: mov r9, rdx
    r9 = v8346;

    // 0x18145e402: xor r9, r8
    r9 = v8499;

    // 0x18145e409: mov rcx, r9
    rcx = v8521;

    // 0x18145e410: mov r10, r9
    r10 = v8521;

    // 0x18145e417: shr r10, cl
    r10 = v8536;

    // 0x18145e43b: mov r10, rdx
    r10 = v8346;

    // 0x18145e43e: xor r10, r9
    r10 = v8577;

    // 0x18145e445: mov rcx, r10
    rcx = v8588;

    // 0x18145e44c: mov r14, r10
    r14 = v8588;

    // 0x18145e487: imul r13, rcx
    r13 = v8455;

    // 0x18145e48b: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5121;

    // 0x18145e4a9: imul r9, qword ptr [rbp - 0x50]
    r9 = v8726;

    // 0x18145e4bf: mov rdx, rax
    rdx = v8763;

    // 0x18145e4c2: or rdx, r12
    rdx = v8738;

    // 0x18145e4de: add rax, r8
    rax = v8796;

    // 0x18145e4eb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v5381;

    // 0x18145e4ef: mov r12, rsi
    r12 = v8822;

    // 0x18145e4f2: xor r12, r14
    r12 = v8820;

    // 0x18145e4f9: mov rcx, r12
    rcx = v8833;

    // 0x18145e500: mov r10, r12
    r10 = v8833;

    // 0x18145e507: shr r10, cl
    r10 = v8848;

    // 0x18145e528: mov r12, rsi
    r12 = v8822;

    // 0x18145e52b: xor r12, r14
    r12 = v8883;

    // 0x18145e532: mov rcx, r12
    rcx = v8894;

    // 0x18145e539: mov rdx, r12
    rdx = v8894;

    // 0x18145e564: mov rax, rsi
    rax = v8822;

    // 0x18145e567: xor rax, r10
    rax = v8950;

    // 0x18145e56e: mov rcx, rax
    rcx = v8961;

    // 0x18145e575: mov r12, rax
    r12 = v8961;

    // 0x18145e596: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6506;

    // 0x18145e5bc: mov r14, rsi
    r14 = v8822;

    // 0x18145e5bf: mov r15, rsi
    r15 = v8822;

    // 0x18145e5c2: xor r14, rax
    r14 = v9059;

    // 0x18145e5c9: mov rcx, r14
    rcx = v9072;

    // 0x18145e5d0: mov r12, r14
    r12 = v9072;

    // 0x18145e604: mov rsi, rcx
    rsi = v9140;

    // 0x18145e611: mov rbx, r15
    rbx = v9063;

    // 0x18145e614: xor rbx, rax
    rbx = v9144;

    // 0x18145e61b: mov rcx, rbx
    rcx = v9155;

    // 0x18145e622: mov r14, rbx
    r14 = v9155;

    // 0x18145e630: mov r15, rsi
    r15 = v9142;

    // 0x18145e647: mov rax, r14
    rax = v9206;

    // 0x18145e650: sub rax, r8
    rax = v9234;

    // 0x18145e653: sub rax, rdi
    rax = v9242;

    // 0x18145e66a: add r13, r8
    r13 = v9276;

    // 0x18145e66d: add r13, rdi
    r13 = v9284;

    // 0x18145e688: add rax, rcx
    rax = v9302;

    // 0x18145e698: lea r8, [rax + r10]
    r8 = v9346;

    // 0x18145e6a4: mov rdx, rax
    rdx = v9344;

    // 0x18145e6a7: or rdx, r10
    rdx = v9346;

    // 0x18145e6ad: add rax, rdx
    rax = v9376;

    // 0x18145e6c0: mov rdi, rax
    rdi = v9392;

    // 0x18145e6d0: or rdi, rcx
    rdi = v9416;

    // 0x18145e6e0: mov rdx, qword ptr [rbp - 8]
    rdx = v8486;

    // 0x18145e6ea: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5134;

    // 0x18145e6ee: sub rbx, rdi
    rbx = v9478;

    // 0x18145e6f1: mov r14, rbx
    r14 = v9480;

    // 0x18145e6f8: add rdi, r14
    rdi = v9490;

    // 0x18145e702: mov rcx, r9
    rcx = v9502;

    // 0x18145e705: or rcx, r10
    rcx = v9346;

    // 0x18145e70b: lea rsi, [r9 + rcx]
    rsi = v9513;

    // 0x18145e716: add r9, r10
    r9 = v9346;

    // 0x18145e72f: mov rcx, rsi
    rcx = v9523;

    // 0x18145e735: sub rcx, rdi
    rcx = v9583;

    // 0x18145e738: add rcx, r11
    rcx = v9574;

    // 0x18145e73b: mov r11, qword ptr [rbp - 0x10]
    r11 = v7526;

    // 0x18145e743: add r14, rcx
    r14 = v9608;

    // 0x18145e746: sub rbx, r14
    rbx = v9480;

    // 0x18145e749: mov r13, rbx
    r13 = v9620;

    // 0x18145e74c: imul r13, qword ptr [rbp - 0x50]
    r13 = v9628;

    // 0x18145e773: sub rax, rdi
    rax = v9653;

    // 0x18145e776: add rax, r11
    rax = v9676;

    // 0x18145e779: sub rax, r13
    rax = t84;

    // 0x18145e77c: sub rax, rcx
    rax = v9699;

    // 0x18145e791: sub rsi, rdi
    rsi = v9719;

    // 0x18145e794: add rsi, rdx
    rsi = v9742;

    // 0x18145e797: sub rbx, r13
    rbx = t85;

    // 0x18145e79a: sub rbx, rax
    rbx = v9765;

    // 0x18145e79d: sub rsi, r13
    rsi = t84;

    // 0x18145e7a0: sub rsi, rcx
    rsi = v9781;

    // 0x18145e7a3: add rcx, rdi
    rcx = v9494;

    // 0x18145e7a6: add rcx, r13
    rcx = v9630;

    // 0x18145e7a9: sub rsi, rax
    rsi = v9789;

    // 0x18145e7ac: add rcx, rax
    rcx = v9805;

    // 0x18145e7af: mov r13, qword ptr [rbp - 0x60]
    r13 = v8763;

    // 0x18145e7b7: sub rbx, rsi
    rbx = v9773;

    // 0x18145e7ba: add rcx, rsi
    rcx = v9821;

    // 0x18145e7bd: mov rax, qword ptr [rbp - 0x20]
    rax = v9026;

    // 0x18145e7c1: or rax, r15
    rax = v9188;

    // 0x18145e7cc: add rcx, rbx
    rcx = v9843;

    // 0x18145e7d9: mov rdx, r12
    rdx = v9138;

    // 0x18145e7ea: add rdi, r12
    rdi = v9883;

    // 0x18145e7ed: mov r8, rdi
    r8 = v9905;

    // 0x18145e7f0: sub rdi, rdx
    rdi = v9905;

    // 0x18145e7f3: mov r9, r12
    r9 = v9138;

    // 0x18145e806: mov rdx, r12
    rdx = v9138;

    // 0x18145e80d: mov r10, r12
    r10 = v9138;

    // 0x18145e82c: mov rax, qword ptr [rbp - 0xb8]
    rax = v5018;

    // 0x18145e833: mov r9, qword ptr [rbp - 0x28]
    r9 = v9325;

    // 0x18145e867: lea rdi, [r12 + r8]
    rdi = v10080;

    // 0x18145e86b: mov r9, rdi
    r9 = v10082;

    // 0x18145e86e: sub rdi, rcx
    rdi = v10082;

    // 0x18145e871: mov r11, qword ptr [rbp - 0x110]
    r11 = v5317;

    // 0x18145e878: sub r11, rdx
    r11 = t86;

    // 0x18145e87b: mov r14, qword ptr [rbp - 0x10]
    r14 = v7526;

    // 0x18145e887: mov r15, qword ptr [rbp - 8]
    r15 = v9460;

    // 0x18145e88e: mov r10, qword ptr [rbp - 0x50]
    r10 = v5946;

    // 0x18145e892: or rcx, r10
    rcx = v10121;

    // 0x18145e895: imul rcx, r11
    rcx = v10096;

    // 0x18145e8a6: mov rsi, r12
    rsi = v9138;

    // 0x18145e8d7: add rdx, rcx
    rdx = t87;

    // 0x18145e8da: sub rsi, rcx
    rsi = t88;

    // 0x18145e8dd: mov rdi, r11
    rdi = v10096;

    // 0x18145e8e8: add rdx, rsi
    rdx = v10235;

    // 0x18145e8eb: sub rdi, rsi
    rdi = v10253;

    // 0x18145e8ee: mov r11, qword ptr [rbp - 0x58]
    r11 = v9853;

    // 0x18145e8f6: add rdi, rdx
    rdi = v10265;

    // 0x18145e8f9: mov r12, rax
    r12 = v10005;

    // 0x18145e900: mov rcx, qword ptr [rbp - 0x100]
    rcx = v7005;

    // 0x18145e907: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6997;

    // 0x18145e90e: add rcx, rdx
    rcx = v10310;

    // 0x18145e929: mov rax, qword ptr [rbp - 0x48]
    rax = v7086;

    // 0x18145e937: or rax, rcx
    rax = v10330;

    // 0x18145e93a: mov r8, qword ptr [rbp - 0x118]
    r8 = v5342;

    // 0x18145e941: sub r8, rax
    r8 = t89;

    // 0x18145e944: mov rsi, r8
    rsi = v10371;

    // 0x18145e94b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7163;

    // 0x18145e956: lea rcx, [rsi + rax]
    rcx = v10362;

    // 0x18145e95a: mov r15, rax
    r15 = v10362;

    // 0x18145e95d: mov rax, qword ptr [rbp - 0x108]
    rax = v7055;

    // 0x18145e967: add rax, rdx
    rax = v10400;

    // 0x18145e96a: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7674;

    // 0x18145e978: imul rax, r14
    rax = v10408;

    // 0x18145e97c: add rsi, rax
    rsi = v10427;

    // 0x18145e97f: sub r8, rsi
    r8 = t90;

    // 0x18145e982: mov rdx, r8
    rdx = v10439;

    // 0x18145e985: imul rdx, r10
    rdx = v10447;

    // 0x18145e989: mov rbx, r10
    rbx = v10121;

    // 0x18145e990: mov r9, qword ptr [rbp - 0x80]
    r9 = v6291;

    // 0x18145e99c: or r9, rdi
    r9 = v10420;

    // 0x18145e9a6: mov r10, r15
    r10 = v10396;

    // 0x18145e9a9: mov rdi, r9
    rdi = v10487;

    // 0x18145e9af: mov r9, qword ptr [rbp - 0x90]
    r9 = v7983;

    // 0x18145e9b9: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8011;

    // 0x18145e9c4: add r9, rsi
    r9 = v10520;

    // 0x18145e9c7: sub rdi, rdx
    rdi = t91;

    // 0x18145e9cf: sub r8, rdx
    r8 = t92;

    // 0x18145e9d2: sub r8, rdi
    r8 = v10557;

    // 0x18145e9d8: mov rcx, r9
    rcx = v10537;

    // 0x18145e9e2: sub rcx, rdx
    rcx = t93;

    // 0x18145e9e5: add rax, rdx
    rax = t94;

    // 0x18145e9e8: sub rcx, rdi
    rcx = v10602;

    // 0x18145e9eb: add rax, rdi
    rax = v10610;

    // 0x18145e9f2: sub r8, rcx
    r8 = v10565;

    // 0x18145e9f5: add rax, rcx
    rax = v10626;

    // 0x18145e9fc: add rax, r8
    rax = v10646;

    // 0x18145ea11: imul rsi, qword ptr [rbp - 0x38]
    rsi = v10677;

    // 0x18145ea23: mov r14, rbx
    r14 = v10453;

    // 0x18145ea26: imul rdx, rbx
    rdx = v10685;

    // 0x18145ea3a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8778;

    // 0x18145ea46: or rcx, r11
    rcx = v10281;

    // 0x18145ea61: add rcx, r8
    rcx = v10747;

    // 0x18145ea64: imul rcx, qword ptr [rbp - 0x120]
    rcx = t95;

    // 0x18145ea74: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5147;

    // 0x18145ea83: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8346;

    // 0x18145ea87: mov r9, rdi
    r9 = v10791;

    // 0x18145ea8d: mov r15, qword ptr [rbp - 0x128]
    r15 = v5368;

    // 0x18145ea94: sub r15, r9
    r15 = v10802;

    // 0x18145ea97: mov r8, qword ptr [rbp - 0x78]
    r8 = v5381;

    // 0x18145eaa2: mov r11, qword ptr [rbp - 8]
    r11 = v9460;

    // 0x18145eaae: add r9, r11
    r9 = v10839;

    // 0x18145eab1: mov rax, qword ptr [rbp - 0x98]
    rax = v6569;

    // 0x18145eab8: mov r10, rax
    r10 = v10851;

    // 0x18145eabe: sub r10, r9
    r10 = v10855;

    // 0x18145eac1: mov r13, qword ptr [rbp - 0x10]
    r13 = v7526;

    // 0x18145eac9: add r11, r10
    r11 = v10872;

    // 0x18145eacc: sub r15, r11
    r15 = v10804;

    // 0x18145eacf: mov r11, r15
    r11 = v10884;

    // 0x18145ead2: imul r11, r14
    r11 = v10892;

    // 0x18145ead6: mov rcx, rbx
    rcx = v10772;

    // 0x18145eae2: sub rdi, r9
    rdi = v10915;

    // 0x18145eae5: sub rdi, r11
    rdi = t96;

    // 0x18145eae8: sub rdi, r10
    rdi = v10930;

    // 0x18145eaeb: mov r14, qword ptr [rbp - 0x18]
    r14 = v8738;

    // 0x18145eaf6: mov rbx, rdi
    rbx = v10948;

    // 0x18145eaf9: sub r15, r11
    r15 = t97;

    // 0x18145eafc: sub r15, rdi
    r15 = v10961;

    // 0x18145eaff: sub rax, r9
    rax = v10952;

    // 0x18145eb02: sub rax, r11
    rax = t96;

    // 0x18145eb05: sub rax, r10
    rax = v10985;

    // 0x18145eb08: sub rax, rdi
    rax = v10993;

    // 0x18145eb0b: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8763;

    // 0x18145eb13: sub r15, rax
    r15 = v10969;

    // 0x18145eb1b: add r10, r9
    r10 = v10843;

    // 0x18145eb1e: add r10, r11
    r10 = v10894;

    // 0x18145eb21: add r10, rbx
    r10 = v11035;

    // 0x18145eb24: add r10, rax
    r10 = v11043;

    // 0x18145eb27: add r10, r15
    r10 = v11051;

    // 0x18145eb2a: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5018;

    // 0x18145eb38: mov r10, qword ptr [rbp - 0xc0]
    r10 = v7674;

    // 0x18145eb3f: mov rax, qword ptr [rbp - 0x48]
    rax = v10396;

    // 0x18145eb46: lea r12, [r8 + rax]
    r12 = v11082;

    // 0x18145eb4a: sub r10, r8
    r10 = v11084;

    // 0x18145eb4d: imul r13, r10
    r13 = v11094;

    // 0x18145eb51: add r8, r13
    r8 = v11102;

    // 0x18145eb54: mov r9, qword ptr [rbp - 0x78]
    r9 = v10814;

    // 0x18145eb5b: mov rax, qword ptr [rbp - 0x80]
    rax = v10487;

    // 0x18145eb62: mov rcx, r9
    rcx = v11116;

    // 0x18145eb65: mov r11, qword ptr [rbp - 0x50]
    r11 = v5946;

    // 0x18145eb6d: sub rax, rcx
    rax = v11126;

    // 0x18145eb77: sub r10, rcx
    r10 = v11154;

    // 0x18145eb7a: mov r14, qword ptr [rbp - 0x20]
    r14 = v9026;

    // 0x18145eb7e: or rdi, r14
    rdi = v11170;

    // 0x18145eb81: sub r10, rax
    r10 = v11162;

    // 0x18145eb88: sub r9, rcx
    r9 = v11116;

    // 0x18145eb8b: sub r9, rax
    r9 = v11191;

    // 0x18145eb91: add r13, rcx
    r13 = v11138;

    // 0x18145eb94: add r13, rax
    r13 = v11150;

    // 0x18145eb97: sub r9, r10
    r9 = v11199;

    // 0x18145eb9a: add r13, r10
    r13 = v11187;

    // 0x18145eb9d: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v9188;

    // 0x18145eba8: add r13, r9
    r13 = v11249;

    // 0x18145ebb2: mov r12, r15
    r12 = v11067;

    // 0x18145ebbf: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5121;

    // 0x18145ebc9: imul rax, r11
    rax = v11278;

    // 0x18145ebe8: sub r8, rcx
    r8 = v11308;

    // 0x18145ebeb: mov r9, r8
    r9 = v11320;

    // 0x18145ebfb: add rcx, rax
    rcx = v11286;

    // 0x18145ec0f: add rax, r8
    rax = v11350;

    // 0x18145ec38: imul rax, qword ptr [rbp - 0x38]
    rax = v11402;

    // 0x18145ec44: mov r9, qword ptr [rbp - 0x40]
    r9 = v10719;

    // 0x18145ec48: sub rsi, r9
    rsi = v10699;

    // 0x18145ec5c: sub rsi, rcx
    rsi = v11418;

    // 0x18145ec73: add rdx, r9
    rdx = v11462;

    // 0x18145ec76: add rdx, rcx
    rdx = v11470;

    // 0x18145ec79: add rdx, r8
    rdx = v11478;

    // 0x18145ec94: pop rbp
    rbp = v5094;

    // 0x18066f44a: mov rbp, rsp
    rbp = v11525;

    // 0x18066f454: mov rax, qword ptr [r12 + 0x170]
    rax = v11253;

    // 0x18066f463: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x18066f46b: mov r15, qword ptr [r12 + 0x198]
    r15 = v11362;

    // 0x18066f487: sub rcx, r13
    rcx = t98;

    // 0x18066f492: mov rdx, rcx
    rdx = v11575;

    // 0x18066f495: sub rdx, r10
    rdx = t99;

    // 0x18066f4b9: mov r8, rax
    r8 = v11632;

    // 0x18066f4bc: mov rbx, rax
    rbx = v11632;

    // 0x18066f4bf: xor r8, rdi
    r8 = v11634;

    // 0x18066f4c6: mov rcx, r8
    rcx = v11647;

    // 0x18066f4cd: mov rax, r8
    rax = v11647;

    // 0x18066f4e1: add r14, rdx
    r14 = t100;

    // 0x18066f4f5: mov rdi, rbx
    rdi = v11638;

    // 0x18066f4f8: xor rdi, rdx
    rdi = v11697;

    // 0x18066f4ff: mov rcx, rdi
    rcx = v11708;

    // 0x18066f506: mov r8, rdi
    r8 = v11708;

    // 0x18066f51a: mov r9, r8
    r9 = v11744;

    // 0x18066f534: mov rdi, rbx
    rdi = v11638;

    // 0x18066f537: xor rdi, rax
    rdi = v11766;

    // 0x18066f53e: mov rcx, rdi
    rcx = v11777;

    // 0x18066f545: mov r8, rdi
    r8 = v11777;

    // 0x18066f56f: or rcx, rdx
    rcx = v11759;

    // 0x18066f586: mov rdi, rbx
    rdi = v11638;

    // 0x18066f589: xor rdi, rdx
    rdi = v11871;

    // 0x18066f590: mov rcx, rdi
    rcx = v11882;

    // 0x18066f597: mov r8, rdi
    r8 = v11882;

    // 0x18066f5d0: mov rdi, rbx
    rdi = v11638;

    // 0x18066f5d3: xor rdi, rdx
    rdi = v11958;

    // 0x18066f5da: mov rcx, rdi
    rcx = v11969;

    // 0x18066f5e1: mov r9, rdi
    r9 = v11969;

    // 0x18066f603: mov rdx, rbx
    rdx = v11638;

    // 0x18066f606: xor rdx, rax
    rdx = v12027;

    // 0x18066f60d: mov rcx, rdx
    rcx = v12038;

    // 0x18066f614: mov rdi, rdx
    rdi = v12038;

    // 0x18066f628: mov rax, r9
    rax = v12023;

    // 0x18066f642: mov rdi, rbx
    rdi = v11638;

    // 0x18066f645: xor rdi, rdx
    rdi = v12096;

    // 0x18066f64c: mov rcx, rdi
    rcx = v12107;

    // 0x18066f653: mov r8, rdi
    r8 = v12107;

    // 0x18066f68e: mov r8, rbx
    r8 = v11638;

    // 0x18066f691: xor r8, rdi
    r8 = v12194;

    // 0x18066f698: mov rcx, r8
    rcx = v12205;

    // 0x18066f69f: mov r9, r8
    r9 = v12205;

    // 0x18066f6d2: mov r9, rcx
    r9 = v12293;

    // 0x18066f6e3: mov rdi, rbx
    rdi = v11638;

    // 0x18066f6e6: xor rdi, rdx
    rdi = v12308;

    // 0x18066f6ed: mov rcx, rdi
    rcx = v12319;

    // 0x18066f6f4: mov rax, rdi
    rax = v12319;

    // 0x18066f70f: mov rdi, rbx
    rdi = v11638;

    // 0x18066f712: xor rdi, rdx
    rdi = v12359;

    // 0x18066f719: mov rcx, rdi
    rcx = v12370;

    // 0x18066f720: mov rsi, rdi
    rsi = v12370;

    // 0x18066f73e: mov rdi, rbx
    rdi = v11638;

    // 0x18066f745: xor rdi, rdx
    rdi = v12417;

    // 0x18066f74c: mov rcx, rdi
    rcx = v12439;

    // 0x18066f753: mov r8, rdi
    r8 = v12439;

    // 0x18066f795: mov rdi, rbx
    rdi = v11638;

    // 0x18066f798: xor rdi, rdx
    rdi = v12522;

    // 0x18066f79f: mov rcx, rdi
    rcx = v12533;

    // 0x18066f7a6: mov r8, rdi
    r8 = v12533;

    // 0x18066f7e2: or rcx, r11
    rcx = v12609;

    // 0x18066f7e9: imul r14, rcx
    r14 = v11678;

    // 0x18066f7ff: mov rsi, rdx
    rsi = v12666;

    // 0x18066f813: mov r11, r15
    r11 = v11562;

    // 0x18066f819: sub rcx, r14
    rcx = t101;

    // 0x18066f826: add rdx, rcx
    rdx = t102;

    // 0x18066f829: add r10, r13
    r10 = t103;

    // 0x18066f82c: add r10, r14
    r10 = t104;

    // 0x18066f82f: imul rdx, rsi
    rdx = v12710;

    // 0x18066f833: add r10, rdx
    r10 = t105;

    // 0x18066f852: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18066f85e: mov rax, qword ptr [r12]
    rax = v10007;

    // 0x18066f869: mov rax, qword ptr [r12 + 0x38]
    rax = v9875;

    // 0x18066f872: mov rax, qword ptr [r12 + 0x78]
    rax = v10287;

    // 0x18066f87e: mov rax, qword ptr [r12 + 0x80]
    rax = v10658;

    // 0x18066f88d: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18066f89c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18066f8a8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v11059;

    // 0x18066f8de: mov rax, r11
    rax = v12690;

    // 0x18066f8e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11575;

    // 0x18066f8e8: mov rcx, rdx
    rcx = v12924;

    // 0x18066f8eb: sub rcx, rsi
    rcx = t106;

    // 0x18066f8f8: add r9, rcx
    r9 = t107;

    // 0x18066f908: mov rcx, rdx
    rcx = v12924;

    // 0x18066f90b: sub rcx, r14
    rcx = t108;

    // 0x18066f918: add r10, rcx
    r10 = t109;

    // 0x18066f925: mov rdx, r15
    rdx = v12911;

    // 0x18066f928: xor rdx, r8
    rdx = v12975;

    // 0x18066f92f: mov rcx, rdx
    rcx = v12986;

    // 0x18066f936: mov rdi, rdx
    rdi = v12986;

    // 0x18066f94d: mov rbx, r15
    rbx = v12911;

    // 0x18066f950: xor rbx, r11
    rbx = v13022;

    // 0x18066f957: mov rcx, rbx
    rcx = v13033;

    // 0x18066f95e: mov rdx, rbx
    rdx = v13033;

    // 0x18066f980: mov r11, r15
    r11 = v12911;

    // 0x18066f983: xor r11, r8
    r11 = v13084;

    // 0x18066f98a: mov rcx, r11
    rcx = v13095;

    // 0x18066f991: mov rbx, r11
    rbx = v13095;

    // 0x18066f9cc: mov r11, r15
    r11 = v12911;

    // 0x18066f9cf: xor r11, r8
    r11 = v13167;

    // 0x18066f9d6: mov rcx, r11
    rcx = v13178;

    // 0x18066f9dd: mov rbx, r11
    rbx = v13178;

    // 0x18066f9fe: mov r13, qword ptr [rbp - 0x40]
    r13 = v12627;

    // 0x18066fa02: imul r9, r13
    r9 = v12938;

    // 0x18066fa0c: mov rdx, r15
    rdx = v12911;

    // 0x18066fa13: mov rdi, r15
    rdi = v12911;

    // 0x18066fa2c: sub r8, r15
    r8 = v13277;

    // 0x18066fa47: mov rdi, r15
    rdi = v12911;

    // 0x18066fa69: sub r14, r9
    r14 = t110;

    // 0x18066fa76: add rdx, r14
    rdx = t111;

    // 0x18066fa82: imul r10, rcx
    r10 = v12967;

    // 0x18066fa86: add rdx, r10
    rdx = t112;

    // 0x18066fa89: add rsi, qword ptr [rbp - 0x48]
    rsi = t113;

    // 0x18066fa8d: add rsi, r9
    rsi = t114;

    // 0x18066fa90: mov r9, qword ptr [rbp - 8]
    r9 = v12666;

    // 0x18066fa94: imul rdx, r9
    rdx = v13464;

    // 0x18066fa98: add rsi, rdx
    rsi = t115;

    // 0x18066fab3: mov r10, qword ptr [rbp - 0x20]
    r10 = v12870;

    // 0x18066faec: imul rsi, r13
    rsi = v13552;

    // 0x18066faf6: imul rdx, r9
    rdx = v13580;

    // 0x18066fb22: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12293;

    // 0x18066fb2a: mov rax, qword ptr [rbp - 0x18]
    rax = v11575;

    // 0x18066fb2e: add rax, rsi
    rax = t116;

    // 0x18066fb31: imul rdx, rax
    rdx = v13660;

    // 0x18066fb40: mov rsi, rdi
    rsi = v13504;

    // 0x18066fb51: lea rdx, [rdi + rax]
    rdx = v13703;

    // 0x18066fb73: mov rdx, rsi
    rdx = v13750;

    // 0x18066fb92: mov rcx, rax
    rcx = v13783;

    // 0x18066fba6: mov rsi, r14
    rsi = v13812;

    // 0x18066fba9: mov rdi, rcx
    rdi = v13803;

    // 0x18066fbb3: sub r14, rcx
    r14 = v13812;

    // 0x18066fbb6: sub r14, rcx
    r14 = v13834;

    // 0x18066fbc3: mov rcx, r10
    rcx = v13852;

    // 0x18066fbca: mov r9, rcx
    r9 = v13861;

    // 0x18066fbcd: sub rcx, r10
    rcx = v13861;

    // 0x18066fbd0: sub rcx, r10
    rcx = v13870;

    // 0x18066fbda: sub r9, r10
    r9 = v13868;

    // 0x18066fbdd: sub rsi, rdi
    rsi = v13819;

    // 0x18066fbe0: mov r11, r9
    r11 = v13905;

    // 0x18066fbe7: mov r13, r15
    r13 = v12911;

    // 0x18066fbfc: mov rdi, r14
    rdi = v13842;

    // 0x18066fc03: mov rax, rsi
    rax = v13913;

    // 0x18066fc0a: mov r8, r9
    r8 = v13905;

    // 0x18066fc11: add r8, rcx
    r8 = v13878;

    // 0x18066fc1e: mov rdx, r8
    rdx = v13984;

    // 0x18066fc37: add r14, r8
    r14 = v13984;

    // 0x18066fc3a: add rsi, r9
    rsi = v13905;

    // 0x18066fc3d: add rsi, r12
    rsi = v14003;

    // 0x18066fc40: add rsi, r11
    rsi = v13923;

    // 0x18066fc43: add rax, rdi
    rax = v13959;

    // 0x18066fc46: add rax, rsi
    rax = v14055;

    // 0x18066fc54: sub rax, r15
    rax = v14071;

    // 0x18066fc5f: sub rax, rcx
    rax = v14093;

    // 0x18066fc96: mov rdi, rsi
    rdi = v14145;

    // 0x18066fca5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13783;

    // 0x18066fcb7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v13803;

    // 0x18066fcc2: or rdx, r10
    rdx = v14216;

    // 0x18066fd0a: mov rax, r9
    rax = v14288;

    // 0x18066fd3e: mov rdx, rsi
    rdx = v14145;

    // 0x18066fd41: xor rdx, rax
    rdx = v14435;

    // 0x18066fd48: mov rcx, rdx
    rcx = v14446;

    // 0x18066fd4f: mov r13, rdx
    r13 = v14446;

    // 0x18066fd63: mov r8, rsi
    r8 = v14145;

    // 0x18066fd66: xor r8, rdi
    r8 = v14475;

    // 0x18066fd6d: mov rcx, r8
    rcx = v14486;

    // 0x18066fd74: mov r9, r8
    r9 = v14486;

    // 0x18066fda6: mov rdi, rsi
    rdi = v14145;

    // 0x18066fda9: xor rdi, rdx
    rdi = v14553;

    // 0x18066fdb0: mov rcx, rdi
    rcx = v14564;

    // 0x18066fdb7: mov r8, rdi
    r8 = v14564;

    // 0x18066fde5: xor rsi, rax
    rsi = v14627;

    // 0x18066fdec: mov rcx, rsi
    rcx = v14636;

    // 0x18066fdf3: mov rdi, rsi
    rdi = v14636;

    // 0x18066fe30: mov r8, qword ptr [rbp - 0x30]
    r8 = v13447;

    // 0x18066fe3a: imul rax, qword ptr [rbp - 0x78]
    rax = v13886;

    // 0x18066fe3f: mov r12, qword ptr [rbp - 0x48]
    r12 = v11560;

    // 0x18066fe43: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13630;

    // 0x18066fe4a: sub rcx, r12
    rcx = t117;

    // 0x18066fe4d: add rcx, qword ptr [rbp - 0x80]
    rcx = t118;

    // 0x18066fe51: mov rdx, qword ptr [rbp - 0x10]
    rdx = v13668;

    // 0x18066fe55: sub rcx, rdx
    rcx = t119;

    // 0x18066fe58: add rcx, rax
    rcx = t120;

    // 0x18066fe5b: mov rax, qword ptr [rbp - 0x28]
    rax = v13610;

    // 0x18066fe5f: add rax, r12
    rax = t121;

    // 0x18066fe62: add rax, rdx
    rax = t122;

    // 0x18066fe65: mov r9, qword ptr [rbp - 8]
    r9 = v12666;

    // 0x18066fe69: imul rcx, r9
    rcx = v14780;

    // 0x18066fe6d: add rax, rcx
    rax = t123;

    // 0x18066fe7e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v12915;

    // 0x18066fe88: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11575;

    // 0x18066fe8c: mov rcx, rsi
    rcx = v14842;

    // 0x18066fe8f: sub rcx, rdi
    rcx = t124;

    // 0x18066fe9c: add rax, rcx
    rax = t125;

    // 0x18066fe9f: imul rax, qword ptr [rbp - 0x40]
    rax = v14856;

    // 0x18066feb1: sub rsi, rcx
    rsi = t126;

    // 0x18066febe: add rdx, rsi
    rdx = t127;

    // 0x18066fec4: sub rcx, rax
    rcx = t128;

    // 0x18066fed1: add rsi, rcx
    rsi = t129;

    // 0x18066fed4: imul rdx, r8
    rdx = v14887;

    // 0x18066fed8: add rsi, rdx
    rsi = t130;

    // 0x18066fedb: add rdi, r12
    rdi = t131;

    // 0x18066fede: add rdi, rax
    rdi = t132;

    // 0x18066fee1: imul rsi, r9
    rsi = v14925;

    // 0x18066fee5: add rdi, rsi
    rdi = t133;

    // 0x18066fef9: mov r12, qword ptr [rbp - 0x60]
    r12 = v11638;

    // 0x18066fefd: mov rdx, r12
    rdx = v14974;

    // 0x18066ff00: xor rdx, rax
    rdx = v14972;

    // 0x18066ff07: mov rcx, rdx
    rcx = v14985;

    // 0x18066ff0e: mov rsi, rdx
    rsi = v14985;

    // 0x18066ff4f: mov rdi, r12
    rdi = v14974;

    // 0x18066ff52: xor rdi, rsi
    rdi = v15063;

    // 0x18066ff59: mov rcx, rdi
    rcx = v15074;

    // 0x18066ff60: mov r8, rdi
    r8 = v15074;

    // 0x18066ff6a: mov r15, qword ptr [rbp - 0x58]
    r15 = v12181;

    // 0x18066ff7f: sub r8, rax
    r8 = v15123;

    // 0x18066ff99: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v11617;

    // 0x18066ffa0: mov r8, rbx
    r8 = v15150;

    // 0x18066ffa3: xor r8, rdi
    r8 = v15148;

    // 0x18066ffaa: mov rcx, r8
    rcx = v15161;

    // 0x18066ffb1: mov rsi, r8
    rsi = v15161;

    // 0x18066ffc8: mov r11, rbx
    r11 = v15150;

    // 0x18066ffcb: xor r11, r9
    r11 = v15197;

    // 0x18066ffd2: mov rcx, r11
    rcx = v15208;

    // 0x18066ffd9: mov r8, r11
    r8 = v15208;

    // 0x18066fffb: mov r9, rbx
    r9 = v15150;

    // 0x18066fffe: xor r9, rdi
    r9 = v15259;

    // 0x180670005: mov rcx, r9
    rcx = v15270;

    // 0x18067000c: mov r11, r9
    r11 = v15270;

    // 0x18067005c: mov r9, rbx
    r9 = v15150;

    // 0x18067005f: xor r9, r8
    r9 = v15377;

    // 0x180670066: mov rcx, r9
    rcx = v15388;

    // 0x18067006d: mov r11, r9
    r11 = v15388;

    // 0x1806700a2: mov r9, rcx
    r9 = v15466;

    // 0x1806700b3: mov rdi, r12
    rdi = v14974;

    // 0x1806700b6: xor rdi, rsi
    rdi = v15486;

    // 0x1806700bd: mov rcx, rdi
    rcx = v15497;

    // 0x1806700c4: mov r8, rdi
    r8 = v15497;

    // 0x1806700dc: add rdx, rax
    rdx = v15042;

    // 0x1806700df: sub r8, rdx
    r8 = v15537;

    // 0x1806700ef: imul rax, r9
    rax = v15562;

    // 0x1806700f3: add rax, rdx
    rax = v15570;

    // 0x18067010d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v13504;

    // 0x180670114: mov r9, r14
    r9 = v15594;

    // 0x180670117: xor r9, r8
    r9 = v15592;

    // 0x18067011e: mov rcx, r9
    rcx = v15605;

    // 0x180670125: mov rdi, r9
    rdi = v15605;

    // 0x180670132: mov r13, qword ptr [rbp - 8]
    r13 = v12666;

    // 0x180670148: or rcx, rsi
    rcx = v15663;

    // 0x18067014f: imul rdx, rcx
    rdx = v15584;

    // 0x180670174: mov r10, r14
    r10 = v15594;

    // 0x180670177: xor r10, r9
    r10 = v15727;

    // 0x18067017e: mov rcx, r10
    rcx = v15738;

    // 0x180670185: mov r8, r10
    r8 = v15738;

    // 0x1806701b0: mov r10, r14
    r10 = v15594;

    // 0x1806701b3: xor r10, rdi
    r10 = v15794;

    // 0x1806701ba: mov rcx, r10
    rcx = v15805;

    // 0x1806701c1: mov r11, r10
    r11 = v15805;

    // 0x1806701e2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v13447;

    // 0x1806701f1: imul rsi, rdi
    rsi = v15708;

    // 0x180670208: mov r9, r14
    r9 = v15594;

    // 0x18067020b: xor r9, rdi
    r9 = v15903;

    // 0x180670212: mov rcx, r9
    rcx = v15914;

    // 0x180670219: mov r10, r9
    r10 = v15914;

    // 0x180670248: mov r11, rdi
    r11 = v15977;

    // 0x180670259: xor r14, rdi
    r14 = v15997;

    // 0x180670260: mov rcx, r14
    rcx = v16006;

    // 0x180670267: mov r10, r14
    r10 = v16006;

    // 0x180670282: mov rcx, r10
    rcx = v16046;

    // 0x1806702b9: add rcx, rdi
    rcx = v16126;

    // 0x1806702c3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v12911;

    // 0x1806702e9: mov r14, qword ptr [rbp - 0x70]
    r14 = v12818;

    // 0x1806702ed: imul rsi, r14
    rsi = t134;

    // 0x1806702f5: mov r13, r15
    r13 = v15105;

    // 0x1806702f8: or r13, qword ptr [rbp - 0x50]
    r13 = v12762;

    // 0x18067030a: imul r14, r8
    r14 = t135;

    // 0x180670314: mov rcx, rdx
    rcx = v16157;

    // 0x180670334: mov rax, rdx
    rax = v16157;

    // 0x180670340: mov r9, rdx
    r9 = v16157;

    // 0x180670343: mov rsi, rdx
    rsi = v16157;

    // 0x180670377: mov r11, rsi
    r11 = v16302;

    // 0x18067037a: mov r10, rsi
    r10 = v16302;

    // 0x1806703b0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14812;

    // 0x1806703d8: add rdi, r14
    rdi = t136;

    // 0x1806703e5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11638;

    // 0x1806703e9: mov r10, rsi
    r10 = v16542;

    // 0x1806703ec: xor r10, rax
    r10 = v16540;

    // 0x1806703f3: mov rcx, r10
    rcx = v16553;

    // 0x1806703fa: mov rdx, r10
    rdx = v16553;

    // 0x180670401: shr rdx, cl
    rdx = v16568;

    // 0x180670404: add rdi, r9
    rdi = t137;

    // 0x180670411: xor rsi, r11
    rsi = v16590;

    // 0x180670418: mov rcx, rsi
    rcx = v16599;

    // 0x18067041f: mov r9, rsi
    r9 = v16599;

    // 0x180670458: sub r14, rdi
    r14 = v16231;

    // 0x18067045b: add rsi, r14
    rsi = t138;

    // 0x18067045e: imul rsi, qword ptr [rbp - 0x10]
    rsi = v16688;

    // 0x18067046b: mov r10, rdx
    r10 = v16700;

    // 0x18067046e: or r10, rcx
    r10 = v16702;

    // 0x180670474: add r10, rdx
    r10 = v16713;

    // 0x18067047e: add rdx, rcx
    rdx = v16702;

    // 0x1806704a3: or r10, r11
    r10 = v16778;

    // 0x1806704a6: mov rdx, r14
    rdx = v16680;

    // 0x1806704a9: sub rdx, rsi
    rdx = t139;

    // 0x1806704ac: lea r11, [rdx + r10]
    r11 = v16803;

    // 0x1806704b0: imul r11, qword ptr [rbp - 0x18]
    r11 = v16811;

    // 0x1806704bb: mov r13, rbx
    r13 = v16817;

    // 0x1806704be: or r13, rcx
    r13 = v16702;

    // 0x1806704c1: add rcx, rbx
    rcx = v16702;

    // 0x1806704c7: add r13, rbx
    r13 = v16836;

    // 0x1806704e2: add r13, r14
    r13 = v16680;

    // 0x1806704e9: add r13, rax
    r13 = v16900;

    // 0x1806704ef: imul r8, qword ptr [rbp - 0x70]
    r8 = t140;

    // 0x1806704f4: sub r8, rdi
    r8 = v16930;

    // 0x1806704f7: sub r8, rsi
    r8 = t141;

    // 0x180670508: add rax, rdx
    rax = v16803;

    // 0x18067050b: add rdi, qword ptr [rbp - 0x78]
    rdi = v16194;

    // 0x18067050f: sub r13, rsi
    r13 = t142;

    // 0x180670512: add rdi, rsi
    rdi = t143;

    // 0x180670515: sub r13, r11
    r13 = t144;

    // 0x180670518: sub r8, r11
    r8 = t145;

    // 0x18067051b: sub rax, r11
    rax = t146;

    // 0x18067051e: add rdi, r11
    rdi = t147;

    // 0x180670521: imul r13, qword ptr [rbp - 0x38]
    r13 = v16988;

    // 0x180670526: sub r8, r13
    r8 = t148;

    // 0x180670529: sub rax, r13
    rax = t149;

    // 0x18067052c: add rdi, r13
    rdi = t150;

    // 0x18067052f: imul r8, qword ptr [rbp - 0x30]
    r8 = v17024;

    // 0x180670534: sub rax, r8
    rax = t151;

    // 0x180670537: add rdi, r8
    rdi = t152;

    // 0x18067053f: add rdi, rax
    rdi = v17060;

    // 0x180670550: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v12915;

    // 0x180670567: mov rbx, rcx
    rbx = v17104;

    // 0x18067056a: mov r14, qword ptr [rbp - 0x108]
    r14 = v12831;

    // 0x180670571: sub rbx, r14
    rbx = t153;

    // 0x180670579: add r14, rbx
    r14 = v17114;

    // 0x180670589: sub rax, r14
    rax = t154;

    // 0x180670596: add r11, rax
    r11 = t155;

    // 0x1806705b8: add r14, r11
    r14 = v17128;

    // 0x1806705c0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v11560;

    // 0x1806705c4: lea r12d, [rdx + rax]
    r12 = t156;

    // 0x1806705c8: and r12d, r15d
    r12 = t157;

    // 0x1806705cb: mov r10, rdx
    r10 = v17203;

    // 0x1806705ce: mov r8, rdx
    r8 = v17203;

    // 0x1806705d1: shr r10, 0x1d
    r10 = t158;

    // 0x1806705d5: mov rdi, rax
    rdi = v17174;

    // 0x1806705e7: seta dl
    rdx = t159;

    // 0x1806705ea: add r10d, edx
    r10 = t160;

    // 0x1806705ed: add edi, r10d
    rdi = t160;

    // 0x1806705f0: and r15d, edi
    r15 = t161;

    // 0x1806705f3: shl rdi, 0x1d
    rdi = t162;

    // 0x1806705f7: or r12, rdi
    r12 = t163;

    // 0x1806705fa: shr r8, 0x3a
    r8 = t164;

    // 0x180670602: add al, r8b
    rax = t165;

    // 0x180670612: mov rdi, qword ptr [rbp - 0x88]
    rdi = v14953;

    // 0x18067061d: seta dil
    rdi = t166;

    // 0x180670628: sete r10b
    r10 = t167;

    // 0x18067062c: and dl, r10b
    rdx = t168;

    // 0x18067062f: or dl, dil
    rdx = t169;

    // 0x180670632: add dl, al
    rdx = t170;

    // 0x18067063e: and r12, rax
    r12 = t171;

    // 0x180670641: movzx eax, dl
    rax = t172;

    // 0x180670644: shl rax, 0x3a
    rax = t173;

    // 0x180670648: or r12, rax
    r12 = t174;

    // 0x180670655: mov rax, rsi
    rax = v17335;

    // 0x18067065b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16168;

    // 0x180670666: lea rdx, [rsi + r15]
    rdx = v17397;

    // 0x18067066a: mov r13, rsi
    r13 = v17335;

    // 0x180670671: mov rdi, rdx
    rdi = v17419;

    // 0x180670674: sub rdx, rax
    rdx = v17419;

    // 0x180670677: mov r8, r12
    r8 = v17390;

    // 0x18067067a: sub r8, r14
    r8 = t175;

    // 0x18067067d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15466;

    // 0x180670681: imul r8, rsi
    r8 = v17446;

    // 0x180670692: mov r10, r13
    r10 = v17421;

    // 0x1806706ca: add r11, rbx
    r11 = v17124;

    // 0x1806706db: sub r10, r14
    r10 = t176;

    // 0x1806706de: sub r15, r14
    r15 = t177;

    // 0x1806706e1: lea rax, [r14 + r8]
    rax = t178;

    // 0x1806706e5: sub r10, r8
    r10 = t179;

    // 0x1806706e8: add r11, r8
    r11 = v17456;

    // 0x1806706eb: sub r15, r8
    r15 = t180;

    // 0x1806706ee: imul r10, qword ptr [rbp - 0x40]
    r10 = v17601;

    // 0x1806706f3: add rax, r10
    rax = t181;

    // 0x1806706f6: add r11, r10
    r11 = t182;

    // 0x1806706f9: sub r15, r10
    r15 = t183;

    // 0x1806706fc: neg r11
    r11 = t184;

    // 0x1806706ff: mov rdx, qword ptr [rbp - 0x30]
    rdx = v15870;

    // 0x180670703: imul r11, rdx
    r11 = v17653;

    // 0x180670707: add rax, r11
    rax = t185;

    // 0x18067070a: sub r15, r11
    r15 = t186;

    // 0x18067070d: mov r14, qword ptr [rbp - 8]
    r14 = v15977;

    // 0x180670715: add r15, rax
    r15 = v17667;

    // 0x180670733: mov rdi, qword ptr [rbp - 0x110]
    rdi = v12844;

    // 0x18067073a: mov rax, rdi
    rax = v17719;

    // 0x18067073d: imul rax, rbx
    rax = t187;

    // 0x180670741: add rcx, rax
    rcx = t188;

    // 0x180670749: sub rax, rcx
    rax = v17723;

    // 0x18067074c: mov r8, qword ptr [rbp - 0x28]
    r8 = v16485;

    // 0x180670750: add r8, rax
    r8 = v17739;

    // 0x180670758: lea r11, [rax + r10]
    r11 = t189;

    // 0x18067075c: sub r11, r8
    r11 = v17761;

    // 0x180670769: add r11, r9
    r11 = t190;

    // 0x18067076c: imul r11, rsi
    r11 = v17773;

    // 0x180670770: add r11, r8
    r11 = v17781;

    // 0x180670773: mov r8, qword ptr [rbp - 0xe8]
    r8 = v14290;

    // 0x18067077a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v14240;

    // 0x180670781: add r8, r9
    r8 = v17795;

    // 0x18067079f: imul r13, rdi
    r13 = t191;

    // 0x1806707a3: add r13, rcx
    r13 = v17824;

    // 0x1806707a6: add r13, r11
    r13 = t192;

    // 0x1806707b0: mov r9, qword ptr [rbp - 0x20]
    r9 = v14358;

    // 0x1806707bc: or r9, r8
    r9 = v17815;

    // 0x1806707bf: mov r8, qword ptr [rbp - 0xf8]
    r8 = v14384;

    // 0x1806707ca: add r8, qword ptr [rbp - 0x100]
    r8 = v14338;

    // 0x1806707d4: imul rbx, rdi
    rbx = t193;

    // 0x1806707d8: sub rax, r11
    rax = t194;

    // 0x1806707db: sub rbx, r11
    rbx = t195;

    // 0x1806707de: sub rbx, rcx
    rbx = v17912;

    // 0x1806707e1: add r8, rax
    r8 = t196;

    // 0x1806707f6: add r11, rax
    r11 = t197;

    // 0x1806707f9: add rax, r9
    rax = t198;

    // 0x1806707fc: imul rax, qword ptr [rbp - 0x18]
    rax = v17961;

    // 0x180670801: add r13, rax
    r13 = t199;

    // 0x180670804: sub r8, rax
    r8 = t200;

    // 0x180670807: sub rbx, rax
    rbx = t201;

    // 0x18067080a: sub r11, rax
    r11 = t202;

    // 0x18067080d: mov rax, r8
    rax = v17981;

    // 0x180670810: mov r10, qword ptr [rbp - 0x38]
    r10 = v15663;

    // 0x180670814: imul rax, r10
    rax = v18005;

    // 0x180670818: add r13, rax
    r13 = t203;

    // 0x18067081b: sub rbx, rax
    rbx = t204;

    // 0x18067081e: sub r11, rax
    r11 = t205;

    // 0x180670821: imul rbx, rdx
    rbx = v18021;

    // 0x180670825: add r13, rbx
    r13 = t206;

    // 0x180670828: sub r11, rbx
    r11 = t207;

    // 0x18067082f: add r11, r13
    r11 = v18041;

    // 0x18067083f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v12857;

    // 0x180670846: imul rax, rdi
    rax = t208;

    // 0x180670854: mov rcx, qword ptr [rbp - 0x120]
    rcx = v12883;

    // 0x18067085b: mov r14, rcx
    r14 = v18086;

    // 0x18067085e: imul r14, rbx
    r14 = t209;

    // 0x180670862: mov rsi, qword ptr [rbp - 0x60]
    rsi = v17335;

    // 0x180670866: add rsi, r14
    rsi = v18090;

    // 0x180670869: mov r8, qword ptr [rbp - 0x68]
    r8 = v16211;

    // 0x18067087f: mov r13, r8
    r13 = v18110;

    // 0x180670886: add r13, rax
    r13 = v18080;

    // 0x18067089b: imul rax, rdi
    rax = t210;

    // 0x18067089f: add rax, r8
    rax = v18138;

    // 0x1806708a2: add rax, r12
    rax = t211;

    // 0x1806708a5: imul rdi, r9
    rdi = t212;

    // 0x1806708a9: add rdi, r8
    rdi = v18158;

    // 0x1806708ac: mov r12, qword ptr [rbp - 0x10]
    r12 = v15466;

    // 0x1806708b0: imul rax, r12
    rax = v18150;

    // 0x1806708b4: add r13, rax
    r13 = t213;

    // 0x1806708b7: sub rdi, rax
    rdi = t214;

    // 0x1806708ba: mov r8, rdx
    r8 = v17661;

    // 0x1806708bd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v15638;

    // 0x1806708c7: mov r10, qword ptr [rbp - 8]
    r10 = v15977;

    // 0x1806708cb: or r8, r10
    r8 = v18203;

    // 0x1806708ce: imul rdi, r8
    rdi = v18184;

    // 0x1806708d2: add rdi, r13
    rdi = t215;

    // 0x1806708e6: imul rax, rcx
    rax = t216;

    // 0x1806708ed: imul rbx, rcx
    rbx = t217;

    // 0x1806708f1: add rax, rsi
    rax = v18244;

    // 0x1806708f4: sub rbx, rsi
    rbx = v18255;

    // 0x1806708f7: sub r14, rsi
    r14 = v18090;

    // 0x1806708fa: mov r9, rbx
    r9 = v18267;

    // 0x1806708fd: imul r9, r12
    r9 = v18283;

    // 0x180670901: mov r13, qword ptr [rbp - 0xb0]
    r13 = v12915;

    // 0x180670913: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16485;

    // 0x18067091a: lea rsi, [r14 + rdi]
    rsi = v18275;

    // 0x18067091e: sub rsi, r9
    rsi = t218;

    // 0x180670921: imul rsi, rdx
    rsi = v18319;

    // 0x180670925: lea rcx, [r9 + rsi]
    rcx = t219;

    // 0x180670929: add rax, rcx
    rax = t220;

    // 0x18067092c: sub rbx, rcx
    rbx = t221;

    // 0x18067092f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13504;

    // 0x180670936: mov r12, rdx
    r12 = v18349;

    // 0x18067094d: add r12, r14
    r12 = v18275;

    // 0x180670950: add rcx, r14
    rcx = v18275;

    // 0x180670953: sub r12, r9
    r12 = t222;

    // 0x180670956: sub rcx, r9
    rcx = t223;

    // 0x180670959: sub r12, rsi
    r12 = t224;

    // 0x18067095c: sub rcx, rsi
    rcx = t225;

    // 0x18067095f: mov r14, qword ptr [rbp - 0x38]
    r14 = v15663;

    // 0x180670963: imul r12, r14
    r12 = v18400;

    // 0x180670967: add rax, r12
    rax = t226;

    // 0x18067096a: sub rbx, r12
    rbx = t227;

    // 0x18067096d: sub rcx, r12
    rcx = t228;

    // 0x180670970: mov r13, qword ptr [rbp - 0x30]
    r13 = v15870;

    // 0x180670974: imul rbx, r13
    rbx = v18430;

    // 0x180670978: add rax, rbx
    rax = t229;

    // 0x18067097b: sub rcx, rbx
    rcx = t230;

    // 0x180670982: add rcx, rax
    rcx = v18452;

    // 0x180670985: mov rsi, qword ptr [rbp - 0x128]
    rsi = v12896;

    // 0x18067098c: mov r10, qword ptr [rbp - 0x48]
    r10 = v17699;

    // 0x1806709a2: mov r9, qword ptr [rbp - 0x98]
    r9 = v15437;

    // 0x1806709b7: mov rbx, qword ptr [rbp - 0x140]
    rbx = v11938;

    // 0x1806709be: or rbx, qword ptr [rbp - 0x148]
    rbx = v11851;

    // 0x1806709c5: mov r12, qword ptr [rbp - 0x118]
    r12 = v11272;

    // 0x1806709cc: mov rbx, qword ptr [rbp - 0x90]
    rbx = v16138;

    // 0x1806709d7: mov rdi, qword ptr [rbp - 0x70]
    rdi = v17072;

    // 0x1806709ed: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v18223;

    // 0x180670a0b: or r9, r8
    r9 = v18212;

    // 0x180670a0e: imul r9, rax
    r9 = v18494;

    // 0x180670a12: mov rax, r10
    rax = v18482;

    // 0x180670a22: add rax, r9
    rax = v18626;

    // 0x180670a2d: mov rax, qword ptr [rbp - 0xd8]
    rax = v11617;

    // 0x180670a34: mov rcx, rdx
    rcx = v18349;

    // 0x180670a37: sub rax, rdx
    rax = v18661;

    // 0x180670a3a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12609;

    // 0x180670a41: mov r10, qword ptr [rbp - 0x10]
    r10 = v15466;

    // 0x180670a45: or rdx, r10
    rdx = v18673;

    // 0x180670a4c: add rdx, rcx
    rdx = v18663;

    // 0x180670a59: mov rcx, qword ptr [rbp - 0x20]
    rcx = v17869;

    // 0x180670a61: sub rcx, rdx
    rcx = v18698;

    // 0x180670a64: imul rcx, qword ptr [rbp - 0x18]
    rcx = v18704;

    // 0x180670a69: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v12911;

    // 0x180670a70: sub rdi, rdx
    rdi = v18716;

    // 0x180670a76: imul rdi, r14
    rdi = v18726;

    // 0x180670a7a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v11547;

    // 0x180670a81: sub rsi, rdx
    rsi = v18738;

    // 0x180670a84: sub rax, rdx
    rax = v18700;

    // 0x180670a87: add rdx, rcx
    rdx = v18712;

    // 0x180670a9d: add rdx, rsi
    rdx = v18804;

    // 0x180670aa0: sub rax, rsi
    rax = v18796;

    // 0x180670aa3: mov r9, qword ptr [rbp - 8]
    r9 = v15977;

    // 0x180670aab: add rax, rdx
    rax = v18808;

    // 0x180670ac0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v12805;

    // 0x180670aca: imul rax, r13
    rax = v18853;

    // 0x180670ace: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v16046;

    // 0x180670af9: add rdx, rcx
    rdx = v18895;

    // 0x180670b56: add rax, rcx
    rax = v18979;

    // 0x180670b5e: sub rcx, rax
    rcx = v18975;

    // 0x180670b6b: add rdx, rcx
    rdx = v19001;

    // 0x180670b6e: imul rdx, r10
    rdx = v19003;

    // 0x180670b82: imul rsi, qword ptr [rbp - 0x40]
    rsi = v19025;

    // 0x180670b97: imul rdi, r13
    rdi = v19047;

    // 0x180670baf: add rax, qword ptr [rbp - 0x138]
    rax = v12786;

    // 0x180670bbf: add rax, r8
    rax = v19105;

    // 0x180670bd9: pop rbp
    rbp = v11520;

    // 0x18111221c: mov rbp, rsp
    rbp = v19152;

    // 0x18111221f: sub rsp, 0x2f0
    rsp = 0x7fff001feb40;

    // 0x181112226: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x18111222b: mov r10, qword ptr [r12 + 0x198]
    r10 = v18907;

    // 0x181112264: mov r14, qword ptr [r12 + 0x178]
    r14 = v2057;

    // 0x18111226c: add rdx, r14
    rdx = t231;

    // 0x181112276: sub rcx, rdx
    rcx = t232;

    // 0x181112283: add rax, rcx
    rax = t233;

    // 0x18111228a: mov r13, rsi
    r13 = v19218;

    // 0x181112297: mov rdi, r8
    rdi = v19174;

    // 0x18111229a: xor rdi, rsi
    rdi = t234;

    // 0x18111229d: imul rdi, rsi
    rdi = t235;

    // 0x1811122a1: mov rcx, rdi
    rcx = v19267;

    // 0x1811122a4: shr rcx, 0x3c
    rcx = t236;

    // 0x1811122a8: mov r9, rdi
    r9 = v19267;

    // 0x1811122ab: shr r9, 0x20
    r9 = t237;

    // 0x1811122af: shr r9, cl
    r9 = t238;

    // 0x1811122b2: add rax, rdx
    rax = v19222;

    // 0x1811122b5: xor r9, rdi
    r9 = t239;

    // 0x1811122b8: imul r9, rsi
    r9 = t240;

    // 0x1811122bc: mov rbx, r9
    rbx = v19311;

    // 0x1811122c9: mov r11, r8
    r11 = v19174;

    // 0x1811122cc: mov rsi, r8
    rsi = v19174;

    // 0x1811122cf: xor rsi, rdi
    rsi = t241;

    // 0x1811122d2: imul rsi, rdi
    rsi = t242;

    // 0x1811122d6: mov rcx, rsi
    rcx = v19330;

    // 0x1811122d9: shr rcx, 0x3c
    rcx = t243;

    // 0x1811122dd: mov rdx, rsi
    rdx = v19330;

    // 0x1811122e0: shr rdx, 0x20
    rdx = t244;

    // 0x1811122e4: shr rdx, cl
    rdx = t245;

    // 0x1811122e7: xor rdx, rsi
    rdx = t246;

    // 0x1811122f4: mov r9, r11
    r9 = v19319;

    // 0x1811122fb: xor r9, r8
    r9 = t247;

    // 0x1811122fe: imul r9, r8
    r9 = t248;

    // 0x181112302: mov rcx, r9
    rcx = v19388;

    // 0x181112305: shr rcx, 0x3c
    rcx = t249;

    // 0x181112309: mov rsi, r9
    rsi = v19388;

    // 0x18111230c: shr rsi, 0x20
    rsi = t250;

    // 0x181112310: shr rsi, cl
    rsi = t251;

    // 0x181112313: imul rdx, rdi
    rdx = t252;

    // 0x181112317: xor rsi, r9
    rsi = t253;

    // 0x18111231a: imul rsi, r8
    rsi = t254;

    // 0x181112328: mov r8, r11
    r8 = v19319;

    // 0x18111232b: xor r8, rdi
    r8 = t255;

    // 0x18111232e: imul r8, rdi
    r8 = t256;

    // 0x181112332: mov rcx, r8
    rcx = v19443;

    // 0x181112335: shr rcx, 0x3c
    rcx = t257;

    // 0x181112339: mov r9, r8
    r9 = v19443;

    // 0x18111233c: shr r9, 0x20
    r9 = t258;

    // 0x181112340: shr r9, cl
    r9 = t259;

    // 0x181112343: xor r9, r8
    r9 = t260;

    // 0x181112346: imul r9, rdi
    r9 = t261;

    // 0x181112357: mov r15, r10
    r15 = v19176;

    // 0x181112372: mov r8, rcx
    r8 = v19518;

    // 0x181112383: xor rdx, rbx
    rdx = t262;

    // 0x181112386: xor rsi, rbx
    rsi = t263;

    // 0x181112389: xor r9, rbx
    r9 = t264;

    // 0x18111239e: setne r10b
    r10 = t265;

    // 0x1811123a6: sete dil
    rdi = t266;

    // 0x1811123b7: xor rcx, rsi
    rcx = t267;

    // 0x1811123ba: setne r9b
    r9 = t268;

    // 0x1811123d2: xor rsi, rdx
    rsi = t269;

    // 0x1811123d5: setne r9b
    r9 = t270;

    // 0x1811123e2: or rsi, rcx
    rsi = t271;

    // 0x1811123e5: sete dl
    rdx = t272;

    // 0x1811123e8: and edi, edx
    rdi = t273;

    // 0x1811123fb: imul rcx, rdi
    rcx = t274;

    // 0x181112406: add rcx, qword ptr [r12 + 0x50]
    rcx = t275;

    // 0x181112412: mov rcx, qword ptr [r12]
    rcx = v18538;

    // 0x18111241d: mov rcx, qword ptr [r12 + 0x38]
    rcx = v18551;

    // 0x181112429: mov rcx, qword ptr [r12 + 0x78]
    rcx = v17689;

    // 0x181112441: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v10757;

    // 0x18111244d: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v18586;

    // 0x18111245c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x18111246b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v18642;

    // 0x18111247a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v4860;

    // 0x181112489: mov rcx, qword ptr [r12 + 0x170]
    rcx = v18830;

    // 0x1811124bf: mov rdx, r14
    rdx = v19220;

    // 0x1811124c2: and rdx, r9
    rdx = t276;

    // 0x1811124c5: lea rax, [r14 + 0x928]
    rax = t277;

    // 0x1811124cc: and rax, r9
    rax = t278;

    // 0x1811124cf: mov rcx, r14
    rcx = v19220;

    // 0x1811124d9: shr rcx, 0x2a
    rcx = t279;

    // 0x1811124e7: mov r8d, ecx
    r8 = t280;

    // 0x1811124ea: mov rdi, rcx
    rdi = v19928;

    // 0x1811124f4: adc r8d, 0
    r8 = t281;

    // 0x1811124f8: shl r8, 0x2a
    r8 = t282;

    // 0x1811124fc: or r8, rax
    r8 = t283;

    // 0x181112506: mov rax, r8
    rax = v19986;

    // 0x181112510: sub rax, r12
    rax = t284;

    // 0x181112525: lea rcx, [r14 + 0x934]
    rcx = t285;

    // 0x18111252c: and rcx, r9
    rcx = t286;

    // 0x181112532: mov edx, edi
    rdx = t287;

    // 0x181112534: adc edx, 0
    rdx = t288;

    // 0x181112537: shl rdx, 0x2a
    rdx = t289;

    // 0x18111253b: or rdx, rcx
    rdx = t290;

    // 0x18111254e: mov r11, rcx
    r11 = v20087;

    // 0x18111255b: mov rsi, rdi
    rsi = v20091;

    // 0x18111255e: mov rbx, rdi
    rbx = v20091;

    // 0x181112561: xor rsi, r8
    rsi = v20095;

    // 0x181112568: mov rcx, rsi
    rcx = v20108;

    // 0x18111256f: mov rdi, rsi
    rdi = v20108;

    // 0x181112586: mov r10, rbx
    r10 = v20099;

    // 0x181112589: xor r10, r9
    r10 = v20144;

    // 0x181112590: mov rcx, r10
    rcx = v20155;

    // 0x181112597: mov rsi, r10
    rsi = v20155;

    // 0x1811125b9: mov r9, rbx
    r9 = v20099;

    // 0x1811125c3: xor r9, r8
    r9 = v20206;

    // 0x1811125ca: mov rcx, r9
    rcx = v20228;

    // 0x1811125d1: mov r10, r9
    r10 = v20228;

    // 0x18111260c: mov r9, rbx
    r9 = v20099;

    // 0x18111260f: xor r9, r8
    r9 = v20300;

    // 0x181112616: mov rcx, r9
    rcx = v20311;

    // 0x18111261d: mov r10, r9
    r10 = v20311;

    // 0x181112645: sub r10, rdx
    r10 = t291;

    // 0x181112648: sub rdx, r12
    rdx = t292;

    // 0x1811126da: add r10, rdx
    r10 = v20377;

    // 0x18111271e: setne dl
    rdx = t293;

    // 0x181112723: mov esi, edx
    rsi = t294;

    // 0x181112725: adc sil, 0
    rsi = t295;

    // 0x18111272e: lea edi, [rsi + 3]
    rdi = t296;

    // 0x181112731: mov ecx, edi
    rcx = t296;

    // 0x181112733: sub cl, bl
    rcx = t297;

    // 0x181112735: add cl, 5
    rcx = t298;

    // 0x181112738: mov r8d, ecx
    r8 = t299;

    // 0x18111273b: shl cl, 3
    rcx = t300;

    // 0x18111273e: or cl, al
    rcx = t301;

    // 0x181112740: and r8b, 7
    r8 = t302;

    // 0x181112750: setb dl
    rdx = t303;

    // 0x181112753: or dl, al
    rdx = t303;

    // 0x181112760: seta bl
    rbx = t304;

    // 0x181112763: or bl, al
    rbx = t304;

    // 0x181112765: sub dl, bl
    rdx = t305;

    // 0x181112767: shl dl, 6
    rdx = t306;

    // 0x18111276a: and cl, 0x3f
    rcx = t307;

    // 0x18111276d: or cl, dl
    rcx = t308;

    // 0x18111279c: mov r15, r10
    r15 = v20668;

    // 0x1811127b7: mov rdi, rsi
    rdi = v21008;

    // 0x1811128c5: add r11, rdx
    r11 = v21442;

    // 0x1811128d2: mov rax, qword ptr [rbp - 0x70]
    rax = v19176;

    // 0x1811128e0: mov r8, rax
    r8 = v21489;

    // 0x18111297a: mov r8, rsi
    r8 = v21714;

    // 0x1811129f2: mov r14, r9
    r14 = v21876;

    // 0x181112a8f: mov r8, qword ptr [rbp - 0x100]
    r8 = v21539;

    // 0x181112aa3: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v21792;

    // 0x181112ad3: mov r15, r8
    r15 = v22112;

    // 0x181112ae5: mov rcx, qword ptr [rbp - 0x198]
    rcx = v21908;

    // 0x181112b2e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v20956;

    // 0x181112b7b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v21604;

    // 0x181112b82: mov r11, qword ptr [rbp - 0x118]
    r11 = v21876;

    // 0x181112c0f: mov rsi, qword ptr [rbp - 0x68]
    rsi = v20956;

    // 0x181112c24: mov r10, qword ptr [rbp - 0x40]
    r10 = v22629;

    // 0x181112c9a: mov rsi, qword ptr [rbp - 0x100]
    rsi = v21539;

    // 0x181112cd4: mov rsi, qword ptr [rbp - 0x118]
    rsi = v21876;

    // 0x181112dc3: shr r12d, 2
    r12 = 0xe6;

    // 0x181112dcf: mov r11, qword ptr [rbp - 0x100]
    r11 = v21539;

    // 0x181112de9: mov r13, r11
    r13 = v23380;

    // 0x181112dfe: adc r15w, r10w
    r15 = 0x6;

    // 0x181112e3b: mov r8, qword ptr [rbp - 0x40]
    r8 = v22725;

    // 0x181112efb: add r9d, 0xd6400000
    r9 = 0x982729bc;

    // 0x181112f10: imul rcx, qword ptr [rbp - 0x218]
    rcx = t309;

    // 0x181112f18: mov rax, qword ptr [rbp - 0x178]
    rax = v19220;

    // 0x181112f1f: add rax, rcx
    rax = t310;

    // 0x181112f22: mov rsi, rcx
    rsi = v23854;

    // 0x181112f29: mov rcx, rax
    rcx = v23860;

    // 0x181112f2c: movabs rbx, 0x3ffffffffff
    rbx = 0x3ffffffffff;

    // 0x181112f36: and rcx, rbx
    rcx = t311;

    // 0x181112f3e: add rax, rdi
    rax = t312;

    // 0x181112f41: and rax, rbx
    rax = t313;

    // 0x181112f44: mov rdx, rsi
    rdx = v23868;

    // 0x181112f47: shr rdx, 0x2a
    rdx = t314;

    // 0x181112f4b: add edx, dword ptr [rbp - 0xd0]
    rdx = t315;

    // 0x181112f5a: seta sil
    rsi = t316;

    // 0x181112f61: adc esi, edx
    rsi = t317;

    // 0x181112f63: shl rsi, 0x2a
    rsi = t318;

    // 0x181112f67: or rsi, rax
    rsi = t319;

    // 0x181112f6a: lea r8, [rbp - 0x1c0]
    r8 = 0x7fff001fec70;

    // 0x181112f71: mov rdx, r8
    rdx = v23975;

    // 0x181112f74: sub rdx, rsi
    rdx = t320;

    // 0x181112f77: lea r11, [rbp - 0x180]
    r11 = 0x7fff001fecb0;

    // 0x181112f7e: sub rsi, r11
    rsi = t321;

    // 0x181112f81: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v20615;

    // 0x181112f8c: add rdx, rsi
    rdx = v23989;

    // 0x181112f8f: mov r14, qword ptr [rbp - 0x170]
    r14 = v19254;

    // 0x181112f96: imul rdx, r14
    rdx = 0x0;

    // 0x181112f9a: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v20640;

    // 0x181112fa1: mov r10, qword ptr [rbp - 0x1b0]
    r10 = v20099;

    // 0x181112fbd: or rcx, rax
    rcx = v24023;

    // 0x181112fc0: mov rax, r8
    rax = v23975;

    // 0x181112fc3: sub rax, rcx
    rax = v24067;

    // 0x181112fc6: sub rcx, r11
    rcx = 0xffff8000ffe01350;

    // 0x181112fc9: imul rax, rdi
    rax = 0x0;

    // 0x1803d5c74: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5c79;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t329;
    *(uint8_t*)0x7fff001fee7e = t330;
    *(uint8_t*)0x7fff001fee7d = t331;
    *(uint8_t*)0x7fff001fee7c = t332;
    *(uint8_t*)0x7fff001fee7b = t333;
    *(uint8_t*)0x7fff001fee7a = t334;
    *(uint8_t*)0x7fff001fee79 = t335;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t343;
    *(uint8_t*)0x7fff001feebe = t344;
    *(uint8_t*)0x7fff001feebd = t345;
    *(uint8_t*)0x7fff001feebc = t346;
    *(uint8_t*)0x7fff001feebb = t347;
    *(uint8_t*)0x7fff001feeba = t348;
    *(uint8_t*)0x7fff001feeb9 = t349;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t350;
    *(uint8_t*)0x7fff001feec6 = t351;
    *(uint8_t*)0x7fff001feec5 = t352;
    *(uint8_t*)0x7fff001feec4 = t353;
    *(uint8_t*)0x7fff001feec3 = t354;
    *(uint8_t*)0x7fff001feec2 = t355;
    *(uint8_t*)0x7fff001feec1 = t356;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t357;
    *(uint8_t*)0x7fff001feee6 = t358;
    *(uint8_t*)0x7fff001feee5 = t359;
    *(uint8_t*)0x7fff001feee4 = t360;
    *(uint8_t*)0x7fff001feee3 = t361;
    *(uint8_t*)0x7fff001feee2 = t362;
    *(uint8_t*)0x7fff001feee1 = t363;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t364;
    *(uint8_t*)0x7fff001feefe = t365;
    *(uint8_t*)0x7fff001feefd = t366;
    *(uint8_t*)0x7fff001feefc = t367;
    *(uint8_t*)0x7fff001feefb = t368;
    *(uint8_t*)0x7fff001feefa = t369;
    *(uint8_t*)0x7fff001feef9 = t370;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t371;
    *(uint8_t*)0x7fff001fef0e = t372;
    *(uint8_t*)0x7fff001fef0d = t373;
    *(uint8_t*)0x7fff001fef0c = t374;
    *(uint8_t*)0x7fff001fef0b = t375;
    *(uint8_t*)0x7fff001fef0a = t376;
    *(uint8_t*)0x7fff001fef09 = t377;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t378;
    *(uint8_t*)0x7fff001fef36 = t379;
    *(uint8_t*)0x7fff001fef35 = t380;
    *(uint8_t*)0x7fff001fef34 = t381;
    *(uint8_t*)0x7fff001fef33 = t382;
    *(uint8_t*)0x7fff001fef32 = t383;
    *(uint8_t*)0x7fff001fef31 = t384;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t392;
    *(uint8_t*)0x7fff001fef7e = t393;
    *(uint8_t*)0x7fff001fef7d = t394;
    *(uint8_t*)0x7fff001fef7c = t395;
    *(uint8_t*)0x7fff001fef7b = t396;
    *(uint8_t*)0x7fff001fef7a = t397;
    *(uint8_t*)0x7fff001fef79 = t398;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t399;
    *(uint8_t*)0x7fff001fefbe = t400;
    *(uint8_t*)0x7fff001fefbd = t401;
    *(uint8_t*)0x7fff001fefbc = t402;
    *(uint8_t*)0x7fff001fefbb = t403;
    *(uint8_t*)0x7fff001fefba = t404;
    *(uint8_t*)0x7fff001fefb9 = t405;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d5c83: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ef44c5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ef44d3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180ef44e5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x180ef44fa: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x180d7d31b: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d7d335: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fede0 = v2816;

    // 0x180d7d45b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb0588a036b90ef1d;

    // 0x180d7d468: mov qword ptr [rsp + 0x50], rax
    *(uint64_t*)0x7fff001fee28 = v3176;

    // 0x180d7d47d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x206c71e6cfa7e822;

    // 0x180d7d488: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fedf8 = v3219;

    // 0x180d7d58a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x985ce299168eb49e;

    // 0x180d7d59d: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001fede8 = v3528;

    // 0x180d7d5f2: cmp r8, rax
    *(bytes<0>*)<sym> = 0xfd784e82616c8876;

    // 0x180d7d6fa: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4429f356bb9665df;

    // 0x180d7d72f: mov qword ptr [rsp], rdx
    *(uint64_t*)0x7fff001fedd8 = v4006;

    // 0x180d7d77a: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fedf0 = v4113;

    // 0x180d7d7ea: mov qword ptr [rsp + 0x48], r14
    *(uint8_t*)0x7fff001fee27 = t406;
    *(uint8_t*)0x7fff001fee26 = t407;
    *(uint8_t*)0x7fff001fee25 = t408;
    *(uint8_t*)0x7fff001fee24 = t409;
    *(uint8_t*)0x7fff001fee23 = t410;
    *(uint8_t*)0x7fff001fee22 = t411;
    *(uint8_t*)0x7fff001fee21 = t412;
    *(uint64_t*)0x7fff001fee20 = v4134;

    // 0x180d7d882: mov qword ptr [rsp + 0x30], rsi
    *(uint8_t*)0x7fff001fee0f = t413;
    *(uint8_t*)0x7fff001fee0e = t414;
    *(uint8_t*)0x7fff001fee0d = t415;
    *(uint8_t*)0x7fff001fee0c = t416;
    *(uint8_t*)0x7fff001fee0b = t417;
    *(uint8_t*)0x7fff001fee0a = t418;
    *(uint8_t*)0x7fff001fee09 = t419;
    *(uint64_t*)0x7fff001fee08 = v4388;

    // 0x180d7d8c6: mov qword ptr [rsp + 0x40], r12
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x180d7d8cf: mov qword ptr [rsp + 0x38], rdi
    *(uint64_t*)0x7fff001fee10 = v4516;

    // 0x180d7d9c6: mov qword ptr [rsp + 0x28], r13
    *(uint64_t*)0x7fff001fee00 = v4739;

    // 0x180d7d9ee: mov qword ptr [rax], r13
    *(uint64_t*)0x7fff001fee40 = v4795;

    // 0x180d7d9f1: mov qword ptr [rax + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t420;
    *(uint8_t*)0x7fff001feee6 = t421;
    *(uint8_t*)0x7fff001feee5 = t422;
    *(uint8_t*)0x7fff001feee4 = t423;
    *(uint8_t*)0x7fff001feee3 = t424;
    *(uint8_t*)0x7fff001feee2 = t425;
    *(uint8_t*)0x7fff001feee1 = t426;
    *(uint64_t*)0x7fff001feee0 = v4787;

    // 0x180d7da29: mov qword ptr [rax + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t427;
    *(uint8_t*)0x7fff001fef66 = t428;
    *(uint8_t*)0x7fff001fef65 = t429;
    *(uint8_t*)0x7fff001fef64 = t430;
    *(uint8_t*)0x7fff001fef63 = t431;
    *(uint8_t*)0x7fff001fef62 = t432;
    *(uint8_t*)0x7fff001fef61 = t433;
    *(uint64_t*)0x7fff001fef60 = v4860;

    // 0x180d7da4b: mov qword ptr [rax + 0x170], rbp
    *(uint64_t*)0x7fff001fefb0 = v4889;

    // 0x180d7da62: mov qword ptr [rax + 0x198], rbx
    *(uint64_t*)0x7fff001fefd8 = v4920;

    // 0x180d7da79: mov qword ptr [rax + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v4949;

    // 0x180d7da8d: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v4970;

    // 0x180d7daa7: mov qword ptr [r14 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v4999;

    // 0x18145d9e3: push rbp
    *(uint8_t*)0x7fff001fee37 = t434;
    *(uint8_t*)0x7fff001fee36 = t435;
    *(uint8_t*)0x7fff001fee35 = t436;
    *(uint8_t*)0x7fff001fee34 = t437;
    *(uint8_t*)0x7fff001fee33 = t438;
    *(uint8_t*)0x7fff001fee32 = t439;
    *(uint8_t*)0x7fff001fee31 = t440;
    *(uint64_t*)0x7fff001fee30 = v5094;

    // 0x18145d9f2: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5121;

    // 0x18145d9fe: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t441;
    *(uint8_t*)0x7fff001fedde = t442;
    *(uint8_t*)0x7fff001feddd = t443;
    *(uint8_t*)0x7fff001feddc = t444;
    *(uint8_t*)0x7fff001feddb = t445;
    *(uint8_t*)0x7fff001fedda = t446;
    *(uint8_t*)0x7fff001fedd9 = t447;
    *(uint64_t*)0x7fff001fedd8 = v5134;

    // 0x18145da23: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf0712ba3c2d64898;

    // 0x18145da2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5175;

    // 0x18145da49: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t448;
    *(uint8_t*)0x7fff001fedfe = t449;
    *(uint8_t*)0x7fff001fedfd = t450;
    *(uint8_t*)0x7fff001fedfc = t451;
    *(uint8_t*)0x7fff001fedfb = t452;
    *(uint8_t*)0x7fff001fedfa = t453;
    *(uint8_t*)0x7fff001fedf9 = t454;
    *(uint64_t*)0x7fff001fedf8 = v5196;

    // 0x18145da5e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t455;
    *(uint8_t*)0x7fff001fee1e = t456;
    *(uint8_t*)0x7fff001fee1d = t457;
    *(uint8_t*)0x7fff001fee1c = t458;
    *(uint8_t*)0x7fff001fee1b = t459;
    *(uint8_t*)0x7fff001fee1a = t460;
    *(uint8_t*)0x7fff001fee19 = t461;
    *(uint64_t*)0x7fff001fee18 = v5225;

    // 0x18145da62: cmp rcx, rsi
    *(bytes<0>*)<sym> = t462;

    // 0x18145da65: mov edx, edi
    *(bytes<0>*)<sym> = t463;

    // 0x18145da67: adc edx, 0
    *(bytes<0>*)<sym> = t464;

    // 0x18145da82: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v5289;

    // 0x18145da95: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t465;
    *(uint8_t*)0x7fff001fed26 = t466;
    *(uint8_t*)0x7fff001fed25 = t467;
    *(uint8_t*)0x7fff001fed24 = t468;
    *(uint8_t*)0x7fff001fed23 = t469;
    *(uint8_t*)0x7fff001fed22 = t470;
    *(uint8_t*)0x7fff001fed21 = t471;
    *(uint64_t*)0x7fff001fed20 = v5317;

    // 0x18145daab: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t472;
    *(uint8_t*)0x7fff001fed1e = t473;
    *(uint8_t*)0x7fff001fed1d = t474;
    *(uint8_t*)0x7fff001fed1c = t475;
    *(uint8_t*)0x7fff001fed1b = t476;
    *(uint8_t*)0x7fff001fed1a = t477;
    *(uint8_t*)0x7fff001fed19 = t478;
    *(uint64_t*)0x7fff001fed18 = v5342;

    // 0x18145daba: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t479;
    *(uint8_t*)0x7fff001fed16 = t480;
    *(uint8_t*)0x7fff001fed15 = t481;
    *(uint8_t*)0x7fff001fed14 = t482;
    *(uint8_t*)0x7fff001fed13 = t483;
    *(uint8_t*)0x7fff001fed12 = t484;
    *(uint8_t*)0x7fff001fed11 = t485;
    *(uint64_t*)0x7fff001fed10 = v5355;

    // 0x18145dac9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t486;
    *(uint8_t*)0x7fff001fed0e = t487;
    *(uint8_t*)0x7fff001fed0d = t488;
    *(uint8_t*)0x7fff001fed0c = t489;
    *(uint8_t*)0x7fff001fed0b = t490;
    *(uint8_t*)0x7fff001fed0a = t491;
    *(uint8_t*)0x7fff001fed09 = t492;
    *(uint64_t*)0x7fff001fed08 = v5368;

    // 0x18145dad8: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v5381;

    // 0x18145dbda: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5147;

    // 0x18145dbee: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t493;
    *(uint8_t*)0x7fff001fee06 = t494;
    *(uint8_t*)0x7fff001fee05 = t495;
    *(uint8_t*)0x7fff001fee04 = t496;
    *(uint8_t*)0x7fff001fee03 = t497;
    *(uint8_t*)0x7fff001fee02 = t498;
    *(uint8_t*)0x7fff001fee01 = t499;
    *(uint64_t*)0x7fff001fee00 = v5190;

    // 0x18145dbf2: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t500;
    *(uint8_t*)0x7fff001fedc6 = t501;
    *(uint8_t*)0x7fff001fedc5 = t502;
    *(uint8_t*)0x7fff001fedc4 = t503;
    *(uint8_t*)0x7fff001fedc3 = t504;
    *(uint8_t*)0x7fff001fedc2 = t505;
    *(uint8_t*)0x7fff001fedc1 = t506;
    *(uint64_t*)0x7fff001fedc0 = v5681;

    // 0x18145dc11: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5732;

    // 0x18145dc25: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5754;

    // 0x18145dc2f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v5774;

    // 0x18145dc44: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18145dc4d: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5812;

    // 0x18145dc7f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5946;

    // 0x18145dc9f: cmp rax, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t507;

    // 0x18145dca7: adc ebx, 0
    *(bytes<0>*)<sym> = t508;

    // 0x18145ddb1: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6291;

    // 0x18145ddbe: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6315;

    // 0x18145ddc9: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6335;

    // 0x18145ddd8: cmp r8, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18145dde1: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18145dde7: cmp rdx, r8
    *(bytes<0>*)<sym> = v6363;

    // 0x18145de20: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6506;

    // 0x18145de4a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6569;

    // 0x18145de51: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v5018;

    // 0x18145de79: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145de89: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6644;

    // 0x18145decb: mov qword ptr [rbp - 0x88], r14
    *(uint64_t*)0x7fff001feda8 = v6738;

    // 0x18145df31: cmp r9, rdi
    *(bytes<0>*)<sym> = v6694;

    // 0x18145df5c: cmp r14, rdi
    *(bytes<0>*)<sym> = v6812;

    // 0x18145df62: cmp rbx, r14
    *(bytes<0>*)<sym> = v6819;

    // 0x18145df73: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v7005;

    // 0x18145df93: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v6997;

    // 0x18145dfa0: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v7055;

    // 0x18145dfb5: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v7086;

    // 0x18145dfc3: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v7027;

    // 0x18145dfca: cmp r13, rsi
    *(bytes<0>*)<sym> = v6997;

    // 0x18145dfd1: mov dword ptr [rbp - 0xa4], edi
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x18145dfd7: cmp rdx, rsi
    *(bytes<0>*)<sym> = v7062;

    // 0x18145dfde: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v7163;

    // 0x18145e0f3: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7526;

    // 0x18145e132: cmp eax, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145e243: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v7674;

    // 0x18145e253: cmp rdx, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v7932;

    // 0x18145e272: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7983;

    // 0x18145e279: cmp rdx, qword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = v7983;

    // 0x18145e284: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v8011;

    // 0x18145e306: cmp rdi, qword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t509;

    // 0x18145e30e: adc r8d, 0
    *(bytes<0>*)<sym> = t510;

    // 0x18145e3ed: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8486;

    // 0x18145e3fe: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v8346;

    // 0x18145e470: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v8644;

    // 0x18145e483: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8678;

    // 0x18145e495: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8697;

    // 0x18145e4b1: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v8738;

    // 0x18145e4bb: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v8763;

    // 0x18145e4c5: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8778;

    // 0x18145e5a0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v9026;

    // 0x18145e5f0: cmp r12, rax
    *(bytes<0>*)<sym> = 0xbbf2c3f6615d44bc;

    // 0x18145e640: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v9206;

    // 0x18145e681: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v9188;

    // 0x18145e68b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9325;

    // 0x18145e69e: cmp rax, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x18145e6b6: cmp r8, rax
    *(bytes<0>*)<sym> = v9348;

    // 0x18145e6d5: cmp qword ptr [rbp - 0xd0], 0
    *(bytes<0>*)<sym> = v8644;

    // 0x18145e6e6: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9460;

    // 0x18145e71b: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145e721: cmp r9, rsi
    *(bytes<0>*)<sym> = v9531;

    // 0x18145e754: cmp r8, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145e768: cmp r8, rax
    *(bytes<0>*)<sym> = v9348;

    // 0x18145e787: cmp r9, rsi
    *(bytes<0>*)<sym> = v9531;

    // 0x18145e7c4: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9853;

    // 0x18145e820: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145e829: cmp r8, r9
    *(bytes<0>*)<sym> = v9934;

    // 0x18145e837: mov qword ptr [rax], r9
    *(uint64_t*)0x7fff001fee40 = v10007;

    // 0x18145e83a: mov qword ptr [rax + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t511;
    *(uint8_t*)0x7fff001fee7e = t512;
    *(uint8_t*)0x7fff001fee7d = t513;
    *(uint8_t*)0x7fff001fee7c = t514;
    *(uint8_t*)0x7fff001fee7b = t515;
    *(uint8_t*)0x7fff001fee7a = t516;
    *(uint8_t*)0x7fff001fee79 = t517;
    *(uint64_t*)0x7fff001fee78 = v9875;

    // 0x18145e8b8: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145e8c1: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145e8fc: mov qword ptr [rax + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t518;
    *(uint8_t*)0x7fff001feebe = t519;
    *(uint8_t*)0x7fff001feebd = t520;
    *(uint8_t*)0x7fff001feebc = t521;
    *(uint8_t*)0x7fff001feebb = t522;
    *(uint8_t*)0x7fff001feeba = t523;
    *(uint8_t*)0x7fff001feeb9 = t524;
    *(uint64_t*)0x7fff001feeb8 = v10287;

    // 0x18145e922: cmp rcx, qword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = v10330;

    // 0x18145e98c: cmp rdi, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x18145e9a2: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v10487;

    // 0x18145e9de: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v10396;

    // 0x18145e9ff: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t525;
    *(uint8_t*)0x7fff001feec6 = t526;
    *(uint8_t*)0x7fff001feec5 = t527;
    *(uint8_t*)0x7fff001feec4 = t528;
    *(uint8_t*)0x7fff001feec3 = t529;
    *(uint8_t*)0x7fff001feec2 = t530;
    *(uint8_t*)0x7fff001feec1 = t531;
    *(uint64_t*)0x7fff001feec0 = v10658;

    // 0x18145ea42: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v10719;

    // 0x18145ea6c: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t532;
    *(uint8_t*)0x7fff001feee6 = t533;
    *(uint8_t*)0x7fff001feee5 = t534;
    *(uint8_t*)0x7fff001feee4 = t535;
    *(uint8_t*)0x7fff001feee3 = t536;
    *(uint8_t*)0x7fff001feee2 = t537;
    *(uint8_t*)0x7fff001feee1 = t538;
    *(uint64_t*)0x7fff001feee0 = v10757;

    // 0x18145ea9e: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v10814;

    // 0x18145eb31: mov qword ptr [r15 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t539;
    *(uint8_t*)0x7fff001fef0e = t540;
    *(uint8_t*)0x7fff001fef0d = t541;
    *(uint8_t*)0x7fff001fef0c = t542;
    *(uint8_t*)0x7fff001fef0b = t543;
    *(uint8_t*)0x7fff001fef0a = t544;
    *(uint8_t*)0x7fff001fef09 = t545;
    *(uint64_t*)0x7fff001fef08 = v11059;

    // 0x18145ebab: mov qword ptr [r15 + 0x170], r13
    *(uint64_t*)0x7fff001fefb0 = v11253;

    // 0x18145ec12: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v11362;

    // 0x18145ec27: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v11383;

    // 0x18066f449: push rbp
    *(uint8_t*)0x7fff001fee37 = t546;
    *(uint8_t*)0x7fff001fee36 = t547;
    *(uint8_t*)0x7fff001fee35 = t548;
    *(uint8_t*)0x7fff001fee34 = t549;
    *(uint8_t*)0x7fff001fee33 = t550;
    *(uint8_t*)0x7fff001fee32 = t551;
    *(uint8_t*)0x7fff001fee31 = t552;
    *(uint64_t*)0x7fff001fee30 = v11520;

    // 0x18066f45c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11547;

    // 0x18066f48a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t553;
    *(uint8_t*)0x7fff001fee1e = t554;
    *(uint8_t*)0x7fff001fee1d = t555;
    *(uint8_t*)0x7fff001fee1c = t556;
    *(uint8_t*)0x7fff001fee1b = t557;
    *(uint8_t*)0x7fff001fee1a = t558;
    *(uint8_t*)0x7fff001fee19 = t559;
    *(uint64_t*)0x7fff001fee18 = v11575;

    // 0x18066f48e: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t560;
    *(uint8_t*)0x7fff001fedee = t561;
    *(uint8_t*)0x7fff001feded = t562;
    *(uint8_t*)0x7fff001fedec = t563;
    *(uint8_t*)0x7fff001fedeb = t564;
    *(uint8_t*)0x7fff001fedea = t565;
    *(uint8_t*)0x7fff001fede9 = t566;
    *(uint64_t*)0x7fff001fede8 = v11560;

    // 0x18066f4a6: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v11617;

    // 0x18066f559: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v11755;

    // 0x18066f572: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v11851;

    // 0x18066f5bb: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v11938;

    // 0x18066f5ee: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v11998;

    // 0x18066f667: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v12023;

    // 0x18066f680: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12181;

    // 0x18066f6c3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v12261;

    // 0x18066f6d5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12293;

    // 0x18066f741: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v11638;

    // 0x18066f774: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v12406;

    // 0x18066f7db: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v12609;

    // 0x18066f7e5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v12627;

    // 0x18066f7f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5826062e6c290268;

    // 0x18066f802: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v12666;

    // 0x18066f838: test rax, rax
    *(bytes<0>*)<sym> = v12515;

    // 0x18066f840: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v12762;

    // 0x18066f857: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v12786;

    // 0x18066f862: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v12805;

    // 0x18066f86e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t567;
    *(uint8_t*)0x7fff001fedc6 = t568;
    *(uint8_t*)0x7fff001fedc5 = t569;
    *(uint8_t*)0x7fff001fedc4 = t570;
    *(uint8_t*)0x7fff001fedc3 = t571;
    *(uint8_t*)0x7fff001fedc2 = t572;
    *(uint8_t*)0x7fff001fedc1 = t573;
    *(uint64_t*)0x7fff001fedc0 = v12818;

    // 0x18066f877: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t574;
    *(uint8_t*)0x7fff001fed2e = t575;
    *(uint8_t*)0x7fff001fed2d = t576;
    *(uint8_t*)0x7fff001fed2c = t577;
    *(uint8_t*)0x7fff001fed2b = t578;
    *(uint8_t*)0x7fff001fed2a = t579;
    *(uint8_t*)0x7fff001fed29 = t580;
    *(uint64_t*)0x7fff001fed28 = v12831;

    // 0x18066f886: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t581;
    *(uint8_t*)0x7fff001fed26 = t582;
    *(uint8_t*)0x7fff001fed25 = t583;
    *(uint8_t*)0x7fff001fed24 = t584;
    *(uint8_t*)0x7fff001fed23 = t585;
    *(uint8_t*)0x7fff001fed22 = t586;
    *(uint8_t*)0x7fff001fed21 = t587;
    *(uint64_t*)0x7fff001fed20 = v12844;

    // 0x18066f895: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t588;
    *(uint8_t*)0x7fff001fed6e = t589;
    *(uint8_t*)0x7fff001fed6d = t590;
    *(uint8_t*)0x7fff001fed6c = t591;
    *(uint8_t*)0x7fff001fed6b = t592;
    *(uint8_t*)0x7fff001fed6a = t593;
    *(uint8_t*)0x7fff001fed69 = t594;
    *(uint64_t*)0x7fff001fed68 = v12857;

    // 0x18066f8a4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12870;

    // 0x18066f8b0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t595;
    *(uint8_t*)0x7fff001fed16 = t596;
    *(uint8_t*)0x7fff001fed15 = t597;
    *(uint8_t*)0x7fff001fed14 = t598;
    *(uint8_t*)0x7fff001fed13 = t599;
    *(uint8_t*)0x7fff001fed12 = t600;
    *(uint8_t*)0x7fff001fed11 = t601;
    *(uint64_t*)0x7fff001fed10 = v12883;

    // 0x18066f8bf: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v12896;

    // 0x18066fa32: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18066fa39: cmp r8, rdi
    *(bytes<0>*)<sym> = v13287;

    // 0x18066fa7e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13447;

    // 0x18066fad9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xff;
    *(uint8_t*)0x7fff001fed86 = 0xaa;
    *(uint8_t*)0x7fff001fed85 = 0xc7;
    *(uint8_t*)0x7fff001fed84 = 0xc0;
    *(uint8_t*)0x7fff001fed83 = 0xe1;
    *(uint8_t*)0x7fff001fed82 = 0x8a;
    *(uint8_t*)0x7fff001fed81 = 0x1c;
    *(uint64_t*)0x7fff001fed80 = v12915;

    // 0x18066fb0a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v13610;

    // 0x18066fb1b: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v13630;

    // 0x18066fb35: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t602;
    *(uint8_t*)0x7fff001fee26 = t603;
    *(uint8_t*)0x7fff001fee25 = t604;
    *(uint8_t*)0x7fff001fee24 = t605;
    *(uint8_t*)0x7fff001fee23 = t606;
    *(uint8_t*)0x7fff001fee22 = t607;
    *(uint8_t*)0x7fff001fee21 = t608;
    *(uint64_t*)0x7fff001fee20 = v13668;

    // 0x18066fb39: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13504;

    // 0x18066fb58: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18066fb68: mov qword ptr [rax + rcx], rdi
    *(uint64_t*)0x7fff001fecd0 = v13504;

    // 0x18066fb76: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v13750;

    // 0x18066fb7a: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v11272;

    // 0x18066fb8e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13783;

    // 0x18066fbac: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v13803;

    // 0x18066fbd6: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v13886;

    // 0x18066fbea: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v12911;

    // 0x18066fc2d: cmp rcx, rdx
    *(bytes<0>*)<sym> = v13878;

    // 0x18066fc6f: cmp r14, rdx
    *(bytes<0>*)<sym> = v14113;

    // 0x18066fc9f: cmp rdx, rdi
    *(bytes<0>*)<sym> = v14175;

    // 0x18066fcc8: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v14240;

    // 0x18066fcd5: cmp rdx, r10
    *(bytes<0>*)<sym> = v14240;

    // 0x18066fce3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14290;

    // 0x18066fcf1: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14310;

    // 0x18066fd03: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v14338;

    // 0x18066fd0f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14358;

    // 0x18066fd13: cmp rdi, r10
    *(bytes<0>*)<sym> = v14338;

    // 0x18066fd19: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v14384;

    // 0x18066fe70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t609;
    *(uint8_t*)0x7fff001fee0e = t610;
    *(uint8_t*)0x7fff001fee0d = t611;
    *(uint8_t*)0x7fff001fee0c = t612;
    *(uint8_t*)0x7fff001fee0b = t613;
    *(uint8_t*)0x7fff001fee0a = t614;
    *(uint8_t*)0x7fff001fee09 = t615;
    *(uint64_t*)0x7fff001fee08 = v14812;

    // 0x18066fee8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t616;
    *(uint8_t*)0x7fff001fedae = t617;
    *(uint8_t*)0x7fff001fedad = t618;
    *(uint8_t*)0x7fff001fedac = t619;
    *(uint8_t*)0x7fff001fedab = t620;
    *(uint8_t*)0x7fff001fedaa = t621;
    *(uint8_t*)0x7fff001feda9 = t622;
    *(uint64_t*)0x7fff001feda8 = v14953;

    // 0x18066ff3a: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v12261;

    // 0x18067003e: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v15105;

    // 0x180670047: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v15357;

    // 0x18067008e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v15437;

    // 0x1806700a5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v15466;

    // 0x180670139: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15638;

    // 0x180670144: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v15663;

    // 0x18067014b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v15676;

    // 0x1806701ed: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v15870;

    // 0x180670237: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x653b514e5bd5772b;

    // 0x18067024b: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15977;

    // 0x18067027b: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x53;
    *(uint8_t*)0x7fff001fed8e = 0x55;
    *(uint8_t*)0x7fff001fed8d = 0xf7;
    *(uint8_t*)0x7fff001fed8c = 0xd8;
    *(uint8_t*)0x7fff001fed8b = 0x22;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0xe8;
    *(uint64_t*)0x7fff001fed88 = v16046;

    // 0x1806702bc: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v16138;

    // 0x1806702d5: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v16168;

    // 0x1806702f1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t623;
    *(uint8_t*)0x7fff001fedbe = t624;
    *(uint8_t*)0x7fff001fedbd = t625;
    *(uint8_t*)0x7fff001fedbc = t626;
    *(uint8_t*)0x7fff001fedbb = t627;
    *(uint8_t*)0x7fff001fedba = t628;
    *(uint8_t*)0x7fff001fedb9 = t629;
    *(uint64_t*)0x7fff001fedb8 = v16194;

    // 0x1806702fc: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v16211;

    // 0x180670353: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180670359: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x159f540f;

    // 0x180670396: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806703a0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x3686152;

    // 0x1806703b8: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v16485;

    // 0x180670484: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067048b: cmp rdx, r10
    *(bytes<0>*)<sym> = v16737;

    // 0x1806704d3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1806704d9: cmp rcx, r13
    *(bytes<0>*)<sym> = v16828;

    // 0x180670542: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t630;
    *(uint8_t*)0x7fff001fedc6 = t631;
    *(uint8_t*)0x7fff001fedc5 = t632;
    *(uint8_t*)0x7fff001fedc4 = t633;
    *(uint8_t*)0x7fff001fedc3 = t634;
    *(uint8_t*)0x7fff001fedc2 = t635;
    *(uint8_t*)0x7fff001fedc1 = t636;
    *(uint64_t*)0x7fff001fedc0 = v17072;

    // 0x1806705c4: lea r12d, [rdx + rax]
    *(bytes<0>*)<sym> = t637;

    // 0x1806705c8: and r12d, r15d
    *(bytes<0>*)<sym> = t638;

    // 0x1806705e4: cmp esi, r12d
    *(bytes<0>*)<sym> = t639;

    // 0x1806705ea: add r10d, edx
    *(bytes<0>*)<sym> = t640;

    // 0x1806705f0: and r15d, edi
    *(bytes<0>*)<sym> = t641;

    // 0x180670605: cmp r13d, r15d
    *(bytes<0>*)<sym> = t642;

    // 0x180670621: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t643;

    // 0x180670641: movzx eax, dl
    *(bytes<0>*)<sym> = t644;
    *(bytes<0>*)<sym> = t645;

    // 0x18067066d: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v17335;

    // 0x1806706a9: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806706b2: cmp rdi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x180670725: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x77;
    *(uint8_t*)0x7fff001fedee = 0x28;
    *(uint8_t*)0x7fff001feded = 0x98;
    *(uint8_t*)0x7fff001fedec = 0x54;
    *(uint64_t*)0x7fff001fede8 = v17699;

    // 0x1806707a9: cmp r8, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v17815;

    // 0x1806707ee: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v17869;

    // 0x1806708d5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t646;
    *(uint8_t*)0x7fff001fed6e = t647;
    *(uint8_t*)0x7fff001fed6d = t648;
    *(uint8_t*)0x7fff001fed6c = t649;
    *(uint8_t*)0x7fff001fed6b = t650;
    *(uint8_t*)0x7fff001fed6a = t651;
    *(uint8_t*)0x7fff001fed69 = t652;
    *(uint64_t*)0x7fff001fed68 = v18223;

    // 0x1806709d3: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = 0x77;
    *(uint8_t*)0x7fff001fee46 = 0x8;
    *(uint8_t*)0x7fff001fee45 = 0xd3;
    *(uint8_t*)0x7fff001fee44 = 0x20;
    *(uint8_t*)0x7fff001fee43 = 0x6b;
    *(uint8_t*)0x7fff001fee42 = 0xd4;
    *(uint8_t*)0x7fff001fee41 = 0xe4;
    *(uint64_t*)0x7fff001fee40 = v18538;

    // 0x1806709db: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t653;
    *(uint8_t*)0x7fff001fee7e = t654;
    *(uint8_t*)0x7fff001fee7d = t655;
    *(uint8_t*)0x7fff001fee7c = t656;
    *(uint8_t*)0x7fff001fee7b = t657;
    *(uint8_t*)0x7fff001fee7a = t658;
    *(uint8_t*)0x7fff001fee79 = t659;
    *(uint64_t*)0x7fff001fee78 = v18551;

    // 0x1806709e0: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t660;
    *(uint8_t*)0x7fff001feebe = t661;
    *(uint8_t*)0x7fff001feebd = t662;
    *(uint8_t*)0x7fff001feebc = t663;
    *(uint8_t*)0x7fff001feebb = t664;
    *(uint8_t*)0x7fff001feeba = t665;
    *(uint8_t*)0x7fff001feeb9 = t666;
    *(uint64_t*)0x7fff001feeb8 = v17689;

    // 0x1806709e5: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t667;
    *(uint8_t*)0x7fff001feec6 = t668;
    *(uint8_t*)0x7fff001feec5 = t669;
    *(uint8_t*)0x7fff001feec4 = t670;
    *(uint8_t*)0x7fff001feec3 = t671;
    *(uint8_t*)0x7fff001feec2 = t672;
    *(uint8_t*)0x7fff001feec1 = t673;
    *(uint64_t*)0x7fff001feec0 = v18061;

    // 0x1806709f4: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t674;
    *(uint8_t*)0x7fff001feefe = t675;
    *(uint8_t*)0x7fff001feefd = t676;
    *(uint8_t*)0x7fff001feefc = t677;
    *(uint8_t*)0x7fff001feefb = t678;
    *(uint8_t*)0x7fff001feefa = t679;
    *(uint8_t*)0x7fff001feef9 = t680;
    *(uint64_t*)0x7fff001feef8 = v18586;

    // 0x1806709fc: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t681;
    *(uint8_t*)0x7fff001fef0e = t682;
    *(uint8_t*)0x7fff001fef0d = t683;
    *(uint8_t*)0x7fff001fef0c = t684;
    *(uint8_t*)0x7fff001fef0b = t685;
    *(uint8_t*)0x7fff001fef0a = t686;
    *(uint8_t*)0x7fff001fef09 = t687;
    *(uint64_t*)0x7fff001fef08 = v18472;

    // 0x180670a25: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v18642;

    // 0x180670aae: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18830;

    // 0x180670afc: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x9f;
    *(uint8_t*)0x7fff001fefde = 0x7c;
    *(uint8_t*)0x7fff001fefdd = 0x32;
    *(uint8_t*)0x7fff001fefdc = 0xc4;
    *(uint8_t*)0x7fff001fefdb = 0x5b;
    *(uint8_t*)0x7fff001fefda = 0x12;
    *(uint8_t*)0x7fff001fefd9 = 0xc0;
    *(uint64_t*)0x7fff001fefd8 = v18907;

    // 0x180670b0e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa7;
    *(uint8_t*)0x7fff001fefe6 = 0xf;
    *(uint8_t*)0x7fff001fefe5 = 0xc0;
    *(uint8_t*)0x7fff001fefe4 = 0xe3;
    *(uint8_t*)0x7fff001fefe3 = 0xf3;
    *(uint8_t*)0x7fff001fefe2 = 0x6d;
    *(uint8_t*)0x7fff001fefe1 = 0x9;
    *(uint64_t*)0x7fff001fefe0 = v18926;

    // 0x180670b20: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x39;
    *(uint8_t*)0x7fff001fefee = 0x54;
    *(uint8_t*)0x7fff001fefed = 0x15;
    *(uint8_t*)0x7fff001fefec = 0x31;
    *(uint8_t*)0x7fff001fefeb = 0x87;
    *(uint8_t*)0x7fff001fefea = 0x72;
    *(uint8_t*)0x7fff001fefe9 = 0x9d;
    *(uint64_t*)0x7fff001fefe8 = v18939;

    // 0x180670b35: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xd6;
    *(uint8_t*)0x7fff001feff6 = 0x9;
    *(uint8_t*)0x7fff001feff5 = 0xe2;
    *(uint8_t*)0x7fff001feff4 = 0x56;
    *(uint8_t*)0x7fff001feff3 = 0x13;
    *(uint8_t*)0x7fff001feff2 = 0x90;
    *(uint8_t*)0x7fff001feff1 = 0xa2;
    *(uint64_t*)0x7fff001feff0 = v18954;

    // 0x18111221b: push rbp
    *(uint8_t*)0x7fff001fee37 = t688;
    *(uint8_t*)0x7fff001fee36 = t689;
    *(uint8_t*)0x7fff001fee35 = t690;
    *(uint8_t*)0x7fff001fee34 = t691;
    *(uint8_t*)0x7fff001fee33 = t692;
    *(uint8_t*)0x7fff001fee32 = t693;
    *(uint8_t*)0x7fff001fee31 = t694;
    *(uint64_t*)0x7fff001fee30 = v19147;

    // 0x18111224a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf849596868fe290f;

    // 0x18111225d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf849596868fe2910;

    // 0x1811122f7: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t695;
    *(uint8_t*)0x7fff001fee0e = t696;
    *(uint8_t*)0x7fff001fee0d = t697;
    *(uint8_t*)0x7fff001fee0c = t698;
    *(uint8_t*)0x7fff001fee0b = t699;
    *(uint8_t*)0x7fff001fee0a = t700;
    *(uint8_t*)0x7fff001fee09 = t701;
    *(uint64_t*)0x7fff001fee08 = v19319;

    // 0x18111235a: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x9f;
    *(uint8_t*)0x7fff001fedc6 = 0x7c;
    *(uint8_t*)0x7fff001fedc5 = 0x32;
    *(uint8_t*)0x7fff001fedc4 = 0xc4;
    *(uint8_t*)0x7fff001fedc3 = 0x5b;
    *(uint8_t*)0x7fff001fedc2 = 0x12;
    *(uint8_t*)0x7fff001fedc1 = 0xc0;
    *(uint64_t*)0x7fff001fedc0 = v19176;

    // 0x18111235e: mov qword ptr [rbp - 0x2e8], rdi
    *(uint8_t*)0x7fff001feb4f = 0x56;
    *(uint8_t*)0x7fff001feb4e = 0xfd;
    *(uint8_t*)0x7fff001feb4d = 0x4;
    *(uint8_t*)0x7fff001feb4c = 0xae;
    *(uint8_t*)0x7fff001feb4b = 0xe0;
    *(uint8_t*)0x7fff001feb4a = 0x4a;
    *(uint8_t*)0x7fff001feb49 = 0x5d;
    *(uint64_t*)0x7fff001feb48 = v19485;

    // 0x181112375: mov qword ptr [rbp - 0x2e0], rcx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v19518;

    // 0x18111237c: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = t702;
    *(uint8_t*)0x7fff001fed96 = t703;
    *(uint8_t*)0x7fff001fed95 = t704;
    *(uint8_t*)0x7fff001fed94 = t705;
    *(uint8_t*)0x7fff001fed93 = t706;
    *(uint8_t*)0x7fff001fed92 = t707;
    *(uint8_t*)0x7fff001fed91 = t708;
    *(uint64_t*)0x7fff001fed90 = v19315;

    // 0x18111239b: cmp r9, rcx
    *(bytes<0>*)<sym> = t709;

    // 0x1811123a2: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19595;

    // 0x1811123be: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v19626;

    // 0x1811123d9: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19655;

    // 0x1811123e8: and edi, edx
    *(bytes<0>*)<sym> = t710;

    // 0x1811123ea: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = t711;
    *(uint8_t*)0x7fff001fec3e = t712;
    *(uint8_t*)0x7fff001fec3d = t713;
    *(uint8_t*)0x7fff001fec3c = t714;
    *(uint8_t*)0x7fff001fec3b = t715;
    *(uint8_t*)0x7fff001fec3a = t716;
    *(uint8_t*)0x7fff001fec39 = t717;
    *(uint64_t*)0x7fff001fec38 = v19685;

    // 0x1811123ff: mov qword ptr [rbp - 0x208], r12
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x7f;
    *(uint8_t*)0x7fff001fec2c = 0xff;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x1f;
    *(uint8_t*)0x7fff001fec29 = 0xee;
    *(uint64_t*)0x7fff001fec28 = v18536;

    // 0x18111240b: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = t718;
    *(uint8_t*)0x7fff001feb46 = t719;
    *(uint8_t*)0x7fff001feb45 = t720;
    *(uint8_t*)0x7fff001feb44 = t721;
    *(uint8_t*)0x7fff001feb43 = t722;
    *(uint8_t*)0x7fff001feb42 = t723;
    *(uint8_t*)0x7fff001feb41 = t724;
    *(uint64_t*)0x7fff001feb40 = v19720;

    // 0x181112416: mov qword ptr [rbp - 0x220], rcx
    *(uint8_t*)0x7fff001fec17 = 0x77;
    *(uint8_t*)0x7fff001fec16 = 0x8;
    *(uint8_t*)0x7fff001fec15 = 0xd3;
    *(uint8_t*)0x7fff001fec14 = 0x20;
    *(uint8_t*)0x7fff001fec13 = 0x6b;
    *(uint8_t*)0x7fff001fec12 = 0xd4;
    *(uint8_t*)0x7fff001fec11 = 0xe4;
    *(uint64_t*)0x7fff001fec10 = v19739;

    // 0x181112422: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t725;
    *(uint8_t*)0x7fff001fed06 = t726;
    *(uint8_t*)0x7fff001fed05 = t727;
    *(uint8_t*)0x7fff001fed04 = t728;
    *(uint8_t*)0x7fff001fed03 = t729;
    *(uint8_t*)0x7fff001fed02 = t730;
    *(uint8_t*)0x7fff001fed01 = t731;
    *(uint64_t*)0x7fff001fed00 = v19752;

    // 0x18111242e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t732;
    *(uint8_t*)0x7fff001fee16 = t733;
    *(uint8_t*)0x7fff001fee15 = t734;
    *(uint8_t*)0x7fff001fee14 = t735;
    *(uint8_t*)0x7fff001fee13 = t736;
    *(uint8_t*)0x7fff001fee12 = t737;
    *(uint8_t*)0x7fff001fee11 = t738;
    *(uint64_t*)0x7fff001fee10 = v19765;

    // 0x18111243a: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v19778;

    // 0x181112449: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t739;
    *(uint8_t*)0x7fff001fede6 = t740;
    *(uint8_t*)0x7fff001fede5 = t741;
    *(uint8_t*)0x7fff001fede4 = t742;
    *(uint8_t*)0x7fff001fede3 = t743;
    *(uint8_t*)0x7fff001fede2 = t744;
    *(uint8_t*)0x7fff001fede1 = t745;
    *(uint64_t*)0x7fff001fede0 = v19791;

    // 0x181112455: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t746;
    *(uint8_t*)0x7fff001fedae = t747;
    *(uint8_t*)0x7fff001fedad = t748;
    *(uint8_t*)0x7fff001fedac = t749;
    *(uint8_t*)0x7fff001fedab = t750;
    *(uint8_t*)0x7fff001fedaa = t751;
    *(uint8_t*)0x7fff001feda9 = t752;
    *(uint64_t*)0x7fff001feda8 = v19804;

    // 0x181112464: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = t753;
    *(uint8_t*)0x7fff001fec26 = t754;
    *(uint8_t*)0x7fff001fec25 = t755;
    *(uint8_t*)0x7fff001fec24 = t756;
    *(uint8_t*)0x7fff001fec23 = t757;
    *(uint8_t*)0x7fff001fec22 = t758;
    *(uint8_t*)0x7fff001fec21 = t759;
    *(uint64_t*)0x7fff001fec20 = v19817;

    // 0x181112473: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x60;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x4;
    *(uint64_t*)0x7fff001feb68 = v19830;

    // 0x181112482: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = t760;
    *(uint8_t*)0x7fff001fec1e = t761;
    *(uint8_t*)0x7fff001fec1d = t762;
    *(uint8_t*)0x7fff001fec1c = t763;
    *(uint8_t*)0x7fff001fec1b = t764;
    *(uint8_t*)0x7fff001fec1a = t765;
    *(uint8_t*)0x7fff001fec19 = t766;
    *(uint64_t*)0x7fff001fec18 = v19843;

    // 0x181112491: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v19856;

    // 0x1811124a0: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v19869;

    // 0x1811124b1: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x357 = 0x0;
    *(uint8_t*)0x356 = 0x0;
    *(uint8_t*)0x355 = 0x0;
    *(uint8_t*)0x354 = 0x0;
    *(uint8_t*)0x353 = 0x0;
    *(uint8_t*)0x352 = 0x0;
    *(uint8_t*)0x351 = 0x0;
    *(uint64_t*)0x350 = v19526;

    // 0x1811124d2: mov qword ptr [rbp - 0x178], r14
    *(uint8_t*)0x7fff001fecbf = t767;
    *(uint8_t*)0x7fff001fecbe = t768;
    *(uint8_t*)0x7fff001fecbd = t769;
    *(uint8_t*)0x7fff001fecbc = t770;
    *(uint8_t*)0x7fff001fecbb = t771;
    *(uint8_t*)0x7fff001fecba = t772;
    *(uint8_t*)0x7fff001fecb9 = t773;
    *(uint64_t*)0x7fff001fecb8 = v19220;

    // 0x1811124dd: cmp rax, rdx
    *(bytes<0>*)<sym> = t774;

    // 0x1811124e0: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t775;
    *(uint8_t*)0x7fff001fecf6 = t776;
    *(uint8_t*)0x7fff001fecf5 = t777;
    *(uint8_t*)0x7fff001fecf4 = t778;
    *(uint8_t*)0x7fff001fecf3 = t779;
    *(uint8_t*)0x7fff001fecf2 = t780;
    *(uint8_t*)0x7fff001fecf1 = t781;
    *(uint64_t*)0x7fff001fecf0 = v19899;

    // 0x1811124e7: mov r8d, ecx
    *(bytes<0>*)<sym> = t782;

    // 0x1811124ed: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t783;
    *(uint8_t*)0x7fff001fed66 = t784;
    *(uint8_t*)0x7fff001fed65 = t785;
    *(uint8_t*)0x7fff001fed64 = t786;
    *(uint8_t*)0x7fff001fed63 = t787;
    *(uint8_t*)0x7fff001fed62 = t788;
    *(uint8_t*)0x7fff001fed61 = t789;
    *(uint64_t*)0x7fff001fed60 = v19928;

    // 0x1811124f4: adc r8d, 0
    *(bytes<0>*)<sym> = t790;

    // 0x1811124ff: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t791;
    *(uint8_t*)0x7fff001feda6 = t792;
    *(uint8_t*)0x7fff001feda5 = t793;
    *(uint8_t*)0x7fff001feda4 = t794;
    *(uint8_t*)0x7fff001feda3 = t795;
    *(uint8_t*)0x7fff001feda2 = t796;
    *(uint8_t*)0x7fff001feda1 = t797;
    *(uint64_t*)0x7fff001feda0 = v19986;

    // 0x181112513: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t798;
    *(uint8_t*)0x7fff001fed9e = t799;
    *(uint8_t*)0x7fff001fed9d = t800;
    *(uint8_t*)0x7fff001fed9c = t801;
    *(uint8_t*)0x7fff001fed9b = t802;
    *(uint8_t*)0x7fff001fed9a = t803;
    *(uint8_t*)0x7fff001fed99 = t804;
    *(uint64_t*)0x7fff001fed98 = v20008;

    // 0x18111251e: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v19254;

    // 0x18111252f: cmp rcx, rdx
    *(bytes<0>*)<sym> = t805;

    // 0x181112532: mov edx, edi
    *(bytes<0>*)<sym> = t806;

    // 0x181112534: adc edx, 0
    *(bytes<0>*)<sym> = t807;

    // 0x1811125bc: mov qword ptr [rbp - 0x1b0], rbx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v20099;

    // 0x18111265e: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x7ff;

    // 0x18111266a: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v20093;

    // 0x181112679: test edi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181112699: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811126cf: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v20615;

    // 0x1811126e1: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v20640;

    // 0x1811126ec: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20653;

    // 0x181112700: mov dword ptr [rbp - 0xf0], eax
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x18111270c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v20690;

    // 0x18111271b: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfd;

    // 0x181112721: cmp al, 5
    *(bytes<0>*)<sym> = 0x0;

    // 0x181112723: mov esi, edx
    *(bytes<0>*)<sym> = t808;

    // 0x181112729: cmp al, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x18111272e: lea edi, [rsi + 3]
    *(bytes<0>*)<sym> = t809;

    // 0x181112738: mov r8d, ecx
    *(bytes<0>*)<sym> = t810;

    // 0x181112744: test sil, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18111274c: cmp dil, 3
    *(bytes<0>*)<sym> = t811;

    // 0x181112755: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x18111275d: cmp r8b, dil
    *(bytes<0>*)<sym> = t812;

    // 0x181112780: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v20925;

    // 0x18111278a: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v20943;

    // 0x181112794: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v20956;

    // 0x1811127ba: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v21008;

    // 0x1811127c3: mov dword ptr [rbp - 0x80], edx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1811127d3: mov dword ptr [rbp - 0x14], esi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint32_t*)0x7fff001fee1c = 0x0;

    // 0x1811127e0: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811127e9: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181112810: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v20668;

    // 0x181112820: mov dword ptr [rbp - 4], edi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x181112823: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v20907;

    // 0x181112834: mov dword ptr [rbp - 0xe8], r15d
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x181112848: cmp r14w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181112856: test r8d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181112869: cmp r11w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x181112877: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18111291e: cmp ax, si
    *(bytes<0>*)<sym> = 0x653;

    // 0x181112936: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v21604;

    // 0x18111293a: cmp r8w, si
    *(bytes<0>*)<sym> = 0x1ad;

    // 0x18111293e: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3;
    *(uint64_t*)0x7fff001fed30 = v21539;

    // 0x18111294d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21643;

    // 0x181112972: cmp r8w, r13w
    *(bytes<0>*)<sym> = 0x7e;

    // 0x18111297d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint64_t*)0x7fff001fed28 = v21714;

    // 0x181112987: cmp di, r13w
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x1811129b9: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v21792;

    // 0x1811129f5: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21876;

    // 0x181112a0c: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint64_t*)0x7fff001fec98 = v21908;

    // 0x181112a44: cmp cx, word ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = 0x236;

    // 0x181112a58: cmp dword ptr [rbp - 0xb8], ebx
    *(bytes<0>*)<sym> = 0xfffffa37;

    // 0x181112a6e: cmp r8w, si
    *(bytes<0>*)<sym> = 0xfdc9;

    // 0x181112a96: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x312;

    // 0x181112aaa: cmp ax, cx
    *(bytes<0>*)<sym> = 0xfd00;

    // 0x181112abb: cmp ax, r12w
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x181112ac9: cmp ax, cx
    *(bytes<0>*)<sym> = 0x1;

    // 0x181112acf: cmp r12w, r8w
    *(bytes<0>*)<sym> = 0x57;

    // 0x181112afe: cmp si, r14w
    *(bytes<0>*)<sym> = 0x408;

    // 0x181112b72: cmp r12w, r15w
    *(bytes<0>*)<sym> = 0xfe6a;

    // 0x181112ba6: mov dword ptr [rbp - 0x1a0], r15d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0xc;

    // 0x181112bb9: cmp si, ax
    *(bytes<0>*)<sym> = 0xfe97;

    // 0x181112bc0: cmp cx, ax
    *(bytes<0>*)<sym> = 0xfd3e;

    // 0x181112bcb: mov dword ptr [rbp - 0x108], eax
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x181112be7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v22629;

    // 0x181112bfc: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0xd;
    *(uint8_t*)0x7fff001fede9 = 0xb2;
    *(uint32_t*)0x7fff001fede8 = 0xdb2ef;

    // 0x181112c2b: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x1;
    *(uint64_t*)0x7fff001fedf0 = v22725;

    // 0x181112c55: cmp r14w, di
    *(bytes<0>*)<sym> = 0x374;

    // 0x181112c62: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x181112c6e: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x7;
    *(uint32_t*)0x7fff001fed78 = 0x742;

    // 0x181112c76: cmp bx, di
    *(bytes<0>*)<sym> = 0xff00;

    // 0x181112c7d: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x0;

    // 0x181112c88: mov dword ptr [rbp - 0x198], esi
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0xf2;

    // 0x181112ca1: cmp si, cx
    *(bytes<0>*)<sym> = 0x136;

    // 0x181112ca7: cmp r15w, cx
    *(bytes<0>*)<sym> = 0x5;

    // 0x181112cb1: cmp si, r15w
    *(bytes<0>*)<sym> = 0x131;

    // 0x181112cb8: mov dword ptr [rbp - 0x1f0], ecx
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint8_t*)0x7fff001fec40 = 0x1;
    *(uint32_t*)0x7fff001fec40 = 0x1;

    // 0x181112cca: cmp word ptr [rbp - 0x1a0], dx
    *(bytes<0>*)<sym> = 0xfe85;

    // 0x181112ce9: cmp esi, r12d
    *(bytes<0>*)<sym> = 0x17b;

    // 0x181112cfa: cmp r10w, dx
    *(bytes<0>*)<sym> = 0xfff0;

    // 0x181112d8a: mov dword ptr [rbp - 0x118], r9d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3;
    *(uint32_t*)0x7fff001fed18 = 0x385;

    // 0x181112d94: add dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x4f5c290c;

    // 0x181112da0: cmp dword ptr [rbp - 0xb8], r9d
    *(bytes<0>*)<sym> = 0x178;

    // 0x181112db5: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0xfe88;

    // 0x181112dd6: cmp si, r11w
    *(bytes<0>*)<sym> = 0xfceb;

    // 0x181112de5: cmp r11w, cx
    *(bytes<0>*)<sym> = 0xff96;

    // 0x181112df3: cmp r13w, bx
    *(bytes<0>*)<sym> = 0xff7d;

    // 0x181112dfb: cmp bx, si
    *(bytes<0>*)<sym> = 0x398;

    // 0x181112e02: cmp r14w, cx
    *(bytes<0>*)<sym> = 0x18;

    // 0x181112e1f: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x71b;

    // 0x181112e2d: cmp word ptr [rbp - 0x118], r8w
    *(bytes<0>*)<sym> = 0xff1b;

    // 0x181112eae: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xfffffae4;

    // 0x181112ecf: cmp ebx, r8d
    *(bytes<0>*)<sym> = 0xfffffe99;

    // 0x181112ed9: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x699;

    // 0x181112f25: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t813;
    *(uint8_t*)0x7fff001fee26 = t814;
    *(uint8_t*)0x7fff001fee25 = t815;
    *(uint8_t*)0x7fff001fee24 = t816;
    *(uint8_t*)0x7fff001fee23 = t817;
    *(uint8_t*)0x7fff001fee22 = t818;
    *(uint8_t*)0x7fff001fee21 = t819;
    *(uint64_t*)0x7fff001fee20 = v23854;

    // 0x181112f4b: add edx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t820;

    // 0x181112f53: cmp qword ptr [rbp - 0x140], rcx
    *(bytes<0>*)<sym> = t821;

    // 0x181112f5e: cmp rax, rcx
    *(bytes<0>*)<sym> = t822;

    // 0x181112f61: adc esi, edx
    *(bytes<0>*)<sym> = t823;

    // 0x181112fb3: cmp rax, r10
    *(bytes<0>*)<sym> = v24023;
```
