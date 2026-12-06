# Devirtualized pseudocode — chain driver_1403a35a8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a35a8` |
| seed | `0xe3d1f683fd73bfa8` |
| insns_emulated | `5128` |
| expected_insns | `2578` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1f55b9e4317e70` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2440 |
| raw mem_writes | 7764 |
| stmts after lifting | 5900 |
| constant-only writes before fold | 3959 |
| constant-only writes after fold  | 3959 |
| byte-stores coalesced | 385 |
| stmts killed by DCE | 3065 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 5.11 |

## Final register state (meta.final_regs)

```
   rax = 0x8f50ee9ec1db6de2
   rcx = 0x59230ef4e8c4aea1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0x1f55b9e4317e72
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3055)
    t2 = (v3091 + v3169)
    t3 = (v4941 * v3078)
    t4 = zext<?>(v5472)
    t5 = zext<?>(v5483)
    t6 = zext<?>(v5527)
    t7 = zext<?>(v6512)
    t8 = zext<?>(v6521)
    t9 = zext<?>(v6534)
   t10 = (v12251 ^ v12247)
   t11 = (v12253 * v12247)
   t12 = (v12264 >> 0x3c)
   t13 = (v12273 >> 0x20)
   t14 = (v12275 >> (zext<64>(extract<7:0>(v12266)) & 0x3f))
   t15 = (v12282 ^ v12260)
   t16 = (v12298 ^ v12296)
   t17 = (v12300 * v12296)
   t18 = (v12311 >> 0x3c)
   t19 = (v12320 >> 0x20)
   t20 = (v12322 >> (zext<64>(extract<7:0>(v12313)) & 0x3f))
   t21 = (v12289 * v12247)
   t22 = (v12329 ^ v12307)
   t23 = (v12340 * v12296)
   t24 = (v12347 ^ v12336)
   t25 = (v12360 ^ v12358)
   t26 = (v12362 * v12358)
   t27 = (v12373 >> 0x3c)
   t28 = (v12382 >> 0x20)
   t29 = (v12384 >> (zext<64>(extract<7:0>(v12375)) & 0x3f))
   t30 = (v12398 ^ v12351)
   t31 = (v12391 ^ v12369)
   t32 = (v12418 * v12358)
   t33 = (v12425 ^ v12336)
   t34 = (v12436 ^ v12429)
   t35 = (v12498 | v12438)
   t36 = concat(extract<63:8>(v12438), ((v12505 == 1) ? 0x1 : 0x0))
   t37 = (v12511 ^ v12509)
   t38 = (v12515 * v12509)
   t39 = (v12526 >> 0x3c)
   t40 = (v12535 >> 0x20)
   t41 = (v12537 >> (zext<64>(extract<7:0>(v12528)) & 0x3f))
   t42 = (v12544 ^ v12522)
   t43 = (v12551 * v12509)
   t44 = concat(0x0, (0x1 & ((v12505 == 1) ? 0x1 : 0x0)))
   t45 = (v12558 ^ v12336)
   t46 = (v12578 ^ v12571)
   t47 = concat(0x0, ((v12585 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v12603)
   t49 = zext<?>(v12606)
   t50 = (v12629 ^ v12627)
   t51 = (v12631 * v12627)
   t52 = (v12642 >> 0x3c)
   t53 = (v12651 >> 0x20)
   t54 = (v12653 >> (zext<64>(extract<7:0>(v12644)) & 0x3f))
   t55 = (v12660 ^ v12638)
   t56 = (v12667 * v12627)
   t57 = (v12674 ^ v12336)
   t58 = (v12704 - v12696)
   t59 = (v12714 + v12706)
   t60 = (v12716 * v12614)
   t61 = (v12724 + v12696)
   t62 = (v13010 - v12770)
   t63 = (v13106 - v12770)
   t64 = (v13113 - v13033)
   t65 = (v13129 + v13121)
   t66 = (v13143 ^ v13139)
   t67 = (v13145 * v13139)
   t68 = (v13156 >> 0x3c)
   t69 = (v13165 >> 0x20)
   t70 = (v13167 >> (zext<64>(extract<7:0>(v13158)) & 0x3f))
   t71 = (v13174 ^ v13152)
   t72 = (v13190 ^ v13188)
   t73 = (v13192 * v13188)
   t74 = (v13203 >> 0x3c)
   t75 = (v13212 >> 0x20)
   t76 = (v13214 >> (zext<64>(extract<7:0>(v13205)) & 0x3f))
   t77 = (v13181 * v13139)
   t78 = (v13221 ^ v13199)
   t79 = (v13232 * v13188)
   t80 = (v13239 ^ v13228)
   t81 = (v13252 ^ v13250)
   t82 = (v13254 * v13250)
   t83 = (v13265 >> 0x3c)
   t84 = (v13274 >> 0x20)
   t85 = (v13276 >> (zext<64>(extract<7:0>(v13267)) & 0x3f))
   t86 = (v13290 ^ v13243)
   t87 = (v13283 ^ v13261)
   t88 = (v13299 * v13250)
   t89 = (v13306 ^ v13228)
   t90 = (v13317 ^ v13310)
   t91 = (v13319 | v13292)
   t92 = (v13335 ^ v13333)
   t93 = (v13337 * v13333)
   t94 = (v13348 >> 0x3c)
   t95 = (v13357 >> 0x20)
   t96 = (v13359 >> (zext<64>(extract<7:0>(v13350)) & 0x3f))
   t97 = (v13366 ^ v13344)
   t98 = (v13373 * v13333)
   t99 = (v13380 ^ v13228)
  t100 = (v13391 ^ v13384)
  t101 = (v13415 + v12770)
  t102 = (v13425 - v13417)
  t103 = (v13393 | v13326)
  t104 = concat(0x0, ((v13464 == 1) ? 0x1 : 0x0))
  t105 = (v13470 ^ v13468)
  t106 = (v13472 * v13468)
  t107 = (v13483 >> 0x3c)
  t108 = (v13492 >> 0x20)
  t109 = (v13494 >> (zext<64>(extract<7:0>(v13485)) & 0x3f))
  t110 = zext<?>(v13508)
  t111 = (v13501 ^ v13479)
  t112 = (v13516 * v13468)
  t113 = (v13523 ^ v13228)
  t114 = (v13527 - v12770)
  t115 = (v13534 - v13033)
  t116 = (v13550 - v13448)
  t117 = (v13566 + v13558)
  t118 = (v13417 + v2792)
  t119 = (v13576 + v13448)
  t120 = (v13568 * v13509)
  t121 = (v13584 + v13605)
  t122 = (v13656 | v13643)
  t123 = (v13670 >> 0x9)
  t124 = (v13683 - v13676)
  t125 = (v13695 * v13685)
  t126 = (v13717 - v13676)
  t127 = (v13725 - v13702)
  t128 = (v13752 + v13744)
  t129 = (v13762 | v13764)
  t130 = (v13702 + v13676)
  t131 = (v13754 * v13766)
  t132 = (v13792 + v13784)
  t133 = (v13815 + v3188)
  t134 = (v13910 - v13868)
  t135 = (v13892 * v13628)
  t136 = (v13926 - v13942)
  t137 = (v13934 + v13942)
  t138 = (v13964 + v13956)
  t139 = (v13988 | v13974)
  t140 = (v13948 * v13990)
  t141 = (v13966 + v13997)
  t142 = zext<?>(v14020)
  t143 = (v14025 | v14023)
  t144 = (v14023 + v14021)
  t145 = -(v14027)
  t146 = (v14042 + v14021)
  t147 = (v14050 + 0x7ffffff)
  t148 = concat(0x0, (((~(v14075) & ~(v14079)) == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v14091)
  t150 = (v14100 & v14058)
  t151 = (v14092 << 0x24)
  t152 = (v14102 | v14109)
  t153 = (v14123 | v13981)
  t154 = (v14137 - v14116)
  t155 = (v14147 | v14130)
  t156 = (v14130 | v13946)
  t157 = (v14176 * v14139)
  t158 = (v14183 + v14116)
  t159 = (v14308 | v13872)
  t160 = (v14290 * v14310)
  t161 = -(v14317)
  t162 = (v14329 * v13990)
  t163 = (v14337 + v14321)
  t164 = (v14149 | v14362)
  t165 = (v14369 | v14306)
  t166 = (v14383 * v14376)
  t167 = (v14389 + v14385)
  t168 = (v14391 * v3016)
  t169 = (v14443 | v12438)
  t170 = (v14445 | v12400)
  t171 = concat(extract<63:8>(v14463), ((v14468 == 0) ? 0x1 : 0x0))
  t172 = concat(extract<63:8>(v14463), (((v14468 == 0) ? 0x1 : 0x0) & 0x36))
  t173 = zext<?>(v14487)
  t174 = (v14488 | v13990)
  t175 = (v14490 * v14435)
  t176 = (v14503 + v14497)
  t177 = (v15196 * v15206)
  t178 = (v15213 + v15188)
  t179 = (v15260 - v15240)
  t180 = (v15276 * v14156)
  t181 = (v15284 + v15252)
  t182 = (v15353 * v15355)
  t183 = -(v15377)
  t184 = (v15400 + v15392)
  t185 = (v15402 * v12607)
  t186 = (v15414 - v15410)
  t187 = (v15392 + v15355)
  t188 = (v15819 + v15416)
  t189 = (v15823 - v15435)
  t190 = (v15843 - v15839)
  t191 = zext<?>(v15867)
  t192 = zext<?>(v15870)
  t193 = zext<?>(v15880)
  t194 = zext<?>(v15883)
  t195 = zext<?>(v15891)
  t196 = zext<?>(v15900)
  t197 = zext<?>(v15909)
  t198 = zext<?>(v15917)
  t199 = zext<?>(v15926)
  t200 = zext<?>(v15929)
  t201 = zext<?>(v15938)
  t202 = (v15946 >> 0x1d)
  t203 = zext<?>(v15955)
  t204 = zext<?>(v15958)
  t205 = (v15966 >> 0x1c)
  t206 = zext<?>(v15975)
  t207 = concat(0x0, (((~(v15992) & ~(v15996)) == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v16018)
  t209 = zext<?>(v16029)
  t210 = zext<?>(v16038)
  t211 = (v16039 << 0x1d)
  t212 = (v15939 | v16049)
  t213 = zext<?>(v16065)
  t214 = zext<?>(v16073)
  t215 = (v16081 >> 0x3a)
  t216 = (v15865 >> 0x39)
  t217 = concat(extract<63:8>(v16090), (extract<7:0>(v16090) & 0x38))
  t218 = zext<?>(v16104)
  t219 = zext<?>(v16112)
  t220 = concat(0x0, ((v16126 == 1) ? 0x1 : 0x0))
  t221 = concat(0x0, ((((~(v15992) & ~(v15996)) == 1) ? 0x1 : 0x0) & ((v16126 == 1) ? 0x1 : 0x0)))
  t222 = concat(extract<63:8>(v16113), (((~(v16139) & ~(v16143)) == 1) ? 0x1 : 0x0))
  t223 = concat(extract<63:8>(v16113), ((((~(v16139) & ~(v16143)) == 1) ? 0x1 : 0x0) | ((((~(v15992) & ~(v15996)) == 1) ? 0x1 : 0x0) & ((v16126 == 1) ? 0x1 : 0x0))))
  t224 = concat(extract<63:8>(v16113), (((((~(v16139) & ~(v16143)) == 1) ? 0x1 : 0x0) | ((((~(v15992) & ~(v15996)) == 1) ? 0x1 : 0x0) & ((v16126 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v16090) & 0x38)))
  t225 = (0x155f9 + (v16169 + v16171))
  t226 = concat(extract<63:8>(v16083), (extract<7:0>(v16083) + zext<?>(v16163)))
  t227 = (v16300 & v16056)
  t228 = concat(extract<63:8>(v16083), ((extract<7:0>(v16083) + zext<?>(v16163)) - (((((~(v16139) & ~(v16143)) == 1) ? 0x1 : 0x0) | ((((~(v15992) & ~(v15996)) == 1) ? 0x1 : 0x0) & ((v16126 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v16090) & 0x38))))
  t229 = concat(extract<63:8>(v16083), (((extract<7:0>(v16083) + zext<?>(v16163)) - (((((~(v16139) & ~(v16143)) == 1) ? 0x1 : 0x0) | ((((~(v15992) & ~(v15996)) == 1) ? 0x1 : 0x0) & ((v16126 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v16090) & 0x38))) + 0x1c))
  t230 = zext<?>(v16326)
  t231 = (v16327 << 0x3a)
  t232 = (v16302 + v16329)
  t233 = (v16336 + v15416)
  t234 = (v16344 - v15839)
  t235 = (v16360 * v13766)
  t236 = (v16380 + v15410)
  t237 = (v16388 + v15839)
  t238 = (v16404 + v16368)
  t239 = (v16457 - v16449)
  t240 = (v16467 + v16459)
  t241 = (v16469 * v16477)
  t242 = (v16479 + v16449)
  t243 = (v16491 - v16483)
  t244 = (v16483 + v2792)
  t245 = (v16509 + v16501)
  t246 = (v16511 + v16521)
  t247 = (v16582 * v16477)
  t248 = (v16572 - v16590)
  t249 = (v16169 + v16594)
  t250 = (v16594 - v16610)
  t251 = (v16622 + v16614)
  t252 = (v16644 + v16636)
  t253 = (v16636 - v16654)
  t254 = (v16666 + v16658)
  t255 = (v16668 * v13509)
  t256 = (v16688 + v16590)
  t257 = (v16696 + v16610)
  t258 = (v16712 + v16654)
  t259 = (v16720 + v16676)
  t260 = (v16736 + v16728)
  t261 = (v16738 + v16173)
  t262 = zext<?>(v17560)
  t263 = zext<?>(v17637)
  t264 = zext<?>(v17714)
  t265 = zext<?>(v17867)
  t266 = zext<?>(v18096)
  t267 = zext<?>(v18135)
  t268 = zext<?>(v18174)
  t269 = zext<?>(v18213)
  t270 = zext<?>(v18252)
  t271 = zext<?>(v18329)
  t272 = zext<?>(v18368)
  t273 = zext<?>(v18407)
  t274 = (v18625 ^ v18553)
  t275 = (v18851 * v18849)
  t276 = (v18857 >> 0x20)
  t277 = (v18866 >> 0x3c)
  t278 = (v18859 >> (zext<64>(extract<7:0>(v18868)) & 0x3f))
  t279 = (v18875 ^ v18853)
  t280 = (v18882 * v18849)
  t281 = (v18889 ^ v18847)
  t282 = (v18900 * v18893)
  t283 = (v18906 ^ v18847)
  t284 = (v18908 ^ v18902)
  t285 = (v18922 * v18893)
  t286 = (v18928 ^ v18924)
  t287 = (v18937 * v18893)
  t288 = (v18943 - v18939)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2050)
  t297 = extract<55:48>(v2050)
  t298 = extract<47:40>(v2050)
  t299 = extract<39:32>(v2050)
  t300 = extract<31:24>(v2050)
  t301 = extract<23:16>(v2050)
  t302 = extract<15:8>(v2050)
  t303 = extract<63:56>(v2054)
  t304 = extract<55:48>(v2054)
  t305 = extract<47:40>(v2054)
  t306 = extract<39:32>(v2054)
  t307 = extract<31:24>(v2054)
  t308 = extract<23:16>(v2054)
  t309 = extract<15:8>(v2054)
  t310 = extract<63:56>(v2058)
  t311 = extract<55:48>(v2058)
  t312 = extract<47:40>(v2058)
  t313 = extract<39:32>(v2058)
  t314 = extract<31:24>(v2058)
  t315 = extract<23:16>(v2058)
  t316 = extract<15:8>(v2058)
  t317 = extract<63:56>(v2056)
  t318 = extract<55:48>(v2056)
  t319 = extract<47:40>(v2056)
  t320 = extract<39:32>(v2056)
  t321 = extract<31:24>(v2056)
  t322 = extract<23:16>(v2056)
  t323 = extract<15:8>(v2056)
  t324 = extract<63:56>(v2051)
  t325 = extract<55:48>(v2051)
  t326 = extract<47:40>(v2051)
  t327 = extract<39:32>(v2051)
  t328 = extract<31:24>(v2051)
  t329 = extract<23:16>(v2051)
  t330 = extract<15:8>(v2051)
  t331 = extract<63:56>(v2053)
  t332 = extract<55:48>(v2053)
  t333 = extract<47:40>(v2053)
  t334 = extract<39:32>(v2053)
  t335 = extract<31:24>(v2053)
  t336 = extract<23:16>(v2053)
  t337 = extract<15:8>(v2053)
  t338 = extract<63:56>(v2055)
  t339 = extract<55:48>(v2055)
  t340 = extract<47:40>(v2055)
  t341 = extract<39:32>(v2055)
  t342 = extract<31:24>(v2055)
  t343 = extract<23:16>(v2055)
  t344 = extract<15:8>(v2055)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v2403)
  t353 = extract<55:48>(v2403)
  t354 = extract<47:40>(v2403)
  t355 = extract<39:32>(v2403)
  t356 = extract<31:24>(v2403)
  t357 = extract<23:16>(v2403)
  t358 = extract<15:8>(v2403)
  t359 = extract<63:56>(v2059)
  t360 = extract<55:48>(v2059)
  t361 = extract<47:40>(v2059)
  t362 = extract<39:32>(v2059)
  t363 = extract<31:24>(v2059)
  t364 = extract<23:16>(v2059)
  t365 = extract<15:8>(v2059)
  t366 = extract<63:56>(v2049)
  t367 = extract<55:48>(v2049)
  t368 = extract<47:40>(v2049)
  t369 = extract<39:32>(v2049)
  t370 = extract<31:24>(v2049)
  t371 = extract<23:16>(v2049)
  t372 = extract<15:8>(v2049)
  t373 = extract<63:56>(v2805)
  t374 = extract<55:48>(v2805)
  t375 = extract<47:40>(v2805)
  t376 = extract<39:32>(v2805)
  t377 = extract<31:24>(v2805)
  t378 = extract<23:16>(v2805)
  t379 = extract<15:8>(v2805)
  t380 = extract<63:56>(v2920)
  t381 = extract<55:48>(v2920)
  t382 = extract<47:40>(v2920)
  t383 = extract<39:32>(v2920)
  t384 = extract<31:24>(v2920)
  t385 = extract<23:16>(v2920)
  t386 = extract<15:8>(v2920)
  t387 = extract<63:56>(v2964)
  t388 = extract<55:48>(v2964)
  t389 = extract<47:40>(v2964)
  t390 = extract<39:32>(v2964)
  t391 = extract<31:24>(v2964)
  t392 = extract<23:16>(v2964)
  t393 = extract<15:8>(v2964)
  t394 = extract<63:56>(v2990)
  t395 = extract<55:48>(v2990)
  t396 = extract<47:40>(v2990)
  t397 = extract<39:32>(v2990)
  t398 = extract<31:24>(v2990)
  t399 = extract<23:16>(v2990)
  t400 = extract<15:8>(v2990)
  t401 = extract<63:56>(v3016)
  t402 = extract<55:48>(v3016)
  t403 = extract<47:40>(v3016)
  t404 = extract<39:32>(v3016)
  t405 = extract<31:24>(v3016)
  t406 = extract<23:16>(v3016)
  t407 = extract<15:8>(v3016)
  t408 = extract<31:0>(v2403)
  t409 = extract<63:56>(v3065)
  t410 = extract<55:48>(v3065)
  t411 = extract<47:40>(v3065)
  t412 = extract<39:32>(v3065)
  t413 = extract<31:24>(v3065)
  t414 = extract<23:16>(v3065)
  t415 = extract<15:8>(v3065)
  t416 = extract<63:56>(v3078)
  t417 = extract<55:48>(v3078)
  t418 = extract<47:40>(v3078)
  t419 = extract<39:32>(v3078)
  t420 = extract<31:24>(v3078)
  t421 = extract<23:16>(v3078)
  t422 = extract<15:8>(v3078)
  t423 = extract<63:56>(v3188)
  t424 = extract<55:48>(v3188)
  t425 = extract<47:40>(v3188)
  t426 = extract<39:32>(v3188)
  t427 = extract<31:24>(v3188)
  t428 = extract<23:16>(v3188)
  t429 = extract<15:8>(v3188)
  t430 = extract<63:56>(v4943)
  t431 = extract<55:48>(v4943)
  t432 = extract<47:40>(v4943)
  t433 = extract<39:32>(v4943)
  t434 = extract<31:24>(v4943)
  t435 = extract<23:16>(v4943)
  t436 = extract<15:8>(v4943)
  t437 = (0xa35b7 - extract<31:0>(v5470))
  t438 = (v5472 + 0x28800000)
  t439 = (v5483 + extract<31:0>(v5470))
  t440 = extract<31:24>(v5527)
  t441 = extract<23:16>(v5527)
  t442 = extract<15:8>(v5527)
  t443 = (0xa4c6 - v3055)
  t444 = (v6512 + 0xc2400000)
  t445 = (v6521 + v3055)
  t446 = extract<31:24>(v6534)
  t447 = extract<23:16>(v6534)
  t448 = extract<15:8>(v6534)
  t449 = extract<7:0>(v6534)
  t450 = extract<63:56>(v12400)
  t451 = extract<55:48>(v12400)
  t452 = extract<47:40>(v12400)
  t453 = extract<39:32>(v12400)
  t454 = extract<31:24>(v12400)
  t455 = extract<23:16>(v12400)
  t456 = extract<15:8>(v12400)
  t457 = extract<63:56>(v12438)
  t458 = extract<55:48>(v12438)
  t459 = extract<47:40>(v12438)
  t460 = extract<39:32>(v12438)
  t461 = extract<31:24>(v12438)
  t462 = extract<23:16>(v12438)
  t463 = extract<15:8>(v12438)
  t464 = extract<63:56>(v12580)
  t465 = extract<55:48>(v12580)
  t466 = extract<47:40>(v12580)
  t467 = extract<39:32>(v12580)
  t468 = extract<31:24>(v12580)
  t469 = extract<23:16>(v12580)
  t470 = extract<15:8>(v12580)
  t471 = (0x1 & ((v12505 == 1) ? 0x1 : 0x0))
  t472 = zext<?>(v12602)
  t473 = (extract<31:0>(v12600) & v12603)
  t474 = extract<63:56>(v12607)
  t475 = extract<55:48>(v12607)
  t476 = extract<47:40>(v12607)
  t477 = extract<39:32>(v12607)
  t478 = extract<31:24>(v12606)
  t479 = extract<23:16>(v12606)
  t480 = extract<15:8>(v12606)
  t481 = extract<63:56>(v12678)
  t482 = extract<55:48>(v12678)
  t483 = extract<47:40>(v12678)
  t484 = extract<39:32>(v12678)
  t485 = extract<31:24>(v12678)
  t486 = extract<23:16>(v12678)
  t487 = extract<15:8>(v12678)
  t488 = (extract<31:0>(v13466) & 0x1)
  t489 = extract<63:56>(v13509)
  t490 = extract<55:48>(v13509)
  t491 = extract<47:40>(v13509)
  t492 = extract<39:32>(v13509)
  t493 = extract<31:24>(v13508)
  t494 = extract<23:16>(v13508)
  t495 = extract<15:8>(v13508)
  t496 = extract<63:56>(v13609)
  t497 = extract<55:48>(v13609)
  t498 = extract<47:40>(v13609)
  t499 = extract<39:32>(v13609)
  t500 = extract<31:24>(v13609)
  t501 = extract<23:16>(v13609)
  t502 = extract<15:8>(v13609)
  t503 = extract<63:56>(v13676)
  t504 = extract<55:48>(v13676)
  t505 = extract<47:40>(v13676)
  t506 = extract<39:32>(v13676)
  t507 = extract<31:24>(v13676)
  t508 = extract<23:16>(v13676)
  t509 = extract<15:8>(v13676)
  t510 = extract<63:56>(v13766)
  t511 = extract<55:48>(v13766)
  t512 = extract<47:40>(v13766)
  t513 = extract<39:32>(v13766)
  t514 = extract<31:24>(v13766)
  t515 = extract<23:16>(v13766)
  t516 = extract<15:8>(v13766)
  t517 = extract<63:56>(v13796)
  t518 = extract<55:48>(v13796)
  t519 = extract<47:40>(v13796)
  t520 = extract<39:32>(v13796)
  t521 = extract<31:24>(v13796)
  t522 = extract<23:16>(v13796)
  t523 = extract<15:8>(v13796)
  t524 = extract<63:56>(v14001)
  t525 = extract<55:48>(v14001)
  t526 = extract<47:40>(v14001)
  t527 = extract<39:32>(v14001)
  t528 = extract<31:24>(v14001)
  t529 = extract<23:16>(v14001)
  t530 = extract<15:8>(v14001)
  t531 = extract<31:0>(v3065)
  t532 = (v14021 - v14034)
  t533 = (v14034 - v14058)
  t534 = (extract<31:0>(v14081) - zext<?>(v14085))
  t535 = extract<63:56>(v14156)
  t536 = extract<55:48>(v14156)
  t537 = extract<47:40>(v14156)
  t538 = extract<39:32>(v14156)
  t539 = extract<31:24>(v14156)
  t540 = extract<23:16>(v14156)
  t541 = extract<15:8>(v14156)
  t542 = extract<63:56>(v14187)
  t543 = extract<55:48>(v14187)
  t544 = extract<47:40>(v14187)
  t545 = extract<39:32>(v14187)
  t546 = extract<31:24>(v14187)
  t547 = extract<23:16>(v14187)
  t548 = extract<15:8>(v14187)
  t549 = extract<63:56>(v14341)
  t550 = extract<55:48>(v14341)
  t551 = extract<47:40>(v14341)
  t552 = extract<39:32>(v14341)
  t553 = extract<31:24>(v14341)
  t554 = extract<23:16>(v14341)
  t555 = extract<15:8>(v14341)
  t556 = extract<63:56>(v14399)
  t557 = extract<55:48>(v14399)
  t558 = extract<47:40>(v14399)
  t559 = extract<39:32>(v14399)
  t560 = extract<31:24>(v14399)
  t561 = extract<23:16>(v14399)
  t562 = extract<15:8>(v14399)
  t563 = (((v14468 == 0) ? 0x1 : 0x0) & 0x36)
  t564 = zext<?>(v14486)
  t565 = extract<63:56>(v14511)
  t566 = extract<55:48>(v14511)
  t567 = extract<47:40>(v14511)
  t568 = extract<39:32>(v14511)
  t569 = extract<31:24>(v14511)
  t570 = extract<23:16>(v14511)
  t571 = extract<15:8>(v14511)
  t572 = extract<63:56>(v15217)
  t573 = extract<55:48>(v15217)
  t574 = extract<47:40>(v15217)
  t575 = extract<39:32>(v15217)
  t576 = extract<31:24>(v15217)
  t577 = extract<23:16>(v15217)
  t578 = extract<15:8>(v15217)
  t579 = extract<63:56>(v15288)
  t580 = extract<55:48>(v15288)
  t581 = extract<47:40>(v15288)
  t582 = extract<39:32>(v15288)
  t583 = extract<31:24>(v15288)
  t584 = extract<23:16>(v15288)
  t585 = extract<15:8>(v15288)
  t586 = extract<63:56>(v15377)
  t587 = extract<55:48>(v15377)
  t588 = extract<47:40>(v15377)
  t589 = extract<39:32>(v15377)
  t590 = extract<31:24>(v15377)
  t591 = extract<23:16>(v15377)
  t592 = extract<15:8>(v15377)
  t593 = extract<63:56>(v15416)
  t594 = extract<55:48>(v15416)
  t595 = extract<47:40>(v15416)
  t596 = extract<39:32>(v15416)
  t597 = extract<31:24>(v15416)
  t598 = extract<23:16>(v15416)
  t599 = extract<15:8>(v15416)
  t600 = extract<63:56>(v15410)
  t601 = extract<55:48>(v15410)
  t602 = extract<47:40>(v15410)
  t603 = extract<39:32>(v15410)
  t604 = extract<31:24>(v15410)
  t605 = extract<23:16>(v15410)
  t606 = extract<15:8>(v15410)
  t607 = extract<31:0>(v15865)
  t608 = (v15867 & 0x1fffffff)
  t609 = (v15880 & 0x7bd68ed)
  t610 = (v15883 + v15883)
  t611 = (0x7bd68ed + extract<31:0>(v15865))
  t612 = (v15900 & 0x1fffffff)
  t613 = -(v15891)
  t614 = extract<31:0>((v15865 + v15918))
  t615 = (v15926 + 0x7bd68ed)
  t616 = (v15929 & 0x1fffffff)
  t617 = extract<31:0>(v15948)
  t618 = (v15955 & 0x1fffffff)
  t619 = (extract<31:0>(v15968) & 0x17aeea00)
  t620 = (v15938 - v15909)
  t621 = (v15909 - v15870)
  t622 = ((extract<31:0>(v15948) + 0xbd77500) + zext<?>(v16012))
  t623 = (v16018 - v15975)
  t624 = (v16029 - extract<31:0>(v15998))
  t625 = (v16038 & 0x1fffffff)
  t626 = (v16018 & 0x1fffffff)
  t627 = (v15975 | extract<31:0>(v15998))
  t628 = -(v16104)
  t629 = (v16112 & 0x1fffffff)
  t630 = (v16065 - v16073)
  t631 = (v16073 - v15958)
  t632 = extract<63:56>(v16173)
  t633 = extract<55:48>(v16173)
  t634 = extract<47:40>(v16173)
  t635 = extract<39:32>(v16173)
  t636 = extract<31:24>(v16173)
  t637 = extract<23:16>(v16173)
  t638 = extract<15:8>(v16173)
  t639 = extract<63:56>(v16188)
  t640 = extract<55:48>(v16188)
  t641 = extract<47:40>(v16188)
  t642 = extract<39:32>(v16188)
  t643 = extract<31:24>(v16188)
  t644 = extract<23:16>(v16188)
  t645 = extract<15:8>(v16188)
  t646 = extract<63:56>(v16201)
  t647 = extract<55:48>(v16201)
  t648 = extract<47:40>(v16201)
  t649 = extract<39:32>(v16201)
  t650 = extract<31:24>(v16201)
  t651 = extract<23:16>(v16201)
  t652 = extract<15:8>(v16201)
  t653 = extract<63:56>(v16214)
  t654 = extract<55:48>(v16214)
  t655 = extract<47:40>(v16214)
  t656 = extract<39:32>(v16214)
  t657 = extract<31:24>(v16214)
  t658 = extract<23:16>(v16214)
  t659 = extract<15:8>(v16214)
  t660 = extract<63:56>(v16227)
  t661 = extract<55:48>(v16227)
  t662 = extract<47:40>(v16227)
  t663 = extract<39:32>(v16227)
  t664 = extract<31:24>(v16227)
  t665 = extract<23:16>(v16227)
  t666 = extract<15:8>(v16227)
  t667 = extract<63:56>(v16240)
  t668 = extract<55:48>(v16240)
  t669 = extract<47:40>(v16240)
  t670 = extract<39:32>(v16240)
  t671 = extract<31:24>(v16240)
  t672 = extract<23:16>(v16240)
  t673 = extract<15:8>(v16240)
  t674 = extract<63:56>(v16253)
  t675 = extract<55:48>(v16253)
  t676 = extract<47:40>(v16253)
  t677 = extract<39:32>(v16253)
  t678 = extract<31:24>(v16253)
  t679 = extract<23:16>(v16253)
  t680 = extract<15:8>(v16253)
  t681 = extract<63:56>(v16266)
  t682 = extract<55:48>(v16266)
  t683 = extract<47:40>(v16266)
  t684 = extract<39:32>(v16266)
  t685 = extract<31:24>(v16266)
  t686 = extract<23:16>(v16266)
  t687 = extract<15:8>(v16266)
  t688 = extract<63:56>(v16279)
  t689 = extract<55:48>(v16279)
  t690 = extract<47:40>(v16279)
  t691 = extract<39:32>(v16279)
  t692 = extract<31:24>(v16279)
  t693 = extract<23:16>(v16279)
  t694 = extract<15:8>(v16279)
  t695 = (((extract<7:0>(v16083) + zext<?>(v16163)) - (((((~(v16139) & ~(v16143)) == 1) ? 0x1 : 0x0) | ((((~(v15992) & ~(v15996)) == 1) ? 0x1 : 0x0) & ((v16126 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v16090) & 0x38))) + 0x1c)
  t696 = zext<?>(v16325)
  t697 = extract<63:56>(v16412)
  t698 = extract<55:48>(v16412)
  t699 = extract<47:40>(v16412)
  t700 = extract<39:32>(v16412)
  t701 = extract<31:24>(v16412)
  t702 = extract<23:16>(v16412)
  t703 = extract<15:8>(v16412)
  t704 = extract<63:56>(v16525)
  t705 = extract<55:48>(v16525)
  t706 = extract<47:40>(v16525)
  t707 = extract<39:32>(v16525)
  t708 = extract<31:24>(v16525)
  t709 = extract<23:16>(v16525)
  t710 = extract<15:8>(v16525)
  t711 = extract<63:56>(v16780)
  t712 = extract<55:48>(v16780)
  t713 = extract<47:40>(v16780)
  t714 = extract<39:32>(v16780)
  t715 = extract<31:24>(v16780)
  t716 = extract<23:16>(v16780)
  t717 = extract<15:8>(v16780)
  t718 = extract<63:56>(v16786)
  t719 = extract<55:48>(v16786)
  t720 = extract<47:40>(v16786)
  t721 = extract<39:32>(v16786)
  t722 = extract<31:24>(v16786)
  t723 = extract<23:16>(v16786)
  t724 = extract<15:8>(v16786)
  t725 = extract<63:56>(v16792)
  t726 = extract<55:48>(v16792)
  t727 = extract<47:40>(v16792)
  t728 = extract<39:32>(v16792)
  t729 = extract<31:24>(v16792)
  t730 = extract<23:16>(v16792)
  t731 = extract<15:8>(v16792)
  t732 = extract<63:56>(v16800)
  t733 = extract<55:48>(v16800)
  t734 = extract<47:40>(v16800)
  t735 = extract<39:32>(v16800)
  t736 = extract<31:24>(v16800)
  t737 = extract<23:16>(v16800)
  t738 = extract<15:8>(v16800)
  t739 = extract<63:56>(v16812)
  t740 = extract<55:48>(v16812)
  t741 = extract<47:40>(v16812)
  t742 = extract<39:32>(v16812)
  t743 = extract<31:24>(v16812)
  t744 = extract<23:16>(v16812)
  t745 = extract<15:8>(v16812)
  t746 = extract<63:56>(v17080)
  t747 = extract<55:48>(v17080)
  t748 = extract<47:40>(v17080)
  t749 = extract<39:32>(v17080)
  t750 = extract<31:24>(v17080)
  t751 = extract<23:16>(v17080)
  t752 = extract<15:8>(v17080)
  t753 = extract<63:56>(v17127)
  t754 = extract<55:48>(v17127)
  t755 = extract<47:40>(v17127)
  t756 = extract<39:32>(v17127)
  t757 = extract<31:24>(v17127)
  t758 = extract<23:16>(v17127)
  t759 = extract<15:8>(v17127)
  t760 = extract<63:56>(v16830)
  t761 = extract<55:48>(v16830)
  t762 = extract<47:40>(v16830)
  t763 = extract<39:32>(v16830)
  t764 = extract<31:24>(v16830)
  t765 = extract<23:16>(v16830)
  t766 = extract<15:8>(v16830)
  t767 = extract<63:56>(v16810)
  t768 = extract<55:48>(v16810)
  t769 = extract<47:40>(v16810)
  t770 = extract<39:32>(v16810)
  t771 = extract<31:24>(v16810)
  t772 = extract<23:16>(v16810)
  t773 = extract<15:8>(v16810)
  t774 = extract<63:56>(v17205)
  t775 = extract<55:48>(v17205)
  t776 = extract<47:40>(v17205)
  t777 = extract<39:32>(v17205)
  t778 = extract<31:24>(v17205)
  t779 = extract<23:16>(v17205)
  t780 = extract<15:8>(v17205)
  t781 = extract<63:56>(v16814)
  t782 = extract<55:48>(v16814)
  t783 = extract<47:40>(v16814)
  t784 = extract<39:32>(v16814)
  t785 = extract<31:24>(v16814)
  t786 = extract<23:16>(v16814)
  t787 = extract<15:8>(v16814)
  t788 = extract<63:56>(v16816)
  t789 = extract<55:48>(v16816)
  t790 = extract<47:40>(v16816)
  t791 = extract<39:32>(v16816)
  t792 = extract<31:24>(v16816)
  t793 = extract<23:16>(v16816)
  t794 = extract<15:8>(v16816)
  t795 = extract<63:56>(v16818)
  t796 = extract<55:48>(v16818)
  t797 = extract<47:40>(v16818)
  t798 = extract<39:32>(v16818)
  t799 = extract<31:24>(v16818)
  t800 = extract<23:16>(v16818)
  t801 = extract<15:8>(v16818)
  t802 = extract<63:56>(v16822)
  t803 = extract<55:48>(v16822)
  t804 = extract<47:40>(v16822)
  t805 = extract<39:32>(v16822)
  t806 = extract<31:24>(v16822)
  t807 = extract<23:16>(v16822)
  t808 = extract<15:8>(v16822)
  t809 = extract<63:56>(v16824)
  t810 = extract<55:48>(v16824)
  t811 = extract<47:40>(v16824)
  t812 = extract<39:32>(v16824)
  t813 = extract<31:24>(v16824)
  t814 = extract<23:16>(v16824)
  t815 = extract<15:8>(v16824)
  t816 = extract<63:56>(v17202)
  t817 = extract<55:48>(v17202)
  t818 = extract<47:40>(v17202)
  t819 = extract<39:32>(v17202)
  t820 = extract<31:24>(v17202)
  t821 = extract<23:16>(v17202)
  t822 = extract<15:8>(v17202)
  t823 = extract<63:56>(v16832)
  t824 = extract<55:48>(v16832)
  t825 = extract<47:40>(v16832)
  t826 = extract<39:32>(v16832)
  t827 = extract<31:24>(v16832)
  t828 = extract<23:16>(v16832)
  t829 = extract<15:8>(v16832)
  t830 = extract<63:56>(v16836)
  t831 = extract<55:48>(v16836)
  t832 = extract<47:40>(v16836)
  t833 = extract<39:32>(v16836)
  t834 = extract<31:24>(v16836)
  t835 = extract<23:16>(v16836)
  t836 = extract<15:8>(v16836)
  t837 = concat(v16893, v16894, v16895, v16896, v16897, v16898, v16899, v16900, v16874, v16875, v16876, v16877, v16878, v16879, v16880, v16881)
  t838 = concat(v16923, v16924, v16925, v16926, v16927, v16928, v16929, v16930, v16904, v16905, v16906, v16907, v16908, v16909, v16910, v16911)
  t839 = concat(v16964, v16965, v16966, v16967, v16968, v16969, v16970, v16971, v16953, v16954, v16955, v16956, v16957, v16958, v16959, v16960)
  t840 = concat(v17070, v17071, v17072, v17073, v17074, v17075, v17076, v17077, v17032, v17033, v17034, v17035, v17036, v17037, v17038, v17039)
  t841 = concat(v17260, v17261, v17262, v17263, v17264, v17265, v17266, v17267, v17249, v17250, v17251, v17252, v17253, v17254, v17255, v17256)
  t842 = concat(v17282, v17283, v17284, v17285, v17286, v17287, v17288, v17289, v17271, v17272, v17273, v17274, v17275, v17276, v17277, v17278)
  t843 = concat(v17312, v17313, v17314, v17315, v17316, v17317, v17318, v17319, v17293, v17294, v17295, v17296, v17297, v17298, v17299, v17300)
  t844 = concat(v17323, v17324, v17325, v17326, v17327, v17328, v17329, v17330, v17304, v17305, v17306, v17307, v17308, v17309, v17310, v17311)
  t845 = concat(v17353, v17354, v17355, v17356, v17357, v17358, v17359, v17360, v17334, v17335, v17336, v17337, v17338, v17339, v17340, v17341)
  t846 = concat(v17383, v17384, v17385, v17386, v17387, v17388, v17389, v17390, v17364, v17365, v17366, v17367, v17368, v17369, v17370, v17371)
  t847 = concat(v17413, v17414, v17415, v17416, v17417, v17418, v17419, v17420, v17394, v17395, v17396, v17397, v17398, v17399, v17400, v17401)
  t848 = concat(v17424, v17425, v17426, v17427, v17428, v17429, v17430, v17431, v17405, v17406, v17407, v17408, v17409, v17410, v17411, v17412)
  t849 = extract<63:56>(v18543)
  t850 = extract<55:48>(v18543)
  t851 = extract<47:40>(v18543)
  t852 = extract<39:32>(v18543)
  t853 = extract<31:24>(v18543)
  t854 = extract<23:16>(v18543)
  t855 = extract<15:8>(v18543)
  t856 = extract<63:56>(v18551)
  t857 = extract<55:48>(v18551)
  t858 = extract<47:40>(v18551)
  t859 = extract<39:32>(v18551)
  t860 = extract<31:24>(v18551)
  t861 = extract<23:16>(v18551)
  t862 = extract<15:8>(v18551)
  t863 = extract<63:56>(v18549)
  t864 = extract<55:48>(v18549)
  t865 = extract<47:40>(v18549)
  t866 = extract<39:32>(v18549)
  t867 = extract<31:24>(v18549)
  t868 = extract<23:16>(v18549)
  t869 = extract<15:8>(v18549)
  t870 = extract<63:56>(v18627)
  t871 = extract<55:48>(v18627)
  t872 = extract<47:40>(v18627)
  t873 = extract<39:32>(v18627)
  t874 = extract<31:24>(v18627)
  t875 = extract<23:16>(v18627)
  t876 = extract<15:8>(v18627)
  t877 = extract<63:56>(v18553)
  t878 = extract<55:48>(v18553)
  t879 = extract<47:40>(v18553)
  t880 = extract<39:32>(v18553)
  t881 = extract<31:24>(v18553)
  t882 = extract<23:16>(v18553)
  t883 = extract<15:8>(v18553)
  t884 = extract<63:56>(v18541)
  t885 = extract<55:48>(v18541)
  t886 = extract<47:40>(v18541)
  t887 = extract<39:32>(v18541)
  t888 = extract<31:24>(v18541)
  t889 = extract<23:16>(v18541)
  t890 = extract<15:8>(v18541)
  t891 = extract<63:56>(v18743)
  t892 = extract<55:48>(v18743)
  t893 = extract<47:40>(v18743)
  t894 = extract<39:32>(v18743)
  t895 = extract<31:24>(v18743)
  t896 = extract<23:16>(v18743)
  t897 = extract<15:8>(v18743)
  t898 = extract<63:56>(v18775)
  t899 = extract<55:48>(v18775)
  t900 = extract<47:40>(v18775)
  t901 = extract<39:32>(v18775)
  t902 = extract<31:24>(v18775)
  t903 = extract<23:16>(v18775)
  t904 = extract<15:8>(v18775)
  t905 = extract<63:56>(v18773)
  t906 = extract<55:48>(v18773)
  t907 = extract<47:40>(v18773)
  t908 = extract<39:32>(v18773)
  t909 = extract<31:24>(v18773)
  t910 = extract<23:16>(v18773)
  t911 = extract<15:8>(v18773)
  t912 = extract<7:0>(v18939)
  t913 = (0x2 * extract<7:0>(v18939))
  t914 = (0x3 * extract<7:0>(v18939))
  t915 = (0x4 * extract<7:0>(v18939))
  t916 = (0x5 * extract<7:0>(v18939))
  t917 = (0x6 * extract<7:0>(v18939))
  t918 = (0x7 * extract<7:0>(v18939))
  t919 = (0x8 * extract<7:0>(v18939))
  t920 = (0x9 * extract<7:0>(v18939))
  t921 = (0xa * extract<7:0>(v18939))
  t922 = (0xb * extract<7:0>(v18939))
  t923 = (0xc * extract<7:0>(v18939))
  t924 = (0xd * extract<7:0>(v18939))
  t925 = (0xe * extract<7:0>(v18939))
  t926 = (0xf * extract<7:0>(v18939))
  t927 = (0x10 * extract<7:0>(v18939))
  t928 = (0x11 * extract<7:0>(v18939))
  t929 = (0x12 * extract<7:0>(v18939))
  t930 = (0x13 * extract<7:0>(v18939))
  t931 = (0x14 * extract<7:0>(v18939))
  t932 = (0x15 * extract<7:0>(v18939))
  t933 = (0x16 * extract<7:0>(v18939))
  t934 = (0x17 * extract<7:0>(v18939))
  t935 = (0x18 * extract<7:0>(v18939))
  t936 = (0x19 * extract<7:0>(v18939))
  t937 = (0x1a * extract<7:0>(v18939))
  t938 = (0x1b * extract<7:0>(v18939))
  t939 = (0x1c * extract<7:0>(v18939))
  t940 = (0x1d * extract<7:0>(v18939))
  t941 = (0x1e * extract<7:0>(v18939))
  t942 = (0x1f * extract<7:0>(v18939))
  t943 = (0x20 * extract<7:0>(v18939))
  t944 = (0x21 * extract<7:0>(v18939))
  t945 = (0x22 * extract<7:0>(v18939))
  t946 = (0x23 * extract<7:0>(v18939))
  t947 = (0x24 * extract<7:0>(v18939))
  t948 = (0x25 * extract<7:0>(v18939))
  t949 = (0x26 * extract<7:0>(v18939))
  t950 = (0x27 * extract<7:0>(v18939))
  t951 = (0x28 * extract<7:0>(v18939))
  t952 = (0x29 * extract<7:0>(v18939))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401e1364: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418b22a0: mov rbp, rsp
    rbp = v2770;

    // 0x1418b22aa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1418b22b5: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1418b22cd: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1418b2307: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1418b2316: mov rdx, r15
    rdx = v2877;

    // 0x1418b2320: mov rcx, rdx
    rcx = v2881;

    // 0x1418b2333: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1418b233f: imul rdx, r11
    rdx = v2912;

    // 0x1418b2350: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418b235f: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1418b236e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1418b237d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1418b238c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1418b23b9: mov ecx, dword ptr [r12 + 0x150]
    rcx = t1;

    // 0x1418b23c4: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1418b23d3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1418b23e2: mov rbx, qword ptr [r12 + 0x30]
    rbx = v2050;

    // 0x1418b2409: mov rax, r15
    rax = v2877;

    // 0x1418b241c: mov r8, rdi
    r8 = v2875;

    // 0x1418b2436: mov r14, r8
    r14 = v3139;

    // 0x1418b2443: add rbx, r14
    rbx = t2;

    // 0x1418b2473: mov r14, rbx
    r14 = v3243;

    // 0x1418b2494: imul rdx, r13
    rdx = v3129;

    // 0x1418b24bc: mov rdx, r15
    rdx = v2877;

    // 0x1418b24cf: imul rsi, r13
    rsi = v3327;

    // 0x1418b24f4: mov rdx, r15
    rdx = v2877;

    // 0x1418b2507: imul rsi, r13
    rsi = v3383;

    // 0x1418b252c: mov rdx, r15
    rdx = v2877;

    // 0x1418b253f: imul rsi, r13
    rsi = v3439;

    // 0x1418b2567: mov rdx, r15
    rdx = v2877;

    // 0x1418b257a: imul rsi, r13
    rsi = v3495;

    // 0x1418b25af: imul rsi, r13
    rsi = v3549;

    // 0x1418b25d4: mov rax, qword ptr [rbp - 0x30]
    rax = v2881;

    // 0x1418b25d8: mov rdx, rax
    rdx = v3593;

    // 0x1418b25eb: imul rsi, r13
    rsi = v3607;

    // 0x1418b25ef: mov rbx, rdi
    rbx = v2875;

    // 0x1418b2630: mov rdi, rax
    rdi = v3682;

    // 0x1418b2633: imul rdi, r11
    rdi = v3690;

    // 0x1418b263a: mov r11, qword ptr [rbp - 0xd0]
    r11 = v3003;

    // 0x1418b2641: add r8, r11
    r8 = v3696;

    // 0x1418b265a: imul r8, r14
    r8 = v3722;

    // 0x1418b2664: imul rax, r9
    rax = v3769;

    // 0x1418b2675: mov r8, r10
    r8 = v2831;

    // 0x1418b26ac: imul rsi, r14
    rsi = v3835;

    // 0x1418b26d7: mov rsi, r11
    rsi = v3704;

    // 0x1418b26f6: mov r15, rsi
    r15 = v3909;

    // 0x1418b26fd: mov rsi, rdx
    rsi = v3951;

    // 0x1418b2704: or rax, rsi
    rax = v3900;

    // 0x1418b2707: mov rdi, r11
    rdi = v3704;

    // 0x1418b272f: or rax, rsi
    rax = v4031;

    // 0x1418b273c: mov r10, r13
    r10 = v3277;

    // 0x1418b2746: imul rcx, r13
    rcx = v4047;

    // 0x1418b277a: or rsi, rax
    rsi = v4111;

    // 0x1418b2784: mov r15, rdi
    r15 = v3984;

    // 0x1418b2799: or rsi, rax
    rsi = v4199;

    // 0x1418b279c: mov rdx, rsi
    rdx = v4206;

    // 0x1418b27a6: mov r13, qword ptr [rbp - 0x10]
    r13 = v3405;

    // 0x1418b27ad: mov r9, qword ptr [rbp - 0x68]
    r9 = v3349;

    // 0x1418b27cc: mov rax, rbx
    rax = v4270;

    // 0x1418b27d2: imul rax, r10
    rax = v4274;

    // 0x1418b27e0: mov r10, r9
    r10 = v4230;

    // 0x1418b282e: mov r9, rdi
    r9 = v4407;

    // 0x1418b2893: mov rax, qword ptr [rbp - 0x140]
    rax = v2875;

    // 0x1418b289a: mov rdi, rbx
    rdi = v4270;

    // 0x1418b28c1: imul rax, qword ptr [rbp - 0x90]
    rax = v4643;

    // 0x1418b28c9: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3003;

    // 0x1418b28e3: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3909;

    // 0x1418b28e9: mov rsi, rdx
    rsi = v4687;

    // 0x1418b28f0: or rbx, rsi
    rbx = v4661;

    // 0x1418b2918: add rbx, rsi
    rbx = v4758;

    // 0x1418b291e: imul rbx, qword ptr [rbp - 0xc0]
    rbx = v4774;

    // 0x1418b2929: mov rax, r8
    rax = v4655;

    // 0x1418b298a: imul rbx, qword ptr [rbp - 0x108]
    rbx = v4929;

    // 0x1418b299c: imul rax, qword ptr [rbp - 0x1b0]
    rax = t3;

    // 0x1418b29ab: mov r15, qword ptr [rbp - 0x110]
    r15 = v3461;

    // 0x1418b2a2d: mov rax, qword ptr [rbp - 0xf8]
    rax = v4282;

    // 0x1418b2a34: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4206;

    // 0x1418b2a63: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3003;

    // 0x1418b2ac6: mov rdi, rsi
    rdi = v5309;

    // 0x1418b2b28: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4943;

    // 0x1418b2b2f: sub eax, esi
    rax = t4;

    // 0x1418b2b31: lea edx, [rcx + rax]
    rdx = t4;

    // 0x1418b2b34: add edx, 0x28800000
    rdx = t5;

    // 0x1418b2b44: mov r12, qword ptr [rbp - 0x50]
    r12 = v3799;

    // 0x1418b2b5c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3245;

    // 0x1418b2b63: imul edx, r8d
    rdx = t5;

    // 0x1418b2b67: add edx, esi
    rdx = t6;

    // 0x1418b2b69: imul rcx, qword ptr [rbp - 0x90]
    rcx = v5513;

    // 0x1418b2b71: mov rax, qword ptr [rbp - 0xd0]
    rax = v3003;

    // 0x1418b2b87: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3909;

    // 0x1418b2b94: or rdi, rsi
    rdi = v5546;

    // 0x1418b2ba0: mov rax, qword ptr [rbp - 0x70]
    rax = v3984;

    // 0x1418b2baa: mov rax, qword ptr [rbp - 0x40]
    rax = v4910;

    // 0x1418b2bcf: add rdi, rdx
    rdi = v5643;

    // 0x1418b2bd5: imul rdi, r8
    rdi = v5659;

    // 0x1418b2bdc: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3517;

    // 0x1418b2be2: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3293;

    // 0x1418b2bf2: mov rdx, r13
    rdx = v5683;

    // 0x1418b2c0b: imul rdi, qword ptr [rbp - 0x108]
    rdi = v5735;

    // 0x1418b2c62: mov rax, rdx
    rax = v5702;

    // 0x1418b2cdc: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3245;

    // 0x1418b2cf1: mov rax, qword ptr [rbp - 0x40]
    rax = v5716;

    // 0x1418b2d02: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3799;

    // 0x1418b2d09: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2881;

    // 0x1418b2d1d: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v6098;

    // 0x1418b2d5a: imul rcx, qword ptr [rbp - 0x90]
    rcx = v6149;

    // 0x1418b2d62: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3003;

    // 0x1418b2d7e: mov r11, qword ptr [rbp - 0x28]
    r11 = v3909;

    // 0x1418b2d86: mov rdi, rsi
    rdi = v6193;

    // 0x1418b2d8d: or r8, rdi
    r8 = v6167;

    // 0x1418b2d9e: mov r14, qword ptr [rbp - 0x70]
    r14 = v3984;

    // 0x1418b2dc0: add r8, rdi
    r8 = v6262;

    // 0x1418b2dc6: imul r8, r10
    r8 = v6278;

    // 0x1418b2dca: mov r12, r10
    r12 = v6050;

    // 0x1418b2dd2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3571;

    // 0x1418b2df6: mov r10, qword ptr [rbp - 0x108]
    r10 = v3224;

    // 0x1418b2dfd: imul r8, r10
    r8 = v6352;

    // 0x1418b2e1f: mov rbx, rsi
    rbx = v6302;

    // 0x1418b2e51: mov eax, dword ptr [rbp - 0x78]
    rax = t1;

    // 0x1418b2e54: sub edi, eax
    rdi = t7;

    // 0x1418b2e56: add edi, esi
    rdi = t8;

    // 0x1418b2e58: imul edi, r12d
    rdi = t8;

    // 0x1418b2e5c: add edi, eax
    rdi = t9;

    // 0x1418b2e64: mov rdi, r15
    rdi = v6161;

    // 0x1418b2e7d: mov rbx, r11
    rbx = v6191;

    // 0x1418b2e89: or r8, rax
    r8 = v6556;

    // 0x1418b2ebd: add r8, rax
    r8 = v6648;

    // 0x1418b2eca: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3799;

    // 0x1418b2ed5: imul r8, r12
    r8 = v6656;

    // 0x1418b2ee9: mov r9, rcx
    r9 = v6697;

    // 0x1418b2f2a: imul rdx, r10
    rdx = v6743;

    // 0x1418b2f42: imul r9, r10
    r9 = v6705;

    // 0x1418b2f5c: mov rdi, rbx
    rdi = v6575;

    // 0x1418b2f68: or rcx, rdi
    rcx = v6822;

    // 0x1418b2f71: mov rax, r14
    rax = v6234;

    // 0x1418b2f82: or rcx, rax
    rcx = v6897;

    // 0x1418b2f8c: mov rax, r11
    rax = v6646;

    // 0x1418b2f92: imul rax, qword ptr [rbp - 0xb8]
    rax = v6924;

    // 0x1418b2fa1: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3293;

    // 0x1418b2fa8: mov r13, qword ptr [rbp - 0x20]
    r13 = v3571;

    // 0x1418b2fb0: mov r15, qword ptr [rbp - 0x38]
    r15 = v3517;

    // 0x1418b2fb8: mov r8, qword ptr [rbp - 0x110]
    r8 = v3461;

    // 0x1418b2fbf: mov r10, qword ptr [rbp - 0x88]
    r10 = v3650;

    // 0x1418b2fca: mov r11, qword ptr [rbp - 0x10]
    r11 = v3405;

    // 0x1418b2fe4: mov r9, r8
    r9 = v6957;

    // 0x1418b2ffc: mov r14, r10
    r14 = v6959;

    // 0x1418b3015: mov r10, qword ptr [rbp - 0x68]
    r10 = v3349;

    // 0x1418b3076: mov rdi, r10
    rdi = v7116;

    // 0x1418b307b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4889;

    // 0x1418b30b0: mov r8, r15
    r8 = v6953;

    // 0x1418b3100: mov rax, r8
    rax = v7434;

    // 0x1418b311c: mov r8, r11
    r8 = v7441;

    // 0x1418b31b5: mov rax, qword ptr [rbp - 0x88]
    rax = v3650;

    // 0x1418b31ce: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7051;

    // 0x1418b31de: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7128;

    // 0x1418b31ee: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7197;

    // 0x1418b31fe: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7256;

    // 0x1418b3211: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7307;

    // 0x1418b3224: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7364;

    // 0x1418b3234: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v7399;

    // 0x1418b3331: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3799;

    // 0x1418b333a: mov rdi, rdx
    rdi = v8551;

    // 0x1418b33ac: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7399;

    // 0x1418b33ec: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3650;

    // 0x1418b33f8: mov r8, qword ptr [rbp - 0x150]
    r8 = v6401;

    // 0x1418b3442: mov rax, qword ptr [rbp - 0x78]
    rax = v7971;

    // 0x1418b344f: mov r10, qword ptr [rbp - 0x40]
    r10 = v8003;

    // 0x1418b3465: mov r14, rax
    r14 = v9039;

    // 0x1418b347a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v5100;

    // 0x1418b34a6: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v4407;

    // 0x1418b34d8: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v5316;

    // 0x1418b34e4: mov r8, qword ptr [rbp - 0x70]
    r8 = v8035;

    // 0x1418b350b: mov rdx, r10
    rdx = v9020;

    // 0x1418b354f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8067;

    // 0x1418b35e7: mov r8, qword ptr [rbp - 0x128]
    r8 = v5859;

    // 0x1418b35fa: mov r11, rcx
    r11 = v9652;

    // 0x1418b363b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v8143;

    // 0x1418b3659: mov rax, r8
    rax = v9632;

    // 0x1418b3685: mov r8, qword ptr [rbp - 0x28]
    r8 = v8099;

    // 0x1418b3712: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8815;

    // 0x1418b3749: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7399;

    // 0x1418b3aa4: mov r8, rdi
    r8 = v11501;

    // 0x1418b3b05: mov r9, qword ptr [rbp - 0x178]
    r9 = v3095;

    // 0x1418b3b0c: mov rdi, r9
    rdi = v11786;

    // 0x1418b3b0f: xor rdi, rsi
    rdi = v11784;

    // 0x1418b3b16: mov rcx, rdi
    rcx = v11797;

    // 0x1418b3b1d: mov rdx, rdi
    rdx = v11797;

    // 0x1418b3b34: mov r8, r9
    r8 = v11786;

    // 0x1418b3b37: mov r11, r9
    r11 = v11786;

    // 0x1418b3b3a: xor r8, rdi
    r8 = v11833;

    // 0x1418b3b41: mov rcx, r8
    rcx = v11846;

    // 0x1418b3b48: mov r9, r8
    r9 = v11846;

    // 0x1418b3b5d: mov r8, r9
    r8 = v11886;

    // 0x1418b3b6a: mov rdi, r11
    rdi = v11837;

    // 0x1418b3b6d: xor rdi, rsi
    rdi = v11892;

    // 0x1418b3b74: mov rcx, rdi
    rcx = v11903;

    // 0x1418b3b7b: mov r9, rdi
    r9 = v11903;

    // 0x1418b3bd7: mov rdi, r11
    rdi = v11837;

    // 0x1418b3bda: xor rdi, rax
    rdi = v12032;

    // 0x1418b3be1: mov rcx, rdi
    rcx = v12043;

    // 0x1418b3be8: mov r9, rdi
    r9 = v12043;

    // 0x1418b3c25: mov r9, r11
    r9 = v11837;

    // 0x1418b3c28: xor r9, r8
    r9 = v12135;

    // 0x1418b3c2f: mov rcx, r9
    rcx = v12146;

    // 0x1418b3c36: mov r10, r9
    r10 = v12146;

    // 0x1418b3c6d: mov rbx, rax
    rbx = v12227;

    // 0x1418b3c7e: mov r11, qword ptr [rbp - 0x130]
    r11 = v3065;

    // 0x1418b3c85: mov r8, r11
    r8 = v12249;

    // 0x1418b3c88: xor r8, rdx
    r8 = t10;

    // 0x1418b3c8b: imul r8, rdx
    r8 = t11;

    // 0x1418b3c8f: mov rcx, r8
    rcx = v12260;

    // 0x1418b3c92: shr rcx, 0x3c
    rcx = t12;

    // 0x1418b3c96: mov rdi, r8
    rdi = v12260;

    // 0x1418b3c99: shr rdi, 0x20
    rdi = t13;

    // 0x1418b3c9d: shr rdi, cl
    rdi = t14;

    // 0x1418b3ca0: xor rdi, r8
    rdi = t15;

    // 0x1418b3cad: mov r10, r11
    r10 = v12249;

    // 0x1418b3cb0: xor r10, r9
    r10 = t16;

    // 0x1418b3cb3: imul r10, r9
    r10 = t17;

    // 0x1418b3cb7: mov rcx, r10
    rcx = v12307;

    // 0x1418b3cba: shr rcx, 0x3c
    rcx = t18;

    // 0x1418b3cbe: mov r8, r10
    r8 = v12307;

    // 0x1418b3cc1: shr r8, 0x20
    r8 = t19;

    // 0x1418b3cc5: shr r8, cl
    r8 = t20;

    // 0x1418b3cc8: imul rdi, rdx
    rdi = t21;

    // 0x1418b3ccc: xor r8, r10
    r8 = t22;

    // 0x1418b3ccf: imul r8, r9
    r8 = t23;

    // 0x1418b3cd3: xor r8, rdi
    r8 = t24;

    // 0x1418b3ce0: mov r9, r11
    r9 = v12249;

    // 0x1418b3ce3: xor r9, rdx
    r9 = t25;

    // 0x1418b3ce6: imul r9, rdx
    r9 = t26;

    // 0x1418b3cea: mov rcx, r9
    rcx = v12369;

    // 0x1418b3ced: shr rcx, 0x3c
    rcx = t27;

    // 0x1418b3cf1: mov r10, r9
    r10 = v12369;

    // 0x1418b3cf4: shr r10, 0x20
    r10 = t28;

    // 0x1418b3cf8: shr r10, cl
    r10 = t29;

    // 0x1418b3d05: xor rax, r8
    rax = t30;

    // 0x1418b3d0f: xor r10, r9
    r10 = t31;

    // 0x1418b3d12: imul r10, rdx
    r10 = t32;

    // 0x1418b3d16: xor r10, rdi
    r10 = t33;

    // 0x1418b3d23: xor rdx, r10
    rdx = t34;

    // 0x1418b3d31: mov r12, qword ptr [rbp - 0x50]
    r12 = v3799;

    // 0x1418b3d38: mov rbx, qword ptr [rbp - 0x90]
    rbx = v2873;

    // 0x1418b3d4f: sub r10, rsi
    r10 = v12484;

    // 0x1418b3d52: imul r10, rcx
    r10 = v12486;

    // 0x1418b3d56: mov rcx, rax
    rcx = v12400;

    // 0x1418b3d59: or rcx, rdx
    rcx = t35;

    // 0x1418b3d5c: sete dl
    rdx = t36;

    // 0x1418b3d69: mov r9, r11
    r9 = v12249;

    // 0x1418b3d6c: mov rax, r11
    rax = v12249;

    // 0x1418b3d6f: xor r9, r8
    r9 = t37;

    // 0x1418b3d72: imul r9, r8
    r9 = t38;

    // 0x1418b3d76: mov rcx, r9
    rcx = v12522;

    // 0x1418b3d79: shr rcx, 0x3c
    rcx = t39;

    // 0x1418b3d7d: mov r11, r9
    r11 = v12522;

    // 0x1418b3d80: shr r11, 0x20
    r11 = t40;

    // 0x1418b3d84: shr r11, cl
    r11 = t41;

    // 0x1418b3d87: xor r11, r9
    r11 = t42;

    // 0x1418b3d8a: imul r11, r8
    r11 = t43;

    // 0x1418b3d8e: mov rcx, rbx
    rcx = v12464;

    // 0x1418b3d91: and cl, dl
    rcx = t44;

    // 0x1418b3d93: xor r11, rdi
    r11 = t45;

    // 0x1418b3da0: xor rdx, r11
    rdx = t46;

    // 0x1418b3db0: sete r8b
    r8 = t47;

    // 0x1418b3db4: movzx ecx, cl
    rcx = t48;

    // 0x1418b3db7: and r8d, ecx
    r8 = t49;

    // 0x1418b3dba: mov rdx, r8
    rdx = v12607;

    // 0x1418b3dcb: mov r9, rax
    r9 = v12513;

    // 0x1418b3dce: xor r9, r8
    r9 = t50;

    // 0x1418b3dd1: imul r9, r8
    r9 = t51;

    // 0x1418b3dd5: mov rcx, r9
    rcx = v12638;

    // 0x1418b3dd8: shr rcx, 0x3c
    rcx = t52;

    // 0x1418b3ddc: mov r11, r9
    r11 = v12638;

    // 0x1418b3ddf: shr r11, 0x20
    r11 = t53;

    // 0x1418b3de3: shr r11, cl
    r11 = t54;

    // 0x1418b3de6: xor r11, r9
    r11 = t55;

    // 0x1418b3de9: imul r11, r8
    r11 = t56;

    // 0x1418b3ded: xor r11, rdi
    r11 = t57;

    // 0x1418b3df7: add r10, rsi
    r10 = v12494;

    // 0x1418b3dfa: mov rcx, r11
    rcx = v12678;

    // 0x1418b3dfd: sub rcx, r10
    rcx = t58;

    // 0x1418b3e0a: add rsi, rcx
    rsi = t59;

    // 0x1418b3e0d: imul rsi, rdx
    rsi = t60;

    // 0x1418b3e1b: mov r14, qword ptr [rbp - 0x208]
    r14 = v2818;

    // 0x1418b3e22: mov r9, r14
    r9 = v12730;

    // 0x1418b3e2c: mov rcx, r9
    rcx = v12741;

    // 0x1418b3e33: mov r8, r9
    r8 = v12741;

    // 0x1418b3e3d: add rsi, r10
    rsi = t61;

    // 0x1418b3e51: mov r9, r14
    r9 = v12730;

    // 0x1418b3e5b: mov rcx, r9
    rcx = v12800;

    // 0x1418b3e62: mov r10, r9
    r10 = v12800;

    // 0x1418b3e8d: mov r11, r14
    r11 = v12730;

    // 0x1418b3e97: mov rcx, r11
    rcx = v12867;

    // 0x1418b3e9e: mov r9, r11
    r9 = v12867;

    // 0x1418b3ebc: mov r11, r14
    r11 = v12730;

    // 0x1418b3ec6: mov rcx, r11
    rcx = v12925;

    // 0x1418b3ecd: mov rbx, r11
    rbx = v12925;

    // 0x1418b3ed4: shr rbx, cl
    rbx = v12940;

    // 0x1418b3efe: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3245;

    // 0x1418b3f0b: mov rax, r12
    rax = v12460;

    // 0x1418b3f18: sub rdi, rsi
    rdi = t62;

    // 0x1418b3f25: imul rdi, rdx
    rdi = v13012;

    // 0x1418b3f43: mov r11, r14
    r11 = v12730;

    // 0x1418b3f4d: mov rcx, r11
    rcx = v13066;

    // 0x1418b3f54: mov r10, r11
    r10 = v13066;

    // 0x1418b3f68: sub r10, rsi
    r10 = t63;

    // 0x1418b3f6b: sub r10, rdi
    r10 = t64;

    // 0x1418b3f78: add r8, r10
    r8 = t65;

    // 0x1418b3f85: mov r15, qword ptr [rbp - 0x168]
    r15 = v2920;

    // 0x1418b3f8c: mov r11, r15
    r11 = v13141;

    // 0x1418b3f8f: xor r11, r9
    r11 = t66;

    // 0x1418b3f92: imul r11, r9
    r11 = t67;

    // 0x1418b3f96: mov rcx, r11
    rcx = v13152;

    // 0x1418b3f99: shr rcx, 0x3c
    rcx = t68;

    // 0x1418b3f9d: mov r10, r11
    r10 = v13152;

    // 0x1418b3fa0: shr r10, 0x20
    r10 = t69;

    // 0x1418b3fa4: shr r10, cl
    r10 = t70;

    // 0x1418b3fa7: xor r10, r11
    r10 = t71;

    // 0x1418b3fb4: mov r14, r15
    r14 = v13141;

    // 0x1418b3fb7: xor r14, rbx
    r14 = t72;

    // 0x1418b3fba: imul r14, rbx
    r14 = t73;

    // 0x1418b3fbe: mov rcx, r14
    rcx = v13199;

    // 0x1418b3fc1: shr rcx, 0x3c
    rcx = t74;

    // 0x1418b3fc5: mov r11, r14
    r11 = v13199;

    // 0x1418b3fc8: shr r11, 0x20
    r11 = t75;

    // 0x1418b3fcc: shr r11, cl
    r11 = t76;

    // 0x1418b3fcf: imul r10, r9
    r10 = t77;

    // 0x1418b3fd3: xor r11, r14
    r11 = t78;

    // 0x1418b3fd6: imul r11, rbx
    r11 = t79;

    // 0x1418b3fda: xor r11, r10
    r11 = t80;

    // 0x1418b3fe7: mov rbx, r15
    rbx = v13141;

    // 0x1418b3fea: xor rbx, r9
    rbx = t81;

    // 0x1418b3fed: imul rbx, r9
    rbx = t82;

    // 0x1418b3ff1: mov rcx, rbx
    rcx = v13261;

    // 0x1418b3ff4: shr rcx, 0x3c
    rcx = t83;

    // 0x1418b3ff8: mov r14, rbx
    r14 = v13261;

    // 0x1418b3ffb: shr r14, 0x20
    r14 = t84;

    // 0x1418b3fff: shr r14, cl
    r14 = t85;

    // 0x1418b400c: xor rcx, r11
    rcx = t86;

    // 0x1418b400f: xor r14, rbx
    r14 = t87;

    // 0x1418b4012: imul r14, r9
    r14 = t88;

    // 0x1418b4016: xor r14, r10
    r14 = t89;

    // 0x1418b4023: xor r11, r14
    r11 = t90;

    // 0x1418b4026: or r11, rcx
    r11 = t91;

    // 0x1418b4033: mov rbx, r15
    rbx = v13141;

    // 0x1418b4036: xor rbx, r9
    rbx = t92;

    // 0x1418b4039: imul rbx, r9
    rbx = t93;

    // 0x1418b403d: mov rcx, rbx
    rcx = v13344;

    // 0x1418b4040: shr rcx, 0x3c
    rcx = t94;

    // 0x1418b4044: mov r14, rbx
    r14 = v13344;

    // 0x1418b4047: shr r14, 0x20
    r14 = t95;

    // 0x1418b404b: shr r14, cl
    r14 = t96;

    // 0x1418b404e: xor r14, rbx
    r14 = t97;

    // 0x1418b4051: imul r14, r9
    r14 = t98;

    // 0x1418b4055: xor r14, r10
    r14 = t99;

    // 0x1418b4062: xor rcx, r14
    rcx = t100;

    // 0x1418b406b: mov r13, qword ptr [rbp - 0x108]
    r13 = v3224;

    // 0x1418b4075: lea rdx, [rdi + r8]
    rdx = v13033;

    // 0x1418b4079: add rdx, rsi
    rdx = t101;

    // 0x1418b4086: sub r9, rdx
    r9 = t102;

    // 0x1418b4090: imul r9, rax
    r9 = v13427;

    // 0x1418b4096: or rcx, r11
    rcx = t103;

    // 0x1418b4099: sete al
    rax = t104;

    // 0x1418b40a6: mov r14, r15
    r14 = v13141;

    // 0x1418b40a9: xor r14, r11
    r14 = t105;

    // 0x1418b40ac: imul r14, r11
    r14 = t106;

    // 0x1418b40b0: mov rcx, r14
    rcx = v13479;

    // 0x1418b40b3: shr rcx, 0x3c
    rcx = t107;

    // 0x1418b40b7: mov rbx, r14
    rbx = v13479;

    // 0x1418b40ba: shr rbx, 0x20
    rbx = t108;

    // 0x1418b40be: shr rbx, cl
    rbx = t109;

    // 0x1418b40c1: and eax, r13d
    rax = t110;

    // 0x1418b40c4: xor rbx, r14
    rbx = t111;

    // 0x1418b40c7: imul rbx, r11
    rbx = t112;

    // 0x1418b40cb: xor rbx, r10
    rbx = t113;

    // 0x1418b40ce: sub rbx, rsi
    rbx = t114;

    // 0x1418b40d1: sub rbx, rdi
    rbx = t115;

    // 0x1418b40d4: sub rbx, r8
    rbx = v13542;

    // 0x1418b40d7: sub rbx, r9
    rbx = t116;

    // 0x1418b40e4: add rcx, rbx
    rcx = t117;

    // 0x1418b40e7: add rdx, qword ptr [rbp - 0x1c0]
    rdx = t118;

    // 0x1418b40ee: add rdx, r9
    rdx = t119;

    // 0x1418b40f1: mov r8, rax
    r8 = v13509;

    // 0x1418b40fb: imul rcx, rax
    rcx = t120;

    // 0x1418b40ff: add rdx, rcx
    rdx = t121;

    // 0x1418b4109: mov r10, qword ptr [rbp - 0x30]
    r10 = v12607;

    // 0x1418b410d: mov rcx, r10
    rcx = v13628;

    // 0x1418b4117: or rcx, r12
    rcx = v13630;

    // 0x1418b411a: mov r15, qword ptr [rbp - 0x90]
    r15 = v13020;

    // 0x1418b4121: mov rsi, r15
    rsi = v13650;

    // 0x1418b4124: mov r11, qword ptr [rbp - 0x10]
    r11 = v12466;

    // 0x1418b412b: or rsi, rcx
    rsi = t122;

    // 0x1418b412e: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3065;

    // 0x1418b4135: mov rax, qword ptr [rbp - 0x50]
    rax = v3799;

    // 0x1418b413b: shr rdx, cl
    rdx = t123;

    // 0x1418b413e: mov rdi, qword ptr [rbp - 0x238]
    rdi = v2805;

    // 0x1418b4145: sub rdi, rdx
    rdi = t124;

    // 0x1418b4148: mov r13, qword ptr [rbp - 0x20]
    r13 = v12227;

    // 0x1418b414c: or rsi, r13
    rsi = v13663;

    // 0x1418b414f: imul rsi, rdi
    rsi = t125;

    // 0x1418b4160: mov r14, qword ptr [rbp - 0x140]
    r14 = v2875;

    // 0x1418b416a: sub rdi, rdx
    rdi = t126;

    // 0x1418b4174: sub rdi, rsi
    rdi = t127;

    // 0x1418b4181: add r9, rdi
    r9 = t128;

    // 0x1418b4184: mov rcx, r8
    rcx = v13592;

    // 0x1418b4187: mov rbx, qword ptr [rbp - 0x28]
    rbx = v13435;

    // 0x1418b418b: or rcx, rbx
    rcx = t129;

    // 0x1418b4192: add rsi, rdx
    rsi = t130;

    // 0x1418b4195: imul r9, rcx
    r9 = t131;

    // 0x1418b4199: add r9, rsi
    r9 = t132;

    // 0x1418b41ad: add rdi, qword ptr [rbp - 0x220]
    rdi = t133;

    // 0x1418b41b4: mov rcx, r13
    rcx = v13693;

    // 0x1418b41c8: mov r8, qword ptr [rbp - 0x228]
    r8 = v3169;

    // 0x1418b41d2: sub r8, rcx
    r8 = v13840;

    // 0x1418b41e2: imul rsi, r11
    rsi = v13860;

    // 0x1418b41e6: mov r13, r11
    r13 = v13654;

    // 0x1418b41e9: sub r9, rcx
    r9 = v13842;

    // 0x1418b41fc: mov r9, qword ptr [rbp - 0x230]
    r9 = v3149;

    // 0x1418b4206: sub rdi, rcx
    rdi = v13817;

    // 0x1418b4209: add r9, rcx
    r9 = v13902;

    // 0x1418b420c: sub rdi, rsi
    rdi = t134;

    // 0x1418b4212: imul r8, r10
    r8 = t135;

    // 0x1418b4216: mov rdx, r10
    rdx = v13628;

    // 0x1418b4219: sub rdi, r8
    rdi = t136;

    // 0x1418b421c: add r9, r8
    r9 = t137;

    // 0x1418b4229: add r10, r9
    r10 = t138;

    // 0x1418b422c: or rbx, r15
    rbx = v13764;

    // 0x1418b422f: or r12, qword ptr [rbp - 0x108]
    r12 = v13509;

    // 0x1418b4236: mov rcx, r12
    rcx = v13981;

    // 0x1418b4239: or rcx, rbx
    rcx = t139;

    // 0x1418b423c: imul rdi, rcx
    rdi = t140;

    // 0x1418b4240: add r10, rdi
    r10 = t141;

    // 0x1418b424a: mov edi, dword ptr [rbp - 0x130]
    rdi = t142;

    // 0x1418b4256: mov r10, rdi
    r10 = v14021;

    // 0x1418b4259: or r10, r9
    r10 = t143;

    // 0x1418b425c: add r9, rdi
    r9 = t144;

    // 0x1418b425f: neg r10
    r10 = t145;

    // 0x1418b4262: add r10, rdi
    r10 = t146;

    // 0x1418b4265: add r10, 0x7ffffff
    r10 = t147;

    // 0x1418b4272: seta r11b
    r11 = t148;

    // 0x1418b4279: sbb r11d, 0
    r11 = t149;

    // 0x1418b4287: and rdi, r10
    rdi = t150;

    // 0x1418b428a: shl r11, 0x24
    r11 = t151;

    // 0x1418b428e: or rdi, r11
    rdi = t152;

    // 0x1418b4291: or rbx, r13
    rbx = v13974;

    // 0x1418b4294: or rbx, r12
    rbx = t153;

    // 0x1418b4297: mov r8, qword ptr [rbp - 0x170]
    r8 = v2990;

    // 0x1418b429e: sub r8, rdi
    r8 = t154;

    // 0x1418b42a1: mov rax, qword ptr [rbp - 0x60]
    rax = v12106;

    // 0x1418b42a5: or rax, rbx
    rax = t155;

    // 0x1418b42a8: or rbx, rdx
    rbx = t156;

    // 0x1418b42b2: mov r9, qword ptr [rbp - 0x20]
    r9 = v12227;

    // 0x1418b42b6: or rbx, r9
    rbx = v14156;

    // 0x1418b42b9: imul rbx, r8
    rbx = t157;

    // 0x1418b42bd: add rbx, rdi
    rbx = t158;

    // 0x1418b42ce: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3003;

    // 0x1418b42d9: mov rdi, r9
    rdi = v14174;

    // 0x1418b42dc: mov r14, r9
    r14 = v14174;

    // 0x1418b42f1: add r9, rsi
    r9 = v14210;

    // 0x1418b42fe: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3799;

    // 0x1418b430f: mov r8, r10
    r8 = v14208;

    // 0x1418b4316: add r8, rsi
    r8 = v14240;

    // 0x1418b433b: add rdi, rsi
    rdi = v14271;

    // 0x1418b433e: add r11, rsi
    r11 = v14265;

    // 0x1418b4341: mov rsi, rdx
    rsi = v13946;

    // 0x1418b4344: mov r8, rdx
    r8 = v13946;

    // 0x1418b4347: or r8, r13
    r8 = t159;

    // 0x1418b434a: imul rdi, r8
    rdi = t160;

    // 0x1418b434e: add r9, rdi
    r9 = v14317;

    // 0x1418b4351: sub r11, rdi
    r11 = t161;

    // 0x1418b4354: imul r11, rcx
    r11 = t162;

    // 0x1418b4358: add r11, r9
    r11 = t163;

    // 0x1418b4362: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12210;

    // 0x1418b436d: or rax, rdx
    rax = t164;

    // 0x1418b4370: or rax, rsi
    rax = t165;

    // 0x1418b437d: imul rsi, rax
    rsi = t166;

    // 0x1418b438b: add rax, rsi
    rax = t167;

    // 0x1418b438e: imul rax, qword ptr [rbp - 0x240]
    rax = t168;

    // 0x1418b43a7: mov rdi, qword ptr [rbp - 0x248]
    rdi = v3029;

    // 0x1418b43be: mov rdx, qword ptr [rbp - 0x158]
    rdx = v12580;

    // 0x1418b43c5: or rdx, qword ptr [rbp - 0x160]
    rdx = t169;

    // 0x1418b43d5: or rdx, qword ptr [rbp - 0x98]
    rdx = t170;

    // 0x1418b43dc: setne dl
    rdx = t171;

    // 0x1418b43df: or dl, dil
    rdx = t171;

    // 0x1418b43e2: and dl, bl
    rdx = t172;

    // 0x1418b43e4: movzx edx, dl
    rdx = t173;

    // 0x1418b43e7: or rdx, rcx
    rdx = t174;

    // 0x1418b43ea: imul rdx, rsi
    rdx = t175;

    // 0x1418b43fb: add rcx, rdx
    rcx = t176;

    // 0x1418b4405: mov rax, r14
    rax = v14216;

    // 0x1418b4408: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3042;

    // 0x1418b4441: add r12, rdx
    r12 = v14546;

    // 0x1418b445b: mov r8, qword ptr [rbp - 0x110]
    r8 = v3461;

    // 0x1418b446d: add r13, rsi
    r13 = v14532;

    // 0x1418b4470: add r13, r12
    r13 = v14575;

    // 0x1418b44ae: mov rax, r8
    rax = v14600;

    // 0x1418b44bd: mov r8, rax
    r8 = v14742;

    // 0x1418b4548: mov rdi, qword ptr [rbp - 0x110]
    rdi = v14742;

    // 0x1418b4590: or r9, rax
    r9 = v15136;

    // 0x1418b45a1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v14546;

    // 0x1418b45a5: sub rdx, r12
    rdx = v15156;

    // 0x1418b45a8: mov rcx, rdx
    rcx = v15158;

    // 0x1418b45ab: sub rcx, qword ptr [rbp - 0x1b8]
    rcx = v15166;

    // 0x1418b45b2: add rcx, rax
    rcx = v15152;

    // 0x1418b45b5: imul rcx, qword ptr [rbp - 0x90]
    rcx = v15176;

    // 0x1418b45bd: add r13, rcx
    r13 = v15184;

    // 0x1418b45c3: mov rax, qword ptr [rbp - 0x48]
    rax = v13766;

    // 0x1418b45c7: or rax, qword ptr [rbp - 0xc0]
    rax = v15204;

    // 0x1418b45ce: imul rdx, rax
    rdx = t177;

    // 0x1418b45d2: add rdx, r13
    rdx = t178;

    // 0x1418b45d9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12227;

    // 0x1418b45dd: mov rcx, rsi
    rcx = v15236;

    // 0x1418b45e0: mov rdi, qword ptr [rbp - 0x168]
    rdi = v13676;

    // 0x1418b45f9: add rdx, rdi
    rdx = v15240;

    // 0x1418b45fc: mov rax, qword ptr [rbp - 0x130]
    rax = v3065;

    // 0x1418b4603: sub rax, rdi
    rax = t179;

    // 0x1418b4614: add rdi, rax
    rdi = v15262;

    // 0x1418b4617: imul rdi, qword ptr [rbp - 0x170]
    rdi = t180;

    // 0x1418b461f: add rdi, rdx
    rdi = t181;

    // 0x1418b4629: mov rcx, rsi
    rcx = v15236;

    // 0x1418b462c: mov rdi, qword ptr [rbp - 0x178]
    rdi = v3095;

    // 0x1418b466a: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3078;

    // 0x1418b4671: imul rcx, r12
    rcx = t182;

    // 0x1418b4675: sub r15, rdi
    r15 = v15323;

    // 0x1418b4678: add rcx, r15
    rcx = v15357;

    // 0x1418b467b: imul rcx, qword ptr [rbp - 0x10]
    rcx = v15369;

    // 0x1418b4687: sub r15, rcx
    r15 = t183;

    // 0x1418b468a: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4943;

    // 0x1418b4691: add rdi, r15
    rdi = t184;

    // 0x1418b4694: imul rdi, qword ptr [rbp - 0x30]
    rdi = t185;

    // 0x1418b4699: mov rax, r15
    rax = v15392;

    // 0x1418b469c: sub rax, rdi
    rax = t186;

    // 0x1418b46a6: mov r13, rdi
    r13 = v15410;

    // 0x1418b46cf: mov rcx, qword ptr [rbp - 0x80]
    rcx = v11465;

    // 0x1418b46e7: mov r10, qword ptr [rbp - 0x88]
    r10 = v11380;

    // 0x1418b4709: mov r8, qword ptr [rbp - 0x78]
    r8 = v11586;

    // 0x1418b472d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11501;

    // 0x1418b475f: mov r10, r9
    r10 = v15705;

    // 0x1418b4772: mov rdi, qword ptr [rbp - 0x218]
    rdi = v6333;

    // 0x1418b4779: mov r11, qword ptr [rbp - 0x210]
    r11 = v6362;

    // 0x1418b4780: mov r14d, dword ptr [rbp - 0x19c]
    r14 = t9;

    // 0x1418b4793: mov rcx, qword ptr [rbp - 0x1f0]
    rcx = v6765;

    // 0x1418b479a: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v6784;

    // 0x1418b47a1: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v6803;

    // 0x1418b47c1: or rdx, rdi
    rdx = v15794;

    // 0x1418b47d2: add r15, r12
    r15 = t187;

    // 0x1418b47d5: add r9, rax
    r9 = t188;

    // 0x1418b47d8: imul r9, qword ptr [rbp - 0x90]
    r9 = v15831;

    // 0x1418b47e0: sub r15, r13
    r15 = t189;

    // 0x1418b47e3: sub r15, r9
    r15 = t190;

    // 0x1418b47f3: mov rax, qword ptr [rbp - 0x258]
    rax = v2964;

    // 0x1418b47fa: mov r11d, eax
    r11 = t191;

    // 0x1418b47fd: and r11d, ecx
    r11 = t192;

    // 0x1418b4806: mov edx, eax
    rdx = t193;

    // 0x1418b4808: and edx, r12d
    rdx = t194;

    // 0x1418b480b: add edx, edx
    rdx = t195;

    // 0x1418b480d: add r12d, eax
    r12 = t196;

    // 0x1418b4810: and r12d, ecx
    r12 = t197;

    // 0x1418b4813: neg edx
    rdx = t198;

    // 0x1418b4815: lea r13d, [rax + rdx]
    r13 = t199;

    // 0x1418b4819: add r13d, 0x7bd68ed
    r13 = t200;

    // 0x1418b4820: and r13d, ecx
    r13 = t201;

    // 0x1418b4823: mov rdx, rax
    rdx = v15865;

    // 0x1418b4826: shr rdx, 0x1d
    rdx = t202;

    // 0x1418b482a: mov edi, edx
    rdi = t203;

    // 0x1418b482c: and edi, ecx
    rdi = t204;

    // 0x1418b482e: mov r14, rax
    r14 = v15865;

    // 0x1418b4831: shr r14, 0x1c
    r14 = t205;

    // 0x1418b4835: and r14d, 0x17aeea00
    r14 = t206;

    // 0x1418b4842: seta r10b
    r10 = t207;

    // 0x1418b4846: mov rcx, qword ptr [rbp - 0x200]
    rcx = v6904;

    // 0x1418b484d: mov r8, qword ptr [rbp - 0x1f8]
    r8 = v6932;

    // 0x1418b4861: adc edx, 0xbd77500
    rdx = t208;

    // 0x1418b4867: mov r11d, edx
    r11 = t208;

    // 0x1418b486a: sub r11d, r14d
    r11 = t209;

    // 0x1418b486d: sub r11d, r10d
    r11 = t210;

    // 0x1418b4870: mov r12d, r11d
    r12 = t210;

    // 0x1418b4873: shl r11, 0x1d
    r11 = t211;

    // 0x1418b4877: or r13, r11
    r13 = t212;

    // 0x1418b487f: and r12d, ecx
    r12 = t213;

    // 0x1418b4882: and edx, ecx
    rdx = t214;

    // 0x1418b4884: mov r11, rax
    r11 = v15865;

    // 0x1418b4887: shr r11, 0x3a
    r11 = t215;

    // 0x1418b488b: shr rax, 0x39
    rax = t216;

    // 0x1418b488f: and al, 0x38
    rax = t217;

    // 0x1418b4891: or r14d, r10d
    r14 = t218;

    // 0x1418b4894: neg r14d
    r14 = t219;

    // 0x1418b489e: sete bl
    rbx = t220;

    // 0x1418b48a1: and r10b, bl
    r10 = t221;

    // 0x1418b48a7: seta r14b
    r14 = t222;

    // 0x1418b48ab: or r14b, r10b
    r14 = t223;

    // 0x1418b48ae: or r14b, al
    r14 = t224;

    // 0x1418b48bd: mov rax, qword ptr [rbp - 0x128]
    rax = v13609;

    // 0x1418b48c4: lea rdx, [rbx + rax + 0x155f9]
    rdx = t225;

    // 0x1418b48cc: mov r12, qword ptr [rbp - 0x250]
    r12 = v2673;

    // 0x1418b48d7: mov rax, qword ptr [rbp - 0xa8]
    rax = v13796;

    // 0x1418b48e3: mov rax, qword ptr [rbp - 0x140]
    rax = v14001;

    // 0x1418b48ef: mov rax, qword ptr [rbp - 0x60]
    rax = v14187;

    // 0x1418b48fb: mov rax, qword ptr [rbp - 0xd0]
    rax = v14341;

    // 0x1418b490a: mov rax, qword ptr [rbp - 0x68]
    rax = v14399;

    // 0x1418b4916: mov rax, qword ptr [rbp - 0xa0]
    rax = v14511;

    // 0x1418b4925: mov rax, qword ptr [rbp - 0x50]
    rax = v15217;

    // 0x1418b4931: mov rax, qword ptr [rbp - 0x110]
    rax = v15288;

    // 0x1418b4940: adc r11b, 0
    r11 = t226;

    // 0x1418b494e: and rax, r13
    rax = t227;

    // 0x1418b4951: sub r11b, r14b
    r11 = t228;

    // 0x1418b4954: add r11b, 0x1c
    r11 = t229;

    // 0x1418b4958: movzx edi, r11b
    rdi = t230;

    // 0x1418b495c: shl rdi, 0x3a
    rdi = t231;

    // 0x1418b4960: add rax, rdi
    rax = t232;

    // 0x1418b4963: add rax, qword ptr [rbp - 0xc8]
    rax = t233;

    // 0x1418b496a: sub rax, r9
    rax = t234;

    // 0x1418b496d: sub rax, r15
    rax = v16352;

    // 0x1418b4970: imul rax, qword ptr [rbp - 0x48]
    rax = t235;

    // 0x1418b4975: add rsi, qword ptr [rbp - 0x178]
    rsi = v3095;

    // 0x1418b497c: add rsi, qword ptr [rbp - 0x130]
    rsi = v15377;

    // 0x1418b4983: add rsi, qword ptr [rbp - 0x148]
    rsi = t236;

    // 0x1418b498a: add rsi, r9
    rsi = t237;

    // 0x1418b498d: add rsi, r15
    rsi = v16396;

    // 0x1418b4990: add rsi, rax
    rsi = t238;

    // 0x1418b49a5: mov rcx, qword ptr [rbp - 0x100]
    rcx = v11968;

    // 0x1418b49af: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12466;

    // 0x1418b49b3: imul rax, rdi
    rax = v16435;

    // 0x1418b49ba: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v12678;

    // 0x1418b49c1: sub rsi, rax
    rsi = t239;

    // 0x1418b49ce: add rcx, rsi
    rcx = t240;

    // 0x1418b49d1: mov r9, qword ptr [rbp - 0x30]
    r9 = v12607;

    // 0x1418b49d5: imul rcx, r9
    rcx = t241;

    // 0x1418b49d9: add rcx, rax
    rcx = t242;

    // 0x1418b49e6: sub rax, rcx
    rax = t243;

    // 0x1418b49e9: add rcx, qword ptr [rbp - 0x1c0]
    rcx = t244;

    // 0x1418b49fa: add rsi, rcx
    rsi = t245;

    // 0x1418b49fd: mov r8, qword ptr [rbp - 0x90]
    r8 = v13020;

    // 0x1418b4a04: imul rax, r8
    rax = v16493;

    // 0x1418b4a08: add rsi, rax
    rsi = t246;

    // 0x1418b4a1d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12227;

    // 0x1418b4a3d: add rcx, rsi
    rcx = v16558;

    // 0x1418b4a40: imul rcx, rdi
    rcx = v16560;

    // 0x1418b4a54: imul rdi, r9
    rdi = t247;

    // 0x1418b4a58: sub rsi, rdi
    rsi = t248;

    // 0x1418b4a5b: add rbx, rsi
    rbx = t249;

    // 0x1418b4a5e: imul rbx, r8
    rbx = v16602;

    // 0x1418b4a62: sub rsi, rbx
    rsi = t250;

    // 0x1418b4a6f: add r8, rsi
    r8 = t251;

    // 0x1418b4a7a: sub rsi, r8
    rsi = v16614;

    // 0x1418b4a87: add r9, rsi
    r9 = t252;

    // 0x1418b4a8a: imul r9, qword ptr [rbp - 0x28]
    r9 = v16646;

    // 0x1418b4a8f: sub rsi, r9
    rsi = t253;

    // 0x1418b4a9c: add r10, rsi
    r10 = t254;

    // 0x1418b4a9f: imul r10, qword ptr [rbp - 0x108]
    r10 = t255;

    // 0x1418b4aa7: add rax, qword ptr [rbp - 0x180]
    rax = v2977;

    // 0x1418b4ab1: add rax, rdi
    rax = t256;

    // 0x1418b4ab4: add rax, rbx
    rax = t257;

    // 0x1418b4ab7: add rax, r8
    rax = v16704;

    // 0x1418b4aba: add rax, r9
    rax = t258;

    // 0x1418b4abd: add rax, r10
    rax = t259;

    // 0x1418b4aca: add rcx, rax
    rcx = t260;

    // 0x1418b4acd: add rcx, rdx
    rcx = t261;

    // 0x1418b4ad7: pop rbp
    rbp = v2057;

    // 0x140424ffd: mov rsp, r12
    rsp = v16175;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16188;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16201;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16214;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16227;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16240;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v16253;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v16266;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16279;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16412;

    // 0x14038d2f8: pop rax
    rax = v16812;

    // 0x14038d313: pop rax
    rax = v17080;

    // 0x14038d3d5: pop rbx
    rbx = v16830;

    // 0x14038d3d6: pop rax
    rax = v17127;

    // 0x141e741d2: mov rax, qword ptr [r12 + 0xb8]
    rax = v17189;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v17505;

    // 0x14038efcd: mov rsp, r12
    rsp = v17472;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t262;
    zmm0 = t263;
    zmm0 = t264;
    zmm0 = t265;
    zmm0 = t266;
    zmm0 = t267;
    zmm0 = t268;
    zmm0 = t269;
    zmm0 = t270;
    zmm0 = t271;
    zmm0 = t272;
    zmm0 = t273;

    // 0x14038f004: mov r12, rsp
    r12 = v17545;

    // 0x141e100d6: mov rcx, qword ptr [r12]
    rcx = v16780;

    // 0x141e100da: mov rdx, qword ptr [r12 + 0x80]
    rdx = v16800;

    // 0x141e100f2: mov rdi, qword ptr [r12 + 0x148]
    rdi = v17202;

    // 0x141e100fa: mov r8, qword ptr [r12 + 0x150]
    r8 = v16832;

    // 0x141e10102: mov r9, qword ptr [r12 + 0x168]
    r9 = v16836;

    // 0x141e1013e: xor rsi, r9
    rsi = t274;

    // 0x1403ec6ba: mov rsp, r12
    rsp = v18522;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v18627;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v16786;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v16792;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v18553;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v16810;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v18588;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v16814;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v16816;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = v16818;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v16822;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = v16824;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v18627;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v18541;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v18779;

    // 0x1401b0888: mov rdi, rcx
    rdi = v18723;

    // 0x1401b0895: mov rdx, rcx
    rdx = v18723;

    // 0x1401b0898: imul rdx, rax
    rdx = t275;

    // 0x1401b089c: mov rbx, rdx
    rbx = v18853;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t276;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v18853;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t277;

    // 0x1401b08aa: shr rbx, cl
    rbx = t278;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t279;

    // 0x1401b08b0: imul rbx, rax
    rbx = t280;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t281;

    // 0x1401b08c1: imul rax, rbx
    rax = t282;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t283;

    // 0x1401b08d2: xor rcx, rax
    rcx = t284;

    // 0x1401b08df: imul rax, rbx
    rax = t285;

    // 0x1401b08ed: xor r8, rax
    r8 = t286;

    // 0x1401b08fa: imul rax, rbx
    rax = t287;

    // 0x1401b0905: sub r9, rax
    r9 = t288;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fef48;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t296;
    *(uint8_t*)0x7fff001fee76 = t297;
    *(uint8_t*)0x7fff001fee75 = t298;
    *(uint8_t*)0x7fff001fee74 = t299;
    *(uint8_t*)0x7fff001fee73 = t300;
    *(uint8_t*)0x7fff001fee72 = t301;
    *(uint8_t*)0x7fff001fee71 = t302;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t303;
    *(uint8_t*)0x7fff001fee96 = t304;
    *(uint8_t*)0x7fff001fee95 = t305;
    *(uint8_t*)0x7fff001fee94 = t306;
    *(uint8_t*)0x7fff001fee93 = t307;
    *(uint8_t*)0x7fff001fee92 = t308;
    *(uint8_t*)0x7fff001fee91 = t309;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t310;
    *(uint8_t*)0x7fff001feece = t311;
    *(uint8_t*)0x7fff001feecd = t312;
    *(uint8_t*)0x7fff001feecc = t313;
    *(uint8_t*)0x7fff001feecb = t314;
    *(uint8_t*)0x7fff001feeca = t315;
    *(uint8_t*)0x7fff001feec9 = t316;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t317;
    *(uint8_t*)0x7fff001fee26 = t318;
    *(uint8_t*)0x7fff001fee25 = t319;
    *(uint8_t*)0x7fff001fee24 = t320;
    *(uint8_t*)0x7fff001fee23 = t321;
    *(uint8_t*)0x7fff001fee22 = t322;
    *(uint8_t*)0x7fff001fee21 = t323;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t324;
    *(uint8_t*)0x7fff001fef2e = t325;
    *(uint8_t*)0x7fff001fef2d = t326;
    *(uint8_t*)0x7fff001fef2c = t327;
    *(uint8_t*)0x7fff001fef2b = t328;
    *(uint8_t*)0x7fff001fef2a = t329;
    *(uint8_t*)0x7fff001fef29 = t330;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t331;
    *(uint8_t*)0x7fff001fef3e = t332;
    *(uint8_t*)0x7fff001fef3d = t333;
    *(uint8_t*)0x7fff001fef3c = t334;
    *(uint8_t*)0x7fff001fef3b = t335;
    *(uint8_t*)0x7fff001fef3a = t336;
    *(uint8_t*)0x7fff001fef39 = t337;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t338;
    *(uint8_t*)0x7fff001fef46 = t339;
    *(uint8_t*)0x7fff001fef45 = t340;
    *(uint8_t*)0x7fff001fef44 = t341;
    *(uint8_t*)0x7fff001fef43 = t342;
    *(uint8_t*)0x7fff001fef42 = t343;
    *(uint8_t*)0x7fff001fef41 = t344;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t345;
    *(uint8_t*)0x7fff001fef66 = t346;
    *(uint8_t*)0x7fff001fef65 = t347;
    *(uint8_t*)0x7fff001fef64 = t348;
    *(uint8_t*)0x7fff001fef63 = t349;
    *(uint8_t*)0x7fff001fef62 = t350;
    *(uint8_t*)0x7fff001fef61 = t351;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t352;
    *(uint8_t*)0x7fff001fef96 = t353;
    *(uint8_t*)0x7fff001fef95 = t354;
    *(uint8_t*)0x7fff001fef94 = t355;
    *(uint8_t*)0x7fff001fef93 = t356;
    *(uint8_t*)0x7fff001fef92 = t357;
    *(uint8_t*)0x7fff001fef91 = t358;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t359;
    *(uint8_t*)0x7fff001fef9e = t360;
    *(uint8_t*)0x7fff001fef9d = t361;
    *(uint8_t*)0x7fff001fef9c = t362;
    *(uint8_t*)0x7fff001fef9b = t363;
    *(uint8_t*)0x7fff001fef9a = t364;
    *(uint8_t*)0x7fff001fef99 = t365;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t366;
    *(uint8_t*)0x7fff001fefb6 = t367;
    *(uint8_t*)0x7fff001fefb5 = t368;
    *(uint8_t*)0x7fff001fefb4 = t369;
    *(uint8_t*)0x7fff001fefb3 = t370;
    *(uint8_t*)0x7fff001fefb2 = t371;
    *(uint8_t*)0x7fff001fefb1 = t372;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403a35bf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401e1375: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401e1386: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418b229f: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418b22ae: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0xad;
    *(uint8_t*)0x7fff001fec76 = 0xb4;
    *(uint8_t*)0x7fff001fec75 = 0x45;
    *(uint8_t*)0x7fff001fec74 = 0xac;
    *(uint8_t*)0x7fff001fec73 = 0xbd;
    *(uint8_t*)0x7fff001fec72 = 0xd6;
    *(uint8_t*)0x7fff001fec71 = 0xff;
    *(uint64_t*)0x7fff001fec70 = v2792;

    // 0x1418b22ba: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = t373;
    *(uint8_t*)0x7fff001febfe = t374;
    *(uint8_t*)0x7fff001febfd = t375;
    *(uint8_t*)0x7fff001febfc = t376;
    *(uint8_t*)0x7fff001febfb = t377;
    *(uint8_t*)0x7fff001febfa = t378;
    *(uint8_t*)0x7fff001febf9 = t379;
    *(uint64_t*)0x7fff001febf8 = v2805;

    // 0x1418b22c6: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x60;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x4;
    *(uint64_t*)0x7fff001fec28 = v2818;

    // 0x1418b22ec: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3cbbe1b4b83ab92d;

    // 0x1418b2300: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3cbbe1b4b83ab92e;

    // 0x1418b231c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2881;

    // 0x1418b2338: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t380;
    *(uint8_t*)0x7fff001fecce = t381;
    *(uint8_t*)0x7fff001feccd = t382;
    *(uint8_t*)0x7fff001feccc = t383;
    *(uint8_t*)0x7fff001feccb = t384;
    *(uint8_t*)0x7fff001fecca = t385;
    *(uint8_t*)0x7fff001fecc9 = t386;
    *(uint64_t*)0x7fff001fecc8 = v2920;

    // 0x1418b2343: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v2873;

    // 0x1418b2358: mov qword ptr [rbp - 0x258], rcx
    *(uint8_t*)0x7fff001febdf = t387;
    *(uint8_t*)0x7fff001febde = t388;
    *(uint8_t*)0x7fff001febdd = t389;
    *(uint8_t*)0x7fff001febdc = t390;
    *(uint8_t*)0x7fff001febdb = t391;
    *(uint8_t*)0x7fff001febda = t392;
    *(uint8_t*)0x7fff001febd9 = t393;
    *(uint64_t*)0x7fff001febd8 = v2964;

    // 0x1418b2367: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v2977;

    // 0x1418b2376: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t394;
    *(uint8_t*)0x7fff001fecc6 = t395;
    *(uint8_t*)0x7fff001fecc5 = t396;
    *(uint8_t*)0x7fff001fecc4 = t397;
    *(uint8_t*)0x7fff001fecc3 = t398;
    *(uint8_t*)0x7fff001fecc2 = t399;
    *(uint8_t*)0x7fff001fecc1 = t400;
    *(uint64_t*)0x7fff001fecc0 = v2990;

    // 0x1418b2385: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3003;

    // 0x1418b2394: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = t401;
    *(uint8_t*)0x7fff001febf6 = t402;
    *(uint8_t*)0x7fff001febf5 = t403;
    *(uint8_t*)0x7fff001febf4 = t404;
    *(uint8_t*)0x7fff001febf3 = t405;
    *(uint8_t*)0x7fff001febf2 = t406;
    *(uint8_t*)0x7fff001febf1 = t407;
    *(uint64_t*)0x7fff001febf0 = v3016;

    // 0x1418b23a3: mov qword ptr [rbp - 0x248], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3029;

    // 0x1418b23b2: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3042;

    // 0x1418b23b9: mov ecx, dword ptr [r12 + 0x150]
    *(bytes<0>*)<sym> = t408;

    // 0x1418b23c1: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = t356;
    *(uint8_t*)0x7fff001fedba = t357;
    *(uint8_t*)0x7fff001fedb9 = t358;
    *(uint32_t*)0x7fff001fedb8 = v3055;

    // 0x1418b23cc: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t409;
    *(uint8_t*)0x7fff001fed06 = t410;
    *(uint8_t*)0x7fff001fed05 = t411;
    *(uint8_t*)0x7fff001fed04 = t412;
    *(uint8_t*)0x7fff001fed03 = t413;
    *(uint8_t*)0x7fff001fed02 = t414;
    *(uint8_t*)0x7fff001fed01 = t415;
    *(uint64_t*)0x7fff001fed00 = v3065;

    // 0x1418b23db: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t416;
    *(uint8_t*)0x7fff001fec86 = t417;
    *(uint8_t*)0x7fff001fec85 = t418;
    *(uint8_t*)0x7fff001fec84 = t419;
    *(uint8_t*)0x7fff001fec83 = t420;
    *(uint8_t*)0x7fff001fec82 = t421;
    *(uint8_t*)0x7fff001fec81 = t422;
    *(uint64_t*)0x7fff001fec80 = v3078;

    // 0x1418b23f5: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3095;

    // 0x1418b242f: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0xdb;
    *(uint8_t*)0x7fff001fec06 = 0xbc;
    *(uint8_t*)0x7fff001fec05 = 0x36;
    *(uint8_t*)0x7fff001fec04 = 0x61;
    *(uint8_t*)0x7fff001fec03 = 0x61;
    *(uint8_t*)0x7fff001fec02 = 0xa3;
    *(uint8_t*)0x7fff001fec01 = 0x15;
    *(uint64_t*)0x7fff001fec00 = v3149;

    // 0x1418b243c: mov qword ptr [rbp - 0x228], r14
    *(uint8_t*)0x7fff001fec0f = 0x24;
    *(uint8_t*)0x7fff001fec0e = 0x43;
    *(uint8_t*)0x7fff001fec0d = 0x49;
    *(uint8_t*)0x7fff001fec0c = 0x9f;
    *(uint8_t*)0x7fff001fec0b = 0x9e;
    *(uint8_t*)0x7fff001fec0a = 0x3c;
    *(uint8_t*)0x7fff001fec09 = 0xfa;
    *(uint64_t*)0x7fff001fec08 = v3169;

    // 0x1418b2446: mov qword ptr [rbp - 0x220], rbx
    *(uint8_t*)0x7fff001fec17 = t423;
    *(uint8_t*)0x7fff001fec16 = t424;
    *(uint8_t*)0x7fff001fec15 = t425;
    *(uint8_t*)0x7fff001fec14 = t426;
    *(uint8_t*)0x7fff001fec13 = t427;
    *(uint8_t*)0x7fff001fec12 = t428;
    *(uint8_t*)0x7fff001fec11 = t429;
    *(uint64_t*)0x7fff001fec10 = v3188;

    // 0x1418b245a: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x2506f1b19c39f512;

    // 0x1418b246d: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x32f5284c703b58d8;

    // 0x1418b2480: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x32f5284c703b58d7;

    // 0x1418b2489: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v3224;

    // 0x1418b24a8: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3293;

    // 0x1418b24e3: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3349;

    // 0x1418b251b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3405;

    // 0x1418b2553: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v3461;

    // 0x1418b258e: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3517;

    // 0x1418b25c3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3571;

    // 0x1418b25f2: mov qword ptr [rbp - 0x140], rdi
    *(uint64_t*)0x7fff001fecf0 = v2875;

    // 0x1418b260c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3650;

    // 0x1418b2653: mov qword ptr [rbp - 0xc0], r14
    *(uint64_t*)0x7fff001fed70 = v3245;

    // 0x1418b26bd: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed5f = 0x9f;
    *(uint8_t*)0x7fff001fed5e = 0xbc;
    *(uint8_t*)0x7fff001fed5d = 0xea;
    *(uint8_t*)0x7fff001fed5c = 0x3c;
    *(uint64_t*)0x7fff001fed58 = v3857;

    // 0x1418b26e5: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x1418b26ed: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b26f9: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3909;

    // 0x1418b2710: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b273f: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v3277;

    // 0x1418b274d: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v3799;

    // 0x1418b276b: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xc;

    // 0x1418b277f: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2787: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3984;

    // 0x1418b279f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4206;

    // 0x1418b27be: mov qword ptr [rbp - 0x250], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xee;
    *(uint64_t*)0x7fff001febe0 = v2673;

    // 0x1418b27d6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4282;

    // 0x1418b27ed: mov dword ptr [rbp - 0x158], eax
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1418b2831: mov qword ptr [rbp - 0x1d8], rdi
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4407;

    // 0x1418b283c: mov dword ptr [rbp - 0x160], r10d
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1418b2849: mov dword ptr [rbp - 0x198], edi
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1418b2852: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2858: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2875: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b287b: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfe10f;

    // 0x1418b288d: mov dword ptr [rbp - 0xe0], eax
    *(uint32_t*)0x7fff001fed50 = 0x153fe10f;

    // 0x1418b28a0: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4605;

    // 0x1418b28dd: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b28f5: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2972: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4889;

    // 0x1418b2983: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4910;

    // 0x1418b29a4: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t430;
    *(uint8_t*)0x7fff001fecee = t431;
    *(uint8_t*)0x7fff001feced = t432;
    *(uint8_t*)0x7fff001fecec = t433;
    *(uint8_t*)0x7fff001feceb = t434;
    *(uint8_t*)0x7fff001fecea = t435;
    *(uint8_t*)0x7fff001fece9 = t436;
    *(uint64_t*)0x7fff001fece8 = v4943;

    // 0x1418b29e9: mov dword ptr [rbp - 0x1a4], ecx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x1418b2a11: mov dword ptr [rbp - 0x128], ecx
    *(uint32_t*)0x7fff001fed08 = 0xa35b7;

    // 0x1418b2a1f: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5100;

    // 0x1418b2a26: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2a46: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2a8d: cmp dword ptr [rbp - 0xa0], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2aa0: mov dword ptr [rbp - 0x1a0], r12d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1418b2aa7: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2ad6: mov dword ptr [rbp - 0x194], esi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1418b2ae3: mov dword ptr [rbp - 0x118], r8d
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1418b2af7: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5316;

    // 0x1418b2b17: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2b1d: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xa35b7;

    // 0x1418b2b2f: sub eax, esi
    *(bytes<0>*)<sym> = t437;

    // 0x1418b2b34: add edx, 0x28800000
    *(bytes<0>*)<sym> = t438;

    // 0x1418b2b67: add edx, esi
    *(bytes<0>*)<sym> = t439;

    // 0x1418b2b84: cmp edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = 0x14;

    // 0x1418b2b9a: cmp eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2bae: mov dword ptr [rbx + rax], edx
    *(uint8_t*)0x7fff001fed5b = t440;
    *(uint8_t*)0x7fff001fed5a = t441;
    *(uint8_t*)0x7fff001fed59 = t442;
    *(uint32_t*)0x7fff001fed58 = v5527;

    // 0x1418b2c04: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5716;

    // 0x1418b2c29: mov dword ptr [rbp - 0x188], eax
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1418b2c68: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v5859;

    // 0x1418b2c76: mov dword ptr [rbp - 0x18c], r11d
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1418b2c82: mov dword ptr [rbp - 0x190], eax
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1418b2c8b: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2c92: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2cb7: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2cbd: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xa4c6;

    // 0x1418b2d77: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2d92: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2dec: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v6333;

    // 0x1418b2e01: mov qword ptr [rbp - 0x210], r8
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x7f;
    *(uint8_t*)0x7fff001fec24 = 0xff;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x1f;
    *(uint8_t*)0x7fff001fec21 = 0xed;
    *(uint64_t*)0x7fff001fec20 = v6362;

    // 0x1418b2e26: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6401;

    // 0x1418b2e40: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2e46: cmp edx, ecx
    *(bytes<0>*)<sym> = 0xa4c6;

    // 0x1418b2e54: sub edi, eax
    *(bytes<0>*)<sym> = t443;

    // 0x1418b2e56: add edi, esi
    *(bytes<0>*)<sym> = t444;

    // 0x1418b2e5c: add edi, eax
    *(bytes<0>*)<sym> = t445;

    // 0x1418b2e5e: mov dword ptr [rbp - 0x19c], edi
    *(uint8_t*)0x7fff001fec97 = t446;
    *(uint8_t*)0x7fff001fec96 = t447;
    *(uint8_t*)0x7fff001fec95 = t448;
    *(uint8_t*)0x7fff001fec94 = t449;
    *(uint32_t*)0x7fff001fec94 = v6534;

    // 0x1418b2e77: cmp r8d, r13d
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1418b2e95: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2f31: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x1;
    *(uint8_t*)0x7fff001fec43 = 0x40;
    *(uint8_t*)0x7fff001fec42 = 0x11;
    *(uint8_t*)0x7fff001fec41 = 0x5b;
    *(uint64_t*)0x7fff001fec40 = v6765;

    // 0x1418b2f3b: mov qword ptr [rbp - 0x1e8], r8
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v6784;

    // 0x1418b2f46: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xef;
    *(uint64_t*)0x7fff001fec50 = v6803;

    // 0x1418b2f59: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x24;

    // 0x1418b2f6e: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b2f85: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v6904;

    // 0x1418b2f9a: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x7f;
    *(uint8_t*)0x7fff001fec3c = 0xff;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x1f;
    *(uint8_t*)0x7fff001fec39 = 0xed;
    *(uint64_t*)0x7fff001fec38 = v6932;

    // 0x1418b2ff5: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7051;

    // 0x1418b3022: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v7128;

    // 0x1418b3043: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v7197;

    // 0x1418b305a: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v7256;

    // 0x1418b306f: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7307;

    // 0x1418b308e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v7364;

    // 0x1418b30a1: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v7399;

    // 0x1418b30d2: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1418b30d5: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v7448;

    // 0x1418b30f1: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v7425;

    // 0x1418b3103: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v7434;

    // 0x1418b311f: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7441;

    // 0x1418b3158: mov qword ptr [rbp - 0x1c8], r14
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7455;

    // 0x1418b31d4: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v7971;

    // 0x1418b31e4: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v8003;

    // 0x1418b31f4: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8035;

    // 0x1418b31f8: and dword ptr [rbp - 0xa0], eax
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1418b3207: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8067;

    // 0x1418b3217: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8099;

    // 0x1418b3221: and dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1418b322d: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8143;

    // 0x1418b323d: mov dword ptr [rbp - 0x184], ecx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint32_t*)0x7fff001fecac = 0x0;

    // 0x1418b32b1: cmp byte ptr [rbp - 0x38], al
    *(bytes<0>*)<sym> = v7577;

    // 0x1418b32be: cmp r10b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b32c5: cmp byte ptr [rbp - 0x10], cl
    *(bytes<0>*)<sym> = v7623;

    // 0x1418b32cf: cmp dl, r8b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b32d5: cmp byte ptr [rbp - 0x1c8], sil
    *(bytes<0>*)<sym> = v7758;

    // 0x1418b32e0: cmp byte ptr [rbp - 1], bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b32e7: cmp r11b, r12b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b32f1: cmp r11b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3302: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3308: cmp sil, byte ptr [rbp - 3]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b330f: cmp r12b, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3315: cmp r9b, byte ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b331e: cmp byte ptr [rbp - 0x11], dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3324: cmp bl, byte ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b332a: cmp r14b, 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b333d: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v8551;

    // 0x1418b334a: cmp r14b, r15b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b334f: cmp r15b, bl
    *(bytes<0>*)<sym> = 0xff;

    // 0x1418b337c: cmp r15b, byte ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x1;

    // 0x1418b338d: cmp dl, cl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1418b3397: test dil, 7
    *(bytes<0>*)<sym> = 0x6;

    // 0x1418b33a3: cmp cl, bl
    *(bytes<0>*)<sym> = 0x4;

    // 0x1418b33bf: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x2;
    *(uint8_t*)0x7fff001fecf9 = 0x51;
    *(uint64_t*)0x7fff001fecf8 = v8815;

    // 0x1418b33db: mov byte ptr [rbp - 0x118], r8b
    *(uint8_t*)0x7fff001fed18 = 0x19;

    // 0x1418b33e9: mov dword ptr [rbp - 0x54], esi
    *(uint32_t*)0x7fff001feddc = 0x25137;

    // 0x1418b341d: cmp dword ptr [rbp - 0x11c], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3432: cmp dword ptr [rbp - 0x114], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3446: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3453: cmp r10d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b346e: mov dword ptr [rbp - 0x11c], r12d
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint32_t*)0x7fff001fed14 = 0x0;

    // 0x1418b3485: mov dword ptr [rbp - 0x60], r12d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1418b349f: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b34ee: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b34f4: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1418b34fd: cmp r8d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b353b: cmp dword ptr [rbp - 0x188], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3556: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b355b: mov dword ptr [rbp - 0x40], edx
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1418b357a: mov dword ptr [rbp - 0x114], r15d
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint32_t*)0x7fff001fed1c = 0x0;

    // 0x1418b358e: mov dword ptr [rbp - 0x98], r14d
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1418b359b: mov dword ptr [rbp - 0x150], r10d
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1418b35c3: cmp dword ptr [rbp - 0x158], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b35dd: cmp dword ptr [rbp - 0x28], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3642: cmp dword ptr [rbp - 0xe8], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3651: cmp r15d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b36bb: cmp dword ptr [rbp - 0xe8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3720: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3727: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x25137;

    // 0x1418b3795: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b379b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x38;

    // 0x1418b37b9: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xffffffa0;

    // 0x1418b37be: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x38;

    // 0x1418b37f5: mov dword ptr [rbp - 0x10], r12d
    *(uint32_t*)0x7fff001fee20 = 0x199789;

    // 0x1418b3803: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x3cabb;

    // 0x1418b380f: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x29f26;

    // 0x1418b3874: mov dword ptr [rbp - 0x100], eax
    *(uint32_t*)0x7fff001fed30 = 0x567be;

    // 0x1418b3882: mov dword ptr [rbp - 0x20], ebx
    *(uint32_t*)0x7fff001fee10 = 0x6f82a7be;

    // 0x1418b3887: mov dword ptr [rbp - 0x28], ebx
    *(uint32_t*)0x7fff001fee08 = 0x2a7be;

    // 0x1418b3895: cmp edx, eax
    *(bytes<0>*)<sym> = 0xfffebabb;

    // 0x1418b38ad: mov dword ptr [rbp - 0x88], eax
    *(uint32_t*)0x7fff001feda8 = 0x107970;

    // 0x1418b38d4: cmp dword ptr [rbp - 0x30], r12d
    *(bytes<0>*)<sym> = 0xff877000;

    // 0x1418b38e9: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0xfff26000;

    // 0x1418b3932: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xa8000;

    // 0x1418b3939: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x7c000;

    // 0x1418b39bd: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x54a1c;

    // 0x1418b39c4: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x3e54f;

    // 0x1418b39f3: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b39fa: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x20000;

    // 0x1418b3a09: and dword ptr [rbp - 0x38], r11d
    *(uint32_t*)0x7fff001fedf8 = 0x750;

    // 0x1418b3a1f: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x2;
    *(uint64_t*)0x7fff001feda8 = v11380;

    // 0x1418b3a31: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0x75;
    *(uint32_t*)0x7fff001fed78 = 0x1758f;

    // 0x1418b3a3e: mov dword ptr [rbp - 0xf8], ecx
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x9;
    *(uint8_t*)0x7fff001fed39 = 0x7;
    *(uint32_t*)0x7fff001fed38 = 0x907f2;

    // 0x1418b3a4a: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0xf34;

    // 0x1418b3a54: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x7;
    *(uint8_t*)0x7fff001fedb1 = 0x8a;
    *(uint64_t*)0x7fff001fedb0 = v11465;

    // 0x1418b3a7f: mov dword ptr [rbp - 0xf0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0xae;
    *(uint8_t*)0x7fff001fed41 = 0x35;
    *(uint32_t*)0x7fff001fed40 = 0xae358f;

    // 0x1418b3a87: mov dword ptr [rbp - 0xe8], ecx
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x2d;
    *(uint8_t*)0x7fff001fed49 = 0x55;
    *(uint32_t*)0x7fff001fed48 = 0x2d558f;

    // 0x1418b3a94: mov dword ptr [rbp - 0x70], ebx
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0xd;
    *(uint8_t*)0x7fff001fedc1 = 0x55;
    *(uint32_t*)0x7fff001fedc0 = 0xd558f;

    // 0x1418b3a99: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x2;
    *(uint8_t*)0x7fff001fedb9 = 0x3e;
    *(uint64_t*)0x7fff001fedb8 = v11586;

    // 0x1418b3aa7: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v11501;

    // 0x1418b3aae: cmp cl, 1
    *(bytes<0>*)<sym> = 0x5;

    // 0x1418b3abd: cmp cl, sil
    *(bytes<0>*)<sym> = 0x2;

    // 0x1418b3adc: cmp byte ptr [rbp - 0x68], bl
    *(bytes<0>*)<sym> = 0xfb;

    // 0x1418b3aeb: test dl, 7
    *(bytes<0>*)<sym> = 0x7;

    // 0x1418b3af7: cmp bl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b3ba0: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x1d;
    *(uint8_t*)0x7fff001fed36 = 0x44;
    *(uint8_t*)0x7fff001fed35 = 0x3;
    *(uint8_t*)0x7fff001fed34 = 0x50;
    *(uint8_t*)0x7fff001fed33 = 0xfb;
    *(uint8_t*)0x7fff001fed32 = 0x69;
    *(uint8_t*)0x7fff001fed31 = 0x84;
    *(uint64_t*)0x7fff001fed30 = v11968;

    // 0x1418b3bc9: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v12019;

    // 0x1418b3c0e: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v12106;

    // 0x1418b3c56: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x733c6a61ebd2d0c4;

    // 0x1418b3c5c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v12210;

    // 0x1418b3c70: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v12227;

    // 0x1418b3d08: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t450;
    *(uint8_t*)0x7fff001fed9e = t451;
    *(uint8_t*)0x7fff001fed9d = t452;
    *(uint8_t*)0x7fff001fed9c = t453;
    *(uint8_t*)0x7fff001fed9b = t454;
    *(uint8_t*)0x7fff001fed9a = t455;
    *(uint8_t*)0x7fff001fed99 = t456;
    *(uint64_t*)0x7fff001fed98 = v12400;

    // 0x1418b3d26: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t457;
    *(uint8_t*)0x7fff001fecd6 = t458;
    *(uint8_t*)0x7fff001fecd5 = t459;
    *(uint8_t*)0x7fff001fecd4 = t460;
    *(uint8_t*)0x7fff001fecd3 = t461;
    *(uint8_t*)0x7fff001fecd2 = t462;
    *(uint8_t*)0x7fff001fecd1 = t463;
    *(uint64_t*)0x7fff001fecd0 = v12438;

    // 0x1418b3d41: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12466;

    // 0x1418b3da3: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t464;
    *(uint8_t*)0x7fff001fecde = t465;
    *(uint8_t*)0x7fff001fecdd = t466;
    *(uint8_t*)0x7fff001fecdc = t467;
    *(uint8_t*)0x7fff001fecdb = t468;
    *(uint8_t*)0x7fff001fecda = t469;
    *(uint8_t*)0x7fff001fecd9 = t470;
    *(uint64_t*)0x7fff001fecd8 = v12580;

    // 0x1418b3db4: movzx ecx, cl
    *(bytes<0>*)<sym> = t471;
    *(bytes<0>*)<sym> = t472;

    // 0x1418b3db7: and r8d, ecx
    *(bytes<0>*)<sym> = t473;

    // 0x1418b3dbd: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t474;
    *(uint8_t*)0x7fff001fee06 = t475;
    *(uint8_t*)0x7fff001fee05 = t476;
    *(uint8_t*)0x7fff001fee04 = t477;
    *(uint8_t*)0x7fff001fee03 = t478;
    *(uint8_t*)0x7fff001fee02 = t479;
    *(uint8_t*)0x7fff001fee01 = t480;
    *(uint64_t*)0x7fff001fee00 = v12607;

    // 0x1418b3df0: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t481;
    *(uint8_t*)0x7fff001fed56 = t482;
    *(uint8_t*)0x7fff001fed55 = t483;
    *(uint8_t*)0x7fff001fed54 = t484;
    *(uint8_t*)0x7fff001fed53 = t485;
    *(uint8_t*)0x7fff001fed52 = t486;
    *(uint8_t*)0x7fff001fed51 = t487;
    *(uint64_t*)0x7fff001fed50 = v12678;

    // 0x1418b3f1e: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13020;

    // 0x1418b408c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v13435;

    // 0x1418b40c1: and eax, r13d
    *(bytes<0>*)<sym> = t488;

    // 0x1418b40f4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t489;
    *(uint8_t*)0x7fff001fed2e = t490;
    *(uint8_t*)0x7fff001fed2d = t491;
    *(uint8_t*)0x7fff001fed2c = t492;
    *(uint8_t*)0x7fff001fed2b = t493;
    *(uint8_t*)0x7fff001fed2a = t494;
    *(uint8_t*)0x7fff001fed29 = t495;
    *(uint64_t*)0x7fff001fed28 = v13509;

    // 0x1418b4102: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t496;
    *(uint8_t*)0x7fff001fed0e = t497;
    *(uint8_t*)0x7fff001fed0d = t498;
    *(uint8_t*)0x7fff001fed0c = t499;
    *(uint8_t*)0x7fff001fed0b = t500;
    *(uint8_t*)0x7fff001fed0a = t501;
    *(uint8_t*)0x7fff001fed09 = t502;
    *(uint64_t*)0x7fff001fed08 = v13609;

    // 0x1418b4110: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13048;

    // 0x1418b416d: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t503;
    *(uint8_t*)0x7fff001fecce = t504;
    *(uint8_t*)0x7fff001feccd = t505;
    *(uint8_t*)0x7fff001feccc = t506;
    *(uint8_t*)0x7fff001feccb = t507;
    *(uint8_t*)0x7fff001fecca = t508;
    *(uint8_t*)0x7fff001fecc9 = t509;
    *(uint64_t*)0x7fff001fecc8 = v13676;

    // 0x1418b418e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t510;
    *(uint8_t*)0x7fff001fedee = t511;
    *(uint8_t*)0x7fff001feded = t512;
    *(uint8_t*)0x7fff001fedec = t513;
    *(uint8_t*)0x7fff001fedeb = t514;
    *(uint8_t*)0x7fff001fedea = t515;
    *(uint8_t*)0x7fff001fede9 = t516;
    *(uint64_t*)0x7fff001fede8 = v13766;

    // 0x1418b419c: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t517;
    *(uint8_t*)0x7fff001fed8e = t518;
    *(uint8_t*)0x7fff001fed8d = t519;
    *(uint8_t*)0x7fff001fed8c = t520;
    *(uint8_t*)0x7fff001fed8b = t521;
    *(uint8_t*)0x7fff001fed8a = t522;
    *(uint8_t*)0x7fff001fed89 = t523;
    *(uint64_t*)0x7fff001fed88 = v13796;

    // 0x1418b4243: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t524;
    *(uint8_t*)0x7fff001fecf6 = t525;
    *(uint8_t*)0x7fff001fecf5 = t526;
    *(uint8_t*)0x7fff001fecf4 = t527;
    *(uint8_t*)0x7fff001fecf3 = t528;
    *(uint8_t*)0x7fff001fecf2 = t529;
    *(uint8_t*)0x7fff001fecf1 = t530;
    *(uint64_t*)0x7fff001fecf0 = v14001;

    // 0x1418b424a: mov edi, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t531;

    // 0x1418b426f: cmp rdi, r9
    *(bytes<0>*)<sym> = t532;

    // 0x1418b4276: cmp r9, r10
    *(bytes<0>*)<sym> = t533;

    // 0x1418b4279: sbb r11d, 0
    *(bytes<0>*)<sym> = t534;

    // 0x1418b42ab: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t535;
    *(uint8_t*)0x7fff001fecc6 = t536;
    *(uint8_t*)0x7fff001fecc5 = t537;
    *(uint8_t*)0x7fff001fecc4 = t538;
    *(uint8_t*)0x7fff001fecc3 = t539;
    *(uint8_t*)0x7fff001fecc2 = t540;
    *(uint8_t*)0x7fff001fecc1 = t541;
    *(uint64_t*)0x7fff001fecc0 = v14156;

    // 0x1418b42c0: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t542;
    *(uint8_t*)0x7fff001fedd6 = t543;
    *(uint8_t*)0x7fff001fedd5 = t544;
    *(uint8_t*)0x7fff001fedd4 = t545;
    *(uint8_t*)0x7fff001fedd3 = t546;
    *(uint8_t*)0x7fff001fedd2 = t547;
    *(uint8_t*)0x7fff001fedd1 = t548;
    *(uint64_t*)0x7fff001fedd0 = v14187;

    // 0x1418b435b: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t549;
    *(uint8_t*)0x7fff001fed66 = t550;
    *(uint8_t*)0x7fff001fed65 = t551;
    *(uint8_t*)0x7fff001fed64 = t552;
    *(uint8_t*)0x7fff001fed63 = t553;
    *(uint8_t*)0x7fff001fed62 = t554;
    *(uint8_t*)0x7fff001fed61 = t555;
    *(uint64_t*)0x7fff001fed60 = v14341;

    // 0x1418b4396: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t556;
    *(uint8_t*)0x7fff001fedce = t557;
    *(uint8_t*)0x7fff001fedcd = t558;
    *(uint8_t*)0x7fff001fedcc = t559;
    *(uint8_t*)0x7fff001fedcb = t560;
    *(uint8_t*)0x7fff001fedca = t561;
    *(uint8_t*)0x7fff001fedc9 = t562;
    *(uint64_t*)0x7fff001fedc8 = v14399;

    // 0x1418b43e4: movzx edx, dl
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1418b43fe: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t565;
    *(uint8_t*)0x7fff001fed96 = t566;
    *(uint8_t*)0x7fff001fed95 = t567;
    *(uint8_t*)0x7fff001fed94 = t568;
    *(uint8_t*)0x7fff001fed93 = t569;
    *(uint8_t*)0x7fff001fed92 = t570;
    *(uint8_t*)0x7fff001fed91 = t571;
    *(uint64_t*)0x7fff001fed90 = v14511;

    // 0x1418b442f: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v14546;

    // 0x1418b44c0: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v14742;

    // 0x1418b44d0: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b44d8: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b44f1: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1418b44f7: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x8a35b7;

    // 0x1418b4508: cmp r9d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b452e: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b4541: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b4567: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b4572: cmp r11d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = 0x14;

    // 0x1418b45d5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t572;
    *(uint8_t*)0x7fff001fede6 = t573;
    *(uint8_t*)0x7fff001fede5 = t574;
    *(uint8_t*)0x7fff001fede4 = t575;
    *(uint8_t*)0x7fff001fede3 = t576;
    *(uint8_t*)0x7fff001fede2 = t577;
    *(uint8_t*)0x7fff001fede1 = t578;
    *(uint64_t*)0x7fff001fede0 = v15217;

    // 0x1418b4622: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t579;
    *(uint8_t*)0x7fff001fed26 = t580;
    *(uint8_t*)0x7fff001fed25 = t581;
    *(uint8_t*)0x7fff001fed24 = t582;
    *(uint8_t*)0x7fff001fed23 = t583;
    *(uint8_t*)0x7fff001fed22 = t584;
    *(uint8_t*)0x7fff001fed21 = t585;
    *(uint64_t*)0x7fff001fed20 = v15288;

    // 0x1418b4680: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t586;
    *(uint8_t*)0x7fff001fed06 = t587;
    *(uint8_t*)0x7fff001fed05 = t588;
    *(uint8_t*)0x7fff001fed04 = t589;
    *(uint8_t*)0x7fff001fed03 = t590;
    *(uint8_t*)0x7fff001fed02 = t591;
    *(uint8_t*)0x7fff001fed01 = t592;
    *(uint64_t*)0x7fff001fed00 = v15377;

    // 0x1418b469f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t593;
    *(uint8_t*)0x7fff001fed6e = t594;
    *(uint8_t*)0x7fff001fed6d = t595;
    *(uint8_t*)0x7fff001fed6c = t596;
    *(uint8_t*)0x7fff001fed6b = t597;
    *(uint8_t*)0x7fff001fed6a = t598;
    *(uint8_t*)0x7fff001fed69 = t599;
    *(uint64_t*)0x7fff001fed68 = v15416;

    // 0x1418b46a9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t600;
    *(uint8_t*)0x7fff001fecee = t601;
    *(uint8_t*)0x7fff001feced = t602;
    *(uint8_t*)0x7fff001fecec = t603;
    *(uint8_t*)0x7fff001feceb = t604;
    *(uint8_t*)0x7fff001fecea = t605;
    *(uint8_t*)0x7fff001fece9 = t606;
    *(uint64_t*)0x7fff001fece8 = v15410;

    // 0x1418b46e0: cmp dword ptr [rbp - 0xb8], r11d
    *(bytes<0>*)<sym> = 0xff534000;

    // 0x1418b4700: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0xff7f2000;

    // 0x1418b470d: cmp r8d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0xfff4e8ae;

    // 0x1418b474d: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1418b4755: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1418b476c: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b4787: mov dword ptr [r11 + rdi], r14d
    *(uint8_t*)0x7fff001fed5b = t446;
    *(uint8_t*)0x7fff001fed5a = t447;
    *(uint8_t*)0x7fff001fed59 = t448;
    *(uint32_t*)0x7fff001fed58 = v6534;

    // 0x1418b478b: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418b47a8: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x11;
    *(uint8_t*)0x7fff001ff009 = 0x5b;
    *(uint64_t*)0x7fff001ff008 = v15775;

    // 0x1418b47fa: mov r11d, eax
    *(bytes<0>*)<sym> = t607;

    // 0x1418b47fd: and r11d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x1418b4806: mov edx, eax
    *(bytes<0>*)<sym> = t607;

    // 0x1418b4808: and edx, r12d
    *(bytes<0>*)<sym> = t609;

    // 0x1418b480b: add edx, edx
    *(bytes<0>*)<sym> = t610;

    // 0x1418b480d: add r12d, eax
    *(bytes<0>*)<sym> = t611;

    // 0x1418b4810: and r12d, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x1418b4813: neg edx
    *(bytes<0>*)<sym> = t613;

    // 0x1418b4815: lea r13d, [rax + rdx]
    *(bytes<0>*)<sym> = t614;

    // 0x1418b4819: add r13d, 0x7bd68ed
    *(bytes<0>*)<sym> = t615;

    // 0x1418b4820: and r13d, ecx
    *(bytes<0>*)<sym> = t616;

    // 0x1418b482a: mov edi, edx
    *(bytes<0>*)<sym> = t617;

    // 0x1418b482c: and edi, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1418b4835: and r14d, 0x17aeea00
    *(bytes<0>*)<sym> = t619;

    // 0x1418b483f: cmp r13d, r12d
    *(bytes<0>*)<sym> = t620;

    // 0x1418b485e: cmp r12d, r11d
    *(bytes<0>*)<sym> = t621;

    // 0x1418b4861: adc edx, 0xbd77500
    *(bytes<0>*)<sym> = t622;

    // 0x1418b486a: sub r11d, r14d
    *(bytes<0>*)<sym> = t623;

    // 0x1418b486d: sub r11d, r10d
    *(bytes<0>*)<sym> = t624;

    // 0x1418b487f: and r12d, ecx
    *(bytes<0>*)<sym> = t625;

    // 0x1418b4882: and edx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x1418b4891: or r14d, r10d
    *(bytes<0>*)<sym> = t627;

    // 0x1418b4894: neg r14d
    *(bytes<0>*)<sym> = t628;

    // 0x1418b4897: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = t629;

    // 0x1418b48a4: cmp r12d, edx
    *(bytes<0>*)<sym> = t630;

    // 0x1418b48b1: cmp edx, edi
    *(bytes<0>*)<sym> = t631;

    // 0x1418b48d3: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t632;
    *(uint8_t*)0x7fff001fee46 = t633;
    *(uint8_t*)0x7fff001fee45 = t634;
    *(uint8_t*)0x7fff001fee44 = t635;
    *(uint8_t*)0x7fff001fee43 = t636;
    *(uint8_t*)0x7fff001fee42 = t637;
    *(uint8_t*)0x7fff001fee41 = t638;
    *(uint64_t*)0x7fff001fee40 = v16173;

    // 0x1418b48de: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t639;
    *(uint8_t*)0x7fff001fee4e = t640;
    *(uint8_t*)0x7fff001fee4d = t641;
    *(uint8_t*)0x7fff001fee4c = t642;
    *(uint8_t*)0x7fff001fee4b = t643;
    *(uint8_t*)0x7fff001fee4a = t644;
    *(uint8_t*)0x7fff001fee49 = t645;
    *(uint64_t*)0x7fff001fee48 = v16188;

    // 0x1418b48ea: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t646;
    *(uint8_t*)0x7fff001fee76 = t647;
    *(uint8_t*)0x7fff001fee75 = t648;
    *(uint8_t*)0x7fff001fee74 = t649;
    *(uint8_t*)0x7fff001fee73 = t650;
    *(uint8_t*)0x7fff001fee72 = t651;
    *(uint8_t*)0x7fff001fee71 = t652;
    *(uint64_t*)0x7fff001fee70 = v16201;

    // 0x1418b48f3: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t653;
    *(uint8_t*)0x7fff001fef2e = t654;
    *(uint8_t*)0x7fff001fef2d = t655;
    *(uint8_t*)0x7fff001fef2c = t656;
    *(uint8_t*)0x7fff001fef2b = t657;
    *(uint8_t*)0x7fff001fef2a = t658;
    *(uint8_t*)0x7fff001fef29 = t659;
    *(uint64_t*)0x7fff001fef28 = v16214;

    // 0x1418b4902: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t660;
    *(uint8_t*)0x7fff001fef36 = t661;
    *(uint8_t*)0x7fff001fef35 = t662;
    *(uint8_t*)0x7fff001fef34 = t663;
    *(uint8_t*)0x7fff001fef33 = t664;
    *(uint8_t*)0x7fff001fef32 = t665;
    *(uint8_t*)0x7fff001fef31 = t666;
    *(uint64_t*)0x7fff001fef30 = v16227;

    // 0x1418b490e: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t667;
    *(uint8_t*)0x7fff001fef46 = t668;
    *(uint8_t*)0x7fff001fef45 = t669;
    *(uint8_t*)0x7fff001fef44 = t670;
    *(uint8_t*)0x7fff001fef43 = t671;
    *(uint8_t*)0x7fff001fef42 = t672;
    *(uint8_t*)0x7fff001fef41 = t673;
    *(uint64_t*)0x7fff001fef40 = v16240;

    // 0x1418b491d: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = t674;
    *(uint8_t*)0x7fff001fef4e = t675;
    *(uint8_t*)0x7fff001fef4d = t676;
    *(uint8_t*)0x7fff001fef4c = t677;
    *(uint8_t*)0x7fff001fef4b = t678;
    *(uint8_t*)0x7fff001fef4a = t679;
    *(uint8_t*)0x7fff001fef49 = t680;
    *(uint64_t*)0x7fff001fef48 = v16253;

    // 0x1418b4929: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t681;
    *(uint8_t*)0x7fff001fef6e = t682;
    *(uint8_t*)0x7fff001fef6d = t683;
    *(uint8_t*)0x7fff001fef6c = t684;
    *(uint8_t*)0x7fff001fef6b = t685;
    *(uint8_t*)0x7fff001fef6a = t686;
    *(uint8_t*)0x7fff001fef69 = t687;
    *(uint64_t*)0x7fff001fef68 = v16266;

    // 0x1418b4938: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t688;
    *(uint8_t*)0x7fff001fef9e = t689;
    *(uint8_t*)0x7fff001fef9d = t690;
    *(uint8_t*)0x7fff001fef9c = t691;
    *(uint8_t*)0x7fff001fef9b = t692;
    *(uint8_t*)0x7fff001fef9a = t693;
    *(uint8_t*)0x7fff001fef99 = t694;
    *(uint64_t*)0x7fff001fef98 = v16279;

    // 0x1418b4958: movzx edi, r11b
    *(bytes<0>*)<sym> = t695;
    *(bytes<0>*)<sym> = t696;

    // 0x1418b4993: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t697;
    *(uint8_t*)0x7fff001fefb6 = t698;
    *(uint8_t*)0x7fff001fefb5 = t699;
    *(uint8_t*)0x7fff001fefb4 = t700;
    *(uint8_t*)0x7fff001fefb3 = t701;
    *(uint8_t*)0x7fff001fefb2 = t702;
    *(uint8_t*)0x7fff001fefb1 = t703;
    *(uint64_t*)0x7fff001fefb0 = v16412;

    // 0x1418b4a0b: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t704;
    *(uint8_t*)0x7fff001fefde = t705;
    *(uint8_t*)0x7fff001fefdd = t706;
    *(uint8_t*)0x7fff001fefdc = t707;
    *(uint8_t*)0x7fff001fefdb = t708;
    *(uint8_t*)0x7fff001fefda = t709;
    *(uint8_t*)0x7fff001fefd9 = t710;
    *(uint64_t*)0x7fff001fefd8 = v16525;

    // 0x14042500d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x140425011;

    // 0x140444826: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x14044482b;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t711;
    *(uint8_t*)0x7fff001fee3e = t712;
    *(uint8_t*)0x7fff001fee3d = t713;
    *(uint8_t*)0x7fff001fee3c = t714;
    *(uint8_t*)0x7fff001fee3b = t715;
    *(uint8_t*)0x7fff001fee3a = t716;
    *(uint8_t*)0x7fff001fee39 = t717;
    *(uint64_t*)0x7fff001fee38 = v16780;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t718;
    *(uint8_t*)0x7fff001fee66 = t719;
    *(uint8_t*)0x7fff001fee65 = t720;
    *(uint8_t*)0x7fff001fee64 = t721;
    *(uint8_t*)0x7fff001fee63 = t722;
    *(uint8_t*)0x7fff001fee62 = t723;
    *(uint8_t*)0x7fff001fee61 = t724;
    *(uint64_t*)0x7fff001fee60 = v16786;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v16790;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t725;
    *(uint8_t*)0x7fff001fee86 = t726;
    *(uint8_t*)0x7fff001fee85 = t727;
    *(uint8_t*)0x7fff001fee84 = t728;
    *(uint8_t*)0x7fff001fee83 = t729;
    *(uint8_t*)0x7fff001fee82 = t730;
    *(uint8_t*)0x7fff001fee81 = t731;
    *(uint64_t*)0x7fff001fee80 = v16792;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t732;
    *(uint8_t*)0x7fff001feebe = t733;
    *(uint8_t*)0x7fff001feebd = t734;
    *(uint8_t*)0x7fff001feebc = t735;
    *(uint8_t*)0x7fff001feebb = t736;
    *(uint8_t*)0x7fff001feeba = t737;
    *(uint8_t*)0x7fff001feeb9 = t738;
    *(uint64_t*)0x7fff001feeb8 = v16800;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t739;
    *(uint8_t*)0x7fff001fee2e = t740;
    *(uint8_t*)0x7fff001fee2d = t741;
    *(uint8_t*)0x7fff001fee2c = t742;
    *(uint8_t*)0x7fff001fee2b = t743;
    *(uint8_t*)0x7fff001fee2a = t744;
    *(uint8_t*)0x7fff001fee29 = t745;
    *(uint64_t*)0x7fff001fee28 = v16812;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v17066;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t746;
    *(uint8_t*)0x7fff001fee2e = t747;
    *(uint8_t*)0x7fff001fee2d = t748;
    *(uint8_t*)0x7fff001fee2c = t749;
    *(uint8_t*)0x7fff001fee2b = t750;
    *(uint8_t*)0x7fff001fee2a = t751;
    *(uint8_t*)0x7fff001fee29 = t752;
    *(uint64_t*)0x7fff001fee28 = v17080;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v17114;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t753;
    *(uint8_t*)0x7fff001fee26 = t754;
    *(uint8_t*)0x7fff001fee25 = t755;
    *(uint8_t*)0x7fff001fee24 = t756;
    *(uint8_t*)0x7fff001fee23 = t757;
    *(uint8_t*)0x7fff001fee22 = t758;
    *(uint8_t*)0x7fff001fee21 = t759;
    *(uint64_t*)0x7fff001fee20 = v17127;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t760;
    *(uint8_t*)0x7fff001fee1e = t761;
    *(uint8_t*)0x7fff001fee1d = t762;
    *(uint8_t*)0x7fff001fee1c = t763;
    *(uint8_t*)0x7fff001fee1b = t764;
    *(uint8_t*)0x7fff001fee1a = t765;
    *(uint8_t*)0x7fff001fee19 = t766;
    *(uint64_t*)0x7fff001fee18 = v16830;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v17189;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t767;
    *(uint8_t*)0x7fff001fef1e = t768;
    *(uint8_t*)0x7fff001fef1d = t769;
    *(uint8_t*)0x7fff001fef1c = t770;
    *(uint8_t*)0x7fff001fef1b = t771;
    *(uint8_t*)0x7fff001fef1a = t772;
    *(uint8_t*)0x7fff001fef19 = t773;
    *(uint64_t*)0x7fff001fef18 = v16810;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t774;
    *(uint8_t*)0x7fff001fef26 = t775;
    *(uint8_t*)0x7fff001fef25 = t776;
    *(uint8_t*)0x7fff001fef24 = t777;
    *(uint8_t*)0x7fff001fef23 = t778;
    *(uint8_t*)0x7fff001fef22 = t779;
    *(uint8_t*)0x7fff001fef21 = t780;
    *(uint64_t*)0x7fff001fef20 = v17205;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t781;
    *(uint8_t*)0x7fff001fef2e = t782;
    *(uint8_t*)0x7fff001fef2d = t783;
    *(uint8_t*)0x7fff001fef2c = t784;
    *(uint8_t*)0x7fff001fef2b = t785;
    *(uint8_t*)0x7fff001fef2a = t786;
    *(uint8_t*)0x7fff001fef29 = t787;
    *(uint64_t*)0x7fff001fef28 = v16814;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t788;
    *(uint8_t*)0x7fff001fef36 = t789;
    *(uint8_t*)0x7fff001fef35 = t790;
    *(uint8_t*)0x7fff001fef34 = t791;
    *(uint8_t*)0x7fff001fef33 = t792;
    *(uint8_t*)0x7fff001fef32 = t793;
    *(uint8_t*)0x7fff001fef31 = t794;
    *(uint64_t*)0x7fff001fef30 = v16816;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint8_t*)0x7fff001fef3f = t795;
    *(uint8_t*)0x7fff001fef3e = t796;
    *(uint8_t*)0x7fff001fef3d = t797;
    *(uint8_t*)0x7fff001fef3c = t798;
    *(uint8_t*)0x7fff001fef3b = t799;
    *(uint8_t*)0x7fff001fef3a = t800;
    *(uint8_t*)0x7fff001fef39 = t801;
    *(uint64_t*)0x7fff001fef38 = v16818;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t802;
    *(uint8_t*)0x7fff001fef56 = t803;
    *(uint8_t*)0x7fff001fef55 = t804;
    *(uint8_t*)0x7fff001fef54 = t805;
    *(uint8_t*)0x7fff001fef53 = t806;
    *(uint8_t*)0x7fff001fef52 = t807;
    *(uint8_t*)0x7fff001fef51 = t808;
    *(uint64_t*)0x7fff001fef50 = v16822;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = t809;
    *(uint8_t*)0x7fff001fef5e = t810;
    *(uint8_t*)0x7fff001fef5d = t811;
    *(uint8_t*)0x7fff001fef5c = t812;
    *(uint8_t*)0x7fff001fef5b = t813;
    *(uint8_t*)0x7fff001fef5a = t814;
    *(uint8_t*)0x7fff001fef59 = t815;
    *(uint64_t*)0x7fff001fef58 = v16824;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t816;
    *(uint8_t*)0x7fff001fef86 = t817;
    *(uint8_t*)0x7fff001fef85 = t818;
    *(uint8_t*)0x7fff001fef84 = t819;
    *(uint8_t*)0x7fff001fef83 = t820;
    *(uint8_t*)0x7fff001fef82 = t821;
    *(uint8_t*)0x7fff001fef81 = t822;
    *(uint64_t*)0x7fff001fef80 = v17202;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t823;
    *(uint8_t*)0x7fff001fef8e = t824;
    *(uint8_t*)0x7fff001fef8d = t825;
    *(uint8_t*)0x7fff001fef8c = t826;
    *(uint8_t*)0x7fff001fef8b = t827;
    *(uint8_t*)0x7fff001fef8a = t828;
    *(uint8_t*)0x7fff001fef89 = t829;
    *(uint64_t*)0x7fff001fef88 = v16832;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t830;
    *(uint8_t*)0x7fff001fefa6 = t831;
    *(uint8_t*)0x7fff001fefa5 = t832;
    *(uint8_t*)0x7fff001fefa4 = t833;
    *(uint8_t*)0x7fff001fefa3 = t834;
    *(uint8_t*)0x7fff001fefa2 = t835;
    *(uint8_t*)0x7fff001fefa1 = t836;
    *(uint64_t*)0x7fff001fefa0 = v16836;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x141e741da: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x141e741ed: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x40;
    *(uint8_t*)0x7fff001fefd2 = 0x44;
    *(uint8_t*)0x7fff001fefd1 = 0x22;
    *(uint64_t*)0x7fff001fefd0 = v17505;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v17527;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t837;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v16893;
    *(uint8_t*)0x7fff001fedde = v16894;
    *(uint8_t*)0x7fff001feddd = v16895;
    *(uint8_t*)0x7fff001feddc = v16896;
    *(uint8_t*)0x7fff001feddb = v16897;
    *(uint8_t*)0x7fff001fedda = v16898;
    *(uint8_t*)0x7fff001fedd9 = v16899;
    *(uint8_t*)0x7fff001fedd8 = v16900;
    *(uint8_t*)0x7fff001fedd7 = v16874;
    *(uint8_t*)0x7fff001fedd6 = v16875;
    *(uint8_t*)0x7fff001fedd5 = v16876;
    *(uint8_t*)0x7fff001fedd4 = v16877;
    *(uint8_t*)0x7fff001fedd3 = v16878;
    *(uint8_t*)0x7fff001fedd2 = v16879;
    *(uint8_t*)0x7fff001fedd1 = v16880;
    *(uint128_t*)0x7fff001fedd0 = v17560;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t838;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v16923;
    *(uint8_t*)0x7fff001fedfe = v16924;
    *(uint8_t*)0x7fff001fedfd = v16925;
    *(uint8_t*)0x7fff001fedfc = v16926;
    *(uint8_t*)0x7fff001fedfb = v16927;
    *(uint8_t*)0x7fff001fedfa = v16928;
    *(uint8_t*)0x7fff001fedf9 = v16929;
    *(uint8_t*)0x7fff001fedf7 = v16904;
    *(uint8_t*)0x7fff001fedf6 = v16905;
    *(uint8_t*)0x7fff001fedf5 = v16906;
    *(uint8_t*)0x7fff001fedf4 = v16907;
    *(uint8_t*)0x7fff001fedf3 = v16908;
    *(uint8_t*)0x7fff001fedf2 = v16909;
    *(uint8_t*)0x7fff001fedf1 = v16910;
    *(uint128_t*)0x7fff001fedf0 = v17637;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t839;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v16964;
    *(uint8_t*)0x7fff001fee1e = v16965;
    *(uint8_t*)0x7fff001fee1d = v16966;
    *(uint8_t*)0x7fff001fee1c = v16967;
    *(uint8_t*)0x7fff001fee1b = v16968;
    *(uint8_t*)0x7fff001fee1a = v16969;
    *(uint8_t*)0x7fff001fee19 = v16970;
    *(uint8_t*)0x7fff001fee17 = v16953;
    *(uint8_t*)0x7fff001fee16 = v16954;
    *(uint8_t*)0x7fff001fee15 = v16955;
    *(uint8_t*)0x7fff001fee14 = v16956;
    *(uint8_t*)0x7fff001fee13 = v16957;
    *(uint8_t*)0x7fff001fee12 = v16958;
    *(uint8_t*)0x7fff001fee11 = v16959;
    *(uint128_t*)0x7fff001fee10 = v17714;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t840;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v17070;
    *(uint8_t*)0x7fff001fee5e = v17071;
    *(uint8_t*)0x7fff001fee5d = v17072;
    *(uint8_t*)0x7fff001fee5c = v17073;
    *(uint8_t*)0x7fff001fee5b = v17074;
    *(uint8_t*)0x7fff001fee5a = v17075;
    *(uint8_t*)0x7fff001fee59 = v17076;
    *(uint8_t*)0x7fff001fee58 = v17077;
    *(uint8_t*)0x7fff001fee57 = v17032;
    *(uint8_t*)0x7fff001fee56 = v17033;
    *(uint8_t*)0x7fff001fee55 = v17034;
    *(uint8_t*)0x7fff001fee54 = v17035;
    *(uint8_t*)0x7fff001fee53 = v17036;
    *(uint8_t*)0x7fff001fee52 = v17037;
    *(uint8_t*)0x7fff001fee51 = v17038;
    *(uint128_t*)0x7fff001fee50 = v17867;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t841;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v17260;
    *(uint8_t*)0x7fff001feebe = v17261;
    *(uint8_t*)0x7fff001feebd = v17262;
    *(uint8_t*)0x7fff001feebc = v17263;
    *(uint8_t*)0x7fff001feebb = v17264;
    *(uint8_t*)0x7fff001feeba = v17265;
    *(uint8_t*)0x7fff001feeb9 = v17266;
    *(uint8_t*)0x7fff001feeb7 = v17249;
    *(uint8_t*)0x7fff001feeb6 = v17250;
    *(uint8_t*)0x7fff001feeb5 = v17251;
    *(uint8_t*)0x7fff001feeb4 = v17252;
    *(uint8_t*)0x7fff001feeb3 = v17253;
    *(uint8_t*)0x7fff001feeb2 = v17254;
    *(uint8_t*)0x7fff001feeb1 = v17255;
    *(uint128_t*)0x7fff001feeb0 = v18096;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t842;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v17282;
    *(uint8_t*)0x7fff001feece = v17283;
    *(uint8_t*)0x7fff001feecd = v17284;
    *(uint8_t*)0x7fff001feecc = v17285;
    *(uint8_t*)0x7fff001feecb = v17286;
    *(uint8_t*)0x7fff001feeca = v17287;
    *(uint8_t*)0x7fff001feec9 = v17288;
    *(uint8_t*)0x7fff001feec7 = v17271;
    *(uint8_t*)0x7fff001feec6 = v17272;
    *(uint8_t*)0x7fff001feec5 = v17273;
    *(uint8_t*)0x7fff001feec4 = v17274;
    *(uint8_t*)0x7fff001feec3 = v17275;
    *(uint8_t*)0x7fff001feec2 = v17276;
    *(uint8_t*)0x7fff001feec1 = v17277;
    *(uint128_t*)0x7fff001feec0 = v18135;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t843;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v17312;
    *(uint8_t*)0x7fff001feede = v17313;
    *(uint8_t*)0x7fff001feedd = v17314;
    *(uint8_t*)0x7fff001feedc = v17315;
    *(uint8_t*)0x7fff001feedb = v17316;
    *(uint8_t*)0x7fff001feeda = v17317;
    *(uint8_t*)0x7fff001feed9 = v17318;
    *(uint8_t*)0x7fff001feed7 = v17293;
    *(uint8_t*)0x7fff001feed6 = v17294;
    *(uint8_t*)0x7fff001feed5 = v17295;
    *(uint8_t*)0x7fff001feed4 = v17296;
    *(uint8_t*)0x7fff001feed3 = v17297;
    *(uint8_t*)0x7fff001feed2 = v17298;
    *(uint8_t*)0x7fff001feed1 = v17299;
    *(uint128_t*)0x7fff001feed0 = v18174;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t844;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v17323;
    *(uint8_t*)0x7fff001feeee = v17324;
    *(uint8_t*)0x7fff001feeed = v17325;
    *(uint8_t*)0x7fff001feeec = v17326;
    *(uint8_t*)0x7fff001feeeb = v17327;
    *(uint8_t*)0x7fff001feeea = v17328;
    *(uint8_t*)0x7fff001feee9 = v17329;
    *(uint8_t*)0x7fff001feee7 = v17304;
    *(uint8_t*)0x7fff001feee6 = v17305;
    *(uint8_t*)0x7fff001feee5 = v17306;
    *(uint8_t*)0x7fff001feee4 = v17307;
    *(uint8_t*)0x7fff001feee3 = v17308;
    *(uint8_t*)0x7fff001feee2 = v17309;
    *(uint8_t*)0x7fff001feee1 = v17310;
    *(uint128_t*)0x7fff001feee0 = v18213;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t845;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v17353;
    *(uint8_t*)0x7fff001feefe = v17354;
    *(uint8_t*)0x7fff001feefd = v17355;
    *(uint8_t*)0x7fff001feefc = v17356;
    *(uint8_t*)0x7fff001feefb = v17357;
    *(uint8_t*)0x7fff001feefa = v17358;
    *(uint8_t*)0x7fff001feef9 = v17359;
    *(uint8_t*)0x7fff001feef7 = v17334;
    *(uint8_t*)0x7fff001feef6 = v17335;
    *(uint8_t*)0x7fff001feef5 = v17336;
    *(uint8_t*)0x7fff001feef4 = v17337;
    *(uint8_t*)0x7fff001feef3 = v17338;
    *(uint8_t*)0x7fff001feef2 = v17339;
    *(uint8_t*)0x7fff001feef1 = v17340;
    *(uint128_t*)0x7fff001feef0 = v18252;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t846;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v17383;
    *(uint8_t*)0x7fff001fef1e = v17384;
    *(uint8_t*)0x7fff001fef1d = v17385;
    *(uint8_t*)0x7fff001fef1c = v17386;
    *(uint8_t*)0x7fff001fef1b = v17387;
    *(uint8_t*)0x7fff001fef1a = v17388;
    *(uint8_t*)0x7fff001fef19 = v17389;
    *(uint8_t*)0x7fff001fef17 = v17364;
    *(uint8_t*)0x7fff001fef16 = v17365;
    *(uint8_t*)0x7fff001fef15 = v17366;
    *(uint8_t*)0x7fff001fef14 = v17367;
    *(uint8_t*)0x7fff001fef13 = v17368;
    *(uint8_t*)0x7fff001fef12 = v17369;
    *(uint8_t*)0x7fff001fef11 = v17370;
    *(uint128_t*)0x7fff001fef10 = v18329;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t847;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v17413;
    *(uint8_t*)0x7fff001fef2e = v17414;
    *(uint8_t*)0x7fff001fef2d = v17415;
    *(uint8_t*)0x7fff001fef2c = v17416;
    *(uint8_t*)0x7fff001fef2b = v17417;
    *(uint8_t*)0x7fff001fef2a = v17418;
    *(uint8_t*)0x7fff001fef29 = v17419;
    *(uint8_t*)0x7fff001fef27 = v17394;
    *(uint8_t*)0x7fff001fef26 = v17395;
    *(uint8_t*)0x7fff001fef25 = v17396;
    *(uint8_t*)0x7fff001fef24 = v17397;
    *(uint8_t*)0x7fff001fef23 = v17398;
    *(uint8_t*)0x7fff001fef22 = v17399;
    *(uint8_t*)0x7fff001fef21 = v17400;
    *(uint128_t*)0x7fff001fef20 = v18368;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t848;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v17424;
    *(uint8_t*)0x7fff001fef3e = v17425;
    *(uint8_t*)0x7fff001fef3d = v17426;
    *(uint8_t*)0x7fff001fef3c = v17427;
    *(uint8_t*)0x7fff001fef3b = v17428;
    *(uint8_t*)0x7fff001fef3a = v17429;
    *(uint8_t*)0x7fff001fef39 = v17430;
    *(uint8_t*)0x7fff001fef37 = v17405;
    *(uint8_t*)0x7fff001fef36 = v17406;
    *(uint8_t*)0x7fff001fef35 = v17407;
    *(uint8_t*)0x7fff001fef34 = v17408;
    *(uint8_t*)0x7fff001fef33 = v17409;
    *(uint8_t*)0x7fff001fef32 = v17410;
    *(uint8_t*)0x7fff001fef31 = v17411;
    *(uint128_t*)0x7fff001fef30 = v18407;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e1010a: mov qword ptr [rsi - 8], rdx
    *(uint8_t*)0x7fff001feff7 = t849;
    *(uint8_t*)0x7fff001feff6 = t850;
    *(uint8_t*)0x7fff001feff5 = t851;
    *(uint8_t*)0x7fff001feff4 = t852;
    *(uint8_t*)0x7fff001feff3 = t853;
    *(uint8_t*)0x7fff001feff2 = t854;
    *(uint8_t*)0x7fff001feff1 = t855;
    *(uint64_t*)0x7fff001feff0 = v18543;

    // 0x141e1010e: mov qword ptr [rsi - 0x10], r8
    *(uint8_t*)0x7fff001fefef = t856;
    *(uint8_t*)0x7fff001fefee = t857;
    *(uint8_t*)0x7fff001fefed = t858;
    *(uint8_t*)0x7fff001fefec = t859;
    *(uint8_t*)0x7fff001fefeb = t860;
    *(uint8_t*)0x7fff001fefea = t861;
    *(uint8_t*)0x7fff001fefe9 = t862;
    *(uint64_t*)0x7fff001fefe8 = v18551;

    // 0x141e10112: mov qword ptr [rsi - 0x18], rdi
    *(uint8_t*)0x7fff001fefe7 = t863;
    *(uint8_t*)0x7fff001fefe6 = t864;
    *(uint8_t*)0x7fff001fefe5 = t865;
    *(uint8_t*)0x7fff001fefe4 = t866;
    *(uint8_t*)0x7fff001fefe3 = t867;
    *(uint8_t*)0x7fff001fefe2 = t868;
    *(uint8_t*)0x7fff001fefe1 = t869;
    *(uint64_t*)0x7fff001fefe0 = v18549;

    // 0x141e1011a: mov qword ptr [rsi - 0x20], 0xeac3bbc
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0xe;
    *(uint8_t*)0x7fff001fefda = 0xac;
    *(uint8_t*)0x7fff001fefd9 = 0x3b;
    *(uint64_t*)0x7fff001fefd8 = 0xeac3bbc;

    // 0x141e10122: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v18588;

    // 0x141e10130: mov qword ptr [rsi - 0x60], rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x1b;
    *(uint8_t*)0x7fff001fef99 = 0x8;
    *(uint64_t*)0x7fff001fef98 = v18612;

    // 0x141e10141: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fedd7 = t870;
    *(uint8_t*)0x7fff001fedd6 = t871;
    *(uint8_t*)0x7fff001fedd5 = t872;
    *(uint8_t*)0x7fff001fedd4 = t873;
    *(uint8_t*)0x7fff001fedd3 = t874;
    *(uint8_t*)0x7fff001fedd2 = t875;
    *(uint8_t*)0x7fff001fedd1 = t876;
    *(uint64_t*)0x7fff001fedd0 = v18627;

    // 0x141e10145: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee57 = t877;
    *(uint8_t*)0x7fff001fee56 = t878;
    *(uint8_t*)0x7fff001fee55 = t879;
    *(uint8_t*)0x7fff001fee54 = t880;
    *(uint8_t*)0x7fff001fee53 = t881;
    *(uint8_t*)0x7fff001fee52 = t882;
    *(uint8_t*)0x7fff001fee51 = t883;
    *(uint64_t*)0x7fff001fee50 = v18553;

    // 0x141e1014d: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint64_t*)0x7fff001feeb8 = v18588;

    // 0x141e10155: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001fef1f = t870;
    *(uint8_t*)0x7fff001fef1e = t871;
    *(uint8_t*)0x7fff001fef1d = t872;
    *(uint8_t*)0x7fff001fef1c = t873;
    *(uint8_t*)0x7fff001fef1b = t874;
    *(uint8_t*)0x7fff001fef1a = t875;
    *(uint8_t*)0x7fff001fef19 = t876;
    *(uint64_t*)0x7fff001fef18 = v18627;

    // 0x141e1015d: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef27 = t884;
    *(uint8_t*)0x7fff001fef26 = t885;
    *(uint8_t*)0x7fff001fef25 = t886;
    *(uint8_t*)0x7fff001fef24 = t887;
    *(uint8_t*)0x7fff001fef23 = t888;
    *(uint8_t*)0x7fff001fef22 = t889;
    *(uint8_t*)0x7fff001fef21 = t890;
    *(uint64_t*)0x7fff001fef20 = v18541;

    // 0x141e10165: mov qword ptr [r12 + 0x168], 0x20
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x20;

    // 0x1403ec6bd: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x3e;
    *(uint8_t*)0x7fff001fedc9 = 0xc6;
    *(uint64_t*)0x7fff001fedc8 = 0x1403ec6c2;

    // 0x1403ec6ca: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x3e;
    *(uint8_t*)0x7fff001fef89 = 0xc6;
    *(uint64_t*)0x7fff001fef88 = 0x1403ec6ce;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fef87 = t891;
    *(uint8_t*)0x7fff001fef86 = t892;
    *(uint8_t*)0x7fff001fef85 = t893;
    *(uint8_t*)0x7fff001fef84 = t894;
    *(uint8_t*)0x7fff001fef83 = t895;
    *(uint8_t*)0x7fff001fef82 = t896;
    *(uint8_t*)0x7fff001fef81 = t897;
    *(uint64_t*)0x7fff001fef80 = v18743;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fef7f = t898;
    *(uint8_t*)0x7fff001fef7e = t899;
    *(uint8_t*)0x7fff001fef7d = t900;
    *(uint8_t*)0x7fff001fef7c = t901;
    *(uint8_t*)0x7fff001fef7b = t902;
    *(uint8_t*)0x7fff001fef7a = t903;
    *(uint8_t*)0x7fff001fef79 = t904;
    *(uint64_t*)0x7fff001fef78 = v18775;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fef77 = t905;
    *(uint8_t*)0x7fff001fef76 = t906;
    *(uint8_t*)0x7fff001fef75 = t907;
    *(uint8_t*)0x7fff001fef74 = t908;
    *(uint8_t*)0x7fff001fef73 = t909;
    *(uint8_t*)0x7fff001fef72 = t910;
    *(uint8_t*)0x7fff001fef71 = t911;
    *(uint64_t*)0x7fff001fef70 = v18773;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x1b;
    *(uint8_t*)0x7fff001fef49 = 0x9;
    *(uint64_t*)0x7fff001fef48 = 0x1401b090d;

    // 0x1f55b9e4316d50: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t912;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t912;

    // 0x1f55b9e4316d52: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t913;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t913;

    // 0x1f55b9e4316d54: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t914;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t914;

    // 0x1f55b9e4316d56: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t915;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t915;

    // 0x1f55b9e4316d58: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t916;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t916;

    // 0x1f55b9e4316d5a: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t917;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t917;

    // 0x1f55b9e4316d5c: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t918;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t918;

    // 0x1f55b9e4316d5e: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t919;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t919;

    // 0x1f55b9e4316d60: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t920;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t920;

    // 0x1f55b9e4316d62: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t921;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t921;

    // 0x1f55b9e4316d64: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t922;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t922;

    // 0x1f55b9e4316d66: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t923;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t923;

    // 0x1f55b9e4316d68: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t924;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t924;

    // 0x1f55b9e4316d6a: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t925;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t925;

    // 0x1f55b9e4316d6c: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t926;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t926;

    // 0x1f55b9e4316d6e: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t927;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t927;

    // 0x1f55b9e4316d70: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t928;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t928;

    // 0x1f55b9e4316d72: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t929;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t929;

    // 0x1f55b9e4316d74: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t930;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t930;

    // 0x1f55b9e4316d76: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t931;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t931;

    // 0x1f55b9e4316d78: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t932;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t932;

    // 0x1f55b9e4316d7a: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t933;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t933;

    // 0x1f55b9e4316d7c: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t934;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t934;

    // 0x1f55b9e4316d7e: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t935;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t935;

    // 0x1f55b9e4316d80: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t936;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t936;

    // 0x1f55b9e4316d82: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t937;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t937;

    // 0x1f55b9e4316d84: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t938;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t938;

    // 0x1f55b9e4316d86: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t939;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t939;

    // 0x1f55b9e4316d88: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t940;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t940;

    // 0x1f55b9e4316d8a: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t941;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t941;

    // 0x1f55b9e4316d8c: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t942;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t942;

    // 0x1f55b9e4316d8e: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t943;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t943;

    // 0x1f55b9e4316d90: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t944;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t944;

    // 0x1f55b9e4316d92: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t945;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t945;

    // 0x1f55b9e4316d94: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t946;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t946;

    // 0x1f55b9e4316d96: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t947;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t947;

    // 0x1f55b9e4316d98: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t948;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t948;

    // 0x1f55b9e4316d9a: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t949;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t949;

    // 0x1f55b9e4316d9c: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t950;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t950;

    // 0x1f55b9e4316d9e: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t951;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t951;

    // 0x1f55b9e4316da0: add byte ptr [rax], al
    *(uint8_t*)0x8f50ee9ec1db6de2 = t952;
    *(uint8_t*)0x8f50ee9ec1db6de2 = t952;
```
