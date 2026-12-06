# Devirtualized pseudocode — chain bdll_1803a36b8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a36b8` |
| seed | `0x2612a2d3a20260be` |
| insns_emulated | `4150` |
| expected_insns | `1075` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe9afd82561153b9` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1370 |
| raw mem_writes | 8513 |
| stmts after lifting | 5241 |
| constant-only writes before fold | 3477 |
| constant-only writes after fold  | 3477 |
| byte-stores coalesced | 392 |
| stmts killed by DCE | 2217 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.53 |

## Final register state (meta.final_regs)

```
   rax = 0xb9818bad5e6c8193
   rcx = 0x0
   rdx = 0x0
   r12 = 0x12bd8a87fc39649a
   r13 = 0x0
   rsp = 0x7fff001fe888
   rip = 0xe9afd82561153bb
```

## CSE common sub-expressions

```
    t1 = (v5225 ^ v5221)
    t2 = (v5227 * v5221)
    t3 = (v5238 >> 0x3c)
    t4 = (v5247 >> 0x20)
    t5 = (v5249 >> (zext<64>(extract<7:0>(v5240)) & 0x3f))
    t6 = (v5256 ^ v5234)
    t7 = (v5272 ^ v5270)
    t8 = (v5276 * v5270)
    t9 = (v5287 >> 0x3c)
   t10 = (v5296 >> 0x20)
   t11 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t12 = (v5263 * v5221)
   t13 = (v5305 ^ v5283)
   t14 = (v5316 * v5270)
   t15 = (v5323 ^ v5312)
   t16 = concat(0x29c472572416d1, ((v5346 == 0) ? 0x1 : 0x0))
   t17 = (v5356 ^ v5354)
   t18 = (v5358 * v5354)
   t19 = (v5369 >> 0x3c)
   t20 = (v5378 >> 0x20)
   t21 = (v5380 >> (zext<64>(extract<7:0>(v5371)) & 0x3f))
   t22 = (v5387 ^ v5365)
   t23 = (v5394 * v5354)
   t24 = (v5401 ^ v5312)
   t25 = concat(extract<63:8>(v5331), ((v5420 == 0) ? 0x1 : 0x0))
   t26 = (v5430 ^ v5428)
   t27 = (v5432 * v5428)
   t28 = (v5443 >> 0x3c)
   t29 = (v5452 >> 0x20)
   t30 = (v5454 >> (zext<64>(extract<7:0>(v5445)) & 0x3f))
   t31 = (v5461 ^ v5439)
   t32 = (v5468 * v5428)
   t33 = (v5475 ^ v5312)
   t34 = zext<?>(v5486)
   t35 = concat(extract<63:8>(v5487), (((v5420 == 0) ? 0x1 : 0x0) | ((v5346 == 0) ? 0x1 : 0x0)))
   t36 = concat(0x29c472572416d1, ((v5504 == 0) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v5487), ((((v5420 == 0) ? 0x1 : 0x0) | ((v5346 == 0) ? 0x1 : 0x0)) | ((v5504 == 0) ? 0x1 : 0x0)))
   t38 = zext<?>(v5721)
   t39 = (v6661 * v6641)
   t40 = (v6704 - v6506)
   t41 = (v6752 * v6754)
   t42 = (v6760 - v6506)
   t43 = (v6846 ^ v3003)
   t44 = (v6861 * v6754)
   t45 = (v6867 - v6854)
   t46 = (v6863 - v6890)
   t47 = (v6756 - v6890)
   t48 = (v6968 - v6961)
   t49 = (v6978 + v6970)
   t50 = concat(extract<63:8>(v6970), 0x1e)
   t51 = concat(extract<63:8>(v6970), 0x1f)
   t52 = (v7013 + v7019)
   t53 = (v7046 * v7048)
   t54 = (v7077 - v7073)
   t55 = (v7056 - v7073)
   t56 = (v7146 * v7148)
   t57 = (v7193 - v7189)
   t58 = (v7181 - v7189)
   t59 = concat(extract<63:8>(v7352), ((v5346 == 0) ? 0x1 : 0x0))
   t60 = concat(extract<63:8>(v7352), (((v5346 == 0) ? 0x1 : 0x0) | ((v5504 == 0) ? 0x1 : 0x0)))
   t61 = concat(extract<63:8>(v7352), ((((v5346 == 0) ? 0x1 : 0x0) | ((v5504 == 0) ? 0x1 : 0x0)) | ((v5420 == 0) ? 0x1 : 0x0)))
   t62 = concat(extract<63:8>(v7352), 0x0)
   t63 = zext<?>(v7518)
   t64 = -(v7519)
   t65 = (v7531 + v7519)
   t66 = zext<?>(v8997)
   t67 = zext<?>(v9112)
   t68 = zext<?>(v9265)
   t69 = zext<?>(v9342)
   t70 = zext<?>(v9419)
   t71 = zext<?>(v9458)
   t72 = zext<?>(v9535)
   t73 = zext<?>(v9650)
   t74 = zext<?>(v9727)
   t75 = zext<?>(v9842)
   t76 = zext<?>(v9881)
   t77 = (v10136 ^ v9983)
   t78 = (v10362 ^ v9983)
   t79 = zext<?>(v11529)
   t80 = zext<?>(v11606)
   t81 = zext<?>(v11683)
   t82 = zext<?>(v11722)
   t83 = zext<?>(v11989)
   t84 = (v12399 ^ v12245)
   t85 = (v12432 ^ v12245)
   t86 = (v12452 ^ v12245)
   t87 = (v12483 ^ v12245)
   t88 = (v12712 * v12710)
   t89 = (v12718 >> 0x20)
   t90 = (v12727 >> 0x3c)
   t91 = (v12720 >> (zext<64>(extract<7:0>(v12729)) & 0x3f))
   t92 = (v12736 ^ v12714)
   t93 = (v12743 * v12710)
   t94 = (v12750 ^ v12708)
   t95 = (v12761 * v12754)
   t96 = -(v12763)
   t97 = (v12779 * v12754)
   t98 = -(v12781)
   t99 = (v12797 * v12754)
  t100 = -(v12799)
  t101 = (v12815 * v12754)
  t102 = -(v12817)
  t103 = (v12833 * v12754)
  t104 = (v12839 ^ v12708)
  t105 = (v12841 ^ v12835)
  t106 = (v12855 * v12754)
  t107 = (v12861 - v12857)
  t108 = extract<63:56>(v2059)
  t109 = extract<55:48>(v2059)
  t110 = extract<47:40>(v2059)
  t111 = extract<39:32>(v2059)
  t112 = extract<31:24>(v2059)
  t113 = extract<23:16>(v2059)
  t114 = extract<15:8>(v2059)
  t115 = extract<63:56>(v2050)
  t116 = extract<55:48>(v2050)
  t117 = extract<47:40>(v2050)
  t118 = extract<39:32>(v2050)
  t119 = extract<31:24>(v2050)
  t120 = extract<23:16>(v2050)
  t121 = extract<15:8>(v2050)
  t122 = extract<63:56>(v2056)
  t123 = extract<55:48>(v2056)
  t124 = extract<47:40>(v2056)
  t125 = extract<39:32>(v2056)
  t126 = extract<31:24>(v2056)
  t127 = extract<23:16>(v2056)
  t128 = extract<15:8>(v2056)
  t129 = extract<63:56>(v2048)
  t130 = extract<55:48>(v2048)
  t131 = extract<47:40>(v2048)
  t132 = extract<39:32>(v2048)
  t133 = extract<31:24>(v2048)
  t134 = extract<23:16>(v2048)
  t135 = extract<15:8>(v2048)
  t136 = extract<63:56>(v2049)
  t137 = extract<55:48>(v2049)
  t138 = extract<47:40>(v2049)
  t139 = extract<39:32>(v2049)
  t140 = extract<31:24>(v2049)
  t141 = extract<23:16>(v2049)
  t142 = extract<15:8>(v2049)
  t143 = extract<63:56>(v2055)
  t144 = extract<55:48>(v2055)
  t145 = extract<47:40>(v2055)
  t146 = extract<39:32>(v2055)
  t147 = extract<31:24>(v2055)
  t148 = extract<23:16>(v2055)
  t149 = extract<15:8>(v2055)
  t150 = extract<63:56>(v2054)
  t151 = extract<55:48>(v2054)
  t152 = extract<47:40>(v2054)
  t153 = extract<39:32>(v2054)
  t154 = extract<31:24>(v2054)
  t155 = extract<23:16>(v2054)
  t156 = extract<15:8>(v2054)
  t157 = extract<63:56>(v2051)
  t158 = extract<55:48>(v2051)
  t159 = extract<47:40>(v2051)
  t160 = extract<39:32>(v2051)
  t161 = extract<31:24>(v2051)
  t162 = extract<23:16>(v2051)
  t163 = extract<15:8>(v2051)
  t164 = extract<63:56>(v2247)
  t165 = extract<55:48>(v2247)
  t166 = extract<47:40>(v2247)
  t167 = extract<39:32>(v2247)
  t168 = extract<31:24>(v2247)
  t169 = extract<23:16>(v2247)
  t170 = extract<15:8>(v2247)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2053)
  t179 = extract<55:48>(v2053)
  t180 = extract<47:40>(v2053)
  t181 = extract<39:32>(v2053)
  t182 = extract<31:24>(v2053)
  t183 = extract<23:16>(v2053)
  t184 = extract<15:8>(v2053)
  t185 = extract<63:56>(v2057)
  t186 = extract<55:48>(v2057)
  t187 = extract<47:40>(v2057)
  t188 = extract<39:32>(v2057)
  t189 = extract<31:24>(v2057)
  t190 = extract<23:16>(v2057)
  t191 = extract<15:8>(v2057)
  t192 = extract<63:56>(v2805)
  t193 = extract<55:48>(v2805)
  t194 = extract<47:40>(v2805)
  t195 = extract<39:32>(v2805)
  t196 = extract<31:24>(v2805)
  t197 = extract<23:16>(v2805)
  t198 = extract<15:8>(v2805)
  t199 = extract<63:56>(v2818)
  t200 = extract<55:48>(v2818)
  t201 = extract<47:40>(v2818)
  t202 = extract<39:32>(v2818)
  t203 = extract<31:24>(v2818)
  t204 = extract<23:16>(v2818)
  t205 = extract<15:8>(v2818)
  t206 = extract<63:56>(v2844)
  t207 = extract<55:48>(v2844)
  t208 = extract<47:40>(v2844)
  t209 = extract<39:32>(v2844)
  t210 = extract<31:24>(v2844)
  t211 = extract<23:16>(v2844)
  t212 = extract<15:8>(v2844)
  t213 = extract<63:56>(v2857)
  t214 = extract<55:48>(v2857)
  t215 = extract<47:40>(v2857)
  t216 = extract<39:32>(v2857)
  t217 = extract<31:24>(v2857)
  t218 = extract<23:16>(v2857)
  t219 = extract<15:8>(v2857)
  t220 = extract<63:56>(v2923)
  t221 = extract<55:48>(v2923)
  t222 = extract<47:40>(v2923)
  t223 = extract<39:32>(v2923)
  t224 = extract<31:24>(v2923)
  t225 = extract<23:16>(v2923)
  t226 = extract<15:8>(v2923)
  t227 = extract<63:56>(v2936)
  t228 = extract<55:48>(v2936)
  t229 = extract<47:40>(v2936)
  t230 = extract<39:32>(v2936)
  t231 = extract<31:24>(v2936)
  t232 = extract<23:16>(v2936)
  t233 = extract<15:8>(v2936)
  t234 = extract<63:56>(v2951)
  t235 = extract<55:48>(v2951)
  t236 = extract<47:40>(v2951)
  t237 = extract<39:32>(v2951)
  t238 = extract<31:24>(v2951)
  t239 = extract<23:16>(v2951)
  t240 = extract<15:8>(v2951)
  t241 = extract<63:56>(v2964)
  t242 = extract<55:48>(v2964)
  t243 = extract<47:40>(v2964)
  t244 = extract<39:32>(v2964)
  t245 = extract<31:24>(v2964)
  t246 = extract<23:16>(v2964)
  t247 = extract<15:8>(v2964)
  t248 = extract<63:56>(v2990)
  t249 = extract<55:48>(v2990)
  t250 = extract<47:40>(v2990)
  t251 = extract<39:32>(v2990)
  t252 = extract<31:24>(v2990)
  t253 = extract<23:16>(v2990)
  t254 = extract<15:8>(v2990)
  t255 = extract<63:56>(v3003)
  t256 = extract<55:48>(v3003)
  t257 = extract<47:40>(v3003)
  t258 = extract<39:32>(v3003)
  t259 = extract<31:24>(v3003)
  t260 = extract<23:16>(v3003)
  t261 = extract<15:8>(v3003)
  t262 = extract<63:56>(v3042)
  t263 = extract<55:48>(v3042)
  t264 = extract<47:40>(v3042)
  t265 = extract<39:32>(v3042)
  t266 = extract<31:24>(v3042)
  t267 = extract<23:16>(v3042)
  t268 = extract<15:8>(v3042)
  t269 = (v5331 - v5338)
  t270 = ((v5346 == 0) ? 0x1 : 0x0)
  t271 = (v5405 - v5412)
  t272 = ((v5420 == 0) ? 0x1 : 0x0)
  t273 = extract<31:0>(v5422)
  t274 = (v5479 - v5496)
  t275 = ((v5504 == 0) ? 0x1 : 0x0)
  t276 = ((((v5420 == 0) ? 0x1 : 0x0) | ((v5346 == 0) ? 0x1 : 0x0)) | ((v5504 == 0) ? 0x1 : 0x0))
  t277 = zext<?>(v5720)
  t278 = extract<63:56>(v6607)
  t279 = extract<55:48>(v6607)
  t280 = extract<47:40>(v6607)
  t281 = extract<39:32>(v6607)
  t282 = extract<31:24>(v6607)
  t283 = extract<23:16>(v6607)
  t284 = extract<15:8>(v6607)
  t285 = extract<63:56>(v6685)
  t286 = extract<55:48>(v6685)
  t287 = extract<47:40>(v6685)
  t288 = extract<39:32>(v6685)
  t289 = extract<31:24>(v6685)
  t290 = extract<23:16>(v6685)
  t291 = extract<15:8>(v6685)
  t292 = extract<63:56>(v6814)
  t293 = extract<55:48>(v6814)
  t294 = extract<47:40>(v6814)
  t295 = extract<39:32>(v6814)
  t296 = extract<31:24>(v6814)
  t297 = extract<23:16>(v6814)
  t298 = extract<15:8>(v6814)
  t299 = extract<63:56>(v6940)
  t300 = extract<55:48>(v6940)
  t301 = extract<47:40>(v6940)
  t302 = extract<39:32>(v6940)
  t303 = extract<31:24>(v6940)
  t304 = extract<23:16>(v6940)
  t305 = extract<15:8>(v6940)
  t306 = extract<63:56>(v7027)
  t307 = extract<55:48>(v7027)
  t308 = extract<47:40>(v7027)
  t309 = extract<39:32>(v7027)
  t310 = extract<31:24>(v7027)
  t311 = extract<23:16>(v7027)
  t312 = extract<15:8>(v7027)
  t313 = extract<63:56>(v7127)
  t314 = extract<55:48>(v7127)
  t315 = extract<47:40>(v7127)
  t316 = extract<39:32>(v7127)
  t317 = extract<31:24>(v7127)
  t318 = extract<23:16>(v7127)
  t319 = extract<15:8>(v7127)
  t320 = extract<63:56>(v7158)
  t321 = extract<55:48>(v7158)
  t322 = extract<47:40>(v7158)
  t323 = extract<39:32>(v7158)
  t324 = extract<31:24>(v7158)
  t325 = extract<23:16>(v7158)
  t326 = extract<15:8>(v7158)
  t327 = extract<63:56>(v7245)
  t328 = extract<55:48>(v7245)
  t329 = extract<47:40>(v7245)
  t330 = extract<39:32>(v7245)
  t331 = extract<31:24>(v7245)
  t332 = extract<23:16>(v7245)
  t333 = extract<15:8>(v7245)
  t334 = extract<63:56>(v7317)
  t335 = extract<55:48>(v7317)
  t336 = extract<47:40>(v7317)
  t337 = extract<39:32>(v7317)
  t338 = extract<31:24>(v7317)
  t339 = extract<23:16>(v7317)
  t340 = extract<15:8>(v7317)
  t341 = extract<63:56>(v7352)
  t342 = extract<55:48>(v7352)
  t343 = extract<47:40>(v7352)
  t344 = extract<39:32>(v7352)
  t345 = extract<31:24>(v7352)
  t346 = extract<23:16>(v7352)
  t347 = extract<15:8>(v7352)
  t348 = extract<31:0>(v7299)
  t349 = extract<63:56>(v7535)
  t350 = extract<55:48>(v7535)
  t351 = extract<47:40>(v7535)
  t352 = extract<39:32>(v7535)
  t353 = extract<31:24>(v7535)
  t354 = extract<23:16>(v7535)
  t355 = extract<15:8>(v7535)
  t356 = extract<63:56>(v7570)
  t357 = extract<55:48>(v7570)
  t358 = extract<47:40>(v7570)
  t359 = extract<39:32>(v7570)
  t360 = extract<31:24>(v7570)
  t361 = extract<23:16>(v7570)
  t362 = extract<15:8>(v7570)
  t363 = extract<63:56>(v8217)
  t364 = extract<55:48>(v8217)
  t365 = extract<47:40>(v8217)
  t366 = extract<39:32>(v8217)
  t367 = extract<31:24>(v8217)
  t368 = extract<23:16>(v8217)
  t369 = extract<15:8>(v8217)
  t370 = extract<63:56>(v8271)
  t371 = extract<55:48>(v8271)
  t372 = extract<47:40>(v8271)
  t373 = extract<39:32>(v8271)
  t374 = extract<31:24>(v8271)
  t375 = extract<23:16>(v8271)
  t376 = extract<15:8>(v8271)
  t377 = extract<63:56>(v8223)
  t378 = extract<55:48>(v8223)
  t379 = extract<47:40>(v8223)
  t380 = extract<39:32>(v8223)
  t381 = extract<31:24>(v8223)
  t382 = extract<23:16>(v8223)
  t383 = extract<15:8>(v8223)
  t384 = extract<63:56>(v8359)
  t385 = extract<55:48>(v8359)
  t386 = extract<47:40>(v8359)
  t387 = extract<39:32>(v8359)
  t388 = extract<31:24>(v8359)
  t389 = extract<23:16>(v8359)
  t390 = extract<15:8>(v8359)
  t391 = extract<63:56>(v8251)
  t392 = extract<55:48>(v8251)
  t393 = extract<47:40>(v8251)
  t394 = extract<39:32>(v8251)
  t395 = extract<31:24>(v8251)
  t396 = extract<23:16>(v8251)
  t397 = extract<15:8>(v8251)
  t398 = extract<63:56>(v8231)
  t399 = extract<55:48>(v8231)
  t400 = extract<47:40>(v8231)
  t401 = extract<39:32>(v8231)
  t402 = extract<31:24>(v8231)
  t403 = extract<23:16>(v8231)
  t404 = extract<15:8>(v8231)
  t405 = extract<63:56>(v8233)
  t406 = extract<55:48>(v8233)
  t407 = extract<47:40>(v8233)
  t408 = extract<39:32>(v8233)
  t409 = extract<31:24>(v8233)
  t410 = extract<23:16>(v8233)
  t411 = extract<15:8>(v8233)
  t412 = extract<63:56>(v8239)
  t413 = extract<55:48>(v8239)
  t414 = extract<47:40>(v8239)
  t415 = extract<39:32>(v8239)
  t416 = extract<31:24>(v8239)
  t417 = extract<23:16>(v8239)
  t418 = extract<15:8>(v8239)
  t419 = extract<63:56>(v8243)
  t420 = extract<55:48>(v8243)
  t421 = extract<47:40>(v8243)
  t422 = extract<39:32>(v8243)
  t423 = extract<31:24>(v8243)
  t424 = extract<23:16>(v8243)
  t425 = extract<15:8>(v8243)
  t426 = extract<63:56>(v8486)
  t427 = extract<55:48>(v8486)
  t428 = extract<47:40>(v8486)
  t429 = extract<39:32>(v8486)
  t430 = extract<31:24>(v8486)
  t431 = extract<23:16>(v8486)
  t432 = extract<15:8>(v8486)
  t433 = extract<63:56>(v8245)
  t434 = extract<55:48>(v8245)
  t435 = extract<47:40>(v8245)
  t436 = extract<39:32>(v8245)
  t437 = extract<31:24>(v8245)
  t438 = extract<23:16>(v8245)
  t439 = extract<15:8>(v8245)
  t440 = extract<63:56>(v8483)
  t441 = extract<55:48>(v8483)
  t442 = extract<47:40>(v8483)
  t443 = extract<39:32>(v8483)
  t444 = extract<31:24>(v8483)
  t445 = extract<23:16>(v8483)
  t446 = extract<15:8>(v8483)
  t447 = extract<63:56>(v8259)
  t448 = extract<55:48>(v8259)
  t449 = extract<47:40>(v8259)
  t450 = extract<39:32>(v8259)
  t451 = extract<31:24>(v8259)
  t452 = extract<23:16>(v8259)
  t453 = extract<15:8>(v8259)
  t454 = extract<63:56>(v8263)
  t455 = extract<55:48>(v8263)
  t456 = extract<47:40>(v8263)
  t457 = extract<39:32>(v8263)
  t458 = extract<31:24>(v8263)
  t459 = extract<23:16>(v8263)
  t460 = extract<15:8>(v8263)
  t461 = extract<63:56>(v8647)
  t462 = extract<55:48>(v8647)
  t463 = extract<47:40>(v8647)
  t464 = extract<39:32>(v8647)
  t465 = extract<31:24>(v8647)
  t466 = extract<23:16>(v8647)
  t467 = extract<15:8>(v8647)
  t468 = extract<63:56>(v8273)
  t469 = extract<55:48>(v8273)
  t470 = extract<47:40>(v8273)
  t471 = extract<39:32>(v8273)
  t472 = extract<31:24>(v8273)
  t473 = extract<23:16>(v8273)
  t474 = extract<15:8>(v8273)
  t475 = concat(v8349, v8350, v8351, v8352, v8353, v8354, v8355, v8356, v8311, v8312, v8313, v8314, v8315, v8316, v8317, v8318)
  t476 = concat(v8420, v8421, v8422, v8423, v8424, v8425, v8426, v8427, v8401, v8402, v8403, v8404, v8405, v8406, v8407, v8408)
  t477 = concat(v8541, v8542, v8543, v8544, v8545, v8546, v8547, v8548, v8530, v8531, v8532, v8533, v8534, v8535, v8536, v8537)
  t478 = concat(v8582, v8583, v8584, v8585, v8586, v8587, v8588, v8589, v8563, v8564, v8565, v8566, v8567, v8568, v8569, v8570)
  t479 = concat(v8637, v8638, v8639, v8640, v8641, v8642, v8643, v8644, v8612, v8613, v8614, v8615, v8616, v8617, v8618, v8619)
  t480 = concat(v8670, v8671, v8672, v8673, v8674, v8675, v8676, v8677, v8651, v8652, v8653, v8654, v8655, v8656, v8657, v8658)
  t481 = concat(v8700, v8701, v8702, v8703, v8704, v8705, v8706, v8707, v8681, v8682, v8683, v8684, v8685, v8686, v8687, v8688)
  t482 = concat(v8760, v8761, v8762, v8763, v8764, v8765, v8766, v8767, v8741, v8742, v8743, v8744, v8745, v8746, v8747, v8748)
  t483 = concat(v8809, v8810, v8811, v8812, v8813, v8814, v8815, v8816, v8790, v8791, v8792, v8793, v8794, v8795, v8796, v8797)
  t484 = concat(v8858, v8859, v8860, v8861, v8862, v8863, v8864, v8865, v8839, v8840, v8841, v8842, v8843, v8844, v8845, v8846)
  t485 = concat(v8888, v8889, v8890, v8891, v8892, v8893, v8894, v8895, v8869, v8870, v8871, v8872, v8873, v8874, v8875, v8876)
  t486 = extract<63:56>(v10001)
  t487 = extract<55:48>(v10001)
  t488 = extract<47:40>(v10001)
  t489 = extract<39:32>(v10001)
  t490 = extract<31:24>(v10001)
  t491 = extract<23:16>(v10001)
  t492 = extract<15:8>(v10001)
  t493 = extract<63:56>(v9985)
  t494 = extract<55:48>(v9985)
  t495 = extract<47:40>(v9985)
  t496 = extract<39:32>(v9985)
  t497 = extract<31:24>(v9985)
  t498 = extract<23:16>(v9985)
  t499 = extract<15:8>(v9985)
  t500 = extract<63:56>(v9987)
  t501 = extract<55:48>(v9987)
  t502 = extract<47:40>(v9987)
  t503 = extract<39:32>(v9987)
  t504 = extract<31:24>(v9987)
  t505 = extract<23:16>(v9987)
  t506 = extract<15:8>(v9987)
  t507 = extract<63:56>(v9997)
  t508 = extract<55:48>(v9997)
  t509 = extract<47:40>(v9997)
  t510 = extract<39:32>(v9997)
  t511 = extract<31:24>(v9997)
  t512 = extract<23:16>(v9997)
  t513 = extract<15:8>(v9997)
  t514 = extract<63:56>(v9995)
  t515 = extract<55:48>(v9995)
  t516 = extract<47:40>(v9995)
  t517 = extract<39:32>(v9995)
  t518 = extract<31:24>(v9995)
  t519 = extract<23:16>(v9995)
  t520 = extract<15:8>(v9995)
  t521 = extract<63:56>(v9977)
  t522 = extract<55:48>(v9977)
  t523 = extract<47:40>(v9977)
  t524 = extract<39:32>(v9977)
  t525 = extract<31:24>(v9977)
  t526 = extract<23:16>(v9977)
  t527 = extract<15:8>(v9977)
  t528 = extract<63:56>(v9991)
  t529 = extract<55:48>(v9991)
  t530 = extract<47:40>(v9991)
  t531 = extract<39:32>(v9991)
  t532 = extract<31:24>(v9991)
  t533 = extract<23:16>(v9991)
  t534 = extract<15:8>(v9991)
  t535 = extract<63:56>(v9981)
  t536 = extract<55:48>(v9981)
  t537 = extract<47:40>(v9981)
  t538 = extract<39:32>(v9981)
  t539 = extract<31:24>(v9981)
  t540 = extract<23:16>(v9981)
  t541 = extract<15:8>(v9981)
  t542 = extract<63:56>(v10163)
  t543 = extract<55:48>(v10163)
  t544 = extract<47:40>(v10163)
  t545 = extract<39:32>(v10163)
  t546 = extract<31:24>(v10163)
  t547 = extract<23:16>(v10163)
  t548 = extract<15:8>(v10163)
  t549 = extract<63:56>(v10176)
  t550 = extract<55:48>(v10176)
  t551 = extract<47:40>(v10176)
  t552 = extract<39:32>(v10176)
  t553 = extract<31:24>(v10176)
  t554 = extract<23:16>(v10176)
  t555 = extract<15:8>(v10176)
  t556 = extract<63:56>(v9983)
  t557 = extract<55:48>(v9983)
  t558 = extract<47:40>(v9983)
  t559 = extract<39:32>(v9983)
  t560 = extract<31:24>(v9983)
  t561 = extract<23:16>(v9983)
  t562 = extract<15:8>(v9983)
  t563 = extract<63:56>(v10211)
  t564 = extract<55:48>(v10211)
  t565 = extract<47:40>(v10211)
  t566 = extract<39:32>(v10211)
  t567 = extract<31:24>(v10211)
  t568 = extract<23:16>(v10211)
  t569 = extract<15:8>(v10211)
  t570 = extract<63:56>(v10364)
  t571 = extract<55:48>(v10364)
  t572 = extract<47:40>(v10364)
  t573 = extract<39:32>(v10364)
  t574 = extract<31:24>(v10364)
  t575 = extract<23:16>(v10364)
  t576 = extract<15:8>(v10364)
  t577 = extract<63:56>(v10499)
  t578 = extract<55:48>(v10499)
  t579 = extract<47:40>(v10499)
  t580 = extract<39:32>(v10499)
  t581 = extract<31:24>(v10499)
  t582 = extract<23:16>(v10499)
  t583 = extract<15:8>(v10499)
  t584 = extract<63:56>(v10505)
  t585 = extract<55:48>(v10505)
  t586 = extract<47:40>(v10505)
  t587 = extract<39:32>(v10505)
  t588 = extract<31:24>(v10505)
  t589 = extract<23:16>(v10505)
  t590 = extract<15:8>(v10505)
  t591 = extract<63:56>(v10509)
  t592 = extract<55:48>(v10509)
  t593 = extract<47:40>(v10509)
  t594 = extract<39:32>(v10509)
  t595 = extract<31:24>(v10509)
  t596 = extract<23:16>(v10509)
  t597 = extract<15:8>(v10509)
  t598 = extract<63:56>(v10511)
  t599 = extract<55:48>(v10511)
  t600 = extract<47:40>(v10511)
  t601 = extract<39:32>(v10511)
  t602 = extract<31:24>(v10511)
  t603 = extract<23:16>(v10511)
  t604 = extract<15:8>(v10511)
  t605 = extract<63:56>(v10529)
  t606 = extract<55:48>(v10529)
  t607 = extract<47:40>(v10529)
  t608 = extract<39:32>(v10529)
  t609 = extract<31:24>(v10529)
  t610 = extract<23:16>(v10529)
  t611 = extract<15:8>(v10529)
  t612 = concat(v10807, v10808, v10809, v10810, v10811, v10812, v10813, v10814, v10796, v10797, v10798, v10799, v10800, v10801, v10802, v10803)
  t613 = concat(v10848, v10849, v10850, v10851, v10852, v10853, v10854, v10855, v10829, v10830, v10831, v10832, v10833, v10834, v10835, v10836)
  t614 = concat(v10903, v10904, v10905, v10906, v10907, v10908, v10909, v10910, v10878, v10879, v10880, v10881, v10882, v10883, v10884, v10885)
  t615 = concat(v10936, v10937, v10938, v10939, v10940, v10941, v10942, v10943, v10917, v10918, v10919, v10920, v10921, v10922, v10923, v10924)
  t616 = concat(v11075, v11076, v11077, v11078, v11079, v11080, v11081, v11082, v11056, v11057, v11058, v11059, v11060, v11061, v11062, v11063)
  t617 = extract<63:56>(v12247)
  t618 = extract<55:48>(v12247)
  t619 = extract<47:40>(v12247)
  t620 = extract<39:32>(v12247)
  t621 = extract<31:24>(v12247)
  t622 = extract<23:16>(v12247)
  t623 = extract<15:8>(v12247)
  t624 = extract<63:56>(v12249)
  t625 = extract<55:48>(v12249)
  t626 = extract<47:40>(v12249)
  t627 = extract<39:32>(v12249)
  t628 = extract<31:24>(v12249)
  t629 = extract<23:16>(v12249)
  t630 = extract<15:8>(v12249)
  t631 = extract<63:56>(v12259)
  t632 = extract<55:48>(v12259)
  t633 = extract<47:40>(v12259)
  t634 = extract<39:32>(v12259)
  t635 = extract<31:24>(v12259)
  t636 = extract<23:16>(v12259)
  t637 = extract<15:8>(v12259)
  t638 = extract<63:56>(v12401)
  t639 = extract<55:48>(v12401)
  t640 = extract<47:40>(v12401)
  t641 = extract<39:32>(v12401)
  t642 = extract<31:24>(v12401)
  t643 = extract<23:16>(v12401)
  t644 = extract<15:8>(v12401)
  t645 = extract<63:56>(v12434)
  t646 = extract<55:48>(v12434)
  t647 = extract<47:40>(v12434)
  t648 = extract<39:32>(v12434)
  t649 = extract<31:24>(v12434)
  t650 = extract<23:16>(v12434)
  t651 = extract<15:8>(v12434)
  t652 = extract<63:56>(v12454)
  t653 = extract<55:48>(v12454)
  t654 = extract<47:40>(v12454)
  t655 = extract<39:32>(v12454)
  t656 = extract<31:24>(v12454)
  t657 = extract<23:16>(v12454)
  t658 = extract<15:8>(v12454)
  t659 = extract<63:56>(v12485)
  t660 = extract<55:48>(v12485)
  t661 = extract<47:40>(v12485)
  t662 = extract<39:32>(v12485)
  t663 = extract<31:24>(v12485)
  t664 = extract<23:16>(v12485)
  t665 = extract<15:8>(v12485)
  t666 = extract<63:56>(v12570)
  t667 = extract<55:48>(v12570)
  t668 = extract<47:40>(v12570)
  t669 = extract<39:32>(v12570)
  t670 = extract<31:24>(v12570)
  t671 = extract<23:16>(v12570)
  t672 = extract<15:8>(v12570)
  t673 = extract<63:56>(v12574)
  t674 = extract<55:48>(v12574)
  t675 = extract<47:40>(v12574)
  t676 = extract<39:32>(v12574)
  t677 = extract<31:24>(v12574)
  t678 = extract<23:16>(v12574)
  t679 = extract<15:8>(v12574)
  t680 = extract<63:56>(v12584)
  t681 = extract<55:48>(v12584)
  t682 = extract<47:40>(v12584)
  t683 = extract<39:32>(v12584)
  t684 = extract<31:24>(v12584)
  t685 = extract<23:16>(v12584)
  t686 = extract<15:8>(v12584)
  t687 = extract<63:56>(v12582)
  t688 = extract<55:48>(v12582)
  t689 = extract<47:40>(v12582)
  t690 = extract<39:32>(v12582)
  t691 = extract<31:24>(v12582)
  t692 = extract<23:16>(v12582)
  t693 = extract<15:8>(v12582)
  t694 = extract<7:0>(v12857)
  t695 = (0x2 * extract<7:0>(v12857))
  t696 = (0x3 * extract<7:0>(v12857))
  t697 = (0x4 * extract<7:0>(v12857))
  t698 = (0x5 * extract<7:0>(v12857))
  t699 = (0x6 * extract<7:0>(v12857))
  t700 = (0x7 * extract<7:0>(v12857))
  t701 = (0x8 * extract<7:0>(v12857))
  t702 = (0x9 * extract<7:0>(v12857))
  t703 = (0xa * extract<7:0>(v12857))
  t704 = (0xb * extract<7:0>(v12857))
  t705 = (0xc * extract<7:0>(v12857))
  t706 = (0xd * extract<7:0>(v12857))
  t707 = (0xe * extract<7:0>(v12857))
  t708 = (0xf * extract<7:0>(v12857))
  t709 = (0x10 * extract<7:0>(v12857))
  t710 = (0x11 * extract<7:0>(v12857))
  t711 = (0x12 * extract<7:0>(v12857))
  t712 = (0x13 * extract<7:0>(v12857))
  t713 = (0x14 * extract<7:0>(v12857))
  t714 = (0x15 * extract<7:0>(v12857))
  t715 = (0x16 * extract<7:0>(v12857))
  t716 = (0x17 * extract<7:0>(v12857))
  t717 = (0x18 * extract<7:0>(v12857))
  t718 = (0x19 * extract<7:0>(v12857))
  t719 = (0x1a * extract<7:0>(v12857))
  t720 = (0x1b * extract<7:0>(v12857))
  t721 = (0x1c * extract<7:0>(v12857))
  t722 = (0x1d * extract<7:0>(v12857))
  t723 = (0x1e * extract<7:0>(v12857))
  t724 = (0x1f * extract<7:0>(v12857))
  t725 = (0x20 * extract<7:0>(v12857))
  t726 = (0x21 * extract<7:0>(v12857))
  t727 = (0x22 * extract<7:0>(v12857))
  t728 = (0x23 * extract<7:0>(v12857))
  t729 = (0x24 * extract<7:0>(v12857))
  t730 = (0x25 * extract<7:0>(v12857))
  t731 = (0x26 * extract<7:0>(v12857))
  t732 = (0x27 * extract<7:0>(v12857))
  t733 = (0x28 * extract<7:0>(v12857))
  t734 = (0x29 * extract<7:0>(v12857))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815bb0b0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e96aee: mov rbp, rsp
    rbp = v2770;

    // 0x180e96af8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e96b00: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180e96b09: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e96b15: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180e96b21: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180e96b2d: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180e96b3c: mov r14, qword ptr [r12 + 0x170]
    r14 = v2411;

    // 0x180e96b44: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x180e96b76: sub rax, r14
    rax = v2907;

    // 0x180e96b7d: mov r15, rcx
    r15 = v2905;

    // 0x180e96b80: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180e96b8f: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180e96b9e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180e96ba6: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180e96bb5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180e96bd3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x180e96be2: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180e96c0c: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180e96c3d: mov rax, r14
    rax = v2870;

    // 0x180e96c58: or r10, rsi
    r10 = v3092;

    // 0x180e96c5d: mov rsi, r14
    rsi = v2870;

    // 0x180e96c82: or r10, r11
    r10 = v3196;

    // 0x180e96c8c: mov r11, rdi
    r11 = v3210;

    // 0x180e96cb2: or r10, r9
    r10 = v3239;

    // 0x180e96cce: or r10, r8
    r10 = v3314;

    // 0x180e96cd1: mov r8, rdi
    r8 = v3210;

    // 0x180e96cf1: mov r9, rax
    r9 = v3379;

    // 0x180e96cf8: or r8, r9
    r8 = v3355;

    // 0x180e96d14: or r8, r9
    r8 = v3434;

    // 0x180e96d17: mov rax, rdi
    rax = v3210;

    // 0x180e96d44: mov rdx, rdi
    rdx = v3500;

    // 0x180e96d5b: mov r10, r15
    r10 = v2921;

    // 0x180e96d65: add rax, rsi
    rax = v3545;

    // 0x180e96d76: mov r11, r14
    r11 = v2870;

    // 0x180e96d86: mov rax, rdi
    rax = v3500;

    // 0x180e96dba: imul rsi, rax
    rsi = v3597;

    // 0x180e96de0: mov rdx, rdi
    rdx = v3500;

    // 0x180e96df3: imul rsi, rax
    rsi = v3691;

    // 0x180e96e0e: mov rdx, rdi
    rdx = v3500;

    // 0x180e96e21: imul rsi, rax
    rsi = v3751;

    // 0x180e96e3c: mov rdx, rdi
    rdx = v3500;

    // 0x180e96e4f: imul rsi, rax
    rsi = v3811;

    // 0x180e96e6a: mov rdx, rdi
    rdx = v3500;

    // 0x180e96e7d: imul rsi, rax
    rsi = v3871;

    // 0x180e96e94: mov rdx, rdi
    rdx = v3500;

    // 0x180e96ea7: imul rsi, rax
    rsi = v3920;

    // 0x180e96ebe: mov rdx, rdi
    rdx = v3500;

    // 0x180e96ed1: imul rsi, rax
    rsi = v3969;

    // 0x180e96ef8: imul rsi, rax
    rsi = v4016;

    // 0x180e96f3d: sub rax, rsi
    rax = v4090;

    // 0x180e96f58: add r12, rsi
    r12 = v4098;

    // 0x180e96f8c: mov r8, r11
    r8 = v3574;

    // 0x180e96f8f: mov rdi, r11
    rdi = v3574;

    // 0x180e96f92: xor rdi, r10
    rdi = v4187;

    // 0x180e96f99: mov rcx, rdi
    rcx = v4200;

    // 0x180e96fa0: mov r11, rdi
    r11 = v4200;

    // 0x180e96fb4: mov rax, r8
    rax = v4189;

    // 0x180e96fb7: xor rax, rsi
    rax = v4229;

    // 0x180e96fbe: mov rcx, rax
    rcx = v4240;

    // 0x180e96fc5: mov rdx, rax
    rdx = v4240;

    // 0x180e96fe7: mov rdi, r8
    rdi = v4189;

    // 0x180e96fea: xor rdi, rax
    rdi = v4291;

    // 0x180e96ff1: mov rcx, rdi
    rcx = v4302;

    // 0x180e96ff8: mov rsi, rdi
    rsi = v4302;

    // 0x180e97016: mov rdi, r8
    rdi = v4189;

    // 0x180e97020: xor rdi, rax
    rdi = v4349;

    // 0x180e97027: mov rcx, rdi
    rcx = v4371;

    // 0x180e9702e: mov r10, rdi
    r10 = v4371;

    // 0x180e9705c: lea rsi, [r12 + rbp]
    rsi = v2782;

    // 0x180e97073: mov rsi, r11
    rsi = v4276;

    // 0x180e970a0: xor r8, rsi
    r8 = v4515;

    // 0x180e970a7: mov rcx, r8
    rcx = v4524;

    // 0x180e970ae: mov r10, r8
    r10 = v4524;

    // 0x180e970db: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3711;

    // 0x180e970f4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3771;

    // 0x180e9710d: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3831;

    // 0x180e9716c: mov r8, rcx
    r8 = v4688;

    // 0x180e97179: mov rsi, rax
    rsi = v4686;

    // 0x180e9717c: mov r9, rax
    r9 = v4686;

    // 0x180e9717f: xor rsi, rdx
    rsi = v4692;

    // 0x180e97186: mov rcx, rsi
    rcx = v4705;

    // 0x180e9718d: mov rax, rsi
    rax = v4705;

    // 0x180e971af: mov rdi, r9
    rdi = v4696;

    // 0x180e971b2: xor rdi, rsi
    rdi = v4763;

    // 0x180e971b9: mov rcx, rdi
    rcx = v4774;

    // 0x180e971c0: mov rdx, rdi
    rdx = v4774;

    // 0x180e971e1: mov r10, rcx
    r10 = v4823;

    // 0x180e971f5: mov rsi, r9
    rsi = v4696;

    // 0x180e971f8: xor rsi, rax
    rsi = v4843;

    // 0x180e971ff: mov rcx, rsi
    rcx = v4854;

    // 0x180e97206: mov rdi, rsi
    rdi = v4854;

    // 0x180e97227: mov rsi, rax
    rsi = v4903;

    // 0x180e9723e: mov r13, rbx
    r13 = v2872;

    // 0x180e97245: mov r14, qword ptr [rbp - 0x28]
    r14 = v2921;

    // 0x180e9725a: sub rax, r11
    rax = v4975;

    // 0x180e97261: mov rcx, r10
    rcx = v4830;

    // 0x180e97274: mov rdi, r9
    rdi = v4696;

    // 0x180e9727e: xor rdi, rsi
    rdi = v5000;

    // 0x180e97285: mov rcx, rdi
    rcx = v5022;

    // 0x180e9728c: mov r8, rdi
    r8 = v5022;

    // 0x180e9729d: mov rdi, r14
    rdi = v4955;

    // 0x180e972c9: mov r10, rsi
    r10 = v5104;

    // 0x180e972da: mov rdi, r9
    rdi = v4696;

    // 0x180e972dd: xor rdi, rsi
    rdi = v5124;

    // 0x180e972e4: mov rcx, rdi
    rcx = v5135;

    // 0x180e972eb: mov r8, rdi
    r8 = v5135;

    // 0x180e97306: add rax, r11
    rax = v4923;

    // 0x180e97309: mov rcx, r8
    rcx = v5175;

    // 0x180e9730c: sub rcx, rax
    rcx = v5201;

    // 0x180e97326: mov r9, qword ptr [rbp - 0x68]
    r9 = v2805;

    // 0x180e9732a: mov rdi, r9
    rdi = v5223;

    // 0x180e9732d: xor rdi, rdx
    rdi = t1;

    // 0x180e97330: imul rdi, rdx
    rdi = t2;

    // 0x180e97334: mov rcx, rdi
    rcx = v5234;

    // 0x180e97337: shr rcx, 0x3c
    rcx = t3;

    // 0x180e9733b: mov rsi, rdi
    rsi = v5234;

    // 0x180e9733e: shr rsi, 0x20
    rsi = t4;

    // 0x180e97342: shr rsi, cl
    rsi = t5;

    // 0x180e97345: xor rsi, rdi
    rsi = t6;

    // 0x180e97352: mov r8, r9
    r8 = v5223;

    // 0x180e97355: mov r11, r9
    r11 = v5223;

    // 0x180e97358: xor r8, rdi
    r8 = t7;

    // 0x180e9735b: imul r8, rdi
    r8 = t8;

    // 0x180e9735f: mov rcx, r8
    rcx = v5283;

    // 0x180e97362: shr rcx, 0x3c
    rcx = t9;

    // 0x180e97366: mov r9, r8
    r9 = v5283;

    // 0x180e97369: shr r9, 0x20
    r9 = t10;

    // 0x180e9736d: shr r9, cl
    r9 = t11;

    // 0x180e97370: imul rsi, rdx
    rsi = t12;

    // 0x180e97374: xor r9, r8
    r9 = t13;

    // 0x180e97377: imul r9, rdi
    r9 = t14;

    // 0x180e9737f: xor r9, rsi
    r9 = t15;

    // 0x180e9738f: setne bl
    rbx = t16;

    // 0x180e9739f: mov rdi, r11
    rdi = v5274;

    // 0x180e973a2: xor rdi, rdx
    rdi = t17;

    // 0x180e973a5: imul rdi, rdx
    rdi = t18;

    // 0x180e973a9: mov rcx, rdi
    rcx = v5365;

    // 0x180e973ac: shr rcx, 0x3c
    rcx = t19;

    // 0x180e973b0: mov r8, rdi
    r8 = v5365;

    // 0x180e973b3: shr r8, 0x20
    r8 = t20;

    // 0x180e973b7: shr r8, cl
    r8 = t21;

    // 0x180e973ba: xor r8, rdi
    r8 = t22;

    // 0x180e973bd: imul r8, rdx
    r8 = t23;

    // 0x180e973c1: xor r8, rsi
    r8 = t24;

    // 0x180e973d1: setne r9b
    r9 = t25;

    // 0x180e973e3: mov rdi, r11
    rdi = v5274;

    // 0x180e973e6: xor rdi, rdx
    rdi = t26;

    // 0x180e973e9: imul rdi, rdx
    rdi = t27;

    // 0x180e973ed: mov rcx, rdi
    rcx = v5439;

    // 0x180e973f0: shr rcx, 0x3c
    rcx = t28;

    // 0x180e973f4: mov r8, rdi
    r8 = v5439;

    // 0x180e973f7: shr r8, 0x20
    r8 = t29;

    // 0x180e973fb: shr r8, cl
    r8 = t30;

    // 0x180e973fe: xor r8, rdi
    r8 = t31;

    // 0x180e97401: imul r8, rdx
    r8 = t32;

    // 0x180e97405: xor r8, rsi
    r8 = t33;

    // 0x180e97408: mov esi, r9d
    rsi = t34;

    // 0x180e9740b: or sil, bl
    rsi = t35;

    // 0x180e9741b: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4438;

    // 0x180e97423: setne bl
    rbx = t36;

    // 0x180e97429: add r14, rax
    r14 = v5193;

    // 0x180e97436: mov rdi, rcx
    rdi = v5508;

    // 0x180e97439: mov r10, rcx
    r10 = v5508;

    // 0x180e9743c: xor rdi, rdx
    rdi = v5524;

    // 0x180e97443: mov rcx, rdi
    rcx = v5537;

    // 0x180e9744a: mov rax, rdi
    rax = v5537;

    // 0x180e97461: mov r9, r10
    r9 = v5528;

    // 0x180e97464: xor r9, r8
    r9 = v5573;

    // 0x180e9746b: mov rcx, r9
    rcx = v5584;

    // 0x180e97472: mov rdi, r9
    rdi = v5584;

    // 0x180e97494: mov r8, r10
    r8 = v5528;

    // 0x180e97497: mov r15, r10
    r15 = v5528;

    // 0x180e9749a: xor r8, rdx
    r8 = v5635;

    // 0x180e974a1: mov rcx, r8
    rcx = v5648;

    // 0x180e974a8: mov r9, r8
    r9 = v5648;

    // 0x180e974d6: or sil, bl
    rsi = t37;

    // 0x180e974d9: movzx edx, sil
    rdx = t38;

    // 0x180e974dd: mov r11, qword ptr [rbp - 0x60]
    r11 = v3622;

    // 0x180e974f2: sub r10, r14
    r10 = v5744;

    // 0x180e974f9: or rax, rcx
    rax = v5679;

    // 0x180e97509: mov r8, r15
    r8 = v5639;

    // 0x180e97513: xor r8, rsi
    r8 = v5767;

    // 0x180e9751a: mov rcx, r8
    rcx = v5789;

    // 0x180e97521: mov r9, r8
    r9 = v5789;

    // 0x180e9754a: mov rsi, rdx
    rsi = v5860;

    // 0x180e97557: mov r9, r15
    r9 = v5639;

    // 0x180e9755a: xor r9, r8
    r9 = v5864;

    // 0x180e97561: mov rcx, r9
    rcx = v5875;

    // 0x180e97568: mov rdx, r9
    rdx = v5875;

    // 0x180e9758c: mov rax, rdx
    rax = v5935;

    // 0x180e9758f: sub rax, r14
    rax = v5953;

    // 0x180e97592: sub rax, r10
    rax = v5955;

    // 0x180e9759f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3055;

    // 0x180e975a3: mov r11, rdx
    r11 = v5973;

    // 0x180e975a6: xor r11, rdi
    r11 = v5971;

    // 0x180e975ad: mov rcx, r11
    rcx = v5984;

    // 0x180e975b4: mov r8, r11
    r8 = v5984;

    // 0x180e975dc: mov rdi, rdx
    rdi = v5973;

    // 0x180e975df: xor rdi, rax
    rdi = v6034;

    // 0x180e975e6: mov rcx, rdi
    rcx = v6045;

    // 0x180e975ed: mov r11, rdi
    r11 = v6045;

    // 0x180e97618: mov r8, rdx
    r8 = v5973;

    // 0x180e9761b: xor r8, rax
    r8 = v6101;

    // 0x180e97622: mov rcx, r8
    rcx = v6112;

    // 0x180e97629: mov rbx, r8
    rbx = v6112;

    // 0x180e97651: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4174;

    // 0x180e9765c: add r8, r14
    r8 = v5516;

    // 0x180e97669: sub rax, r8
    rax = v6193;

    // 0x180e97687: mov r12, rdx
    r12 = v5973;

    // 0x180e9768a: xor r12, rdi
    r12 = v6229;

    // 0x180e97691: mov rcx, r12
    rcx = v6240;

    // 0x180e97698: mov r13, r12
    r13 = v6240;

    // 0x180e976cd: xor rdx, r12
    rdx = v6313;

    // 0x180e976d4: mov rcx, rdx
    rcx = v6322;

    // 0x180e976d7: mov rdi, rdx
    rdi = v6322;

    // 0x180e976f6: mov rcx, rdx
    rcx = v6362;

    // 0x180e976f9: sub rcx, r14
    rcx = v6380;

    // 0x180e976fc: sub rcx, r10
    rcx = v6382;

    // 0x180e976ff: sub rcx, r9
    rcx = v6390;

    // 0x180e97702: sub rcx, rax
    rcx = v6398;

    // 0x180e97715: mov r13, r15
    r13 = v6311;

    // 0x180e9771b: add r8, qword ptr [rbp - 0x48]
    r8 = v2792;

    // 0x180e9771f: add r8, rax
    r8 = v6435;

    // 0x180e97737: add r8, rdx
    r8 = v6468;

    // 0x180e9773a: mov r11, r8
    r11 = v6476;

    // 0x180e97744: mov rax, qword ptr [rbp - 0xa0]
    rax = v5080;

    // 0x180e97752: mov r9, qword ptr [rbp - 0x68]
    r9 = v2805;

    // 0x180e97756: mov r10, r9
    r10 = v6506;

    // 0x180e97759: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4626;

    // 0x180e97760: sub r10, rdx
    r10 = v6508;

    // 0x180e97763: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6203;

    // 0x180e97767: or r13, rsi
    r13 = v6520;

    // 0x180e9777e: mov rax, qword ptr [rbp - 0x28]
    rax = v5906;

    // 0x180e97782: mov rbx, rax
    rbx = v6561;

    // 0x180e97785: or rbx, qword ptr [rbp - 0x10]
    rbx = v5726;

    // 0x180e97790: mov rdi, rbx
    rdi = v6565;

    // 0x180e97793: or rdi, rcx
    rdi = v6572;

    // 0x180e97796: mov r15, rdi
    r15 = v6587;

    // 0x180e97799: or r15, r13
    r15 = v6594;

    // 0x180e9779c: imul r10, r15
    r10 = v6512;

    // 0x180e977a0: add r10, rdx
    r10 = v6603;

    // 0x180e977a3: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2673;

    // 0x180e977b1: mov r10, rax
    r10 = v6561;

    // 0x180e977b4: mov rax, qword ptr [rbp - 0x128]
    rax = v2818;

    // 0x180e977cd: add r11, rax
    r11 = v6641;

    // 0x180e977da: imul r14, rax
    r14 = t39;

    // 0x180e977ec: add r12, r14
    r12 = v6663;

    // 0x180e977f3: add r12, r11
    r12 = v6653;

    // 0x180e977fa: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2844;

    // 0x180e97801: sub rdx, r9
    rdx = t40;

    // 0x180e97804: mov r10, qword ptr [rbp - 0x18]
    r10 = v4957;

    // 0x180e97808: or r10, qword ptr [rbp - 0x70]
    r10 = v5104;

    // 0x180e97810: or r10, qword ptr [rbp - 0x40]
    r10 = v4734;

    // 0x180e97814: or rbx, r10
    rbx = v6734;

    // 0x180e97825: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2857;

    // 0x180e9782c: imul r11, rcx
    r11 = t41;

    // 0x180e97830: mov r14, r11
    r14 = v6756;

    // 0x180e97833: sub r14, r9
    r14 = t42;

    // 0x180e97836: lea r12, [rbx + r9]
    r12 = v6506;

    // 0x180e9783a: sub r14, rbx
    r14 = v6762;

    // 0x180e9783d: sub rdx, rbx
    rdx = v6706;

    // 0x180e97844: add r12, r14
    r12 = v6770;

    // 0x180e97847: sub rdx, r14
    rdx = v6780;

    // 0x180e9784a: mov r9, qword ptr [rbp - 0x30]
    r9 = v6428;

    // 0x180e97852: add rdx, r12
    rdx = v6792;

    // 0x180e97863: mov rax, qword ptr [rbp - 0x58]
    rax = v2872;

    // 0x180e97877: xor r14, qword ptr [rbp - 0x78]
    r14 = t43;

    // 0x180e97885: imul rbx, rcx
    rbx = t44;

    // 0x180e97889: mov r12, rcx
    r12 = v6754;

    // 0x180e9788c: sub r12, r14
    r12 = t45;

    // 0x180e9788f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5726;

    // 0x180e97893: or r10, rcx
    r10 = v6877;

    // 0x180e9789a: add r10, r14
    r10 = v6854;

    // 0x180e9789d: sub rbx, r10
    rbx = t46;

    // 0x180e978a0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5906;

    // 0x180e978a8: sub r11, r10
    r11 = t47;

    // 0x180e978ab: add r10, rbx
    r10 = v6890;

    // 0x180e978ae: sub r11, rbx
    r11 = v6912;

    // 0x180e978b5: add r11, r10
    r11 = v6920;

    // 0x180e978cc: mov rax, qword ptr [rbp - 0x140]
    rax = v2923;

    // 0x180e978d3: sub rax, r11
    rax = t48;

    // 0x180e978e0: add r10, rax
    r10 = t49;

    // 0x180e978e3: mov al, byte ptr [rbp - 1]
    rax = t50;

    // 0x180e978e6: or al, byte ptr [rbp - 5]
    rax = t51;

    // 0x180e978ef: or rbx, r9
    rbx = v6999;

    // 0x180e978f2: imul rbx, r10
    rbx = v6980;

    // 0x180e97903: add rbx, r10
    rbx = t52;

    // 0x180e97917: mov rbx, qword ptr [rbp - 0x148]
    rbx = v2936;

    // 0x180e9791e: imul r11, rbx
    r11 = t53;

    // 0x180e97922: mov rax, qword ptr [rbp - 0xd8]
    rax = v4696;

    // 0x180e97929: sub rbx, rax
    rbx = v7048;

    // 0x180e9792c: mov r14, qword ptr [rbp - 0x20]
    r14 = v6572;

    // 0x180e97930: or r14, rcx
    r14 = v7064;

    // 0x180e97933: imul r14, rbx
    r14 = v7056;

    // 0x180e97937: sub r11, rax
    r11 = v7050;

    // 0x180e9793a: lea r12, [r14 + rax]
    r12 = v7073;

    // 0x180e9793e: sub r11, r14
    r11 = t54;

    // 0x180e97941: sub rbx, r14
    rbx = t55;

    // 0x180e97948: add r12, r11
    r12 = v7085;

    // 0x180e9794b: sub rbx, r11
    rbx = v7095;

    // 0x180e97952: add rbx, r12
    rbx = v7107;

    // 0x180e97966: mov rbx, qword ptr [rbp - 0x150]
    rbx = v2951;

    // 0x180e9796d: imul r11, rbx
    r11 = t56;

    // 0x180e97975: add r11, rbx
    r11 = v7148;

    // 0x180e9797f: mov r11, qword ptr [rbp - 0x158]
    r11 = v2964;

    // 0x180e97986: mov rax, qword ptr [rbp - 0xe8]
    rax = v4592;

    // 0x180e9798d: sub r11, rax
    r11 = v7177;

    // 0x180e97990: imul rdi, r11
    rdi = v7181;

    // 0x180e97994: sub r10, rax
    r10 = v7019;

    // 0x180e97997: lea r9, [rdi + rax]
    r9 = v7189;

    // 0x180e9799b: sub r10, rdi
    r10 = t57;

    // 0x180e9799e: sub r11, rdi
    r11 = t58;

    // 0x180e979a6: add r9, r10
    r9 = v7201;

    // 0x180e979a9: sub r11, r10
    r11 = v7211;

    // 0x180e979ac: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6428;

    // 0x180e979b4: add r11, r9
    r11 = v7223;

    // 0x180e979be: mov rax, qword ptr [rbp - 0x160]
    rax = v2977;

    // 0x180e979c5: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4656;

    // 0x180e979cc: sub rax, rcx
    rax = v7264;

    // 0x180e979cf: imul rax, r15
    rax = v7268;

    // 0x180e979d3: add rax, rcx
    rax = v7276;

    // 0x180e979dd: mov r11, qword ptr [rbp - 0x168]
    r11 = v2990;

    // 0x180e979e4: mov rax, r11
    rax = v7299;

    // 0x180e979e7: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4641;

    // 0x180e979ee: sub rax, rcx
    rax = v7301;

    // 0x180e979f1: imul rax, r15
    rax = v7305;

    // 0x180e979f5: add rax, rcx
    rax = v7313;

    // 0x180e979ff: mov rax, qword ptr [rbp - 0x78]
    rax = v3003;

    // 0x180e97a03: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4671;

    // 0x180e97a0a: sub rax, rcx
    rax = v7336;

    // 0x180e97a0d: imul rax, r15
    rax = v7340;

    // 0x180e97a11: add rax, rcx
    rax = v7348;

    // 0x180e97a25: mov r14, qword ptr [rbp - 0x170]
    r14 = v3029;

    // 0x180e97a2c: sub r14, r9
    r14 = v7375;

    // 0x180e97a34: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3016;

    // 0x180e97a3b: sbb rbx, r10
    rbx = v7387;

    // 0x180e97a3e: mov al, byte ptr [rbp - 3]
    rax = t59;

    // 0x180e97a41: or al, byte ptr [rbp - 2]
    rax = t60;

    // 0x180e97a44: or al, byte ptr [rbp - 4]
    rax = t61;

    // 0x180e97a47: and al, byte ptr [rbp - 0x60]
    rax = t62;

    // 0x180e97a4a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4174;

    // 0x180e97a4e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2872;

    // 0x180e97a57: or rax, rcx
    rax = v7424;

    // 0x180e97a5a: or rax, rsi
    rax = v7239;

    // 0x180e97a5d: or rax, qword ptr [rbp - 0x20]
    rax = v6572;

    // 0x180e97a61: or rax, rdx
    rax = v7447;

    // 0x180e97a6b: add rdx, rbx
    rdx = v7461;

    // 0x180e97a6e: add rax, r9
    rax = v7373;

    // 0x180e97a74: mov r13, r8
    r13 = v6615;

    // 0x180e97a85: mov eax, r11d
    rax = t63;

    // 0x180e97a88: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4189;

    // 0x180e97a8f: sub rdx, rax
    rdx = t64;

    // 0x180e97a92: imul rdx, r15
    rdx = v7523;

    // 0x180e97a96: add rdx, rax
    rdx = t65;

    // 0x180e97aa0: mov rax, qword ptr [rbp - 0x180]
    rax = v3042;

    // 0x180e97aa7: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4609;

    // 0x180e97aae: sub rax, rcx
    rax = v7554;

    // 0x180e97ab1: imul rax, r15
    rax = v7558;

    // 0x180e97ab5: add rax, rcx
    rax = v7566;

    // 0x180e97ac9: add rax, qword ptr [rbp - 0xc8]
    rax = v7589;

    // 0x180e97ad5: mov r10, qword ptr [rbp - 0x48]
    r10 = v2792;

    // 0x180e97ad9: mov rcx, r10
    rcx = v7603;

    // 0x180e97adc: sub rcx, rax
    rcx = v7605;

    // 0x180e97af1: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5935;

    // 0x180e97afb: sub rsi, rdx
    rsi = v7631;

    // 0x180e97b25: add rax, rdx
    rax = v7625;

    // 0x180e97b2b: mov r8, qword ptr [rbp - 0x120]
    r8 = v4471;

    // 0x180e97b35: mov rsi, qword ptr [rbp - 0x188]
    rsi = v2831;

    // 0x180e97b3c: mov rbx, rsi
    rbx = v7701;

    // 0x180e97b56: mov r12, qword ptr [rbp - 0x40]
    r12 = v4734;

    // 0x180e97b5e: add r11, rsi
    r11 = v7701;

    // 0x180e97b61: mov r10, rsi
    r10 = v7701;

    // 0x180e97b64: sub r10, rax
    r10 = v7756;

    // 0x180e97b6a: mov r15, qword ptr [rbp - 0x28]
    r15 = v5906;

    // 0x180e97b72: sub r10, r9
    r10 = v7766;

    // 0x180e97b89: sub rcx, rdx
    rcx = v7798;

    // 0x180e97b8c: mov r10, qword ptr [rbp - 0x38]
    r10 = v6203;

    // 0x180e97b94: sub rcx, r9
    rcx = v7806;

    // 0x180e97b97: sub rcx, rsi
    rcx = v7820;

    // 0x180e97ba7: add rax, r9
    rax = v7776;

    // 0x180e97baa: add rax, rsi
    rax = v7816;

    // 0x180e97bb7: add rcx, rax
    rcx = v7862;

    // 0x180e97bba: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6428;

    // 0x180e97bc2: add rcx, rdx
    rcx = v7864;

    // 0x180e97bd9: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6716;

    // 0x180e97be1: sub rbx, rax
    rbx = v7705;

    // 0x180e97bf1: add r8, rax
    r8 = v7713;

    // 0x180e97c05: add rax, rcx
    rax = v7941;

    // 0x180e97c33: add rcx, rax
    rcx = v7988;

    // 0x180e97c55: add rcx, rax
    rcx = v8021;

    // 0x180e97c5c: sub rax, rcx
    rax = v8017;

    // 0x180e97c69: add rdx, rax
    rdx = v8043;

    // 0x180e97c78: sub rax, rdx
    rax = v8035;

    // 0x180e97c85: add rsi, rax
    rsi = v8073;

    // 0x180e97c8c: sub rax, rsi
    rax = v8065;

    // 0x180e97c99: add r9, rax
    r9 = v8095;

    // 0x180e97ca0: sub rax, r9
    rax = v8087;

    // 0x180e97cad: add r10, rax
    r10 = v8117;

    // 0x180e97cb4: add r11, rcx
    r11 = v7748;

    // 0x180e97cb7: add r11, rdx
    r11 = v8131;

    // 0x180e97cba: add r11, rsi
    r11 = v8139;

    // 0x180e97cbd: add r11, r9
    r11 = v8147;

    // 0x180e97cc0: add r11, r10
    r11 = v8155;

    // 0x180e97cd7: mov r12, r13
    r12 = v7494;

    // 0x180e97ce1: pop rbp
    rbp = v2057;

    // 0x1803c15db: mov rsp, r12
    rsp = v8189;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6607;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6685;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6814;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6940;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7027;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7127;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7158;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7245;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7280;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7317;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7352;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7535;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7570;

    // 0x1803902ea: pop rax
    rax = v8271;

    // 0x180390402: pop rbx
    rbx = v8251;

    // 0x180390403: pop rax
    rax = v8359;

    // 0x180390358: pop rax
    rax = v8486;

    // 0x180228b11: mov rax, qword ptr [r12 + 0x48]
    rax = v8470;

    // 0x18039394a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8942;

    // 0x180393959: mov rsp, r12
    rsp = v8909;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t66;
    zmm0 = t67;
    zmm0 = t68;
    zmm0 = t69;
    zmm0 = t70;
    zmm0 = t71;
    zmm0 = t72;
    zmm0 = t73;
    zmm0 = t74;
    zmm0 = t75;
    zmm0 = t76;

    // 0x180393990: mov r12, rsp
    r12 = v8982;

    // 0x1814342e4: mov r8, qword ptr [r12]
    r8 = v8217;

    // 0x1814342ed: mov rdi, qword ptr [r12 + 0x70]
    rdi = v8231;

    // 0x1814342f2: mov rdx, qword ptr [r12 + 0x78]
    rdx = v8233;

    // 0x1814342f7: mov r9, qword ptr [r12 + 0x98]
    r9 = v8239;

    // 0x1814342ff: mov r10, qword ptr [r12 + 0xb0]
    r10 = v8243;

    // 0x18143430f: mov r11, qword ptr [r12 + 0xe8]
    r11 = v8483;

    // 0x18143431f: mov rsi, qword ptr [r12 + 0x118]
    rsi = v8259;

    // 0x181434327: mov r14, qword ptr [r12 + 0x130]
    r14 = v8263;

    // 0x181434338: mov r15, qword ptr [r12 + 0x170]
    r15 = v8273;

    // 0x181434364: mov r8, qword ptr [rdi]
    r8 = v2870;

    // 0x18143436e: mov r9, qword ptr [rdi + 8]
    r9 = v2870;

    // 0x181434380: xor r10, rdx
    r10 = t77;

    // 0x181434391: cmovne rdi, r10
    rdi = v9981;

    // 0x18143439a: cmove r11, rdx
    r11 = v9983;

    // 0x1814343b3: cmove r10, rsi
    r10 = v9995;

    // 0x1814343d1: cmove rdx, rcx
    rdx = v10235;

    // 0x180c9aa6b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10147;

    // 0x1803b7038: mov rbp, qword ptr [r12 + 0x198]
    rbp = v10317;

    // 0x180189a34: mov rcx, qword ptr [r12 + 0x170]
    rcx = v10147;

    // 0x180189a46: xor rdx, qword ptr [r12 + 0xb0]
    rdx = t78;

    // 0x180189a4e: mov rsi, qword ptr [r12 + 0x190]
    rsi = v10343;

    // 0x1803d6644: mov rsp, r12
    rsp = v9958;

    // 0x180390405: mov rdi, qword ptr [rsp + 8]
    rdi = v10110;

    // 0x18039042f: mov rdx, qword ptr [rsp + 0x80]
    rdx = v10364;

    // 0x180390448: mov r15, qword ptr [rsp + 0xa0]
    r15 = v8239;

    // 0x180390459: mov r14, qword ptr [rsp + 0xb8]
    r14 = v9983;

    // 0x180390461: mov r9, qword ptr [rsp + 0xc8]
    r9 = v8245;

    // 0x18039047a: mov rbx, qword ptr [rsp + 0xf0]
    rbx = v10123;

    // 0x18039049b: mov rsi, qword ptr [rsp + 0x120]
    rsi = v10373;

    // 0x1803904ac: mov r13, qword ptr [rsp + 0x138]
    r13 = v8263;

    // 0x1803904cd: mov rax, qword ptr [rsp + 0x170]
    rax = v10386;

    // 0x1803904d5: mov rbp, qword ptr [rsp + 0x178]
    rbp = v10147;

    // 0x1803902ea: pop rax
    rax = v10537;

    // 0x180390402: pop rbx
    rbx = v10517;

    // 0x180390403: pop rax
    rax = v10625;

    // 0x180390358: pop rax
    rax = v10752;

    // 0x180022183: mov rax, qword ptr [r12 + 0x48]
    rax = v10736;

    // 0x18039394a: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11208;

    // 0x180393959: mov rsp, r12
    rsp = v11175;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t79;
    zmm0 = t80;
    zmm0 = t81;
    zmm0 = t82;
    zmm0 = t83;

    // 0x180393990: mov r12, rsp
    r12 = v11248;

    // 0x18122ca37: mov rcx, qword ptr [r12 + 0x78]
    rcx = v10499;

    // 0x18122ca3c: mov r8, qword ptr [r12 + 0x98]
    r8 = v10505;

    // 0x18122ca44: mov r9, qword ptr [r12 + 0xb0]
    r9 = v10509;

    // 0x18122ca6c: mov r15, qword ptr [r12 + 0x130]
    r15 = v10529;

    // 0x18122cac0: xor rsi, rcx
    rsi = t84;

    // 0x18122cadc: xor r8, rcx
    r8 = t85;

    // 0x18122caf1: xor r8, rcx
    r8 = t86;

    // 0x18122cb0e: xor rsi, rcx
    rsi = t87;

    // 0x1803adf5f: mov rsp, r12
    rsp = v12218;

    // 0x18039040a: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x18039040f: movups xmm3, xmmword ptr [rsp + 0x28]
    zmm3 = 0x0;

    // 0x180390419: movups xmm11, xmmword ptr [rsp + 0x40]
    zmm11 = 0x0;

    // 0x18039041f: movups xmm8, xmmword ptr [rsp + 0x58]
    zmm8 = 0x0;

    // 0x180390425: movups xmm7, xmmword ptr [rsp + 0x68]
    zmm7 = 0x0;

    // 0x18039042a: mov rcx, qword ptr [rsp + 0x78]
    rcx = v12401;

    // 0x18039042f: mov rdx, qword ptr [rsp + 0x80]
    rdx = v12419;

    // 0x180390437: mov r11, qword ptr [rsp + 0x88]
    r11 = 0x0;

    // 0x18039043f: movups xmm10, xmmword ptr [rsp + 0x90]
    zmm10 = 0x0;

    // 0x180390448: mov r15, qword ptr [rsp + 0xa0]
    r15 = v12434;

    // 0x180390450: movups xmm13, xmmword ptr [rsp + 0xa8]
    zmm13 = 0x0;

    // 0x180390459: mov r14, qword ptr [rsp + 0xb8]
    r14 = v12454;

    // 0x180390461: mov r9, qword ptr [rsp + 0xc8]
    r9 = v10511;

    // 0x180390469: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x180390472: movups xmm4, xmmword ptr [rsp + 0xe0]
    zmm4 = 0x0;

    // 0x18039047a: mov rbx, qword ptr [rsp + 0xf0]
    rbx = v12401;

    // 0x180390482: mov r12, qword ptr [rsp + 0xf8]
    r12 = v12485;

    // 0x18039048a: movups xmm15, xmmword ptr [rsp + 0x100]
    zmm15 = 0x0;

    // 0x180390493: movups xmm5, xmmword ptr [rsp + 0x110]
    zmm5 = 0x0;

    // 0x1803904a3: movups xmm9, xmmword ptr [rsp + 0x128]
    zmm9 = 0x0;

    // 0x1803904ac: mov r13, qword ptr [rsp + 0x138]
    r13 = v10529;

    // 0x1803904b4: movups xmm1, xmmword ptr [rsp + 0x140]
    zmm1 = 0x0;

    // 0x1803904bc: movups xmm6, xmmword ptr [rsp + 0x150]
    zmm6 = 0x0;

    // 0x1803904c4: movups xmm12, xmmword ptr [rsp + 0x160]
    zmm12 = 0x0;

    // 0x1803904cd: mov rax, qword ptr [rsp + 0x170]
    rax = v12380;

    // 0x1803904d5: mov rbp, qword ptr [rsp + 0x178]
    rbp = v12419;

    // 0x1803904dd: movups xmm0, xmmword ptr [rsp + 0x180]
    zmm0 = 0x0;

    // 0x1803904e5: mov r10, qword ptr [rsp + 0x190]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v12564;

    // 0x180185aa0: mov rbx, rcx
    rbx = v12562;

    // 0x180185aad: mov rdx, rcx
    rdx = v12562;

    // 0x180185ab0: imul rdx, rax
    rdx = t88;

    // 0x180185ab4: mov r15, rdx
    r15 = v12714;

    // 0x180185ab7: shr r15, 0x20
    r15 = t89;

    // 0x180185abb: mov rcx, rdx
    rcx = v12714;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t90;

    // 0x180185ac2: shr r15, cl
    r15 = t91;

    // 0x180185ac5: xor r15, rdx
    r15 = t92;

    // 0x180185ac8: imul r15, rax
    r15 = t93;

    // 0x180185acc: xor r15, rbx
    r15 = t94;

    // 0x180185ad9: imul rax, r15
    rax = t95;

    // 0x180185ae4: neg rax
    rax = t96;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t97;

    // 0x180185b00: neg rax
    rax = t98;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t99;

    // 0x180185b1c: neg rax
    rax = t100;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t101;

    // 0x180185b38: neg rax
    rax = t102;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t103;

    // 0x180185b57: xor r8, rbx
    r8 = t104;

    // 0x180185b5a: xor r8, rax
    r8 = t105;

    // 0x180185b67: imul rax, r15
    rax = t106;

    // 0x180185b72: sub r9, rax
    r9 = t107;

    // 0x180185b75: call r9
    rsp = 0x7fff001fe888;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t108;
    *(uint8_t*)0x7fff001fee4e = t109;
    *(uint8_t*)0x7fff001fee4d = t110;
    *(uint8_t*)0x7fff001fee4c = t111;
    *(uint8_t*)0x7fff001fee4b = t112;
    *(uint8_t*)0x7fff001fee4a = t113;
    *(uint8_t*)0x7fff001fee49 = t114;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t115;
    *(uint8_t*)0x7fff001fee7e = t116;
    *(uint8_t*)0x7fff001fee7d = t117;
    *(uint8_t*)0x7fff001fee7c = t118;
    *(uint8_t*)0x7fff001fee7b = t119;
    *(uint8_t*)0x7fff001fee7a = t120;
    *(uint8_t*)0x7fff001fee79 = t121;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t122;
    *(uint8_t*)0x7fff001fee26 = t123;
    *(uint8_t*)0x7fff001fee25 = t124;
    *(uint8_t*)0x7fff001fee24 = t125;
    *(uint8_t*)0x7fff001fee23 = t126;
    *(uint8_t*)0x7fff001fee22 = t127;
    *(uint8_t*)0x7fff001fee21 = t128;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t129;
    *(uint8_t*)0x7fff001feebe = t130;
    *(uint8_t*)0x7fff001feebd = t131;
    *(uint8_t*)0x7fff001feebc = t132;
    *(uint8_t*)0x7fff001feebb = t133;
    *(uint8_t*)0x7fff001feeba = t134;
    *(uint8_t*)0x7fff001feeb9 = t135;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t136;
    *(uint8_t*)0x7fff001feec6 = t137;
    *(uint8_t*)0x7fff001feec5 = t138;
    *(uint8_t*)0x7fff001feec4 = t139;
    *(uint8_t*)0x7fff001feec3 = t140;
    *(uint8_t*)0x7fff001feec2 = t141;
    *(uint8_t*)0x7fff001feec1 = t142;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t143;
    *(uint8_t*)0x7fff001feee6 = t144;
    *(uint8_t*)0x7fff001feee5 = t145;
    *(uint8_t*)0x7fff001feee4 = t146;
    *(uint8_t*)0x7fff001feee3 = t147;
    *(uint8_t*)0x7fff001feee2 = t148;
    *(uint8_t*)0x7fff001feee1 = t149;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t150;
    *(uint8_t*)0x7fff001feefe = t151;
    *(uint8_t*)0x7fff001feefd = t152;
    *(uint8_t*)0x7fff001feefc = t153;
    *(uint8_t*)0x7fff001feefb = t154;
    *(uint8_t*)0x7fff001feefa = t155;
    *(uint8_t*)0x7fff001feef9 = t156;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t157;
    *(uint8_t*)0x7fff001fef0e = t158;
    *(uint8_t*)0x7fff001fef0d = t159;
    *(uint8_t*)0x7fff001fef0c = t160;
    *(uint8_t*)0x7fff001fef0b = t161;
    *(uint8_t*)0x7fff001fef0a = t162;
    *(uint8_t*)0x7fff001fef09 = t163;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t164;
    *(uint8_t*)0x7fff001fef36 = t165;
    *(uint8_t*)0x7fff001fef35 = t166;
    *(uint8_t*)0x7fff001fef34 = t167;
    *(uint8_t*)0x7fff001fef33 = t168;
    *(uint8_t*)0x7fff001fef32 = t169;
    *(uint8_t*)0x7fff001fef31 = t170;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t178;
    *(uint8_t*)0x7fff001fef7e = t179;
    *(uint8_t*)0x7fff001fef7d = t180;
    *(uint8_t*)0x7fff001fef7c = t181;
    *(uint8_t*)0x7fff001fef7b = t182;
    *(uint8_t*)0x7fff001fef7a = t183;
    *(uint8_t*)0x7fff001fef79 = t184;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t185;
    *(uint8_t*)0x7fff001fefbe = t186;
    *(uint8_t*)0x7fff001fefbd = t187;
    *(uint8_t*)0x7fff001fefbc = t188;
    *(uint8_t*)0x7fff001fefbb = t189;
    *(uint8_t*)0x7fff001fefba = t190;
    *(uint8_t*)0x7fff001fefb9 = t191;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a36cf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815bb0c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815bb0d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180e96aed: push rbp
    *(uint8_t*)0x7fff001fee37 = t185;
    *(uint8_t*)0x7fff001fee36 = t186;
    *(uint8_t*)0x7fff001fee35 = t187;
    *(uint8_t*)0x7fff001fee34 = t188;
    *(uint8_t*)0x7fff001fee33 = t189;
    *(uint8_t*)0x7fff001fee32 = t190;
    *(uint8_t*)0x7fff001fee31 = t191;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e96afc: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x180e96b05: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t192;
    *(uint8_t*)0x7fff001fedce = t193;
    *(uint8_t*)0x7fff001fedcd = t194;
    *(uint8_t*)0x7fff001fedcc = t195;
    *(uint8_t*)0x7fff001fedcb = t196;
    *(uint8_t*)0x7fff001fedca = t197;
    *(uint8_t*)0x7fff001fedc9 = t198;
    *(uint64_t*)0x7fff001fedc8 = v2805;

    // 0x180e96b0e: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t199;
    *(uint8_t*)0x7fff001fed0e = t200;
    *(uint8_t*)0x7fff001fed0d = t201;
    *(uint8_t*)0x7fff001fed0c = t202;
    *(uint8_t*)0x7fff001fed0b = t203;
    *(uint8_t*)0x7fff001fed0a = t204;
    *(uint8_t*)0x7fff001fed09 = t205;
    *(uint64_t*)0x7fff001fed08 = v2818;

    // 0x180e96b1a: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v2831;

    // 0x180e96b26: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t206;
    *(uint8_t*)0x7fff001fed06 = t207;
    *(uint8_t*)0x7fff001fed05 = t208;
    *(uint8_t*)0x7fff001fed04 = t209;
    *(uint8_t*)0x7fff001fed03 = t210;
    *(uint8_t*)0x7fff001fed02 = t211;
    *(uint8_t*)0x7fff001fed01 = t212;
    *(uint64_t*)0x7fff001fed00 = v2844;

    // 0x180e96b35: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t213;
    *(uint8_t*)0x7fff001fecfe = t214;
    *(uint8_t*)0x7fff001fecfd = t215;
    *(uint8_t*)0x7fff001fecfc = t216;
    *(uint8_t*)0x7fff001fecfb = t217;
    *(uint8_t*)0x7fff001fecfa = t218;
    *(uint8_t*)0x7fff001fecf9 = t219;
    *(uint64_t*)0x7fff001fecf8 = v2857;

    // 0x180e96b56: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd1f3a491050c846d;

    // 0x180e96b69: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xd1f3a491050c846e;

    // 0x180e96b88: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t220;
    *(uint8_t*)0x7fff001fecf6 = t221;
    *(uint8_t*)0x7fff001fecf5 = t222;
    *(uint8_t*)0x7fff001fecf4 = t223;
    *(uint8_t*)0x7fff001fecf3 = t224;
    *(uint8_t*)0x7fff001fecf2 = t225;
    *(uint8_t*)0x7fff001fecf1 = t226;
    *(uint64_t*)0x7fff001fecf0 = v2923;

    // 0x180e96b97: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t227;
    *(uint8_t*)0x7fff001fecee = t228;
    *(uint8_t*)0x7fff001feced = t229;
    *(uint8_t*)0x7fff001fecec = t230;
    *(uint8_t*)0x7fff001feceb = t231;
    *(uint8_t*)0x7fff001fecea = t232;
    *(uint8_t*)0x7fff001fece9 = t233;
    *(uint64_t*)0x7fff001fece8 = v2936;

    // 0x180e96bae: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t234;
    *(uint8_t*)0x7fff001fece6 = t235;
    *(uint8_t*)0x7fff001fece5 = t236;
    *(uint8_t*)0x7fff001fece4 = t237;
    *(uint8_t*)0x7fff001fece3 = t238;
    *(uint8_t*)0x7fff001fece2 = t239;
    *(uint8_t*)0x7fff001fece1 = t240;
    *(uint64_t*)0x7fff001fece0 = v2951;

    // 0x180e96bbd: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t241;
    *(uint8_t*)0x7fff001fecde = t242;
    *(uint8_t*)0x7fff001fecdd = t243;
    *(uint8_t*)0x7fff001fecdc = t244;
    *(uint8_t*)0x7fff001fecdb = t245;
    *(uint8_t*)0x7fff001fecda = t246;
    *(uint8_t*)0x7fff001fecd9 = t247;
    *(uint64_t*)0x7fff001fecd8 = v2964;

    // 0x180e96bcc: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v2977;

    // 0x180e96bdb: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t248;
    *(uint8_t*)0x7fff001fecce = t249;
    *(uint8_t*)0x7fff001feccd = t250;
    *(uint8_t*)0x7fff001feccc = t251;
    *(uint8_t*)0x7fff001feccb = t252;
    *(uint8_t*)0x7fff001fecca = t253;
    *(uint8_t*)0x7fff001fecc9 = t254;
    *(uint64_t*)0x7fff001fecc8 = v2990;

    // 0x180e96bea: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t255;
    *(uint8_t*)0x7fff001fedbe = t256;
    *(uint8_t*)0x7fff001fedbd = t257;
    *(uint8_t*)0x7fff001fedbc = t258;
    *(uint8_t*)0x7fff001fedbb = t259;
    *(uint8_t*)0x7fff001fedba = t260;
    *(uint8_t*)0x7fff001fedb9 = t261;
    *(uint64_t*)0x7fff001fedb8 = v3003;

    // 0x180e96bf6: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3016;

    // 0x180e96c05: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3029;

    // 0x180e96c14: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t262;
    *(uint8_t*)0x7fff001fecb6 = t263;
    *(uint8_t*)0x7fff001fecb5 = t264;
    *(uint8_t*)0x7fff001fecb4 = t265;
    *(uint8_t*)0x7fff001fecb3 = t266;
    *(uint8_t*)0x7fff001fecb2 = t267;
    *(uint8_t*)0x7fff001fecb1 = t268;
    *(uint64_t*)0x7fff001fecb0 = v3042;

    // 0x180e96c23: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3055;

    // 0x180e96c27: mov qword ptr [rax + r14], r14
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2870;

    // 0x180e96c4a: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x8;

    // 0x180e96c64: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e96c96: mov qword ptr [r11 + r10], r14
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v2870;

    // 0x180e96ca1: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x10;

    // 0x180e96cb8: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e96cdb: mov qword ptr [r8 + r10], r14
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v2870;

    // 0x180e96ce8: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e96cfe: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e96d2f: mov word ptr [rax + r8], dx
    *(uint8_t*)0x19 = 0x1;
    *(uint8_t*)0x18 = 0x1;
    *(uint16_t*)0x18 = 0x101;

    // 0x180e96d5e: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2921;

    // 0x180e96d72: mov qword ptr [rdx + rax], r14
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v2870;

    // 0x180e96da6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7c9d1bd4479553f0;

    // 0x180e96db3: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3622;

    // 0x180e96dfd: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3711;

    // 0x180e96e2b: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3771;

    // 0x180e96e59: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3831;

    // 0x180e96f40: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x180e96f65: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x67110e2df27e7bf5;

    // 0x180e96f78: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x67110e2df27e7bf6;

    // 0x180e96f7e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4174;

    // 0x180e97019: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4189;

    // 0x180e97067: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4438;

    // 0x180e97079: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x1e;
    *(uint8_t*)0x7fff001fed16 = 0xd8;
    *(uint8_t*)0x7fff001fed15 = 0x66;
    *(uint8_t*)0x7fff001fed14 = 0x3d;
    *(uint8_t*)0x7fff001fed13 = 0xa3;
    *(uint8_t*)0x7fff001fed12 = 0xd5;
    *(uint8_t*)0x7fff001fed11 = 0xbc;
    *(uint64_t*)0x7fff001fed10 = v4471;

    // 0x180e970ce: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9daf67ceeb369a15;

    // 0x180e970e3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4592;

    // 0x180e970fc: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4609;

    // 0x180e97115: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4626;

    // 0x180e9712a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4641;

    // 0x180e9713f: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4656;

    // 0x180e97154: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4671;

    // 0x180e9719a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4734;

    // 0x180e971e4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xa6;
    *(uint8_t*)0x7fff001fed86 = 0xf3;
    *(uint8_t*)0x7fff001fed85 = 0xfc;
    *(uint8_t*)0x7fff001fed84 = 0x2a;
    *(uint8_t*)0x7fff001fed83 = 0x19;
    *(uint8_t*)0x7fff001fed82 = 0xbb;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v4823;

    // 0x180e9722a: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xce;
    *(uint8_t*)0x7fff001fed8e = 0x44;
    *(uint8_t*)0x7fff001fed8d = 0xc0;
    *(uint8_t*)0x7fff001fed8c = 0x63;
    *(uint8_t*)0x7fff001fed8b = 0x14;
    *(uint8_t*)0x7fff001fed8a = 0xce;
    *(uint8_t*)0x7fff001fed89 = 0xbc;
    *(uint64_t*)0x7fff001fed88 = v4903;

    // 0x180e97241: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x29;
    *(uint8_t*)0x7fff001fedde = 0xc4;
    *(uint8_t*)0x7fff001feddd = 0x72;
    *(uint8_t*)0x7fff001feddc = 0x57;
    *(uint8_t*)0x7fff001feddb = 0x24;
    *(uint8_t*)0x7fff001fedda = 0x16;
    *(uint8_t*)0x7fff001fedd9 = 0xd1;
    *(uint64_t*)0x7fff001fedd8 = v2872;

    // 0x180e9724c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4957;

    // 0x180e97277: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4696;

    // 0x180e972b3: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x3a;
    *(uint8_t*)0x7fff001fed96 = 0x16;
    *(uint8_t*)0x7fff001fed95 = 0xdc;
    *(uint8_t*)0x7fff001fed94 = 0x31;
    *(uint8_t*)0x7fff001fed93 = 0xd4;
    *(uint8_t*)0x7fff001fed92 = 0xac;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v5080;

    // 0x180e972cc: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5104;

    // 0x180e972ff: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0xc1;
    *(uint8_t*)0x7fff001fed1e = 0xa9;
    *(uint8_t*)0x7fff001fed1d = 0xd8;
    *(uint8_t*)0x7fff001fed1c = 0x75;
    *(uint8_t*)0x7fff001fed1b = 0x4e;
    *(uint8_t*)0x7fff001fed1a = 0x75;
    *(uint8_t*)0x7fff001fed19 = 0xf7;
    *(uint64_t*)0x7fff001fed18 = v5175;

    // 0x180e9738c: cmp r9, rcx
    *(bytes<0>*)<sym> = t269;

    // 0x180e97392: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t270;
    *(uint8_t*)0x7fff001fee2d = t270;

    // 0x180e973ce: cmp r8, rcx
    *(bytes<0>*)<sym> = t271;

    // 0x180e973d5: mov byte ptr [rbp - 4], r9b
    *(uint8_t*)0x7fff001fee2c = t272;
    *(uint8_t*)0x7fff001fee2c = t272;

    // 0x180e97408: mov esi, r9d
    *(bytes<0>*)<sym> = t273;

    // 0x180e97418: cmp r8, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x180e97426: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t275;
    *(uint8_t*)0x7fff001fee2e = t275;

    // 0x180e974d9: movzx edx, sil
    *(bytes<0>*)<sym> = t276;
    *(bytes<0>*)<sym> = t277;

    // 0x180e974e4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5726;

    // 0x180e9750c: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5639;

    // 0x180e97544: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e97577: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5906;

    // 0x180e97585: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x54;
    *(uint8_t*)0x7fff001fed76 = 0xd3;
    *(uint8_t*)0x7fff001fed75 = 0xcf;
    *(uint8_t*)0x7fff001fed74 = 0x94;
    *(uint8_t*)0x7fff001fed73 = 0xb8;
    *(uint8_t*)0x7fff001fed72 = 0x1d;
    *(uint8_t*)0x7fff001fed71 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v5935;

    // 0x180e9766f: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6203;

    // 0x180e976bc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xdd0319d33b077c00;

    // 0x180e976ef: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xbc;
    *(uint8_t*)0x7fff001fed9e = 0x65;
    *(uint8_t*)0x7fff001fed9d = 0x82;
    *(uint8_t*)0x7fff001fed9c = 0x77;
    *(uint8_t*)0x7fff001fed9b = 0x7a;
    *(uint8_t*)0x7fff001fed9a = 0x1e;
    *(uint8_t*)0x7fff001fed99 = 0x91;
    *(uint64_t*)0x7fff001fed98 = v6362;

    // 0x180e97726: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6428;

    // 0x180e9773d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x68;
    *(uint8_t*)0x7fff001fed7e = 0x5b;
    *(uint8_t*)0x7fff001fed7d = 0x74;
    *(uint8_t*)0x7fff001fed7c = 0xc3;
    *(uint8_t*)0x7fff001fed7b = 0x8f;
    *(uint8_t*)0x7fff001fed7a = 0xb7;
    *(uint8_t*)0x7fff001fed79 = 0xcc;
    *(uint64_t*)0x7fff001fed78 = v6476;

    // 0x180e9778c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6572;

    // 0x180e977aa: mov qword ptr [r8], r11
    *(uint64_t*)0x7fff001fee40 = v6484;

    // 0x180e977ad: mov qword ptr [r8 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
    *(uint64_t*)0x7fff001fee48 = v6607;

    // 0x180e977f6: mov qword ptr [r8 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t285;
    *(uint8_t*)0x7fff001fee7e = t286;
    *(uint8_t*)0x7fff001fee7d = t287;
    *(uint8_t*)0x7fff001fee7c = t288;
    *(uint8_t*)0x7fff001fee7b = t289;
    *(uint8_t*)0x7fff001fee7a = t290;
    *(uint8_t*)0x7fff001fee79 = t291;
    *(uint64_t*)0x7fff001fee78 = v6685;

    // 0x180e9780c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6716;

    // 0x180e97855: mov qword ptr [r8 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t292;
    *(uint8_t*)0x7fff001feebe = t293;
    *(uint8_t*)0x7fff001feebd = t294;
    *(uint8_t*)0x7fff001feebc = t295;
    *(uint8_t*)0x7fff001feebb = t296;
    *(uint8_t*)0x7fff001feeba = t297;
    *(uint8_t*)0x7fff001feeb9 = t298;
    *(uint64_t*)0x7fff001feeb8 = v6814;

    // 0x180e978b8: mov qword ptr [r8 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t299;
    *(uint8_t*)0x7fff001feec6 = t300;
    *(uint8_t*)0x7fff001feec5 = t301;
    *(uint8_t*)0x7fff001feec4 = t302;
    *(uint8_t*)0x7fff001feec3 = t303;
    *(uint8_t*)0x7fff001feec2 = t304;
    *(uint8_t*)0x7fff001feec1 = t305;
    *(uint64_t*)0x7fff001feec0 = v6940;

    // 0x180e97906: mov qword ptr [r8 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t306;
    *(uint8_t*)0x7fff001feee6 = t307;
    *(uint8_t*)0x7fff001feee5 = t308;
    *(uint8_t*)0x7fff001feee4 = t309;
    *(uint8_t*)0x7fff001feee3 = t310;
    *(uint8_t*)0x7fff001feee2 = t311;
    *(uint8_t*)0x7fff001feee1 = t312;
    *(uint64_t*)0x7fff001feee0 = v7027;

    // 0x180e97955: mov qword ptr [r8 + 0xb8], rbx
    *(uint8_t*)0x7fff001feeff = t313;
    *(uint8_t*)0x7fff001feefe = t314;
    *(uint8_t*)0x7fff001feefd = t315;
    *(uint8_t*)0x7fff001feefc = t316;
    *(uint8_t*)0x7fff001feefb = t317;
    *(uint8_t*)0x7fff001feefa = t318;
    *(uint8_t*)0x7fff001feef9 = t319;
    *(uint64_t*)0x7fff001feef8 = v7127;

    // 0x180e97978: mov qword ptr [r8 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t320;
    *(uint8_t*)0x7fff001fef0e = t321;
    *(uint8_t*)0x7fff001fef0d = t322;
    *(uint8_t*)0x7fff001fef0c = t323;
    *(uint8_t*)0x7fff001fef0b = t324;
    *(uint8_t*)0x7fff001fef0a = t325;
    *(uint8_t*)0x7fff001fef09 = t326;
    *(uint64_t*)0x7fff001fef08 = v7158;

    // 0x180e979b7: mov qword ptr [r8 + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t327;
    *(uint8_t*)0x7fff001fef36 = t328;
    *(uint8_t*)0x7fff001fef35 = t329;
    *(uint8_t*)0x7fff001fef34 = t330;
    *(uint8_t*)0x7fff001fef33 = t331;
    *(uint8_t*)0x7fff001fef32 = t332;
    *(uint8_t*)0x7fff001fef31 = t333;
    *(uint64_t*)0x7fff001fef30 = v7245;

    // 0x180e979d6: mov qword ptr [r8 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v7280;

    // 0x180e979f8: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t334;
    *(uint8_t*)0x7fff001fef66 = t335;
    *(uint8_t*)0x7fff001fef65 = t336;
    *(uint8_t*)0x7fff001fef64 = t337;
    *(uint8_t*)0x7fff001fef63 = t338;
    *(uint8_t*)0x7fff001fef62 = t339;
    *(uint8_t*)0x7fff001fef61 = t340;
    *(uint64_t*)0x7fff001fef60 = v7317;

    // 0x180e97a14: mov qword ptr [r8 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t341;
    *(uint8_t*)0x7fff001fef7e = t342;
    *(uint8_t*)0x7fff001fef7d = t343;
    *(uint8_t*)0x7fff001fef7c = t344;
    *(uint8_t*)0x7fff001fef7b = t345;
    *(uint8_t*)0x7fff001fef7a = t346;
    *(uint8_t*)0x7fff001fef79 = t347;
    *(uint64_t*)0x7fff001fef78 = v7352;

    // 0x180e97a77: mov qword ptr [r8 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v7478;

    // 0x180e97a7e: mov qword ptr [r8 + 0x158], rdx
    *(uint64_t*)0x7fff001fef98 = v7486;

    // 0x180e97a85: mov eax, r11d
    *(bytes<0>*)<sym> = t348;

    // 0x180e97a99: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
    *(uint64_t*)0x7fff001fefb0 = v7535;

    // 0x180e97ab8: mov qword ptr [r8 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t356;
    *(uint8_t*)0x7fff001fefbe = t357;
    *(uint8_t*)0x7fff001fefbd = t358;
    *(uint8_t*)0x7fff001fefbc = t359;
    *(uint8_t*)0x7fff001fefbb = t360;
    *(uint8_t*)0x7fff001fefba = t361;
    *(uint8_t*)0x7fff001fefb9 = t362;
    *(uint64_t*)0x7fff001fefb8 = v7570;

    // 0x180e97b48: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x24;
    *(uint8_t*)0x7fff001fedee = 0xbb;
    *(uint8_t*)0x7fff001feded = 0x5e;
    *(uint8_t*)0x7fff001fedec = 0x55;
    *(uint8_t*)0x7fff001fedeb = 0x51;
    *(uint8_t*)0x7fff001fedea = 0xf5;
    *(uint8_t*)0x7fff001fede9 = 0xb4;
    *(uint64_t*)0x7fff001fede8 = v7721;

    // 0x180e97bc5: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7878;

    // 0x180e97c08: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7953;

    // 0x180e97c36: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7996;

    // 0x1803c15eb: call 0x1801f38cf
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x15;
    *(uint64_t*)0x7fff001feff8 = 0x1803c15f0;

    // 0x1803bb4f4: call 0x1803902dd
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x3b;
    *(uint8_t*)0x7fff001fee31 = 0xb4;
    *(uint64_t*)0x7fff001fee30 = 0x1803bb4f9;

    // 0x1803902dd: mov qword ptr [rsp + 8], rdi
    *(uint8_t*)0x7fff001fee3f = t363;
    *(uint8_t*)0x7fff001fee3e = t364;
    *(uint8_t*)0x7fff001fee3d = t365;
    *(uint8_t*)0x7fff001fee3c = t366;
    *(uint8_t*)0x7fff001fee3b = t367;
    *(uint8_t*)0x7fff001fee3a = t368;
    *(uint8_t*)0x7fff001fee39 = t369;
    *(uint64_t*)0x7fff001fee38 = v8217;

    // 0x1803902e2: push rax
    *(uint8_t*)0x7fff001fee2f = t370;
    *(uint8_t*)0x7fff001fee2e = t371;
    *(uint8_t*)0x7fff001fee2d = t372;
    *(uint8_t*)0x7fff001fee2c = t373;
    *(uint8_t*)0x7fff001fee2b = t374;
    *(uint8_t*)0x7fff001fee2a = t375;
    *(uint8_t*)0x7fff001fee29 = t376;
    *(uint64_t*)0x7fff001fee28 = v8271;

    // 0x1803902e5: mov qword ptr [rsp + 0x18], rax
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v8345;

    // 0x1803902eb: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x1803902f0: movups xmmword ptr [rsp + 0x28], xmm3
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

    // 0x1803902f5: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t377;
    *(uint8_t*)0x7fff001fee6e = t378;
    *(uint8_t*)0x7fff001fee6d = t379;
    *(uint8_t*)0x7fff001fee6c = t380;
    *(uint8_t*)0x7fff001fee6b = t381;
    *(uint8_t*)0x7fff001fee6a = t382;
    *(uint8_t*)0x7fff001fee69 = t383;
    *(uint64_t*)0x7fff001fee68 = v8223;

    // 0x1803902fa: movups xmmword ptr [rsp + 0x40], xmm11
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x1803903eb: push rax
    *(uint8_t*)0x7fff001fee27 = t384;
    *(uint8_t*)0x7fff001fee26 = t385;
    *(uint8_t*)0x7fff001fee25 = t386;
    *(uint8_t*)0x7fff001fee24 = t387;
    *(uint8_t*)0x7fff001fee23 = t388;
    *(uint8_t*)0x7fff001fee22 = t389;
    *(uint8_t*)0x7fff001fee21 = t390;
    *(uint64_t*)0x7fff001fee20 = v8359;

    // 0x1803903ec: push rbx
    *(uint8_t*)0x7fff001fee1f = t391;
    *(uint8_t*)0x7fff001fee1e = t392;
    *(uint8_t*)0x7fff001fee1d = t393;
    *(uint8_t*)0x7fff001fee1c = t394;
    *(uint8_t*)0x7fff001fee1b = t395;
    *(uint8_t*)0x7fff001fee1a = t396;
    *(uint8_t*)0x7fff001fee19 = t397;
    *(uint64_t*)0x7fff001fee18 = v8251;

    // 0x1803903fd: mov qword ptr [rsp + 0x68], rbx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x7f;
    *(uint8_t*)0x7fff001fee82 = 0xff;
    *(uint8_t*)0x7fff001fee81 = 0xb6;
    *(uint64_t*)0x7fff001fee80 = v8470;

    // 0x180390305: movups xmmword ptr [rsp + 0x58], xmm8
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x18039030b: movups xmmword ptr [rsp + 0x68], xmm7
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

    // 0x180390310: mov qword ptr [rsp + 0x78], rcx
    *(uint8_t*)0x7fff001feeaf = t398;
    *(uint8_t*)0x7fff001feeae = t399;
    *(uint8_t*)0x7fff001feead = t400;
    *(uint8_t*)0x7fff001feeac = t401;
    *(uint8_t*)0x7fff001feeab = t402;
    *(uint8_t*)0x7fff001feeaa = t403;
    *(uint8_t*)0x7fff001feea9 = t404;
    *(uint64_t*)0x7fff001feea8 = v8231;

    // 0x180390315: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001feeb7 = t405;
    *(uint8_t*)0x7fff001feeb6 = t406;
    *(uint8_t*)0x7fff001feeb5 = t407;
    *(uint8_t*)0x7fff001feeb4 = t408;
    *(uint8_t*)0x7fff001feeb3 = t409;
    *(uint8_t*)0x7fff001feeb2 = t410;
    *(uint8_t*)0x7fff001feeb1 = t411;
    *(uint64_t*)0x7fff001feeb0 = v8233;

    // 0x18039031d: mov qword ptr [rsp + 0x88], r11
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8235;

    // 0x180390325: movups xmmword ptr [rsp + 0x90], xmm10
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18039032e: mov qword ptr [rsp + 0xa0], r15
    *(uint8_t*)0x7fff001feed7 = t412;
    *(uint8_t*)0x7fff001feed6 = t413;
    *(uint8_t*)0x7fff001feed5 = t414;
    *(uint8_t*)0x7fff001feed4 = t415;
    *(uint8_t*)0x7fff001feed3 = t416;
    *(uint8_t*)0x7fff001feed2 = t417;
    *(uint8_t*)0x7fff001feed1 = t418;
    *(uint64_t*)0x7fff001feed0 = v8239;

    // 0x180390336: movups xmmword ptr [rsp + 0xa8], xmm13
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x18039033f: mov qword ptr [rsp + 0xb8], r14
    *(uint8_t*)0x7fff001feeef = t419;
    *(uint8_t*)0x7fff001feeee = t420;
    *(uint8_t*)0x7fff001feeed = t421;
    *(uint8_t*)0x7fff001feeec = t422;
    *(uint8_t*)0x7fff001feeeb = t423;
    *(uint8_t*)0x7fff001feeea = t424;
    *(uint8_t*)0x7fff001feee9 = t425;
    *(uint64_t*)0x7fff001feee8 = v8243;

    // 0x180390347: push rax
    *(uint8_t*)0x7fff001fee2f = t426;
    *(uint8_t*)0x7fff001fee2e = t427;
    *(uint8_t*)0x7fff001fee2d = t428;
    *(uint8_t*)0x7fff001fee2c = t429;
    *(uint8_t*)0x7fff001fee2b = t430;
    *(uint8_t*)0x7fff001fee2a = t431;
    *(uint8_t*)0x7fff001fee29 = t432;
    *(uint64_t*)0x7fff001fee28 = v8486;

    // 0x180390350: mov qword ptr [rsp + 0xc8], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x7f;
    *(uint8_t*)0x7fff001feef4 = 0xff;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x1f;
    *(uint8_t*)0x7fff001feef1 = 0xef;
    *(uint64_t*)0x7fff001feef0 = v8634;

    // 0x180390359: mov qword ptr [rsp + 0xc8], r9
    *(uint8_t*)0x7fff001feeff = t433;
    *(uint8_t*)0x7fff001feefe = t434;
    *(uint8_t*)0x7fff001feefd = t435;
    *(uint8_t*)0x7fff001feefc = t436;
    *(uint8_t*)0x7fff001feefb = t437;
    *(uint8_t*)0x7fff001feefa = t438;
    *(uint8_t*)0x7fff001feef9 = t439;
    *(uint64_t*)0x7fff001feef8 = v8245;

    // 0x180390361: movups xmmword ptr [rsp + 0xd0], xmm14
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

    // 0x18039036a: movups xmmword ptr [rsp + 0xe0], xmm4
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

    // 0x180390372: mov qword ptr [rsp + 0xf0], rbx
    *(uint8_t*)0x7fff001fef27 = t440;
    *(uint8_t*)0x7fff001fef26 = t441;
    *(uint8_t*)0x7fff001fef25 = t442;
    *(uint8_t*)0x7fff001fef24 = t443;
    *(uint8_t*)0x7fff001fef23 = t444;
    *(uint8_t*)0x7fff001fef22 = t445;
    *(uint8_t*)0x7fff001fef21 = t446;
    *(uint64_t*)0x7fff001fef20 = v8483;

    // 0x18039037a: mov qword ptr [rsp + 0xf8], r12
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x60;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x4;
    *(uint64_t*)0x7fff001fef28 = v8253;

    // 0x180390382: movups xmmword ptr [rsp + 0x100], xmm15
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18039038b: movups xmmword ptr [rsp + 0x110], xmm5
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

    // 0x180390393: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef57 = t447;
    *(uint8_t*)0x7fff001fef56 = t448;
    *(uint8_t*)0x7fff001fef55 = t449;
    *(uint8_t*)0x7fff001fef54 = t450;
    *(uint8_t*)0x7fff001fef53 = t451;
    *(uint8_t*)0x7fff001fef52 = t452;
    *(uint8_t*)0x7fff001fef51 = t453;
    *(uint64_t*)0x7fff001fef50 = v8259;

    // 0x18039039b: movups xmmword ptr [rsp + 0x128], xmm9
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x1803903a4: mov qword ptr [rsp + 0x138], r13
    *(uint8_t*)0x7fff001fef6f = t454;
    *(uint8_t*)0x7fff001fef6e = t455;
    *(uint8_t*)0x7fff001fef6d = t456;
    *(uint8_t*)0x7fff001fef6c = t457;
    *(uint8_t*)0x7fff001fef6b = t458;
    *(uint8_t*)0x7fff001fef6a = t459;
    *(uint8_t*)0x7fff001fef69 = t460;
    *(uint64_t*)0x7fff001fef68 = v8263;

    // 0x1803903ac: movups xmmword ptr [rsp + 0x140], xmm1
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x1803903b4: movups xmmword ptr [rsp + 0x150], xmm6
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

    // 0x1803903bc: movups xmmword ptr [rsp + 0x160], xmm12
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x1803903c5: mov qword ptr [rsp + 0x170], rax
    *(uint8_t*)0x7fff001fefa7 = t461;
    *(uint8_t*)0x7fff001fefa6 = t462;
    *(uint8_t*)0x7fff001fefa5 = t463;
    *(uint8_t*)0x7fff001fefa4 = t464;
    *(uint8_t*)0x7fff001fefa3 = t465;
    *(uint8_t*)0x7fff001fefa2 = t466;
    *(uint8_t*)0x7fff001fefa1 = t467;
    *(uint64_t*)0x7fff001fefa0 = v8647;

    // 0x1803903cd: mov qword ptr [rsp + 0x178], rbp
    *(uint8_t*)0x7fff001fefaf = t468;
    *(uint8_t*)0x7fff001fefae = t469;
    *(uint8_t*)0x7fff001fefad = t470;
    *(uint8_t*)0x7fff001fefac = t471;
    *(uint8_t*)0x7fff001fefab = t472;
    *(uint8_t*)0x7fff001fefaa = t473;
    *(uint8_t*)0x7fff001fefa9 = t474;
    *(uint64_t*)0x7fff001fefa8 = v8273;

    // 0x1803903d5: movups xmmword ptr [rsp + 0x180], xmm0
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x1803903dd: mov qword ptr [rsp + 0x190], r10
    *(uint64_t*)0x7fff001fefc0 = v8277;

    // 0x180228b29: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v8942;

    // 0x180393960: test rax, rax
    *(bytes<0>*)<sym> = v8964;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t475;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe7df = v8349;
    *(uint8_t*)0x7fff001fe7de = v8350;
    *(uint8_t*)0x7fff001fe7dd = v8351;
    *(uint8_t*)0x7fff001fe7dc = v8352;
    *(uint8_t*)0x7fff001fe7db = v8353;
    *(uint8_t*)0x7fff001fe7da = v8354;
    *(uint8_t*)0x7fff001fe7d9 = v8355;
    *(uint8_t*)0x7fff001fe7d7 = v8311;
    *(uint8_t*)0x7fff001fe7d6 = v8312;
    *(uint8_t*)0x7fff001fe7d5 = v8313;
    *(uint8_t*)0x7fff001fe7d4 = v8314;
    *(uint8_t*)0x7fff001fe7d3 = v8315;
    *(uint8_t*)0x7fff001fe7d2 = v8316;
    *(uint8_t*)0x7fff001fe7d1 = v8317;
    *(uint128_t*)0x7fff001fe7d0 = v8997;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t476;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe80f = v8420;
    *(uint8_t*)0x7fff001fe80e = v8421;
    *(uint8_t*)0x7fff001fe80d = v8422;
    *(uint8_t*)0x7fff001fe80c = v8423;
    *(uint8_t*)0x7fff001fe80b = v8424;
    *(uint8_t*)0x7fff001fe80a = v8425;
    *(uint8_t*)0x7fff001fe809 = v8426;
    *(uint8_t*)0x7fff001fe808 = v8427;
    *(uint8_t*)0x7fff001fe807 = v8401;
    *(uint8_t*)0x7fff001fe806 = v8402;
    *(uint8_t*)0x7fff001fe805 = v8403;
    *(uint8_t*)0x7fff001fe804 = v8404;
    *(uint8_t*)0x7fff001fe803 = v8405;
    *(uint8_t*)0x7fff001fe802 = v8406;
    *(uint8_t*)0x7fff001fe801 = v8407;
    *(uint128_t*)0x7fff001fe800 = v9112;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t477;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe84f = v8541;
    *(uint8_t*)0x7fff001fe84e = v8542;
    *(uint8_t*)0x7fff001fe84d = v8543;
    *(uint8_t*)0x7fff001fe84c = v8544;
    *(uint8_t*)0x7fff001fe84b = v8545;
    *(uint8_t*)0x7fff001fe84a = v8546;
    *(uint8_t*)0x7fff001fe849 = v8547;
    *(uint8_t*)0x7fff001fe847 = v8530;
    *(uint8_t*)0x7fff001fe846 = v8531;
    *(uint8_t*)0x7fff001fe845 = v8532;
    *(uint8_t*)0x7fff001fe844 = v8533;
    *(uint8_t*)0x7fff001fe843 = v8534;
    *(uint8_t*)0x7fff001fe842 = v8535;
    *(uint8_t*)0x7fff001fe841 = v8536;
    *(uint128_t*)0x7fff001fe840 = v9265;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t478;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe86f = v8582;
    *(uint8_t*)0x7fff001fe86e = v8583;
    *(uint8_t*)0x7fff001fe86d = v8584;
    *(uint8_t*)0x7fff001fe86c = v8585;
    *(uint8_t*)0x7fff001fe86b = v8586;
    *(uint8_t*)0x7fff001fe86a = v8587;
    *(uint8_t*)0x7fff001fe869 = v8588;
    *(uint8_t*)0x7fff001fe867 = v8563;
    *(uint8_t*)0x7fff001fe866 = v8564;
    *(uint8_t*)0x7fff001fe865 = v8565;
    *(uint8_t*)0x7fff001fe864 = v8566;
    *(uint8_t*)0x7fff001fe863 = v8567;
    *(uint8_t*)0x7fff001fe862 = v8568;
    *(uint8_t*)0x7fff001fe861 = v8569;
    *(uint128_t*)0x7fff001fe860 = v9342;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t479;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe88f = v8637;
    *(uint8_t*)0x7fff001fe88e = v8638;
    *(uint8_t*)0x7fff001fe88d = v8639;
    *(uint8_t*)0x7fff001fe88c = v8640;
    *(uint8_t*)0x7fff001fe88b = v8641;
    *(uint8_t*)0x7fff001fe88a = v8642;
    *(uint8_t*)0x7fff001fe889 = v8643;
    *(uint8_t*)0x7fff001fe887 = v8612;
    *(uint8_t*)0x7fff001fe886 = v8613;
    *(uint8_t*)0x7fff001fe885 = v8614;
    *(uint8_t*)0x7fff001fe884 = v8615;
    *(uint8_t*)0x7fff001fe883 = v8616;
    *(uint8_t*)0x7fff001fe882 = v8617;
    *(uint8_t*)0x7fff001fe881 = v8618;
    *(uint128_t*)0x7fff001fe880 = v9419;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t480;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe89f = v8670;
    *(uint8_t*)0x7fff001fe89e = v8671;
    *(uint8_t*)0x7fff001fe89d = v8672;
    *(uint8_t*)0x7fff001fe89c = v8673;
    *(uint8_t*)0x7fff001fe89b = v8674;
    *(uint8_t*)0x7fff001fe89a = v8675;
    *(uint8_t*)0x7fff001fe899 = v8676;
    *(uint8_t*)0x7fff001fe897 = v8651;
    *(uint8_t*)0x7fff001fe896 = v8652;
    *(uint8_t*)0x7fff001fe895 = v8653;
    *(uint8_t*)0x7fff001fe894 = v8654;
    *(uint8_t*)0x7fff001fe893 = v8655;
    *(uint8_t*)0x7fff001fe892 = v8656;
    *(uint8_t*)0x7fff001fe891 = v8657;
    *(uint128_t*)0x7fff001fe890 = v9458;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t481;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe8bf = v8700;
    *(uint8_t*)0x7fff001fe8be = v8701;
    *(uint8_t*)0x7fff001fe8bd = v8702;
    *(uint8_t*)0x7fff001fe8bc = v8703;
    *(uint8_t*)0x7fff001fe8bb = v8704;
    *(uint8_t*)0x7fff001fe8ba = v8705;
    *(uint8_t*)0x7fff001fe8b9 = v8706;
    *(uint8_t*)0x7fff001fe8b7 = v8681;
    *(uint8_t*)0x7fff001fe8b6 = v8682;
    *(uint8_t*)0x7fff001fe8b5 = v8683;
    *(uint8_t*)0x7fff001fe8b4 = v8684;
    *(uint8_t*)0x7fff001fe8b3 = v8685;
    *(uint8_t*)0x7fff001fe8b2 = v8686;
    *(uint8_t*)0x7fff001fe8b1 = v8687;
    *(uint128_t*)0x7fff001fe8b0 = v9535;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;
    *(bytes<0>*)<sym> = 0xffffffffffffff70;
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t482;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe8ef = v8760;
    *(uint8_t*)0x7fff001fe8ee = v8761;
    *(uint8_t*)0x7fff001fe8ed = v8762;
    *(uint8_t*)0x7fff001fe8ec = v8763;
    *(uint8_t*)0x7fff001fe8eb = v8764;
    *(uint8_t*)0x7fff001fe8ea = v8765;
    *(uint8_t*)0x7fff001fe8e9 = v8766;
    *(uint8_t*)0x7fff001fe8e7 = v8741;
    *(uint8_t*)0x7fff001fe8e6 = v8742;
    *(uint8_t*)0x7fff001fe8e5 = v8743;
    *(uint8_t*)0x7fff001fe8e4 = v8744;
    *(uint8_t*)0x7fff001fe8e3 = v8745;
    *(uint8_t*)0x7fff001fe8e2 = v8746;
    *(uint8_t*)0x7fff001fe8e1 = v8747;
    *(uint128_t*)0x7fff001fe8e0 = v9650;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fe8f0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t483;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe90f = v8809;
    *(uint8_t*)0x7fff001fe90e = v8810;
    *(uint8_t*)0x7fff001fe90d = v8811;
    *(uint8_t*)0x7fff001fe90c = v8812;
    *(uint8_t*)0x7fff001fe90b = v8813;
    *(uint8_t*)0x7fff001fe90a = v8814;
    *(uint8_t*)0x7fff001fe909 = v8815;
    *(uint8_t*)0x7fff001fe908 = v8816;
    *(uint8_t*)0x7fff001fe907 = v8790;
    *(uint8_t*)0x7fff001fe906 = v8791;
    *(uint8_t*)0x7fff001fe905 = v8792;
    *(uint8_t*)0x7fff001fe904 = v8793;
    *(uint8_t*)0x7fff001fe903 = v8794;
    *(uint8_t*)0x7fff001fe902 = v8795;
    *(uint8_t*)0x7fff001fe901 = v8796;
    *(uint128_t*)0x7fff001fe900 = v9727;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t484;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe93f = v8858;
    *(uint8_t*)0x7fff001fe93e = v8859;
    *(uint8_t*)0x7fff001fe93d = v8860;
    *(uint8_t*)0x7fff001fe93c = v8861;
    *(uint8_t*)0x7fff001fe93b = v8862;
    *(uint8_t*)0x7fff001fe93a = v8863;
    *(uint8_t*)0x7fff001fe939 = v8864;
    *(uint8_t*)0x7fff001fe937 = v8839;
    *(uint8_t*)0x7fff001fe936 = v8840;
    *(uint8_t*)0x7fff001fe935 = v8841;
    *(uint8_t*)0x7fff001fe934 = v8842;
    *(uint8_t*)0x7fff001fe933 = v8843;
    *(uint8_t*)0x7fff001fe932 = v8844;
    *(uint8_t*)0x7fff001fe931 = v8845;
    *(uint128_t*)0x7fff001fe930 = v9842;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t485;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe94f = v8888;
    *(uint8_t*)0x7fff001fe94e = v8889;
    *(uint8_t*)0x7fff001fe94d = v8890;
    *(uint8_t*)0x7fff001fe94c = v8891;
    *(uint8_t*)0x7fff001fe94b = v8892;
    *(uint8_t*)0x7fff001fe94a = v8893;
    *(uint8_t*)0x7fff001fe949 = v8894;
    *(uint8_t*)0x7fff001fe947 = v8869;
    *(uint8_t*)0x7fff001fe946 = v8870;
    *(uint8_t*)0x7fff001fe945 = v8871;
    *(uint8_t*)0x7fff001fe944 = v8872;
    *(uint8_t*)0x7fff001fe943 = v8873;
    *(uint8_t*)0x7fff001fe942 = v8874;
    *(uint8_t*)0x7fff001fe941 = v8875;
    *(uint128_t*)0x7fff001fe940 = v9881;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fe950 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181434340: mov qword ptr [rcx - 8], r15
    *(uint8_t*)0x7fff001feff7 = t486;
    *(uint8_t*)0x7fff001feff6 = t487;
    *(uint8_t*)0x7fff001feff5 = t488;
    *(uint8_t*)0x7fff001feff4 = t489;
    *(uint8_t*)0x7fff001feff3 = t490;
    *(uint8_t*)0x7fff001feff2 = t491;
    *(uint8_t*)0x7fff001feff1 = t492;
    *(uint64_t*)0x7fff001feff0 = v10001;

    // 0x181434344: mov qword ptr [rcx - 0x10], r9
    *(uint8_t*)0x7fff001fefef = t493;
    *(uint8_t*)0x7fff001fefee = t494;
    *(uint8_t*)0x7fff001fefed = t495;
    *(uint8_t*)0x7fff001fefec = t496;
    *(uint8_t*)0x7fff001fefeb = t497;
    *(uint8_t*)0x7fff001fefea = t498;
    *(uint8_t*)0x7fff001fefe9 = t499;
    *(uint64_t*)0x7fff001fefe8 = v9985;

    // 0x181434348: mov qword ptr [rcx - 0x18], r10
    *(uint8_t*)0x7fff001fefe7 = t500;
    *(uint8_t*)0x7fff001fefe6 = t501;
    *(uint8_t*)0x7fff001fefe5 = t502;
    *(uint8_t*)0x7fff001fefe4 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v9987;

    // 0x18143434c: mov qword ptr [rcx - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t507;
    *(uint8_t*)0x7fff001fefde = t508;
    *(uint8_t*)0x7fff001fefdd = t509;
    *(uint8_t*)0x7fff001fefdc = t510;
    *(uint8_t*)0x7fff001fefdb = t511;
    *(uint8_t*)0x7fff001fefda = t512;
    *(uint8_t*)0x7fff001fefd9 = t513;
    *(uint64_t*)0x7fff001fefd8 = v9997;

    // 0x181434350: mov qword ptr [rcx - 0x28], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x60;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x4;
    *(uint64_t*)0x7fff001fefd0 = v9993;

    // 0x181434354: mov qword ptr [rcx - 0x30], rsi
    *(uint8_t*)0x7fff001fefcf = t514;
    *(uint8_t*)0x7fff001fefce = t515;
    *(uint8_t*)0x7fff001fefcd = t516;
    *(uint8_t*)0x7fff001fefcc = t517;
    *(uint8_t*)0x7fff001fefcb = t518;
    *(uint8_t*)0x7fff001fefca = t519;
    *(uint8_t*)0x7fff001fefc9 = t520;
    *(uint64_t*)0x7fff001fefc8 = v9995;

    // 0x181434358: mov qword ptr [rcx - 0x38], r8
    *(uint8_t*)0x7fff001fefc7 = t521;
    *(uint8_t*)0x7fff001fefc6 = t522;
    *(uint8_t*)0x7fff001fefc5 = t523;
    *(uint8_t*)0x7fff001fefc4 = t524;
    *(uint8_t*)0x7fff001fefc3 = t525;
    *(uint8_t*)0x7fff001fefc2 = t526;
    *(uint8_t*)0x7fff001fefc1 = t527;
    *(uint64_t*)0x7fff001fefc0 = v9977;

    // 0x18143435c: mov qword ptr [rcx - 0x40], r11
    *(uint8_t*)0x7fff001fefbf = t528;
    *(uint8_t*)0x7fff001fefbe = t529;
    *(uint8_t*)0x7fff001fefbd = t530;
    *(uint8_t*)0x7fff001fefbc = t531;
    *(uint8_t*)0x7fff001fefbb = t532;
    *(uint8_t*)0x7fff001fefba = t533;
    *(uint8_t*)0x7fff001fefb9 = t534;
    *(uint64_t*)0x7fff001fefb8 = v9991;

    // 0x181434360: movups xmmword ptr [rcx - 0x58], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x181434367: mov qword ptr [rcx - 0x88], rdi
    *(uint8_t*)0x7fff001fef77 = t535;
    *(uint8_t*)0x7fff001fef76 = t536;
    *(uint8_t*)0x7fff001fef75 = t537;
    *(uint8_t*)0x7fff001fef74 = t538;
    *(uint8_t*)0x7fff001fef73 = t539;
    *(uint8_t*)0x7fff001fef72 = t540;
    *(uint8_t*)0x7fff001fef71 = t541;
    *(uint64_t*)0x7fff001fef70 = v9981;

    // 0x181434372: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fe7d0 = v10110;

    // 0x18143438e: cmp r8, r9
    *(bytes<0>*)<sym> = v10110;

    // 0x181434395: mov qword ptr [r12 + 0x70], rdi
    *(uint8_t*)0x7fff001fe847 = t542;
    *(uint8_t*)0x7fff001fe846 = t543;
    *(uint8_t*)0x7fff001fe845 = t544;
    *(uint8_t*)0x7fff001fe844 = t545;
    *(uint8_t*)0x7fff001fe843 = t546;
    *(uint8_t*)0x7fff001fe842 = t547;
    *(uint8_t*)0x7fff001fe841 = t548;
    *(uint64_t*)0x7fff001fe840 = v10163;

    // 0x18143439e: mov qword ptr [r12 + 0x78], r11
    *(uint8_t*)0x7fff001fe84f = t549;
    *(uint8_t*)0x7fff001fe84e = t550;
    *(uint8_t*)0x7fff001fe84d = t551;
    *(uint8_t*)0x7fff001fe84c = t552;
    *(uint8_t*)0x7fff001fe84b = t553;
    *(uint8_t*)0x7fff001fe84a = t554;
    *(uint8_t*)0x7fff001fe849 = t555;
    *(uint64_t*)0x7fff001fe848 = v10176;

    // 0x1814343a3: mov qword ptr [r12 + 0xb0], rdx
    *(uint8_t*)0x7fff001fe887 = t556;
    *(uint8_t*)0x7fff001fe886 = t557;
    *(uint8_t*)0x7fff001fe885 = t558;
    *(uint8_t*)0x7fff001fe884 = t559;
    *(uint8_t*)0x7fff001fe883 = t560;
    *(uint8_t*)0x7fff001fe882 = t561;
    *(uint8_t*)0x7fff001fe881 = t562;
    *(uint64_t*)0x7fff001fe880 = v9983;

    // 0x1814343ab: mov qword ptr [r12 + 0xe8], r9
    *(uint64_t*)0x7fff001fe8b8 = v10123;

    // 0x1814343b7: mov qword ptr [r12 + 0x118], r10
    *(uint8_t*)0x7fff001fe8ef = t563;
    *(uint8_t*)0x7fff001fe8ee = t564;
    *(uint8_t*)0x7fff001fe8ed = t565;
    *(uint8_t*)0x7fff001fe8ec = t566;
    *(uint8_t*)0x7fff001fe8eb = t567;
    *(uint8_t*)0x7fff001fe8ea = t568;
    *(uint8_t*)0x7fff001fe8e9 = t569;
    *(uint64_t*)0x7fff001fe8e8 = v10211;

    // 0x1814343bf: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fe940 = v10147;

    // 0x180c9aa76: movups xmmword ptr [rcx + 0x540], xmm0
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

    // 0x180c9aa7d: mov qword ptr [rcx + 0x550], 0
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = 0x0;

    // 0x180c9aa88: movups xmmword ptr [r12 + 0x178], xmm0
    *(uint128_t*)0x7fff001fe948 = 0x0;

    // 0x180c9aaa4: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fe968 = v10317;

    // 0x1803b704c: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fe960 = v10343;

    // 0x180189a59: mov qword ptr [rcx - 0x20], 0xeacb461
    *(uint8_t*)0x7fff001fe9f7 = 0x0;
    *(uint8_t*)0x7fff001fe9f6 = 0x0;
    *(uint8_t*)0x7fff001fe9f5 = 0x0;
    *(uint8_t*)0x7fff001fe9f4 = 0x0;
    *(uint8_t*)0x7fff001fe9f3 = 0xe;
    *(uint8_t*)0x7fff001fe9f2 = 0xac;
    *(uint8_t*)0x7fff001fe9f1 = 0xb4;
    *(uint64_t*)0x7fff001fe9f0 = 0xeacb461;

    // 0x180189a65: mov qword ptr [rax + 0x345907], rcx
    *(uint64_t*)0x180340f70 = v10386;

    // 0x180189a6c: mov qword ptr [r12 + 0x30], 0
    *(uint64_t*)0x7fff001fe800 = 0x0;

    // 0x180189a7e: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001fe84f = t570;
    *(uint8_t*)0x7fff001fe84e = t571;
    *(uint8_t*)0x7fff001fe84d = t572;
    *(uint8_t*)0x7fff001fe84c = t573;
    *(uint8_t*)0x7fff001fe84b = t574;
    *(uint8_t*)0x7fff001fe84a = t575;
    *(uint8_t*)0x7fff001fe849 = t576;
    *(uint64_t*)0x7fff001fe848 = v10364;

    // 0x180189a83: mov qword ptr [r12 + 0x118], rsi
    *(uint64_t*)0x7fff001fe8e8 = v10373;

    // 0x180189a8b: mov qword ptr [r12 + 0x168], rcx
    *(uint64_t*)0x7fff001fe938 = v10386;

    // 0x1803d6654: call 0x180177340
    *(uint8_t*)0x7fff001fe98f = 0x0;
    *(uint8_t*)0x7fff001fe98e = 0x0;
    *(uint8_t*)0x7fff001fe98d = 0x0;
    *(uint8_t*)0x7fff001fe98c = 0x1;
    *(uint8_t*)0x7fff001fe98b = 0x80;
    *(uint8_t*)0x7fff001fe98a = 0x3d;
    *(uint8_t*)0x7fff001fe989 = 0x66;
    *(uint64_t*)0x7fff001fe988 = 0x1803d6659;

    // 0x180391f03: call 0x1803902dd
    *(uint64_t*)0x7fff001fe7c0 = 0x180391f08;

    // 0x1803902dd: mov qword ptr [rsp + 8], rdi
    *(uint64_t*)0x7fff001fe7c8 = v10483;

    // 0x1803902e2: push rax
    *(uint64_t*)0x7fff001fe7b8 = v10537;

    // 0x1803902e5: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fe7d0 = v10611;

    // 0x1803902eb: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fe7d8 = 0x0;

    // 0x1803902f0: movups xmmword ptr [rsp + 0x28], xmm3
    *(uint128_t*)0x7fff001fe7e8 = 0x0;

    // 0x1803902f5: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fe7f8 = v10489;

    // 0x1803903eb: push rax
    *(uint64_t*)0x7fff001fe7b0 = v10625;

    // 0x1803903ec: push rbx
    *(uint64_t*)0x7fff001fe7a8 = v10517;

    // 0x1803903fd: mov qword ptr [rsp + 0x68], rbx
    *(uint64_t*)0x7fff001fe810 = v10736;

    // 0x180390305: movups xmmword ptr [rsp + 0x58], xmm8
    *(uint128_t*)0x7fff001fe818 = 0x0;

    // 0x18039030b: movups xmmword ptr [rsp + 0x68], xmm7
    *(uint128_t*)0x7fff001fe828 = 0x0;

    // 0x180390310: mov qword ptr [rsp + 0x78], rcx
    *(uint64_t*)0x7fff001fe838 = v10497;

    // 0x180390315: mov qword ptr [rsp + 0x80], rdx
    *(uint8_t*)0x7fff001fe847 = t577;
    *(uint8_t*)0x7fff001fe846 = t578;
    *(uint8_t*)0x7fff001fe845 = t579;
    *(uint8_t*)0x7fff001fe844 = t580;
    *(uint8_t*)0x7fff001fe843 = t581;
    *(uint8_t*)0x7fff001fe842 = t582;
    *(uint8_t*)0x7fff001fe841 = t583;
    *(uint64_t*)0x7fff001fe840 = v10499;

    // 0x18039031d: mov qword ptr [rsp + 0x88], r11
    *(uint64_t*)0x7fff001fe848 = v10501;

    // 0x18039032e: mov qword ptr [rsp + 0xa0], r15
    *(uint8_t*)0x7fff001fe867 = t584;
    *(uint8_t*)0x7fff001fe866 = t585;
    *(uint8_t*)0x7fff001fe865 = t586;
    *(uint8_t*)0x7fff001fe864 = t587;
    *(uint8_t*)0x7fff001fe863 = t588;
    *(uint8_t*)0x7fff001fe862 = t589;
    *(uint8_t*)0x7fff001fe861 = t590;
    *(uint64_t*)0x7fff001fe860 = v10505;

    // 0x180390336: movups xmmword ptr [rsp + 0xa8], xmm13
    *(uint128_t*)0x7fff001fe868 = 0x0;

    // 0x18039033f: mov qword ptr [rsp + 0xb8], r14
    *(uint8_t*)0x7fff001fe87f = t591;
    *(uint8_t*)0x7fff001fe87e = t592;
    *(uint8_t*)0x7fff001fe87d = t593;
    *(uint8_t*)0x7fff001fe87c = t594;
    *(uint8_t*)0x7fff001fe87b = t595;
    *(uint8_t*)0x7fff001fe87a = t596;
    *(uint8_t*)0x7fff001fe879 = t597;
    *(uint64_t*)0x7fff001fe878 = v10509;

    // 0x180390347: push rax
    *(uint64_t*)0x7fff001fe7b8 = v10752;

    // 0x180390350: mov qword ptr [rsp + 0xc8], rax
    *(uint64_t*)0x7fff001fe880 = v10900;

    // 0x180390359: mov qword ptr [rsp + 0xc8], r9
    *(uint8_t*)0x7fff001fe88f = t598;
    *(uint8_t*)0x7fff001fe88e = t599;
    *(uint8_t*)0x7fff001fe88d = t600;
    *(uint8_t*)0x7fff001fe88c = t601;
    *(uint8_t*)0x7fff001fe88b = t602;
    *(uint8_t*)0x7fff001fe88a = t603;
    *(uint8_t*)0x7fff001fe889 = t604;
    *(uint64_t*)0x7fff001fe888 = v10511;

    // 0x180390372: mov qword ptr [rsp + 0xf0], rbx
    *(uint64_t*)0x7fff001fe8b0 = v10749;

    // 0x18039037a: mov qword ptr [rsp + 0xf8], r12
    *(uint64_t*)0x7fff001fe8b8 = v10519;

    // 0x180390382: movups xmmword ptr [rsp + 0x100], xmm15
    *(uint128_t*)0x7fff001fe8c0 = 0x0;

    // 0x18039038b: movups xmmword ptr [rsp + 0x110], xmm5
    *(uint128_t*)0x7fff001fe8d0 = 0x0;

    // 0x180390393: mov qword ptr [rsp + 0x120], rsi
    *(uint64_t*)0x7fff001fe8e0 = v10525;

    // 0x18039039b: movups xmmword ptr [rsp + 0x128], xmm9
    *(uint8_t*)0x7fff001fe8f7 = 0x0;
    *(uint8_t*)0x7fff001fe8f6 = 0x0;
    *(uint8_t*)0x7fff001fe8f5 = 0x0;
    *(uint8_t*)0x7fff001fe8f4 = 0x0;
    *(uint8_t*)0x7fff001fe8f3 = 0x0;
    *(uint8_t*)0x7fff001fe8f2 = 0x0;
    *(uint8_t*)0x7fff001fe8f1 = 0x0;
    *(uint128_t*)0x7fff001fe8e8 = 0x0;

    // 0x1803903a4: mov qword ptr [rsp + 0x138], r13
    *(uint8_t*)0x7fff001fe8ff = t605;
    *(uint8_t*)0x7fff001fe8fe = t606;
    *(uint8_t*)0x7fff001fe8fd = t607;
    *(uint8_t*)0x7fff001fe8fc = t608;
    *(uint8_t*)0x7fff001fe8fb = t609;
    *(uint8_t*)0x7fff001fe8fa = t610;
    *(uint8_t*)0x7fff001fe8f9 = t611;
    *(uint64_t*)0x7fff001fe8f8 = v10529;

    // 0x1803903ac: movups xmmword ptr [rsp + 0x140], xmm1
    *(uint8_t*)0x7fff001fe90f = 0x0;
    *(uint8_t*)0x7fff001fe90e = 0x0;
    *(uint8_t*)0x7fff001fe90d = 0x0;
    *(uint8_t*)0x7fff001fe90c = 0x0;
    *(uint8_t*)0x7fff001fe90b = 0x0;
    *(uint8_t*)0x7fff001fe90a = 0x0;
    *(uint8_t*)0x7fff001fe909 = 0x0;
    *(uint8_t*)0x7fff001fe908 = 0x0;
    *(uint8_t*)0x7fff001fe907 = 0x0;
    *(uint8_t*)0x7fff001fe906 = 0x0;
    *(uint8_t*)0x7fff001fe905 = 0x0;
    *(uint8_t*)0x7fff001fe904 = 0x0;
    *(uint8_t*)0x7fff001fe903 = 0x0;
    *(uint8_t*)0x7fff001fe902 = 0x0;
    *(uint8_t*)0x7fff001fe901 = 0x0;
    *(uint128_t*)0x7fff001fe900 = 0x0;

    // 0x1803903b4: movups xmmword ptr [rsp + 0x150], xmm6
    *(uint8_t*)0x7fff001fe913 = 0x0;
    *(uint8_t*)0x7fff001fe912 = 0x0;
    *(uint8_t*)0x7fff001fe911 = 0x0;
    *(uint128_t*)0x7fff001fe910 = 0x0;

    // 0x1803903bc: movups xmmword ptr [rsp + 0x160], xmm12
    *(uint8_t*)0x7fff001fe92f = 0x0;
    *(uint8_t*)0x7fff001fe92e = 0x0;
    *(uint8_t*)0x7fff001fe92d = 0x0;
    *(uint8_t*)0x7fff001fe92c = 0x0;
    *(uint8_t*)0x7fff001fe92b = 0x0;
    *(uint8_t*)0x7fff001fe92a = 0x0;
    *(uint8_t*)0x7fff001fe929 = 0x0;
    *(uint8_t*)0x7fff001fe928 = 0x0;
    *(uint8_t*)0x7fff001fe927 = 0x0;
    *(uint8_t*)0x7fff001fe926 = 0x0;
    *(uint8_t*)0x7fff001fe925 = 0x0;
    *(uint8_t*)0x7fff001fe924 = 0x0;
    *(uint8_t*)0x7fff001fe923 = 0x0;
    *(uint8_t*)0x7fff001fe922 = 0x0;
    *(uint8_t*)0x7fff001fe921 = 0x0;
    *(uint128_t*)0x7fff001fe920 = 0x0;

    // 0x1803903c5: mov qword ptr [rsp + 0x170], rax
    *(uint8_t*)0x7fff001fe937 = 0x0;
    *(uint8_t*)0x7fff001fe936 = 0x0;
    *(uint8_t*)0x7fff001fe935 = 0x7f;
    *(uint8_t*)0x7fff001fe934 = 0xff;
    *(uint8_t*)0x7fff001fe933 = 0x0;
    *(uint8_t*)0x7fff001fe932 = 0x1f;
    *(uint8_t*)0x7fff001fe931 = 0xe9;
    *(uint64_t*)0x7fff001fe930 = v10913;

    // 0x1803903cd: mov qword ptr [rsp + 0x178], rbp
    *(uint8_t*)0x7fff001fe93f = 0x0;
    *(uint8_t*)0x7fff001fe93e = 0x0;
    *(uint8_t*)0x7fff001fe93d = 0x7f;
    *(uint8_t*)0x7fff001fe93c = 0xff;
    *(uint8_t*)0x7fff001fe93b = 0x0;
    *(uint8_t*)0x7fff001fe93a = 0x1f;
    *(uint8_t*)0x7fff001fe939 = 0xea;
    *(uint64_t*)0x7fff001fe938 = v10539;

    // 0x1803903d5: movups xmmword ptr [rsp + 0x180], xmm0
    *(uint128_t*)0x7fff001fe940 = 0x0;

    // 0x1803903dd: mov qword ptr [rsp + 0x190], r10
    *(uint64_t*)0x7fff001fe950 = v10543;

    // 0x18002219b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fe960 = v11208;

    // 0x180393960: test rax, rax
    *(bytes<0>*)<sym> = v11230;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe73f = 0x0;
    *(uint8_t*)0x7fff001fe73e = 0x0;
    *(uint8_t*)0x7fff001fe73d = 0x0;
    *(uint8_t*)0x7fff001fe73c = 0x0;
    *(uint8_t*)0x7fff001fe73b = 0x0;
    *(uint8_t*)0x7fff001fe73a = 0x0;
    *(uint8_t*)0x7fff001fe739 = 0x0;
    *(uint8_t*)0x7fff001fe738 = 0x16;
    *(uint8_t*)0x7fff001fe737 = 0x0;
    *(uint8_t*)0x7fff001fe736 = 0x0;
    *(uint8_t*)0x7fff001fe735 = 0x0;
    *(uint8_t*)0x7fff001fe734 = 0x0;
    *(uint8_t*)0x7fff001fe733 = 0x0;
    *(uint8_t*)0x7fff001fe732 = 0x0;
    *(uint8_t*)0x7fff001fe731 = 0x0;
    *(uint128_t*)0x7fff001fe730 = 0x160000000000000000;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe74f = 0x0;
    *(uint8_t*)0x7fff001fe74e = 0x0;
    *(uint8_t*)0x7fff001fe74d = 0x0;
    *(uint8_t*)0x7fff001fe74c = 0x0;
    *(uint8_t*)0x7fff001fe74b = 0x0;
    *(uint8_t*)0x7fff001fe74a = 0x0;
    *(uint8_t*)0x7fff001fe749 = 0x0;
    *(uint8_t*)0x7fff001fe748 = 0x0;
    *(uint8_t*)0x7fff001fe747 = 0x0;
    *(uint8_t*)0x7fff001fe746 = 0x0;
    *(uint8_t*)0x7fff001fe745 = 0x0;
    *(uint8_t*)0x7fff001fe744 = 0x0;
    *(uint8_t*)0x7fff001fe743 = 0x0;
    *(uint8_t*)0x7fff001fe742 = 0x0;
    *(uint8_t*)0x7fff001fe741 = 0x0;
    *(uint128_t*)0x7fff001fe740 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe75f = 0x0;
    *(uint8_t*)0x7fff001fe75e = 0x0;
    *(uint8_t*)0x7fff001fe75d = 0x0;
    *(uint8_t*)0x7fff001fe75c = 0x0;
    *(uint8_t*)0x7fff001fe75b = 0x0;
    *(uint8_t*)0x7fff001fe75a = 0x0;
    *(uint8_t*)0x7fff001fe759 = 0x0;
    *(uint8_t*)0x7fff001fe758 = 0x0;
    *(uint8_t*)0x7fff001fe757 = 0x0;
    *(uint8_t*)0x7fff001fe756 = 0x0;
    *(uint8_t*)0x7fff001fe755 = 0x0;
    *(uint8_t*)0x7fff001fe754 = 0x0;
    *(uint8_t*)0x7fff001fe753 = 0x0;
    *(uint8_t*)0x7fff001fe752 = 0x0;
    *(uint8_t*)0x7fff001fe751 = 0x0;
    *(uint128_t*)0x7fff001fe750 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe76f = 0x0;
    *(uint8_t*)0x7fff001fe76e = 0x0;
    *(uint8_t*)0x7fff001fe76d = 0x0;
    *(uint8_t*)0x7fff001fe76c = 0x0;
    *(uint8_t*)0x7fff001fe76b = 0x0;
    *(uint8_t*)0x7fff001fe76a = 0x0;
    *(uint8_t*)0x7fff001fe769 = 0x0;
    *(uint8_t*)0x7fff001fe768 = 0x0;
    *(uint8_t*)0x7fff001fe767 = 0x0;
    *(uint8_t*)0x7fff001fe766 = 0x0;
    *(uint8_t*)0x7fff001fe765 = 0x0;
    *(uint8_t*)0x7fff001fe764 = 0x0;
    *(uint8_t*)0x7fff001fe763 = 0x0;
    *(uint8_t*)0x7fff001fe762 = 0x0;
    *(uint8_t*)0x7fff001fe761 = 0x0;
    *(uint128_t*)0x7fff001fe760 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe77f = 0x0;
    *(uint8_t*)0x7fff001fe77e = 0x0;
    *(uint8_t*)0x7fff001fe77d = 0x0;
    *(uint8_t*)0x7fff001fe77c = 0x1;
    *(uint8_t*)0x7fff001fe77b = 0x7f;
    *(uint8_t*)0x7fff001fe77a = 0xff;
    *(uint8_t*)0x7fff001fe779 = 0xb6;
    *(uint8_t*)0x7fff001fe778 = 0x69;
    *(uint8_t*)0x7fff001fe777 = 0x0;
    *(uint8_t*)0x7fff001fe776 = 0x0;
    *(uint8_t*)0x7fff001fe775 = 0x0;
    *(uint8_t*)0x7fff001fe774 = 0x0;
    *(uint8_t*)0x7fff001fe773 = 0x0;
    *(uint8_t*)0x7fff001fe772 = 0x0;
    *(uint8_t*)0x7fff001fe771 = 0x0;
    *(uint128_t*)0x7fff001fe770 = 0x17fffb6690000000000000000;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe78f = 0x0;
    *(uint8_t*)0x7fff001fe78e = 0x0;
    *(uint8_t*)0x7fff001fe78d = 0x0;
    *(uint8_t*)0x7fff001fe78c = 0x0;
    *(uint8_t*)0x7fff001fe78b = 0x0;
    *(uint8_t*)0x7fff001fe78a = 0x0;
    *(uint8_t*)0x7fff001fe789 = 0x0;
    *(uint8_t*)0x7fff001fe788 = 0x0;
    *(uint8_t*)0x7fff001fe787 = 0x0;
    *(uint8_t*)0x7fff001fe786 = 0x0;
    *(uint8_t*)0x7fff001fe785 = 0x0;
    *(uint8_t*)0x7fff001fe784 = 0x0;
    *(uint8_t*)0x7fff001fe783 = 0x0;
    *(uint8_t*)0x7fff001fe782 = 0x0;
    *(uint8_t*)0x7fff001fe781 = 0x0;
    *(uint128_t*)0x7fff001fe780 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe79f = 0x0;
    *(uint8_t*)0x7fff001fe79e = 0x0;
    *(uint8_t*)0x7fff001fe79d = 0x0;
    *(uint8_t*)0x7fff001fe79c = 0x0;
    *(uint8_t*)0x7fff001fe79b = 0x0;
    *(uint8_t*)0x7fff001fe79a = 0x0;
    *(uint8_t*)0x7fff001fe799 = 0x0;
    *(uint8_t*)0x7fff001fe798 = 0x0;
    *(uint8_t*)0x7fff001fe797 = 0x0;
    *(uint8_t*)0x7fff001fe796 = 0x0;
    *(uint8_t*)0x7fff001fe795 = 0x0;
    *(uint8_t*)0x7fff001fe794 = 0x0;
    *(uint8_t*)0x7fff001fe793 = 0x0;
    *(uint8_t*)0x7fff001fe792 = 0x0;
    *(uint8_t*)0x7fff001fe791 = 0x0;
    *(uint128_t*)0x7fff001fe790 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t612;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe7af = v10807;
    *(uint8_t*)0x7fff001fe7ae = v10808;
    *(uint8_t*)0x7fff001fe7ad = v10809;
    *(uint8_t*)0x7fff001fe7ac = v10810;
    *(uint8_t*)0x7fff001fe7ab = v10811;
    *(uint8_t*)0x7fff001fe7aa = v10812;
    *(uint8_t*)0x7fff001fe7a9 = v10813;
    *(uint8_t*)0x7fff001fe7a7 = v10796;
    *(uint8_t*)0x7fff001fe7a6 = v10797;
    *(uint8_t*)0x7fff001fe7a5 = v10798;
    *(uint8_t*)0x7fff001fe7a4 = v10799;
    *(uint8_t*)0x7fff001fe7a3 = v10800;
    *(uint8_t*)0x7fff001fe7a2 = v10801;
    *(uint8_t*)0x7fff001fe7a1 = v10802;
    *(uint128_t*)0x7fff001fe7a0 = v11529;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe7bf = 0x0;
    *(uint8_t*)0x7fff001fe7be = 0x0;
    *(uint8_t*)0x7fff001fe7bd = 0x0;
    *(uint8_t*)0x7fff001fe7bc = 0x0;
    *(uint8_t*)0x7fff001fe7bb = 0x0;
    *(uint8_t*)0x7fff001fe7ba = 0x0;
    *(uint8_t*)0x7fff001fe7b9 = 0x0;
    *(uint8_t*)0x7fff001fe7b7 = 0x0;
    *(uint8_t*)0x7fff001fe7b6 = 0x0;
    *(uint8_t*)0x7fff001fe7b5 = 0x0;
    *(uint8_t*)0x7fff001fe7b4 = 0x0;
    *(uint8_t*)0x7fff001fe7b3 = 0x0;
    *(uint8_t*)0x7fff001fe7b2 = 0x0;
    *(uint8_t*)0x7fff001fe7b1 = 0x0;
    *(uint128_t*)0x7fff001fe7b0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t613;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe7cf = v10848;
    *(uint8_t*)0x7fff001fe7ce = v10849;
    *(uint8_t*)0x7fff001fe7cd = v10850;
    *(uint8_t*)0x7fff001fe7cc = v10851;
    *(uint8_t*)0x7fff001fe7cb = v10852;
    *(uint8_t*)0x7fff001fe7ca = v10853;
    *(uint8_t*)0x7fff001fe7c9 = v10854;
    *(uint8_t*)0x7fff001fe7c7 = v10829;
    *(uint8_t*)0x7fff001fe7c6 = v10830;
    *(uint8_t*)0x7fff001fe7c5 = v10831;
    *(uint8_t*)0x7fff001fe7c4 = v10832;
    *(uint8_t*)0x7fff001fe7c3 = v10833;
    *(uint8_t*)0x7fff001fe7c2 = v10834;
    *(uint8_t*)0x7fff001fe7c1 = v10835;
    *(uint128_t*)0x7fff001fe7c0 = v11606;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe7df = 0x0;
    *(uint8_t*)0x7fff001fe7de = 0x0;
    *(uint8_t*)0x7fff001fe7dd = 0x0;
    *(uint8_t*)0x7fff001fe7dc = 0x0;
    *(uint8_t*)0x7fff001fe7db = 0x0;
    *(uint8_t*)0x7fff001fe7da = 0x0;
    *(uint8_t*)0x7fff001fe7d9 = 0x0;
    *(uint8_t*)0x7fff001fe7d7 = 0x0;
    *(uint8_t*)0x7fff001fe7d6 = 0x0;
    *(uint8_t*)0x7fff001fe7d5 = 0x0;
    *(uint8_t*)0x7fff001fe7d4 = 0x0;
    *(uint8_t*)0x7fff001fe7d3 = 0x0;
    *(uint8_t*)0x7fff001fe7d2 = 0x0;
    *(uint8_t*)0x7fff001fe7d1 = 0x0;
    *(uint128_t*)0x7fff001fe7d0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t614;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe7ef = v10903;
    *(uint8_t*)0x7fff001fe7ee = v10904;
    *(uint8_t*)0x7fff001fe7ed = v10905;
    *(uint8_t*)0x7fff001fe7ec = v10906;
    *(uint8_t*)0x7fff001fe7eb = v10907;
    *(uint8_t*)0x7fff001fe7ea = v10908;
    *(uint8_t*)0x7fff001fe7e9 = v10909;
    *(uint8_t*)0x7fff001fe7e7 = v10878;
    *(uint8_t*)0x7fff001fe7e6 = v10879;
    *(uint8_t*)0x7fff001fe7e5 = v10880;
    *(uint8_t*)0x7fff001fe7e4 = v10881;
    *(uint8_t*)0x7fff001fe7e3 = v10882;
    *(uint8_t*)0x7fff001fe7e2 = v10883;
    *(uint8_t*)0x7fff001fe7e1 = v10884;
    *(uint128_t*)0x7fff001fe7e0 = v11683;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t615;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe7ff = v10936;
    *(uint8_t*)0x7fff001fe7fe = v10937;
    *(uint8_t*)0x7fff001fe7fd = v10938;
    *(uint8_t*)0x7fff001fe7fc = v10939;
    *(uint8_t*)0x7fff001fe7fb = v10940;
    *(uint8_t*)0x7fff001fe7fa = v10941;
    *(uint8_t*)0x7fff001fe7f9 = v10942;
    *(uint8_t*)0x7fff001fe7f7 = v10917;
    *(uint8_t*)0x7fff001fe7f6 = v10918;
    *(uint8_t*)0x7fff001fe7f5 = v10919;
    *(uint8_t*)0x7fff001fe7f4 = v10920;
    *(uint8_t*)0x7fff001fe7f3 = v10921;
    *(uint8_t*)0x7fff001fe7f2 = v10922;
    *(uint8_t*)0x7fff001fe7f1 = v10923;
    *(uint128_t*)0x7fff001fe7f0 = v11722;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe80f = 0x0;
    *(uint8_t*)0x7fff001fe80e = 0x0;
    *(uint8_t*)0x7fff001fe80d = 0x0;
    *(uint8_t*)0x7fff001fe80c = 0x0;
    *(uint8_t*)0x7fff001fe80b = 0x0;
    *(uint8_t*)0x7fff001fe80a = 0x0;
    *(uint8_t*)0x7fff001fe809 = 0x0;
    *(uint8_t*)0x7fff001fe808 = 0x0;
    *(uint8_t*)0x7fff001fe807 = 0x0;
    *(uint8_t*)0x7fff001fe806 = 0x0;
    *(uint8_t*)0x7fff001fe805 = 0x0;
    *(uint8_t*)0x7fff001fe804 = 0x0;
    *(uint8_t*)0x7fff001fe803 = 0x0;
    *(uint8_t*)0x7fff001fe802 = 0x0;
    *(uint8_t*)0x7fff001fe801 = 0x0;
    *(uint128_t*)0x7fff001fe800 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe817 = 0x0;
    *(uint8_t*)0x7fff001fe816 = 0x0;
    *(uint8_t*)0x7fff001fe815 = 0x0;
    *(uint8_t*)0x7fff001fe814 = 0x0;
    *(uint8_t*)0x7fff001fe813 = 0x0;
    *(uint8_t*)0x7fff001fe812 = 0x0;
    *(uint8_t*)0x7fff001fe811 = 0x0;
    *(uint128_t*)0x7fff001fe810 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe82f = 0x0;
    *(uint8_t*)0x7fff001fe82e = 0x0;
    *(uint8_t*)0x7fff001fe82d = 0x0;
    *(uint8_t*)0x7fff001fe82c = 0x0;
    *(uint8_t*)0x7fff001fe82b = 0x0;
    *(uint8_t*)0x7fff001fe82a = 0x0;
    *(uint8_t*)0x7fff001fe829 = 0x0;
    *(uint128_t*)0x7fff001fe820 = 0x600000000400;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe83f = 0x0;
    *(uint8_t*)0x7fff001fe83e = 0x0;
    *(uint8_t*)0x7fff001fe83d = 0x0;
    *(uint8_t*)0x7fff001fe83c = 0x0;
    *(uint8_t*)0x7fff001fe83b = 0x0;
    *(uint8_t*)0x7fff001fe83a = 0x0;
    *(uint8_t*)0x7fff001fe839 = 0x0;
    *(uint8_t*)0x7fff001fe837 = 0x0;
    *(uint8_t*)0x7fff001fe836 = 0x0;
    *(uint8_t*)0x7fff001fe835 = 0x0;
    *(uint8_t*)0x7fff001fe834 = 0x0;
    *(uint8_t*)0x7fff001fe833 = 0x0;
    *(uint8_t*)0x7fff001fe832 = 0x0;
    *(uint8_t*)0x7fff001fe831 = 0x0;
    *(uint128_t*)0x7fff001fe830 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe84f = 0x0;
    *(uint8_t*)0x7fff001fe84e = 0x0;
    *(uint8_t*)0x7fff001fe84d = 0x0;
    *(uint8_t*)0x7fff001fe84c = 0x0;
    *(uint8_t*)0x7fff001fe84b = 0x0;
    *(uint8_t*)0x7fff001fe84a = 0x0;
    *(uint8_t*)0x7fff001fe849 = 0x0;
    *(uint8_t*)0x7fff001fe847 = 0x0;
    *(uint8_t*)0x7fff001fe846 = 0x0;
    *(uint8_t*)0x7fff001fe845 = 0x0;
    *(uint8_t*)0x7fff001fe844 = 0x0;
    *(uint8_t*)0x7fff001fe843 = 0x0;
    *(uint8_t*)0x7fff001fe842 = 0x0;
    *(uint8_t*)0x7fff001fe841 = 0x0;
    *(uint128_t*)0x7fff001fe840 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe85f = 0x0;
    *(uint8_t*)0x7fff001fe85e = 0x0;
    *(uint8_t*)0x7fff001fe85d = 0x0;
    *(uint8_t*)0x7fff001fe85c = 0x0;
    *(uint8_t*)0x7fff001fe85b = 0x0;
    *(uint8_t*)0x7fff001fe85a = 0x0;
    *(uint8_t*)0x7fff001fe859 = 0x0;
    *(uint8_t*)0x7fff001fe858 = 0x0;
    *(uint8_t*)0x7fff001fe857 = 0x0;
    *(uint8_t*)0x7fff001fe856 = 0x0;
    *(uint8_t*)0x7fff001fe855 = 0x0;
    *(uint8_t*)0x7fff001fe854 = 0x0;
    *(uint8_t*)0x7fff001fe853 = 0x0;
    *(uint8_t*)0x7fff001fe852 = 0x0;
    *(uint8_t*)0x7fff001fe851 = 0x0;
    *(uint128_t*)0x7fff001fe850 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x18039397e: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t616;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe86f = v11075;
    *(uint8_t*)0x7fff001fe86e = v11076;
    *(uint8_t*)0x7fff001fe86d = v11077;
    *(uint8_t*)0x7fff001fe86c = v11078;
    *(uint8_t*)0x7fff001fe86b = v11079;
    *(uint8_t*)0x7fff001fe86a = v11080;
    *(uint8_t*)0x7fff001fe869 = v11081;
    *(uint8_t*)0x7fff001fe867 = v11056;
    *(uint8_t*)0x7fff001fe866 = v11057;
    *(uint8_t*)0x7fff001fe865 = v11058;
    *(uint8_t*)0x7fff001fe864 = v11059;
    *(uint8_t*)0x7fff001fe863 = v11060;
    *(uint8_t*)0x7fff001fe862 = v11061;
    *(uint8_t*)0x7fff001fe861 = v11062;
    *(uint128_t*)0x7fff001fe860 = v11989;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe87f = 0x0;
    *(uint8_t*)0x7fff001fe87e = 0x0;
    *(uint8_t*)0x7fff001fe87d = 0x0;
    *(uint8_t*)0x7fff001fe87c = 0x0;
    *(uint8_t*)0x7fff001fe87b = 0x0;
    *(uint8_t*)0x7fff001fe87a = 0x0;
    *(uint8_t*)0x7fff001fe879 = 0x0;
    *(uint8_t*)0x7fff001fe877 = 0x0;
    *(uint8_t*)0x7fff001fe876 = 0x0;
    *(uint8_t*)0x7fff001fe875 = 0x0;
    *(uint8_t*)0x7fff001fe874 = 0x0;
    *(uint8_t*)0x7fff001fe873 = 0x0;
    *(uint8_t*)0x7fff001fe872 = 0x0;
    *(uint8_t*)0x7fff001fe871 = 0x0;
    *(uint128_t*)0x7fff001fe870 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe887 = 0x0;
    *(uint8_t*)0x7fff001fe886 = 0x0;
    *(uint8_t*)0x7fff001fe885 = 0x0;
    *(uint8_t*)0x7fff001fe884 = 0x0;
    *(uint8_t*)0x7fff001fe883 = 0x0;
    *(uint8_t*)0x7fff001fe882 = 0x0;
    *(uint8_t*)0x7fff001fe881 = 0x0;
    *(uint128_t*)0x7fff001fe880 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe897 = 0x0;
    *(uint8_t*)0x7fff001fe896 = 0x0;
    *(uint8_t*)0x7fff001fe895 = 0x0;
    *(uint8_t*)0x7fff001fe894 = 0x0;
    *(uint8_t*)0x7fff001fe893 = 0x0;
    *(uint8_t*)0x7fff001fe892 = 0x0;
    *(uint8_t*)0x7fff001fe891 = 0x0;
    *(uint128_t*)0x7fff001fe890 = 0x7fff001fe9f00000000000000000;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe8af = 0x0;
    *(uint8_t*)0x7fff001fe8ae = 0x0;
    *(uint8_t*)0x7fff001fe8ad = 0x0;
    *(uint8_t*)0x7fff001fe8ac = 0x0;
    *(uint8_t*)0x7fff001fe8ab = 0x0;
    *(uint8_t*)0x7fff001fe8aa = 0x0;
    *(uint8_t*)0x7fff001fe8a9 = 0x0;
    *(uint8_t*)0x7fff001fe8a8 = 0x0;
    *(uint128_t*)0x7fff001fe8a0 = 0x7fff001fea10;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x180393983: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fe8b7 = 0x0;
    *(uint8_t*)0x7fff001fe8b6 = 0x0;
    *(uint8_t*)0x7fff001fe8b5 = 0x0;
    *(uint8_t*)0x7fff001fe8b4 = 0x0;
    *(uint8_t*)0x7fff001fe8b3 = 0x0;
    *(uint8_t*)0x7fff001fe8b2 = 0x0;
    *(uint8_t*)0x7fff001fe8b1 = 0x0;
    *(uint128_t*)0x7fff001fe8b0 = 0x0;

    // 0x18039398b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18122ca7c: mov qword ptr [rdx - 8], r8
    *(uint8_t*)0x7fff001fe987 = t617;
    *(uint8_t*)0x7fff001fe986 = t618;
    *(uint8_t*)0x7fff001fe985 = t619;
    *(uint8_t*)0x7fff001fe984 = t620;
    *(uint8_t*)0x7fff001fe983 = t621;
    *(uint8_t*)0x7fff001fe982 = t622;
    *(uint8_t*)0x7fff001fe981 = t623;
    *(uint64_t*)0x7fff001fe980 = v12247;

    // 0x18122ca80: mov qword ptr [rdx - 0x10], r9
    *(uint8_t*)0x7fff001fe97f = t624;
    *(uint8_t*)0x7fff001fe97e = t625;
    *(uint8_t*)0x7fff001fe97d = t626;
    *(uint8_t*)0x7fff001fe97c = t627;
    *(uint8_t*)0x7fff001fe97b = t628;
    *(uint8_t*)0x7fff001fe97a = t629;
    *(uint8_t*)0x7fff001fe979 = t630;
    *(uint64_t*)0x7fff001fe978 = v12249;

    // 0x18122ca84: mov qword ptr [rdx - 0x18], r15
    *(uint8_t*)0x7fff001fe977 = t631;
    *(uint8_t*)0x7fff001fe976 = t632;
    *(uint8_t*)0x7fff001fe975 = t633;
    *(uint8_t*)0x7fff001fe974 = t634;
    *(uint8_t*)0x7fff001fe973 = t635;
    *(uint8_t*)0x7fff001fe972 = t636;
    *(uint8_t*)0x7fff001fe971 = t637;
    *(uint64_t*)0x7fff001fe970 = v12259;

    // 0x18122ca88: mov qword ptr [rdx - 0x20], r11
    *(uint8_t*)0x7fff001fe96f = 0x0;
    *(uint8_t*)0x7fff001fe96e = 0x0;
    *(uint8_t*)0x7fff001fe96d = 0x60;
    *(uint8_t*)0x7fff001fe96c = 0x0;
    *(uint8_t*)0x7fff001fe96b = 0x0;
    *(uint8_t*)0x7fff001fe96a = 0x0;
    *(uint8_t*)0x7fff001fe969 = 0x4;
    *(uint64_t*)0x7fff001fe968 = v12255;

    // 0x18122ca8c: mov qword ptr [rdx - 0x28], r14
    *(uint8_t*)0x7fff001fe967 = 0x0;
    *(uint8_t*)0x7fff001fe966 = 0x0;
    *(uint8_t*)0x7fff001fe965 = 0x0;
    *(uint8_t*)0x7fff001fe964 = 0x0;
    *(uint8_t*)0x7fff001fe963 = 0x0;
    *(uint8_t*)0x7fff001fe962 = 0x0;
    *(uint8_t*)0x7fff001fe961 = 0x0;
    *(uint64_t*)0x7fff001fe960 = v12257;

    // 0x18122ca90: mov qword ptr [rdx - 0x30], rsi
    *(uint8_t*)0x7fff001fe95f = 0x0;
    *(uint8_t*)0x7fff001fe95e = 0x0;
    *(uint8_t*)0x7fff001fe95d = 0x0;
    *(uint8_t*)0x7fff001fe95c = 0x0;
    *(uint8_t*)0x7fff001fe95b = 0x0;
    *(uint8_t*)0x7fff001fe95a = 0x0;
    *(uint8_t*)0x7fff001fe959 = 0x0;
    *(uint64_t*)0x7fff001fe958 = v12237;

    // 0x18122ca94: mov qword ptr [rdx - 0x38], r13
    *(uint8_t*)0x7fff001fe957 = 0x0;
    *(uint8_t*)0x7fff001fe956 = 0x0;
    *(uint8_t*)0x7fff001fe955 = 0x7f;
    *(uint8_t*)0x7fff001fe954 = 0xff;
    *(uint8_t*)0x7fff001fe953 = 0x0;
    *(uint8_t*)0x7fff001fe952 = 0x1f;
    *(uint8_t*)0x7fff001fe951 = 0xea;
    *(uint64_t*)0x7fff001fe950 = v12261;

    // 0x18122ca98: mov qword ptr [rdx - 0x40], r10
    *(uint8_t*)0x7fff001fe94f = 0x0;
    *(uint8_t*)0x7fff001fe94e = 0x0;
    *(uint8_t*)0x7fff001fe94d = 0x0;
    *(uint8_t*)0x7fff001fe94c = 0x0;
    *(uint8_t*)0x7fff001fe94b = 0x0;
    *(uint8_t*)0x7fff001fe94a = 0x0;
    *(uint8_t*)0x7fff001fe949 = 0x0;
    *(uint64_t*)0x7fff001fe948 = v12253;

    // 0x18122ca9c: mov qword ptr [rdx - 0x70], rdi
    *(uint8_t*)0x7fff001fe91f = 0x0;
    *(uint8_t*)0x7fff001fe91e = 0x0;
    *(uint8_t*)0x7fff001fe91d = 0x0;
    *(uint8_t*)0x7fff001fe91c = 0x0;
    *(uint8_t*)0x7fff001fe91b = 0x0;
    *(uint8_t*)0x7fff001fe91a = 0x0;
    *(uint8_t*)0x7fff001fe919 = 0x0;
    *(uint64_t*)0x7fff001fe918 = v12239;

    // 0x18122caa0: mov dword ptr [rdx - 0x74], ebx
    *(uint8_t*)0x7fff001fe917 = 0x0;
    *(uint8_t*)0x7fff001fe916 = 0x0;
    *(uint8_t*)0x7fff001fe915 = 0x0;
    *(uint8_t*)0x7fff001fe914 = 0x5;
    *(uint32_t*)0x7fff001fe914 = 0x5;

    // 0x18122caa3: mov qword ptr [rdx - 0x48], 0xeaca4d5
    *(uint8_t*)0x7fff001fe947 = 0x0;
    *(uint8_t*)0x7fff001fe946 = 0x0;
    *(uint8_t*)0x7fff001fe945 = 0x0;
    *(uint8_t*)0x7fff001fe944 = 0x0;
    *(uint8_t*)0x7fff001fe943 = 0xe;
    *(uint8_t*)0x7fff001fe942 = 0xac;
    *(uint8_t*)0x7fff001fe941 = 0xa4;
    *(uint64_t*)0x7fff001fe940 = 0xeaca4d5;

    // 0x18122caaf: mov qword ptr [rax + 0x345907], rdx
    *(uint8_t*)0x180340f77 = 0x0;
    *(uint8_t*)0x180340f76 = 0x0;
    *(uint8_t*)0x180340f75 = 0x7f;
    *(uint8_t*)0x180340f74 = 0xff;
    *(uint8_t*)0x180340f73 = 0x0;
    *(uint8_t*)0x180340f72 = 0x1f;
    *(uint8_t*)0x180340f71 = 0xe9;
    *(uint64_t*)0x180340f70 = v12380;

    // 0x18122cac3: mov qword ptr [r12 + 0x70], rsi
    *(uint8_t*)0x7fff001fe7a7 = t638;
    *(uint8_t*)0x7fff001fe7a6 = t639;
    *(uint8_t*)0x7fff001fe7a5 = t640;
    *(uint8_t*)0x7fff001fe7a4 = t641;
    *(uint8_t*)0x7fff001fe7a3 = t642;
    *(uint8_t*)0x7fff001fe7a2 = t643;
    *(uint8_t*)0x7fff001fe7a1 = t644;
    *(uint64_t*)0x7fff001fe7a0 = v12401;

    // 0x18122cacd: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001fe7af = 0x0;
    *(uint8_t*)0x7fff001fe7ae = 0x0;
    *(uint8_t*)0x7fff001fe7ad = 0x0;
    *(uint8_t*)0x7fff001fe7ac = 0x0;
    *(uint8_t*)0x7fff001fe7ab = 0x0;
    *(uint8_t*)0x7fff001fe7aa = 0x0;
    *(uint8_t*)0x7fff001fe7a9 = 0x10;
    *(uint64_t*)0x7fff001fe7a8 = v12419;

    // 0x18122cadf: mov qword ptr [r12 + 0x98], r8
    *(uint8_t*)0x7fff001fe7cf = t645;
    *(uint8_t*)0x7fff001fe7ce = t646;
    *(uint8_t*)0x7fff001fe7cd = t647;
    *(uint8_t*)0x7fff001fe7cc = t648;
    *(uint8_t*)0x7fff001fe7cb = t649;
    *(uint8_t*)0x7fff001fe7ca = t650;
    *(uint8_t*)0x7fff001fe7c9 = t651;
    *(uint64_t*)0x7fff001fe7c8 = v12434;

    // 0x18122caf4: mov qword ptr [r12 + 0xb0], r8
    *(uint8_t*)0x7fff001fe7e7 = t652;
    *(uint8_t*)0x7fff001fe7e6 = t653;
    *(uint8_t*)0x7fff001fe7e5 = t654;
    *(uint8_t*)0x7fff001fe7e4 = t655;
    *(uint8_t*)0x7fff001fe7e3 = t656;
    *(uint8_t*)0x7fff001fe7e2 = t657;
    *(uint8_t*)0x7fff001fe7e1 = t658;
    *(uint64_t*)0x7fff001fe7e0 = v12454;

    // 0x18122cafc: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fe81f = t638;
    *(uint8_t*)0x7fff001fe81e = t639;
    *(uint8_t*)0x7fff001fe81d = t640;
    *(uint8_t*)0x7fff001fe81c = t641;
    *(uint8_t*)0x7fff001fe81b = t642;
    *(uint8_t*)0x7fff001fe81a = t643;
    *(uint8_t*)0x7fff001fe819 = t644;
    *(uint64_t*)0x7fff001fe818 = v12401;

    // 0x18122cb11: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fe827 = t659;
    *(uint8_t*)0x7fff001fe826 = t660;
    *(uint8_t*)0x7fff001fe825 = t661;
    *(uint8_t*)0x7fff001fe824 = t662;
    *(uint8_t*)0x7fff001fe823 = t663;
    *(uint8_t*)0x7fff001fe822 = t664;
    *(uint8_t*)0x7fff001fe821 = t665;
    *(uint64_t*)0x7fff001fe820 = v12485;

    // 0x18122cb19: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fe89f = 0x0;
    *(uint8_t*)0x7fff001fe89e = 0x0;
    *(uint8_t*)0x7fff001fe89d = 0x7f;
    *(uint8_t*)0x7fff001fe89c = 0xff;
    *(uint8_t*)0x7fff001fe89b = 0x0;
    *(uint8_t*)0x7fff001fe89a = 0x1f;
    *(uint8_t*)0x7fff001fe899 = 0xe9;
    *(uint64_t*)0x7fff001fe898 = v12380;

    // 0x18122cb21: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fe8a7 = 0x0;
    *(uint8_t*)0x7fff001fe8a6 = 0x0;
    *(uint8_t*)0x7fff001fe8a5 = 0x0;
    *(uint8_t*)0x7fff001fe8a4 = 0x0;
    *(uint8_t*)0x7fff001fe8a3 = 0x0;
    *(uint8_t*)0x7fff001fe8a2 = 0x0;
    *(uint8_t*)0x7fff001fe8a1 = 0x10;
    *(uint64_t*)0x7fff001fe8a0 = v12419;

    // 0x1803adf62: call 0x180390405
    *(uint8_t*)0x7fff001fe72f = 0x0;
    *(uint8_t*)0x7fff001fe72e = 0x0;
    *(uint8_t*)0x7fff001fe72d = 0x0;
    *(uint8_t*)0x7fff001fe72c = 0x1;
    *(uint8_t*)0x7fff001fe72b = 0x80;
    *(uint8_t*)0x7fff001fe72a = 0x3a;
    *(uint8_t*)0x7fff001fe729 = 0xdf;
    *(uint64_t*)0x7fff001fe728 = 0x1803adf67;

    // 0x1803adf6f: call 0x180185a90
    *(uint8_t*)0x7fff001fe8ef = 0x0;
    *(uint8_t*)0x7fff001fe8ee = 0x0;
    *(uint8_t*)0x7fff001fe8ed = 0x0;
    *(uint8_t*)0x7fff001fe8ec = 0x1;
    *(uint8_t*)0x7fff001fe8eb = 0x80;
    *(uint8_t*)0x7fff001fe8ea = 0x3a;
    *(uint8_t*)0x7fff001fe8e9 = 0xdf;
    *(uint64_t*)0x7fff001fe8e8 = 0x1803adf74;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fe8e7 = t666;
    *(uint8_t*)0x7fff001fe8e6 = t667;
    *(uint8_t*)0x7fff001fe8e5 = t668;
    *(uint8_t*)0x7fff001fe8e4 = t669;
    *(uint8_t*)0x7fff001fe8e3 = t670;
    *(uint8_t*)0x7fff001fe8e2 = t671;
    *(uint8_t*)0x7fff001fe8e1 = t672;
    *(uint64_t*)0x7fff001fe8e0 = v12570;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fe8df = t673;
    *(uint8_t*)0x7fff001fe8de = t674;
    *(uint8_t*)0x7fff001fe8dd = t675;
    *(uint8_t*)0x7fff001fe8dc = t676;
    *(uint8_t*)0x7fff001fe8db = t677;
    *(uint8_t*)0x7fff001fe8da = t678;
    *(uint8_t*)0x7fff001fe8d9 = t679;
    *(uint64_t*)0x7fff001fe8d8 = v12574;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fe8d7 = t680;
    *(uint8_t*)0x7fff001fe8d6 = t681;
    *(uint8_t*)0x7fff001fe8d5 = t682;
    *(uint8_t*)0x7fff001fe8d4 = t683;
    *(uint8_t*)0x7fff001fe8d3 = t684;
    *(uint8_t*)0x7fff001fe8d2 = t685;
    *(uint8_t*)0x7fff001fe8d1 = t686;
    *(uint64_t*)0x7fff001fe8d0 = v12584;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fe8cf = 0x0;
    *(uint8_t*)0x7fff001fe8ce = 0x0;
    *(uint8_t*)0x7fff001fe8cd = 0x0;
    *(uint8_t*)0x7fff001fe8cc = 0x0;
    *(uint8_t*)0x7fff001fe8cb = 0x0;
    *(uint8_t*)0x7fff001fe8ca = 0x0;
    *(uint8_t*)0x7fff001fe8c9 = 0x0;
    *(uint64_t*)0x7fff001fe8c8 = v12590;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fe8c7 = 0x0;
    *(uint8_t*)0x7fff001fe8c6 = 0x0;
    *(uint8_t*)0x7fff001fe8c5 = 0x0;
    *(uint8_t*)0x7fff001fe8c4 = 0x0;
    *(uint8_t*)0x7fff001fe8c3 = 0x0;
    *(uint8_t*)0x7fff001fe8c2 = 0x0;
    *(uint8_t*)0x7fff001fe8c1 = 0x0;
    *(uint64_t*)0x7fff001fe8c0 = v12548;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fe8bf = t687;
    *(uint8_t*)0x7fff001fe8be = t688;
    *(uint8_t*)0x7fff001fe8bd = t689;
    *(uint8_t*)0x7fff001fe8bc = t690;
    *(uint8_t*)0x7fff001fe8bb = t691;
    *(uint8_t*)0x7fff001fe8ba = t692;
    *(uint8_t*)0x7fff001fe8b9 = t693;
    *(uint64_t*)0x7fff001fe8b8 = v12582;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fe88f = 0x0;
    *(uint8_t*)0x7fff001fe88e = 0x0;
    *(uint8_t*)0x7fff001fe88d = 0x0;
    *(uint8_t*)0x7fff001fe88c = 0x1;
    *(uint8_t*)0x7fff001fe88b = 0x80;
    *(uint8_t*)0x7fff001fe88a = 0x18;
    *(uint8_t*)0x7fff001fe889 = 0x5b;
    *(uint64_t*)0x7fff001fe888 = 0x180185b78;

    // 0xe9afd8256114147: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t694;
    *(uint8_t*)0xb9818bad5e6c8193 = t694;

    // 0xe9afd8256114149: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t695;
    *(uint8_t*)0xb9818bad5e6c8193 = t695;

    // 0xe9afd825611414b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t696;
    *(uint8_t*)0xb9818bad5e6c8193 = t696;

    // 0xe9afd825611414d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t697;
    *(uint8_t*)0xb9818bad5e6c8193 = t697;

    // 0xe9afd825611414f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t698;
    *(uint8_t*)0xb9818bad5e6c8193 = t698;

    // 0xe9afd8256114151: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t699;
    *(uint8_t*)0xb9818bad5e6c8193 = t699;

    // 0xe9afd8256114153: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t700;
    *(uint8_t*)0xb9818bad5e6c8193 = t700;

    // 0xe9afd8256114155: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t701;
    *(uint8_t*)0xb9818bad5e6c8193 = t701;

    // 0xe9afd8256114157: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t702;
    *(uint8_t*)0xb9818bad5e6c8193 = t702;

    // 0xe9afd8256114159: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t703;
    *(uint8_t*)0xb9818bad5e6c8193 = t703;

    // 0xe9afd825611415b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t704;
    *(uint8_t*)0xb9818bad5e6c8193 = t704;

    // 0xe9afd825611415d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t705;
    *(uint8_t*)0xb9818bad5e6c8193 = t705;

    // 0xe9afd825611415f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t706;
    *(uint8_t*)0xb9818bad5e6c8193 = t706;

    // 0xe9afd8256114161: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t707;
    *(uint8_t*)0xb9818bad5e6c8193 = t707;

    // 0xe9afd8256114163: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t708;
    *(uint8_t*)0xb9818bad5e6c8193 = t708;

    // 0xe9afd8256114165: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t709;
    *(uint8_t*)0xb9818bad5e6c8193 = t709;

    // 0xe9afd8256114167: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t710;
    *(uint8_t*)0xb9818bad5e6c8193 = t710;

    // 0xe9afd8256114169: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t711;
    *(uint8_t*)0xb9818bad5e6c8193 = t711;

    // 0xe9afd825611416b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t712;
    *(uint8_t*)0xb9818bad5e6c8193 = t712;

    // 0xe9afd825611416d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t713;
    *(uint8_t*)0xb9818bad5e6c8193 = t713;

    // 0xe9afd825611416f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t714;
    *(uint8_t*)0xb9818bad5e6c8193 = t714;

    // 0xe9afd8256114171: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t715;
    *(uint8_t*)0xb9818bad5e6c8193 = t715;

    // 0xe9afd8256114173: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t716;
    *(uint8_t*)0xb9818bad5e6c8193 = t716;

    // 0xe9afd8256114175: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t717;
    *(uint8_t*)0xb9818bad5e6c8193 = t717;

    // 0xe9afd8256114177: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t718;
    *(uint8_t*)0xb9818bad5e6c8193 = t718;

    // 0xe9afd8256114179: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t719;
    *(uint8_t*)0xb9818bad5e6c8193 = t719;

    // 0xe9afd825611417b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t720;
    *(uint8_t*)0xb9818bad5e6c8193 = t720;

    // 0xe9afd825611417d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t721;
    *(uint8_t*)0xb9818bad5e6c8193 = t721;

    // 0xe9afd825611417f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t722;
    *(uint8_t*)0xb9818bad5e6c8193 = t722;

    // 0xe9afd8256114181: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t723;
    *(uint8_t*)0xb9818bad5e6c8193 = t723;

    // 0xe9afd8256114183: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t724;
    *(uint8_t*)0xb9818bad5e6c8193 = t724;

    // 0xe9afd8256114185: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t725;
    *(uint8_t*)0xb9818bad5e6c8193 = t725;

    // 0xe9afd8256114187: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t726;
    *(uint8_t*)0xb9818bad5e6c8193 = t726;

    // 0xe9afd8256114189: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t727;
    *(uint8_t*)0xb9818bad5e6c8193 = t727;

    // 0xe9afd825611418b: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t728;
    *(uint8_t*)0xb9818bad5e6c8193 = t728;

    // 0xe9afd825611418d: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t729;
    *(uint8_t*)0xb9818bad5e6c8193 = t729;

    // 0xe9afd825611418f: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t730;
    *(uint8_t*)0xb9818bad5e6c8193 = t730;

    // 0xe9afd8256114191: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t731;
    *(uint8_t*)0xb9818bad5e6c8193 = t731;

    // 0xe9afd8256114193: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t732;
    *(uint8_t*)0xb9818bad5e6c8193 = t732;

    // 0xe9afd8256114195: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t733;
    *(uint8_t*)0xb9818bad5e6c8193 = t733;

    // 0xe9afd8256114197: add byte ptr [rax], al
    *(uint8_t*)0xb9818bad5e6c8193 = t734;
    *(uint8_t*)0xb9818bad5e6c8193 = t734;
```
