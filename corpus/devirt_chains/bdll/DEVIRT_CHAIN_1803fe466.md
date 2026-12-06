# Devirtualized pseudocode — chain bdll_1803fe466

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fe466` |
| seed | `0x6501924e53f3f752` |
| insns_emulated | `2348` |
| expected_insns | `1644` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180407f83` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2086 |
| raw mem_writes | 2039 |
| stmts after lifting | 4125 |
| constant-only writes before fold | 2405 |
| constant-only writes after fold  | 2405 |
| byte-stores coalesced | 206 |
| stmts killed by DCE | 1828 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff0a0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v7020 ^ v7016)
    t2 = (v7022 * v7016)
    t3 = (v7033 >> 0x3c)
    t4 = (v7042 >> 0x20)
    t5 = (v7044 >> (zext<64>(extract<7:0>(v7035)) & 0x3f))
    t6 = (v7051 ^ v7029)
    t7 = (v7076 * v7016)
    t8 = (v7089 ^ v7087)
    t9 = (v7091 * v7087)
   t10 = (v7102 >> 0x3c)
   t11 = (v7111 >> 0x20)
   t12 = (v7113 >> (zext<64>(extract<7:0>(v7104)) & 0x3f))
   t13 = (v7129 ^ v7127)
   t14 = (v7131 * v7127)
   t15 = (v7142 >> 0x3c)
   t16 = (v7151 >> 0x20)
   t17 = (v7153 >> (zext<64>(extract<7:0>(v7144)) & 0x3f))
   t18 = (v7120 ^ v7098)
   t19 = (v7167 * v7087)
   t20 = (v7160 ^ v7138)
   t21 = (v7180 * v7127)
   t22 = (v7187 ^ v7083)
   t23 = (v7198 ^ v7191)
   t24 = (v7209 ^ v7207)
   t25 = (v7211 * v7207)
   t26 = (v7222 >> 0x3c)
   t27 = (v7231 >> 0x20)
   t28 = (v7233 >> (zext<64>(extract<7:0>(v7224)) & 0x3f))
   t29 = (v7240 ^ v7218)
   t30 = (v7247 * v7207)
   t31 = (v7254 ^ v7083)
   t32 = (v7265 ^ v7258)
   t33 = (v7178 ^ v7083)
   t34 = (v7326 + v7308)
   t35 = (v7267 | v7200)
   t36 = concat(0x0, ((v7348 == 1) ? 0x1 : 0x0))
   t37 = (v7354 ^ v7352)
   t38 = (v7356 * v7352)
   t39 = (v7367 >> 0x3c)
   t40 = (v7376 >> 0x20)
   t41 = (v7378 >> (zext<64>(extract<7:0>(v7369)) & 0x3f))
   t42 = (v7385 ^ v7363)
   t43 = (v7392 * v7352)
   t44 = (v7399 ^ v7083)
   t45 = concat(0x0, ((v7418 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v7424)
   t47 = (v7328 * v7432)
   t48 = (v7813 - v7632)
   t49 = (v7823 + v7815)
   t50 = (v7833 + v7632)
   t51 = (v8041 - v7837)
   t52 = (v8254 - v7837)
   t53 = (v8272 + v8264)
   t54 = (v8430 - v7837)
   t55 = (v8446 + v8438)
   t56 = (v8448 + v8389)
   t57 = (v8616 - v7837)
   t58 = (v8654 + v8646)
   t59 = (v7837 + v3407)
   t60 = (v8688 + v8680)
   t61 = zext<?>(v8725)
   t62 = zext<?>(v8728)
   t63 = zext<?>(v8736)
   t64 = zext<?>(v8739)
   t65 = zext<?>(v8747)
   t66 = zext<?>(v8756)
   t67 = zext<?>(v8759)
   t68 = zext<?>(v8767)
   t69 = zext<?>(v8776)
   t70 = zext<?>(v8785)
   t71 = zext<?>(v8794)
   t72 = (v8802 >> 0x15)
   t73 = zext<?>(v8811)
   t74 = zext<?>(v8814)
   t75 = (v8822 >> 0x14)
   t76 = zext<?>(v8831)
   t77 = concat(0x0, (((~(v8848) & ~(v8852)) == 1) ? 0x1 : 0x0))
   t78 = zext<?>(v8864)
   t79 = zext<?>(v8875)
   t80 = zext<?>(v8884)
   t81 = (v8885 << 0x15)
   t82 = (v8795 | v8895)
   t83 = zext<?>(v8909)
   t84 = (v8917 >> 0x2a)
   t85 = zext<?>(v8926)
   t86 = zext<?>(v8929)
   t87 = (v8937 >> 0x29)
   t88 = zext<?>(v8946)
   t89 = zext<?>(v8954)
   t90 = concat(0x0, (((~(v8971) & ~(v8975)) == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v8979)
   t92 = zext<?>(v8988)
   t93 = concat(0x0, ((v9009 == 1) ? 0x1 : 0x0))
   t94 = zext<?>(v9013)
   t95 = zext<?>(v9016)
   t96 = zext<?>(v9024)
   t97 = zext<?>(v9040)
   t98 = (v8902 & v9049)
   t99 = zext<?>(v9060)
  t100 = zext<?>(v9069)
  t101 = (v9070 << 0x2a)
  t102 = (v9051 | v9080)
  t103 = zext<?>(v9094)
  t104 = zext<?>(v9102)
  t105 = (v9110 >> 0x3f)
  t106 = zext<?>(v9121)
  t107 = concat(extract<63:8>(v8930), (((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0))
  t108 = concat(extract<63:8>(v8930), ((((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v9121)))
  t109 = concat(0x7fff001fee, (((~(v9148) & ~(v9152)) == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, (((v9009 == 1) ? 0x1 : 0x0) & (((~(v8848) & ~(v8852)) == 1) ? 0x1 : 0x0)))
  t111 = concat(0x0, ((((~(v8971) & ~(v8975)) == 1) ? 0x1 : 0x0) | (((v9009 == 1) ? 0x1 : 0x0) & (((~(v8848) & ~(v8852)) == 1) ? 0x1 : 0x0))))
  t112 = zext<?>(v9191)
  t113 = zext<?>(v9199)
  t114 = concat(extract<63:8>(v8947), ((v9213 == 1) ? 0x1 : 0x0))
  t115 = concat(extract<63:8>(v8947), (((v9213 == 1) ? 0x1 : 0x0) & ((((~(v8971) & ~(v8975)) == 1) ? 0x1 : 0x0) | (((v9009 == 1) ? 0x1 : 0x0) & (((~(v8848) & ~(v8852)) == 1) ? 0x1 : 0x0)))))
  t116 = concat(extract<63:8>(v8947), ((((v9213 == 1) ? 0x1 : 0x0) & ((((~(v8971) & ~(v8975)) == 1) ? 0x1 : 0x0) | (((v9009 == 1) ? 0x1 : 0x0) & (((~(v8848) & ~(v8852)) == 1) ? 0x1 : 0x0)))) | (((~(v9148) & ~(v9152)) == 1) ? 0x1 : 0x0)))
  t117 = concat(extract<63:8>(v8947), (((((v9213 == 1) ? 0x1 : 0x0) & ((((~(v8971) & ~(v8975)) == 1) ? 0x1 : 0x0) | (((v9009 == 1) ? 0x1 : 0x0) & (((~(v8848) & ~(v8852)) == 1) ? 0x1 : 0x0)))) | (((~(v9148) & ~(v9152)) == 1) ? 0x1 : 0x0)) ^ ((((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v9121))))
  t118 = zext<?>(v9239)
  t119 = (v9240 << 0x3f)
  t120 = ((extract<0:0>((v9087 >> 0x3f)) == 0) ? v9087 : (v9087 & (v9087 - 0x8000000000000000)))
  t121 = (v9250 | v9242)
  t122 = (v9272 - v9270)
  t123 = (v9274 - v9261)
  t124 = (v9292 + v9290)
  t125 = (v9326 | v9333)
  t126 = (v9294 * v9358)
  t127 = (v9312 + v9365)
  t128 = (v8723 - v9252)
  t129 = (v9388 * v9358)
  t130 = (v9396 + v9252)
  t131 = (v9430 - v9252)
  t132 = (v9432 * v9358)
  t133 = (v9440 + v9252)
  t134 = (v9463 - v9465)
  t135 = (v9467 * v9358)
  t136 = (v9475 + v9465)
  t137 = (v9651 * v9643)
  t138 = (v9618 + v9653)
  t139 = (v9659 - v9663)
  t140 = (v9679 + v9671)
  t141 = (v9663 + v9698)
  t142 = (v9691 - v9702)
  t143 = (v9729 + v9721)
  t144 = (v9698 + v9653)
  t145 = (v9657 - v9739)
  t146 = (v10652 - v10664)
  t147 = (v10672 + v10722)
  t148 = (v10808 - v10658)
  t149 = (v10850 + v10842)
  t150 = (v10868 + v10860)
  t151 = (v10918 - v10916)
  t152 = (v10928 + v10920)
  t153 = (v10938 + v10916)
  t154 = (v10950 - v10942)
  t155 = (v10964 - v10942)
  t156 = (v10984 + v10982)
  t157 = (v11002 - v10942)
  t158 = (v11018 + v11010)
  t159 = (v11020 + v8389)
  t160 = (v11040 - v10942)
  t161 = (v11074 + v11066)
  t162 = (v10942 + v3407)
  t163 = (v11112 + v11104)
  t164 = (v11141 * v9358)
  t165 = (v11143 + v3446)
  t166 = (v11155 + v11147)
  t167 = (v11157 + v8702)
  t168 = concat(0x0, (((~(v11227) & ~(v11231)) == 1) ? 0x1 : 0x0))
  t169 = (v11235 ^ v11214)
  t170 = (v11237 + v11257)
  t171 = (v11273 + v11265)
  t172 = (v11283 ^ v11214)
  t173 = (v11292 + v11285)
  t174 = (v11302 ^ v11214)
  t175 = (v11304 + v11257)
  t176 = (v11319 + v11311)
  t177 = (v11329 ^ v11214)
  t178 = (v11331 + v11257)
  t179 = (v11379 + v11338)
  t180 = (v11275 * v11233)
  t181 = (v11321 * v11233)
  t182 = (v11388 * v11233)
  t183 = zext<?>(v12003)
  t184 = (v12013 * v12004)
  t185 = (v12199 - v12021)
  t186 = (v12215 + v12207)
  t187 = (v12227 + v12021)
  t188 = (v12243 + v12235)
  t189 = -(v12265)
  t190 = (v12267 * v12275)
  t191 = (v12282 + v12265)
  t192 = (v11736 - v12316)
  t193 = (v12318 * v12275)
  t194 = (v12326 + v12316)
  t195 = (v12349 * v12351)
  t196 = (v12353 * v12275)
  t197 = (v12357 + v12351)
  t198 = (v12391 ^ v11214)
  t199 = (v12400 + v12393)
  t200 = (v12427 + v12425)
  t201 = (v12437 + v12429)
  t202 = (v12466 * v12275)
  t203 = (v12257 + v12425)
  t204 = (v12480 + v12468)
  t205 = (v12482 + v12472)
  t206 = (v11173 + v12510)
  t207 = zext<?>(v12596)
  t208 = zext<?>(v12717)
  t209 = zext<?>(v12748)
  t210 = zext<?>(v12839)
  t211 = zext<?>(v12930)
  t212 = zext<?>(v12961)
  t213 = zext<?>(v12992)
  t214 = zext<?>(v13053)
  t215 = zext<?>(v13084)
  t216 = zext<?>(v13205)
  t217 = zext<?>(v13296)
  t218 = (v12516 + v12510)
  t219 = (v13319 & 0xfffffffffffffff0)
  t220 = (v13330 - 0x8)
  t221 = (v13349 + v13347)
  t222 = (v13370 + v13347)
  t223 = (v13351 + 0x17fffb669)
  t224 = (v13399 + v13391)
  t225 = (v13337 - 0x8)
  t226 = (v13411 - 0x40)
  t227 = concat(0x0, (((~(v13450) & ~(v13454)) == 1) ? 0x1 : 0x0))
  t228 = (v13458 ^ v13437)
  t229 = (0xffffffffffffffc0 + v13423)
  t230 = (v13433 - v13478)
  t231 = (v13460 + v13480)
  t232 = (v13496 + v13488)
  t233 = (v13506 ^ v13437)
  t234 = (v13515 + v13508)
  t235 = (v13525 ^ v13437)
  t236 = (v13527 + v13480)
  t237 = (v13542 + v13534)
  t238 = (v13552 ^ v13437)
  t239 = (v13554 + v13480)
  t240 = (v13602 + v13561)
  t241 = (v13498 * v13456)
  t242 = (v13544 * v13456)
  t243 = (v13611 * v13456)
  t244 = (v14041 ^ v14039)
  t245 = (v14043 * v14039)
  t246 = (v14054 >> 0x3c)
  t247 = (v14063 >> 0x20)
  t248 = (v14065 >> (zext<64>(extract<7:0>(v14056)) & 0x3f))
  t249 = (v14081 ^ v14079)
  t250 = (v14083 * v14079)
  t251 = (v14094 >> 0x3c)
  t252 = (v14103 >> 0x20)
  t253 = (v14105 >> (zext<64>(extract<7:0>(v14096)) & 0x3f))
  t254 = (v14072 ^ v14050)
  t255 = (v14119 * v14039)
  t256 = (v14112 ^ v14090)
  t257 = (v14130 * v14079)
  t258 = (v14126 ^ v14137)
  t259 = (v14148 ^ v14141)
  t260 = (v14159 ^ v14157)
  t261 = (v14161 * v14157)
  t262 = (v14172 >> 0x3c)
  t263 = (v14181 >> 0x20)
  t264 = (v14183 >> (zext<64>(extract<7:0>(v14174)) & 0x3f))
  t265 = (v14190 ^ v14168)
  t266 = (v14197 * v14157)
  t267 = (v14204 ^ v14137)
  t268 = (v14215 ^ v14208)
  t269 = zext<?>(v14226)
  t270 = (v14236 * v14227)
  t271 = (v14217 | v14150)
  t272 = concat(extract<63:8>(v14248), ((v14253 == 1) ? 0x1 : 0x0))
  t273 = (v14259 ^ v14257)
  t274 = (v14261 * v14257)
  t275 = (v14272 >> 0x3c)
  t276 = (v14281 >> 0x20)
  t277 = (v14283 >> (zext<64>(extract<7:0>(v14274)) & 0x3f))
  t278 = (v14290 ^ v14268)
  t279 = (v14297 * v14257)
  t280 = concat(0x0, ((((~(v13450) & ~(v13454)) == 1) ? 0x1 : 0x0) & ((v14253 == 1) ? 0x1 : 0x0)))
  t281 = (v14304 ^ v14137)
  t282 = concat(0x0, ((v14337 == 1) ? 0x1 : 0x0))
  t283 = (v14347 ^ v14345)
  t284 = (v14349 * v14345)
  t285 = (v14360 >> 0x3c)
  t286 = (v14369 >> 0x20)
  t287 = (v14371 >> (zext<64>(extract<7:0>(v14362)) & 0x3f))
  t288 = zext<?>(v14386)
  t289 = zext<?>(v14389)
  t290 = (v14378 ^ v14356)
  t291 = (v14397 * v14345)
  t292 = (v14404 ^ v14137)
  t293 = (v14415 + v14408)
  t294 = (v14425 - v14244)
  t295 = (v14441 + v14433)
  t296 = (v14453 + v14244)
  t297 = (v14469 + v14461)
  t298 = (v14443 * v14390)
  t299 = (v14471 + v14479)
  t300 = (v14035 - v14491)
  t301 = (v14227 | v14390)
  t302 = (v14493 * v14501)
  t303 = (v14508 + v14491)
  t304 = (v14544 * v14501)
  t305 = (v14575 * v14577)
  t306 = (v14579 * v14501)
  t307 = (v14583 + v14577)
  t308 = (v14617 ^ v13437)
  t309 = (v14626 + v14619)
  t310 = (v14417 * v14390)
  t311 = (v14653 + v14651)
  t312 = (v14663 + v14655)
  t313 = (v14665 + v14647)
  t314 = (v14692 * v14501)
  t315 = (v14483 + v14651)
  t316 = (v14706 + v14694)
  t317 = (v14708 + v14698)
  t318 = (v13425 + 0x40)
  t319 = (v14724 + 0x8)
  t320 = (v14736 - 0x8)
  t321 = (v14738 + 0x8)
  t322 = (0x1c0 + v14813)
  t323 = (v14814 + 0x8)
  t324 = extract<63:56>(v2059)
  t325 = extract<55:48>(v2059)
  t326 = extract<47:40>(v2059)
  t327 = extract<39:32>(v2059)
  t328 = extract<31:24>(v2059)
  t329 = extract<23:16>(v2059)
  t330 = extract<15:8>(v2059)
  t331 = extract<63:56>(v2050)
  t332 = extract<55:48>(v2050)
  t333 = extract<47:40>(v2050)
  t334 = extract<39:32>(v2050)
  t335 = extract<31:24>(v2050)
  t336 = extract<23:16>(v2050)
  t337 = extract<15:8>(v2050)
  t338 = extract<63:56>(v2056)
  t339 = extract<55:48>(v2056)
  t340 = extract<47:40>(v2056)
  t341 = extract<39:32>(v2056)
  t342 = extract<31:24>(v2056)
  t343 = extract<23:16>(v2056)
  t344 = extract<15:8>(v2056)
  t345 = extract<63:56>(v2048)
  t346 = extract<55:48>(v2048)
  t347 = extract<47:40>(v2048)
  t348 = extract<39:32>(v2048)
  t349 = extract<31:24>(v2048)
  t350 = extract<23:16>(v2048)
  t351 = extract<15:8>(v2048)
  t352 = extract<63:56>(v2049)
  t353 = extract<55:48>(v2049)
  t354 = extract<47:40>(v2049)
  t355 = extract<39:32>(v2049)
  t356 = extract<31:24>(v2049)
  t357 = extract<23:16>(v2049)
  t358 = extract<15:8>(v2049)
  t359 = extract<63:56>(v2055)
  t360 = extract<55:48>(v2055)
  t361 = extract<47:40>(v2055)
  t362 = extract<39:32>(v2055)
  t363 = extract<31:24>(v2055)
  t364 = extract<23:16>(v2055)
  t365 = extract<15:8>(v2055)
  t366 = extract<63:56>(v2054)
  t367 = extract<55:48>(v2054)
  t368 = extract<47:40>(v2054)
  t369 = extract<39:32>(v2054)
  t370 = extract<31:24>(v2054)
  t371 = extract<23:16>(v2054)
  t372 = extract<15:8>(v2054)
  t373 = extract<63:56>(v2051)
  t374 = extract<55:48>(v2051)
  t375 = extract<47:40>(v2051)
  t376 = extract<39:32>(v2051)
  t377 = extract<31:24>(v2051)
  t378 = extract<23:16>(v2051)
  t379 = extract<15:8>(v2051)
  t380 = extract<63:56>(v2247)
  t381 = extract<55:48>(v2247)
  t382 = extract<47:40>(v2247)
  t383 = extract<39:32>(v2247)
  t384 = extract<31:24>(v2247)
  t385 = extract<23:16>(v2247)
  t386 = extract<15:8>(v2247)
  t387 = extract<63:56>(v2058)
  t388 = extract<55:48>(v2058)
  t389 = extract<47:40>(v2058)
  t390 = extract<39:32>(v2058)
  t391 = extract<31:24>(v2058)
  t392 = extract<23:16>(v2058)
  t393 = extract<15:8>(v2058)
  t394 = extract<63:56>(v2053)
  t395 = extract<55:48>(v2053)
  t396 = extract<47:40>(v2053)
  t397 = extract<39:32>(v2053)
  t398 = extract<31:24>(v2053)
  t399 = extract<23:16>(v2053)
  t400 = extract<15:8>(v2053)
  t401 = extract<63:56>(v2057)
  t402 = extract<55:48>(v2057)
  t403 = extract<47:40>(v2057)
  t404 = extract<39:32>(v2057)
  t405 = extract<31:24>(v2057)
  t406 = extract<23:16>(v2057)
  t407 = extract<15:8>(v2057)
  t408 = extract<63:56>(v3420)
  t409 = extract<55:48>(v3420)
  t410 = extract<47:40>(v3420)
  t411 = extract<39:32>(v3420)
  t412 = extract<31:24>(v3420)
  t413 = extract<23:16>(v3420)
  t414 = extract<15:8>(v3420)
  t415 = extract<63:56>(v3433)
  t416 = extract<55:48>(v3433)
  t417 = extract<47:40>(v3433)
  t418 = extract<39:32>(v3433)
  t419 = extract<31:24>(v3433)
  t420 = extract<23:16>(v3433)
  t421 = extract<15:8>(v3433)
  t422 = extract<63:56>(v3459)
  t423 = extract<55:48>(v3459)
  t424 = extract<47:40>(v3459)
  t425 = extract<39:32>(v3459)
  t426 = extract<31:24>(v3459)
  t427 = extract<23:16>(v3459)
  t428 = extract<15:8>(v3459)
  t429 = extract<63:56>(v3472)
  t430 = extract<55:48>(v3472)
  t431 = extract<47:40>(v3472)
  t432 = extract<39:32>(v3472)
  t433 = extract<31:24>(v3472)
  t434 = extract<23:16>(v3472)
  t435 = extract<15:8>(v3472)
  t436 = extract<63:56>(v3485)
  t437 = extract<55:48>(v3485)
  t438 = extract<47:40>(v3485)
  t439 = extract<39:32>(v3485)
  t440 = extract<31:24>(v3485)
  t441 = extract<23:16>(v3485)
  t442 = extract<15:8>(v3485)
  t443 = extract<63:56>(v3498)
  t444 = extract<55:48>(v3498)
  t445 = extract<47:40>(v3498)
  t446 = extract<39:32>(v3498)
  t447 = extract<31:24>(v3498)
  t448 = extract<23:16>(v3498)
  t449 = extract<15:8>(v3498)
  t450 = extract<63:56>(v7308)
  t451 = extract<55:48>(v7308)
  t452 = extract<47:40>(v7308)
  t453 = extract<39:32>(v7308)
  t454 = extract<31:24>(v7308)
  t455 = extract<23:16>(v7308)
  t456 = extract<15:8>(v7308)
  t457 = (v7403 - v7410)
  t458 = (extract<31:0>(v7422) & extract<31:0>(v7350))
  t459 = extract<63:56>(v7425)
  t460 = extract<55:48>(v7425)
  t461 = extract<47:40>(v7425)
  t462 = extract<39:32>(v7425)
  t463 = extract<31:24>(v7424)
  t464 = extract<23:16>(v7424)
  t465 = extract<15:8>(v7424)
  t466 = extract<63:56>(v8702)
  t467 = extract<55:48>(v8702)
  t468 = extract<47:40>(v8702)
  t469 = extract<39:32>(v8702)
  t470 = extract<31:24>(v8702)
  t471 = extract<23:16>(v8702)
  t472 = extract<15:8>(v8702)
  t473 = extract<31:0>(v8723)
  t474 = (v8725 & 0x1fffff)
  t475 = (v8736 & 0x3b849)
  t476 = (v8739 + v8739)
  t477 = extract<31:0>((0x13b849 + v8723))
  t478 = (v8756 & 0x1fffff)
  t479 = -(v8747)
  t480 = (v8767 + extract<31:0>(v8723))
  t481 = (v8776 + 0x13b849)
  t482 = (v8785 & 0x1fffff)
  t483 = extract<31:0>(v8804)
  t484 = (v8811 & 0x1fffff)
  t485 = (extract<31:0>(v8824) & 0xf19eb)
  t486 = (v8794 - v8759)
  t487 = (v8759 - v8728)
  t488 = ((extract<31:0>(v8804) + 0x78cf5) + zext<?>(v8858))
  t489 = (v8864 - v8831)
  t490 = (v8875 - extract<31:0>(v8854))
  t491 = (v8884 & 0x1fffff)
  t492 = extract<31:0>(v8919)
  t493 = (v8926 & 0x1fffff)
  t494 = (extract<31:0>(v8939) & 0x1a2732)
  t495 = (v8864 & 0x1fffff)
  t496 = (v8909 - v8954)
  t497 = (v8831 + extract<31:0>(v8854))
  t498 = -(v8979)
  t499 = (v8988 & 0x1fffff)
  t500 = extract<31:0>(v9011)
  t501 = (v9013 & extract<31:0>(v8854))
  t502 = (v9016 | extract<31:0>(v8977))
  t503 = (v8954 - v8814)
  t504 = ((extract<31:0>(v8919) + 0xd1399) + zext<?>(v9034))
  t505 = (v9040 - v8946)
  t506 = (v9060 - v9024)
  t507 = (v9069 & 0x1fffff)
  t508 = (v9040 & 0x1fffff)
  t509 = (extract<31:0>(v9112) ^ 0x80b22af9)
  t510 = (v8929 - v9102)
  t511 = (v9094 - v9102)
  t512 = (v9024 | v8946)
  t513 = -(v9191)
  t514 = (v9199 & 0x1fffff)
  t515 = (((((v9213 == 1) ? 0x1 : 0x0) & ((((~(v8971) & ~(v8975)) == 1) ? 0x1 : 0x0) | (((v9009 == 1) ? 0x1 : 0x0) & (((~(v8848) & ~(v8852)) == 1) ? 0x1 : 0x0)))) | (((~(v9148) & ~(v9152)) == 1) ? 0x1 : 0x0)) ^ ((((~(v9131) & ~(v9135)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v9121)))
  t516 = zext<?>(v9238)
  t517 = extract<63:56>(v9369)
  t518 = extract<55:48>(v9369)
  t519 = extract<47:40>(v9369)
  t520 = extract<39:32>(v9369)
  t521 = extract<31:24>(v9369)
  t522 = extract<23:16>(v9369)
  t523 = extract<15:8>(v9369)
  t524 = extract<63:56>(v9358)
  t525 = extract<55:48>(v9358)
  t526 = extract<47:40>(v9358)
  t527 = extract<39:32>(v9358)
  t528 = extract<31:24>(v9358)
  t529 = extract<23:16>(v9358)
  t530 = extract<15:8>(v9358)
  t531 = extract<63:56>(v9411)
  t532 = extract<55:48>(v9411)
  t533 = extract<47:40>(v9411)
  t534 = extract<39:32>(v9411)
  t535 = extract<31:24>(v9411)
  t536 = extract<23:16>(v9411)
  t537 = extract<15:8>(v9411)
  t538 = extract<63:56>(v9444)
  t539 = extract<55:48>(v9444)
  t540 = extract<47:40>(v9444)
  t541 = extract<39:32>(v9444)
  t542 = extract<31:24>(v9444)
  t543 = extract<23:16>(v9444)
  t544 = extract<15:8>(v9444)
  t545 = extract<63:56>(v9479)
  t546 = extract<55:48>(v9479)
  t547 = extract<47:40>(v9479)
  t548 = extract<39:32>(v9479)
  t549 = extract<31:24>(v9479)
  t550 = extract<23:16>(v9479)
  t551 = extract<15:8>(v9479)
  t552 = extract<63:56>(v9702)
  t553 = extract<55:48>(v9702)
  t554 = extract<47:40>(v9702)
  t555 = extract<39:32>(v9702)
  t556 = extract<31:24>(v9702)
  t557 = extract<23:16>(v9702)
  t558 = extract<15:8>(v9702)
  t559 = extract<63:56>(v10569)
  t560 = extract<55:48>(v10569)
  t561 = extract<47:40>(v10569)
  t562 = extract<39:32>(v10569)
  t563 = extract<31:24>(v10569)
  t564 = extract<23:16>(v10569)
  t565 = extract<15:8>(v10569)
  t566 = extract<63:56>(v10582)
  t567 = extract<55:48>(v10582)
  t568 = extract<47:40>(v10582)
  t569 = extract<39:32>(v10582)
  t570 = extract<31:24>(v10582)
  t571 = extract<23:16>(v10582)
  t572 = extract<15:8>(v10582)
  t573 = extract<63:56>(v10595)
  t574 = extract<55:48>(v10595)
  t575 = extract<47:40>(v10595)
  t576 = extract<39:32>(v10595)
  t577 = extract<31:24>(v10595)
  t578 = extract<23:16>(v10595)
  t579 = extract<15:8>(v10595)
  t580 = extract<63:56>(v10608)
  t581 = extract<55:48>(v10608)
  t582 = extract<47:40>(v10608)
  t583 = extract<39:32>(v10608)
  t584 = extract<31:24>(v10608)
  t585 = extract<23:16>(v10608)
  t586 = extract<15:8>(v10608)
  t587 = extract<63:56>(v10621)
  t588 = extract<55:48>(v10621)
  t589 = extract<47:40>(v10621)
  t590 = extract<39:32>(v10621)
  t591 = extract<31:24>(v10621)
  t592 = extract<23:16>(v10621)
  t593 = extract<15:8>(v10621)
  t594 = extract<63:56>(v10884)
  t595 = extract<55:48>(v10884)
  t596 = extract<47:40>(v10884)
  t597 = extract<39:32>(v10884)
  t598 = extract<31:24>(v10884)
  t599 = extract<23:16>(v10884)
  t600 = extract<15:8>(v10884)
  t601 = extract<63:56>(v11122)
  t602 = extract<55:48>(v11122)
  t603 = extract<47:40>(v11122)
  t604 = extract<39:32>(v11122)
  t605 = extract<31:24>(v11122)
  t606 = extract<23:16>(v11122)
  t607 = extract<15:8>(v11122)
  t608 = extract<63:56>(v11183)
  t609 = extract<55:48>(v11183)
  t610 = extract<47:40>(v11183)
  t611 = extract<39:32>(v11183)
  t612 = extract<31:24>(v11183)
  t613 = extract<23:16>(v11183)
  t614 = extract<15:8>(v11183)
  t615 = (v11214 - v11216)
  t616 = extract<63:56>(v11214)
  t617 = extract<55:48>(v11214)
  t618 = extract<47:40>(v11214)
  t619 = extract<39:32>(v11214)
  t620 = extract<31:24>(v11214)
  t621 = extract<23:16>(v11214)
  t622 = extract<15:8>(v11214)
  t623 = extract<63:56>(v11628)
  t624 = extract<55:48>(v11628)
  t625 = extract<47:40>(v11628)
  t626 = extract<39:32>(v11628)
  t627 = extract<31:24>(v11628)
  t628 = extract<23:16>(v11628)
  t629 = extract<15:8>(v11628)
  t630 = extract<63:56>(v11697)
  t631 = extract<55:48>(v11697)
  t632 = extract<47:40>(v11697)
  t633 = extract<39:32>(v11697)
  t634 = extract<31:24>(v11697)
  t635 = extract<23:16>(v11697)
  t636 = extract<15:8>(v11697)
  t637 = extract<63:56>(v11710)
  t638 = extract<55:48>(v11710)
  t639 = extract<47:40>(v11710)
  t640 = extract<39:32>(v11710)
  t641 = extract<31:24>(v11710)
  t642 = extract<23:16>(v11710)
  t643 = extract<15:8>(v11710)
  t644 = extract<63:56>(v11738)
  t645 = extract<55:48>(v11738)
  t646 = extract<47:40>(v11738)
  t647 = extract<39:32>(v11738)
  t648 = extract<31:24>(v11738)
  t649 = extract<23:16>(v11738)
  t650 = extract<15:8>(v11738)
  t651 = extract<63:56>(v11294)
  t652 = extract<55:48>(v11294)
  t653 = extract<47:40>(v11294)
  t654 = extract<39:32>(v11294)
  t655 = extract<31:24>(v11294)
  t656 = extract<23:16>(v11294)
  t657 = extract<15:8>(v11294)
  t658 = (extract<31:0>(v12001) & extract<31:0>(v11233))
  t659 = extract<63:56>(v12257)
  t660 = extract<55:48>(v12257)
  t661 = extract<47:40>(v12257)
  t662 = extract<39:32>(v12257)
  t663 = extract<31:24>(v12257)
  t664 = extract<23:16>(v12257)
  t665 = extract<15:8>(v12257)
  t666 = extract<63:56>(v12286)
  t667 = extract<55:48>(v12286)
  t668 = extract<47:40>(v12286)
  t669 = extract<39:32>(v12286)
  t670 = extract<31:24>(v12286)
  t671 = extract<23:16>(v12286)
  t672 = extract<15:8>(v12286)
  t673 = extract<63:56>(v12330)
  t674 = extract<55:48>(v12330)
  t675 = extract<47:40>(v12330)
  t676 = extract<39:32>(v12330)
  t677 = extract<31:24>(v12330)
  t678 = extract<23:16>(v12330)
  t679 = extract<15:8>(v12330)
  t680 = extract<63:56>(v12361)
  t681 = extract<55:48>(v12361)
  t682 = extract<47:40>(v12361)
  t683 = extract<39:32>(v12361)
  t684 = extract<31:24>(v12361)
  t685 = extract<23:16>(v12361)
  t686 = extract<15:8>(v12361)
  t687 = extract<63:56>(v12402)
  t688 = extract<55:48>(v12402)
  t689 = extract<47:40>(v12402)
  t690 = extract<39:32>(v12402)
  t691 = extract<31:24>(v12402)
  t692 = extract<23:16>(v12402)
  t693 = extract<15:8>(v12402)
  t694 = extract<63:56>(v12447)
  t695 = extract<55:48>(v12447)
  t696 = extract<47:40>(v12447)
  t697 = extract<39:32>(v12447)
  t698 = extract<31:24>(v12447)
  t699 = extract<23:16>(v12447)
  t700 = extract<15:8>(v12447)
  t701 = concat(v2633, v2634, v2635, v2636, v2637, v2638, v2639, v2640, v12370, v12371, v12372, v12373, v12374, v12375, v12376, v12377)
  t702 = concat(v2554, v2555, v2556, v2557, v2558, v2559, v2560, v2561, v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542)
  t703 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v12339, v12340, v12341, v12342, v12343, v12344, v12345, v12346)
  t704 = concat(v2475, v2476, v2477, v2478, v2479, v2480, v2481, v2482, v2464, v2465, v2466, v2467, v2468, v2469, v2470, v2471)
  t705 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t706 = concat(v2376, v2377, v2378, v2379, v2380, v2381, v2382, v2383, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t707 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t708 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v10624, v10625, v10626, v10627, v10628, v10629, v10630, v10631)
  t709 = concat(v10611, v10612, v10613, v10614, v10615, v10616, v10617, v10618, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t710 = concat(v10598, v10599, v10600, v10601, v10602, v10603, v10604, v10605, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t711 = concat(v12306, v12307, v12308, v12309, v12310, v12311, v12312, v12313, v12295, v12296, v12297, v12298, v12299, v12300, v12301, v12302)
  t712 = extract<63:56>(v13351)
  t713 = extract<55:48>(v13351)
  t714 = extract<47:40>(v13351)
  t715 = extract<39:32>(v13351)
  t716 = extract<31:24>(v13351)
  t717 = extract<23:16>(v13351)
  t718 = extract<15:8>(v13351)
  t719 = extract<63:56>(v13372)
  t720 = extract<55:48>(v13372)
  t721 = extract<47:40>(v13372)
  t722 = extract<39:32>(v13372)
  t723 = extract<31:24>(v13372)
  t724 = extract<23:16>(v13372)
  t725 = extract<15:8>(v13372)
  t726 = extract<63:56>(v12506)
  t727 = extract<55:48>(v12506)
  t728 = extract<47:40>(v12506)
  t729 = extract<39:32>(v12506)
  t730 = extract<31:24>(v12506)
  t731 = extract<23:16>(v12506)
  t732 = extract<15:8>(v12506)
  t733 = (v13437 - v13439)
  t734 = extract<63:56>(v13437)
  t735 = extract<55:48>(v13437)
  t736 = extract<47:40>(v13437)
  t737 = extract<39:32>(v13437)
  t738 = extract<31:24>(v13437)
  t739 = extract<23:16>(v13437)
  t740 = extract<15:8>(v13437)
  t741 = extract<63:56>(v13851)
  t742 = extract<55:48>(v13851)
  t743 = extract<47:40>(v13851)
  t744 = extract<39:32>(v13851)
  t745 = extract<31:24>(v13851)
  t746 = extract<23:16>(v13851)
  t747 = extract<15:8>(v13851)
  t748 = extract<63:56>(v13920)
  t749 = extract<55:48>(v13920)
  t750 = extract<47:40>(v13920)
  t751 = extract<39:32>(v13920)
  t752 = extract<31:24>(v13920)
  t753 = extract<23:16>(v13920)
  t754 = extract<15:8>(v13920)
  t755 = extract<63:56>(v13933)
  t756 = extract<55:48>(v13933)
  t757 = extract<47:40>(v13933)
  t758 = extract<39:32>(v13933)
  t759 = extract<31:24>(v13933)
  t760 = extract<23:16>(v13933)
  t761 = extract<15:8>(v13933)
  t762 = extract<63:56>(v13961)
  t763 = extract<55:48>(v13961)
  t764 = extract<47:40>(v13961)
  t765 = extract<39:32>(v13961)
  t766 = extract<31:24>(v13961)
  t767 = extract<23:16>(v13961)
  t768 = extract<15:8>(v13961)
  t769 = extract<63:56>(v13517)
  t770 = extract<55:48>(v13517)
  t771 = extract<47:40>(v13517)
  t772 = extract<39:32>(v13517)
  t773 = extract<31:24>(v13517)
  t774 = extract<23:16>(v13517)
  t775 = extract<15:8>(v13517)
  t776 = (extract<31:0>(v14224) & extract<31:0>(v13456))
  t777 = (v14315 - v14322)
  t778 = ((((~(v13450) & ~(v13454)) == 1) ? 0x1 : 0x0) & ((v14253 == 1) ? 0x1 : 0x0))
  t779 = zext<?>(v14385)
  t780 = (extract<31:0>(v14343) & v14386)
  t781 = extract<63:56>(v14483)
  t782 = extract<55:48>(v14483)
  t783 = extract<47:40>(v14483)
  t784 = extract<39:32>(v14483)
  t785 = extract<31:24>(v14483)
  t786 = extract<23:16>(v14483)
  t787 = extract<15:8>(v14483)
  t788 = extract<63:56>(v14512)
  t789 = extract<55:48>(v14512)
  t790 = extract<47:40>(v14512)
  t791 = extract<39:32>(v14512)
  t792 = extract<31:24>(v14512)
  t793 = extract<23:16>(v14512)
  t794 = extract<15:8>(v14512)
  t795 = extract<63:56>(v14556)
  t796 = extract<55:48>(v14556)
  t797 = extract<47:40>(v14556)
  t798 = extract<39:32>(v14556)
  t799 = extract<31:24>(v14556)
  t800 = extract<23:16>(v14556)
  t801 = extract<15:8>(v14556)
  t802 = extract<63:56>(v14587)
  t803 = extract<55:48>(v14587)
  t804 = extract<47:40>(v14587)
  t805 = extract<39:32>(v14587)
  t806 = extract<31:24>(v14587)
  t807 = extract<23:16>(v14587)
  t808 = extract<15:8>(v14587)
  t809 = extract<63:56>(v14341)
  t810 = extract<55:48>(v14341)
  t811 = extract<47:40>(v14341)
  t812 = extract<39:32>(v14341)
  t813 = extract<31:24>(v14341)
  t814 = extract<23:16>(v14341)
  t815 = extract<15:8>(v14341)
  t816 = extract<63:56>(v14628)
  t817 = extract<55:48>(v14628)
  t818 = extract<47:40>(v14628)
  t819 = extract<39:32>(v14628)
  t820 = extract<31:24>(v14628)
  t821 = extract<23:16>(v14628)
  t822 = extract<15:8>(v14628)
  t823 = extract<63:56>(v14673)
  t824 = extract<55:48>(v14673)
  t825 = extract<47:40>(v14673)
  t826 = extract<39:32>(v14673)
  t827 = extract<31:24>(v14673)
  t828 = extract<23:16>(v14673)
  t829 = extract<15:8>(v14673)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180abcb4a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d0d07c: mov rbp, rsp
    rbp = v2770;

    // 0x180d0d086: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180d0d08e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180d0d09d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180d0d0b8: mov r14, rdi
    r14 = v2826;

    // 0x180d0d0d9: mov rdi, rcx
    rdi = v2841;

    // 0x180d0d0dc: mov r13, rcx
    r13 = v2841;

    // 0x180d0d0ee: mov r9, rcx
    r9 = v2872;

    // 0x180d0d0f1: mov r11, rcx
    r11 = v2872;

    // 0x180d0d0f4: xor r9, r8
    r9 = v2874;

    // 0x180d0d0fb: mov rcx, r9
    rcx = v2887;

    // 0x180d0d102: mov rsi, r9
    rsi = v2887;

    // 0x180d0d12a: mov r8, r11
    r8 = v2878;

    // 0x180d0d12d: mov rbx, r11
    rbx = v2878;

    // 0x180d0d130: xor r8, rdi
    r8 = v2937;

    // 0x180d0d137: mov rcx, r8
    rcx = v2950;

    // 0x180d0d13e: mov r9, r8
    r9 = v2950;

    // 0x180d0d152: mov r11, r9
    r11 = v2986;

    // 0x180d0d16c: mov r8, rbx
    r8 = v2941;

    // 0x180d0d173: xor r8, rsi
    r8 = v3008;

    // 0x180d0d17a: mov rcx, r8
    rcx = v3030;

    // 0x180d0d181: mov r9, r8
    r9 = v3030;

    // 0x180d0d188: shr r9, cl
    r9 = v3045;

    // 0x180d0d1ab: or rcx, rdi
    rcx = v3001;

    // 0x180d0d1bc: mov r8, rbx
    r8 = v2941;

    // 0x180d0d1bf: xor r8, rdi
    r8 = v3113;

    // 0x180d0d1c6: mov rcx, r8
    rcx = v3124;

    // 0x180d0d1cd: mov r9, r8
    r9 = v3124;

    // 0x180d0d1f8: mov rsi, rcx
    rsi = v3185;

    // 0x180d0d216: imul rdx, rsi
    rdx = v2918;

    // 0x180d0d21a: mov r8, rsi
    r8 = v3192;

    // 0x180d0d239: mov rdx, r13
    rdx = v2862;

    // 0x180d0d25c: imul rsi, r8
    rsi = v3301;

    // 0x180d0d274: mov rax, r13
    rax = v2862;

    // 0x180d0d28b: mov rdx, r14
    rdx = v2828;

    // 0x180d0d296: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180d0d2a1: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d0d2ad: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180d0d2b9: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180d0d2c5: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180d0d2d1: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180d0d2e0: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180d0d2ef: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180d0d3da: mov rax, rdx
    rax = v3722;

    // 0x180d0d46f: mov rsi, r11
    rsi = v4071;

    // 0x180d0d472: xor rsi, rax
    rsi = v4078;

    // 0x180d0d479: mov rcx, rsi
    rcx = v4089;

    // 0x180d0d480: mov rdi, rsi
    rdi = v4089;

    // 0x180d0d49b: mov rsi, r11
    rsi = v4071;

    // 0x180d0d49e: xor rsi, rax
    rsi = v4129;

    // 0x180d0d4a5: mov rcx, rsi
    rcx = v4140;

    // 0x180d0d4ac: mov r8, rsi
    r8 = v4140;

    // 0x180d0d4dd: mov r8, r11
    r8 = v4071;

    // 0x180d0d4e0: xor r8, rax
    r8 = v4206;

    // 0x180d0d4e7: mov rcx, r8
    rcx = v4217;

    // 0x180d0d4ee: mov r9, r8
    r9 = v4217;

    // 0x180d0d4ff: or rsi, qword ptr [rbp - 0x48]
    rsi = v3192;

    // 0x180d0d524: mov r9, r11
    r9 = v4071;

    // 0x180d0d527: xor r9, rax
    r9 = v4290;

    // 0x180d0d52e: mov rcx, r9
    rcx = v4301;

    // 0x180d0d535: mov r10, r9
    r10 = v4301;

    // 0x180d0d55c: or rdi, r8
    rdi = v4288;

    // 0x180d0d55f: or rdi, rsi
    rdi = v4257;

    // 0x180d0d562: mov r10, qword ptr [rbp - 0x38]
    r10 = v3196;

    // 0x180d0d566: mov rax, qword ptr [rbp - 0x10]
    rax = v3341;

    // 0x180d0d57a: mov rax, qword ptr [rbp - 0x18]
    rax = v3371;

    // 0x180d0d57e: imul rax, rdi
    rax = v4403;

    // 0x180d0d58f: mov r8, qword ptr [rbp - 0x20]
    r8 = v2807;

    // 0x180d0d596: mov r9, qword ptr [rbp - 0x30]
    r9 = v2862;

    // 0x180d0d59a: mov rdx, r9
    rdx = v4428;

    // 0x180d0d5ad: imul rsi, rdi
    rsi = v4442;

    // 0x180d0d5d8: mov rax, r9
    rax = v4428;

    // 0x180d0d5ef: mov rax, qword ptr [rbp - 0x58]
    rax = v2828;

    // 0x180d0d611: or rbx, r11
    rbx = v4071;

    // 0x180d0d65d: mov rdx, rdi
    rdx = v4686;

    // 0x180d0d671: or rbx, rdx
    rbx = v4707;

    // 0x180d0d6c9: mov r9, r15
    r9 = v4886;

    // 0x180d0d6dd: or rbx, r9
    rbx = v4896;

    // 0x180d0d73b: mov rax, r11
    rax = v5079;

    // 0x180d0d74f: or rbx, rax
    rbx = v5083;

    // 0x180d0d75c: mov rax, rbx
    rax = v5099;

    // 0x180d0d75f: xor rax, rdx
    rax = v5106;

    // 0x180d0d766: mov rcx, rax
    rcx = v5117;

    // 0x180d0d76d: mov rsi, rax
    rsi = v5117;

    // 0x180d0d784: mov r8, rbx
    r8 = v5099;

    // 0x180d0d787: xor r8, rdi
    r8 = v5153;

    // 0x180d0d78e: mov rcx, r8
    rcx = v5164;

    // 0x180d0d795: mov rax, r8
    rax = v5164;

    // 0x180d0d7c9: mov rdi, rbx
    rdi = v5099;

    // 0x180d0d7cc: xor rdi, rsi
    rdi = v5234;

    // 0x180d0d7d3: mov rcx, rdi
    rcx = v5245;

    // 0x180d0d7da: mov r8, rdi
    r8 = v5245;

    // 0x180d0d7eb: mov r9, qword ptr [rbp - 0x48]
    r9 = v3192;

    // 0x180d0d7ef: or rdx, r9
    rdx = v5285;

    // 0x180d0d812: xor rbx, rdi
    rbx = v5320;

    // 0x180d0d819: mov rcx, rbx
    rcx = v5329;

    // 0x180d0d820: mov r8, rbx
    r8 = v5329;

    // 0x180d0d846: or rax, rsi
    rax = v5318;

    // 0x180d0d849: or rax, rdx
    rax = v5287;

    // 0x180d0d84c: mov r8, qword ptr [rbp - 0x38]
    r8 = v3196;

    // 0x180d0d850: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4482;

    // 0x180d0d867: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4512;

    // 0x180d0d86b: imul rcx, rax
    rcx = v5431;

    // 0x180d0d87c: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2807;

    // 0x180d0d883: mov r10, qword ptr [rbp - 0x30]
    r10 = v2862;

    // 0x180d0d887: mov rdx, r10
    rdx = v5456;

    // 0x180d0d89a: imul rsi, rax
    rsi = v5470;

    // 0x180d0d8b1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4686;

    // 0x180d0d8e8: mov rax, r10
    rax = v5456;

    // 0x180d0d8f8: mov rdi, rcx
    rdi = v5564;

    // 0x180d0d8fb: mov r8, rcx
    r8 = v5564;

    // 0x180d0d8fe: xor rdi, rsi
    rdi = v5601;

    // 0x180d0d905: mov rcx, rdi
    rcx = v5614;

    // 0x180d0d90c: mov rdx, rdi
    rdx = v5614;

    // 0x180d0d938: mov rsi, r8
    rsi = v5605;

    // 0x180d0d93b: mov r10, r8
    r10 = v5605;

    // 0x180d0d93e: xor rsi, rax
    rsi = v5675;

    // 0x180d0d945: mov rcx, rsi
    rcx = v5688;

    // 0x180d0d94c: mov rdi, rsi
    rdi = v5688;

    // 0x180d0d95d: mov rax, qword ptr [rbp - 0x58]
    rax = v2828;

    // 0x180d0d96c: mov r8, rdi
    r8 = v5724;

    // 0x180d0d98f: mov rsi, r10
    rsi = v5679;

    // 0x180d0d996: xor rsi, rdx
    rsi = v5776;

    // 0x180d0d99d: mov rcx, rsi
    rcx = v5798;

    // 0x180d0d9a4: mov rdi, rsi
    rdi = v5798;

    // 0x180d0d9b5: or rax, r9
    rax = v5285;

    // 0x180d0d9bb: mov r9, r8
    r9 = v5745;

    // 0x180d0d9e5: mov rdi, r10
    rdi = v5679;

    // 0x180d0d9e8: xor rdi, rsi
    rdi = v5894;

    // 0x180d0d9ef: mov rcx, rdi
    rcx = v5905;

    // 0x180d0d9f6: mov r8, rdi
    r8 = v5905;

    // 0x180d0da23: or rcx, rdx
    rcx = v5892;

    // 0x180d0da26: or rcx, rax
    rcx = v5838;

    // 0x180d0db01: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5999;

    // 0x180d0db5a: mov rax, qword ptr [rbp - 0x40]
    rax = v3542;

    // 0x180d0db62: or rbx, rax
    rbx = v6517;

    // 0x180d0db65: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3666;

    // 0x180d0db7d: or rbx, rcx
    rbx = v6533;

    // 0x180d0db8d: mov rax, qword ptr [rbp - 0x98]
    rax = v3855;

    // 0x180d0db98: or rbx, rax
    rbx = v6567;

    // 0x180d0dba8: mov rax, qword ptr [rbp - 0x88]
    rax = v4042;

    // 0x180d0dbb3: or rbx, rax
    rbx = v6592;

    // 0x180d0dbc0: mov rsi, rbx
    rsi = v6599;

    // 0x180d0dbc3: xor rsi, rax
    rsi = v6606;

    // 0x180d0dbca: mov rcx, rsi
    rcx = v6617;

    // 0x180d0dbd1: mov rdx, rsi
    rdx = v6617;

    // 0x180d0dbe5: mov r8, rbx
    r8 = v6599;

    // 0x180d0dbe8: xor r8, rdi
    r8 = v6646;

    // 0x180d0dbef: mov rcx, r8
    rcx = v6657;

    // 0x180d0dbf6: mov r13, r8
    r13 = v6657;

    // 0x180d0dc2d: or rax, qword ptr [rbp - 0x68]
    rax = v5977;

    // 0x180d0dc3b: mov rsi, rbx
    rsi = v6599;

    // 0x180d0dc3e: xor rsi, rdx
    rsi = v6761;

    // 0x180d0dc45: mov rcx, rsi
    rcx = v6772;

    // 0x180d0dc4c: mov rdi, rsi
    rdi = v6772;

    // 0x180d0dc80: mov rdi, rbx
    rdi = v6599;

    // 0x180d0dc83: xor rdi, rsi
    rdi = v6842;

    // 0x180d0dc8a: mov rcx, rdi
    rcx = v6853;

    // 0x180d0dc91: mov r8, rdi
    r8 = v6853;

    // 0x180d0dcbb: or rcx, rdx
    rcx = v6836;

    // 0x180d0dcbe: or rcx, rax
    rcx = v6754;

    // 0x180d0dcc1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3196;

    // 0x180d0dcc5: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5573;

    // 0x180d0dcd9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5645;

    // 0x180d0dcdd: imul rdx, rcx
    rdx = v6959;

    // 0x180d0dce4: mov r12, rax
    r12 = v6965;

    // 0x180d0dcf5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2862;

    // 0x180d0dd09: imul rsi, rcx
    rsi = v6996;

    // 0x180d0dd1a: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3485;

    // 0x180d0dd21: mov r8, r11
    r8 = v7018;

    // 0x180d0dd24: xor r8, rdi
    r8 = t1;

    // 0x180d0dd27: imul r8, rdi
    r8 = t2;

    // 0x180d0dd2b: mov rcx, r8
    rcx = v7029;

    // 0x180d0dd2e: shr rcx, 0x3c
    rcx = t3;

    // 0x180d0dd32: mov rdx, r8
    rdx = v7029;

    // 0x180d0dd35: shr rdx, 0x20
    rdx = t4;

    // 0x180d0dd39: shr rdx, cl
    rdx = t5;

    // 0x180d0dd4c: xor rdx, r8
    rdx = t6;

    // 0x180d0dd4f: imul rdx, rdi
    rdx = t7;

    // 0x180d0dd5d: mov rsi, r11
    rsi = v7018;

    // 0x180d0dd60: xor rsi, rax
    rsi = t8;

    // 0x180d0dd63: imul rsi, rax
    rsi = t9;

    // 0x180d0dd67: mov rcx, rsi
    rcx = v7098;

    // 0x180d0dd6a: shr rcx, 0x3c
    rcx = t10;

    // 0x180d0dd6e: mov r14, rsi
    r14 = v7098;

    // 0x180d0dd71: shr r14, 0x20
    r14 = t11;

    // 0x180d0dd75: shr r14, cl
    r14 = t12;

    // 0x180d0dd82: mov r8, r11
    r8 = v7018;

    // 0x180d0dd85: xor r8, rdi
    r8 = t13;

    // 0x180d0dd88: imul r8, rdi
    r8 = t14;

    // 0x180d0dd8c: mov rcx, r8
    rcx = v7138;

    // 0x180d0dd8f: shr rcx, 0x3c
    rcx = t15;

    // 0x180d0dd93: mov r9, r8
    r9 = v7138;

    // 0x180d0dd96: shr r9, 0x20
    r9 = t16;

    // 0x180d0dd9a: shr r9, cl
    r9 = t17;

    // 0x180d0dd9d: xor r14, rsi
    r14 = t18;

    // 0x180d0dda0: imul r14, rax
    r14 = t19;

    // 0x180d0dda4: mov r15, r14
    r15 = v7174;

    // 0x180d0dda7: xor r9, r8
    r9 = t20;

    // 0x180d0ddaa: imul r9, rdi
    r9 = t21;

    // 0x180d0ddae: xor r9, rdx
    r9 = t22;

    // 0x180d0ddbb: xor rax, r9
    rax = t23;

    // 0x180d0ddc8: mov rdi, r11
    rdi = v7018;

    // 0x180d0ddcb: xor rdi, rsi
    rdi = t24;

    // 0x180d0ddce: imul rdi, rsi
    rdi = t25;

    // 0x180d0ddd2: mov rcx, rdi
    rcx = v7218;

    // 0x180d0ddd5: shr rcx, 0x3c
    rcx = t26;

    // 0x180d0ddd9: mov r8, rdi
    r8 = v7218;

    // 0x180d0dddc: shr r8, 0x20
    r8 = t27;

    // 0x180d0dde0: shr r8, cl
    r8 = t28;

    // 0x180d0dde3: xor r8, rdi
    r8 = t29;

    // 0x180d0dde6: imul r8, rsi
    r8 = t30;

    // 0x180d0ddea: xor r8, rdx
    r8 = t31;

    // 0x180d0ddf7: xor rcx, r8
    rcx = t32;

    // 0x180d0ddfa: mov r14, qword ptr [rbp - 0x58]
    r14 = v2828;

    // 0x180d0de0e: mov r12, r14
    r12 = v7274;

    // 0x180d0de11: xor r15, rdx
    r15 = t33;

    // 0x180d0de25: add r9, r15
    r9 = t34;

    // 0x180d0de2a: or rcx, rax
    rcx = t35;

    // 0x180d0de2d: sete sil
    rsi = t36;

    // 0x180d0de3b: mov r8, r11
    r8 = v7018;

    // 0x180d0de3e: xor r8, rax
    r8 = t37;

    // 0x180d0de41: imul r8, rax
    r8 = t38;

    // 0x180d0de45: mov rcx, r8
    rcx = v7363;

    // 0x180d0de48: shr rcx, 0x3c
    rcx = t39;

    // 0x180d0de4c: mov rdi, r8
    rdi = v7363;

    // 0x180d0de4f: shr rdi, 0x20
    rdi = t40;

    // 0x180d0de53: shr rdi, cl
    rdi = t41;

    // 0x180d0de56: xor rdi, r8
    rdi = t42;

    // 0x180d0de59: imul rdi, rax
    rdi = t43;

    // 0x180d0de5d: xor rdi, rdx
    rdi = t44;

    // 0x180d0de72: sete al
    rax = t45;

    // 0x180d0de75: and eax, esi
    rax = t46;

    // 0x180d0de77: mov r10, rax
    r10 = v7425;

    // 0x180d0de8b: mov r11, qword ptr [rbp - 0x60]
    r11 = v2941;

    // 0x180d0de8f: mov rdx, r11
    rdx = v7447;

    // 0x180d0de92: xor rdx, rsi
    rdx = v7445;

    // 0x180d0de99: mov rcx, rdx
    rcx = v7458;

    // 0x180d0dea0: mov rax, rdx
    rax = v7458;

    // 0x180d0deb7: mov r8, r11
    r8 = v7447;

    // 0x180d0deba: xor r8, rdi
    r8 = v7494;

    // 0x180d0dec1: mov rcx, r8
    rcx = v7505;

    // 0x180d0dec8: mov rdx, r8
    rdx = v7505;

    // 0x180d0deea: mov rdi, r11
    rdi = v7447;

    // 0x180d0deed: xor rdi, rsi
    rdi = v7556;

    // 0x180d0def4: mov rcx, rdi
    rcx = v7567;

    // 0x180d0defb: mov r8, rdi
    r8 = v7567;

    // 0x180d0df29: imul r9, r10
    r9 = t47;

    // 0x180d0df2f: or rsi, rcx
    rsi = v7598;

    // 0x180d0df3f: mov rdi, r11
    rdi = v7447;

    // 0x180d0df42: xor rdi, rsi
    rdi = v7652;

    // 0x180d0df49: mov rcx, rdi
    rcx = v7663;

    // 0x180d0df50: mov r8, rdi
    r8 = v7663;

    // 0x180d0df7b: mov r8, rcx
    r8 = v7724;

    // 0x180d0df8c: mov rsi, r11
    rsi = v7447;

    // 0x180d0df8f: xor rsi, rax
    rsi = v7744;

    // 0x180d0df96: mov rcx, rsi
    rcx = v7755;

    // 0x180d0df9d: mov rdi, rsi
    rdi = v7755;

    // 0x180d0dfb8: mov rax, rdi
    rax = v7795;

    // 0x180d0dfbb: sub rax, r9
    rax = t48;

    // 0x180d0dfc8: add rdi, rax
    rdi = t49;

    // 0x180d0dfcb: imul rdi, r8
    rdi = v7825;

    // 0x180d0dfcf: add rdi, r9
    rdi = t50;

    // 0x180d0dfdc: mov r11, qword ptr [rbp - 0x10]
    r11 = v5999;

    // 0x180d0dfe0: mov rdx, r11
    rdx = v7847;

    // 0x180d0dfe3: xor rdx, rax
    rdx = v7845;

    // 0x180d0dfea: mov rcx, rdx
    rcx = v7858;

    // 0x180d0dff1: mov r15, rdx
    r15 = v7858;

    // 0x180d0e005: mov r8, r11
    r8 = v7847;

    // 0x180d0e008: xor r8, rsi
    r8 = v7887;

    // 0x180d0e00f: mov rcx, r8
    rcx = v7898;

    // 0x180d0e016: mov r9, r8
    r9 = v7898;

    // 0x180d0e048: mov rsi, r11
    rsi = v7847;

    // 0x180d0e04b: xor rsi, rdx
    rsi = v7965;

    // 0x180d0e052: mov rcx, rsi
    rcx = v7976;

    // 0x180d0e059: mov r8, rsi
    r8 = v7976;

    // 0x180d0e08a: sub r14, rdi
    r14 = t51;

    // 0x180d0e0a8: mov r8, r11
    r8 = v7847;

    // 0x180d0e0ab: xor r8, rdx
    r8 = v8077;

    // 0x180d0e0b2: mov rcx, r8
    rcx = v8088;

    // 0x180d0e0b9: mov r9, r8
    r9 = v8088;

    // 0x180d0e0e2: mov r8, rdx
    r8 = v8159;

    // 0x180d0e0ef: mov rdx, r11
    rdx = v7847;

    // 0x180d0e0f2: xor rdx, rsi
    rdx = v8163;

    // 0x180d0e0f9: mov rcx, rdx
    rcx = v8174;

    // 0x180d0e100: mov r9, rdx
    r9 = v8174;

    // 0x180d0e110: mov r10, r8
    r10 = v8205;

    // 0x180d0e128: mov rax, r9
    rax = v8236;

    // 0x180d0e12b: sub rax, rdi
    rax = t52;

    // 0x180d0e12e: sub rax, r14
    rax = v8256;

    // 0x180d0e13b: add rdx, rax
    rdx = t53;

    // 0x180d0e148: mov r8, qword ptr [rbp - 0x18]
    r8 = v5679;

    // 0x180d0e14c: xor r8, rax
    r8 = v8282;

    // 0x180d0e153: mov rcx, r8
    rcx = v8293;

    // 0x180d0e15a: mov r9, r8
    r9 = v8293;

    // 0x180d0e161: shr r9, cl
    r9 = v8308;

    // 0x180d0e171: xor rbx, r8
    rbx = v8329;

    // 0x180d0e178: mov rcx, rbx
    rcx = v8338;

    // 0x180d0e17f: mov r15, rbx
    r15 = v8338;

    // 0x180d0e1a3: mov r8, r9
    r8 = v8371;

    // 0x180d0e1b4: sub r8, rax
    r8 = v8413;

    // 0x180d0e1b7: sub r8, rdi
    r8 = t54;

    // 0x180d0e1c4: add r9, r8
    r9 = t55;

    // 0x180d0e1c7: add r9, r15
    r9 = t56;

    // 0x180d0e1ca: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5874;

    // 0x180d0e1d1: or rcx, qword ptr [rbp - 0x50]
    rcx = v5756;

    // 0x180d0e1e9: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6739;

    // 0x180d0e1f3: mov r11, qword ptr [rbp - 0x48]
    r11 = v3192;

    // 0x180d0e208: mov r10, qword ptr [rbp - 0x60]
    r10 = v2941;

    // 0x180d0e20c: xor r10, r8
    r10 = v8547;

    // 0x180d0e213: mov rcx, r10
    rcx = v8558;

    // 0x180d0e21a: mov rsi, r10
    rsi = v8558;

    // 0x180d0e236: mov rcx, rsi
    rcx = v8598;

    // 0x180d0e239: sub rcx, rdi
    rcx = t57;

    // 0x180d0e23c: sub rcx, r14
    rcx = v8618;

    // 0x180d0e23f: sub rcx, rdx
    rcx = v8626;

    // 0x180d0e246: sub rcx, r9
    rcx = v8634;

    // 0x180d0e253: add rdx, rcx
    rdx = t58;

    // 0x180d0e256: add rdi, qword ptr [rbp - 0xf0]
    rdi = t59;

    // 0x180d0e25d: add rdi, rax
    rdi = v8664;

    // 0x180d0e260: add rdi, r9
    rdi = v8672;

    // 0x180d0e26d: add rax, rdi
    rax = t60;

    // 0x180d0e274: add rax, rdx
    rax = v8690;

    // 0x180d0e280: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3420;

    // 0x180d0e287: mov eax, r14d
    rax = t61;

    // 0x180d0e28a: and eax, edx
    rax = t62;

    // 0x180d0e28c: mov ecx, r14d
    rcx = t63;

    // 0x180d0e28f: and ecx, 0x3b849
    rcx = t64;

    // 0x180d0e295: add ecx, ecx
    rcx = t65;

    // 0x180d0e297: lea edi, [r14 + 0x13b849]
    rdi = t66;

    // 0x180d0e29e: and edi, edx
    rdi = t67;

    // 0x180d0e2a0: neg ecx
    rcx = t68;

    // 0x180d0e2a2: add ecx, r14d
    rcx = t69;

    // 0x180d0e2a5: add ecx, 0x13b849
    rcx = t70;

    // 0x180d0e2ab: and ecx, edx
    rcx = t71;

    // 0x180d0e2ad: mov r8, r14
    r8 = v8723;

    // 0x180d0e2b0: shr r8, 0x15
    r8 = t72;

    // 0x180d0e2b4: mov r10d, r8d
    r10 = t73;

    // 0x180d0e2b7: and r10d, edx
    r10 = t74;

    // 0x180d0e2ba: mov r11, r14
    r11 = v8723;

    // 0x180d0e2bd: shr r11, 0x14
    r11 = t75;

    // 0x180d0e2c1: and r11d, 0xf19eb
    r11 = t76;

    // 0x180d0e2cc: seta sil
    rsi = t77;

    // 0x180d0e2d2: adc r8d, 0x78cf5
    r8 = t78;

    // 0x180d0e2d9: mov eax, r8d
    rax = t78;

    // 0x180d0e2dc: sub eax, r11d
    rax = t79;

    // 0x180d0e2df: sub eax, esi
    rax = t80;

    // 0x180d0e2e1: mov r15d, eax
    r15 = t80;

    // 0x180d0e2e4: shl rax, 0x15
    rax = t81;

    // 0x180d0e2e8: or rcx, rax
    rcx = t82;

    // 0x180d0e2eb: and r15d, edx
    r15 = t83;

    // 0x180d0e2ee: mov r9, r14
    r9 = v8723;

    // 0x180d0e2f1: shr r9, 0x2a
    r9 = t84;

    // 0x180d0e2f5: mov ebx, r9d
    rbx = t85;

    // 0x180d0e2f8: and ebx, edx
    rbx = t86;

    // 0x180d0e2fa: mov rax, r14
    rax = v8723;

    // 0x180d0e2fd: shr rax, 0x29
    rax = t87;

    // 0x180d0e301: and eax, 0x1a2732
    rax = t88;

    // 0x180d0e306: and r8d, edx
    r8 = t89;

    // 0x180d0e30e: seta dil
    rdi = t90;

    // 0x180d0e312: add r11d, esi
    r11 = t91;

    // 0x180d0e315: neg r11d
    r11 = t92;

    // 0x180d0e322: sete r13b
    r13 = t93;

    // 0x180d0e326: mov r11d, r13d
    r11 = t94;

    // 0x180d0e329: and r11d, esi
    r11 = t95;

    // 0x180d0e32c: or r11d, edi
    r11 = t96;

    // 0x180d0e332: adc r9d, 0xd1399
    r9 = t97;

    // 0x180d0e343: and rcx, r8
    rcx = t98;

    // 0x180d0e346: mov r8d, r9d
    r8 = t97;

    // 0x180d0e349: sub r8d, eax
    r8 = t99;

    // 0x180d0e34c: sub r8d, r11d
    r8 = t100;

    // 0x180d0e34f: mov r10d, r8d
    r10 = t100;

    // 0x180d0e352: shl r8, 0x2a
    r8 = t101;

    // 0x180d0e356: or rcx, r8
    rcx = t102;

    // 0x180d0e359: and r10d, edx
    r10 = t103;

    // 0x180d0e35c: and r9d, edx
    r9 = t104;

    // 0x180d0e35f: mov rdx, r14
    rdx = v8723;

    // 0x180d0e362: shr rdx, 0x3f
    rdx = t105;

    // 0x180d0e366: mov r8, qword ptr [rbp - 0x20]
    r8 = v2807;

    // 0x180d0e36a: xor edx, r8d
    rdx = t106;

    // 0x180d0e370: seta bl
    rbx = t107;

    // 0x180d0e373: xor bl, dl
    rbx = t108;

    // 0x180d0e37c: mov r9, qword ptr [rbp - 0x70]
    r9 = v7276;

    // 0x180d0e38b: mov r9, qword ptr [rbp - 0x78]
    r9 = v7291;

    // 0x180d0e393: seta dl
    rdx = t109;

    // 0x180d0e396: and r13b, sil
    r13 = t110;

    // 0x180d0e399: or dil, r13b
    rdi = t111;

    // 0x180d0e39c: or r11d, eax
    r11 = t112;

    // 0x180d0e39f: neg r11d
    r11 = t113;

    // 0x180d0e3a9: sete al
    rax = t114;

    // 0x180d0e3ac: and al, dil
    rax = t115;

    // 0x180d0e3af: or al, dl
    rax = t116;

    // 0x180d0e3b1: xor al, bl
    rax = t117;

    // 0x180d0e3b3: movzx eax, al
    rax = t118;

    // 0x180d0e3b6: shl rax, 0x3f
    rax = t119;

    // 0x180d0e3ba: btr rcx, 0x3f
    rcx = t120;

    // 0x180d0e3bf: or rcx, rax
    rcx = t121;

    // 0x180d0e3cf: mov r9, r8
    r9 = v9119;

    // 0x180d0e3d2: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2792;

    // 0x180d0e3d9: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3433;

    // 0x180d0e3e0: sub rdx, rsi
    rdx = t122;

    // 0x180d0e3e3: sub rdx, rax
    rdx = t123;

    // 0x180d0e3e6: mov rdi, rdx
    rdi = v9282;

    // 0x180d0e3f3: add rdx, rdi
    rdx = t124;

    // 0x180d0e406: mov r15, qword ptr [rbp - 0xf8]
    r15 = v7425;

    // 0x180d0e40d: mov rdi, r15
    rdi = v9320;

    // 0x180d0e410: mov r11, qword ptr [rbp - 0x30]
    r11 = v8051;

    // 0x180d0e414: or rdi, r11
    rdi = v9322;

    // 0x180d0e417: mov r10, qword ptr [rbp - 0x38]
    r10 = v7724;

    // 0x180d0e41b: or rdi, r10
    rdi = t125;

    // 0x180d0e41e: or rdi, qword ptr [rbp - 0x48]
    rdi = v9335;

    // 0x180d0e422: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8205;

    // 0x180d0e426: or rdi, rbx
    rdi = v9342;

    // 0x180d0e429: or rdi, qword ptr [rbp - 0x40]
    rdi = v9351;

    // 0x180d0e42d: imul rdx, rdi
    rdx = t126;

    // 0x180d0e431: add rsi, rdx
    rsi = t127;

    // 0x180d0e43b: sub r14, rcx
    r14 = t128;

    // 0x180d0e43e: imul r14, rdi
    r14 = t129;

    // 0x180d0e449: add r14, rcx
    r14 = t130;

    // 0x180d0e453: mov rax, qword ptr [rbp - 0xd8]
    rax = v3459;

    // 0x180d0e45a: sub rax, rcx
    rax = t131;

    // 0x180d0e45d: imul rax, rdi
    rax = t132;

    // 0x180d0e461: add rax, rcx
    rax = t133;

    // 0x180d0e46b: mov rax, qword ptr [rbp - 0xe0]
    rax = v3472;

    // 0x180d0e472: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3498;

    // 0x180d0e479: sub rax, rcx
    rax = t134;

    // 0x180d0e47c: imul rax, rdi
    rax = t135;

    // 0x180d0e480: add rax, rcx
    rax = t136;

    // 0x180d0e494: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2941;

    // 0x180d0e498: mov rsi, rdi
    rsi = v9500;

    // 0x180d0e49b: xor rsi, rax
    rsi = v9498;

    // 0x180d0e4a2: mov rcx, rsi
    rcx = v9511;

    // 0x180d0e4a9: mov rdx, rsi
    rdx = v9511;

    // 0x180d0e4c0: xor rdi, rsi
    rdi = v9547;

    // 0x180d0e4c7: mov rcx, rdi
    rcx = v9556;

    // 0x180d0e4ce: mov r8, rdi
    r8 = v9556;

    // 0x180d0e50a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2794;

    // 0x180d0e525: mov rsi, r15
    rsi = v9320;

    // 0x180d0e528: imul rsi, rcx
    rsi = t137;

    // 0x180d0e52c: mov rdi, rcx
    rdi = v9643;

    // 0x180d0e533: add r14, rsi
    r14 = t138;

    // 0x180d0e536: sub rax, r14
    rax = t139;

    // 0x180d0e543: add rcx, rax
    rcx = t140;

    // 0x180d0e553: imul rcx, r10
    rcx = v9681;

    // 0x180d0e557: add r14, rcx
    r14 = t141;

    // 0x180d0e561: sub rax, r14
    rax = t142;

    // 0x180d0e56e: add rdx, rax
    rdx = t143;

    // 0x180d0e571: add rcx, rsi
    rcx = t144;

    // 0x180d0e574: sub rdi, rcx
    rdi = t145;

    // 0x180d0e57f: sub rdi, rdx
    rdi = v9747;

    // 0x180d0e59c: mov r12, qword ptr [rbp - 0xb0]
    r12 = v9158;

    // 0x180d0e6b0: mov rdx, r14
    rdx = v10289;

    // 0x180d0e6b3: xor rdx, rax
    rdx = v10296;

    // 0x180d0e6ba: mov rcx, rdx
    rcx = v10307;

    // 0x180d0e6c1: mov rsi, rdx
    rsi = v10307;

    // 0x180d0e6dc: mov rdi, r14
    rdi = v10289;

    // 0x180d0e6df: xor rdi, rdx
    rdi = v10347;

    // 0x180d0e6e6: mov rcx, rdi
    rcx = v10358;

    // 0x180d0e6ed: mov rax, rdi
    rax = v10358;

    // 0x180d0e718: mov rdi, r14
    rdi = v10289;

    // 0x180d0e71b: xor rdi, rsi
    rdi = v10414;

    // 0x180d0e722: mov rcx, rdi
    rcx = v10425;

    // 0x180d0e729: mov r8, rdi
    r8 = v10425;

    // 0x180d0e754: xor r14, rdi
    r14 = v10481;

    // 0x180d0e75b: mov rcx, r14
    rcx = v10490;

    // 0x180d0e762: mov r8, r14
    r8 = v10490;

    // 0x180d0e76c: or rsi, rdx
    rsi = v10407;

    // 0x180d0e788: or rax, rsi
    rax = v10519;

    // 0x180d0e78b: mov r14, qword ptr [rbp - 0x100]
    r14 = v2673;

    // 0x180d0e792: mov rax, qword ptr [rbp - 0x18]
    rax = v8702;

    // 0x180d0e799: mov rax, qword ptr [rbp - 0xd0]
    rax = v9411;

    // 0x180d0e7a4: mov rax, qword ptr [rbp - 0xc8]
    rax = v9369;

    // 0x180d0e7af: mov rax, qword ptr [rbp - 0xd8]
    rax = v9444;

    // 0x180d0e7ba: mov rax, qword ptr [rbp - 0xe0]
    rax = v9479;

    // 0x180d0e7d2: or rdx, r12
    rdx = v10634;

    // 0x180d0e7df: imul rdx, r15
    rdx = v10650;

    // 0x180d0e7e3: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9755;

    // 0x180d0e7e7: mov r13, qword ptr [rbp - 0xc0]
    r13 = v9702;

    // 0x180d0e7ee: lea rax, [rsi + r13]
    rax = v10658;

    // 0x180d0e7f2: mov r12, qword ptr [rbp - 0xe8]
    r12 = v9778;

    // 0x180d0e7f9: add rax, r12
    rax = v10660;

    // 0x180d0e7fc: sub rdx, rax
    rdx = t146;

    // 0x180d0e809: mov r11, qword ptr [rbp - 0x60]
    r11 = v2941;

    // 0x180d0e80d: mov r8, r11
    r8 = v10682;

    // 0x180d0e810: xor r8, rbx
    r8 = v10680;

    // 0x180d0e817: mov rcx, r8
    rcx = v10693;

    // 0x180d0e81e: mov rdi, r8
    rdi = v10693;

    // 0x180d0e832: add rdx, rcx
    rdx = t147;

    // 0x180d0e83f: xor r11, r9
    r11 = v10732;

    // 0x180d0e846: mov rcx, r11
    rcx = v10741;

    // 0x180d0e84d: mov r10, r11
    r10 = v10741;

    // 0x180d0e879: sub rcx, r13
    rcx = t148;

    // 0x180d0e87c: sub rcx, rsi
    rcx = v10812;

    // 0x180d0e87f: sub rcx, r12
    rcx = v10820;

    // 0x180d0e882: mov r9, qword ptr [rbp - 0x40]
    r9 = v8509;

    // 0x180d0e88a: sub rcx, rdx
    rcx = v10828;

    // 0x180d0e897: add rsi, rcx
    rsi = t149;

    // 0x180d0e89a: add rdx, rax
    rdx = v10664;

    // 0x180d0e8a7: add rax, rdx
    rax = t150;

    // 0x180d0e8aa: mov r10, qword ptr [rbp - 0x48]
    r10 = v8529;

    // 0x180d0e8b2: add rax, rsi
    rax = v10870;

    // 0x180d0e8cd: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7308;

    // 0x180d0e8d4: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7795;

    // 0x180d0e8db: sub rdx, rcx
    rdx = t151;

    // 0x180d0e8e8: add rax, rdx
    rax = t152;

    // 0x180d0e8eb: imul rax, qword ptr [rbp - 0x38]
    rax = v10930;

    // 0x180d0e8f0: add rax, rcx
    rax = t153;

    // 0x180d0e8fd: sub rcx, rax
    rcx = t154;

    // 0x180d0e905: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8236;

    // 0x180d0e90c: sub rdx, rax
    rdx = t155;

    // 0x180d0e90f: sub rdx, rcx
    rdx = v10966;

    // 0x180d0e912: mov rsi, rdx
    rsi = v10974;

    // 0x180d0e91f: add rdx, rsi
    rdx = t156;

    // 0x180d0e92b: mov r8, qword ptr [rbp - 0x88]
    r8 = v8413;

    // 0x180d0e932: sub r8, rsi
    r8 = v11000;

    // 0x180d0e935: sub r8, rax
    r8 = t157;

    // 0x180d0e942: add rdi, r8
    rdi = t158;

    // 0x180d0e945: add rdi, qword ptr [rbp - 0x80]
    rdi = t159;

    // 0x180d0e94d: mov r8, qword ptr [rbp - 0x58]
    r8 = v8598;

    // 0x180d0e951: sub r8, rax
    r8 = t160;

    // 0x180d0e954: sub r8, rcx
    r8 = v11042;

    // 0x180d0e957: sub r8, rdx
    r8 = v11050;

    // 0x180d0e95a: sub r8, rdi
    r8 = v11058;

    // 0x180d0e967: add rcx, r8
    rcx = t161;

    // 0x180d0e96e: add rax, qword ptr [rbp - 0xf0]
    rax = t162;

    // 0x180d0e975: add rax, rsi
    rax = v11088;

    // 0x180d0e978: add rax, rdi
    rax = v11096;

    // 0x180d0e985: add rdx, rax
    rdx = t163;

    // 0x180d0e988: add rdx, rcx
    rdx = v11114;

    // 0x180d0e99c: imul rax, qword ptr [rbp - 0xb8]
    rax = t164;

    // 0x180d0e9a4: add rax, qword ptr [rbp - 0x108]
    rax = t165;

    // 0x180d0e9b5: add rcx, rax
    rcx = t166;

    // 0x180d0e9b8: add rcx, qword ptr [rbp - 0x18]
    rcx = t167;

    // 0x180d0e9bc: mov r12, r14
    r12 = v10567;

    // 0x180d0e9c6: pop rbp
    rbp = v2057;

    // 0x180df483b: mov rbp, rsp
    rbp = v11188;

    // 0x180df4842: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180df484a: mov r14, qword ptr [r12 + 0x198]
    r14 = v10903;

    // 0x180df4852: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v11122;

    // 0x180df4869: seta bl
    rbx = t168;

    // 0x180df4876: xor rax, rsi
    rax = t169;

    // 0x180df4884: add rax, rcx
    rax = t170;

    // 0x180df4891: add r15, rax
    r15 = t171;

    // 0x180df489e: xor rax, rsi
    rax = t172;

    // 0x180df48ab: add r13, rax
    r13 = t173;

    // 0x180df48b8: xor rdx, rsi
    rdx = t174;

    // 0x180df48bb: add rdx, rcx
    rdx = t175;

    // 0x180df48c8: add r9, rdx
    r9 = t176;

    // 0x180df48d5: xor rdx, rsi
    rdx = t177;

    // 0x180df48d8: add rdx, rcx
    rdx = t178;

    // 0x180df48e5: mov r8, r14
    r8 = v11212;

    // 0x180df48ef: mov rcx, r8
    rcx = v11357;

    // 0x180df48f6: mov rdi, r8
    rdi = v11357;

    // 0x180df490a: add rax, rdx
    rax = t179;

    // 0x180df491e: mov r8, r14
    r8 = v11212;

    // 0x180df4928: mov rcx, r8
    rcx = v11418;

    // 0x180df492f: mov rsi, r8
    rsi = v11418;

    // 0x180df495a: mov r11, r14
    r11 = v11212;

    // 0x180df4964: mov rcx, r11
    rcx = v11486;

    // 0x180df496b: mov rdi, r11
    rdi = v11486;

    // 0x180df4989: mov r10, r14
    r10 = v11212;

    // 0x180df4997: mov rcx, r10
    rcx = v11555;

    // 0x180df499e: mov r11, r10
    r11 = v11555;

    // 0x180df49cc: imul r15, rbx
    r15 = t180;

    // 0x180df49d0: imul r9, rbx
    r9 = t181;

    // 0x180df49d4: imul rax, rbx
    rax = t182;

    // 0x180df49f6: mov rcx, r14
    rcx = v11668;

    // 0x180df49fd: mov r10, r14
    r10 = v11668;

    // 0x180df4a07: mov rax, qword ptr [r12]
    rax = v10569;

    // 0x180df4a0f: mov rax, qword ptr [r12 + 8]
    rax = v10582;

    // 0x180df4a18: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180df4a21: mov r11, qword ptr [r12 + 0x120]
    r11 = v2058;

    // 0x180df4a29: mov rax, qword ptr [r12 + 0x170]
    rax = v10884;

    // 0x180df4a66: mov r9, rax
    r9 = v11751;

    // 0x180df4a73: mov rdi, r13
    rdi = v11812;

    // 0x180df4a76: xor rdi, rsi
    rdi = v11816;

    // 0x180df4a7d: mov rcx, rdi
    rcx = v11827;

    // 0x180df4a84: mov rax, rdi
    rax = v11827;

    // 0x180df4a98: mov r10, r13
    r10 = v11812;

    // 0x180df4a9b: xor r10, r8
    r10 = v11856;

    // 0x180df4aa2: mov rcx, r10
    rcx = v11867;

    // 0x180df4aa9: mov rdx, r10
    rdx = v11867;

    // 0x180df4adb: mov rdi, r13
    rdi = v11812;

    // 0x180df4ade: xor rdi, rax
    rdi = v11934;

    // 0x180df4ae5: mov rcx, rdi
    rcx = v11945;

    // 0x180df4aec: mov r8, rdi
    r8 = v11945;

    // 0x180df4b0d: mov r8, qword ptr [rbp - 8]
    r8 = v11214;

    // 0x180df4b11: and r8d, ebx
    r8 = t183;

    // 0x180df4b1e: sub rdi, r15
    rdi = v12011;

    // 0x180df4b21: imul rdi, r8
    rdi = t184;

    // 0x180df4b35: mov r10, r13
    r10 = v11812;

    // 0x180df4b38: xor r10, rsi
    r10 = v12034;

    // 0x180df4b3f: mov rcx, r10
    rcx = v12045;

    // 0x180df4b46: mov r14, r10
    r14 = v12045;

    // 0x180df4b6b: mov rax, qword ptr [rbp - 0x10]
    rax = v11628;

    // 0x180df4b81: mov r14, r13
    r14 = v11812;

    // 0x180df4b84: xor r14, r10
    r14 = v12122;

    // 0x180df4b8b: mov rcx, r14
    rcx = v12133;

    // 0x180df4b92: mov rax, r14
    rax = v12133;

    // 0x180df4bb8: sub rax, r15
    rax = v12182;

    // 0x180df4bbb: sub rax, rdi
    rax = t185;

    // 0x180df4bc8: add rdx, rax
    rdx = t186;

    // 0x180df4bcb: mov r10, qword ptr [rbp - 0x18]
    r10 = v11697;

    // 0x180df4bcf: add r15, r10
    r15 = v12225;

    // 0x180df4bd2: add r15, rdi
    r15 = t187;

    // 0x180df4bdf: add rax, r15
    rax = t188;

    // 0x180df4be6: add rax, rdx
    rax = v12245;

    // 0x180df4be9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11710;

    // 0x180df4bed: sub r13, rdx
    r13 = t189;

    // 0x180df4bf0: or r8, rsi
    r8 = v12004;

    // 0x180df4bf3: imul r13, r8
    r13 = t190;

    // 0x180df4bf7: add r13, rdx
    r13 = t191;

    // 0x180df4c03: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11212;

    // 0x180df4c07: sub r11, rdx
    r11 = t192;

    // 0x180df4c0a: imul r11, r8
    r11 = t193;

    // 0x180df4c0e: add r11, rdx
    r11 = t194;

    // 0x180df4c23: mov rdi, qword ptr [rbp - 0x28]
    rdi = v11738;

    // 0x180df4c27: imul rdx, rdi
    rdx = t195;

    // 0x180df4c2b: imul rdx, r8
    rdx = t196;

    // 0x180df4c2f: add rdx, rdi
    rdx = t197;

    // 0x180df4c4c: xor rdx, qword ptr [rbp - 8]
    rdx = t198;

    // 0x180df4c5a: add rdi, rdx
    rdi = t199;

    // 0x180df4c69: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11723;

    // 0x180df4c6d: mov rdi, r10
    rdi = v12225;

    // 0x180df4c70: add rdi, rsi
    rdi = t200;

    // 0x180df4c7d: add rdx, rdi
    rdx = t201;

    // 0x180df4c80: add rdx, rcx
    rdx = v12439;

    // 0x180df4c95: imul rcx, r8
    rcx = t202;

    // 0x180df4c99: add rax, rsi
    rax = t203;

    // 0x180df4ca6: add rdx, rcx
    rdx = t204;

    // 0x180df4ca9: add rdx, rax
    rdx = t205;

    // 0x180df4cb0: pop rbp
    rbp = v11183;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v12402;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v12447;

    // 0x180390c4e: mov rsp, r12
    rsp = v11173;

    // 0x180390c51: lea rdx, [r12 + rax]
    rdx = t206;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t207;
    zmm0 = t208;
    zmm0 = t209;
    zmm0 = t210;
    zmm0 = t211;
    zmm0 = t212;
    zmm0 = t213;
    zmm0 = t214;
    zmm0 = t215;
    zmm0 = t216;
    zmm0 = t217;

    // 0x180390c69: add rsp, rax
    rsp = t218;

    // 0x180390c85: mov r12, rsp
    r12 = v13319;

    // 0x180390c88: and rsp, 0xfffffffffffffff0
    rsp = t219;

    // 0x180390c8c: sub rsp, 8
    rsp = t220;

    // 0x180d81545: mov rax, qword ptr [r12]
    rax = v12257;

    // 0x180d81553: add rcx, rax
    rcx = t221;

    // 0x180d81564: add rdx, rax
    rdx = t222;

    // 0x180d8156f: add rcx, qword ptr [r12 + 0x50]
    rcx = t223;

    // 0x180d8157e: add rax, rcx
    rax = t224;

    // 0x180df483a: push rbp
    rsp = t225;

    // 0x180df483b: mov rbp, rsp
    rbp = v13411;

    // 0x180df483e: sub rsp, 0x40
    rsp = t226;

    // 0x180df4852: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v13372;

    // 0x180df4869: seta bl
    rbx = t227;

    // 0x180df4876: xor rax, rsi
    rax = t228;

    // 0x180df487d: lea rdx, [rbp - 0x40]
    rdx = t229;

    // 0x180df4881: sub rcx, rdx
    rcx = t230;

    // 0x180df4884: add rax, rcx
    rax = t231;

    // 0x180df4891: add r15, rax
    r15 = t232;

    // 0x180df489e: xor rax, rsi
    rax = t233;

    // 0x180df48ab: add r13, rax
    r13 = t234;

    // 0x180df48b8: xor rdx, rsi
    rdx = t235;

    // 0x180df48bb: add rdx, rcx
    rdx = t236;

    // 0x180df48c8: add r9, rdx
    r9 = t237;

    // 0x180df48d5: xor rdx, rsi
    rdx = t238;

    // 0x180df48d8: add rdx, rcx
    rdx = t239;

    // 0x180df48e5: mov r8, r14
    r8 = v13435;

    // 0x180df48e8: xor r8, rsi
    r8 = v13569;

    // 0x180df48ef: mov rcx, r8
    rcx = v13580;

    // 0x180df48f6: mov rdi, r8
    rdi = v13580;

    // 0x180df490a: add rax, rdx
    rax = t240;

    // 0x180df491e: mov r8, r14
    r8 = v13435;

    // 0x180df4921: xor r8, rdx
    r8 = v13630;

    // 0x180df4928: mov rcx, r8
    rcx = v13641;

    // 0x180df492f: mov rsi, r8
    rsi = v13641;

    // 0x180df495a: mov r11, r14
    r11 = v13435;

    // 0x180df495d: xor r11, r8
    r11 = v13698;

    // 0x180df4964: mov rcx, r11
    rcx = v13709;

    // 0x180df496b: mov rdi, r11
    rdi = v13709;

    // 0x180df4989: mov r10, r14
    r10 = v13435;

    // 0x180df4990: xor r10, r8
    r10 = v13756;

    // 0x180df4997: mov rcx, r10
    rcx = v13778;

    // 0x180df499e: mov r11, r10
    r11 = v13778;

    // 0x180df49cc: imul r15, rbx
    r15 = t241;

    // 0x180df49d0: imul r9, rbx
    r9 = t242;

    // 0x180df49d4: imul rax, rbx
    rax = t243;

    // 0x180df49ef: xor r14, r8
    r14 = v13882;

    // 0x180df49f6: mov rcx, r14
    rcx = v13891;

    // 0x180df49fd: mov r10, r14
    r10 = v13891;

    // 0x180df4a07: mov rax, qword ptr [r12]
    rax = v13351;

    // 0x180df4a0f: mov rax, qword ptr [r12 + 8]
    rax = v12286;

    // 0x180df4a21: mov r11, qword ptr [r12 + 0x120]
    r11 = v12330;

    // 0x180df4a29: mov rax, qword ptr [r12 + 0x170]
    rax = v12361;

    // 0x180df4a35: lea rax, [rbp - 0x40]
    rax = t229;

    // 0x180df4a62: mov r13, qword ptr [r9 + rax]
    r13 = v13517;

    // 0x180df4a66: mov r9, rax
    r9 = v13974;

    // 0x180df4a73: mov rdi, r13
    rdi = v14035;

    // 0x180df4a76: xor rdi, rsi
    rdi = t244;

    // 0x180df4a79: imul rdi, rsi
    rdi = t245;

    // 0x180df4a7d: mov rcx, rdi
    rcx = v14050;

    // 0x180df4a80: shr rcx, 0x3c
    rcx = t246;

    // 0x180df4a84: mov rax, rdi
    rax = v14050;

    // 0x180df4a87: shr rax, 0x20
    rax = t247;

    // 0x180df4a8b: shr rax, cl
    rax = t248;

    // 0x180df4a98: mov r10, r13
    r10 = v14035;

    // 0x180df4a9b: xor r10, r8
    r10 = t249;

    // 0x180df4a9e: imul r10, r8
    r10 = t250;

    // 0x180df4aa2: mov rcx, r10
    rcx = v14090;

    // 0x180df4aa5: shr rcx, 0x3c
    rcx = t251;

    // 0x180df4aa9: mov rdx, r10
    rdx = v14090;

    // 0x180df4aac: shr rdx, 0x20
    rdx = t252;

    // 0x180df4ab0: shr rdx, cl
    rdx = t253;

    // 0x180df4ab3: xor rax, rdi
    rax = t254;

    // 0x180df4ab6: imul rax, rsi
    rax = t255;

    // 0x180df4aba: xor rdx, r10
    rdx = t256;

    // 0x180df4abd: imul rdx, r8
    rdx = t257;

    // 0x180df4ac1: xor rax, rdx
    rax = t258;

    // 0x180df4ace: xor rsi, rax
    rsi = t259;

    // 0x180df4adb: mov rdi, r13
    rdi = v14035;

    // 0x180df4ade: xor rdi, rax
    rdi = t260;

    // 0x180df4ae1: imul rdi, rax
    rdi = t261;

    // 0x180df4ae5: mov rcx, rdi
    rcx = v14168;

    // 0x180df4ae8: shr rcx, 0x3c
    rcx = t262;

    // 0x180df4aec: mov r8, rdi
    r8 = v14168;

    // 0x180df4aef: shr r8, 0x20
    r8 = t263;

    // 0x180df4af3: shr r8, cl
    r8 = t264;

    // 0x180df4af6: xor r8, rdi
    r8 = t265;

    // 0x180df4af9: imul r8, rax
    r8 = t266;

    // 0x180df4afd: xor r8, rdx
    r8 = t267;

    // 0x180df4b0a: xor rax, r8
    rax = t268;

    // 0x180df4b0d: mov r8, qword ptr [rbp - 8]
    r8 = v13437;

    // 0x180df4b11: and r8d, ebx
    r8 = t269;

    // 0x180df4b1e: sub rdi, r15
    rdi = v14234;

    // 0x180df4b21: imul rdi, r8
    rdi = t270;

    // 0x180df4b25: or rax, rsi
    rax = t271;

    // 0x180df4b28: sete al
    rax = t272;

    // 0x180df4b35: mov r10, r13
    r10 = v14035;

    // 0x180df4b38: xor r10, rsi
    r10 = t273;

    // 0x180df4b3b: imul r10, rsi
    r10 = t274;

    // 0x180df4b3f: mov rcx, r10
    rcx = v14268;

    // 0x180df4b42: shr rcx, 0x3c
    rcx = t275;

    // 0x180df4b46: mov r14, r10
    r14 = v14268;

    // 0x180df4b49: shr r14, 0x20
    r14 = t276;

    // 0x180df4b4d: shr r14, cl
    r14 = t277;

    // 0x180df4b50: xor r14, r10
    r14 = t278;

    // 0x180df4b53: imul r14, rsi
    r14 = t279;

    // 0x180df4b57: and bl, al
    rbx = t280;

    // 0x180df4b59: xor r14, rdx
    r14 = t281;

    // 0x180df4b6b: mov rax, qword ptr [rbp - 0x10]
    rax = v13851;

    // 0x180df4b6f: mov r9, qword ptr [rax + r9]
    r9 = v13517;

    // 0x180df4b73: sete sil
    rsi = t282;

    // 0x180df4b81: mov r14, r13
    r14 = v14035;

    // 0x180df4b84: xor r14, r10
    r14 = t283;

    // 0x180df4b87: imul r14, r10
    r14 = t284;

    // 0x180df4b8b: mov rcx, r14
    rcx = v14356;

    // 0x180df4b8e: shr rcx, 0x3c
    rcx = t285;

    // 0x180df4b92: mov rax, r14
    rax = v14356;

    // 0x180df4b95: shr rax, 0x20
    rax = t286;

    // 0x180df4b99: shr rax, cl
    rax = t287;

    // 0x180df4b9c: movzx ecx, bl
    rcx = t288;

    // 0x180df4b9f: and esi, ecx
    rsi = t289;

    // 0x180df4ba1: xor rax, r14
    rax = t290;

    // 0x180df4ba4: imul rax, r10
    rax = t291;

    // 0x180df4ba8: xor rax, rdx
    rax = t292;

    // 0x180df4bb5: add rcx, rax
    rcx = t293;

    // 0x180df4bb8: sub rax, r15
    rax = v14408;

    // 0x180df4bbb: sub rax, rdi
    rax = t294;

    // 0x180df4bc8: add rdx, rax
    rdx = t295;

    // 0x180df4bcb: mov r10, qword ptr [rbp - 0x18]
    r10 = v13920;

    // 0x180df4bcf: add r15, r10
    r15 = v14451;

    // 0x180df4bd2: add r15, rdi
    r15 = t296;

    // 0x180df4bdf: add rax, r15
    rax = t297;

    // 0x180df4be2: imul rdx, rsi
    rdx = t298;

    // 0x180df4be6: add rax, rdx
    rax = t299;

    // 0x180df4be9: mov rdx, qword ptr [rbp - 0x20]
    rdx = v13933;

    // 0x180df4bed: sub r13, rdx
    r13 = t300;

    // 0x180df4bf0: or r8, rsi
    r8 = t301;

    // 0x180df4bf3: imul r13, r8
    r13 = t302;

    // 0x180df4bf7: add r13, rdx
    r13 = t303;

    // 0x180df4c03: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13435;

    // 0x180df4c07: sub r11, rdx
    r11 = v13959;

    // 0x180df4c0a: imul r11, r8
    r11 = t304;

    // 0x180df4c0e: add r11, rdx
    r11 = v14552;

    // 0x180df4c23: mov rdi, qword ptr [rbp - 0x28]
    rdi = v13961;

    // 0x180df4c27: imul rdx, rdi
    rdx = t305;

    // 0x180df4c2b: imul rdx, r8
    rdx = t306;

    // 0x180df4c2f: add rdx, rdi
    rdx = t307;

    // 0x180df4c4c: xor rdx, qword ptr [rbp - 8]
    rdx = t308;

    // 0x180df4c5a: add rdi, rdx
    rdi = t309;

    // 0x180df4c65: imul rcx, rsi
    rcx = t310;

    // 0x180df4c69: mov rsi, qword ptr [rbp - 0x38]
    rsi = v13946;

    // 0x180df4c6d: mov rdi, r10
    rdi = v14451;

    // 0x180df4c70: add rdi, rsi
    rdi = t311;

    // 0x180df4c7d: add rdx, rdi
    rdx = t312;

    // 0x180df4c80: add rdx, rcx
    rdx = t313;

    // 0x180df4c95: imul rcx, r8
    rcx = t314;

    // 0x180df4c99: add rax, rsi
    rax = t315;

    // 0x180df4ca6: add rdx, rcx
    rdx = t316;

    // 0x180df4ca9: add rdx, rax
    rdx = t317;

    // 0x180df4cac: add rsp, 0x40
    rsp = t318;

    // 0x180df4cb0: pop rbp
    rbp = v12506;
    rsp = t319;

    // 0x180407f73: mov rsp, r12
    rsp = v13328;

    // 0x180407f76: call 0x180390039
    rsp = t320;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14512;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10595;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10608;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10621;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v14556;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v14587;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180390124: ret
    rsp = t321;

    // 0x180407f7b: lea rsp, [rsp + 0x1c0]
    rsp = t322;

    // 0x180407f83: ret
    rsp = t323;

    // 0x1803fe46e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1803fe473;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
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
    *(uint8_t*)0x7fff001fee7f = t331;
    *(uint8_t*)0x7fff001fee7e = t332;
    *(uint8_t*)0x7fff001fee7d = t333;
    *(uint8_t*)0x7fff001fee7c = t334;
    *(uint8_t*)0x7fff001fee7b = t335;
    *(uint8_t*)0x7fff001fee7a = t336;
    *(uint8_t*)0x7fff001fee79 = t337;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t338;
    *(uint8_t*)0x7fff001fee26 = t339;
    *(uint8_t*)0x7fff001fee25 = t340;
    *(uint8_t*)0x7fff001fee24 = t341;
    *(uint8_t*)0x7fff001fee23 = t342;
    *(uint8_t*)0x7fff001fee22 = t343;
    *(uint8_t*)0x7fff001fee21 = t344;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t345;
    *(uint8_t*)0x7fff001feebe = t346;
    *(uint8_t*)0x7fff001feebd = t347;
    *(uint8_t*)0x7fff001feebc = t348;
    *(uint8_t*)0x7fff001feebb = t349;
    *(uint8_t*)0x7fff001feeba = t350;
    *(uint8_t*)0x7fff001feeb9 = t351;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t352;
    *(uint8_t*)0x7fff001feec6 = t353;
    *(uint8_t*)0x7fff001feec5 = t354;
    *(uint8_t*)0x7fff001feec4 = t355;
    *(uint8_t*)0x7fff001feec3 = t356;
    *(uint8_t*)0x7fff001feec2 = t357;
    *(uint8_t*)0x7fff001feec1 = t358;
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
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t359;
    *(uint8_t*)0x7fff001feee6 = t360;
    *(uint8_t*)0x7fff001feee5 = t361;
    *(uint8_t*)0x7fff001feee4 = t362;
    *(uint8_t*)0x7fff001feee3 = t363;
    *(uint8_t*)0x7fff001feee2 = t364;
    *(uint8_t*)0x7fff001feee1 = t365;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t366;
    *(uint8_t*)0x7fff001feefe = t367;
    *(uint8_t*)0x7fff001feefd = t368;
    *(uint8_t*)0x7fff001feefc = t369;
    *(uint8_t*)0x7fff001feefb = t370;
    *(uint8_t*)0x7fff001feefa = t371;
    *(uint8_t*)0x7fff001feef9 = t372;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t373;
    *(uint8_t*)0x7fff001fef0e = t374;
    *(uint8_t*)0x7fff001fef0d = t375;
    *(uint8_t*)0x7fff001fef0c = t376;
    *(uint8_t*)0x7fff001fef0b = t377;
    *(uint8_t*)0x7fff001fef0a = t378;
    *(uint8_t*)0x7fff001fef09 = t379;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t380;
    *(uint8_t*)0x7fff001fef36 = t381;
    *(uint8_t*)0x7fff001fef35 = t382;
    *(uint8_t*)0x7fff001fef34 = t383;
    *(uint8_t*)0x7fff001fef33 = t384;
    *(uint8_t*)0x7fff001fef32 = t385;
    *(uint8_t*)0x7fff001fef31 = t386;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t387;
    *(uint8_t*)0x7fff001fef66 = t388;
    *(uint8_t*)0x7fff001fef65 = t389;
    *(uint8_t*)0x7fff001fef64 = t390;
    *(uint8_t*)0x7fff001fef63 = t391;
    *(uint8_t*)0x7fff001fef62 = t392;
    *(uint8_t*)0x7fff001fef61 = t393;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t394;
    *(uint8_t*)0x7fff001fef7e = t395;
    *(uint8_t*)0x7fff001fef7d = t396;
    *(uint8_t*)0x7fff001fef7c = t397;
    *(uint8_t*)0x7fff001fef7b = t398;
    *(uint8_t*)0x7fff001fef7a = t399;
    *(uint8_t*)0x7fff001fef79 = t400;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t401;
    *(uint8_t*)0x7fff001fefbe = t402;
    *(uint8_t*)0x7fff001fefbd = t403;
    *(uint8_t*)0x7fff001fefbc = t404;
    *(uint8_t*)0x7fff001fefbb = t405;
    *(uint8_t*)0x7fff001fefba = t406;
    *(uint8_t*)0x7fff001fefb9 = t407;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803fe47d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180abcb5b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180abcb6c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d0d07b: push rbp
    *(uint8_t*)0x7fff001fee37 = t401;
    *(uint8_t*)0x7fff001fee36 = t402;
    *(uint8_t*)0x7fff001fee35 = t403;
    *(uint8_t*)0x7fff001fee34 = t404;
    *(uint8_t*)0x7fff001fee33 = t405;
    *(uint8_t*)0x7fff001fee32 = t406;
    *(uint8_t*)0x7fff001fee31 = t407;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d0d096: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x180d0d0b1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf0c22b335a78c944;

    // 0x180d0d0d2: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x180d0d16f: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v2941;

    // 0x180d0d195: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v2997;

    // 0x180d0d1eb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d205: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3196;

    // 0x180d0d21d: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3192;

    // 0x180d0d22e: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x180d0d235: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2862;

    // 0x180d0d270: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3341;

    // 0x180d0d287: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3371;

    // 0x180d0d28e: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2828;

    // 0x180d0d29a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xb;
    *(uint8_t*)0x7fff001fed46 = 0x7b;
    *(uint8_t*)0x7fff001fed45 = 0xa0;
    *(uint8_t*)0x7fff001fed44 = 0x71;
    *(uint8_t*)0x7fff001fed43 = 0x4c;
    *(uint8_t*)0x7fff001fed42 = 0x76;
    *(uint8_t*)0x7fff001fed41 = 0x21;
    *(uint64_t*)0x7fff001fed40 = v3407;

    // 0x180d0d2a6: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t408;
    *(uint8_t*)0x7fff001fed66 = t409;
    *(uint8_t*)0x7fff001fed65 = t410;
    *(uint8_t*)0x7fff001fed64 = t411;
    *(uint8_t*)0x7fff001fed63 = t412;
    *(uint8_t*)0x7fff001fed62 = t413;
    *(uint8_t*)0x7fff001fed61 = t414;
    *(uint64_t*)0x7fff001fed60 = v3420;

    // 0x180d0d2b2: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t415;
    *(uint8_t*)0x7fff001fed7e = t416;
    *(uint8_t*)0x7fff001fed7d = t417;
    *(uint8_t*)0x7fff001fed7c = t418;
    *(uint8_t*)0x7fff001fed7b = t419;
    *(uint8_t*)0x7fff001fed7a = t420;
    *(uint8_t*)0x7fff001fed79 = t421;
    *(uint64_t*)0x7fff001fed78 = v3433;

    // 0x180d0d2be: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v3446;

    // 0x180d0d2ca: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t422;
    *(uint8_t*)0x7fff001fed5e = t423;
    *(uint8_t*)0x7fff001fed5d = t424;
    *(uint8_t*)0x7fff001fed5c = t425;
    *(uint8_t*)0x7fff001fed5b = t426;
    *(uint8_t*)0x7fff001fed5a = t427;
    *(uint8_t*)0x7fff001fed59 = t428;
    *(uint64_t*)0x7fff001fed58 = v3459;

    // 0x180d0d2d9: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t429;
    *(uint8_t*)0x7fff001fed56 = t430;
    *(uint8_t*)0x7fff001fed55 = t431;
    *(uint8_t*)0x7fff001fed54 = t432;
    *(uint8_t*)0x7fff001fed53 = t433;
    *(uint8_t*)0x7fff001fed52 = t434;
    *(uint8_t*)0x7fff001fed51 = t435;
    *(uint64_t*)0x7fff001fed50 = v3472;

    // 0x180d0d2e8: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t436;
    *(uint8_t*)0x7fff001fed8e = t437;
    *(uint8_t*)0x7fff001fed8d = t438;
    *(uint8_t*)0x7fff001fed8c = t439;
    *(uint8_t*)0x7fff001fed8b = t440;
    *(uint8_t*)0x7fff001fed8a = t441;
    *(uint8_t*)0x7fff001fed89 = t442;
    *(uint64_t*)0x7fff001fed88 = v3485;

    // 0x180d0d2f7: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t443;
    *(uint8_t*)0x7fff001fed76 = t444;
    *(uint8_t*)0x7fff001fed75 = t445;
    *(uint8_t*)0x7fff001fed74 = t446;
    *(uint8_t*)0x7fff001fed73 = t447;
    *(uint8_t*)0x7fff001fed72 = t448;
    *(uint8_t*)0x7fff001fed71 = t449;
    *(uint64_t*)0x7fff001fed70 = v3498;

    // 0x180d0d31f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3542;

    // 0x180d0d333: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x180d0d344: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d34e: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d35b: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180d0d367: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3666;

    // 0x180d0d398: cmp si, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d3a3: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d3bc: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d3e0: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3855;

    // 0x180d0d40a: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d417: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d42f: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d450: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4042;

    // 0x180d0d4cc: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d513: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d555: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d5d1: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4482;

    // 0x180d0d5eb: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4512;

    // 0x180d0d622: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180d0d630: mov dword ptr [rbp - 0x24], ecx
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x180d0d63f: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d648: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d659: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4686;

    // 0x180d0d68e: cmp cx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d697: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d6ab: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d6fd: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d70e: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d722: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d7b9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d801: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d840: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0d8e4: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5573;

    // 0x180d0d923: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5645;

    // 0x180d0d97e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5756;

    // 0x180d0d992: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5679;

    // 0x180d0d9be: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v5745;

    // 0x180d0d9d1: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5874;

    // 0x180d0da14: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0da29: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5977;

    // 0x180d0da5b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5999;

    // 0x180d0da66: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0da70: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0da9b: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0dab6: cmp r14w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0dac5: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0db0e: cmp r14w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0db1c: test esi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0db31: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0dc1f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0dc26: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6739;

    // 0x180d0dc6c: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0dcb1: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0de02: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7276;

    // 0x180d0de0a: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7291;

    // 0x180d0de14: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t450;
    *(uint8_t*)0x7fff001fed96 = t451;
    *(uint8_t*)0x7fff001fed95 = t452;
    *(uint8_t*)0x7fff001fed94 = t453;
    *(uint8_t*)0x7fff001fed93 = t454;
    *(uint8_t*)0x7fff001fed92 = t455;
    *(uint8_t*)0x7fff001fed91 = t456;
    *(uint64_t*)0x7fff001fed90 = v7308;

    // 0x180d0de6a: cmp rdi, rax
    *(bytes<0>*)<sym> = t457;

    // 0x180d0de75: and eax, esi
    *(bytes<0>*)<sym> = t458;

    // 0x180d0de7a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t459;
    *(uint8_t*)0x7fff001fed3e = t460;
    *(uint8_t*)0x7fff001fed3d = t461;
    *(uint8_t*)0x7fff001fed3c = t462;
    *(uint8_t*)0x7fff001fed3b = t463;
    *(uint8_t*)0x7fff001fed3a = t464;
    *(uint8_t*)0x7fff001fed39 = t465;
    *(uint64_t*)0x7fff001fed38 = v7425;

    // 0x180d0df6e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0df7e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7724;

    // 0x180d0dfb1: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x72;
    *(uint8_t*)0x7fff001fed8e = 0x62;
    *(uint8_t*)0x7fff001fed8d = 0xd5;
    *(uint8_t*)0x7fff001fed8c = 0x71;
    *(uint8_t*)0x7fff001fed8b = 0xa8;
    *(uint8_t*)0x7fff001fed8a = 0xae;
    *(uint8_t*)0x7fff001fed89 = 0xc0;
    *(uint64_t*)0x7fff001fed88 = v7795;

    // 0x180d0e090: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8051;

    // 0x180d0e0dc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe4e2828be2a11b34;

    // 0x180d0e113: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8205;

    // 0x180d0e121: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0xb4;
    *(uint8_t*)0x7fff001fed9e = 0x12;
    *(uint8_t*)0x7fff001fed9d = 0xf9;
    *(uint8_t*)0x7fff001fed9c = 0xa2;
    *(uint8_t*)0x7fff001fed9b = 0x99;
    *(uint8_t*)0x7fff001fed9a = 0x4f;
    *(uint8_t*)0x7fff001fed99 = 0x46;
    *(uint64_t*)0x7fff001fed98 = v8236;

    // 0x180d0e19b: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x1c;
    *(uint8_t*)0x7fff001fedb6 = 0x72;
    *(uint8_t*)0x7fff001fedb5 = 0x1c;
    *(uint8_t*)0x7fff001fedb4 = 0xf7;
    *(uint8_t*)0x7fff001fedb3 = 0x58;
    *(uint8_t*)0x7fff001fedb2 = 0x40;
    *(uint8_t*)0x7fff001fedb1 = 0x8d;
    *(uint64_t*)0x7fff001fedb0 = v8389;

    // 0x180d0e1a9: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x2f;
    *(uint8_t*)0x7fff001fedae = 0xdd;
    *(uint8_t*)0x7fff001fedad = 0x49;
    *(uint8_t*)0x7fff001fedac = 0xc;
    *(uint8_t*)0x7fff001fedab = 0x24;
    *(uint8_t*)0x7fff001fedaa = 0xb2;
    *(uint8_t*)0x7fff001feda9 = 0xca;
    *(uint64_t*)0x7fff001feda8 = v8413;

    // 0x180d0e1ef: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8509;

    // 0x180d0e1fa: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8529;

    // 0x180d0e232: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xa5;
    *(uint8_t*)0x7fff001fedde = 0x81;
    *(uint8_t*)0x7fff001feddd = 0xed;
    *(uint8_t*)0x7fff001feddc = 0x68;
    *(uint8_t*)0x7fff001feddb = 0x97;
    *(uint8_t*)0x7fff001fedda = 0xf6;
    *(uint8_t*)0x7fff001fedd9 = 0xd3;
    *(uint64_t*)0x7fff001fedd8 = v8598;

    // 0x180d0e277: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t466;
    *(uint8_t*)0x7fff001fee1e = t467;
    *(uint8_t*)0x7fff001fee1d = t468;
    *(uint8_t*)0x7fff001fee1c = t469;
    *(uint8_t*)0x7fff001fee1b = t470;
    *(uint8_t*)0x7fff001fee1a = t471;
    *(uint8_t*)0x7fff001fee19 = t472;
    *(uint64_t*)0x7fff001fee18 = v8702;

    // 0x180d0e287: mov eax, r14d
    *(bytes<0>*)<sym> = t473;

    // 0x180d0e28a: and eax, edx
    *(bytes<0>*)<sym> = t474;

    // 0x180d0e28c: mov ecx, r14d
    *(bytes<0>*)<sym> = t473;

    // 0x180d0e28f: and ecx, 0x3b849
    *(bytes<0>*)<sym> = t475;

    // 0x180d0e295: add ecx, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x180d0e297: lea edi, [r14 + 0x13b849]
    *(bytes<0>*)<sym> = t477;

    // 0x180d0e29e: and edi, edx
    *(bytes<0>*)<sym> = t478;

    // 0x180d0e2a0: neg ecx
    *(bytes<0>*)<sym> = t479;

    // 0x180d0e2a2: add ecx, r14d
    *(bytes<0>*)<sym> = t480;

    // 0x180d0e2a5: add ecx, 0x13b849
    *(bytes<0>*)<sym> = t481;

    // 0x180d0e2ab: and ecx, edx
    *(bytes<0>*)<sym> = t482;

    // 0x180d0e2b4: mov r10d, r8d
    *(bytes<0>*)<sym> = t483;

    // 0x180d0e2b7: and r10d, edx
    *(bytes<0>*)<sym> = t484;

    // 0x180d0e2c1: and r11d, 0xf19eb
    *(bytes<0>*)<sym> = t485;

    // 0x180d0e2ca: cmp ecx, edi
    *(bytes<0>*)<sym> = t486;

    // 0x180d0e2d0: cmp edi, eax
    *(bytes<0>*)<sym> = t487;

    // 0x180d0e2d2: adc r8d, 0x78cf5
    *(bytes<0>*)<sym> = t488;

    // 0x180d0e2dc: sub eax, r11d
    *(bytes<0>*)<sym> = t489;

    // 0x180d0e2df: sub eax, esi
    *(bytes<0>*)<sym> = t490;

    // 0x180d0e2eb: and r15d, edx
    *(bytes<0>*)<sym> = t491;

    // 0x180d0e2f5: mov ebx, r9d
    *(bytes<0>*)<sym> = t492;

    // 0x180d0e2f8: and ebx, edx
    *(bytes<0>*)<sym> = t493;

    // 0x180d0e301: and eax, 0x1a2732
    *(bytes<0>*)<sym> = t494;

    // 0x180d0e306: and r8d, edx
    *(bytes<0>*)<sym> = t495;

    // 0x180d0e30b: cmp r15d, r8d
    *(bytes<0>*)<sym> = t496;

    // 0x180d0e312: add r11d, esi
    *(bytes<0>*)<sym> = t497;

    // 0x180d0e315: neg r11d
    *(bytes<0>*)<sym> = t498;

    // 0x180d0e31b: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t499;

    // 0x180d0e326: mov r11d, r13d
    *(bytes<0>*)<sym> = t500;

    // 0x180d0e329: and r11d, esi
    *(bytes<0>*)<sym> = t501;

    // 0x180d0e32c: or r11d, edi
    *(bytes<0>*)<sym> = t502;

    // 0x180d0e32f: cmp r8d, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x180d0e332: adc r9d, 0xd1399
    *(bytes<0>*)<sym> = t504;

    // 0x180d0e349: sub r8d, eax
    *(bytes<0>*)<sym> = t505;

    // 0x180d0e34c: sub r8d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x180d0e359: and r10d, edx
    *(bytes<0>*)<sym> = t507;

    // 0x180d0e35c: and r9d, edx
    *(bytes<0>*)<sym> = t508;

    // 0x180d0e36a: xor edx, r8d
    *(bytes<0>*)<sym> = t509;

    // 0x180d0e36d: cmp ebx, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x180d0e375: cmp r10d, r9d
    *(bytes<0>*)<sym> = t511;

    // 0x180d0e384: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9158;

    // 0x180d0e39c: or r11d, eax
    *(bytes<0>*)<sym> = t512;

    // 0x180d0e39f: neg r11d
    *(bytes<0>*)<sym> = t513;

    // 0x180d0e3a2: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = t514;

    // 0x180d0e3b3: movzx eax, al
    *(bytes<0>*)<sym> = t515;
    *(bytes<0>*)<sym> = t516;

    // 0x180d0e434: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t517;
    *(uint8_t*)0x7fff001fed6e = t518;
    *(uint8_t*)0x7fff001fed6d = t519;
    *(uint8_t*)0x7fff001fed6c = t520;
    *(uint8_t*)0x7fff001fed6b = t521;
    *(uint8_t*)0x7fff001fed6a = t522;
    *(uint8_t*)0x7fff001fed69 = t523;
    *(uint64_t*)0x7fff001fed68 = v9369;

    // 0x180d0e442: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t524;
    *(uint8_t*)0x7fff001fed7e = t525;
    *(uint8_t*)0x7fff001fed7d = t526;
    *(uint8_t*)0x7fff001fed7c = t527;
    *(uint8_t*)0x7fff001fed7b = t528;
    *(uint8_t*)0x7fff001fed7a = t529;
    *(uint8_t*)0x7fff001fed79 = t530;
    *(uint64_t*)0x7fff001fed78 = v9358;

    // 0x180d0e44c: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t531;
    *(uint8_t*)0x7fff001fed66 = t532;
    *(uint8_t*)0x7fff001fed65 = t533;
    *(uint8_t*)0x7fff001fed64 = t534;
    *(uint8_t*)0x7fff001fed63 = t535;
    *(uint8_t*)0x7fff001fed62 = t536;
    *(uint8_t*)0x7fff001fed61 = t537;
    *(uint64_t*)0x7fff001fed60 = v9411;

    // 0x180d0e464: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t538;
    *(uint8_t*)0x7fff001fed5e = t539;
    *(uint8_t*)0x7fff001fed5d = t540;
    *(uint8_t*)0x7fff001fed5c = t541;
    *(uint8_t*)0x7fff001fed5b = t542;
    *(uint8_t*)0x7fff001fed5a = t543;
    *(uint8_t*)0x7fff001fed59 = t544;
    *(uint64_t*)0x7fff001fed58 = v9444;

    // 0x180d0e483: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t545;
    *(uint8_t*)0x7fff001fed56 = t546;
    *(uint8_t*)0x7fff001fed55 = t547;
    *(uint8_t*)0x7fff001fed54 = t548;
    *(uint8_t*)0x7fff001fed53 = t549;
    *(uint8_t*)0x7fff001fed52 = t550;
    *(uint8_t*)0x7fff001fed51 = t551;
    *(uint64_t*)0x7fff001fed50 = v9479;

    // 0x180d0e55a: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t552;
    *(uint8_t*)0x7fff001fed76 = t553;
    *(uint8_t*)0x7fff001fed75 = t554;
    *(uint8_t*)0x7fff001fed74 = t555;
    *(uint8_t*)0x7fff001fed73 = t556;
    *(uint8_t*)0x7fff001fed72 = t557;
    *(uint8_t*)0x7fff001fed71 = t558;
    *(uint64_t*)0x7fff001fed70 = v9702;

    // 0x180d0e57b: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9755;

    // 0x180d0e586: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9778;

    // 0x180d0e5c0: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0e5c9: cmp si, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0e601: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0e60a: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0e61d: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0e65c: cmp cx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0e66d: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0e681: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d0e796: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t559;
    *(uint8_t*)0x7fff001fee46 = t560;
    *(uint8_t*)0x7fff001fee45 = t561;
    *(uint8_t*)0x7fff001fee44 = t562;
    *(uint8_t*)0x7fff001fee43 = t563;
    *(uint8_t*)0x7fff001fee42 = t564;
    *(uint8_t*)0x7fff001fee41 = t565;
    *(uint64_t*)0x7fff001fee40 = v10569;

    // 0x180d0e7a0: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t566;
    *(uint8_t*)0x7fff001fee4e = t567;
    *(uint8_t*)0x7fff001fee4d = t568;
    *(uint8_t*)0x7fff001fee4c = t569;
    *(uint8_t*)0x7fff001fee4b = t570;
    *(uint8_t*)0x7fff001fee4a = t571;
    *(uint8_t*)0x7fff001fee49 = t572;
    *(uint64_t*)0x7fff001fee48 = v10582;

    // 0x180d0e7ab: mov qword ptr [r14 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t573;
    *(uint8_t*)0x7fff001fee7e = t574;
    *(uint8_t*)0x7fff001fee7d = t575;
    *(uint8_t*)0x7fff001fee7c = t576;
    *(uint8_t*)0x7fff001fee7b = t577;
    *(uint8_t*)0x7fff001fee7a = t578;
    *(uint8_t*)0x7fff001fee79 = t579;
    *(uint64_t*)0x7fff001fee78 = v10595;

    // 0x180d0e7b6: mov qword ptr [r14 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t580;
    *(uint8_t*)0x7fff001feebe = t581;
    *(uint8_t*)0x7fff001feebd = t582;
    *(uint8_t*)0x7fff001feebc = t583;
    *(uint8_t*)0x7fff001feebb = t584;
    *(uint8_t*)0x7fff001feeba = t585;
    *(uint8_t*)0x7fff001feeb9 = t586;
    *(uint64_t*)0x7fff001feeb8 = v10608;

    // 0x180d0e7c1: mov qword ptr [r14 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t587;
    *(uint8_t*)0x7fff001feec6 = t588;
    *(uint8_t*)0x7fff001feec5 = t589;
    *(uint8_t*)0x7fff001feec4 = t590;
    *(uint8_t*)0x7fff001feec3 = t591;
    *(uint8_t*)0x7fff001feec2 = t592;
    *(uint8_t*)0x7fff001feec1 = t593;
    *(uint64_t*)0x7fff001feec0 = v10621;

    // 0x180d0e8b5: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t594;
    *(uint8_t*)0x7fff001fefb6 = t595;
    *(uint8_t*)0x7fff001fefb5 = t596;
    *(uint8_t*)0x7fff001fefb4 = t597;
    *(uint8_t*)0x7fff001fefb3 = t598;
    *(uint8_t*)0x7fff001fefb2 = t599;
    *(uint8_t*)0x7fff001fefb1 = t600;
    *(uint64_t*)0x7fff001fefb0 = v10884;

    // 0x180d0e8c6: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v10903;

    // 0x180d0e98b: mov qword ptr [r14 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t601;
    *(uint8_t*)0x7fff001fefe6 = t602;
    *(uint8_t*)0x7fff001fefe5 = t603;
    *(uint8_t*)0x7fff001fefe4 = t604;
    *(uint8_t*)0x7fff001fefe3 = t605;
    *(uint8_t*)0x7fff001fefe2 = t606;
    *(uint8_t*)0x7fff001fefe1 = t607;
    *(uint64_t*)0x7fff001fefe0 = v11122;

    // 0x180df483a: push rbp
    *(uint8_t*)0x7fff001fee37 = t608;
    *(uint8_t*)0x7fff001fee36 = t609;
    *(uint8_t*)0x7fff001fee35 = t610;
    *(uint8_t*)0x7fff001fee34 = t611;
    *(uint8_t*)0x7fff001fee33 = t612;
    *(uint8_t*)0x7fff001fee32 = t613;
    *(uint8_t*)0x7fff001fee31 = t614;
    *(uint64_t*)0x7fff001fee30 = v11183;

    // 0x180df4866: cmp rsi, rax
    *(bytes<0>*)<sym> = t615;

    // 0x180df4879: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t616;
    *(uint8_t*)0x7fff001fee2e = t617;
    *(uint8_t*)0x7fff001fee2d = t618;
    *(uint8_t*)0x7fff001fee2c = t619;
    *(uint8_t*)0x7fff001fee2b = t620;
    *(uint8_t*)0x7fff001fee2a = t621;
    *(uint8_t*)0x7fff001fee29 = t622;
    *(uint64_t*)0x7fff001fee28 = v11214;

    // 0x180df498c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x8;
    *(uint8_t*)0x7fff001fee06 = 0xd4;
    *(uint8_t*)0x7fff001fee05 = 0x36;
    *(uint8_t*)0x7fff001fee04 = 0x9;
    *(uint8_t*)0x7fff001fee03 = 0x11;
    *(uint8_t*)0x7fff001fee02 = 0x26;
    *(uint8_t*)0x7fff001fee01 = 0xcf;
    *(uint64_t*)0x7fff001fee00 = v11212;

    // 0x180df49d8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t623;
    *(uint8_t*)0x7fff001fee26 = t624;
    *(uint8_t*)0x7fff001fee25 = t625;
    *(uint8_t*)0x7fff001fee24 = t626;
    *(uint8_t*)0x7fff001fee23 = t627;
    *(uint8_t*)0x7fff001fee22 = t628;
    *(uint8_t*)0x7fff001fee21 = t629;
    *(uint64_t*)0x7fff001fee20 = v11628;

    // 0x180df4a0b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t630;
    *(uint8_t*)0x7fff001fee1e = t631;
    *(uint8_t*)0x7fff001fee1d = t632;
    *(uint8_t*)0x7fff001fee1c = t633;
    *(uint8_t*)0x7fff001fee1b = t634;
    *(uint8_t*)0x7fff001fee1a = t635;
    *(uint8_t*)0x7fff001fee19 = t636;
    *(uint64_t*)0x7fff001fee18 = v11697;

    // 0x180df4a14: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t637;
    *(uint8_t*)0x7fff001fee16 = t638;
    *(uint8_t*)0x7fff001fee15 = t639;
    *(uint8_t*)0x7fff001fee14 = t640;
    *(uint8_t*)0x7fff001fee13 = t641;
    *(uint8_t*)0x7fff001fee12 = t642;
    *(uint8_t*)0x7fff001fee11 = t643;
    *(uint64_t*)0x7fff001fee10 = v11710;

    // 0x180df4a1d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v11723;

    // 0x180df4a31: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t644;
    *(uint8_t*)0x7fff001fee0e = t645;
    *(uint8_t*)0x7fff001fee0d = t646;
    *(uint8_t*)0x7fff001fee0c = t647;
    *(uint8_t*)0x7fff001fee0b = t648;
    *(uint8_t*)0x7fff001fee0a = t649;
    *(uint8_t*)0x7fff001fee09 = t650;
    *(uint64_t*)0x7fff001fee08 = v11738;

    // 0x180df4a39: mov qword ptr [r15 + rax], r13
    *(uint8_t*)0x7fff001ff087 = t651;
    *(uint8_t*)0x7fff001ff086 = t652;
    *(uint8_t*)0x7fff001ff085 = t653;
    *(uint8_t*)0x7fff001ff084 = t654;
    *(uint8_t*)0x7fff001ff083 = t655;
    *(uint8_t*)0x7fff001ff082 = t656;
    *(uint8_t*)0x7fff001ff081 = t657;
    *(uint64_t*)0x7fff001ff080 = v11294;

    // 0x180df4a54: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf7e4de31a0cf14bb;

    // 0x180df4b11: and r8d, ebx
    *(bytes<0>*)<sym> = t658;

    // 0x180df4b68: cmp r14, rax
    *(bytes<0>*)<sym> = 0x90941bc992226e6a;

    // 0x180df4bfa: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t659;
    *(uint8_t*)0x7fff001fee46 = t660;
    *(uint8_t*)0x7fff001fee45 = t661;
    *(uint8_t*)0x7fff001fee44 = t662;
    *(uint8_t*)0x7fff001fee43 = t663;
    *(uint8_t*)0x7fff001fee42 = t664;
    *(uint8_t*)0x7fff001fee41 = t665;
    *(uint64_t*)0x7fff001fee40 = v12257;

    // 0x180df4bfe: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t666;
    *(uint8_t*)0x7fff001fee4e = t667;
    *(uint8_t*)0x7fff001fee4d = t668;
    *(uint8_t*)0x7fff001fee4c = t669;
    *(uint8_t*)0x7fff001fee4b = t670;
    *(uint8_t*)0x7fff001fee4a = t671;
    *(uint8_t*)0x7fff001fee49 = t672;
    *(uint64_t*)0x7fff001fee48 = v12286;

    // 0x180df4c11: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t673;
    *(uint8_t*)0x7fff001fef66 = t674;
    *(uint8_t*)0x7fff001fef65 = t675;
    *(uint8_t*)0x7fff001fef64 = t676;
    *(uint8_t*)0x7fff001fef63 = t677;
    *(uint8_t*)0x7fff001fef62 = t678;
    *(uint8_t*)0x7fff001fef61 = t679;
    *(uint64_t*)0x7fff001fef60 = v12330;

    // 0x180df4c32: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t680;
    *(uint8_t*)0x7fff001fefb6 = t681;
    *(uint8_t*)0x7fff001fefb5 = t682;
    *(uint8_t*)0x7fff001fefb4 = t683;
    *(uint8_t*)0x7fff001fefb3 = t684;
    *(uint8_t*)0x7fff001fefb2 = t685;
    *(uint8_t*)0x7fff001fefb1 = t686;
    *(uint64_t*)0x7fff001fefb0 = v12361;

    // 0x180df4c3a: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v12118;

    // 0x180df4c5d: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t687;
    *(uint8_t*)0x7fff001fefe6 = t688;
    *(uint8_t*)0x7fff001fefe5 = t689;
    *(uint8_t*)0x7fff001fefe4 = t690;
    *(uint8_t*)0x7fff001fefe3 = t691;
    *(uint8_t*)0x7fff001fefe2 = t692;
    *(uint8_t*)0x7fff001fefe1 = t693;
    *(uint64_t*)0x7fff001fefe0 = v12402;

    // 0x180df4c83: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t694;
    *(uint8_t*)0x7fff001fefee = t695;
    *(uint8_t*)0x7fff001fefed = t696;
    *(uint8_t*)0x7fff001fefec = t697;
    *(uint8_t*)0x7fff001fefeb = t698;
    *(uint8_t*)0x7fff001fefea = t699;
    *(uint8_t*)0x7fff001fefe9 = t700;
    *(uint64_t*)0x7fff001fefe8 = v12447;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v12510;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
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
    *(uint128_t*)0x7fff001ff058 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t701;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v2633;
    *(uint8_t*)0x7fff001ff056 = v2634;
    *(uint8_t*)0x7fff001ff055 = v2635;
    *(uint8_t*)0x7fff001ff054 = v2636;
    *(uint8_t*)0x7fff001ff053 = v2637;
    *(uint8_t*)0x7fff001ff052 = v2638;
    *(uint8_t*)0x7fff001ff051 = v2639;
    *(uint8_t*)0x7fff001ff050 = v2640;
    *(uint8_t*)0x7fff001ff04f = v12370;
    *(uint8_t*)0x7fff001ff04e = v12371;
    *(uint8_t*)0x7fff001ff04d = v12372;
    *(uint8_t*)0x7fff001ff04c = v12373;
    *(uint8_t*)0x7fff001ff04b = v12374;
    *(uint8_t*)0x7fff001ff04a = v12375;
    *(uint8_t*)0x7fff001ff049 = v12376;
    *(uint128_t*)0x7fff001ff048 = v12596;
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
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t702;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v2554;
    *(uint8_t*)0x7fff001ff016 = v2555;
    *(uint8_t*)0x7fff001ff015 = v2556;
    *(uint8_t*)0x7fff001ff014 = v2557;
    *(uint8_t*)0x7fff001ff013 = v2558;
    *(uint8_t*)0x7fff001ff012 = v2559;
    *(uint8_t*)0x7fff001ff011 = v2560;
    *(uint8_t*)0x7fff001ff010 = v2561;
    *(uint8_t*)0x7fff001ff00f = v2535;
    *(uint8_t*)0x7fff001ff00e = v2536;
    *(uint8_t*)0x7fff001ff00d = v2537;
    *(uint8_t*)0x7fff001ff00c = v2538;
    *(uint8_t*)0x7fff001ff00b = v2539;
    *(uint8_t*)0x7fff001ff00a = v2540;
    *(uint8_t*)0x7fff001ff009 = v2541;
    *(uint128_t*)0x7fff001ff008 = v12717;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2543;
    *(uint8_t*)0x7fff001ff006 = v2544;
    *(uint8_t*)0x7fff001ff005 = v2545;
    *(uint8_t*)0x7fff001ff004 = v2546;
    *(uint8_t*)0x7fff001ff003 = v2547;
    *(uint8_t*)0x7fff001ff002 = v2548;
    *(uint8_t*)0x7fff001ff001 = v2549;
    *(uint8_t*)0x7fff001ff000 = v2550;
    *(uint8_t*)0x7fff001fefff = v12339;
    *(uint8_t*)0x7fff001feffe = v12340;
    *(uint8_t*)0x7fff001feffd = v12341;
    *(uint8_t*)0x7fff001feffc = v12342;
    *(uint8_t*)0x7fff001feffb = v12343;
    *(uint8_t*)0x7fff001feffa = v12344;
    *(uint8_t*)0x7fff001feff9 = v12345;
    *(uint128_t*)0x7fff001feff8 = v12748;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t704;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2475;
    *(uint8_t*)0x7fff001fefd6 = v2476;
    *(uint8_t*)0x7fff001fefd5 = v2477;
    *(uint8_t*)0x7fff001fefd4 = v2478;
    *(uint8_t*)0x7fff001fefd3 = v2479;
    *(uint8_t*)0x7fff001fefd2 = v2480;
    *(uint8_t*)0x7fff001fefd1 = v2481;
    *(uint8_t*)0x7fff001fefcf = v2464;
    *(uint8_t*)0x7fff001fefce = v2465;
    *(uint8_t*)0x7fff001fefcd = v2466;
    *(uint8_t*)0x7fff001fefcc = v2467;
    *(uint8_t*)0x7fff001fefcb = v2468;
    *(uint8_t*)0x7fff001fefca = v2469;
    *(uint8_t*)0x7fff001fefc9 = v2470;
    *(uint128_t*)0x7fff001fefc8 = v12839;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t705;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2415;
    *(uint8_t*)0x7fff001fefa6 = v2416;
    *(uint8_t*)0x7fff001fefa5 = v2417;
    *(uint8_t*)0x7fff001fefa4 = v2418;
    *(uint8_t*)0x7fff001fefa3 = v2419;
    *(uint8_t*)0x7fff001fefa2 = v2420;
    *(uint8_t*)0x7fff001fefa1 = v2421;
    *(uint8_t*)0x7fff001fef9f = v2401;
    *(uint8_t*)0x7fff001fef9e = v2402;
    *(uint8_t*)0x7fff001fef9d = v2403;
    *(uint8_t*)0x7fff001fef9c = v2404;
    *(uint8_t*)0x7fff001fef9b = v2405;
    *(uint8_t*)0x7fff001fef9a = v2406;
    *(uint8_t*)0x7fff001fef99 = v2407;
    *(uint128_t*)0x7fff001fef98 = v12930;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t706;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2376;
    *(uint8_t*)0x7fff001fef96 = v2377;
    *(uint8_t*)0x7fff001fef95 = v2378;
    *(uint8_t*)0x7fff001fef94 = v2379;
    *(uint8_t*)0x7fff001fef93 = v2380;
    *(uint8_t*)0x7fff001fef92 = v2381;
    *(uint8_t*)0x7fff001fef91 = v2382;
    *(uint8_t*)0x7fff001fef8f = v2357;
    *(uint8_t*)0x7fff001fef8e = v2358;
    *(uint8_t*)0x7fff001fef8d = v2359;
    *(uint8_t*)0x7fff001fef8c = v2360;
    *(uint8_t*)0x7fff001fef8b = v2361;
    *(uint8_t*)0x7fff001fef8a = v2362;
    *(uint8_t*)0x7fff001fef89 = v2363;
    *(uint128_t*)0x7fff001fef88 = v12961;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t707;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2365;
    *(uint8_t*)0x7fff001fef86 = v2366;
    *(uint8_t*)0x7fff001fef85 = v2367;
    *(uint8_t*)0x7fff001fef84 = v2368;
    *(uint8_t*)0x7fff001fef83 = v2369;
    *(uint8_t*)0x7fff001fef82 = v2370;
    *(uint8_t*)0x7fff001fef81 = v2371;
    *(uint8_t*)0x7fff001fef7f = v2346;
    *(uint8_t*)0x7fff001fef7e = v2347;
    *(uint8_t*)0x7fff001fef7d = v2348;
    *(uint8_t*)0x7fff001fef7c = v2349;
    *(uint8_t*)0x7fff001fef7b = v2350;
    *(uint8_t*)0x7fff001fef7a = v2351;
    *(uint8_t*)0x7fff001fef79 = v2352;
    *(uint128_t*)0x7fff001fef78 = v12992;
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

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t708;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2316;
    *(uint8_t*)0x7fff001fef66 = v2317;
    *(uint8_t*)0x7fff001fef65 = v2318;
    *(uint8_t*)0x7fff001fef64 = v2319;
    *(uint8_t*)0x7fff001fef63 = v2320;
    *(uint8_t*)0x7fff001fef62 = v2321;
    *(uint8_t*)0x7fff001fef61 = v2322;
    *(uint8_t*)0x7fff001fef5f = v10624;
    *(uint8_t*)0x7fff001fef5e = v10625;
    *(uint8_t*)0x7fff001fef5d = v10626;
    *(uint8_t*)0x7fff001fef5c = v10627;
    *(uint8_t*)0x7fff001fef5b = v10628;
    *(uint8_t*)0x7fff001fef5a = v10629;
    *(uint8_t*)0x7fff001fef59 = v10630;
    *(uint128_t*)0x7fff001fef58 = v13053;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t709;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v10611;
    *(uint8_t*)0x7fff001fef56 = v10612;
    *(uint8_t*)0x7fff001fef55 = v10613;
    *(uint8_t*)0x7fff001fef54 = v10614;
    *(uint8_t*)0x7fff001fef53 = v10615;
    *(uint8_t*)0x7fff001fef52 = v10616;
    *(uint8_t*)0x7fff001fef51 = v10617;
    *(uint8_t*)0x7fff001fef4f = v2275;
    *(uint8_t*)0x7fff001fef4e = v2276;
    *(uint8_t*)0x7fff001fef4d = v2277;
    *(uint8_t*)0x7fff001fef4c = v2278;
    *(uint8_t*)0x7fff001fef4b = v2279;
    *(uint8_t*)0x7fff001fef4a = v2280;
    *(uint8_t*)0x7fff001fef49 = v2281;
    *(uint128_t*)0x7fff001fef48 = v13084;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x7f;
    *(uint8_t*)0x7fff001fef2a = 0xff;
    *(uint8_t*)0x7fff001fef29 = 0xb6;
    *(uint128_t*)0x7fff001fef28 = 0x17fffb669;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t710;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v10598;
    *(uint8_t*)0x7fff001fef16 = v10599;
    *(uint8_t*)0x7fff001fef15 = v10600;
    *(uint8_t*)0x7fff001fef14 = v10601;
    *(uint8_t*)0x7fff001fef13 = v10602;
    *(uint8_t*)0x7fff001fef12 = v10603;
    *(uint8_t*)0x7fff001fef11 = v10604;
    *(uint8_t*)0x7fff001fef0f = v2146;
    *(uint8_t*)0x7fff001fef0e = v2147;
    *(uint8_t*)0x7fff001fef0d = v2148;
    *(uint8_t*)0x7fff001fef0c = v2149;
    *(uint8_t*)0x7fff001fef0b = v2150;
    *(uint8_t*)0x7fff001fef0a = v2151;
    *(uint8_t*)0x7fff001fef09 = v2152;
    *(uint128_t*)0x7fff001fef08 = v13205;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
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
    *(uint128_t*)0x7fff001feee8 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t711;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v12306;
    *(uint8_t*)0x7fff001feee6 = v12307;
    *(uint8_t*)0x7fff001feee5 = v12308;
    *(uint8_t*)0x7fff001feee4 = v12309;
    *(uint8_t*)0x7fff001feee3 = v12310;
    *(uint8_t*)0x7fff001feee2 = v12311;
    *(uint8_t*)0x7fff001feee1 = v12312;
    *(uint8_t*)0x7fff001feedf = v12295;
    *(uint8_t*)0x7fff001feede = v12296;
    *(uint8_t*)0x7fff001feedd = v12297;
    *(uint8_t*)0x7fff001feedc = v12298;
    *(uint8_t*)0x7fff001feedb = v12299;
    *(uint8_t*)0x7fff001feeda = v12300;
    *(uint8_t*)0x7fff001feed9 = v12301;
    *(uint128_t*)0x7fff001feed8 = v13296;

    // 0x180d81556: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feedf = t712;
    *(uint8_t*)0x7fff001feede = t713;
    *(uint8_t*)0x7fff001feedd = t714;
    *(uint8_t*)0x7fff001feedc = t715;
    *(uint8_t*)0x7fff001feedb = t716;
    *(uint8_t*)0x7fff001feeda = t717;
    *(uint8_t*)0x7fff001feed9 = t718;
    *(uint64_t*)0x7fff001feed8 = v13351;

    // 0x180d81567: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff07f = t719;
    *(uint8_t*)0x7fff001ff07e = t720;
    *(uint8_t*)0x7fff001ff07d = t721;
    *(uint8_t*)0x7fff001ff07c = t722;
    *(uint8_t*)0x7fff001ff07b = t723;
    *(uint8_t*)0x7fff001ff07a = t724;
    *(uint8_t*)0x7fff001ff079 = t725;
    *(uint64_t*)0x7fff001ff078 = v13372;

    // 0x180df483a: push rbp
    *(uint8_t*)0x7fff001feec7 = t726;
    *(uint8_t*)0x7fff001feec6 = t727;
    *(uint8_t*)0x7fff001feec5 = t728;
    *(uint8_t*)0x7fff001feec4 = t729;
    *(uint8_t*)0x7fff001feec3 = t730;
    *(uint8_t*)0x7fff001feec2 = t731;
    *(uint8_t*)0x7fff001feec1 = t732;
    *(uint64_t*)0x7fff001feec0 = v12506;

    // 0x180df4866: cmp rsi, rax
    *(bytes<0>*)<sym> = t733;

    // 0x180df4879: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001feebf = t734;
    *(uint8_t*)0x7fff001feebe = t735;
    *(uint8_t*)0x7fff001feebd = t736;
    *(uint8_t*)0x7fff001feebc = t737;
    *(uint8_t*)0x7fff001feebb = t738;
    *(uint8_t*)0x7fff001feeba = t739;
    *(uint8_t*)0x7fff001feeb9 = t740;
    *(uint64_t*)0x7fff001feeb8 = v13437;

    // 0x180df498c: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v13435;

    // 0x180df49d8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001feeb7 = t741;
    *(uint8_t*)0x7fff001feeb6 = t742;
    *(uint8_t*)0x7fff001feeb5 = t743;
    *(uint8_t*)0x7fff001feeb4 = t744;
    *(uint8_t*)0x7fff001feeb3 = t745;
    *(uint8_t*)0x7fff001feeb2 = t746;
    *(uint8_t*)0x7fff001feeb1 = t747;
    *(uint64_t*)0x7fff001feeb0 = v13851;

    // 0x180df4a0b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001feeaf = t748;
    *(uint8_t*)0x7fff001feeae = t749;
    *(uint8_t*)0x7fff001feead = t750;
    *(uint8_t*)0x7fff001feeac = t751;
    *(uint8_t*)0x7fff001feeab = t752;
    *(uint8_t*)0x7fff001feeaa = t753;
    *(uint8_t*)0x7fff001feea9 = t754;
    *(uint64_t*)0x7fff001feea8 = v13920;

    // 0x180df4a14: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001feea7 = t755;
    *(uint8_t*)0x7fff001feea6 = t756;
    *(uint8_t*)0x7fff001feea5 = t757;
    *(uint8_t*)0x7fff001feea4 = t758;
    *(uint8_t*)0x7fff001feea3 = t759;
    *(uint8_t*)0x7fff001feea2 = t760;
    *(uint8_t*)0x7fff001feea1 = t761;
    *(uint64_t*)0x7fff001feea0 = v13933;

    // 0x180df4a1d: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x7f;
    *(uint8_t*)0x7fff001fee8a = 0xff;
    *(uint8_t*)0x7fff001fee89 = 0xb6;
    *(uint64_t*)0x7fff001fee88 = v13946;

    // 0x180df4a31: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee9f = t762;
    *(uint8_t*)0x7fff001fee9e = t763;
    *(uint8_t*)0x7fff001fee9d = t764;
    *(uint8_t*)0x7fff001fee9c = t765;
    *(uint8_t*)0x7fff001fee9b = t766;
    *(uint8_t*)0x7fff001fee9a = t767;
    *(uint8_t*)0x7fff001fee99 = t768;
    *(uint64_t*)0x7fff001fee98 = v13961;

    // 0x180df4a39: mov qword ptr [r15 + rax], r13
    *(uint8_t*)0x7fff001fee87 = t769;
    *(uint8_t*)0x7fff001fee86 = t770;
    *(uint8_t*)0x7fff001fee85 = t771;
    *(uint8_t*)0x7fff001fee84 = t772;
    *(uint8_t*)0x7fff001fee83 = t773;
    *(uint8_t*)0x7fff001fee82 = t774;
    *(uint8_t*)0x7fff001fee81 = t775;
    *(uint64_t*)0x7fff001fee80 = v13517;

    // 0x180df4a54: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x218f5c6d37b970df;

    // 0x180df4b11: and r8d, ebx
    *(bytes<0>*)<sym> = t776;

    // 0x180df4b68: cmp r14, rax
    *(bytes<0>*)<sym> = t777;

    // 0x180df4b9c: movzx ecx, bl
    *(bytes<0>*)<sym> = t778;
    *(bytes<0>*)<sym> = t779;

    // 0x180df4b9f: and esi, ecx
    *(bytes<0>*)<sym> = t780;

    // 0x180df4bfa: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001feedf = t781;
    *(uint8_t*)0x7fff001feede = t782;
    *(uint8_t*)0x7fff001feedd = t783;
    *(uint8_t*)0x7fff001feedc = t784;
    *(uint8_t*)0x7fff001feedb = t785;
    *(uint8_t*)0x7fff001feeda = t786;
    *(uint8_t*)0x7fff001feed9 = t787;
    *(uint64_t*)0x7fff001feed8 = v14483;

    // 0x180df4bfe: mov qword ptr [r12 + 8], r13
    *(uint8_t*)0x7fff001feee7 = t788;
    *(uint8_t*)0x7fff001feee6 = t789;
    *(uint8_t*)0x7fff001feee5 = t790;
    *(uint8_t*)0x7fff001feee4 = t791;
    *(uint8_t*)0x7fff001feee3 = t792;
    *(uint8_t*)0x7fff001feee2 = t793;
    *(uint8_t*)0x7fff001feee1 = t794;
    *(uint64_t*)0x7fff001feee0 = v14512;

    // 0x180df4c11: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fefff = t795;
    *(uint8_t*)0x7fff001feffe = t796;
    *(uint8_t*)0x7fff001feffd = t797;
    *(uint8_t*)0x7fff001feffc = t798;
    *(uint8_t*)0x7fff001feffb = t799;
    *(uint8_t*)0x7fff001feffa = t800;
    *(uint8_t*)0x7fff001feff9 = t801;
    *(uint64_t*)0x7fff001feff8 = v14556;

    // 0x180df4c32: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001ff04f = t802;
    *(uint8_t*)0x7fff001ff04e = t803;
    *(uint8_t*)0x7fff001ff04d = t804;
    *(uint8_t*)0x7fff001ff04c = t805;
    *(uint8_t*)0x7fff001ff04b = t806;
    *(uint8_t*)0x7fff001ff04a = t807;
    *(uint8_t*)0x7fff001ff049 = t808;
    *(uint64_t*)0x7fff001ff048 = v14587;

    // 0x180df4c3a: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001ff077 = t809;
    *(uint8_t*)0x7fff001ff076 = t810;
    *(uint8_t*)0x7fff001ff075 = t811;
    *(uint8_t*)0x7fff001ff074 = t812;
    *(uint8_t*)0x7fff001ff073 = t813;
    *(uint8_t*)0x7fff001ff072 = t814;
    *(uint8_t*)0x7fff001ff071 = t815;
    *(uint64_t*)0x7fff001ff070 = v14341;

    // 0x180df4c5d: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001ff07f = t816;
    *(uint8_t*)0x7fff001ff07e = t817;
    *(uint8_t*)0x7fff001ff07d = t818;
    *(uint8_t*)0x7fff001ff07c = t819;
    *(uint8_t*)0x7fff001ff07b = t820;
    *(uint8_t*)0x7fff001ff07a = t821;
    *(uint8_t*)0x7fff001ff079 = t822;
    *(uint64_t*)0x7fff001ff078 = v14628;

    // 0x180df4c83: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001ff087 = t823;
    *(uint8_t*)0x7fff001ff086 = t824;
    *(uint8_t*)0x7fff001ff085 = t825;
    *(uint8_t*)0x7fff001ff084 = t826;
    *(uint8_t*)0x7fff001ff083 = t827;
    *(uint8_t*)0x7fff001ff082 = t828;
    *(uint8_t*)0x7fff001ff081 = t829;
    *(uint64_t*)0x7fff001ff080 = v14673;

    // 0x180407f76: call 0x180390039
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x80;
    *(uint8_t*)0x7fff001feed2 = 0x40;
    *(uint8_t*)0x7fff001feed1 = 0x7f;
    *(uint64_t*)0x7fff001feed0 = 0x180407f7b;
```
