# Devirtualized pseudocode — chain driver_1403c341a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c341a` |
| seed | `0x954f42feb5938779` |
| insns_emulated | `4000` |
| expected_insns | `1458` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa9a21c8d3c9da174` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2171 |
| raw mem_writes | 5259 |
| stmts after lifting | 4332 |
| constant-only writes before fold | 2604 |
| constant-only writes after fold  | 2604 |
| byte-stores coalesced | 296 |
| stmts killed by DCE | 1841 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.63 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xe9e744848607c49a
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xa9a21c8d3c9da176
```

## CSE common sub-expressions

```
    t1 = (v5128 - v5130)
    t2 = (v5182 - v5186)
    t3 = (v5186 - v4966)
    t4 = (v5321 + v5196)
    t5 = (v5327 - v5178)
    t6 = (v5374 + v5378)
    t7 = (v5366 - v5378)
    t8 = (v5417 - v5419)
    t9 = (v5435 - v5419)
   t10 = (v5437 - v5429)
   t11 = (v5459 - v5433)
   t12 = (v5184 - v5130)
   t13 = (v5479 + v5461)
   t14 = (v5429 + v5445)
   t15 = (v5680 - v5529)
   t16 = (v5702 + v2782)
   t17 = (v6210 + 0xffffffffffffff80)
   t18 = -(v5702)
   t19 = (v7340 ^ v7336)
   t20 = (v7342 * v7336)
   t21 = (v7353 >> 0x3c)
   t22 = (v7362 >> 0x20)
   t23 = (v7364 >> (zext<64>(extract<7:0>(v7355)) & 0x3f))
   t24 = (v7371 ^ v7349)
   t25 = (v7413 * v7336)
   t26 = (v7426 ^ v7424)
   t27 = (v7428 * v7424)
   t28 = (v7439 >> 0x3c)
   t29 = (v7448 >> 0x20)
   t30 = (v7450 >> (zext<64>(extract<7:0>(v7441)) & 0x3f))
   t31 = (v7457 ^ v7435)
   t32 = (v7464 * v7424)
   t33 = (v7471 ^ v7420)
   t34 = (v7482 ^ v7475)
   t35 = (v7493 ^ v7491)
   t36 = (v7495 * v7491)
   t37 = (v7506 >> 0x3c)
   t38 = (v7515 >> 0x20)
   t39 = (v7517 >> (zext<64>(extract<7:0>(v7508)) & 0x3f))
   t40 = (v7524 ^ v7502)
   t41 = (v7531 * v7491)
   t42 = (v7538 ^ v7420)
   t43 = (v7551 ^ v7549)
   t44 = (v7553 * v7549)
   t45 = (v7564 >> 0x3c)
   t46 = (v7573 >> 0x20)
   t47 = (v7575 >> (zext<64>(extract<7:0>(v7566)) & 0x3f))
   t48 = (v7589 ^ v7542)
   t49 = (v7591 | v7484)
   t50 = (v7582 ^ v7560)
   t51 = (v7605 * v7549)
   t52 = (v7612 ^ v7420)
   t53 = (v7623 ^ v7616)
   t54 = (v7625 | v7598)
   t55 = concat(0x0, ((v7674 == 1) ? 0x1 : 0x0))
   t56 = (v7697 ^ v7695)
   t57 = (v7699 * v7695)
   t58 = (v7710 >> 0x3c)
   t59 = (v7719 >> 0x20)
   t60 = (v7721 >> (zext<64>(extract<7:0>(v7712)) & 0x3f))
   t61 = (v7728 ^ v7706)
   t62 = (v7759 * v7695)
   t63 = (v7766 ^ v7420)
   t64 = (v7788 - v7073)
   t65 = (v7822 + v7814)
   t66 = (v7920 * v7338)
   t67 = (v7926 * v7338)
   t68 = (v7922 + v7945)
   t69 = (v7967 - v7961)
   t70 = (v7934 + v7961)
   t71 = (v7338 - v7983)
   t72 = (v7991 - v7979)
   t73 = (v7999 + v7941)
   t74 = (v7928 + v7945)
   t75 = (v8015 - v7961)
   t76 = (v8023 - v7979)
   t77 = (v7983 + v7979)
   t78 = (v8031 - v8049)
   t79 = (v8007 - v8049)
   t80 = (v8039 + v8049)
   t81 = (v8119 + v8111)
   t82 = zext<?>(v8176)
   t83 = zext<?>(v8179)
   t84 = zext<?>(v8189)
   t85 = zext<?>(v8192)
   t86 = zext<?>(v8200)
   t87 = zext<?>(v8209)
   t88 = zext<?>(v8218)
   t89 = zext<?>(v8226)
   t90 = zext<?>(v8235)
   t91 = zext<?>(v8244)
   t92 = zext<?>(v8253)
   t93 = (v8261 >> 0x16)
   t94 = zext<?>(v8270)
   t95 = zext<?>(v8273)
   t96 = (v8281 >> 0x15)
   t97 = zext<?>(v8290)
   t98 = concat(0x0, (((~(v8307) & ~(v8311)) == 1) ? 0x1 : 0x0))
   t99 = zext<?>(v8323)
  t100 = zext<?>(v8334)
  t101 = zext<?>(v8343)
  t102 = (v8344 << 0x16)
  t103 = (v8254 | v8354)
  t104 = zext<?>(v8368)
  t105 = zext<?>(v8376)
  t106 = (v8384 >> 0x2c)
  t107 = (v8393 >> 0x2b)
  t108 = zext<?>(v8402)
  t109 = zext<?>(v8417)
  t110 = concat(0x0, ((v8423 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v8427)
  t112 = concat(0x0, (((~(v8444) & ~(v8448)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v8452)
  t114 = zext<?>(v8460)
  t115 = zext<?>(v8476)
  t116 = zext<?>(v8485)
  t117 = (v8494 & v8361)
  t118 = zext<?>(v8503)
  t119 = (v8504 << 0x2c)
  t120 = (v8496 | v8512)
  t121 = (v8526 - v8519)
  t122 = -(v8519)
  t123 = (v8540 + v8519)
  t124 = (v8546 - v8540)
  t125 = (v8538 - v8540)
  t126 = (v8554 + v8572)
  t127 = (v8564 - v8572)
  t128 = (v8648 + v8576)
  t129 = (v8668 - v8670)
  t130 = (v8736 + v8670)
  t131 = (v8748 - v8750)
  t132 = (v8760 + v8750)
  t133 = (v9003 - v8750)
  t134 = (v9038 + v8750)
  t135 = zext<?>(v9149)
  t136 = (v9150 - v9063)
  t137 = (v9154 - v9143)
  t138 = (v9231 + v4966)
  t139 = (v9254 - v9256)
  t140 = (v9266 + v9256)
  t141 = (v9147 + v9557)
  t142 = (v9559 + v9417)
  t143 = (v9579 - v9575)
  t144 = (v9549 + v9581)
  t145 = (v9063 - v9599)
  t146 = (v9603 + v9417)
  t147 = (v9611 - v9575)
  t148 = (v9619 + v9557)
  t149 = (v9567 - v9599)
  t150 = (v9635 - v9575)
  t151 = (v9575 + v9411)
  t152 = (v9651 + v9599)
  t153 = (v9687 + v9679)
  t154 = (v9726 - v9094)
  t155 = (v9734 + v9762)
  t156 = -(v9762)
  t157 = (v9782 + v9766)
  t158 = (v9998 + v7770)
  t159 = (v10036 + v10028)
  t160 = (v10312 - v10295)
  t161 = (v12183 ^ v12181)
  t162 = (v12185 * v12181)
  t163 = (v12196 >> 0x3c)
  t164 = (v12205 >> 0x20)
  t165 = (v12207 >> (zext<64>(extract<7:0>(v12198)) & 0x3f))
  t166 = (v12223 ^ v12221)
  t167 = (v12225 * v12221)
  t168 = (v12236 >> 0x3c)
  t169 = (v12245 >> 0x20)
  t170 = (v12247 >> (zext<64>(extract<7:0>(v12238)) & 0x3f))
  t171 = (v12214 ^ v12192)
  t172 = (v12261 * v12181)
  t173 = (v12254 ^ v12232)
  t174 = (v12272 * v12221)
  t175 = (v12268 ^ v12279)
  t176 = (v12290 ^ v12283)
  t177 = (v12301 ^ v12299)
  t178 = (v12303 * v12299)
  t179 = (v12314 >> 0x3c)
  t180 = (v12323 >> 0x20)
  t181 = (v12325 >> (zext<64>(extract<7:0>(v12316)) & 0x3f))
  t182 = (v12332 ^ v12310)
  t183 = (v12339 * v12299)
  t184 = (v12346 ^ v12279)
  t185 = (v12357 ^ v12350)
  t186 = (v12368 ^ v12366)
  t187 = (v12381 * v12366)
  t188 = (v12392 >> 0x3c)
  t189 = (v12401 >> 0x20)
  t190 = (v12403 >> (zext<64>(extract<7:0>(v12394)) & 0x3f))
  t191 = (v12359 | v12292)
  t192 = (v12410 ^ v12388)
  t193 = (v12424 * v12366)
  t194 = (v12431 ^ v12279)
  t195 = (v12442 ^ v12435)
  t196 = (v12444 | v12417)
  t197 = concat(0x0, ((v12494 == 1) ? 0x1 : 0x0))
  t198 = (v12522 ^ v12520)
  t199 = (v12524 * v12520)
  t200 = (v12535 >> 0x3c)
  t201 = (v12544 >> 0x20)
  t202 = (v12546 >> (zext<64>(extract<7:0>(v12537)) & 0x3f))
  t203 = (v12553 ^ v12531)
  t204 = (v12560 * v12520)
  t205 = (v12567 ^ v12279)
  t206 = (v12578 - v12173)
  t207 = (v12596 + v12588)
  t208 = concat(extract<63:8>(v11601), 0x0)
  t209 = (v13150 * v13152)
  t210 = (v13152 - v13158)
  t211 = -(v13174)
  t212 = (v13160 - v13220)
  t213 = (v13154 - v13174)
  t214 = (v13174 + v13216)
  t215 = (v13236 - v13216)
  t216 = (v13372 & v13368)
  t217 = (v13374 + v13374)
  t218 = (v13370 + v13368)
  t219 = (v13389 - v13381)
  t220 = (v13391 & v13401)
  t221 = (v13410 >> 0x25)
  t222 = (v13419 >> 0x24)
  t223 = zext<?>(v13430)
  t224 = (v13393 & v13401)
  t225 = concat(0x0, (((~(v13454) & ~(v13458)) == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v13479)
  t227 = zext<?>(v13523)
  t228 = zext<?>(v13545)
  t229 = zext<?>(v13554)
  t230 = (v13555 << 0x25)
  t231 = (v13563 | v13438)
  t232 = (v13595 - v13570)
  t233 = (v13421 - v13570)
  t234 = (v14009 & 0xffffffffffffff00)
  t235 = (v14018 | v14011)
  t236 = (v14027 * v14020)
  t237 = (v14059 * v14007)
  t238 = (v14065 * v14044)
  t239 = (v14061 + v14067)
  t240 = (v14029 - v14007)
  t241 = (v14079 + v14067)
  t242 = (v12571 - v14111)
  t243 = (v14127 + v14119)
  t244 = (v14176 - v14174)
  t245 = -(v14174)
  t246 = (v14500 * v14044)
  t247 = (v14502 + v11629)
  t248 = (v14571 + v14583)
  t249 = (v14575 - v14583)
  t250 = (v14969 * v14967)
  t251 = (v14975 >> 0x20)
  t252 = (v14984 >> 0x3c)
  t253 = (v14977 >> (zext<64>(extract<7:0>(v14986)) & 0x3f))
  t254 = (v14993 ^ v14971)
  t255 = (v15002 * v14967)
  t256 = (v15009 ^ v14963)
  t257 = (v14965 << 0x30)
  t258 = (v15034 * v15013)
  t259 = -(v15036)
  t260 = (v15052 * v15013)
  t261 = (v15058 ^ v14963)
  t262 = (v15060 ^ v15054)
  t263 = (v15074 * v15013)
  t264 = (v15080 - v15076)
  t265 = extract<63:56>(v2048)
  t266 = extract<55:48>(v2048)
  t267 = extract<47:40>(v2048)
  t268 = extract<39:32>(v2048)
  t269 = extract<31:24>(v2048)
  t270 = extract<23:16>(v2048)
  t271 = extract<15:8>(v2048)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2058)
  t287 = extract<55:48>(v2058)
  t288 = extract<47:40>(v2058)
  t289 = extract<39:32>(v2058)
  t290 = extract<31:24>(v2058)
  t291 = extract<23:16>(v2058)
  t292 = extract<15:8>(v2058)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2051)
  t301 = extract<55:48>(v2051)
  t302 = extract<47:40>(v2051)
  t303 = extract<39:32>(v2051)
  t304 = extract<31:24>(v2051)
  t305 = extract<23:16>(v2051)
  t306 = extract<15:8>(v2051)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2057)
  t322 = extract<55:48>(v2057)
  t323 = extract<47:40>(v2057)
  t324 = extract<39:32>(v2057)
  t325 = extract<31:24>(v2057)
  t326 = extract<23:16>(v2057)
  t327 = extract<15:8>(v2057)
  t328 = extract<63:56>(v2403)
  t329 = extract<55:48>(v2403)
  t330 = extract<47:40>(v2403)
  t331 = extract<39:32>(v2403)
  t332 = extract<31:24>(v2403)
  t333 = extract<23:16>(v2403)
  t334 = extract<15:8>(v2403)
  t335 = extract<63:56>(v2059)
  t336 = extract<55:48>(v2059)
  t337 = extract<47:40>(v2059)
  t338 = extract<39:32>(v2059)
  t339 = extract<31:24>(v2059)
  t340 = extract<23:16>(v2059)
  t341 = extract<15:8>(v2059)
  t342 = extract<63:56>(v2049)
  t343 = extract<55:48>(v2049)
  t344 = extract<47:40>(v2049)
  t345 = extract<39:32>(v2049)
  t346 = extract<31:24>(v2049)
  t347 = extract<23:16>(v2049)
  t348 = extract<15:8>(v2049)
  t349 = extract<63:56>(v3775)
  t350 = extract<55:48>(v3775)
  t351 = extract<47:40>(v3775)
  t352 = extract<39:32>(v3775)
  t353 = extract<31:24>(v3775)
  t354 = extract<23:16>(v3775)
  t355 = extract<15:8>(v3775)
  t356 = extract<63:56>(v3788)
  t357 = extract<55:48>(v3788)
  t358 = extract<47:40>(v3788)
  t359 = extract<39:32>(v3788)
  t360 = extract<31:24>(v3788)
  t361 = extract<23:16>(v3788)
  t362 = extract<15:8>(v3788)
  t363 = extract<63:56>(v3801)
  t364 = extract<55:48>(v3801)
  t365 = extract<47:40>(v3801)
  t366 = extract<39:32>(v3801)
  t367 = extract<31:24>(v3801)
  t368 = extract<23:16>(v3801)
  t369 = extract<15:8>(v3801)
  t370 = extract<63:56>(v3814)
  t371 = extract<55:48>(v3814)
  t372 = extract<47:40>(v3814)
  t373 = extract<39:32>(v3814)
  t374 = extract<31:24>(v3814)
  t375 = extract<23:16>(v3814)
  t376 = extract<15:8>(v3814)
  t377 = extract<63:56>(v3840)
  t378 = extract<55:48>(v3840)
  t379 = extract<47:40>(v3840)
  t380 = extract<39:32>(v3840)
  t381 = extract<31:24>(v3840)
  t382 = extract<23:16>(v3840)
  t383 = extract<15:8>(v3840)
  t384 = extract<63:56>(v3853)
  t385 = extract<55:48>(v3853)
  t386 = extract<47:40>(v3853)
  t387 = extract<39:32>(v3853)
  t388 = extract<31:24>(v3853)
  t389 = extract<23:16>(v3853)
  t390 = extract<15:8>(v3853)
  t391 = extract<63:56>(v3866)
  t392 = extract<55:48>(v3866)
  t393 = extract<47:40>(v3866)
  t394 = extract<39:32>(v3866)
  t395 = extract<31:24>(v3866)
  t396 = extract<23:16>(v3866)
  t397 = extract<15:8>(v3866)
  t398 = extract<63:56>(v3879)
  t399 = extract<55:48>(v3879)
  t400 = extract<47:40>(v3879)
  t401 = extract<39:32>(v3879)
  t402 = extract<31:24>(v3879)
  t403 = extract<23:16>(v3879)
  t404 = extract<15:8>(v3879)
  t405 = extract<63:56>(v3892)
  t406 = extract<55:48>(v3892)
  t407 = extract<47:40>(v3892)
  t408 = extract<39:32>(v3892)
  t409 = extract<31:24>(v3892)
  t410 = extract<23:16>(v3892)
  t411 = extract<15:8>(v3892)
  t412 = extract<63:56>(v5196)
  t413 = extract<55:48>(v5196)
  t414 = extract<47:40>(v5196)
  t415 = extract<39:32>(v5196)
  t416 = extract<31:24>(v5196)
  t417 = extract<23:16>(v5196)
  t418 = extract<15:8>(v5196)
  t419 = extract<63:56>(v6212)
  t420 = extract<55:48>(v6212)
  t421 = extract<47:40>(v6212)
  t422 = extract<39:32>(v6212)
  t423 = extract<31:24>(v6212)
  t424 = extract<23:16>(v6212)
  t425 = extract<15:8>(v6212)
  t426 = extract<63:56>(v7770)
  t427 = extract<55:48>(v7770)
  t428 = extract<47:40>(v7770)
  t429 = extract<39:32>(v7770)
  t430 = extract<31:24>(v7770)
  t431 = extract<23:16>(v7770)
  t432 = extract<15:8>(v7770)
  t433 = extract<63:56>(v8153)
  t434 = extract<55:48>(v8153)
  t435 = extract<47:40>(v8153)
  t436 = extract<39:32>(v8153)
  t437 = extract<31:24>(v8153)
  t438 = extract<23:16>(v8153)
  t439 = extract<15:8>(v8153)
  t440 = extract<31:0>(v8174)
  t441 = (v8176 & 0x3fffff)
  t442 = (v8189 & 0x55d2)
  t443 = (v8192 + v8192)
  t444 = (0x55d2 + extract<31:0>(v8174))
  t445 = (v8209 & 0x3fffff)
  t446 = -(v8200)
  t447 = (v8226 + extract<31:0>(v8174))
  t448 = (v8235 + 0x55d2)
  t449 = (v8244 & 0x3fffff)
  t450 = extract<31:0>(v8263)
  t451 = (v8270 & 0x3fffff)
  t452 = (extract<31:0>(v8283) & 0xa1c40)
  t453 = (v8253 - v8218)
  t454 = (v8218 - v8179)
  t455 = ((extract<31:0>(v8263) + 0x50e20) + zext<?>(v8317))
  t456 = (v8323 - v8290)
  t457 = (v8334 - extract<31:0>(v8313))
  t458 = (v8343 & 0x3fffff)
  t459 = (v8323 & 0x3fffff)
  t460 = (extract<31:0>(v8395) & 0x859a4)
  t461 = (v8290 | extract<31:0>(v8313))
  t462 = (extract<31:0>(v8425) & extract<31:0>(v8313))
  t463 = (v8368 - v8376)
  t464 = (extract<31:0>(v8450) | v8427)
  t465 = (v8452 | v8402)
  t466 = (v8376 - v8273)
  t467 = (extract<31:0>(v8386) + zext<?>(v8470))
  t468 = (v8476 - v8460)
  t469 = (v8485 + 0x42cd2)
  t470 = extract<63:56>(v8831)
  t471 = extract<55:48>(v8831)
  t472 = extract<47:40>(v8831)
  t473 = extract<39:32>(v8831)
  t474 = extract<31:24>(v8831)
  t475 = extract<23:16>(v8831)
  t476 = extract<15:8>(v8831)
  t477 = extract<63:56>(v8660)
  t478 = extract<55:48>(v8660)
  t479 = extract<47:40>(v8660)
  t480 = extract<39:32>(v8660)
  t481 = extract<31:24>(v8660)
  t482 = extract<23:16>(v8660)
  t483 = extract<15:8>(v8660)
  t484 = extract<63:56>(v8740)
  t485 = extract<55:48>(v8740)
  t486 = extract<47:40>(v8740)
  t487 = extract<39:32>(v8740)
  t488 = extract<31:24>(v8740)
  t489 = extract<23:16>(v8740)
  t490 = extract<15:8>(v8740)
  t491 = extract<63:56>(v8764)
  t492 = extract<55:48>(v8764)
  t493 = extract<47:40>(v8764)
  t494 = extract<39:32>(v8764)
  t495 = extract<31:24>(v8764)
  t496 = extract<23:16>(v8764)
  t497 = extract<15:8>(v8764)
  t498 = extract<63:56>(v9042)
  t499 = extract<55:48>(v9042)
  t500 = extract<47:40>(v9042)
  t501 = extract<39:32>(v9042)
  t502 = extract<31:24>(v9042)
  t503 = extract<23:16>(v9042)
  t504 = extract<15:8>(v9042)
  t505 = extract<63:56>(v9075)
  t506 = extract<55:48>(v9075)
  t507 = extract<47:40>(v9075)
  t508 = extract<39:32>(v9075)
  t509 = extract<31:24>(v9075)
  t510 = extract<23:16>(v9075)
  t511 = extract<15:8>(v9075)
  t512 = (extract<31:0>(v9147) * 0x7ec08395)
  t513 = extract<63:56>(v9235)
  t514 = extract<55:48>(v9235)
  t515 = extract<47:40>(v9235)
  t516 = extract<39:32>(v9235)
  t517 = extract<31:24>(v9235)
  t518 = extract<23:16>(v9235)
  t519 = extract<15:8>(v9235)
  t520 = extract<63:56>(v9278)
  t521 = extract<55:48>(v9278)
  t522 = extract<47:40>(v9278)
  t523 = extract<39:32>(v9278)
  t524 = extract<31:24>(v9278)
  t525 = extract<23:16>(v9278)
  t526 = extract<15:8>(v9278)
  t527 = extract<63:56>(v9703)
  t528 = extract<55:48>(v9703)
  t529 = extract<47:40>(v9703)
  t530 = extract<39:32>(v9703)
  t531 = extract<31:24>(v9703)
  t532 = extract<23:16>(v9703)
  t533 = extract<15:8>(v9703)
  t534 = extract<63:56>(v9786)
  t535 = extract<55:48>(v9786)
  t536 = extract<47:40>(v9786)
  t537 = extract<39:32>(v9786)
  t538 = extract<31:24>(v9786)
  t539 = extract<23:16>(v9786)
  t540 = extract<15:8>(v9786)
  t541 = extract<63:56>(v10268)
  t542 = extract<55:48>(v10268)
  t543 = extract<47:40>(v10268)
  t544 = extract<39:32>(v10268)
  t545 = extract<31:24>(v10268)
  t546 = extract<23:16>(v10268)
  t547 = extract<15:8>(v10268)
  t548 = extract<63:56>(v10295)
  t549 = extract<55:48>(v10295)
  t550 = extract<47:40>(v10295)
  t551 = extract<39:32>(v10295)
  t552 = extract<31:24>(v10295)
  t553 = extract<23:16>(v10295)
  t554 = extract<15:8>(v10295)
  t555 = extract<63:56>(v11562)
  t556 = extract<55:48>(v11562)
  t557 = extract<47:40>(v11562)
  t558 = extract<39:32>(v11562)
  t559 = extract<31:24>(v11562)
  t560 = extract<23:16>(v11562)
  t561 = extract<15:8>(v11562)
  t562 = extract<63:56>(v11575)
  t563 = extract<55:48>(v11575)
  t564 = extract<47:40>(v11575)
  t565 = extract<39:32>(v11575)
  t566 = extract<31:24>(v11575)
  t567 = extract<23:16>(v11575)
  t568 = extract<15:8>(v11575)
  t569 = extract<63:56>(v11588)
  t570 = extract<55:48>(v11588)
  t571 = extract<47:40>(v11588)
  t572 = extract<39:32>(v11588)
  t573 = extract<31:24>(v11588)
  t574 = extract<23:16>(v11588)
  t575 = extract<15:8>(v11588)
  t576 = extract<63:56>(v11603)
  t577 = extract<55:48>(v11603)
  t578 = extract<47:40>(v11603)
  t579 = extract<39:32>(v11603)
  t580 = extract<31:24>(v11603)
  t581 = extract<23:16>(v11603)
  t582 = extract<15:8>(v11603)
  t583 = extract<63:56>(v11616)
  t584 = extract<55:48>(v11616)
  t585 = extract<47:40>(v11616)
  t586 = extract<39:32>(v11616)
  t587 = extract<31:24>(v11616)
  t588 = extract<23:16>(v11616)
  t589 = extract<15:8>(v11616)
  t590 = extract<63:56>(v11629)
  t591 = extract<55:48>(v11629)
  t592 = extract<47:40>(v11629)
  t593 = extract<39:32>(v11629)
  t594 = extract<31:24>(v11629)
  t595 = extract<23:16>(v11629)
  t596 = extract<15:8>(v11629)
  t597 = extract<63:56>(v11642)
  t598 = extract<55:48>(v11642)
  t599 = extract<47:40>(v11642)
  t600 = extract<39:32>(v11642)
  t601 = extract<31:24>(v11642)
  t602 = extract<23:16>(v11642)
  t603 = extract<15:8>(v11642)
  t604 = extract<63:56>(v11601)
  t605 = extract<55:48>(v11601)
  t606 = extract<47:40>(v11601)
  t607 = extract<39:32>(v11601)
  t608 = extract<31:24>(v11601)
  t609 = extract<23:16>(v11601)
  t610 = extract<15:8>(v11601)
  t611 = (extract<31:0>(v13423) & 0x5ce5012)
  t612 = (v13438 - v13403)
  t613 = (extract<31:0>(v13460) | v13430)
  t614 = (v13403 - v13368)
  t615 = (extract<31:0>(v13412) + zext<?>(v13489))
  t616 = extract<63:56>(v13360)
  t617 = extract<55:48>(v13360)
  t618 = extract<47:40>(v13360)
  t619 = extract<39:32>(v13360)
  t620 = extract<31:24>(v13360)
  t621 = extract<23:16>(v13360)
  t622 = extract<15:8>(v13360)
  t623 = (v13523 - v13479)
  t624 = (v13545 + 0x6e72809)
  t625 = extract<63:56>(v13643)
  t626 = extract<55:48>(v13643)
  t627 = extract<47:40>(v13643)
  t628 = extract<39:32>(v13643)
  t629 = extract<31:24>(v13643)
  t630 = extract<23:16>(v13643)
  t631 = extract<15:8>(v13643)
  t632 = extract<63:56>(v13687)
  t633 = extract<55:48>(v13687)
  t634 = extract<47:40>(v13687)
  t635 = extract<39:32>(v13687)
  t636 = extract<31:24>(v13687)
  t637 = extract<23:16>(v13687)
  t638 = extract<15:8>(v13687)
  t639 = extract<63:56>(v14044)
  t640 = extract<55:48>(v14044)
  t641 = extract<47:40>(v14044)
  t642 = extract<39:32>(v14044)
  t643 = extract<31:24>(v14044)
  t644 = extract<23:16>(v14044)
  t645 = extract<15:8>(v14044)
  t646 = extract<63:56>(v14178)
  t647 = extract<55:48>(v14178)
  t648 = extract<47:40>(v14178)
  t649 = extract<39:32>(v14178)
  t650 = extract<31:24>(v14178)
  t651 = extract<23:16>(v14178)
  t652 = extract<15:8>(v14178)
  t653 = extract<63:56>(v14232)
  t654 = extract<55:48>(v14232)
  t655 = extract<47:40>(v14232)
  t656 = extract<39:32>(v14232)
  t657 = extract<31:24>(v14232)
  t658 = extract<23:16>(v14232)
  t659 = extract<15:8>(v14232)
  t660 = extract<63:56>(v14550)
  t661 = extract<55:48>(v14550)
  t662 = extract<47:40>(v14550)
  t663 = extract<39:32>(v14550)
  t664 = extract<31:24>(v14550)
  t665 = extract<23:16>(v14550)
  t666 = extract<15:8>(v14550)
  t667 = extract<63:56>(v14605)
  t668 = extract<55:48>(v14605)
  t669 = extract<47:40>(v14605)
  t670 = extract<39:32>(v14605)
  t671 = extract<31:24>(v14605)
  t672 = extract<23:16>(v14605)
  t673 = extract<15:8>(v14605)
  t674 = extract<63:56>(v14841)
  t675 = extract<55:48>(v14841)
  t676 = extract<47:40>(v14841)
  t677 = extract<39:32>(v14841)
  t678 = extract<31:24>(v14841)
  t679 = extract<23:16>(v14841)
  t680 = extract<15:8>(v14841)
  t681 = extract<63:56>(v14849)
  t682 = extract<55:48>(v14849)
  t683 = extract<47:40>(v14849)
  t684 = extract<39:32>(v14849)
  t685 = extract<31:24>(v14849)
  t686 = extract<23:16>(v14849)
  t687 = extract<15:8>(v14849)
  t688 = extract<63:56>(v14881)
  t689 = extract<55:48>(v14881)
  t690 = extract<47:40>(v14881)
  t691 = extract<39:32>(v14881)
  t692 = extract<31:24>(v14881)
  t693 = extract<23:16>(v14881)
  t694 = extract<15:8>(v14881)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421c0b69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14238142a: mov rbp, rsp
    rbp = v2770;

    // 0x142381434: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142381452: mov rcx, rax
    rcx = v2807;

    // 0x142381455: mov r9, rax
    r9 = v2807;

    // 0x14238145a: mov rdi, rax
    rdi = v2807;

    // 0x142381473: mov rdx, rcx
    rdx = v2846;

    // 0x14238148e: mov r15, rdx
    r15 = v2855;

    // 0x142381495: mov rdx, rcx
    rdx = v2892;

    // 0x1423814d7: mov r8, rdi
    r8 = v2819;

    // 0x1423814fb: btr r10, 0x3f
    r10 = v3019;

    // 0x142381500: or r10, rax
    r10 = v3090;

    // 0x142381503: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14238151d: mov rdx, rcx
    rdx = v3118;

    // 0x14238157a: mov r13, r12
    r13 = v2673;

    // 0x142381584: mov rdx, rcx
    rdx = v3229;

    // 0x142381587: mov r12, rcx
    r12 = v3229;

    // 0x142381590: imul rdx, rax
    rdx = v3248;

    // 0x1423815ed: btr rsi, 0x3f
    rsi = v3363;

    // 0x1423815f2: or rsi, rcx
    rsi = v3404;

    // 0x1423815f5: mov r8, r12
    r8 = v3246;

    // 0x1423815fb: mov rcx, qword ptr [r13 + 0xf0]
    rcx = v2406;

    // 0x142381616: mov rdi, rcx
    rdi = v3436;

    // 0x142381619: mov r9, rcx
    r9 = v3436;

    // 0x14238161c: xor rdi, rdx
    rdi = v3438;

    // 0x142381623: mov rcx, rdi
    rcx = v3451;

    // 0x14238162a: mov r11, rdi
    r11 = v3451;

    // 0x142381634: imul r8, rax
    r8 = v3415;

    // 0x142381649: mov rdx, r9
    rdx = v3442;

    // 0x14238164c: xor rdx, rax
    rdx = v3495;

    // 0x142381653: mov rcx, rdx
    rcx = v3506;

    // 0x14238165a: mov rbx, rdx
    rbx = v3506;

    // 0x142381685: mov rdx, r9
    rdx = v3442;

    // 0x14238168f: xor rdx, rax
    rdx = v3562;

    // 0x142381696: mov rcx, rdx
    rcx = v3584;

    // 0x14238169d: mov rbx, rdx
    rbx = v3584;

    // 0x1423816cf: mov r13, qword ptr [rbp - 0x58]
    r13 = v3099;

    // 0x1423816f7: or rax, rdi
    rax = v3555;

    // 0x14238170e: mov rax, r9
    rax = v3442;

    // 0x142381711: xor rax, rdi
    rax = v3720;

    // 0x142381718: mov rcx, rax
    rcx = v3731;

    // 0x14238171f: mov r14, rax
    r14 = v3731;

    // 0x142381729: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2673;

    // 0x142381730: mov r9, qword ptr [rcx]
    r9 = v2710;

    // 0x14238173a: mov r9, qword ptr [rcx + 8]
    r9 = v2048;

    // 0x142381745: mov r9, qword ptr [rcx + 0x30]
    r9 = v2050;

    // 0x142381750: mov r9, qword ptr [rcx + 0x50]
    r9 = v2054;

    // 0x14238175b: mov r9, qword ptr [rcx + 0x88]
    r9 = v2058;

    // 0x142381769: mov r9, qword ptr [rcx + 0xc0]
    r9 = v2390;

    // 0x142381777: mov r9, qword ptr [rcx + 0xe8]
    r9 = v2051;

    // 0x142381785: mov r9, qword ptr [rcx + 0x100]
    r9 = v2055;

    // 0x142381793: mov r9, qword ptr [rcx + 0x150]
    r9 = v2403;

    // 0x1423817a1: mov r9, qword ptr [rcx + 0x158]
    r9 = v2059;

    // 0x1423817af: mov r9, qword ptr [rcx + 0x170]
    r9 = v2049;

    // 0x1423817bd: mov rcx, qword ptr [rbp - 8]
    rcx = v3201;

    // 0x1423817c1: mov r9, qword ptr [rbp - 0x18]
    r9 = v3258;

    // 0x1423817c9: mov rcx, qword ptr [r8 + rsi]
    rcx = v3905;

    // 0x142381800: imul rcx, rax
    rcx = v3982;

    // 0x142381804: mov rsi, rax
    rsi = v3975;

    // 0x14238182b: mov r8, rdi
    r8 = v4021;

    // 0x142381836: mov r12, qword ptr [rbp - 0x50]
    r12 = v2792;

    // 0x142381854: mov r10, rdi
    r10 = v4077;

    // 0x142381857: imul r10, r8
    r10 = v4085;

    // 0x14238185b: mov r14, qword ptr [rbp - 0x28]
    r14 = v2819;

    // 0x142381873: mov rax, qword ptr [rbp - 0x40]
    rax = v2855;

    // 0x142381889: mov rax, qword ptr [rbp - 0x68]
    rax = v2929;

    // 0x1423818b3: btr r8, 0x3f
    r8 = v4183;

    // 0x1423818b8: mov r9, r12
    r9 = v4038;

    // 0x1423818c1: mov r12, qword ptr [rbp - 0x60]
    r12 = v3039;

    // 0x1423818cf: add r15, rax
    r15 = v4222;

    // 0x1423818e4: mov r10, qword ptr [rbp - 0x20]
    r10 = v3150;

    // 0x1423818ec: sub rdi, r15
    rdi = v4288;

    // 0x1423818ef: add rdx, r15
    rdx = v4296;

    // 0x1423818f2: mov r9, qword ptr [rbp - 0x70]
    r9 = v3118;

    // 0x1423818fa: add rdx, rdi
    rdx = v4318;

    // 0x142381907: mov rcx, qword ptr [rax + rdx]
    rcx = v3905;

    // 0x142381920: imul rax, rsi
    rax = v4357;

    // 0x14238192e: mov rdx, rcx
    rdx = v4390;

    // 0x142381931: imul rdx, qword ptr [rbp - 0x18]
    rdx = v4398;

    // 0x142381946: mov r14, qword ptr [rbp - 0x40]
    r14 = v2855;

    // 0x142381961: mov r15, qword ptr [rbp - 0x68]
    r15 = v2929;

    // 0x14238199d: btr rdi, 0x3f
    rdi = v4496;

    // 0x1423819a5: add rdi, r8
    rdi = v4541;

    // 0x1423819b5: sub rcx, rdi
    rcx = v4565;

    // 0x1423819b8: add rdx, rdi
    rdx = v4573;

    // 0x1423819d3: mov rdi, r8
    rdi = v4610;

    // 0x1423819d9: mov r10, qword ptr [rbp - 0x88]
    r10 = v3664;

    // 0x1423819e4: imul r12, rsi
    r12 = v4624;

    // 0x1423819e8: mov r10, qword ptr [rbp - 0x38]
    r10 = v4040;

    // 0x1423819f9: mov rbx, r10
    rbx = v4648;

    // 0x1423819fc: imul rbx, qword ptr [rbp - 0x18]
    rbx = v4660;

    // 0x142381a01: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2819;

    // 0x142381a58: mov rcx, qword ptr [rcx + rdx]
    rcx = v3905;

    // 0x142381a66: btr r8, 0x3f
    r8 = v4758;

    // 0x142381a6b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2792;

    // 0x142381a7f: add rdi, rcx
    rdi = v4808;

    // 0x142381a94: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3150;

    // 0x142381a9c: sub r10, rdi
    r10 = v4872;

    // 0x142381a9f: add rax, rdi
    rax = v4880;

    // 0x142381aa6: add rax, r10
    rax = v4902;

    // 0x142381ab3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3423;

    // 0x142381aba: mov r8, rsi
    r8 = v4924;

    // 0x142381abd: xor r8, rdi
    r8 = v4922;

    // 0x142381ac4: mov rcx, r8
    rcx = v4935;

    // 0x142381acb: mov rdx, r8
    rdx = v4935;

    // 0x142381adf: mov r12, qword ptr [rcx + rax]
    r12 = v3905;

    // 0x142381af4: mov r8, rsi
    r8 = v4924;

    // 0x142381af7: xor r8, rdi
    r8 = v4979;

    // 0x142381afe: mov rcx, r8
    rcx = v4990;

    // 0x142381b05: mov rax, r8
    rax = v4990;

    // 0x142381b23: mov r8, rsi
    r8 = v4924;

    // 0x142381b26: mov r14, rsi
    r14 = v4924;

    // 0x142381b29: xor r8, rdi
    r8 = v5037;

    // 0x142381b30: mov rcx, r8
    rcx = v5050;

    // 0x142381b37: mov r10, r8
    r10 = v5050;

    // 0x142381b58: mov r9, rdx
    r9 = v4975;

    // 0x142381b73: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3879;

    // 0x142381b7a: sub r8, rsi
    r8 = t1;

    // 0x142381b94: mov r10, rdx
    r10 = v5166;

    // 0x142381b9a: imul r10, qword ptr [rbp - 8]
    r10 = v5170;

    // 0x142381b9f: mov rax, rdx
    rax = v5166;

    // 0x142381ba2: mov r13, rdx
    r13 = v5166;

    // 0x142381ba5: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3853;

    // 0x142381bac: sub rax, rdi
    rax = t2;

    // 0x142381baf: sub rdi, r12
    rdi = t3;

    // 0x142381bbb: or r11, rcx
    r11 = v5081;

    // 0x142381bcb: mov rdx, r14
    rdx = v5041;

    // 0x142381bce: xor r14, r11
    r14 = v5231;

    // 0x142381bd5: mov rcx, r14
    rcx = v5242;

    // 0x142381bdc: mov r15, r14
    r15 = v5242;

    // 0x142381c0b: imul rax, rcx
    rax = v5188;

    // 0x142381c0f: mov r9, rcx
    r9 = v5314;

    // 0x142381c12: add rax, rdi
    rax = t4;

    // 0x142381c15: sub rax, r10
    rax = t5;

    // 0x142381c1c: mov rcx, rdx
    rcx = v5343;

    // 0x142381c2d: mov r12, qword ptr [rbp - 0x18]
    r12 = v4021;

    // 0x142381c31: imul rax, r12
    rax = v5335;

    // 0x142381c35: add r8, rax
    r8 = t6;

    // 0x142381c38: sub rcx, rax
    rcx = t7;

    // 0x142381c3b: mov r14, qword ptr [rbp - 0x20]
    r14 = v3150;

    // 0x142381c4b: mov rax, r13
    rax = v5184;

    // 0x142381c4e: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3866;

    // 0x142381c55: sub rax, rcx
    rax = t8;

    // 0x142381c58: imul rax, r9
    rax = v5421;

    // 0x142381c5c: mov r8, rdx
    r8 = v5343;

    // 0x142381c5f: mov r15, rdx
    r15 = v5343;

    // 0x142381c62: sub r15, rcx
    r15 = t9;

    // 0x142381c65: mov rdx, rcx
    rdx = v5419;

    // 0x142381c68: sub r15, rax
    r15 = t10;

    // 0x142381c70: mov rcx, rsi
    rcx = v5130;

    // 0x142381c73: sub rcx, r8
    rcx = t11;

    // 0x142381c76: sub r13, rsi
    r13 = t12;

    // 0x142381c79: mov rdi, r13
    rdi = v5469;

    // 0x142381c7c: imul rdi, r9
    rdi = v5477;

    // 0x142381c80: mov rsi, r9
    rsi = v5325;

    // 0x142381c87: add rdi, rcx
    rdi = t13;

    // 0x142381c8a: mov r9, rdi
    r9 = v5496;

    // 0x142381c92: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2819;

    // 0x142381ca0: add rax, rdx
    rax = t14;

    // 0x142381ca3: imul r9, r12
    r9 = v5504;

    // 0x142381cae: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2855;

    // 0x142381cb4: mov rdi, rdx
    rdi = v5552;

    // 0x142381cf5: btr rbx, 0x3f
    rbx = v5630;

    // 0x142381d04: add rbx, rcx
    rbx = v5663;

    // 0x142381d07: sub rbx, r9
    rbx = t15;

    // 0x142381d0a: mov rdx, r14
    rdx = v5398;

    // 0x142381d11: add rbx, r9
    rbx = v5529;

    // 0x142381d1e: mov r14, qword ptr [rbp - 0x58]
    r14 = v3099;

    // 0x142381d3f: mov r9, qword ptr [rbp - 0x88]
    r9 = v3664;

    // 0x142381d4d: mov r10, r9
    r10 = v5744;

    // 0x142381d5d: imul r9, rsi
    r9 = v5756;

    // 0x142381d6e: imul r8, qword ptr [rbp - 8]
    r8 = v5742;

    // 0x142381d83: mov r13, r12
    r13 = v5376;

    // 0x142381d8a: sub rcx, r10
    rcx = v5814;

    // 0x142381d91: add r11, r10
    r11 = v5836;

    // 0x142381d98: add r11, rcx
    r11 = v5844;

    // 0x142381ddd: mov r10, rdx
    r10 = v5921;

    // 0x142381de0: imul r8, r12
    r8 = v5903;

    // 0x142381dee: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3442;

    // 0x142381df5: xor r9, rdi
    r9 = v5935;

    // 0x142381dfc: mov rcx, r9
    rcx = v5946;

    // 0x142381e03: mov rdx, r9
    rdx = v5946;

    // 0x142381e33: mov r14, qword ptr [rbp - 0x90]
    r14 = v3423;

    // 0x142381e3a: mov r9, r14
    r9 = v6025;

    // 0x142381e3d: xor r9, r8
    r9 = v6023;

    // 0x142381e44: mov rcx, r9
    rcx = v6036;

    // 0x142381e4b: mov rdi, r9
    rdi = v6036;

    // 0x142381e5f: mov r11, r14
    r11 = v6025;

    // 0x142381e62: xor r11, r10
    r11 = v6065;

    // 0x142381e69: mov rcx, r11
    rcx = v6076;

    // 0x142381e70: mov r12, r11
    r12 = v6076;

    // 0x142381ea2: mov r10, r14
    r10 = v6025;

    // 0x142381ea5: xor r10, r8
    r10 = v6143;

    // 0x142381eac: mov rcx, r10
    rcx = v6154;

    // 0x142381eb3: mov r11, r10
    r11 = v6154;

    // 0x142381ed4: lea rsi, [rbx + rbp]
    rsi = t16;

    // 0x142381ed8: add rsi, -0x80
    rsi = t17;

    // 0x142381ee3: neg rbx
    rbx = t18;

    // 0x142381f13: mov r10, r14
    r10 = v6025;

    // 0x142381f16: xor r10, r9
    r10 = v6280;

    // 0x142381f1d: mov rcx, r10
    rcx = v6291;

    // 0x142381f24: mov r11, r10
    r11 = v6291;

    // 0x142381f2e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5404;

    // 0x142381f63: mov r10, rcx
    r10 = v6320;

    // 0x142381f66: mov r9, rcx
    r9 = v6320;

    // 0x142381f69: xor r9, rax
    r9 = v6376;

    // 0x142381f70: mov rcx, r9
    rcx = v6389;

    // 0x142381f77: mov rdi, r9
    rdi = v6389;

    // 0x142381f9c: mov r8, r10
    r8 = v6378;

    // 0x142381f9f: xor r8, rsi
    r8 = v6454;

    // 0x142381fa6: mov rcx, r8
    rcx = v6465;

    // 0x142381fad: mov rax, r8
    rax = v6465;

    // 0x142381fcb: mov r8, r10
    r8 = v6378;

    // 0x142381fce: xor r8, rsi
    r8 = v6512;

    // 0x142381fd5: mov rcx, r8
    rcx = v6523;

    // 0x142381fdc: mov r9, r8
    r9 = v6523;

    // 0x142382017: mov r8, r10
    r8 = v6378;

    // 0x14238201a: xor r8, rdi
    r8 = v6595;

    // 0x142382021: mov rcx, r8
    rcx = v6606;

    // 0x142382028: mov r9, r8
    r9 = v6606;

    // 0x142382049: imul r12, rdx
    r12 = v6245;

    // 0x14238205f: mov rsi, r14
    rsi = v6025;

    // 0x142382062: xor rsi, rax
    rsi = v6682;

    // 0x142382069: mov rcx, rsi
    rcx = v6693;

    // 0x142382070: mov rdi, rsi
    rdi = v6693;

    // 0x142382081: mov r9, qword ptr [rbp - 0x10]
    r9 = v5325;

    // 0x1423820b2: imul rax, rdx
    rax = v6802;

    // 0x1423820c1: mov rdx, rdi
    rdx = v6771;

    // 0x1423820d1: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3920;

    // 0x1423820d8: mov rdi, r8
    rdi = v6839;

    // 0x1423820e2: mov rcx, rdi
    rcx = v6850;

    // 0x1423820e9: mov rax, rdi
    rax = v6850;

    // 0x142382111: mov rsi, r8
    rsi = v6839;

    // 0x142382114: mov r10, r8
    r10 = v6839;

    // 0x14238211e: mov rcx, rsi
    rcx = v6913;

    // 0x142382125: mov rdi, rsi
    rdi = v6913;

    // 0x142382150: mov rdi, r8
    rdi = v6839;

    // 0x14238215a: mov rcx, rdi
    rcx = v6980;

    // 0x142382161: mov r8, rdi
    r8 = v6980;

    // 0x142382182: imul r14, r9
    r14 = v6881;

    // 0x14238218d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3150;

    // 0x1423821c7: mov rdi, r10
    rdi = v6904;

    // 0x1423821d1: mov rcx, rdi
    rcx = v7133;

    // 0x1423821d8: mov r12, rdi
    r12 = v7133;

    // 0x14238220e: mov rdi, rsi
    rdi = v7206;

    // 0x14238221f: mov rsi, r10
    rsi = v6904;

    // 0x142382229: mov rcx, rsi
    rcx = v7237;

    // 0x142382230: mov r8, rsi
    r8 = v7237;

    // 0x14238224b: mov rax, r8
    rax = v7277;

    // 0x14238224e: mov rdx, r11
    rdx = v7073;

    // 0x14238225b: sub rax, r14
    rax = v7310;

    // 0x142382275: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3775;

    // 0x14238227c: mov rsi, r11
    rsi = v7338;

    // 0x14238227f: xor rsi, rax
    rsi = t19;

    // 0x142382282: imul rsi, rax
    rsi = t20;

    // 0x142382286: mov rcx, rsi
    rcx = v7349;

    // 0x142382289: shr rcx, 0x3c
    rcx = t21;

    // 0x14238228d: mov r8, rsi
    r8 = v7349;

    // 0x142382290: shr r8, 0x20
    r8 = t22;

    // 0x142382294: shr r8, cl
    r8 = t23;

    // 0x1423822a6: add rcx, rdx
    rcx = v7297;

    // 0x1423822b6: xor r8, rsi
    r8 = t24;

    // 0x1423822b9: imul r8, rax
    r8 = t25;

    // 0x1423822c7: mov rdi, r11
    rdi = v7338;

    // 0x1423822ca: xor rdi, rax
    rdi = t26;

    // 0x1423822cd: imul rdi, rax
    rdi = t27;

    // 0x1423822d1: mov rcx, rdi
    rcx = v7435;

    // 0x1423822d4: shr rcx, 0x3c
    rcx = t28;

    // 0x1423822d8: mov rsi, rdi
    rsi = v7435;

    // 0x1423822db: shr rsi, 0x20
    rsi = t29;

    // 0x1423822df: shr rsi, cl
    rsi = t30;

    // 0x1423822e2: xor rsi, rdi
    rsi = t31;

    // 0x1423822e5: imul rsi, rax
    rsi = t32;

    // 0x1423822e9: xor rsi, r8
    rsi = t33;

    // 0x1423822f6: xor rdi, rsi
    rdi = t34;

    // 0x142382303: mov rdx, r11
    rdx = v7338;

    // 0x142382306: xor rdx, rsi
    rdx = t35;

    // 0x142382309: imul rdx, rsi
    rdx = t36;

    // 0x14238230d: mov rcx, rdx
    rcx = v7502;

    // 0x142382310: shr rcx, 0x3c
    rcx = t37;

    // 0x142382314: mov rax, rdx
    rax = v7502;

    // 0x142382317: shr rax, 0x20
    rax = t38;

    // 0x14238231b: shr rax, cl
    rax = t39;

    // 0x14238231e: xor rax, rdx
    rax = t40;

    // 0x142382321: imul rax, rsi
    rax = t41;

    // 0x142382325: xor rax, r8
    rax = t42;

    // 0x142382332: mov rdx, r11
    rdx = v7338;

    // 0x142382335: xor rdx, r9
    rdx = t43;

    // 0x142382338: imul rdx, r9
    rdx = t44;

    // 0x14238233c: mov rcx, rdx
    rcx = v7560;

    // 0x14238233f: shr rcx, 0x3c
    rcx = t45;

    // 0x142382343: mov rsi, rdx
    rsi = v7560;

    // 0x142382346: shr rsi, 0x20
    rsi = t46;

    // 0x14238234a: shr rsi, cl
    rsi = t47;

    // 0x142382357: xor rcx, rax
    rcx = t48;

    // 0x14238235a: or rcx, rdi
    rcx = t49;

    // 0x14238235d: xor rsi, rdx
    rsi = t50;

    // 0x142382360: imul rsi, r9
    rsi = t51;

    // 0x142382364: xor rsi, r8
    rsi = t52;

    // 0x142382371: xor rax, rsi
    rax = t53;

    // 0x142382374: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3118;

    // 0x14238237a: mov r9, qword ptr [rbp - 0x58]
    r9 = v3099;

    // 0x14238238e: or rax, rcx
    rax = t54;

    // 0x142382391: mov rax, qword ptr [rbp - 0x98]
    rax = v6212;

    // 0x1423823a0: sete dl
    rdx = t55;

    // 0x1423823a3: mov rdi, rdx
    rdi = v7691;

    // 0x1423823b0: mov rdx, r11
    rdx = v7338;

    // 0x1423823b3: xor rdx, rax
    rdx = t56;

    // 0x1423823b6: imul rdx, rax
    rdx = t57;

    // 0x1423823ba: mov rcx, rdx
    rcx = v7706;

    // 0x1423823bd: shr rcx, 0x3c
    rcx = t58;

    // 0x1423823c1: mov rbx, rdx
    rbx = v7706;

    // 0x1423823c4: shr rbx, 0x20
    rbx = t59;

    // 0x1423823c8: shr rbx, cl
    rbx = t60;

    // 0x1423823d5: mov r12, qword ptr [rbp - 0x38]
    r12 = v5856;

    // 0x1423823d9: mov r15, qword ptr [rbp - 0x30]
    r15 = v5975;

    // 0x1423823e3: xor rbx, rdx
    rbx = t61;

    // 0x1423823e6: imul rbx, rax
    rbx = t62;

    // 0x1423823ea: xor rbx, r8
    rbx = t63;

    // 0x1423823f1: mov rax, rbx
    rax = v7770;

    // 0x1423823f4: sub rax, qword ptr [rbp - 0x120]
    rax = t64;

    // 0x1423823fb: sub rax, r14
    rax = v7790;

    // 0x1423823fe: sub rax, r13
    rax = v7798;

    // 0x142382401: sub rax, r10
    rax = v7806;

    // 0x14238240e: add rcx, rax
    rcx = t65;

    // 0x142382411: mov rax, qword ptr [rbp - 8]
    rax = v6662;

    // 0x14238242a: add rax, qword ptr [rbp - 0x128]
    rax = v7850;

    // 0x142382431: add rax, r10
    rax = v7858;

    // 0x142382438: mov r14, rdi
    r14 = v7752;

    // 0x14238244c: add rax, rcx
    rax = v7893;

    // 0x14238245d: imul rsi, r11
    rsi = t66;

    // 0x14238246b: imul rdx, r11
    rdx = t67;

    // 0x142382486: mov r9, r8
    r9 = v7941;

    // 0x14238248c: add rsi, r9
    rsi = t68;

    // 0x14238248f: imul rsi, qword ptr [rbp - 0x40]
    rsi = v7953;

    // 0x142382494: mov rax, qword ptr [rbp - 0x18]
    rax = v7678;

    // 0x142382498: lea r10, [r9 + rax]
    r10 = v7945;

    // 0x14238249c: sub r10, rsi
    r10 = t69;

    // 0x14238249f: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6722;

    // 0x1423824a3: imul r10, rbx
    r10 = v7969;

    // 0x1423824a7: add rdi, rsi
    rdi = t70;

    // 0x1423824aa: sub r11, rdi
    r11 = t71;

    // 0x1423824ad: sub r11, r10
    r11 = t72;

    // 0x1423824b0: add r11, r8
    r11 = t73;

    // 0x1423824b3: add rdx, r9
    rdx = t74;

    // 0x1423824b6: sub rdx, rsi
    rdx = t75;

    // 0x1423824b9: sub rdx, r10
    rdx = t76;

    // 0x1423824bc: add rdi, r10
    rdi = t77;

    // 0x1423824bf: mov rsi, r11
    rsi = v8007;

    // 0x1423824c2: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8047;

    // 0x1423824c7: sub rdx, rsi
    rdx = t78;

    // 0x1423824ca: sub r11, rsi
    r11 = t79;

    // 0x1423824cd: add rdi, rsi
    rdi = t80;

    // 0x1423824d0: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7206;

    // 0x1423824d4: mov rax, rsi
    rax = v8077;

    // 0x1423824d7: or rax, qword ptr [rbp - 0x28]
    rax = v7055;

    // 0x1423824e6: sub r11, rdx
    r11 = v8061;

    // 0x1423824e9: add rdi, rdx
    rdi = v8069;

    // 0x1423824f6: add r8, rdi
    r8 = t81;

    // 0x1423824f9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7645;

    // 0x1423824fd: or r14, rdx
    r14 = v8129;

    // 0x142382508: add r8, r11
    r8 = v8121;

    // 0x142382518: mov r12, qword ptr [rbp - 0x168]
    r12 = v3814;

    // 0x14238251f: mov r8d, r12d
    r8 = t82;

    // 0x142382522: and r8d, r10d
    r8 = t83;

    // 0x14238252b: mov ecx, r12d
    rcx = t84;

    // 0x14238252e: and ecx, r15d
    rcx = t85;

    // 0x142382531: add ecx, ecx
    rcx = t86;

    // 0x142382533: add r15d, r12d
    r15 = t87;

    // 0x142382536: and r15d, r10d
    r15 = t88;

    // 0x142382539: neg ecx
    rcx = t89;

    // 0x14238253b: add ecx, r12d
    rcx = t90;

    // 0x14238253e: add ecx, 0x55d2
    rcx = t91;

    // 0x142382544: and ecx, r10d
    rcx = t92;

    // 0x142382547: mov rdi, r12
    rdi = v8174;

    // 0x14238254a: shr rdi, 0x16
    rdi = t93;

    // 0x14238254e: mov r9d, edi
    r9 = t94;

    // 0x142382551: and r9d, r10d
    r9 = t95;

    // 0x142382554: mov r14, r12
    r14 = v8174;

    // 0x142382557: shr r14, 0x15
    r14 = t96;

    // 0x14238255b: and r14d, 0xa1c40
    r14 = t97;

    // 0x142382568: seta r13b
    r13 = t98;

    // 0x14238256f: adc edi, 0x50e20
    rdi = t99;

    // 0x142382575: mov r8d, edi
    r8 = t99;

    // 0x142382578: sub r8d, r14d
    r8 = t100;

    // 0x14238257b: sub r8d, r13d
    r8 = t101;

    // 0x14238257e: mov r15d, r8d
    r15 = t101;

    // 0x142382581: shl r8, 0x16
    r8 = t102;

    // 0x142382585: or rcx, r8
    rcx = t103;

    // 0x142382588: and r15d, r10d
    r15 = t104;

    // 0x14238258b: and edi, r10d
    rdi = t105;

    // 0x14238258e: mov r10, r12
    r10 = v8174;

    // 0x142382591: shr r10, 0x2c
    r10 = t106;

    // 0x142382595: mov r8, r12
    r8 = v8174;

    // 0x142382598: shr r8, 0x2b
    r8 = t107;

    // 0x14238259c: and r8d, 0x859a4
    r8 = t108;

    // 0x1423825a6: or r14d, r13d
    r14 = t109;

    // 0x1423825a9: sete r11b
    r11 = t110;

    // 0x1423825ad: and r11d, r13d
    r11 = t111;

    // 0x1423825b6: seta r14b
    r14 = t112;

    // 0x1423825ba: or r14d, r11d
    r14 = t113;

    // 0x1423825bd: or r14d, r8d
    r14 = t114;

    // 0x1423825c3: adc r10d, 0
    r10 = t115;

    // 0x1423825c7: sub r10d, r14d
    r10 = t116;

    // 0x1423825d4: and rdi, rcx
    rdi = t117;

    // 0x1423825d7: add r10d, 0x42cd2
    r10 = t118;

    // 0x1423825de: shl r10, 0x2c
    r10 = t119;

    // 0x1423825e2: or rdi, r10
    rdi = t120;

    // 0x1423825e5: mov rax, qword ptr [rbp - 0xb8]
    rax = v3788;

    // 0x1423825ec: sub rax, rdi
    rax = t121;

    // 0x1423825ef: mov r8, rax
    r8 = v8528;

    // 0x1423825f2: mov r11, rax
    r11 = v8528;

    // 0x1423825f5: imul r8, qword ptr [rbp - 0x40]
    r8 = v8536;

    // 0x1423825fa: mov r9, qword ptr [rbp - 0x48]
    r9 = v5404;

    // 0x1423825fe: sub r9, rdi
    r9 = t122;

    // 0x142382601: lea rcx, [r8 + rdi]
    rcx = t123;

    // 0x142382605: sub r9, r8
    r9 = t124;

    // 0x142382608: sub r11, r8
    r11 = t125;

    // 0x14238260b: imul r9, rbx
    r9 = v8556;

    // 0x14238260f: add rcx, r9
    rcx = t126;

    // 0x142382612: sub r11, r9
    r11 = t127;

    // 0x142382615: mov rax, qword ptr [rbp - 0x28]
    rax = v7055;

    // 0x142382619: or rax, rdx
    rax = v8129;

    // 0x14238261c: or rax, qword ptr [rbp - 0x70]
    rax = v7752;

    // 0x142382620: mov r13, qword ptr [rbp - 0x10]
    r13 = v6742;

    // 0x142382624: or rax, r13
    rax = v8608;

    // 0x14238262b: mov rdx, rax
    rdx = v8610;

    // 0x14238262e: or rdx, rsi
    rdx = v8628;

    // 0x142382638: imul r11, rdx
    r11 = v8584;

    // 0x14238263c: add r11, rcx
    r11 = t128;

    // 0x14238263f: mov rdx, r11
    rdx = v8652;

    // 0x142382642: mov rax, qword ptr [rbp - 0x58]
    rax = v3099;

    // 0x14238264a: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3801;

    // 0x142382651: mov rax, qword ptr [rbp - 0x78]
    rax = v4966;

    // 0x142382655: sub rdi, rax
    rdi = t129;

    // 0x142382662: mov r8, qword ptr [rbp - 0x140]
    r8 = v7182;

    // 0x14238267e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8131;

    // 0x142382682: or r8, rcx
    r8 = v8714;

    // 0x14238268c: imul rdi, r8
    rdi = v8672;

    // 0x142382690: add rdi, rax
    rdi = t130;

    // 0x142382693: mov rsi, r12
    rsi = v8174;

    // 0x142382696: mov rax, qword ptr [rbp - 0x160]
    rax = v4780;

    // 0x14238269d: sub rsi, rax
    rsi = t131;

    // 0x1423826a0: imul rsi, r8
    rsi = v8752;

    // 0x1423826a4: add rsi, rax
    rsi = t132;

    // 0x1423826b5: mov r11, qword ptr [rbp - 0x50]
    r11 = v2792;

    // 0x1423826c0: mov r14, qword ptr [rbp - 0x150]
    r14 = v6356;

    // 0x1423826d5: mov r14, qword ptr [rbp - 0x178]
    r14 = v3953;

    // 0x1423826dc: or r14, qword ptr [rbp - 0x180]
    r14 = v3700;

    // 0x1423826e3: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x1423826ea: mov r14, qword ptr [rbp - 8]
    r14 = v7901;

    // 0x1423826f2: mov r14, qword ptr [rbp - 0x98]
    r14 = v8153;

    // 0x14238271a: mov rdi, r15
    rdi = v8886;

    // 0x14238271d: or rdi, r13
    rdi = v8893;

    // 0x142382720: mov r14, r13
    r14 = v8608;

    // 0x142382723: imul rdi, r11
    rdi = v8776;

    // 0x142382731: mov rdx, rdi
    rdx = v8904;

    // 0x142382757: mov r10, qword ptr [rbp - 0xa8]
    r10 = v8081;

    // 0x142382762: add rdx, r9
    rdx = v8916;

    // 0x142382765: mov rdi, r11
    rdi = v8946;

    // 0x142382768: sub rdi, r9
    rdi = v8968;

    // 0x14238276f: mov r11, rcx
    r11 = v8716;

    // 0x142382772: add rdi, rdx
    rdi = v8960;

    // 0x14238277d: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3840;

    // 0x142382784: sub rdx, rax
    rdx = t133;

    // 0x142382787: mov r8, qword ptr [rbp - 0x40]
    r8 = v6425;

    // 0x14238278b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8610;

    // 0x142382792: or rcx, qword ptr [rbp - 0x20]
    rcx = v9017;

    // 0x142382796: or rcx, rbx
    rcx = v9024;

    // 0x142382799: imul rdx, rcx
    rdx = v9005;

    // 0x14238279d: add rdx, rax
    rdx = t134;

    // 0x1423827a8: mov r13, qword ptr [rbp - 0x90]
    r13 = v3423;

    // 0x1423827af: mov rsi, qword ptr [rbp - 0x170]
    rsi = v4342;

    // 0x1423827b9: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3892;

    // 0x1423827c0: sub rdx, qword ptr [rbp - 0x48]
    rdx = v9073;

    // 0x1423827cb: imul rdx, r8
    rdx = v9075;

    // 0x1423827df: imul rax, r8
    rax = v9100;

    // 0x1423827f1: imul rdi, r8
    rdi = v9123;

    // 0x1423827fb: imul r8, r13
    r8 = v9065;

    // 0x1423827ff: mov rax, qword ptr [rbp - 0xe0]
    rax = v3879;

    // 0x142382806: imul r9d, eax, 0x7ec08395
    r9 = t135;

    // 0x14238280d: sub r9, rsi
    r9 = t136;

    // 0x142382810: sub r9, r8
    r9 = t137;

    // 0x142382819: mov rbx, r10
    rbx = v8954;

    // 0x142382820: add r8, r9
    r8 = v9188;

    // 0x142382823: sub r13, r9
    r13 = v9170;

    // 0x14238282a: add r13, r8
    r13 = v9192;

    // 0x142382835: imul rcx, qword ptr [rbp - 0xc8]
    rcx = v5196;

    // 0x14238283d: add rcx, qword ptr [rbp - 0x78]
    rcx = t138;

    // 0x142382849: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3866;

    // 0x142382850: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3920;

    // 0x142382857: sub r8, r9
    r8 = t139;

    // 0x14238285a: imul r8, qword ptr [rbp - 0xc0]
    r8 = v9258;

    // 0x142382862: add r8, r9
    r8 = t140;

    // 0x142382865: mov r11, r8
    r11 = v9270;

    // 0x142382872: mov r13, qword ptr [rbp - 0xf8]
    r13 = v3442;

    // 0x142382879: mov r9, r13
    r9 = v9282;

    // 0x14238287c: xor r9, r8
    r9 = v9280;

    // 0x142382883: mov rcx, r9
    rcx = v9293;

    // 0x14238288a: mov r10, r9
    r10 = v9293;

    // 0x1423828a6: xor r13, r11
    r13 = v9333;

    // 0x1423828ad: mov rcx, r13
    rcx = v9342;

    // 0x1423828b4: mov r14, r13
    r14 = v9342;

    // 0x142382902: mov r13, qword ptr [rbp - 0x90]
    r13 = v3423;

    // 0x142382909: mov r11, r13
    r11 = v9423;

    // 0x14238290c: xor r11, r10
    r11 = v9421;

    // 0x142382913: mov rcx, r11
    rcx = v9434;

    // 0x14238291a: mov r14, r11
    r14 = v9434;

    // 0x142382935: mov r11, r13
    r11 = v9423;

    // 0x142382938: xor r11, r10
    r11 = v9474;

    // 0x14238293f: mov rcx, r11
    rcx = v9485;

    // 0x142382942: mov r13, r11
    r13 = v9485;

    // 0x14238294d: shr r11, cl
    r11 = v9500;

    // 0x14238298c: add rax, r10
    rax = t141;

    // 0x14238298f: add rax, r9
    rax = t142;

    // 0x142382992: imul r15, rax
    r15 = v9567;

    // 0x142382996: mov r11, r9
    r11 = v9417;

    // 0x142382999: sub r11, r15
    r11 = t143;

    // 0x14238299c: add rcx, r11
    rcx = t144;

    // 0x14238299f: mov r13, qword ptr [rbp - 0x10]
    r13 = v6742;

    // 0x1423829a3: imul rcx, r13
    rcx = v9589;

    // 0x1423829a7: sub rsi, rcx
    rsi = t145;

    // 0x1423829aa: add rsi, r9
    rsi = t146;

    // 0x1423829ad: sub rsi, r15
    rsi = t147;

    // 0x1423829b0: add rsi, r10
    rsi = t148;

    // 0x1423829b3: sub rax, rcx
    rax = t149;

    // 0x1423829b6: sub rax, r15
    rax = t150;

    // 0x1423829b9: add r15, r8
    r15 = t151;

    // 0x1423829bc: add r15, rcx
    r15 = t152;

    // 0x1423829c3: sub rax, rsi
    rax = v9643;

    // 0x1423829c6: add r15, rsi
    r15 = v9659;

    // 0x1423829d3: add rcx, r15
    rcx = t153;

    // 0x1423829d6: mov r14, qword ptr [rbp - 0x38]
    r14 = v8131;

    // 0x1423829de: add rcx, rax
    rcx = v9689;

    // 0x1423829e9: mov r8, qword ptr [rbp - 0x100]
    r8 = v3801;

    // 0x1423829f0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5404;

    // 0x1423829f4: sub r8, rcx
    r8 = v9722;

    // 0x1423829f7: add rcx, rdx
    rcx = v9094;

    // 0x1423829fa: sub r8, rdx
    r8 = t154;

    // 0x1423829fd: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9075;

    // 0x142382a07: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6722;

    // 0x142382a0b: imul r8, rsi
    r8 = v9742;

    // 0x142382a0f: add rcx, r8
    rcx = t155;

    // 0x142382a12: sub r9, r8
    r9 = t156;

    // 0x142382a15: imul r9, qword ptr [rbp - 0xb8]
    r9 = v9774;

    // 0x142382a1d: add r9, rcx
    r9 = t157;

    // 0x142382a28: mov r11, qword ptr [rbp - 0x88]
    r11 = v6005;

    // 0x142382a2f: mov rax, qword ptr [rbp - 0xb0]
    rax = v6771;

    // 0x142382a46: imul rcx, r13
    rcx = v9819;

    // 0x142382a4a: mov r10, qword ptr [rbp - 0x108]
    r10 = v3762;

    // 0x142382a54: mov rax, qword ptr [rbp - 0x18]
    rax = v7678;

    // 0x142382a79: mov rax, qword ptr [rbp - 0x58]
    rax = v3099;

    // 0x142382a86: sub r8, rdx
    r8 = v9892;

    // 0x142382a99: add r11, rdx
    r11 = v9918;

    // 0x142382aad: add rcx, r9
    rcx = v9936;

    // 0x142382ac5: mov r11, qword ptr [rbp - 0x110]
    r11 = v3827;

    // 0x142382acc: mov r8, r10
    r8 = v9831;

    // 0x142382af4: add r8, qword ptr [rbp - 0x30]
    r8 = t158;

    // 0x142382af8: sub r8, r9
    r8 = v10020;

    // 0x142382b05: add r10, r8
    r10 = t159;

    // 0x142382b0d: add r9, rcx
    r9 = v9969;

    // 0x142382b1d: add rcx, r10
    rcx = v10060;

    // 0x142382b3e: add rdx, rcx
    rdx = v9990;

    // 0x142382b56: imul rcx, rsi
    rcx = v10122;

    // 0x142382b6a: imul rdx, r13
    rdx = v10144;

    // 0x142382b82: sub rdi, r8
    rdi = v10156;

    // 0x142382b96: mov rax, qword ptr [rbp - 0x50]
    rax = v9108;

    // 0x142382ba3: add rax, r8
    rax = v10218;

    // 0x142382ba6: add rax, r9
    rax = v10226;

    // 0x142382bc1: pop rbp
    rbp = v2057;

    // 0x140d74a2d: mov rbp, rsp
    rbp = v10273;

    // 0x140d74a37: mov rcx, qword ptr [r12 + 0x100]
    rcx = v9235;

    // 0x140d74a43: mov r10, qword ptr [r12 + 0x198]
    r10 = v9948;

    // 0x140d74a52: mov rdx, rax
    rdx = v10310;

    // 0x140d74a55: sub rdx, rcx
    rdx = t160;

    // 0x140d74a58: mov r15, rdx
    r15 = v10314;

    // 0x140d74a6d: mov r11, rdx
    r11 = v10341;

    // 0x140d74a70: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140d74a8a: mov r14, rdx
    r14 = v10364;

    // 0x140d74aa3: mov r9, rdx
    r9 = v10396;

    // 0x140d74ab7: mov rcx, rax
    rcx = v10310;

    // 0x140d74abd: mov rdx, rcx
    rdx = v10422;

    // 0x140d74ad0: mov rdx, r9
    rdx = v10398;

    // 0x140d74ad3: or rdx, r11
    rdx = v10343;

    // 0x140d74ad6: mov r8, r11
    r8 = v10343;

    // 0x140d74ae4: add rbx, rsi
    rbx = v10476;

    // 0x140d74b13: mov r9, rdi
    r9 = v10345;

    // 0x140d74b1d: add r11, rsi
    r11 = v10538;

    // 0x140d74b4e: imul rdx, r14
    rdx = v10606;

    // 0x140d74b55: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v8984;

    // 0x140d74b7e: mov r8, qword ptr [r12 + 0xf0]
    r8 = v9212;

    // 0x140d74b86: mov rcx, r8
    rcx = v10685;

    // 0x140d74b97: mov rax, rcx
    rax = v10689;

    // 0x140d74b9d: mov rsi, rax
    rsi = v10700;

    // 0x140d74ba0: add r11, rdi
    r11 = v10673;

    // 0x140d74bc9: add rax, rsi
    rax = v10705;

    // 0x140d74c00: mov rcx, rax
    rcx = v10754;

    // 0x140d74c0b: mov r14, rax
    r14 = v10754;

    // 0x140d74c3f: mov r13, rax
    r13 = v10754;

    // 0x140d74cb6: mov r9, rcx
    r9 = v11121;

    // 0x140d74cca: mov rdi, r8
    rdi = v10685;

    // 0x140d74ccd: xor rdi, rdx
    rdi = v11166;

    // 0x140d74cd4: mov rcx, rdi
    rcx = v11177;

    // 0x140d74cdb: mov rsi, rdi
    rsi = v11177;

    // 0x140d74d03: mov rdi, r8
    rdi = v10685;

    // 0x140d74d06: xor rdi, rax
    rdi = v11227;

    // 0x140d74d0d: mov rcx, rdi
    rcx = v11238;

    // 0x140d74d14: mov rdx, rdi
    rdx = v11238;

    // 0x140d74d32: mov r14, r8
    r14 = v10685;

    // 0x140d74d35: xor r14, r11
    r14 = v11285;

    // 0x140d74d3c: mov rcx, r14
    rcx = v11296;

    // 0x140d74d43: mov rdi, r14
    rdi = v11296;

    // 0x140d74d6e: mov r11, r8
    r11 = v10685;

    // 0x140d74d75: xor r11, rsi
    r11 = v11353;

    // 0x140d74d7c: mov rcx, r11
    rcx = v11375;

    // 0x140d74d83: mov r14, r11
    r14 = v11375;

    // 0x140d74db1: mov r12, qword ptr [rbp - 0x30]
    r12 = v10364;

    // 0x140d74db5: imul r15, r12
    r15 = v11208;

    // 0x140d74dd6: xor r8, rdi
    r8 = v11481;

    // 0x140d74ddd: mov rcx, r8
    rcx = v11490;

    // 0x140d74de4: mov r14, r8
    r14 = v11490;

    // 0x140d74e05: mov rcx, qword ptr [rbp - 0x80]
    rcx = v8816;

    // 0x140d74e09: mov rdx, qword ptr [rcx]
    rdx = v8818;

    // 0x140d74e13: mov rdx, qword ptr [rcx + 8]
    rdx = v8831;

    // 0x140d74e1e: mov rdx, qword ptr [rcx + 0x30]
    rdx = v8660;

    // 0x140d74e29: mov rdx, qword ptr [rcx + 0x50]
    rdx = v8740;

    // 0x140d74e31: mov r13, qword ptr [rcx + 0x88]
    r13 = v8764;

    // 0x140d74e38: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v9042;

    // 0x140d74e43: mov rdx, qword ptr [rcx + 0x150]
    rdx = v9278;

    // 0x140d74e51: mov rdx, qword ptr [rcx + 0x158]
    rdx = v9703;

    // 0x140d74e5f: mov rdx, qword ptr [rcx + 0x170]
    rdx = v9786;

    // 0x140d74e6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10295;

    // 0x140d74e71: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10519;

    // 0x140d74e97: mov r11, rcx
    r11 = v11680;

    // 0x140d74ea8: mov r8, r15
    r8 = v11674;

    // 0x140d74eab: xor r8, rdi
    r8 = v11700;

    // 0x140d74eb2: mov rcx, r8
    rcx = v11711;

    // 0x140d74eb9: mov rsi, r8
    rsi = v11711;

    // 0x140d74ecd: mov rbx, r15
    rbx = v11674;

    // 0x140d74ed0: xor rbx, r9
    rbx = v11740;

    // 0x140d74ed7: mov rcx, rbx
    rcx = v11751;

    // 0x140d74ede: mov rdx, rbx
    rdx = v11751;

    // 0x140d74f10: mov r8, r15
    r8 = v11674;

    // 0x140d74f13: xor r8, rsi
    r8 = v11818;

    // 0x140d74f1a: mov rcx, r8
    rcx = v11829;

    // 0x140d74f21: mov r9, r8
    r9 = v11829;

    // 0x140d74f52: mov r14, r10
    r14 = v10308;

    // 0x140d74f66: sub rsi, rax
    rsi = v11924;

    // 0x140d74f70: imul rsi, r8
    rsi = v11934;

    // 0x140d74f88: mov r8, r15
    r8 = v11674;

    // 0x140d74f8b: xor r8, rdi
    r8 = v11955;

    // 0x140d74f92: mov rcx, r8
    rcx = v11977;

    // 0x140d74f99: mov r9, r8
    r9 = v11977;

    // 0x140d74fc3: mov r9, rdi
    r9 = v12048;

    // 0x140d74fd0: mov r8, r15
    r8 = v11674;

    // 0x140d74fd3: xor r8, rdi
    r8 = v12052;

    // 0x140d74fda: mov rcx, r8
    rcx = v12063;

    // 0x140d74fe1: mov r10, r8
    r10 = v12063;

    // 0x140d75007: add rsi, rax
    rsi = v11942;

    // 0x140d7500a: mov rax, r10
    rax = v12123;

    // 0x140d75021: add rdi, rsi
    rdi = v12141;

    // 0x140d7502e: mov r8, r13
    r8 = v11601;

    // 0x140d75031: xor r8, rdx
    r8 = t161;

    // 0x140d75034: imul r8, rdx
    r8 = t162;

    // 0x140d75038: mov rcx, r8
    rcx = v12192;

    // 0x140d7503b: shr rcx, 0x3c
    rcx = t163;

    // 0x140d7503f: mov rsi, r8
    rsi = v12192;

    // 0x140d75042: shr rsi, 0x20
    rsi = t164;

    // 0x140d75046: shr rsi, cl
    rsi = t165;

    // 0x140d75053: mov r10, r13
    r10 = v11601;

    // 0x140d75056: xor r10, r9
    r10 = t166;

    // 0x140d75059: imul r10, r9
    r10 = t167;

    // 0x140d7505d: mov rcx, r10
    rcx = v12232;

    // 0x140d75060: shr rcx, 0x3c
    rcx = t168;

    // 0x140d75064: mov rax, r10
    rax = v12232;

    // 0x140d75067: shr rax, 0x20
    rax = t169;

    // 0x140d7506b: shr rax, cl
    rax = t170;

    // 0x140d7506e: xor rsi, r8
    rsi = t171;

    // 0x140d75071: imul rsi, rdx
    rsi = t172;

    // 0x140d75075: xor rax, r10
    rax = t173;

    // 0x140d75078: imul rax, r9
    rax = t174;

    // 0x140d7507c: xor rsi, rax
    rsi = t175;

    // 0x140d75089: xor rdx, rsi
    rdx = t176;

    // 0x140d75096: mov r8, r13
    r8 = v11601;

    // 0x140d75099: xor r8, rsi
    r8 = t177;

    // 0x140d7509c: imul r8, rsi
    r8 = t178;

    // 0x140d750a0: mov rcx, r8
    rcx = v12310;

    // 0x140d750a3: shr rcx, 0x3c
    rcx = t179;

    // 0x140d750a7: mov r9, r8
    r9 = v12310;

    // 0x140d750aa: shr r9, 0x20
    r9 = t180;

    // 0x140d750ae: shr r9, cl
    r9 = t181;

    // 0x140d750b1: xor r9, r8
    r9 = t182;

    // 0x140d750b4: imul r9, rsi
    r9 = t183;

    // 0x140d750b8: xor r9, rax
    r9 = t184;

    // 0x140d750c5: xor r8, r9
    r8 = t185;

    // 0x140d750d2: mov r9, r13
    r9 = v11601;

    // 0x140d750dc: xor r9, rsi
    r9 = t186;

    // 0x140d750df: imul r9, rsi
    r9 = t187;

    // 0x140d750e3: mov rcx, r9
    rcx = v12388;

    // 0x140d750e6: shr rcx, 0x3c
    rcx = t188;

    // 0x140d750ea: mov r10, r9
    r10 = v12388;

    // 0x140d750ed: shr r10, 0x20
    r10 = t189;

    // 0x140d750f1: shr r10, cl
    r10 = t190;

    // 0x140d750f4: or r8, rdx
    r8 = t191;

    // 0x140d750f7: xor r10, r9
    r10 = t192;

    // 0x140d750fa: imul r10, rsi
    r10 = t193;

    // 0x140d750fe: xor r10, rax
    r10 = t194;

    // 0x140d7510b: xor rcx, r10
    rcx = t195;

    // 0x140d7510e: mov r9, qword ptr [rbp - 0x10]
    r9 = v10343;

    // 0x140d75130: or rcx, r8
    rcx = t196;

    // 0x140d75138: sete cl
    rcx = t197;

    // 0x140d7513e: mov r9, rcx
    r9 = v12500;

    // 0x140d7514f: mov r8, r13
    r8 = v11601;

    // 0x140d75152: xor r8, rdx
    r8 = t198;

    // 0x140d75155: imul r8, rdx
    r8 = t199;

    // 0x140d75159: mov rcx, r8
    rcx = v12531;

    // 0x140d7515c: shr rcx, 0x3c
    rcx = t200;

    // 0x140d75160: mov r11, r8
    r11 = v12531;

    // 0x140d75163: shr r11, 0x20
    r11 = t201;

    // 0x140d75167: shr r11, cl
    r11 = t202;

    // 0x140d7516a: xor r11, r8
    r11 = t203;

    // 0x140d7516d: imul r11, rdx
    r11 = t204;

    // 0x140d75171: xor r11, rax
    r11 = t205;

    // 0x140d75174: mov rax, r11
    rax = v12571;

    // 0x140d75177: sub rax, rdi
    rax = t206;

    // 0x140d7517a: sub rax, rsi
    rax = v12580;

    // 0x140d75187: add rdx, rax
    rdx = t207;

    // 0x140d751ac: mov r8, r14
    r8 = v11904;

    // 0x140d751b3: seta r13b
    r13 = t208;

    // 0x140d751c1: mov r10, qword ptr [rbp - 0x58]
    r10 = v10685;

    // 0x140d751c5: mov rbx, r10
    rbx = v12651;

    // 0x140d751c8: xor rbx, r9
    rbx = v12649;

    // 0x140d751cf: mov rcx, rbx
    rcx = v12662;

    // 0x140d751d6: mov rax, rbx
    rax = v12662;

    // 0x140d751f1: mov rbx, r10
    rbx = v12651;

    // 0x140d751f4: xor rbx, r9
    rbx = v12702;

    // 0x140d751fb: mov rcx, rbx
    rcx = v12713;

    // 0x140d75202: mov r15, rbx
    r15 = v12713;

    // 0x140d7522d: mov rbx, r10
    rbx = v12651;

    // 0x140d75230: xor rbx, rax
    rbx = v12769;

    // 0x140d75237: mov rcx, rbx
    rcx = v12780;

    // 0x140d7523e: mov r14, rbx
    r14 = v12780;

    // 0x140d75269: add r8, rdi
    r8 = v12173;

    // 0x140d75297: mov rax, r10
    rax = v12651;

    // 0x140d7529a: xor rax, r9
    rax = v12891;

    // 0x140d752a1: mov rcx, rax
    rcx = v12902;

    // 0x140d752a8: mov r12, rax
    r12 = v12902;

    // 0x140d752d6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10559;

    // 0x140d752ef: mov rbx, rcx
    rbx = v12989;

    // 0x140d752fc: mov r9, r10
    r9 = v12651;

    // 0x140d752ff: xor r9, rax
    r9 = v12998;

    // 0x140d75306: mov rcx, r9
    rcx = v13009;

    // 0x140d7530d: mov r10, r9
    r10 = v13009;

    // 0x140d75328: mov rax, r10
    rax = v13049;

    // 0x140d7532e: sub rax, rsi
    rax = v13069;

    // 0x140d75331: sub rax, rdx
    rax = v13077;

    // 0x140d75334: sub rax, r14
    rax = v13085;

    // 0x140d7534b: add r8, r14
    r8 = v13111;

    // 0x140d75359: add r8, rcx
    r8 = v13119;

    // 0x140d75366: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v11562;

    // 0x140d7536d: imul rdx, rsi
    rdx = t209;

    // 0x140d75371: mov r9, qword ptr [rbp - 0x38]
    r9 = v11588;

    // 0x140d75375: sub rsi, r9
    rsi = t210;

    // 0x140d75378: mov rax, qword ptr [rbp - 0x18]
    rax = v11680;

    // 0x140d75380: add r9, rax
    r9 = v13158;

    // 0x140d75383: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11904;

    // 0x140d7538d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11674;

    // 0x140d75394: sub rdi, r9
    rdi = t211;

    // 0x140d75397: imul rdi, qword ptr [rbp - 0x20]
    rdi = v13208;

    // 0x140d7539c: add rax, rdi
    rax = v13216;

    // 0x140d7539f: sub rsi, rax
    rsi = t212;

    // 0x140d753a2: sub rdx, r9
    rdx = t213;

    // 0x140d753a5: lea rcx, [r9 + rdi]
    rcx = t214;

    // 0x140d753a9: sub rdx, rdi
    rdx = t215;

    // 0x140d753ac: mov rax, qword ptr [rbp - 0x30]
    rax = v12094;

    // 0x140d753b4: add rcx, rax
    rcx = v13244;

    // 0x140d753b7: sub rdx, rax
    rdx = v13246;

    // 0x140d753ba: sub rsi, rax
    rsi = v13228;

    // 0x140d753bd: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12500;

    // 0x140d753c1: or rdi, qword ptr [rbp - 0x50]
    rdi = v12472;

    // 0x140d753c9: mov rax, rdx
    rax = v13268;

    // 0x140d753d0: add rcx, rax
    rcx = v13260;

    // 0x140d753d3: sub rsi, rax
    rsi = v13276;

    // 0x140d753d6: sub rdx, rax
    rdx = v13268;

    // 0x140d753d9: mov r10, qword ptr [rbp - 0x98]
    r10 = v12865;

    // 0x140d753e4: add rcx, rsi
    rcx = v13310;

    // 0x140d753e7: sub rdx, rsi
    rdx = v13326;

    // 0x140d753ee: add rdx, rcx
    rdx = v13340;

    // 0x140d753fb: mov r14, qword ptr [rbp - 0xc0]
    r14 = v11601;

    // 0x140d75402: mov rcx, r14
    rcx = v13370;

    // 0x140d75405: and rcx, rax
    rcx = t216;

    // 0x140d75408: add rcx, rcx
    rcx = t217;

    // 0x140d7540b: lea rdi, [r14 + rax]
    rdi = t218;

    // 0x140d7540f: mov r9, rdi
    r9 = v13389;

    // 0x140d75412: sub rdi, rcx
    rdi = t219;

    // 0x140d7541f: and r9, r15
    r9 = t220;

    // 0x140d75422: mov rsi, r14
    rsi = v13370;

    // 0x140d75425: shr rsi, 0x25
    rsi = t221;

    // 0x140d75429: mov rbx, r14
    rbx = v13370;

    // 0x140d7542c: mov rcx, r14
    rcx = v13370;

    // 0x140d7542f: shr rbx, 0x24
    rbx = t222;

    // 0x140d75433: and ebx, 0x5ce5012
    rbx = t223;

    // 0x140d75439: and rdi, r15
    rdi = t224;

    // 0x140d75442: seta r14b
    r14 = t225;

    // 0x140d75450: mov r12, qword ptr [rbp - 0x68]
    r12 = v10707;

    // 0x140d75454: mov r13, qword ptr [rbp - 0xd8]
    r13 = v11446;

    // 0x140d7545f: or r14d, ebx
    r14 = t226;

    // 0x140d7547b: mov rax, qword ptr [rbp - 0x80]
    rax = v8816;

    // 0x140d75482: adc esi, 0
    rsi = t227;

    // 0x140d75489: mov r8, rax
    r8 = v13510;

    // 0x140d7548c: sub esi, r14d
    rsi = t228;

    // 0x140d7548f: add esi, 0x6e72809
    rsi = t229;

    // 0x140d75495: shl rsi, 0x25
    rsi = t230;

    // 0x140d75499: or rsi, rdi
    rsi = t231;

    // 0x140d754a5: or rbx, qword ptr [rbp - 0x78]
    rbx = v10396;

    // 0x140d754a9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v11575;

    // 0x140d754b0: sub rdx, rsi
    rdx = t232;

    // 0x140d754b3: or rbx, r10
    rbx = v13334;

    // 0x140d754b6: mov rdi, qword ptr [rbp - 0x90]
    rdi = v12996;

    // 0x140d754bd: or rbx, rdi
    rbx = v13612;

    // 0x140d754c0: mov r9, qword ptr [rbp - 0x38]
    r9 = v13286;

    // 0x140d754c4: or rbx, r9
    rbx = v13621;

    // 0x140d754c7: mov r10, qword ptr [rbp - 0x30]
    r10 = v12094;

    // 0x140d754cb: or rbx, r10
    rbx = v13630;

    // 0x140d754d2: add rdx, rsi
    rdx = v13570;

    // 0x140d754d9: sub rcx, rsi
    rcx = t233;

    // 0x140d754e0: mov r14, rbx
    r14 = v13632;

    // 0x140d754e7: add rcx, rsi
    rcx = v13570;

    // 0x140d75509: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10626;

    // 0x140d75515: add rdx, rsi
    rdx = v13738;

    // 0x140d7551f: mov rcx, r8
    rcx = v13543;

    // 0x140d75522: mov r8, qword ptr [rbp - 0x48]
    r8 = v11674;

    // 0x140d75526: mov rax, r8
    rax = v13769;

    // 0x140d7553a: mov r9, r8
    r9 = v13769;

    // 0x140d75547: and rdi, rbx
    rdi = v13795;

    // 0x140d75557: mov rax, r9
    rax = v13793;

    // 0x140d7556a: or r8, rax
    r8 = v13831;

    // 0x140d7556d: mov rax, qword ptr [rbp - 0x60]
    rax = v11603;

    // 0x140d75571: sub rax, r8
    rax = v13876;

    // 0x140d75578: add rax, r8
    rax = v13869;

    // 0x140d75582: mov rax, qword ptr [rbp - 0x58]
    rax = v10685;

    // 0x140d75586: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11121;

    // 0x140d75594: mov rdi, rax
    rdi = v13913;

    // 0x140d75597: mov r15, qword ptr [rbp - 0x18]
    r15 = v11680;

    // 0x140d755ad: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11904;

    // 0x140d755b7: sub rax, rdi
    rax = v13962;

    // 0x140d755c7: mov rax, rdx
    rax = v13953;

    // 0x140d755ce: mov rcx, rax
    rcx = v13997;

    // 0x140d755d1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11629;

    // 0x140d755d8: mov rax, rdx
    rax = v14007;

    // 0x140d755db: and rax, 0xffffffffffffff00
    rax = t234;

    // 0x140d755e4: or rcx, rax
    rcx = t235;

    // 0x140d755f1: imul r9, rcx
    r9 = t236;

    // 0x140d755f5: mov rdi, r10
    rdi = v13630;

    // 0x140d755f8: mov r10, qword ptr [rbp - 0x20]
    r10 = v11906;

    // 0x140d755fc: or rdi, r10
    rdi = v14035;

    // 0x140d755ff: imul rdi, rdx
    rdi = v14007;

    // 0x140d75611: imul r8, rdx
    r8 = t237;

    // 0x140d7561f: imul rax, rdi
    rax = t238;

    // 0x140d75623: add r8, rax
    r8 = t239;

    // 0x140d75626: sub r9, rdx
    r9 = t240;

    // 0x140d75629: add r9, rax
    r9 = t241;

    // 0x140d75636: mov rax, qword ptr [rbp - 0xe8]
    rax = v12123;

    // 0x140d75645: add rdi, rax
    rdi = v14097;

    // 0x140d75648: sub r11, rdi
    r11 = t242;

    // 0x140d75655: add r14, r11
    r14 = t243;

    // 0x140d7566a: sub r13, r14
    r13 = v14143;

    // 0x140d7566d: imul rsi, r10
    rsi = v13980;

    // 0x140d75675: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11616;

    // 0x140d7567c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11642;

    // 0x140d75683: sub rdx, rcx
    rdx = t244;

    // 0x140d75695: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12970;

    // 0x140d75699: sub rdx, rcx
    rdx = t245;

    // 0x140d7569c: sub rdx, r15
    rdx = v14214;

    // 0x140d7569f: mov rax, r10
    rax = v14035;

    // 0x140d756a2: imul rdx, r10
    rdx = v14222;

    // 0x140d756b4: imul rsi, r10
    rsi = v14247;

    // 0x140d756c2: imul rax, rcx
    rax = v14253;

    // 0x140d756c6: mov r11, r8
    r11 = v14071;

    // 0x140d756c9: mov r12, qword ptr [rbp - 0x38]
    r12 = v13286;

    // 0x140d756d1: sub r9, r11
    r9 = v14087;

    // 0x140d756d4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12865;

    // 0x140d756f1: mov r10, qword ptr [rbp - 0x30]
    r10 = v12094;

    // 0x140d756fd: sub rax, r15
    rax = v14255;

    // 0x140d75715: sub rax, r15
    rax = v14306;

    // 0x140d75727: mov rbx, qword ptr [rbp - 0x90]
    rbx = v12996;

    // 0x140d7572e: or rdx, rbx
    rdx = v14381;

    // 0x140d75731: or rdx, r12
    rdx = v14261;

    // 0x140d75734: or rdx, r10
    rdx = v14289;

    // 0x140d75737: mov rax, qword ptr [rbp - 0xa0]
    rax = v11121;

    // 0x140d7573e: mov r10, qword ptr [rbp - 0x48]
    r10 = v13936;

    // 0x140d75742: lea rcx, [r10 + rax]
    rcx = v14404;

    // 0x140d75746: mov rax, qword ptr [rbp - 0x58]
    rax = v13913;

    // 0x140d7574a: sub rax, r10
    rax = v14410;

    // 0x140d7574d: mov r10, qword ptr [rbp - 0x70]
    r10 = v14159;

    // 0x140d7575b: add rax, rcx
    rax = v14422;

    // 0x140d7575e: mov r12, qword ptr [rbp - 0x80]
    r12 = v8816;

    // 0x140d7576a: mov r15, qword ptr [rbp - 0xb0]
    r15 = v11616;

    // 0x140d75771: mov rcx, r15
    rcx = v14463;

    // 0x140d75774: mov rax, qword ptr [rbp - 0xf0]
    rax = v11659;

    // 0x140d7577b: sub rcx, rax
    rcx = v14465;

    // 0x140d75783: add rcx, rax
    rcx = v14467;

    // 0x140d75798: imul rcx, qword ptr [rbp - 0x40]
    rcx = t246;

    // 0x140d7579d: add rcx, qword ptr [rbp - 0xa8]
    rcx = t247;

    // 0x140d757a4: add rcx, r11
    rcx = v14506;

    // 0x140d757a7: sub r8, r11
    r8 = v14071;

    // 0x140d757aa: add rcx, r9
    rcx = v14514;

    // 0x140d757ad: sub r8, r9
    r8 = v14522;

    // 0x140d757b4: add r8, rcx
    r8 = v14530;

    // 0x140d757bf: mov r8, qword ptr [rbp - 0x18]
    r8 = v14197;

    // 0x140d757c3: lea rcx, [r8 + r15]
    rcx = v14463;

    // 0x140d757c7: mov rax, qword ptr [rbp - 0x88]
    rax = v14178;

    // 0x140d757ce: sub rax, r8
    rax = v14573;

    // 0x140d757d1: mov r8, qword ptr [rbp - 0x28]
    r8 = v14232;

    // 0x140d757d5: add rcx, r8
    rcx = t248;

    // 0x140d757d8: sub rax, r8
    rax = t249;

    // 0x140d757df: add rax, rcx
    rax = v14585;

    // 0x140d757ea: mov rax, qword ptr [rbp - 0xc8]
    rax = v13049;

    // 0x140d757f4: sub rax, r14
    rax = v14626;

    // 0x140d757f7: sub rax, r13
    rax = v14634;

    // 0x140d757fa: mov rcx, rax
    rcx = v14642;

    // 0x140d75811: add rdi, r14
    rdi = v14662;

    // 0x140d75814: add rdi, r13
    rdi = v14670;

    // 0x140d75828: add rcx, rax
    rcx = v14688;

    // 0x140d75833: mov rax, qword ptr [rbp - 0x20]
    rax = v14339;

    // 0x140d75837: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14366;

    // 0x140d7583b: sub rax, rcx
    rax = v14719;

    // 0x140d75856: add rsi, qword ptr [rbp - 0x50]
    rsi = v14745;

    // 0x140d7585a: add rsi, qword ptr [rbp - 0x10]
    rsi = v14753;

    // 0x140d7585e: add rsi, rcx
    rsi = v14761;

    // 0x140d75861: add rsi, rax
    rsi = v14769;

    // 0x140d7587c: pop rbp
    rbp = v10268;

    // 0x1403bc451: mov rsp, r12
    rsp = v14450;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13360;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13643;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8740;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13687;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13890;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14442;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9235;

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
    rbx = v14481;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14550;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14605;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14835;

    // 0x14014ff7b: mov rax, rcx
    rax = v14829;

    // 0x14014ff88: mov r10, rsi
    r10 = v14963;

    // 0x14014ff8b: imul r10, r8
    r10 = t250;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14971;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t251;

    // 0x14014ff96: mov rcx, r10
    rcx = v14971;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t252;

    // 0x14014ff9d: shr rbx, cl
    rbx = t253;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14885;

    // 0x14014ffa3: xor rbx, r10
    rbx = t254;

    // 0x14014ffa6: imul rbx, r8
    rbx = t255;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t256;

    // 0x14014ffad: shl rax, 0x30
    rax = t257;

    // 0x14014ffb1: or rax, r9
    rax = v15020;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t258;

    // 0x14014ffc9: neg rcx
    rcx = t259;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t260;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t261;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t262;

    // 0x14014fff8: imul rdx, rbx
    rdx = t263;

    // 0x140150003: sub r9, rdx
    r9 = t264;

    // 0x140150006: mov rdx, rax
    rdx = v15027;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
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
    *(uint8_t*)0x7fff001fee77 = t272;
    *(uint8_t*)0x7fff001fee76 = t273;
    *(uint8_t*)0x7fff001fee75 = t274;
    *(uint8_t*)0x7fff001fee74 = t275;
    *(uint8_t*)0x7fff001fee73 = t276;
    *(uint8_t*)0x7fff001fee72 = t277;
    *(uint8_t*)0x7fff001fee71 = t278;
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
    *(uint8_t*)0x7fff001fee97 = t279;
    *(uint8_t*)0x7fff001fee96 = t280;
    *(uint8_t*)0x7fff001fee95 = t281;
    *(uint8_t*)0x7fff001fee94 = t282;
    *(uint8_t*)0x7fff001fee93 = t283;
    *(uint8_t*)0x7fff001fee92 = t284;
    *(uint8_t*)0x7fff001fee91 = t285;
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
    *(uint8_t*)0x7fff001feecf = t286;
    *(uint8_t*)0x7fff001feece = t287;
    *(uint8_t*)0x7fff001feecd = t288;
    *(uint8_t*)0x7fff001feecc = t289;
    *(uint8_t*)0x7fff001feecb = t290;
    *(uint8_t*)0x7fff001feeca = t291;
    *(uint8_t*)0x7fff001feec9 = t292;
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
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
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
    *(uint8_t*)0x7fff001fef2f = t300;
    *(uint8_t*)0x7fff001fef2e = t301;
    *(uint8_t*)0x7fff001fef2d = t302;
    *(uint8_t*)0x7fff001fef2c = t303;
    *(uint8_t*)0x7fff001fef2b = t304;
    *(uint8_t*)0x7fff001fef2a = t305;
    *(uint8_t*)0x7fff001fef29 = t306;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t307;
    *(uint8_t*)0x7fff001fef3e = t308;
    *(uint8_t*)0x7fff001fef3d = t309;
    *(uint8_t*)0x7fff001fef3c = t310;
    *(uint8_t*)0x7fff001fef3b = t311;
    *(uint8_t*)0x7fff001fef3a = t312;
    *(uint8_t*)0x7fff001fef39 = t313;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t314;
    *(uint8_t*)0x7fff001fef46 = t315;
    *(uint8_t*)0x7fff001fef45 = t316;
    *(uint8_t*)0x7fff001fef44 = t317;
    *(uint8_t*)0x7fff001fef43 = t318;
    *(uint8_t*)0x7fff001fef42 = t319;
    *(uint8_t*)0x7fff001fef41 = t320;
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
    *(uint8_t*)0x7fff001fef67 = t321;
    *(uint8_t*)0x7fff001fef66 = t322;
    *(uint8_t*)0x7fff001fef65 = t323;
    *(uint8_t*)0x7fff001fef64 = t324;
    *(uint8_t*)0x7fff001fef63 = t325;
    *(uint8_t*)0x7fff001fef62 = t326;
    *(uint8_t*)0x7fff001fef61 = t327;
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
    *(uint8_t*)0x7fff001fef97 = t328;
    *(uint8_t*)0x7fff001fef96 = t329;
    *(uint8_t*)0x7fff001fef95 = t330;
    *(uint8_t*)0x7fff001fef94 = t331;
    *(uint8_t*)0x7fff001fef93 = t332;
    *(uint8_t*)0x7fff001fef92 = t333;
    *(uint8_t*)0x7fff001fef91 = t334;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t335;
    *(uint8_t*)0x7fff001fef9e = t336;
    *(uint8_t*)0x7fff001fef9d = t337;
    *(uint8_t*)0x7fff001fef9c = t338;
    *(uint8_t*)0x7fff001fef9b = t339;
    *(uint8_t*)0x7fff001fef9a = t340;
    *(uint8_t*)0x7fff001fef99 = t341;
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
    *(uint8_t*)0x7fff001fefb7 = t342;
    *(uint8_t*)0x7fff001fefb6 = t343;
    *(uint8_t*)0x7fff001fefb5 = t344;
    *(uint8_t*)0x7fff001fefb4 = t345;
    *(uint8_t*)0x7fff001fefb3 = t346;
    *(uint8_t*)0x7fff001fefb2 = t347;
    *(uint8_t*)0x7fff001fefb1 = t348;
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

    // 0x1403c3431: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421c0b7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421c0b8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142381429: push rbp
    *(uint8_t*)0x7fff001fee37 = t321;
    *(uint8_t*)0x7fff001fee36 = t322;
    *(uint8_t*)0x7fff001fee35 = t323;
    *(uint8_t*)0x7fff001fee34 = t324;
    *(uint8_t*)0x7fff001fee33 = t325;
    *(uint8_t*)0x7fff001fee32 = t326;
    *(uint8_t*)0x7fff001fee31 = t327;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14238143c: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x142381467: mov dword ptr [rbp - 0x78], edx
    *(uint32_t*)0x7fff001fedb8 = 0xcb000;

    // 0x14238147b: mov dword ptr [rbp - 0x10], ebx
    *(uint32_t*)0x7fff001fee20 = 0x17ca49;

    // 0x142381485: cmp r10d, 0x58
    *(bytes<0>*)<sym> = 0xcb000;

    // 0x142381491: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2855;

    // 0x1423814aa: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x98ed1;

    // 0x1423814af: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x17ca49;

    // 0x1423814bd: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2929;

    // 0x1423814da: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2819;

    // 0x1423814e2: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fced9;

    // 0x1423814f0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3039;

    // 0x142381517: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xa3f107158c6dbb84;

    // 0x142381520: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3118;

    // 0x142381530: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf0a25e20823b8bf8;

    // 0x142381536: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3150;

    // 0x142381544: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf0a25e20823b8bf7;

    // 0x142381547: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3099;

    // 0x14238156e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3201;

    // 0x14238157d: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x142381594: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3258;

    // 0x1423815a2: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x60;

    // 0x1423815bc: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423815de: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381602: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3423;

    // 0x142381688: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v3442;

    // 0x1423816b1: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v3491;

    // 0x1423816e1: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v3664;

    // 0x1423816fa: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3700;

    // 0x142381733: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x58;
    *(uint8_t*)0x7fff001fed2e = 0x9b;
    *(uint8_t*)0x7fff001fed2d = 0x88;
    *(uint8_t*)0x7fff001fed2c = 0x4c;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xb7;
    *(uint8_t*)0x7fff001fed29 = 0x75;
    *(uint64_t*)0x7fff001fed28 = v3762;

    // 0x14238173e: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t349;
    *(uint8_t*)0x7fff001fed8e = t350;
    *(uint8_t*)0x7fff001fed8d = t351;
    *(uint8_t*)0x7fff001fed8c = t352;
    *(uint8_t*)0x7fff001fed8b = t353;
    *(uint8_t*)0x7fff001fed8a = t354;
    *(uint8_t*)0x7fff001fed89 = t355;
    *(uint64_t*)0x7fff001fed88 = v3775;

    // 0x142381749: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t356;
    *(uint8_t*)0x7fff001fed7e = t357;
    *(uint8_t*)0x7fff001fed7d = t358;
    *(uint8_t*)0x7fff001fed7c = t359;
    *(uint8_t*)0x7fff001fed7b = t360;
    *(uint8_t*)0x7fff001fed7a = t361;
    *(uint8_t*)0x7fff001fed79 = t362;
    *(uint64_t*)0x7fff001fed78 = v3788;

    // 0x142381754: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t363;
    *(uint8_t*)0x7fff001fed36 = t364;
    *(uint8_t*)0x7fff001fed35 = t365;
    *(uint8_t*)0x7fff001fed34 = t366;
    *(uint8_t*)0x7fff001fed33 = t367;
    *(uint8_t*)0x7fff001fed32 = t368;
    *(uint8_t*)0x7fff001fed31 = t369;
    *(uint64_t*)0x7fff001fed30 = v3801;

    // 0x142381762: mov qword ptr [rbp - 0x168], r9
    *(uint8_t*)0x7fff001feccf = t370;
    *(uint8_t*)0x7fff001fecce = t371;
    *(uint8_t*)0x7fff001feccd = t372;
    *(uint8_t*)0x7fff001feccc = t373;
    *(uint8_t*)0x7fff001feccb = t374;
    *(uint8_t*)0x7fff001fecca = t375;
    *(uint8_t*)0x7fff001fecc9 = t376;
    *(uint64_t*)0x7fff001fecc8 = v3814;

    // 0x142381770: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3827;

    // 0x14238177e: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t377;
    *(uint8_t*)0x7fff001fecae = t378;
    *(uint8_t*)0x7fff001fecad = t379;
    *(uint8_t*)0x7fff001fecac = t380;
    *(uint8_t*)0x7fff001fecab = t381;
    *(uint8_t*)0x7fff001fecaa = t382;
    *(uint8_t*)0x7fff001feca9 = t383;
    *(uint64_t*)0x7fff001feca8 = v3840;

    // 0x14238178c: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t384;
    *(uint8_t*)0x7fff001fed6e = t385;
    *(uint8_t*)0x7fff001fed6d = t386;
    *(uint8_t*)0x7fff001fed6c = t387;
    *(uint8_t*)0x7fff001fed6b = t388;
    *(uint8_t*)0x7fff001fed6a = t389;
    *(uint8_t*)0x7fff001fed69 = t390;
    *(uint64_t*)0x7fff001fed68 = v3853;

    // 0x14238179a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t391;
    *(uint8_t*)0x7fff001fed4e = t392;
    *(uint8_t*)0x7fff001fed4d = t393;
    *(uint8_t*)0x7fff001fed4c = t394;
    *(uint8_t*)0x7fff001fed4b = t395;
    *(uint8_t*)0x7fff001fed4a = t396;
    *(uint8_t*)0x7fff001fed49 = t397;
    *(uint64_t*)0x7fff001fed48 = v3866;

    // 0x1423817a8: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t398;
    *(uint8_t*)0x7fff001fed56 = t399;
    *(uint8_t*)0x7fff001fed55 = t400;
    *(uint8_t*)0x7fff001fed54 = t401;
    *(uint8_t*)0x7fff001fed53 = t402;
    *(uint8_t*)0x7fff001fed52 = t403;
    *(uint8_t*)0x7fff001fed51 = t404;
    *(uint64_t*)0x7fff001fed50 = v3879;

    // 0x1423817b6: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t405;
    *(uint8_t*)0x7fff001fed66 = t406;
    *(uint8_t*)0x7fff001fed65 = t407;
    *(uint8_t*)0x7fff001fed64 = t408;
    *(uint8_t*)0x7fff001fed63 = t409;
    *(uint8_t*)0x7fff001fed62 = t410;
    *(uint8_t*)0x7fff001fed61 = t411;
    *(uint64_t*)0x7fff001fed60 = v3892;

    // 0x1423817c5: mov qword ptr [r9 + r10], rcx
    *(uint64_t*)0x7fff001fedb0 = v3905;

    // 0x1423817cd: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3920;

    // 0x1423817eb: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3953;

    // 0x142381811: cmp r13, rax
    *(bytes<0>*)<sym> = 0x220f928a9f9ea5cd;

    // 0x142381824: cmp r13, rax
    *(bytes<0>*)<sym> = 0x220f928a9f9ea5ce;

    // 0x14238182e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4021;

    // 0x14238183d: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v4040;

    // 0x142381870: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x68;

    // 0x142381886: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423818ad: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238190b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x50;
    *(uint8_t*)0x7fff001fecc6 = 0x61;
    *(uint8_t*)0x7fff001fecc5 = 0x40;
    *(uint8_t*)0x7fff001fecc4 = 0xfd;
    *(uint8_t*)0x7fff001fecc3 = 0xc9;
    *(uint8_t*)0x7fff001fecc2 = 0x59;
    *(uint8_t*)0x7fff001fecc1 = 0x73;
    *(uint64_t*)0x7fff001fecc0 = v4342;

    // 0x14238191c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3988;

    // 0x142381943: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x70;

    // 0x14238195e: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14238198c: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381a11: cmp r8d, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x78;

    // 0x142381a2f: cmp r14d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381a54: cmp dword ptr [rbp - 0x48], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381a5c: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x50;
    *(uint8_t*)0x7fff001fecd6 = 0x61;
    *(uint8_t*)0x7fff001fecd5 = 0x40;
    *(uint8_t*)0x7fff001fecd4 = 0xfd;
    *(uint8_t*)0x7fff001fecd3 = 0xc9;
    *(uint8_t*)0x7fff001fecd2 = 0x59;
    *(uint8_t*)0x7fff001fecd1 = 0x73;
    *(uint64_t*)0x7fff001fecd0 = v4780;

    // 0x142381b5b: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v4975;

    // 0x142381b85: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5149;

    // 0x142381bb2: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t412;
    *(uint8_t*)0x7fff001fed6e = t413;
    *(uint8_t*)0x7fff001fed6d = t414;
    *(uint8_t*)0x7fff001fed6c = t415;
    *(uint8_t*)0x7fff001fed6b = t416;
    *(uint8_t*)0x7fff001fed6a = t417;
    *(uint8_t*)0x7fff001fed69 = t418;
    *(uint64_t*)0x7fff001fed68 = v5196;

    // 0x142381bfa: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142381bfd: mov qword ptr [r8 + rsi], rdx
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v5233;

    // 0x142381c1f: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v4966;

    // 0x142381c47: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5404;

    // 0x142381c83: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5325;

    // 0x142381ca9: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xcb000;

    // 0x142381cc0: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x17ca49;

    // 0x142381ce5: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x1fced9;

    // 0x142381d9b: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5856;

    // 0x142381e10: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v5975;

    // 0x142381e22: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v6005;

    // 0x142381edc: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v6212;

    // 0x142381efe: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xe5;
    *(uint8_t*)0x7fff001fecdd = 0xec;
    *(uint8_t*)0x7fff001fecdc = 0x53;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xf5;
    *(uint8_t*)0x7fff001fecd9 = 0xdf;
    *(uint64_t*)0x7fff001fecd8 = v6260;

    // 0x142381f32: mov dword ptr [r15 + rax], ecx
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x142381f4f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x59;
    *(uint8_t*)0x7fff001fece6 = 0xe2;
    *(uint8_t*)0x7fff001fece5 = 0xd9;
    *(uint8_t*)0x7fff001fece4 = 0x58;
    *(uint8_t*)0x7fff001fece3 = 0x89;
    *(uint8_t*)0x7fff001fece2 = 0x4d;
    *(uint8_t*)0x7fff001fece1 = 0x63;
    *(uint64_t*)0x7fff001fece0 = v6356;

    // 0x142381f87: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6425;

    // 0x14238207d: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6722;

    // 0x142382088: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6742;

    // 0x14238209a: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v6771;

    // 0x1423820ab: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v6662;

    // 0x1423820b6: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xcf;
    *(uint8_t*)0x7fff001fecfe = 0x12;
    *(uint8_t*)0x7fff001fecfd = 0xe7;
    *(uint8_t*)0x7fff001fecfc = 0x4b;
    *(uint8_t*)0x7fff001fecfb = 0x17;
    *(uint8_t*)0x7fff001fecfa = 0x6b;
    *(uint8_t*)0x7fff001fecf9 = 0x52;
    *(uint64_t*)0x7fff001fecf8 = v6810;

    // 0x142382186: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x5;
    *(uint8_t*)0x7fff001fed06 = 0x85;
    *(uint8_t*)0x7fff001fed05 = 0x76;
    *(uint8_t*)0x7fff001fed04 = 0xb5;
    *(uint8_t*)0x7fff001fed03 = 0xf5;
    *(uint8_t*)0x7fff001fed02 = 0x81;
    *(uint8_t*)0x7fff001fed01 = 0x78;
    *(uint64_t*)0x7fff001fed00 = v7036;

    // 0x142382196: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v7055;

    // 0x1423821b1: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xff;
    *(uint8_t*)0x7fff001fecee = 0x99;
    *(uint8_t*)0x7fff001feced = 0xb3;
    *(uint8_t*)0x7fff001fecec = 0xf1;
    *(uint8_t*)0x7fff001feceb = 0xfa;
    *(uint8_t*)0x7fff001fecea = 0xf7;
    *(uint8_t*)0x7fff001fece9 = 0xf;
    *(uint64_t*)0x7fff001fece8 = v7095;

    // 0x1423821f9: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x99;
    *(uint8_t*)0x7fff001fecf6 = 0x89;
    *(uint8_t*)0x7fff001fecf5 = 0xd0;
    *(uint8_t*)0x7fff001fecf4 = 0xb8;
    *(uint8_t*)0x7fff001fecf3 = 0xe1;
    *(uint8_t*)0x7fff001fecf2 = 0xaa;
    *(uint8_t*)0x7fff001fecf1 = 0x8b;
    *(uint64_t*)0x7fff001fecf0 = v7182;

    // 0x142382211: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7206;

    // 0x142382244: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v7277;

    // 0x142382251: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = 0x9;
    *(uint8_t*)0x7fff001fed16 = 0x37;
    *(uint8_t*)0x7fff001fed15 = 0x2c;
    *(uint8_t*)0x7fff001fed14 = 0xee;
    *(uint8_t*)0x7fff001fed13 = 0xcf;
    *(uint8_t*)0x7fff001fed12 = 0x3;
    *(uint8_t*)0x7fff001fed11 = 0x73;
    *(uint64_t*)0x7fff001fed10 = v7073;

    // 0x14238229f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7382;

    // 0x142382384: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v7645;

    // 0x14238239c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7678;

    // 0x1423823dd: mov qword ptr [rcx + r12], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x27;
    *(uint8_t*)0x7fff001fed19 = 0xbf;
    *(uint64_t*)0x7fff001fed18 = v7739;

    // 0x1423823ed: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = t426;
    *(uint8_t*)0x7fff001fee06 = t427;
    *(uint8_t*)0x7fff001fee05 = t428;
    *(uint8_t*)0x7fff001fee04 = t429;
    *(uint8_t*)0x7fff001fee03 = t430;
    *(uint8_t*)0x7fff001fee02 = t431;
    *(uint8_t*)0x7fff001fee01 = t432;
    *(uint64_t*)0x7fff001fee00 = v7770;

    // 0x14238243b: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v7752;

    // 0x14238244f: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2d = 0xe6;
    *(uint8_t*)0x7fff001fee2c = 0x4e;
    *(uint8_t*)0x7fff001fee2b = 0xc;
    *(uint8_t*)0x7fff001fee2a = 0xa4;
    *(uint8_t*)0x7fff001fee29 = 0x3f;
    *(uint64_t*)0x7fff001fee28 = v7901;

    // 0x1423824db: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8081;

    // 0x142382500: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v8131;

    // 0x14238250b: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t433;
    *(uint8_t*)0x7fff001fed9e = t434;
    *(uint8_t*)0x7fff001fed9d = t435;
    *(uint8_t*)0x7fff001fed9c = t436;
    *(uint8_t*)0x7fff001fed9b = t437;
    *(uint8_t*)0x7fff001fed9a = t438;
    *(uint8_t*)0x7fff001fed99 = t439;
    *(uint64_t*)0x7fff001fed98 = v8153;

    // 0x14238251f: mov r8d, r12d
    *(bytes<0>*)<sym> = t440;

    // 0x142382522: and r8d, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x14238252b: mov ecx, r12d
    *(bytes<0>*)<sym> = t440;

    // 0x14238252e: and ecx, r15d
    *(bytes<0>*)<sym> = t442;

    // 0x142382531: add ecx, ecx
    *(bytes<0>*)<sym> = t443;

    // 0x142382533: add r15d, r12d
    *(bytes<0>*)<sym> = t444;

    // 0x142382536: and r15d, r10d
    *(bytes<0>*)<sym> = t445;

    // 0x142382539: neg ecx
    *(bytes<0>*)<sym> = t446;

    // 0x14238253b: add ecx, r12d
    *(bytes<0>*)<sym> = t447;

    // 0x14238253e: add ecx, 0x55d2
    *(bytes<0>*)<sym> = t448;

    // 0x142382544: and ecx, r10d
    *(bytes<0>*)<sym> = t449;

    // 0x14238254e: mov r9d, edi
    *(bytes<0>*)<sym> = t450;

    // 0x142382551: and r9d, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x14238255b: and r14d, 0xa1c40
    *(bytes<0>*)<sym> = t452;

    // 0x142382565: cmp ecx, r15d
    *(bytes<0>*)<sym> = t453;

    // 0x14238256c: cmp r15d, r8d
    *(bytes<0>*)<sym> = t454;

    // 0x14238256f: adc edi, 0x50e20
    *(bytes<0>*)<sym> = t455;

    // 0x142382578: sub r8d, r14d
    *(bytes<0>*)<sym> = t456;

    // 0x14238257b: sub r8d, r13d
    *(bytes<0>*)<sym> = t457;

    // 0x142382588: and r15d, r10d
    *(bytes<0>*)<sym> = t458;

    // 0x14238258b: and edi, r10d
    *(bytes<0>*)<sym> = t459;

    // 0x14238259c: and r8d, 0x859a4
    *(bytes<0>*)<sym> = t460;

    // 0x1423825a6: or r14d, r13d
    *(bytes<0>*)<sym> = t461;

    // 0x1423825ad: and r11d, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x1423825b3: cmp r15d, edi
    *(bytes<0>*)<sym> = t463;

    // 0x1423825ba: or r14d, r11d
    *(bytes<0>*)<sym> = t464;

    // 0x1423825bd: or r14d, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x1423825c0: cmp edi, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x1423825c3: adc r10d, 0
    *(bytes<0>*)<sym> = t467;

    // 0x1423825c7: sub r10d, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x1423825d7: add r10d, 0x42cd2
    *(bytes<0>*)<sym> = t469;

    // 0x142382627: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v8610;

    // 0x142382631: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v8630;

    // 0x142382685: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v8718;

    // 0x1423826ee: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v8818;

    // 0x1423826f9: mov qword ptr [r12 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t470;
    *(uint8_t*)0x7fff001fee4e = t471;
    *(uint8_t*)0x7fff001fee4d = t472;
    *(uint8_t*)0x7fff001fee4c = t473;
    *(uint8_t*)0x7fff001fee4b = t474;
    *(uint8_t*)0x7fff001fee4a = t475;
    *(uint8_t*)0x7fff001fee49 = t476;
    *(uint64_t*)0x7fff001fee48 = v8831;

    // 0x1423826fe: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t477;
    *(uint8_t*)0x7fff001fee76 = t478;
    *(uint8_t*)0x7fff001fee75 = t479;
    *(uint8_t*)0x7fff001fee74 = t480;
    *(uint8_t*)0x7fff001fee73 = t481;
    *(uint8_t*)0x7fff001fee72 = t482;
    *(uint8_t*)0x7fff001fee71 = t483;
    *(uint64_t*)0x7fff001fee70 = v8660;

    // 0x142382703: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t484;
    *(uint8_t*)0x7fff001fee96 = t485;
    *(uint8_t*)0x7fff001fee95 = t486;
    *(uint8_t*)0x7fff001fee94 = t487;
    *(uint8_t*)0x7fff001fee93 = t488;
    *(uint8_t*)0x7fff001fee92 = t489;
    *(uint8_t*)0x7fff001fee91 = t490;
    *(uint64_t*)0x7fff001fee90 = v8740;

    // 0x142382708: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t491;
    *(uint8_t*)0x7fff001feece = t492;
    *(uint8_t*)0x7fff001feecd = t493;
    *(uint8_t*)0x7fff001feecc = t494;
    *(uint8_t*)0x7fff001feecb = t495;
    *(uint8_t*)0x7fff001feeca = t496;
    *(uint8_t*)0x7fff001feec9 = t497;
    *(uint64_t*)0x7fff001feec8 = v8764;

    // 0x142382775: mov qword ptr [r12 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v8984;

    // 0x1423827a0: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t498;
    *(uint8_t*)0x7fff001fef2e = t499;
    *(uint8_t*)0x7fff001fef2d = t500;
    *(uint8_t*)0x7fff001fef2c = t501;
    *(uint8_t*)0x7fff001fef2b = t502;
    *(uint8_t*)0x7fff001fef2a = t503;
    *(uint8_t*)0x7fff001fef29 = t504;
    *(uint64_t*)0x7fff001fef28 = v9042;

    // 0x1423827c4: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t505;
    *(uint8_t*)0x7fff001fed66 = t506;
    *(uint8_t*)0x7fff001fed65 = t507;
    *(uint8_t*)0x7fff001fed64 = t508;
    *(uint8_t*)0x7fff001fed63 = t509;
    *(uint8_t*)0x7fff001fed62 = t510;
    *(uint8_t*)0x7fff001fed61 = t511;
    *(uint64_t*)0x7fff001fed60 = v9075;

    // 0x1423827e3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9108;

    // 0x142382806: imul r9d, eax, 0x7ec08395
    *(bytes<0>*)<sym> = t512;

    // 0x14238282d: mov qword ptr [r12 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v9212;

    // 0x142382841: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t513;
    *(uint8_t*)0x7fff001fef46 = t514;
    *(uint8_t*)0x7fff001fef45 = t515;
    *(uint8_t*)0x7fff001fef44 = t516;
    *(uint8_t*)0x7fff001fef43 = t517;
    *(uint8_t*)0x7fff001fef42 = t518;
    *(uint8_t*)0x7fff001fef41 = t519;
    *(uint64_t*)0x7fff001fef40 = v9235;

    // 0x142382894: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t520;
    *(uint8_t*)0x7fff001fef96 = t521;
    *(uint8_t*)0x7fff001fef95 = t522;
    *(uint8_t*)0x7fff001fef94 = t523;
    *(uint8_t*)0x7fff001fef93 = t524;
    *(uint8_t*)0x7fff001fef92 = t525;
    *(uint8_t*)0x7fff001fef91 = t526;
    *(uint64_t*)0x7fff001fef90 = v9278;

    // 0x1423829e1: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t527;
    *(uint8_t*)0x7fff001fef9e = t528;
    *(uint8_t*)0x7fff001fef9d = t529;
    *(uint8_t*)0x7fff001fef9c = t530;
    *(uint8_t*)0x7fff001fef9b = t531;
    *(uint8_t*)0x7fff001fef9a = t532;
    *(uint8_t*)0x7fff001fef99 = t533;
    *(uint64_t*)0x7fff001fef98 = v9703;

    // 0x142382a20: mov qword ptr [r12 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v9786;

    // 0x142382ab0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9948;

    // 0x142382b20: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10068;

    // 0x142382b41: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v10101;

    // 0x140d74a2c: push rbp
    *(uint8_t*)0x7fff001fee37 = t541;
    *(uint8_t*)0x7fff001fee36 = t542;
    *(uint8_t*)0x7fff001fee35 = t543;
    *(uint8_t*)0x7fff001fee34 = t544;
    *(uint8_t*)0x7fff001fee33 = t545;
    *(uint8_t*)0x7fff001fee32 = t546;
    *(uint8_t*)0x7fff001fee31 = t547;
    *(uint64_t*)0x7fff001fee30 = v10268;

    // 0x140d74a3f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t548;
    *(uint8_t*)0x7fff001fee16 = t549;
    *(uint8_t*)0x7fff001fee15 = t550;
    *(uint8_t*)0x7fff001fee14 = t551;
    *(uint8_t*)0x7fff001fee13 = t552;
    *(uint8_t*)0x7fff001fee12 = t553;
    *(uint8_t*)0x7fff001fee11 = t554;
    *(uint64_t*)0x7fff001fee10 = v10295;

    // 0x140d74a67: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd5aefa7d2ac03240;

    // 0x140d74a84: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xec7728161ec9990;

    // 0x140d74a8d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10364;

    // 0x140d74a9d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xec7728161ec998f;

    // 0x140d74aa6: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v10396;

    // 0x140d74ad9: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v10343;

    // 0x140d74b08: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v10519;

    // 0x140d74b16: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v10345;

    // 0x140d74b20: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10559;

    // 0x140d74b5d: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v10626;

    // 0x140d74ba3: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v10707;

    // 0x140d74bd9: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v8816;

    // 0x140d74c1c: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d74c23: cmp r12d, r11d
    *(bytes<0>*)<sym> = 0x6edfb6;

    // 0x140d74c62: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d74c73: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d74c80: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x2d970c1;

    // 0x140d74cb9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x45;
    *(uint8_t*)0x7fff001fed96 = 0x8b;
    *(uint8_t*)0x7fff001fed95 = 0x65;
    *(uint8_t*)0x7fff001fed94 = 0xc3;
    *(uint8_t*)0x7fff001fed93 = 0x4;
    *(uint8_t*)0x7fff001fed92 = 0x6e;
    *(uint8_t*)0x7fff001fed91 = 0xdf;
    *(uint64_t*)0x7fff001fed90 = v11121;

    // 0x140d74d71: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v10685;

    // 0x140d74dbc: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v11446;

    // 0x140d74e02: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa8bef929022fb292;

    // 0x140d74e0c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x2d;
    *(uint8_t*)0x7fff001fed7e = 0x33;
    *(uint8_t*)0x7fff001fed7d = 0xe6;
    *(uint8_t*)0x7fff001fed7c = 0x4e;
    *(uint8_t*)0x7fff001fed7b = 0xc;
    *(uint8_t*)0x7fff001fed7a = 0xa4;
    *(uint8_t*)0x7fff001fed79 = 0x3f;
    *(uint64_t*)0x7fff001fed78 = v11549;

    // 0x140d74e17: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t555;
    *(uint8_t*)0x7fff001fed66 = t556;
    *(uint8_t*)0x7fff001fed65 = t557;
    *(uint8_t*)0x7fff001fed64 = t558;
    *(uint8_t*)0x7fff001fed63 = t559;
    *(uint8_t*)0x7fff001fed62 = t560;
    *(uint8_t*)0x7fff001fed61 = t561;
    *(uint64_t*)0x7fff001fed60 = v11562;

    // 0x140d74e22: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t562;
    *(uint8_t*)0x7fff001fed56 = t563;
    *(uint8_t*)0x7fff001fed55 = t564;
    *(uint8_t*)0x7fff001fed54 = t565;
    *(uint8_t*)0x7fff001fed53 = t566;
    *(uint8_t*)0x7fff001fed52 = t567;
    *(uint8_t*)0x7fff001fed51 = t568;
    *(uint64_t*)0x7fff001fed50 = v11575;

    // 0x140d74e2d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t569;
    *(uint8_t*)0x7fff001fedfe = t570;
    *(uint8_t*)0x7fff001fedfd = t571;
    *(uint8_t*)0x7fff001fedfc = t572;
    *(uint8_t*)0x7fff001fedfb = t573;
    *(uint8_t*)0x7fff001fedfa = t574;
    *(uint8_t*)0x7fff001fedf9 = t575;
    *(uint64_t*)0x7fff001fedf8 = v11588;

    // 0x140d74e3f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t576;
    *(uint8_t*)0x7fff001fedd6 = t577;
    *(uint8_t*)0x7fff001fedd5 = t578;
    *(uint8_t*)0x7fff001fedd4 = t579;
    *(uint8_t*)0x7fff001fedd3 = t580;
    *(uint8_t*)0x7fff001fedd2 = t581;
    *(uint8_t*)0x7fff001fedd1 = t582;
    *(uint64_t*)0x7fff001fedd0 = v11603;

    // 0x140d74e4a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t583;
    *(uint8_t*)0x7fff001fed86 = t584;
    *(uint8_t*)0x7fff001fed85 = t585;
    *(uint8_t*)0x7fff001fed84 = t586;
    *(uint8_t*)0x7fff001fed83 = t587;
    *(uint8_t*)0x7fff001fed82 = t588;
    *(uint8_t*)0x7fff001fed81 = t589;
    *(uint64_t*)0x7fff001fed80 = v11616;

    // 0x140d74e58: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t590;
    *(uint8_t*)0x7fff001fed8e = t591;
    *(uint8_t*)0x7fff001fed8d = t592;
    *(uint8_t*)0x7fff001fed8c = t593;
    *(uint8_t*)0x7fff001fed8b = t594;
    *(uint8_t*)0x7fff001fed8a = t595;
    *(uint8_t*)0x7fff001fed89 = t596;
    *(uint64_t*)0x7fff001fed88 = v11629;

    // 0x140d74e66: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t597;
    *(uint8_t*)0x7fff001fedae = t598;
    *(uint8_t*)0x7fff001fedad = t599;
    *(uint8_t*)0x7fff001fedac = t600;
    *(uint8_t*)0x7fff001fedab = t601;
    *(uint8_t*)0x7fff001fedaa = t602;
    *(uint8_t*)0x7fff001feda9 = t603;
    *(uint64_t*)0x7fff001feda8 = v11642;

    // 0x140d74e78: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11659;

    // 0x140d74e9a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11680;

    // 0x140d74f4c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x6e;

    // 0x140d74f58: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v11906;

    // 0x140d74f84: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v11674;

    // 0x140d74fbc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf2064c6e5601010;

    // 0x140d74ff2: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12094;

    // 0x140d75000: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x21;
    *(uint8_t*)0x7fff001fed4e = 0x82;
    *(uint8_t*)0x7fff001fed4d = 0x54;
    *(uint8_t*)0x7fff001fed4c = 0x57;
    *(uint8_t*)0x7fff001fed4b = 0x8f;
    *(uint8_t*)0x7fff001fed4a = 0x44;
    *(uint8_t*)0x7fff001fed49 = 0x95;
    *(uint64_t*)0x7fff001fed48 = v12123;

    // 0x140d750d5: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t604;
    *(uint8_t*)0x7fff001fed76 = t605;
    *(uint8_t*)0x7fff001fed75 = t606;
    *(uint8_t*)0x7fff001fed74 = t607;
    *(uint8_t*)0x7fff001fed73 = t608;
    *(uint8_t*)0x7fff001fed72 = t609;
    *(uint8_t*)0x7fff001fed71 = t610;
    *(uint64_t*)0x7fff001fed70 = v11601;

    // 0x140d75128: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v12472;

    // 0x140d75141: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12500;

    // 0x140d75198: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9ba79a1d85290ca7;

    // 0x140d7519b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x140d751a9: cmp r14, rax
    *(bytes<0>*)<sym> = 0x9ba79a1d85290ca8;

    // 0x140d751af: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v11904;

    // 0x140d7527c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v12865;

    // 0x140d752c9: cmp r12, rax
    *(bytes<0>*)<sym> = 0x93ab01723329084;

    // 0x140d752de: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12970;

    // 0x140d75321: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0xae;
    *(uint8_t*)0x7fff001fed6e = 0x51;
    *(uint8_t*)0x7fff001fed6d = 0x96;
    *(uint8_t*)0x7fff001fed6c = 0x9b;
    *(uint8_t*)0x7fff001fed6b = 0x98;
    *(uint8_t*)0x7fff001fed6a = 0x2;
    *(uint8_t*)0x7fff001fed69 = 0xb5;
    *(uint64_t*)0x7fff001fed68 = v13049;

    // 0x140d75352: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12996;

    // 0x140d753c5: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13286;

    // 0x140d75433: and ebx, 0x5ce5012
    *(bytes<0>*)<sym> = t611;

    // 0x140d7543f: cmp rdi, r9
    *(bytes<0>*)<sym> = t612;

    // 0x140d7545b: mov qword ptr [r15 + r12], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13466;

    // 0x140d7545f: or r14d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x140d75462: cmp r9, rax
    *(bytes<0>*)<sym> = t614;

    // 0x140d75477: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xde;
    *(uint8_t*)0x7fff001fedce = 0xe8;
    *(uint8_t*)0x7fff001fedcd = 0x3a;
    *(uint8_t*)0x7fff001fedcc = 0xea;
    *(uint8_t*)0x7fff001fedcb = 0x8e;
    *(uint8_t*)0x7fff001fedca = 0xf0;
    *(uint8_t*)0x7fff001fedc9 = 0xca;
    *(uint64_t*)0x7fff001fedc8 = v13497;

    // 0x140d7547f: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = 0xde;
    *(uint8_t*)0x7fff001fee46 = 0xe8;
    *(uint8_t*)0x7fff001fee45 = 0x3a;
    *(uint8_t*)0x7fff001fee44 = 0xea;
    *(uint8_t*)0x7fff001fee43 = 0x8e;
    *(uint8_t*)0x7fff001fee42 = 0xf0;
    *(uint8_t*)0x7fff001fee41 = 0xca;
    *(uint64_t*)0x7fff001fee40 = v13497;

    // 0x140d75482: adc esi, 0
    *(bytes<0>*)<sym> = t615;

    // 0x140d75485: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t616;
    *(uint8_t*)0x7fff001fee4e = t617;
    *(uint8_t*)0x7fff001fee4d = t618;
    *(uint8_t*)0x7fff001fee4c = t619;
    *(uint8_t*)0x7fff001fee4b = t620;
    *(uint8_t*)0x7fff001fee4a = t621;
    *(uint8_t*)0x7fff001fee49 = t622;
    *(uint64_t*)0x7fff001fee48 = v13360;

    // 0x140d7548c: sub esi, r14d
    *(bytes<0>*)<sym> = t623;

    // 0x140d7548f: add esi, 0x6e72809
    *(bytes<0>*)<sym> = t624;

    // 0x140d754d5: mov qword ptr [r8 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t625;
    *(uint8_t*)0x7fff001fee76 = t626;
    *(uint8_t*)0x7fff001fee75 = t627;
    *(uint8_t*)0x7fff001fee74 = t628;
    *(uint8_t*)0x7fff001fee73 = t629;
    *(uint8_t*)0x7fff001fee72 = t630;
    *(uint8_t*)0x7fff001fee71 = t631;
    *(uint64_t*)0x7fff001fee70 = v13643;

    // 0x140d754e3: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v13632;

    // 0x140d754ea: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t632;
    *(uint8_t*)0x7fff001feece = t633;
    *(uint8_t*)0x7fff001feecd = t634;
    *(uint8_t*)0x7fff001feecc = t635;
    *(uint8_t*)0x7fff001feecb = t636;
    *(uint8_t*)0x7fff001feeca = t637;
    *(uint8_t*)0x7fff001feec9 = t638;
    *(uint64_t*)0x7fff001feec8 = v13687;

    // 0x140d75518: mov qword ptr [r8 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13748;

    // 0x140d7554d: cmp rdi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d7555d: cmp rdi, rax
    *(bytes<0>*)<sym> = v13797;

    // 0x140d7557b: mov qword ptr [rcx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v13890;

    // 0x140d75590: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xba;
    *(uint8_t*)0x7fff001fedde = 0x74;
    *(uint8_t*)0x7fff001feddd = 0x9a;
    *(uint8_t*)0x7fff001feddc = 0x3c;
    *(uint8_t*)0x7fff001feddb = 0xfb;
    *(uint8_t*)0x7fff001fedda = 0x91;
    *(uint8_t*)0x7fff001fedd9 = 0x20;
    *(uint64_t*)0x7fff001fedd8 = v13913;

    // 0x140d7559f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v13936;

    // 0x140d75603: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t639;
    *(uint8_t*)0x7fff001fedf6 = t640;
    *(uint8_t*)0x7fff001fedf5 = t641;
    *(uint8_t*)0x7fff001fedf4 = t642;
    *(uint8_t*)0x7fff001fedf3 = t643;
    *(uint8_t*)0x7fff001fedf2 = t644;
    *(uint8_t*)0x7fff001fedf1 = t645;
    *(uint64_t*)0x7fff001fedf0 = v14044;

    // 0x140d75671: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x97;
    *(uint8_t*)0x7fff001fedc6 = 0x59;
    *(uint8_t*)0x7fff001fedc5 = 0x9b;
    *(uint8_t*)0x7fff001fedc4 = 0x64;
    *(uint8_t*)0x7fff001fedc3 = 0xa3;
    *(uint8_t*)0x7fff001fedc2 = 0xd7;
    *(uint8_t*)0x7fff001fedc1 = 0x3;
    *(uint64_t*)0x7fff001fedc0 = v14159;

    // 0x140d75686: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t646;
    *(uint8_t*)0x7fff001fedae = t647;
    *(uint8_t*)0x7fff001fedad = t648;
    *(uint8_t*)0x7fff001fedac = t649;
    *(uint8_t*)0x7fff001fedab = t650;
    *(uint8_t*)0x7fff001fedaa = t651;
    *(uint8_t*)0x7fff001feda9 = t652;
    *(uint64_t*)0x7fff001feda8 = v14178;

    // 0x140d75691: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14197;

    // 0x140d756a6: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t653;
    *(uint8_t*)0x7fff001fee0e = t654;
    *(uint8_t*)0x7fff001fee0d = t655;
    *(uint8_t*)0x7fff001fee0c = t656;
    *(uint8_t*)0x7fff001fee0b = t657;
    *(uint8_t*)0x7fff001fee0a = t658;
    *(uint8_t*)0x7fff001fee09 = t659;
    *(uint64_t*)0x7fff001fee08 = v14232;

    // 0x140d756f9: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14291;

    // 0x140d75711: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14324;

    // 0x140d75718: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xce;
    *(uint8_t*)0x7fff001fee16 = 0xb;
    *(uint8_t*)0x7fff001fee15 = 0xae;
    *(uint8_t*)0x7fff001fee14 = 0x60;
    *(uint8_t*)0x7fff001fee13 = 0x40;
    *(uint8_t*)0x7fff001fee12 = 0x2c;
    *(uint8_t*)0x7fff001fee11 = 0x10;
    *(uint64_t*)0x7fff001fee10 = v14339;

    // 0x140d75723: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14366;

    // 0x140d75762: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xdc;
    *(uint8_t*)0x7fff001fef36 = 0xe5;
    *(uint8_t*)0x7fff001fef35 = 0x1;
    *(uint8_t*)0x7fff001fef34 = 0x27;
    *(uint8_t*)0x7fff001fef33 = 0xa8;
    *(uint8_t*)0x7fff001fef32 = 0x45;
    *(uint8_t*)0x7fff001fef31 = 0xe3;
    *(uint64_t*)0x7fff001fef30 = v14442;

    // 0x140d75786: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v14481;

    // 0x140d757b7: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t660;
    *(uint8_t*)0x7fff001fef9e = t661;
    *(uint8_t*)0x7fff001fef9d = t662;
    *(uint8_t*)0x7fff001fef9c = t663;
    *(uint8_t*)0x7fff001fef9b = t664;
    *(uint8_t*)0x7fff001fef9a = t665;
    *(uint8_t*)0x7fff001fef99 = t666;
    *(uint64_t*)0x7fff001fef98 = v14550;

    // 0x140d757e2: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v14605;

    // 0x140d7582b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14700;

    // 0x1403bc454: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x1403bc459;

    // 0x1403bc461: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x1403bc465;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t674;
    *(uint8_t*)0x7fff001feff6 = t675;
    *(uint8_t*)0x7fff001feff5 = t676;
    *(uint8_t*)0x7fff001feff4 = t677;
    *(uint8_t*)0x7fff001feff3 = t678;
    *(uint8_t*)0x7fff001feff2 = t679;
    *(uint8_t*)0x7fff001feff1 = t680;
    *(uint64_t*)0x7fff001feff0 = v14841;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t681;
    *(uint8_t*)0x7fff001fefee = t682;
    *(uint8_t*)0x7fff001fefed = t683;
    *(uint8_t*)0x7fff001fefec = t684;
    *(uint8_t*)0x7fff001fefeb = t685;
    *(uint8_t*)0x7fff001fefea = t686;
    *(uint8_t*)0x7fff001fefe9 = t687;
    *(uint64_t*)0x7fff001fefe8 = v14849;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t688;
    *(uint8_t*)0x7fff001fefe6 = t689;
    *(uint8_t*)0x7fff001fefe5 = t690;
    *(uint8_t*)0x7fff001fefe4 = t691;
    *(uint8_t*)0x7fff001fefe3 = t692;
    *(uint8_t*)0x7fff001fefe2 = t693;
    *(uint8_t*)0x7fff001fefe1 = t694;
    *(uint64_t*)0x7fff001fefe0 = v14881;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v14879;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;
```
