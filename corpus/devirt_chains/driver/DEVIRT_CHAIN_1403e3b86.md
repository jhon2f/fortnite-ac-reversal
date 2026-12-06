# Devirtualized pseudocode — chain driver_1403e3b86

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e3b86` |
| seed | `0x9547c46315aa5b11` |
| insns_emulated | `4000` |
| expected_insns | `2450` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1400d2eaa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3591 |
| raw mem_writes | 3003 |
| stmts after lifting | 6594 |
| constant-only writes before fold | 4550 |
| constant-only writes after fold  | 4550 |
| byte-stores coalesced | 286 |
| stmts killed by DCE | 3366 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x1
   r12 = 0x7fff001ff148
   r13 = 0x0
   rsp = 0x7fff001ff100
   rip = 0x1400d2ead
```

## CSE common sub-expressions

```
    t1 = (v5980 - v5978)
    t2 = (v6026 + v5978)
    t3 = (v6305 + v6307)
    t4 = (v6309 + v6298)
    t5 = (v6325 + v6307)
    t6 = (v6327 + v6337)
    t7 = zext<?>(v6426)
    t8 = zext<?>(v6429)
    t9 = zext<?>(v6442)
   t10 = zext<?>(v6445)
   t11 = (v6317 >> 0x20)
   t12 = zext<?>(v6656)
   t13 = zext<?>(v6665)
   t14 = (v6344 >> 0x20)
   t15 = zext<?>(v6685)
   t16 = zext<?>(v6694)
   t17 = (v8267 - v8349)
   t18 = (v8360 + v8353)
   t19 = (v8376 + v8368)
   t20 = (v10557 - v10559)
   t21 = (v10561 + v10550)
   t22 = (v10577 + v10569)
   t23 = (v10666 - v10668)
   t24 = (v10670 - v10659)
   t25 = (v10737 + v10689)
   t26 = (v10668 - v10653)
   t27 = -(v11153)
   t28 = (v10659 + v10823)
   t29 = (v11169 + v11153)
   t30 = (v11185 + v11177)
   t31 = (v11754 - v11747)
   t32 = (v11764 + v11756)
   t33 = (v11747 + v10815)
   t34 = (v12458 + v12450)
   t35 = (v12482 + v12474)
   t36 = (v14229 - v14231)
   t37 = (v14337 + v14231)
   t38 = (v14654 + v14656)
   t39 = (v14658 + v14647)
   t40 = zext<?>(v14868)
   t41 = zext<?>(v14881)
   t42 = zext<?>(v14892)
   t43 = zext<?>(v14897)
   t44 = zext<?>(v14905)
   t45 = zext<?>(v14908)
   t46 = (v14890 >> 0x1d)
   t47 = zext<?>(v14923)
   t48 = zext<?>(v14926)
   t49 = concat(0x0, (((~(v14961) & ~(v14965)) == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v14969)
   t51 = zext<?>(v14978)
   t52 = zext<?>(v14987)
   t53 = zext<?>(v15002)
   t54 = zext<?>(v15010)
   t55 = zext<?>(v15019)
   t56 = zext<?>(v15198)
   t57 = zext<?>(v15215)
   t58 = zext<?>(v15224)
   t59 = (v14666 >> 0x20)
   t60 = zext<?>(v15282)
   t61 = zext<?>(v15295)
   t62 = (v15304 >> 0x3a)
   t63 = concat(0x0, (0x24 + extract<7:0>(v15306)))
   t64 = zext<?>(v15332)
   t65 = concat(0x280ef5e70f21a7, (((~(v15342) & ~(v15346)) == 1) ? 0x1 : 0x0))
   t66 = concat(0x0, ((v15401 == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, ((((~(v14961) & ~(v14965)) == 1) ? 0x1 : 0x0) & ((v15401 == 1) ? 0x1 : 0x0)))
   t68 = concat(0x0, (((((~(v14961) & ~(v14965)) == 1) ? 0x1 : 0x0) & ((v15401 == 1) ? 0x1 : 0x0)) | (((~(v15342) & ~(v15346)) == 1) ? 0x1 : 0x0)))
   t69 = concat(0x0, ((((((~(v14961) & ~(v14965)) == 1) ? 0x1 : 0x0) & ((v15401 == 1) ? 0x1 : 0x0)) | (((~(v15342) & ~(v15346)) == 1) ? 0x1 : 0x0)) + (0x24 + extract<7:0>(v15306))))
   t70 = zext<?>(v15428)
   t71 = zext<?>(v15431)
   t72 = zext<?>(v15439)
   t73 = zext<?>(v15448)
   t74 = zext<?>(v15481)
   t75 = zext<?>(v15496)
   t76 = zext<?>(v15505)
   t77 = (v16250 + v16233)
   t78 = (v16353 - v16345)
   t79 = (v16363 + v16355)
   t80 = (v16429 - v16345)
   t81 = (v16431 + v16411)
   t82 = (v16455 + v16447)
   t83 = (v17168 * concat(v15736, v15737, v15738, v15739, v15557, v15558, v15559, v15560))
   t84 = (v18649 ^ v18645)
   t85 = (v18651 * v18645)
   t86 = (v18662 >> 0x3c)
   t87 = (v18671 >> 0x20)
   t88 = (v18673 >> (zext<64>(extract<7:0>(v18664)) & 0x3f))
   t89 = (v18680 ^ v18658)
   t90 = (v18695 * v18645)
   t91 = (v18708 ^ v18706)
   t92 = (v18712 * v18706)
   t93 = (v18723 >> 0x3c)
   t94 = (v18732 >> 0x20)
   t95 = (v18734 >> (zext<64>(extract<7:0>(v18725)) & 0x3f))
   t96 = (v18741 ^ v18719)
   t97 = (v18748 * v18706)
   t98 = (v18755 ^ v18702)
   t99 = concat(0x0, ((v18819 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v18823)
  t101 = (v18835 ^ v18833)
  t102 = (v18839 * v18833)
  t103 = (v18850 >> 0x3c)
  t104 = (v18859 >> 0x20)
  t105 = (v18861 >> (zext<64>(extract<7:0>(v18852)) & 0x3f))
  t106 = (v18868 ^ v18846)
  t107 = (v18875 * v18833)
  t108 = (v18882 ^ v18702)
  t109 = concat(0x0, ((v18908 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v18912)
  t111 = (v18924 ^ v18922)
  t112 = (v18926 * v18922)
  t113 = (v18937 >> 0x3c)
  t114 = (v18946 >> 0x20)
  t115 = (v18948 >> (zext<64>(extract<7:0>(v18939)) & 0x3f))
  t116 = (v18955 ^ v18933)
  t117 = (v18962 * v18922)
  t118 = (v18969 ^ v18702)
  t119 = concat(0x0, ((v18988 == 1) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v19001), (((v18908 == 1) ? 0x1 : 0x0) & ((v18819 == 1) ? 0x1 : 0x0)))
  t121 = zext<?>(v19018)
  t122 = (v19043 ^ v19041)
  t123 = (v19045 * v19041)
  t124 = (v19056 >> 0x3c)
  t125 = (v19065 >> 0x20)
  t126 = (v19067 >> (zext<64>(extract<7:0>(v19058)) & 0x3f))
  t127 = (v19074 ^ v19052)
  t128 = (v19081 * v19041)
  t129 = (v19088 ^ v18702)
  t130 = (v19110 - v18687)
  t131 = (v19128 + v19120)
  t132 = (v19142 ^ v19138)
  t133 = (v19144 * v19138)
  t134 = (v19155 >> 0x3c)
  t135 = (v19164 >> 0x20)
  t136 = (v19166 >> (zext<64>(extract<7:0>(v19157)) & 0x3f))
  t137 = (v19173 ^ v19151)
  t138 = (v19189 ^ v19187)
  t139 = (v19191 * v19187)
  t140 = (v19202 >> 0x3c)
  t141 = (v19211 >> 0x20)
  t142 = (v19213 >> (zext<64>(extract<7:0>(v19204)) & 0x3f))
  t143 = (v19180 * v19138)
  t144 = (v19220 ^ v19198)
  t145 = (v19231 * v19187)
  t146 = (v19227 ^ v19238)
  t147 = (v19317 ^ v19315)
  t148 = (v19319 * v19315)
  t149 = (v19330 >> 0x3c)
  t150 = (v19339 >> 0x20)
  t151 = (v19341 >> (zext<64>(extract<7:0>(v19332)) & 0x3f))
  t152 = (v19348 ^ v19326)
  t153 = (v19355 * v19315)
  t154 = (v19362 ^ v19238)
  t155 = concat(0x0, ((v19381 == 1) ? 0x1 : 0x0))
  t156 = (v19391 ^ v19389)
  t157 = (v19393 * v19389)
  t158 = (v19404 >> 0x3c)
  t159 = (v19413 >> 0x20)
  t160 = (v19415 >> (zext<64>(extract<7:0>(v19406)) & 0x3f))
  t161 = (v19422 ^ v19400)
  t162 = (v19429 * v19389)
  t163 = (v19436 ^ v19238)
  t164 = concat(extract<63:8>(v19400), ((v19455 == 1) ? 0x1 : 0x0))
  t165 = (v19140 ^ v19478)
  t166 = (v19480 * v19478)
  t167 = (v19491 >> 0x3c)
  t168 = (v19500 >> 0x20)
  t169 = (v19502 >> (zext<64>(extract<7:0>(v19493)) & 0x3f))
  t170 = (v19509 ^ v19487)
  t171 = (v19516 * v19478)
  t172 = (v19523 ^ v19238)
  t173 = (v19545 - v18687)
  t174 = (v19579 + v19571)
  t175 = concat(0x0, (((v19381 == 1) ? 0x1 : 0x0) & ((v19309 == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, ((((v19381 == 1) ? 0x1 : 0x0) & ((v19309 == 1) ? 0x1 : 0x0)) & ((v19455 == 1) ? 0x1 : 0x0)))
  t177 = zext<?>(v19620)
  t178 = -(v19687)
  t179 = concat(extract<63:8>(v19487), 0x0)
  t180 = (v19866 - v19868)
  t181 = -(v19884)
  t182 = (v19966 - v19917)
  t183 = (v20150 - v19884)
  t184 = (v19884 + v19917)
  t185 = (v20152 - v19917)
  t186 = (v20314 + v16233)
  t187 = (v20316 + v20328)
  t188 = zext<?>(v20586)
  t189 = zext<?>(v20589)
  t190 = zext<?>(v20606)
  t191 = (v20635 + v19092)
  t192 = zext<?>(v20776)
  t193 = zext<?>(v20779)
  t194 = zext<?>(v20788)
  t195 = (v20643 >> 0x20)
  t196 = zext<?>(v20871)
  t197 = zext<?>(v20880)
  t198 = concat(0xd7f10a18f11d66, ((v19455 == 1) ? 0x1 : 0x0))
  t199 = concat(0xd7f10a18f11d66, (((v19455 == 1) ? 0x1 : 0x0) & ((v19381 == 1) ? 0x1 : 0x0)))
  t200 = concat(0xd7f10a18f11d66, ((((v19455 == 1) ? 0x1 : 0x0) & ((v19381 == 1) ? 0x1 : 0x0)) & ((v19309 == 1) ? 0x1 : 0x0)))
  t201 = zext<?>(v20942)
  t202 = (v20961 + v19527)
  t203 = zext<?>(v20981)
  t204 = zext<?>(v20994)
  t205 = zext<?>(v21005)
  t206 = zext<?>(v21020)
  t207 = zext<?>(v21029)
  t208 = zext<?>(v21032)
  t209 = zext<?>(v21041)
  t210 = zext<?>(v21050)
  t211 = zext<?>(v21059)
  t212 = (v21111 >> 0x20)
  t213 = zext<?>(v21122)
  t214 = zext<?>(v21135)
  t215 = zext<?>(v21153)
  t216 = zext<?>(v21173)
  t217 = zext<?>(v21182)
  t218 = (v20969 >> 0x20)
  t219 = zext<?>(v21202)
  t220 = zext<?>(v21211)
  t221 = zext<?>(v21220)
  t222 = zext<?>(v21544)
  t223 = zext<?>(v21605)
  t224 = zext<?>(v21756)
  t225 = zext<?>(v21847)
  t226 = zext<?>(v21878)
  t227 = zext<?>(v22209)
  t228 = zext<?>(v22300)
  t229 = zext<?>(v22517)
  t230 = (v22535 * v22518)
  t231 = (v22537 << 0x18)
  t232 = (v22595 >> 0x18)
  t233 = (v22597 * v22533)
  t234 = (v22604 << 0x18)
  t235 = (v22593 * v22533)
  t236 = (v22569 + v22615)
  t237 = (v22608 + v22619)
  t238 = (v22637 & v22635)
  t239 = (v22648 & v22646)
  t240 = (v22650 + v22650)
  t241 = (v22646 + v22627)
  t242 = (v22673 & v22635)
  t243 = (v22665 - v22657)
  t244 = (v22690 >> 0x29)
  t245 = (v22627 >> 0x28)
  t246 = zext<?>(v22706)
  t247 = (v22682 & v22635)
  t248 = concat(0x0, (((~(v22730) & ~(v22734)) == 1) ? 0x1 : 0x0))
  t249 = zext<?>(v22738)
  t250 = zext<?>(v22756)
  t251 = zext<?>(v22765)
  t252 = zext<?>(v22774)
  t253 = (v22775 << 0x29)
  t254 = (v22783 | v22714)
  t255 = (v22799 ^ v22797)
  t256 = (v22801 * v22797)
  t257 = (v22812 >> 0x3c)
  t258 = (v22821 >> 0x20)
  t259 = (v22823 >> (zext<64>(extract<7:0>(v22814)) & 0x3f))
  t260 = (v22839 ^ v22837)
  t261 = (v22841 * v22837)
  t262 = (v22852 >> 0x3c)
  t263 = (v22861 >> 0x20)
  t264 = (v22863 >> (zext<64>(extract<7:0>(v22854)) & 0x3f))
  t265 = (v22830 ^ v22808)
  t266 = (v22877 * v22797)
  t267 = (v22870 ^ v22848)
  t268 = (v22888 * v22837)
  t269 = (v22895 ^ v22884)
  t270 = (v22906 + v22899)
  t271 = (v22918 ^ v22916)
  t272 = (v22920 * v22916)
  t273 = (v22931 >> 0x3c)
  t274 = (v22940 >> 0x20)
  t275 = (v22942 >> (zext<64>(extract<7:0>(v22933)) & 0x3f))
  t276 = (v22949 ^ v22927)
  t277 = (v22956 * v22916)
  t278 = (v22963 ^ v22884)
  t279 = (v22974 ^ v22967)
  t280 = (v22985 ^ v22983)
  t281 = (v22987 * v22983)
  t282 = (v22998 >> 0x3c)
  t283 = (v23007 >> 0x20)
  t284 = (v23009 >> (zext<64>(extract<7:0>(v23000)) & 0x3f))
  t285 = (v23016 ^ v22994)
  t286 = (v23023 * v22983)
  t287 = (v23030 ^ v22884)
  t288 = (v23041 ^ v23034)
  t289 = (v23043 | v22976)
  t290 = concat(0x0, ((v23062 == 1) ? 0x1 : 0x0))
  t291 = (v22746 ^ v23066)
  t292 = (v23068 * v23066)
  t293 = (v23079 >> 0x3c)
  t294 = (v23088 >> 0x20)
  t295 = (v23090 >> (zext<64>(extract<7:0>(v23081)) & 0x3f))
  t296 = (v23097 ^ v23075)
  t297 = (v23104 * v23066)
  t298 = (v23111 ^ v22884)
  t299 = concat(0x0, ((v23137 == 1) ? 0x1 : 0x0))
  t300 = zext<?>(v23143)
  t301 = (v23144 * v22908)
  t302 = (v23349 - v23191)
  t303 = (v23516 - v23191)
  t304 = (v23191 + v22355)
  t305 = concat(v21548, v21549, v21550, v21551, v21552, v21553, v21554, v21555)
  t306 = (v23581 + v23573)
  t307 = (v23599 + v23591)
  t308 = (v23547 + v23613)
  t309 = (v23698 - v22790)
  t310 = (v23708 + v22790)
  t311 = extract<63:56>(v2048)
  t312 = extract<55:48>(v2048)
  t313 = extract<47:40>(v2048)
  t314 = extract<39:32>(v2048)
  t315 = extract<31:24>(v2048)
  t316 = extract<23:16>(v2048)
  t317 = extract<15:8>(v2048)
  t318 = extract<63:56>(v2050)
  t319 = extract<55:48>(v2050)
  t320 = extract<47:40>(v2050)
  t321 = extract<39:32>(v2050)
  t322 = extract<31:24>(v2050)
  t323 = extract<23:16>(v2050)
  t324 = extract<15:8>(v2050)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2058)
  t333 = extract<55:48>(v2058)
  t334 = extract<47:40>(v2058)
  t335 = extract<39:32>(v2058)
  t336 = extract<31:24>(v2058)
  t337 = extract<23:16>(v2058)
  t338 = extract<15:8>(v2058)
  t339 = extract<63:56>(v2056)
  t340 = extract<55:48>(v2056)
  t341 = extract<47:40>(v2056)
  t342 = extract<39:32>(v2056)
  t343 = extract<31:24>(v2056)
  t344 = extract<23:16>(v2056)
  t345 = extract<15:8>(v2056)
  t346 = extract<63:56>(v2051)
  t347 = extract<55:48>(v2051)
  t348 = extract<47:40>(v2051)
  t349 = extract<39:32>(v2051)
  t350 = extract<31:24>(v2051)
  t351 = extract<23:16>(v2051)
  t352 = extract<15:8>(v2051)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2055)
  t361 = extract<55:48>(v2055)
  t362 = extract<47:40>(v2055)
  t363 = extract<39:32>(v2055)
  t364 = extract<31:24>(v2055)
  t365 = extract<23:16>(v2055)
  t366 = extract<15:8>(v2055)
  t367 = extract<63:56>(v2057)
  t368 = extract<55:48>(v2057)
  t369 = extract<47:40>(v2057)
  t370 = extract<39:32>(v2057)
  t371 = extract<31:24>(v2057)
  t372 = extract<23:16>(v2057)
  t373 = extract<15:8>(v2057)
  t374 = extract<63:56>(v2403)
  t375 = extract<55:48>(v2403)
  t376 = extract<47:40>(v2403)
  t377 = extract<39:32>(v2403)
  t378 = extract<31:24>(v2403)
  t379 = extract<23:16>(v2403)
  t380 = extract<15:8>(v2403)
  t381 = extract<63:56>(v2059)
  t382 = extract<55:48>(v2059)
  t383 = extract<47:40>(v2059)
  t384 = extract<39:32>(v2059)
  t385 = extract<31:24>(v2059)
  t386 = extract<23:16>(v2059)
  t387 = extract<15:8>(v2059)
  t388 = extract<63:56>(v2049)
  t389 = extract<55:48>(v2049)
  t390 = extract<47:40>(v2049)
  t391 = extract<39:32>(v2049)
  t392 = extract<31:24>(v2049)
  t393 = extract<23:16>(v2049)
  t394 = extract<15:8>(v2049)
  t395 = extract<63:56>(v2838)
  t396 = extract<55:48>(v2838)
  t397 = extract<47:40>(v2838)
  t398 = extract<39:32>(v2838)
  t399 = extract<31:24>(v2838)
  t400 = extract<23:16>(v2838)
  t401 = extract<15:8>(v2838)
  t402 = extract<63:56>(v2866)
  t403 = extract<55:48>(v2866)
  t404 = extract<47:40>(v2866)
  t405 = extract<39:32>(v2866)
  t406 = extract<31:24>(v2866)
  t407 = extract<23:16>(v2866)
  t408 = extract<15:8>(v2866)
  t409 = extract<63:56>(v6039)
  t410 = extract<55:48>(v6039)
  t411 = extract<47:40>(v6039)
  t412 = extract<39:32>(v6039)
  t413 = extract<31:24>(v6039)
  t414 = extract<23:16>(v6039)
  t415 = extract<15:8>(v6039)
  t416 = extract<31:0>((v6422 + v6317))
  t417 = (v6426 + 0xe3a41476)
  t418 = extract<31:0>((v6422 + v6344))
  t419 = (v6442 + 0xe3a41476)
  t420 = (extract<31:0>(v6645) + 0xa0e12e5a)
  t421 = (v6656 + 0x86894629)
  t422 = (extract<31:0>(v6678) + 0xa0e12e5a)
  t423 = (v6685 + 0x86894629)
  t424 = extract<63:56>(v8188)
  t425 = extract<55:48>(v8188)
  t426 = extract<47:40>(v8188)
  t427 = extract<39:32>(v8188)
  t428 = extract<31:24>(v8188)
  t429 = extract<23:16>(v8188)
  t430 = extract<15:8>(v8188)
  t431 = extract<63:56>(v8228)
  t432 = extract<55:48>(v8228)
  t433 = extract<47:40>(v8228)
  t434 = extract<39:32>(v8228)
  t435 = extract<31:24>(v8228)
  t436 = extract<23:16>(v8228)
  t437 = extract<15:8>(v8228)
  t438 = extract<63:56>(v8267)
  t439 = extract<55:48>(v8267)
  t440 = extract<47:40>(v8267)
  t441 = extract<39:32>(v8267)
  t442 = extract<31:24>(v8267)
  t443 = extract<23:16>(v8267)
  t444 = extract<15:8>(v8267)
  t445 = extract<63:56>(v8414)
  t446 = extract<55:48>(v8414)
  t447 = extract<47:40>(v8414)
  t448 = extract<39:32>(v8414)
  t449 = extract<31:24>(v8414)
  t450 = extract<23:16>(v8414)
  t451 = extract<15:8>(v8414)
  t452 = extract<63:56>(v10670)
  t453 = extract<55:48>(v10670)
  t454 = extract<47:40>(v10670)
  t455 = extract<39:32>(v10670)
  t456 = extract<31:24>(v10670)
  t457 = extract<23:16>(v10670)
  t458 = extract<15:8>(v10670)
  t459 = extract<63:56>(v10815)
  t460 = extract<55:48>(v10815)
  t461 = extract<47:40>(v10815)
  t462 = extract<39:32>(v10815)
  t463 = extract<31:24>(v10815)
  t464 = extract<23:16>(v10815)
  t465 = extract<15:8>(v10815)
  t466 = (0x1c5beb8a - extract<31:0>(v14666))
  t467 = (v14868 + extract<31:0>(v14666))
  t468 = extract<31:0>(v14890)
  t469 = (v14892 & 0x1fffffff)
  t470 = extract<31:0>((v14656 + v14858))
  t471 = (v14905 & 0x1fffffff)
  t472 = extract<31:0>(v14916)
  t473 = (v14923 & 0x1fffffff)
  t474 = extract<31:24>(v14926)
  t475 = extract<23:16>(v14926)
  t476 = extract<15:8>(v14926)
  t477 = (v14897 - v14908)
  t478 = (0x9e7c0c44 + extract<31:0>(v14967))
  t479 = (extract<31:0>(v14916) + v14969)
  t480 = (0x1fffffff & v14978)
  t481 = extract<31:24>(v14987)
  t482 = extract<23:16>(v14987)
  t483 = extract<15:8>(v14987)
  t484 = (v14978 << 0x1d)
  t485 = (v14908 - v14881)
  t486 = (v15010 + v15002)
  t487 = (0x1c5beb8a - v14881)
  t488 = (v14881 + v15198)
  t489 = (v15019 - v15198)
  t490 = (0x7976b9d7 - extract<31:0>(v15273))
  t491 = (v15282 + extract<31:0>(v15273))
  t492 = (v14987 >> 0x3)
  t493 = (v14926 - v14987)
  t494 = extract<63:56>(v14341)
  t495 = extract<55:48>(v14341)
  t496 = extract<47:40>(v14341)
  t497 = extract<39:32>(v14341)
  t498 = extract<31:24>(v14341)
  t499 = extract<23:16>(v14341)
  t500 = extract<15:8>(v14341)
  t501 = extract<31:24>(v15215)
  t502 = extract<23:16>(v15215)
  t503 = extract<15:8>(v15215)
  t504 = extract<7:0>(v15215)
  t505 = (v14969 & 0x1fffffff)
  t506 = ((((((~(v14961) & ~(v14965)) == 1) ? 0x1 : 0x0) & ((v15401 == 1) ? 0x1 : 0x0)) | (((~(v15342) & ~(v15346)) == 1) ? 0x1 : 0x0)) + (0x24 + extract<7:0>(v15306)))
  t507 = zext<?>(v15427)
  t508 = (v15428 << 0x1a)
  t509 = (v15332 - v15295)
  t510 = (v15439 + v15431)
  t511 = (0x7976b9d7 - v15295)
  t512 = (v15295 + v15481)
  t513 = (v15448 - v15481)
  t514 = extract<31:24>(v15496)
  t515 = extract<23:16>(v15496)
  t516 = extract<15:8>(v15496)
  t517 = extract<63:56>(v16193)
  t518 = extract<55:48>(v16193)
  t519 = extract<47:40>(v16193)
  t520 = extract<39:32>(v16193)
  t521 = extract<31:24>(v16193)
  t522 = extract<23:16>(v16193)
  t523 = extract<15:8>(v16193)
  t524 = extract<63:56>(v16233)
  t525 = extract<55:48>(v16233)
  t526 = extract<47:40>(v16233)
  t527 = extract<39:32>(v16233)
  t528 = extract<31:24>(v16233)
  t529 = extract<23:16>(v16233)
  t530 = extract<15:8>(v16233)
  t531 = extract<63:56>(v17172)
  t532 = extract<55:48>(v17172)
  t533 = extract<47:40>(v17172)
  t534 = extract<39:32>(v17172)
  t535 = extract<31:24>(v17172)
  t536 = extract<23:16>(v17172)
  t537 = extract<15:8>(v17172)
  t538 = extract<63:56>(v17200)
  t539 = extract<55:48>(v17200)
  t540 = extract<47:40>(v17200)
  t541 = extract<39:32>(v17200)
  t542 = extract<31:24>(v17200)
  t543 = extract<23:16>(v17200)
  t544 = extract<15:8>(v17200)
  t545 = extract<63:56>(v17226)
  t546 = extract<55:48>(v17226)
  t547 = extract<47:40>(v17226)
  t548 = extract<39:32>(v17226)
  t549 = extract<31:24>(v17226)
  t550 = extract<23:16>(v17226)
  t551 = extract<15:8>(v17226)
  t552 = extract<63:56>(v17239)
  t553 = extract<55:48>(v17239)
  t554 = extract<47:40>(v17239)
  t555 = extract<39:32>(v17239)
  t556 = extract<31:24>(v17239)
  t557 = extract<23:16>(v17239)
  t558 = extract<15:8>(v17239)
  t559 = extract<63:56>(v17265)
  t560 = extract<55:48>(v17265)
  t561 = extract<47:40>(v17265)
  t562 = extract<39:32>(v17265)
  t563 = extract<31:24>(v17265)
  t564 = extract<23:16>(v17265)
  t565 = extract<15:8>(v17265)
  t566 = extract<63:56>(v17278)
  t567 = extract<55:48>(v17278)
  t568 = extract<47:40>(v17278)
  t569 = extract<39:32>(v17278)
  t570 = extract<31:24>(v17278)
  t571 = extract<23:16>(v17278)
  t572 = extract<15:8>(v17278)
  t573 = extract<63:56>(v17291)
  t574 = extract<55:48>(v17291)
  t575 = extract<47:40>(v17291)
  t576 = extract<39:32>(v17291)
  t577 = extract<31:24>(v17291)
  t578 = extract<23:16>(v17291)
  t579 = extract<15:8>(v17291)
  t580 = extract<63:56>(v17304)
  t581 = extract<55:48>(v17304)
  t582 = extract<47:40>(v17304)
  t583 = extract<39:32>(v17304)
  t584 = (v18797 - v18804)
  t585 = extract<31:0>(v18821)
  t586 = (v18886 - v18893)
  t587 = extract<31:0>(v18910)
  t588 = ((v18908 == 1) ? 0x1 : 0x0)
  t589 = (v18973 - v18980)
  t590 = ((v18988 == 1) ? 0x1 : 0x0)
  t591 = extract<31:0>(v18992)
  t592 = (((v18908 == 1) ? 0x1 : 0x0) & ((v18819 == 1) ? 0x1 : 0x0))
  t593 = zext<?>(v19017)
  t594 = extract<63:56>(v19092)
  t595 = extract<55:48>(v19092)
  t596 = extract<47:40>(v19092)
  t597 = extract<39:32>(v19092)
  t598 = extract<31:24>(v19092)
  t599 = extract<23:16>(v19092)
  t600 = extract<15:8>(v19092)
  t601 = (v19294 - v19301)
  t602 = (v19366 - v19373)
  t603 = ((v19381 == 1) ? 0x1 : 0x0)
  t604 = (v19440 - v19447)
  t605 = ((v19455 == 1) ? 0x1 : 0x0)
  t606 = extract<63:56>(v19527)
  t607 = extract<55:48>(v19527)
  t608 = extract<47:40>(v19527)
  t609 = extract<39:32>(v19527)
  t610 = extract<31:24>(v19527)
  t611 = extract<23:16>(v19527)
  t612 = extract<15:8>(v19527)
  t613 = ((((v19381 == 1) ? 0x1 : 0x0) & ((v19309 == 1) ? 0x1 : 0x0)) & ((v19455 == 1) ? 0x1 : 0x0))
  t614 = zext<?>(v19619)
  t615 = extract<63:56>(v19737)
  t616 = extract<55:48>(v19737)
  t617 = extract<47:40>(v19737)
  t618 = extract<39:32>(v19737)
  t619 = extract<31:24>(v19737)
  t620 = extract<23:16>(v19737)
  t621 = extract<15:8>(v19737)
  t622 = extract<63:56>(v20190)
  t623 = extract<55:48>(v20190)
  t624 = extract<47:40>(v20190)
  t625 = extract<39:32>(v20190)
  t626 = extract<31:24>(v20190)
  t627 = extract<23:16>(v20190)
  t628 = extract<15:8>(v20190)
  t629 = extract<63:56>(v20335)
  t630 = extract<55:48>(v20335)
  t631 = extract<47:40>(v20335)
  t632 = extract<39:32>(v20335)
  t633 = extract<31:24>(v20335)
  t634 = extract<23:16>(v20335)
  t635 = extract<15:8>(v20335)
  t636 = (v20586 & extract<31:0>(v18992))
  t637 = extract<31:0>(v20643)
  t638 = (v20776 - 0x4049cc01)
  t639 = (v20779 - 0xbfb63707)
  t640 = (extract<31:0>(v20864) - 0x1)
  t641 = (v20871 - 0xffffffff)
  t642 = ((((v19455 == 1) ? 0x1 : 0x0) & ((v19381 == 1) ? 0x1 : 0x0)) & ((v19309 == 1) ? 0x1 : 0x0))
  t643 = zext<?>(v20941)
  t644 = (0x1c5beb8a - extract<31:0>(v20979))
  t645 = extract<31:0>(v20979)
  t646 = -(v20994)
  t647 = (0x16aaaeee - v20994)
  t648 = extract<31:0>(v20969)
  t649 = (v21029 - v20994)
  t650 = (v20994 + v21005)
  t651 = (v21020 - v21005)
  t652 = (v21032 - v21005)
  t653 = extract<31:24>(v21041)
  t654 = extract<23:16>(v21041)
  t655 = extract<15:8>(v21041)
  t656 = extract<7:0>(v21041)
  t657 = (0x7976b9d7 - extract<31:0>(v21113))
  t658 = extract<31:0>(v21113)
  t659 = -(v21135)
  t660 = (0xd65e5fd1 - v21135)
  t661 = (v21173 - v21153)
  t662 = (extract<31:0>(v21195) - v21135)
  t663 = (v21135 + v21153)
  t664 = (v21202 - v21153)
  t665 = extract<31:24>(v21211)
  t666 = extract<23:16>(v21211)
  t667 = extract<15:8>(v21211)
  t668 = concat(v21260, v21261, v21262, v21263, v21105, v21106, v21107, v21108, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t669 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t670 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t671 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v20199, v20200, v20201, v20202, v20203, v20204, v20205, v20206)
  t672 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t673 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t674 = concat(v19845, v19846, v19847, v19848, v19849, v19850, v19851, v19852, v19834, v19835, v19836, v19837, v19838, v19839, v19840, v19841)
  t675 = extract<63:56>(v21514)
  t676 = extract<55:48>(v21514)
  t677 = extract<47:40>(v21514)
  t678 = extract<39:32>(v21514)
  t679 = extract<31:24>(v21514)
  t680 = extract<23:16>(v21514)
  t681 = extract<15:8>(v21514)
  t682 = extract<31:0>(v22439)
  t683 = extract<63:56>(v22439)
  t684 = extract<55:48>(v22439)
  t685 = extract<47:40>(v22439)
  t686 = extract<39:32>(v22439)
  t687 = extract<31:24>(v22439)
  t688 = extract<23:16>(v22439)
  t689 = extract<15:8>(v22439)
  t690 = (extract<31:0>(v22699) & 0x57ffbe)
  t691 = (v22714 - v22675)
  t692 = (extract<31:0>(v22736) | v22706)
  t693 = (v22675 - v22639)
  t694 = (extract<31:0>(v22692) + zext<?>(v22750))
  t695 = (v22756 - v22738)
  t696 = (v22765 + 0x6bffdf)
  t697 = (v23115 - v23122)
  t698 = (extract<31:0>(v23141) & extract<31:0>(v23064))
  t699 = extract<63:56>(v22790)
  t700 = extract<55:48>(v22790)
  t701 = extract<47:40>(v22790)
  t702 = extract<39:32>(v22790)
  t703 = extract<31:24>(v22790)
  t704 = extract<23:16>(v22790)
  t705 = extract<15:8>(v22790)
  t706 = extract<63:56>(v23613)
  t707 = extract<55:48>(v23613)
  t708 = extract<47:40>(v23613)
  t709 = extract<39:32>(v23613)
  t710 = extract<31:24>(v23613)
  t711 = extract<23:16>(v23613)
  t712 = extract<15:8>(v23613)
  t713 = extract<63:56>(v23679)
  t714 = extract<55:48>(v23679)
  t715 = extract<47:40>(v23679)
  t716 = extract<39:32>(v23679)
  t717 = extract<31:24>(v23679)
  t718 = extract<23:16>(v23679)
  t719 = extract<15:8>(v23679)
  t720 = extract<63:56>(v23712)
  t721 = extract<55:48>(v23712)
  t722 = extract<47:40>(v23712)
  t723 = extract<39:32>(v23712)
  t724 = extract<31:24>(v23712)
  t725 = extract<23:16>(v23712)
  t726 = extract<15:8>(v23712)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14257126b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14168dba5: mov rbp, rsp
    rbp = v2803;

    // 0x14168dbaf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14168dbb7: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14168dbc3: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14168dbd2: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14168dbda: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14168dbe9: mov r13, qword ptr [r12 + 0x1ac]
    r13 = v2764;

    // 0x14168dc50: mov r15, qword ptr [r12 + 0x19c]
    r15 = v2736;

    // 0x14168dc60: mov r14, rdi
    r14 = v2932;

    // 0x14168dc63: add rdx, rax
    rdx = v2947;

    // 0x14168dc66: mov rax, qword ptr [r12 + 0x1a4]
    rax = v2749;

    // 0x14168dc80: mov rdx, r8
    rdx = v2864;

    // 0x14168dc97: mov r12, r8
    r12 = v2864;

    // 0x14168dc9e: mov rdi, rcx
    rdi = v3028;

    // 0x14168dcc9: or rax, r9
    rax = v3147;

    // 0x14168dcd5: mov r9, r12
    r9 = v3068;

    // 0x14168dd22: or rdx, rax
    rdx = v3300;

    // 0x14168dd2f: mov rdi, rdx
    rdi = v3307;

    // 0x14168dd32: xor rdi, rax
    rdi = v3314;

    // 0x14168dd39: mov rcx, rdi
    rcx = v3325;

    // 0x14168dd40: mov r10, rdi
    r10 = v3325;

    // 0x14168dd54: mov r9, rdx
    r9 = v3307;

    // 0x14168dd57: xor r9, r8
    r9 = v3354;

    // 0x14168dd5e: mov rcx, r9
    rcx = v3365;

    // 0x14168dd65: mov rsi, r9
    rsi = v3365;

    // 0x14168dd76: mov rbx, r10
    rbx = v3401;

    // 0x14168dd8a: mov r8, r12
    r8 = v3068;

    // 0x14168dd8d: xor r8, rax
    r8 = v3418;

    // 0x14168dd94: mov rcx, r8
    rcx = v3429;

    // 0x14168dd9b: mov rdi, r8
    rdi = v3429;

    // 0x14168ddaf: mov r10, r12
    r10 = v3068;

    // 0x14168ddb2: xor r10, r9
    r10 = v3458;

    // 0x14168ddb9: mov rcx, r10
    rcx = v3469;

    // 0x14168ddc0: mov r11, r10
    r11 = v3469;

    // 0x14168de11: mov r9, r12
    r9 = v3068;

    // 0x14168de14: xor r9, r8
    r9 = v3581;

    // 0x14168de1b: mov rcx, r9
    rcx = v3592;

    // 0x14168de22: mov r10, r9
    r10 = v3592;

    // 0x14168de5b: mov r9, r12
    r9 = v3068;

    // 0x14168de5e: xor r9, r8
    r9 = v3667;

    // 0x14168de65: mov rcx, r9
    rcx = v3678;

    // 0x14168de6c: mov r10, r9
    r10 = v3678;

    // 0x14168dea5: mov r8, rdx
    r8 = v3307;

    // 0x14168dea8: xor r8, rdi
    r8 = v3760;

    // 0x14168deaf: mov rcx, r8
    rcx = v3771;

    // 0x14168deb6: mov r9, r8
    r9 = v3771;

    // 0x14168dee1: mov r9, rdx
    r9 = v3307;

    // 0x14168dee4: xor r9, r8
    r9 = v3827;

    // 0x14168deeb: mov rcx, r9
    rcx = v3838;

    // 0x14168def2: mov r10, r9
    r10 = v3838;

    // 0x14168df1d: xor rdx, r9
    rdx = v3894;

    // 0x14168df24: mov rcx, rdx
    rcx = v3903;

    // 0x14168df2b: mov r10, rdx
    r10 = v3903;

    // 0x14168df56: or r8, rdi
    r8 = v3820;

    // 0x14168df6d: mov rdi, r12
    rdi = v3068;

    // 0x14168df70: xor rdi, rdx
    rdi = v4008;

    // 0x14168df77: mov rcx, rdi
    rcx = v4019;

    // 0x14168df7e: mov rsi, rdi
    rsi = v4019;

    // 0x14168df95: mov r8, r12
    r8 = v3068;

    // 0x14168df98: xor r8, rdi
    r8 = v4055;

    // 0x14168df9f: mov rcx, r8
    rcx = v4066;

    // 0x14168dfa6: mov r9, r8
    r9 = v4066;

    // 0x14168dfc5: imul rax, r11
    rax = v3540;

    // 0x14168e00a: mov r9, r12
    r9 = v3068;

    // 0x14168e00d: xor r9, r8
    r9 = v4194;

    // 0x14168e014: mov rcx, r9
    rcx = v4205;

    // 0x14168e01b: mov r10, r9
    r10 = v4205;

    // 0x14168e02f: mov r13, r14
    r13 = v3003;

    // 0x14168e055: mov r9, r12
    r9 = v3068;

    // 0x14168e05f: xor r9, r8
    r9 = v4291;

    // 0x14168e066: mov rcx, r9
    rcx = v4313;

    // 0x14168e06d: mov r10, r9
    r10 = v4313;

    // 0x14168e09f: mov r9, r12
    r9 = v3068;

    // 0x14168e0a2: xor r9, r8
    r9 = v4379;

    // 0x14168e0a9: mov rcx, r9
    rcx = v4390;

    // 0x14168e0b0: mov r10, r9
    r10 = v4390;

    // 0x14168e0d5: add rdx, rax
    rdx = v4128;

    // 0x14168e0d8: mov rdi, r10
    rdi = v4455;

    // 0x14168e0de: mov rax, r15
    rax = v2986;

    // 0x14168e0f3: mov r10, rax
    r10 = v4500;

    // 0x14168e0fd: mov rcx, r10
    rcx = v4519;

    // 0x14168e104: mov rsi, r10
    rsi = v4519;

    // 0x14168e12c: mov r8, rax
    r8 = v4500;

    // 0x14168e136: mov rcx, r8
    rcx = v4580;

    // 0x14168e13d: mov r10, r8
    r10 = v4580;

    // 0x14168e179: mov r10, rax
    r10 = v4500;

    // 0x14168e183: mov rcx, r10
    rcx = v4671;

    // 0x14168e18a: mov r11, r10
    r11 = v4671;

    // 0x14168e1c6: mov r11, rax
    r11 = v4500;

    // 0x14168e1d0: mov rcx, r11
    rcx = v4765;

    // 0x14168e1d7: mov r15, r11
    r15 = v4765;

    // 0x14168e20c: mov r9, rcx
    r9 = v4843;

    // 0x14168e224: mov rcx, rax
    rcx = v4872;

    // 0x14168e22b: mov r8, rax
    r8 = v4872;

    // 0x14168e246: add r14, rdx
    r14 = v4473;

    // 0x14168e249: mov rax, r8
    rax = v4912;

    // 0x14168e26a: mov r10, qword ptr [rbp - 0x78]
    r10 = v2879;

    // 0x14168e293: mov r9, qword ptr [rbp - 0x40]
    r9 = v3013;

    // 0x14168e297: mov rsi, r9
    rsi = v5001;

    // 0x14168e2a1: mov rcx, rsi
    rcx = v5012;

    // 0x14168e2a8: mov rax, rsi
    rax = v5012;

    // 0x14168e2bc: mov r8, r9
    r8 = v5001;

    // 0x14168e2c6: mov rcx, r8
    rcx = v5052;

    // 0x14168e2cd: mov r11, r8
    r11 = v5052;

    // 0x14168e2f0: lea r10, [r14 + r12]
    r10 = v4930;

    // 0x14168e334: mov rsi, r9
    rsi = v5001;

    // 0x14168e33e: mov rcx, rsi
    rcx = v5196;

    // 0x14168e345: mov r11, rsi
    r11 = v5196;

    // 0x14168e380: mov r11, r9
    r11 = v5001;

    // 0x14168e38a: mov rcx, r11
    rcx = v5291;

    // 0x14168e391: mov r15, r11
    r15 = v5291;

    // 0x14168e3ce: mov r11, r9
    r11 = v5001;

    // 0x14168e3d8: mov rcx, r11
    rcx = v5379;

    // 0x14168e3df: mov r8, r11
    r8 = v5379;

    // 0x14168e3fd: mov rdx, r8
    rdx = v5426;

    // 0x14168e403: sub rdx, r12
    rdx = v5446;

    // 0x14168e406: sub rdx, rbx
    rdx = v5454;

    // 0x14168e413: mov r15, r9
    r15 = v5001;

    // 0x14168e41d: mov rcx, r15
    rcx = v5481;

    // 0x14168e424: mov rsi, r15
    rsi = v5481;

    // 0x14168e44c: mov r11, r9
    r11 = v5001;

    // 0x14168e456: mov rcx, r11
    rcx = v5542;

    // 0x14168e45d: mov r15, r11
    r15 = v5542;

    // 0x14168e492: mov rax, r9
    rax = v5001;

    // 0x14168e49c: mov rcx, rax
    rcx = v5623;

    // 0x14168e4a3: mov r15, rax
    r15 = v5623;

    // 0x14168e4d6: mov rax, r9
    rax = v5001;

    // 0x14168e4e0: mov rcx, rax
    rcx = v5707;

    // 0x14168e4e7: mov r15, rax
    r15 = v5707;

    // 0x14168e512: mov r11, rax
    r11 = v5768;

    // 0x14168e526: mov rcx, r9
    rcx = v5786;

    // 0x14168e52d: mov r15, r9
    r15 = v5786;

    // 0x14168e54b: mov rax, r15
    rax = v5833;

    // 0x14168e551: sub rax, r12
    rax = v5853;

    // 0x14168e554: sub rax, rbx
    rax = v5861;

    // 0x14168e557: sub rax, r8
    rax = v5869;

    // 0x14168e56b: add r10, rbx
    r10 = v5895;

    // 0x14168e56e: add r10, r8
    r10 = v5903;

    // 0x14168e586: add rax, rdx
    rax = v5921;

    // 0x14168e589: mov rsi, rax
    rsi = v5944;

    // 0x14168e593: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2879;

    // 0x14168e59e: mov r15, qword ptr [rbp - 0x50]
    r15 = v2934;

    // 0x14168e5a2: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2838;

    // 0x14168e5a9: sub rdx, r15
    rdx = t1;

    // 0x14168e5b2: or rax, r11
    rax = v5992;

    // 0x14168e5b5: or rax, r13
    rax = v5999;

    // 0x14168e5b8: mov r11, r13
    r11 = v5408;

    // 0x14168e5c2: imul rax, rdx
    rax = v5982;

    // 0x14168e5c6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4814;

    // 0x14168e5d4: add rax, r15
    rax = t2;

    // 0x14168e5e5: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3068;

    // 0x14168e5f7: mov r14, qword ptr [rbp - 0x18]
    r14 = v2673;

    // 0x14168e614: mov rax, qword ptr [rbp - 0x90]
    rax = v4110;

    // 0x14168e61b: imul rsi, rax
    rsi = v6097;

    // 0x14168e62c: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4151;

    // 0x14168e63d: mov r13, qword ptr [rbp - 0x20]
    r13 = v4426;

    // 0x14168e64c: or rdi, qword ptr [rbp - 0x88]
    rdi = v6152;

    // 0x14168e653: mov rcx, r8
    rcx = v6051;

    // 0x14168e664: mov r8, rdi
    r8 = v6168;

    // 0x14168e66b: add r8, r10
    r8 = v6053;

    // 0x14168e672: mov r9, rcx
    r9 = v6166;

    // 0x14168e685: add r10, rdi
    r10 = v6204;

    // 0x14168e688: add rcx, rdi
    rcx = v6188;

    // 0x14168e68f: add r8, r10
    r8 = v6228;

    // 0x14168e692: sub rcx, r10
    rcx = v6220;

    // 0x14168e69a: add rcx, r8
    rcx = v6232;

    // 0x14168e6be: mov r9, rbx
    r9 = v5965;

    // 0x14168e6ce: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2866;

    // 0x14168e6d5: add rdi, rcx
    rdi = t3;

    // 0x14168e6d8: add rdi, rdx
    rdi = t4;

    // 0x14168e6e5: add r8, rcx
    r8 = t5;

    // 0x14168e6f5: add r8, rdx
    r8 = t6;

    // 0x14168e6fe: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3003;

    // 0x14168e727: lea r9d, [r10 + rdi]
    r9 = t7;

    // 0x14168e72b: add r9d, 0xe3a41476
    r9 = t8;

    // 0x14168e736: lea ebx, [r10 + r8]
    rbx = t9;

    // 0x14168e73a: add ebx, 0xe3a41476
    rbx = t10;

    // 0x14168e759: mov rcx, r13
    rcx = v6134;

    // 0x14168e762: mov r15, qword ptr [rbp - 0x48]
    r15 = v4843;

    // 0x14168e76a: sub ebx, r9d
    rbx = t10;

    // 0x14168e76d: sub ebx, r12d
    rbx = t10;

    // 0x14168e770: sub ebx, r13d
    rbx = t10;

    // 0x14168e7a2: mov rax, qword ptr [rbp - 0x38]
    rax = v5815;

    // 0x14168e7b4: mov r13, qword ptr [rbp - 0x18]
    r13 = v2673;

    // 0x14168e7bf: shr rdi, 0x20
    rdi = t11;

    // 0x14168e7ca: add edi, r9d
    rdi = t12;

    // 0x14168e7cd: add edi, 0x86894629
    rdi = t13;

    // 0x14168e7d7: shr r8, 0x20
    r8 = t14;

    // 0x14168e7db: add r8d, r9d
    r8 = t15;

    // 0x14168e7de: add r8d, 0x86894629
    r8 = t16;

    // 0x14168e7e5: mov r12, qword ptr [rbp - 0x80]
    r12 = v2986;

    // 0x14168e80b: sub r8d, edi
    r8 = t16;

    // 0x14168e80e: sub r8d, ebx
    r8 = t16;

    // 0x14168e811: sub r8d, r14d
    r8 = t16;

    // 0x14168e846: mov r15, rax
    r15 = v6620;

    // 0x14168e85d: mov rax, qword ptr [rbp - 0x98]
    rax = v2851;

    // 0x14168e864: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2825;

    // 0x14168e88c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6363;

    // 0x14168e894: mov rax, qword ptr [rbp - 0x50]
    rax = v2934;

    // 0x14168e8a3: mov rax, r12
    rax = v6703;

    // 0x14168e914: mov r15, qword ptr [rbp - 0x18]
    r15 = v2673;

    // 0x14168e954: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3013;

    // 0x14168e96c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4426;

    // 0x14168e978: mov r12, qword ptr [rbp - 0x48]
    r12 = v4843;

    // 0x14168e9b7: mov r13, qword ptr [rbp - 0x38]
    r13 = v5815;

    // 0x14168e9d9: mov r14, qword ptr [rbp - 0x58]
    r14 = v2825;

    // 0x14168e9fd: mov r15, rcx
    r15 = v7209;

    // 0x14168ea0e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3013;

    // 0x14168ea2a: mov rcx, r12
    rcx = v7225;

    // 0x14168ea5f: mov r12, r13
    r12 = v7355;

    // 0x14168ea6f: mov r13, qword ptr [rbp - 0x18]
    r13 = v2673;

    // 0x14168ea84: mov r10, r14
    r10 = v7380;

    // 0x14168eaf3: mov r14, r12
    r14 = v7572;

    // 0x14168eaf8: mov r12, r13
    r12 = v7588;

    // 0x14168eb60: mov r10, r14
    r10 = v7770;

    // 0x14168eb93: imul rdx, qword ptr [rbp - 0x90]
    rdx = v8004;

    // 0x14168eb9b: mov r11, qword ptr [rbp - 0x30]
    r11 = v6117;

    // 0x14168eb9f: sub rsi, r11
    rsi = v6101;

    // 0x14168ebb4: sub rsi, rdi
    rsi = v8012;

    // 0x14168ebb7: mov rax, rsi
    rax = v8034;

    // 0x14168ebbe: sub rsi, rax
    rsi = v8034;

    // 0x14168ebd6: sub rsi, r8
    rsi = v8048;

    // 0x14168ebd9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5408;

    // 0x14168ebe4: sub rsi, rcx
    rsi = v8070;

    // 0x14168ebff: add rdx, r11
    rdx = v8106;

    // 0x14168ec02: add rdx, rdi
    rdx = v8114;

    // 0x14168ec05: add rdx, rax
    rdx = v8122;

    // 0x14168ec08: add rdx, r8
    rdx = v8130;

    // 0x14168ec0b: add rdx, rcx
    rdx = v8138;

    // 0x14168ec0e: add rdx, r9
    rdx = v8146;

    // 0x14168ec2c: pop rbp
    rbp = v2057;

    // 0x140a0d6c0: mov rbp, rsp
    rbp = v8193;

    // 0x140a0d6ca: mov rax, qword ptr [r12]
    rax = v5952;

    // 0x140a0d6d5: mov rax, qword ptr [r12 + 8]
    rax = v6039;

    // 0x140a0d6ea: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140a0d6f9: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x140a0d75f: sub rdx, r14
    rdx = t17;

    // 0x140a0d762: add rdx, rcx
    rdx = t18;

    // 0x140a0d76f: add r10, rdx
    r10 = t19;

    // 0x140a0d779: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6252;

    // 0x140a0d788: imul rax, rsi
    rax = v8341;

    // 0x140a0d78c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140a0d7be: mov rbx, r8
    rbx = v8321;

    // 0x140a0d7cf: mov rdx, r11
    rdx = v8457;

    // 0x140a0d7d2: xor rdx, rsi
    rdx = v8459;

    // 0x140a0d7d9: mov rcx, rdx
    rcx = v8470;

    // 0x140a0d7e0: mov rax, rdx
    rax = v8470;

    // 0x140a0d7f7: mov r8, r11
    r8 = v8457;

    // 0x140a0d7fa: xor r8, rdi
    r8 = v8506;

    // 0x140a0d801: mov rcx, r8
    rcx = v8517;

    // 0x140a0d808: mov rdx, r8
    rdx = v8517;

    // 0x140a0d859: mov rdi, r11
    rdi = v8457;

    // 0x140a0d85c: xor rdi, rax
    rdi = v8623;

    // 0x140a0d863: mov rcx, rdi
    rcx = v8634;

    // 0x140a0d86a: mov r8, rdi
    r8 = v8634;

    // 0x140a0d89a: mov r8, r11
    r8 = v8457;

    // 0x140a0d89d: xor r8, rdi
    r8 = v8700;

    // 0x140a0d8a4: mov rcx, r8
    rcx = v8711;

    // 0x140a0d8ab: mov r9, r8
    r9 = v8711;

    // 0x140a0d8df: mov rsi, r11
    rsi = v8457;

    // 0x140a0d8e2: xor rsi, rdx
    rsi = v8791;

    // 0x140a0d8e9: mov rcx, rsi
    rcx = v8802;

    // 0x140a0d8f0: mov r8, rsi
    r8 = v8802;

    // 0x140a0d907: mov rdi, r11
    rdi = v8457;

    // 0x140a0d90a: xor rdi, rsi
    rdi = v8838;

    // 0x140a0d911: mov rcx, rdi
    rcx = v8849;

    // 0x140a0d918: mov r9, rdi
    r9 = v8849;

    // 0x140a0d94c: mov rdi, r11
    rdi = v8457;

    // 0x140a0d94f: xor rdi, rsi
    rdi = v8919;

    // 0x140a0d956: mov rcx, rdi
    rcx = v8930;

    // 0x140a0d95d: mov r9, rdi
    r9 = v8930;

    // 0x140a0d98d: mov rdi, r11
    rdi = v8457;

    // 0x140a0d990: xor rdi, rsi
    rdi = v8996;

    // 0x140a0d997: mov rcx, rdi
    rcx = v9007;

    // 0x140a0d99e: mov r9, rdi
    r9 = v9007;

    // 0x140a0d9fb: mov rcx, r11
    rcx = v8457;

    // 0x140a0da11: mov r13, r11
    r13 = v8457;

    // 0x140a0da14: xor r11, r9
    r11 = v9189;

    // 0x140a0da1b: mov rcx, r11
    rcx = v9200;

    // 0x140a0da22: mov rsi, r11
    rsi = v9200;

    // 0x140a0da42: mov r9, r13
    r9 = v9191;

    // 0x140a0da45: xor r9, rdi
    r9 = v9254;

    // 0x140a0da4c: mov rcx, r9
    rcx = v9265;

    // 0x140a0da53: mov rdx, r9
    rdx = v9265;

    // 0x140a0da71: mov rbx, r13
    rbx = v9191;

    // 0x140a0da74: xor rbx, r11
    rbx = v9312;

    // 0x140a0da7b: mov rcx, rbx
    rcx = v9323;

    // 0x140a0da82: mov r9, rbx
    r9 = v9323;

    // 0x140a0daad: mov r11, r13
    r11 = v9191;

    // 0x140a0dab0: xor r11, rsi
    r11 = v9379;

    // 0x140a0dab7: mov rcx, r11
    rcx = v9390;

    // 0x140a0dabe: mov rbx, r11
    rbx = v9390;

    // 0x140a0db0c: or r9, rax
    r9 = v9493;

    // 0x140a0db13: mov rdi, rax
    rdi = v9493;

    // 0x140a0db38: mov rsi, r13
    rsi = v9191;

    // 0x140a0db3b: xor rsi, rdx
    rsi = v9555;

    // 0x140a0db42: mov rcx, rsi
    rcx = v9566;

    // 0x140a0db49: mov rax, rsi
    rax = v9566;

    // 0x140a0db5d: mov r11, r13
    r11 = v9191;

    // 0x140a0db60: xor r11, r9
    r11 = v9595;

    // 0x140a0db67: mov rcx, r11
    rcx = v9606;

    // 0x140a0db6e: mov rbx, r11
    rbx = v9606;

    // 0x140a0dbb4: mov r9, r13
    r9 = v9191;

    // 0x140a0dbb7: xor r9, rsi
    r9 = v9708;

    // 0x140a0dbbe: mov rcx, r9
    rcx = v9719;

    // 0x140a0dbc5: mov r11, r9
    r11 = v9719;

    // 0x140a0dbfa: mov r11, r13
    r11 = v9191;

    // 0x140a0dbfd: xor r11, r9
    r11 = v9795;

    // 0x140a0dc04: mov rcx, r11
    rcx = v9806;

    // 0x140a0dc0b: mov rbx, r11
    rbx = v9806;

    // 0x140a0dc43: mov rsi, r13
    rsi = v9191;

    // 0x140a0dc46: xor rsi, rax
    rsi = v9891;

    // 0x140a0dc4d: mov rcx, rsi
    rcx = v9902;

    // 0x140a0dc54: mov r9, rsi
    r9 = v9902;

    // 0x140a0dc98: mov rdx, r13
    rdx = v9191;

    // 0x140a0dc9b: xor rdx, rax
    rdx = v10001;

    // 0x140a0dca2: mov rcx, rdx
    rcx = v10012;

    // 0x140a0dca9: mov rsi, rdx
    rsi = v10012;

    // 0x140a0dce6: mov rdx, r13
    rdx = v9191;

    // 0x140a0dce9: mov r11, r13
    r11 = v9191;

    // 0x140a0dcec: xor rdx, rax
    rdx = v10097;

    // 0x140a0dcf3: mov rcx, rdx
    rcx = v10110;

    // 0x140a0dcfa: mov rsi, rdx
    rsi = v10110;

    // 0x140a0dd35: mov rsi, r11
    rsi = v10101;

    // 0x140a0dd38: xor rsi, rdx
    rsi = v10191;

    // 0x140a0dd3f: mov rcx, rsi
    rcx = v10202;

    // 0x140a0dd46: mov rax, rsi
    rax = v10202;

    // 0x140a0dd61: mov rsi, r11
    rsi = v10101;

    // 0x140a0dd64: xor rsi, rdx
    rsi = v10242;

    // 0x140a0dd6b: mov rcx, rsi
    rcx = v10253;

    // 0x140a0dd72: mov r8, rsi
    r8 = v10253;

    // 0x140a0dd89: mov rdi, r9
    rdi = v10300;

    // 0x140a0ddaf: mov r8, r11
    r8 = v10101;

    // 0x140a0ddb9: xor r8, rsi
    r8 = v10345;

    // 0x140a0ddc0: mov rcx, r8
    rcx = v10367;

    // 0x140a0ddc7: mov r9, r8
    r9 = v10367;

    // 0x140a0ddfc: mov r9, r11
    r9 = v10101;

    // 0x140a0ddff: xor r9, r8
    r9 = v10443;

    // 0x140a0de06: mov rcx, r9
    rcx = v10454;

    // 0x140a0de0d: mov rbx, r9
    rbx = v10454;

    // 0x140a0de53: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8414;

    // 0x140a0de61: sub rcx, rsi
    rcx = t20;

    // 0x140a0de64: add rcx, rax
    rcx = t21;

    // 0x140a0de71: add r11, rcx
    r11 = t22;

    // 0x140a0de8e: mov rax, qword ptr [rbp - 0x10]
    rax = v8578;

    // 0x140a0de92: add r10, rax
    r10 = v10629;

    // 0x140a0de95: add r11, rax
    r11 = v10629;

    // 0x140a0de98: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8299;

    // 0x140a0de9c: imul r10, rdi
    r10 = v10631;

    // 0x140a0dea7: mov rax, qword ptr [r10 + r12]
    rax = v4912;

    // 0x140a0deb8: mov rdx, rsi
    rdx = v10559;

    // 0x140a0debb: mov r8, qword ptr [rbp - 8]
    r8 = v8267;

    // 0x140a0debf: sub rdx, r8
    rdx = t23;

    // 0x140a0dec9: sub rdx, r9
    rdx = t24;

    // 0x140a0ded6: mov r15, rax
    r15 = v10655;

    // 0x140a0dee0: mov rcx, rax
    rcx = v10708;

    // 0x140a0dee7: mov r10, rax
    r10 = v10708;

    // 0x140a0defb: add rsi, rdx
    rsi = t25;

    // 0x140a0df05: mov rax, r10
    rax = v10754;

    // 0x140a0df12: mov r10, r15
    r10 = v10699;

    // 0x140a0df1c: mov rcx, r10
    rcx = v10771;

    // 0x140a0df23: mov rbx, r10
    rbx = v10771;

    // 0x140a0df34: imul r11, rdi
    r11 = v10639;

    // 0x140a0df38: sub r8, r12
    r8 = t26;

    // 0x140a0df3b: mov r12, r8
    r12 = v10815;

    // 0x140a0df42: mov rdi, rax
    rdi = v10758;

    // 0x140a0df62: mov rax, r15
    rax = v10699;

    // 0x140a0df6c: mov rcx, rax
    rcx = v10868;

    // 0x140a0df73: mov r10, rax
    r10 = v10868;

    // 0x140a0dfa8: mov rax, r15
    rax = v10699;

    // 0x140a0dfb6: mov rcx, rax
    rcx = v10960;

    // 0x140a0dfbd: mov r10, rax
    r10 = v10960;

    // 0x140a0e014: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9869;

    // 0x140a0e033: mov rax, r14
    rax = v11126;

    // 0x140a0e03a: or rax, rdx
    rax = v11133;

    // 0x140a0e03d: imul rax, rsi
    rax = v10739;

    // 0x140a0e045: sub rsi, rax
    rsi = t27;

    // 0x140a0e048: add r9, r12
    r9 = t28;

    // 0x140a0e04b: add r9, rax
    r9 = t29;

    // 0x140a0e058: add rcx, r9
    rcx = t30;

    // 0x140a0e05b: mov r12, qword ptr [rbp - 0x20]
    r12 = v9528;

    // 0x140a0e063: add rcx, rsi
    rcx = v11187;

    // 0x140a0e066: mov r13, qword ptr [rbp - 0x80]
    r13 = v8299;

    // 0x140a0e06a: imul rcx, r13
    rcx = v11201;

    // 0x140a0e073: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8241;

    // 0x140a0e080: mov rsi, rdi
    rsi = v11217;

    // 0x140a0e083: mov r8, rdi
    r8 = v11217;

    // 0x140a0e09e: mov rsi, r8
    rsi = v11239;

    // 0x140a0e0cb: or rax, rsi
    rax = v11345;

    // 0x140a0e0d1: mov r15, rdi
    r15 = v11313;

    // 0x140a0e0de: mov r11, rdx
    r11 = v11359;

    // 0x140a0e0e8: mov rcx, r11
    rcx = v11374;

    // 0x140a0e0ef: mov r8, r11
    r8 = v11374;

    // 0x140a0e103: mov r10, rdx
    r10 = v11359;

    // 0x140a0e10d: mov rcx, r10
    rcx = v11414;

    // 0x140a0e114: mov rbx, r10
    rbx = v11414;

    // 0x140a0e15e: mov rdi, rdx
    rdi = v11359;

    // 0x140a0e168: mov rcx, rdi
    rcx = v11531;

    // 0x140a0e16f: mov r10, rdi
    r10 = v11531;

    // 0x140a0e196: or r11, qword ptr [rbp - 0x10]
    r11 = v11507;

    // 0x140a0e1ae: mov rcx, rdx
    rcx = v11620;

    // 0x140a0e1b5: mov r10, rdx
    r10 = v11620;

    // 0x140a0e1dc: or r14, rsi
    r14 = v11126;

    // 0x140a0e1e2: or r11, rsi
    r11 = v11604;

    // 0x140a0e1e5: mov rcx, r14
    rcx = v11693;

    // 0x140a0e1e8: imul rcx, r9
    rcx = v11467;

    // 0x140a0e1ef: imul r9, r11
    r9 = v11467;

    // 0x140a0e1fa: add r9, rax
    r9 = v11713;

    // 0x140a0e20b: mov rax, qword ptr [rbp - 0x98]
    rax = v10670;

    // 0x140a0e212: sub rax, rbx
    rax = t31;

    // 0x140a0e21f: add r8, rax
    r8 = t32;

    // 0x140a0e222: imul r9, r13
    r9 = v11737;

    // 0x140a0e226: mov rcx, qword ptr [r9 + r15]
    rcx = v10699;

    // 0x140a0e238: mov rax, qword ptr [rbp - 0x60]
    rax = v10699;

    // 0x140a0e245: mov rsi, rcx
    rsi = v11778;

    // 0x140a0e252: mov r12, rax
    r12 = v11793;

    // 0x140a0e27e: or rdx, rsi
    rdx = v11906;

    // 0x140a0e2cc: mov rcx, rdx
    rcx = v11913;

    // 0x140a0e2e4: or rcx, rax
    rcx = v12056;

    // 0x140a0e2f1: mov rax, rcx
    rax = v12063;

    // 0x140a0e2f4: mov r9, rcx
    r9 = v12063;

    // 0x140a0e2f7: xor rax, rdx
    rax = v12070;

    // 0x140a0e2fe: mov rcx, rax
    rcx = v12083;

    // 0x140a0e305: mov rsi, rax
    rsi = v12083;

    // 0x140a0e312: mov rdi, rsi
    rdi = v12112;

    // 0x140a0e31f: mov rsi, r9
    rsi = v12074;

    // 0x140a0e322: xor rsi, rax
    rsi = v12121;

    // 0x140a0e329: mov rcx, rsi
    rcx = v12132;

    // 0x140a0e330: mov r10, rsi
    r10 = v12132;

    // 0x140a0e36b: mov rsi, r9
    rsi = v12074;

    // 0x140a0e36e: xor rsi, rax
    rsi = v12208;

    // 0x140a0e375: mov rcx, rsi
    rcx = v12230;

    // 0x140a0e37c: mov r10, rsi
    r10 = v12230;

    // 0x140a0e3b3: mov rsi, r9
    rsi = v12074;

    // 0x140a0e3b6: xor rsi, rax
    rsi = v12313;

    // 0x140a0e3bd: mov rcx, rsi
    rcx = v12324;

    // 0x140a0e3c4: mov r10, rsi
    r10 = v12324;

    // 0x140a0e3f5: or r15, rdx
    r15 = v12192;

    // 0x140a0e3fb: or r14, rcx
    r14 = v11693;

    // 0x140a0e3fe: or r11, rcx
    r11 = v11700;

    // 0x140a0e401: or r14, rax
    r14 = v12422;

    // 0x140a0e404: or r11, rax
    r11 = v12429;

    // 0x140a0e407: imul r14, r8
    r14 = v11766;

    // 0x140a0e40b: imul r11, r8
    r11 = v11766;

    // 0x140a0e40f: add rbx, qword ptr [rbp - 8]
    rbx = t33;

    // 0x140a0e416: add rbx, r14
    rbx = t34;

    // 0x140a0e423: add rsi, rbx
    rsi = t35;

    // 0x140a0e435: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8440;

    // 0x140a0e439: mov r8, rbx
    r8 = v12498;

    // 0x140a0e443: mov rcx, r8
    rcx = v12509;

    // 0x140a0e44a: mov rdx, r8
    rdx = v12509;

    // 0x140a0e454: add rsi, r11
    rsi = v12484;

    // 0x140a0e468: mov rax, rbx
    rax = v12498;

    // 0x140a0e472: mov rcx, rax
    rcx = v12568;

    // 0x140a0e479: mov r9, rax
    r9 = v12568;

    // 0x140a0e486: mov r15, r9
    r15 = v12597;

    // 0x140a0e493: mov r10, rbx
    r10 = v12498;

    // 0x140a0e49d: mov rcx, r10
    rcx = v12617;

    // 0x140a0e4a4: mov r9, r10
    r9 = v12617;

    // 0x140a0e4c6: mov r10, rbx
    r10 = v12498;

    // 0x140a0e4d0: mov rcx, r10
    rcx = v12679;

    // 0x140a0e4d7: mov r8, r10
    r8 = v12679;

    // 0x140a0e502: mov r10, rbx
    r10 = v12498;

    // 0x140a0e50c: mov rcx, r10
    rcx = v12746;

    // 0x140a0e513: mov r9, r10
    r9 = v12746;

    // 0x140a0e53e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v8299;

    // 0x140a0e542: imul rsi, rdi
    rsi = v12538;

    // 0x140a0e565: mov r10, rdx
    r10 = v12853;

    // 0x140a0e57a: mov r14, qword ptr [rbp - 0x50]
    r14 = v8241;

    // 0x140a0e57e: mov r9, r14
    r9 = v12875;

    // 0x140a0e588: mov rcx, r9
    rcx = v12886;

    // 0x140a0e58f: mov rdx, r9
    rdx = v12886;

    // 0x140a0e59c: mov r15, r10
    r15 = v12915;

    // 0x140a0e5b7: mov r9, r14
    r9 = v12875;

    // 0x140a0e5c1: mov rcx, r9
    rcx = v12957;

    // 0x140a0e5c8: mov r11, r9
    r11 = v12957;

    // 0x140a0e5e6: mov r10, r14
    r10 = v12875;

    // 0x140a0e5f0: mov rcx, r10
    rcx = v13015;

    // 0x140a0e5f7: mov r9, r10
    r9 = v13015;

    // 0x140a0e622: mov r11, r14
    r11 = v12875;

    // 0x140a0e62c: mov rcx, r11
    rcx = v13082;

    // 0x140a0e633: mov r10, r11
    r10 = v13082;

    // 0x140a0e63a: shr r10, cl
    r10 = v13097;

    // 0x140a0e672: sub r12, r8
    r12 = v13158;

    // 0x140a0e675: mov r10, qword ptr [rbp - 0x68]
    r10 = v8280;

    // 0x140a0e67c: mov r11, rdi
    r11 = v12820;

    // 0x140a0e69f: mov r13, qword ptr [rbp - 0x48]
    r13 = v11359;

    // 0x140a0e6b4: mov rax, r13
    rax = v13232;

    // 0x140a0e6be: mov rcx, rax
    rcx = v13250;

    // 0x140a0e6c5: mov rbx, rax
    rbx = v13250;

    // 0x140a0e6dc: mov rsi, r13
    rsi = v13232;

    // 0x140a0e6e6: mov rcx, rsi
    rcx = v13297;

    // 0x140a0e6ed: mov r14, rsi
    r14 = v13297;

    // 0x140a0e705: mov r15, qword ptr [rbp - 0x38]
    r15 = v12074;

    // 0x140a0e709: xor r15, rax
    r15 = v13330;

    // 0x140a0e710: mov rcx, r15
    rcx = v13341;

    // 0x140a0e717: mov r9, r15
    r9 = v13341;

    // 0x140a0e728: mov rcx, r14
    rcx = v13377;

    // 0x140a0e73c: mov r14, r11
    r14 = v13172;

    // 0x140a0e742: mov r11, qword ptr [rbp - 0x88]
    r11 = v10587;

    // 0x140a0e74c: mov rax, r15
    rax = v13421;

    // 0x140a0e74f: or rax, qword ptr [rbp - 0x70]
    rax = v13174;

    // 0x140a0e757: imul r12, rax
    r12 = v13160;

    // 0x140a0e75b: add r12, r8
    r12 = v13448;

    // 0x140a0e75e: mov rdx, rcx
    rdx = v13381;

    // 0x140a0e795: mov r8, r13
    r8 = v13232;

    // 0x140a0e79f: mov rcx, r8
    rcx = v13541;

    // 0x140a0e7a6: mov r9, r8
    r9 = v13541;

    // 0x140a0e7d9: mov r8, r13
    r8 = v13232;

    // 0x140a0e7e3: mov rcx, r8
    rcx = v13626;

    // 0x140a0e7ea: mov r9, r8
    r9 = v13626;

    // 0x140a0e822: mov rcx, r13
    rcx = v13701;

    // 0x140a0e829: mov r9, r13
    r9 = v13701;

    // 0x140a0e863: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10699;

    // 0x140a0e86e: mov rcx, rsi
    rcx = v13794;

    // 0x140a0e875: mov rdi, rsi
    rdi = v13794;

    // 0x140a0e88d: mov r9, rdi
    r9 = v13834;

    // 0x140a0e89c: mov r8, r11
    r8 = v13419;

    // 0x140a0e8bc: mov rcx, rdx
    rcx = v13885;

    // 0x140a0e8c3: lea rsi, [r12 + rcx]
    rsi = v13452;

    // 0x140a0e8d7: sub rax, rcx
    rax = v13570;

    // 0x140a0e8e1: add r12, rcx
    r12 = v13944;

    // 0x140a0e8e4: mov r9, r14
    r9 = v13415;

    // 0x140a0e8e7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v11053;

    // 0x140a0e8f8: mov rcx, rdx
    rcx = v13928;

    // 0x140a0e902: sub rsi, rcx
    rsi = v13995;

    // 0x140a0e905: sub rax, rcx
    rax = v13936;

    // 0x140a0e908: sub rdx, rcx
    rdx = v13928;

    // 0x140a0e90b: add r12, rcx
    r12 = v13952;

    // 0x140a0e90e: mov r11, qword ptr [rbp - 0x30]
    r11 = v9495;

    // 0x140a0e919: mov r8, qword ptr [rbp - 0x20]
    r8 = v9528;

    // 0x140a0e923: mov r14, rcx
    r14 = v14059;

    // 0x140a0e926: or r14, r11
    r14 = v14037;

    // 0x140a0e941: sub rax, rsi
    rax = v14011;

    // 0x140a0e944: sub rdx, rsi
    rdx = v14019;

    // 0x140a0e947: add r12, rsi
    r12 = v14027;

    // 0x140a0e94a: mov rsi, r8
    rsi = v14055;

    // 0x140a0e95e: mov r8, rsi
    r8 = v14154;

    // 0x140a0e961: sub rdx, rax
    rdx = v14108;

    // 0x140a0e964: add r12, rax
    r12 = v14116;

    // 0x140a0e978: mov rsi, rdi
    rsi = v14126;

    // 0x140a0e97f: add rax, rdx
    rax = v14185;

    // 0x140a0e986: mov rax, qword ptr [rbp - 0xa8]
    rax = v8228;

    // 0x140a0e98d: mov rdx, qword ptr [rbp - 0x138]
    rdx = v8427;

    // 0x140a0e994: sub rax, rdx
    rax = t36;

    // 0x140a0e997: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v12915;

    // 0x140a0e99e: mov r12, rdi
    r12 = v14241;

    // 0x140a0e9a1: mov r13, qword ptr [rbp - 0x70]
    r13 = v13174;

    // 0x140a0e9a5: or r12, r13
    r12 = v14245;

    // 0x140a0e9a8: mov r10, r14
    r10 = v14068;

    // 0x140a0e9ab: mov r11, qword ptr [rbp - 0x88]
    r11 = v13971;

    // 0x140a0e9b2: or r10, r11
    r10 = v14254;

    // 0x140a0e9bc: or r12, r15
    r12 = v14247;

    // 0x140a0e9c6: or r12, rsi
    r12 = v14276;

    // 0x140a0e9cc: mov rsi, qword ptr [rbp - 0x50]
    rsi = v13885;

    // 0x140a0e9d0: or r12, rsi
    r12 = v14301;

    // 0x140a0e9d3: or r12, r8
    r12 = v14310;

    // 0x140a0e9d6: mov r14, r8
    r14 = v14165;

    // 0x140a0e9e0: imul r12, rax
    r12 = v14233;

    // 0x140a0e9e4: add r12, rdx
    r12 = t37;

    // 0x140a0e9e7: mov r10, qword ptr [rbp - 0x130]
    r10 = v8563;

    // 0x140a0e9ee: mov rax, qword ptr [rbp - 0x140]
    rax = v8397;

    // 0x140a0e9f5: sub r10, rax
    r10 = v14349;

    // 0x140a0e9fc: add r10, rax
    r10 = v14351;

    // 0x140a0ea09: mov rax, qword ptr [rbp - 0x118]
    rax = v10101;

    // 0x140a0ea14: sub rax, r10
    rax = v14377;

    // 0x140a0ea17: mov rdx, rax
    rdx = v14381;

    // 0x140a0ea1a: mov r9, rax
    r9 = v14381;

    // 0x140a0ea21: mov rbx, qword ptr [rbp - 0x60]
    rbx = v10699;

    // 0x140a0ea29: sub r8, r10
    r8 = v14399;

    // 0x140a0ea2c: sub r8, rdx
    r8 = v14403;

    // 0x140a0ea33: sub rbx, r10
    rbx = v14397;

    // 0x140a0ea36: sub rbx, rdx
    rbx = v14423;

    // 0x140a0ea39: sub rbx, r15
    rbx = v14431;

    // 0x140a0ea3c: mov rax, rsi
    rax = v14308;

    // 0x140a0ea43: sub r8, r15
    r8 = v14411;

    // 0x140a0ea46: sub r8, rax
    r8 = v14453;

    // 0x140a0ea49: add r15, rdx
    r15 = v14393;

    // 0x140a0ea4c: mov rdx, r8
    rdx = v14461;

    // 0x140a0ea53: sub r9, r15
    r9 = v14391;

    // 0x140a0ea56: sub r9, rdx
    r9 = v14483;

    // 0x140a0ea59: sub r9, rax
    r9 = v14491;

    // 0x140a0ea61: sub r8, rdx
    r8 = v14461;

    // 0x140a0ea64: sub r8, r9
    r8 = v14511;

    // 0x140a0ea67: sub rbx, rax
    rbx = v14439;

    // 0x140a0ea6a: sub rbx, rdx
    rbx = v14527;

    // 0x140a0ea6d: add r15, r10
    r15 = v14365;

    // 0x140a0ea70: add r15, rdx
    r15 = v14479;

    // 0x140a0ea73: add r15, rax
    r15 = v14449;

    // 0x140a0ea7a: mov rax, rbx
    rax = v14535;

    // 0x140a0ea7d: sub rax, rcx
    rax = v14571;

    // 0x140a0ea80: sub rax, r9
    rax = v14573;

    // 0x140a0ea83: add r15, r9
    r15 = v14507;

    // 0x140a0ea86: sub r8, rcx
    r8 = v14519;

    // 0x140a0ea89: add r15, rcx
    r15 = v14567;

    // 0x140a0ea90: sub r8, rax
    r8 = v14597;

    // 0x140a0ea93: add r15, rax
    r15 = v14613;

    // 0x140a0ea9b: add r15, r8
    r15 = v14633;

    // 0x140a0eab6: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8414;

    // 0x140a0eabd: add r9, r10
    r9 = t38;

    // 0x140a0eac0: add r9, rax
    r9 = t39;

    // 0x140a0eaf0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v13208;

    // 0x140a0eaf7: mov rsi, rdi
    rsi = v14713;

    // 0x140a0eb01: mov rcx, rsi
    rcx = v14724;

    // 0x140a0eb08: mov rax, rsi
    rax = v14724;

    // 0x140a0eb31: mov rsi, rdi
    rsi = v14713;

    // 0x140a0eb3b: mov rcx, rsi
    rcx = v14800;

    // 0x140a0eb3e: mov rdi, rsi
    rdi = v14800;

    // 0x140a0eb75: sub edx, r9d
    rdx = t40;

    // 0x140a0eb78: imul edx, ebx
    rdx = t40;

    // 0x140a0eb7b: add edx, r9d
    rdx = t41;

    // 0x140a0eb7e: mov rax, r10
    rax = v14656;

    // 0x140a0eb81: mov ebx, eax
    rbx = t42;

    // 0x140a0eb89: and ebx, r8d
    rbx = t43;

    // 0x140a0eb8c: lea ecx, [r10 + r13]
    rcx = t44;

    // 0x140a0eb90: and ecx, r8d
    rcx = t45;

    // 0x140a0eb93: shr rax, 0x1d
    rax = t46;

    // 0x140a0eb97: mov esi, eax
    rsi = t47;

    // 0x140a0eb99: and esi, r8d
    rsi = t48;

    // 0x140a0eba4: mov rdi, r13
    rdi = v14858;

    // 0x140a0ebb0: seta r10b
    r10 = t49;

    // 0x140a0ebb4: add edi, r10d
    rdi = t50;

    // 0x140a0ebb7: add eax, edi
    rax = t51;

    // 0x140a0ebb9: and esi, eax
    rsi = t52;

    // 0x140a0ebbe: shl eax, 0x1d
    rax = t53;

    // 0x140a0ebc1: sub ecx, edx
    rcx = t54;

    // 0x140a0ebc3: add ecx, eax
    rcx = t55;

    // 0x140a0ebc5: mov r8, qword ptr [rbp - 0x128]
    r8 = v9475;

    // 0x140a0ebdc: mov r14, qword ptr [rbp - 0x80]
    r14 = v8299;

    // 0x140a0ec33: add edx, eax
    rdx = t41;

    // 0x140a0ec35: sub ecx, eax
    rcx = t55;

    // 0x140a0ec40: sub r8d, edx
    r8 = t56;

    // 0x140a0ec43: mov eax, r8d
    rax = t56;

    // 0x140a0ec4a: imul eax, r11d
    rax = t56;

    // 0x140a0ec4e: add edx, eax
    rdx = t57;

    // 0x140a0ec50: sub ecx, eax
    rcx = t58;

    // 0x140a0ec58: add edx, ecx
    rdx = t57;

    // 0x140a0ec61: add r8d, edx
    r8 = t57;

    // 0x140a0ec64: shr r9, 0x20
    r9 = t59;

    // 0x140a0ec6d: sub eax, r9d
    rax = t60;

    // 0x140a0ec70: imul eax, dword ptr [rbp - 8]
    rax = t60;

    // 0x140a0ec74: add eax, r9d
    rax = t61;

    // 0x140a0ec77: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v8414;

    // 0x140a0ec7e: shr rcx, 0x3a
    rcx = t62;

    // 0x140a0ec86: add r13b, cl
    r13 = t63;

    // 0x140a0ec89: mov edx, dword ptr [rbp - 0x68]
    rdx = t52;

    // 0x140a0ec8c: mov ecx, edx
    rcx = t52;

    // 0x140a0ec8e: shr ecx, 3
    rcx = t64;

    // 0x140a0ec94: mov r9, qword ptr [rbp - 0x148]
    r9 = v7780;

    // 0x140a0ec9b: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14210;

    // 0x140a0ecad: seta dl
    rdx = t65;

    // 0x140a0ecb7: mov r12, r9
    r12 = v15348;

    // 0x140a0ecc0: sete sil
    rsi = t66;

    // 0x140a0ecc4: and r10b, sil
    r10 = t67;

    // 0x140a0ecc7: or r10b, dl
    r10 = t68;

    // 0x140a0ecca: add r10b, r13b
    r10 = t69;

    // 0x140a0eccd: movzx edx, r10b
    rdx = t70;

    // 0x140a0ecd1: shl edx, 0x1a
    rdx = t71;

    // 0x140a0ecd4: sub ecx, eax
    rcx = t72;

    // 0x140a0ecd6: add ecx, edx
    rcx = t73;

    // 0x140a0ecdd: add eax, edx
    rax = t61;

    // 0x140a0ecdf: sub ecx, edx
    rcx = t73;

    // 0x140a0ece6: sub edx, eax
    rdx = t74;

    // 0x140a0ece8: mov esi, edx
    rsi = t74;

    // 0x140a0ecea: imul esi, r11d
    rsi = t74;

    // 0x140a0ecee: add eax, esi
    rax = t75;

    // 0x140a0ecf0: sub ecx, esi
    rcx = t76;

    // 0x140a0ecfc: add eax, ecx
    rax = t75;

    // 0x140a0ed04: add edx, eax
    rdx = t75;

    // 0x140a0ed0d: mov r9, qword ptr [rbp - 0x150]
    r9 = v8254;

    // 0x140a0ed14: mov r10, qword ptr [rbp - 0xe0]
    r10 = v8215;

    // 0x140a0ed2c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v13497;

    // 0x140a0ede0: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12795;

    // 0x140a0edea: mov rdx, qword ptr [rbp - 0x48]
    rdx = v13430;

    // 0x140a0edee: imul rdx, rax
    rdx = v15889;

    // 0x140a0edf6: mov rdi, rdx
    rdi = v15899;

    // 0x140a0edf9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v13834;

    // 0x140a0ee10: mov rdx, qword ptr [rbp - 0x88]
    rdx = v13971;

    // 0x140a0ee1b: sub rax, rdx
    rax = v15889;

    // 0x140a0ee2f: sub rcx, rdx
    rcx = v15919;

    // 0x140a0ee32: add rsi, rdx
    rsi = v15961;

    // 0x140a0ee41: sub rcx, rax
    rcx = v15969;

    // 0x140a0ee44: mov r10, qword ptr [rbp - 0x10]
    r10 = v14126;

    // 0x140a0ee4c: add rsi, rax
    rsi = v15977;

    // 0x140a0ee5c: add rax, rcx
    rax = v16016;

    // 0x140a0ee82: mov rdi, qword ptr [rbp - 0x110]
    rdi = v14276;

    // 0x140a0ee89: imul r8, rdi
    r8 = v16047;

    // 0x140a0eea0: sub r8, rdx
    r8 = v16057;

    // 0x140a0eeaf: sub r8, rsi
    r8 = v16069;

    // 0x140a0eebd: imul rdi, rcx
    rdi = v16043;

    // 0x140a0eec1: sub r8, rax
    r8 = v16083;

    // 0x140a0eece: add rdi, rdx
    rdi = v16127;

    // 0x140a0eed1: add rdi, rsi
    rdi = v16135;

    // 0x140a0eed4: add rdi, rax
    rdi = v16143;

    // 0x140a0eed7: add rdi, r8
    rdi = v16151;

    // 0x140a0eef2: pop rbp
    rbp = v8188;

    // 0x1426ba52a: mov rbp, rsp
    rbp = v16198;

    // 0x1426ba534: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1426ba540: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1426ba54f: mov r10, qword ptr [r12 + 0x1ac]
    r10 = v16024;

    // 0x1426ba5ad: add rax, rdi
    rax = t77;

    // 0x1426ba5b7: sub rcx, rax
    rcx = t78;

    // 0x1426ba5c4: add r13, rcx
    r13 = t79;

    // 0x1426ba5dd: mov rsi, rdx
    rsi = v16394;

    // 0x1426ba5f8: mov rdx, r9
    rdx = v16220;

    // 0x1426ba5fb: sub rdx, rax
    rdx = t80;

    // 0x1426ba5fe: add rdx, rcx
    rdx = t81;

    // 0x1426ba601: sub rdx, r13
    rdx = v16439;

    // 0x1426ba60e: add rcx, rdx
    rcx = t82;

    // 0x1426ba611: add r13, rax
    r13 = v16345;

    // 0x1426ba614: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v14637;

    // 0x1426ba624: add r13, rcx
    r13 = v16465;

    // 0x1426ba62c: mov r15, rdx
    r15 = v16473;

    // 0x1426ba655: mov r12, r8
    r12 = v16543;

    // 0x1426ba667: add r12, rax
    r12 = v16567;

    // 0x1426ba671: mov r10, r14
    r10 = v16590;

    // 0x1426ba678: add r10, r12
    r10 = v16582;

    // 0x1426ba6b9: mov r11, rsi
    r11 = v16620;

    // 0x1426ba708: add rdx, rax
    rdx = v16809;

    // 0x1426ba70f: mov rax, qword ptr [rbp - 0x38]
    rax = v16473;

    // 0x1426ba71e: add rax, r8
    rax = v16825;

    // 0x1426ba721: add rax, rdx
    rax = v16817;

    // 0x1426ba728: add r14, rax
    r14 = v16853;

    // 0x1426ba732: mov rax, rsi
    rax = v16620;

    // 0x1426ba74c: mov rdx, rsi
    rdx = v16620;

    // 0x1426ba7b0: mov rax, rcx
    rax = v17106;

    // 0x1426ba7b3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v16525;

    // 0x1426ba7dc: add rax, rcx
    rax = v17156;

    // 0x1426ba7e9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15394;

    // 0x1426ba7ed: imul rdx, qword ptr [rcx + 0x19c]
    rdx = t83;

    // 0x1426ba7fc: mov rdx, qword ptr [rcx]
    rdx = v15350;

    // 0x1426ba803: mov rdx, qword ptr [rcx + 8]
    rdx = v14341;

    // 0x1426ba813: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x1426ba81b: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x1426ba829: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x1426ba834: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x1426ba842: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1426ba850: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1426ba85e: mov edx, dword ptr [rcx + 0x198]
    rdx = t57;

    // 0x1426ba88a: mov r12, qword ptr [rbp - 0x10]
    r12 = v16246;

    // 0x1426ba891: mov r15, qword ptr [rbp - 0x50]
    r15 = v16220;

    // 0x1426ba89f: mov rax, r13
    rax = v17347;

    // 0x1426ba8b2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v16332;

    // 0x1426ba8bd: add rdi, rcx
    rdi = v17381;

    // 0x1426ba8cd: mov rcx, r13
    rcx = v17347;

    // 0x1426ba8e7: add rax, rdx
    rax = v17430;

    // 0x1426ba8f7: mov rcx, r13
    rcx = v17347;

    // 0x1426ba911: add r11, rdx
    r11 = v17479;

    // 0x1426ba921: mov rcx, r13
    rcx = v17347;

    // 0x1426ba93b: add r10, rdx
    r10 = v17528;

    // 0x1426ba94b: mov rcx, r13
    rcx = v17347;

    // 0x1426ba965: add r8, rdx
    r8 = v17577;

    // 0x1426ba97c: mov rcx, r13
    rcx = v17347;

    // 0x1426ba996: add r8, rdx
    r8 = v17637;

    // 0x1426ba9cb: mov r8, r9
    r8 = v17317;

    // 0x1426ba9d5: mov rcx, r8
    rcx = v17706;

    // 0x1426ba9dc: mov rbx, r8
    rbx = v17706;

    // 0x1426ba9e9: add r14, rdx
    r14 = v17735;

    // 0x1426ba9fa: mov r13, rbx
    r13 = v17769;

    // 0x1426baa07: mov r8, r9
    r8 = v17317;

    // 0x1426baa11: mov rcx, r8
    rcx = v17786;

    // 0x1426baa18: mov rsi, r8
    rsi = v17786;

    // 0x1426baa2c: mov r14, r9
    r14 = v17317;

    // 0x1426baa36: mov rcx, r14
    rcx = v17826;

    // 0x1426baa3d: mov r15, r14
    r15 = v17826;

    // 0x1426baa8b: mov r14, r9
    r14 = v17317;

    // 0x1426baa95: mov rcx, r14
    rcx = v17942;

    // 0x1426baa9c: mov r15, r14
    r15 = v17942;

    // 0x1426baad8: mov rcx, r9
    rcx = v18024;

    // 0x1426baadf: mov r14, r9
    r14 = v18024;

    // 0x1426bab3e: mov r8, rsi
    r8 = v18122;

    // 0x1426bab4b: mov rdi, rcx
    rdi = v18120;

    // 0x1426bab4e: mov r11, rcx
    r11 = v18120;

    // 0x1426bab51: xor rdi, rax
    rdi = v18126;

    // 0x1426bab58: mov rcx, rdi
    rcx = v18139;

    // 0x1426bab5f: mov rsi, rdi
    rsi = v18139;

    // 0x1426bab6c: mov r9, r8
    r9 = v18168;

    // 0x1426bab84: mov rdi, r11
    rdi = v18130;

    // 0x1426bab87: mov r14, r11
    r14 = v18130;

    // 0x1426bab8a: xor rdi, rax
    rdi = v18199;

    // 0x1426bab91: mov rcx, rdi
    rcx = v18212;

    // 0x1426bab98: mov r8, rdi
    r8 = v18212;

    // 0x1426babc6: sub rax, rdx
    rax = v18278;

    // 0x1426babc9: imul rax, rcx
    rax = v18280;

    // 0x1426babf4: mov r9, r11
    r9 = v18130;

    // 0x1426babf7: xor r9, r8
    r9 = v18328;

    // 0x1426babfe: mov rcx, r9
    rcx = v18339;

    // 0x1426bac05: mov r11, r9
    r11 = v18339;

    // 0x1426bac3e: mov r15, r14
    r15 = v18203;

    // 0x1426bac48: mov r11, r14
    r11 = v18203;

    // 0x1426bac4b: xor r11, r8
    r11 = v18422;

    // 0x1426bac52: mov rcx, r11
    rcx = v18446;

    // 0x1426bac59: mov r14, r11
    r14 = v18446;

    // 0x1426bac8d: mov r11, rcx
    r11 = v18524;

    // 0x1426bac9e: mov r8, r15
    r8 = v18424;

    // 0x1426baca1: xor r8, rdi
    r8 = v18544;

    // 0x1426baca8: mov rcx, r8
    rcx = v18555;

    // 0x1426bacaf: mov r9, r8
    r9 = v18555;

    // 0x1426bacca: add rax, rdx
    rax = v18288;

    // 0x1426baccd: mov rcx, r9
    rcx = v18595;

    // 0x1426bacee: mov r8, qword ptr [rbp - 0x30]
    r8 = v17200;

    // 0x1426bacf2: mov rdi, r8
    rdi = v18647;

    // 0x1426bacf5: xor rdi, rsi
    rdi = t84;

    // 0x1426bacf8: imul rdi, rsi
    rdi = t85;

    // 0x1426bacfc: mov rcx, rdi
    rcx = v18658;

    // 0x1426bacff: shr rcx, 0x3c
    rcx = t86;

    // 0x1426bad03: mov rdx, rdi
    rdx = v18658;

    // 0x1426bad06: shr rdx, 0x20
    rdx = t87;

    // 0x1426bad0a: shr rdx, cl
    rdx = t88;

    // 0x1426bad0d: add rbx, rax
    rbx = v18613;

    // 0x1426bad10: xor rdx, rdi
    rdx = t89;

    // 0x1426bad13: imul rdx, rsi
    rdx = t90;

    // 0x1426bad21: mov rsi, r8
    rsi = v18647;

    // 0x1426bad24: mov r11, r8
    r11 = v18647;

    // 0x1426bad27: xor rsi, rax
    rsi = t91;

    // 0x1426bad2a: imul rsi, rax
    rsi = t92;

    // 0x1426bad2e: mov rcx, rsi
    rcx = v18719;

    // 0x1426bad31: shr rcx, 0x3c
    rcx = t93;

    // 0x1426bad35: mov r8, rsi
    r8 = v18719;

    // 0x1426bad38: shr r8, 0x20
    r8 = t94;

    // 0x1426bad3c: shr r8, cl
    r8 = t95;

    // 0x1426bad3f: xor r8, rsi
    r8 = t96;

    // 0x1426bad42: imul r8, rax
    r8 = t97;

    // 0x1426bad6b: xor r8, rdx
    r8 = t98;

    // 0x1426bad7d: sete cl
    rcx = t99;

    // 0x1426bad80: mov edi, ecx
    rdi = t100;

    // 0x1426bad92: mov rsi, r11
    rsi = v18710;

    // 0x1426bad95: mov r15, r11
    r15 = v18710;

    // 0x1426bad98: xor rsi, rax
    rsi = t101;

    // 0x1426bad9b: imul rsi, rax
    rsi = t102;

    // 0x1426bad9f: mov rcx, rsi
    rcx = v18846;

    // 0x1426bada2: shr rcx, 0x3c
    rcx = t103;

    // 0x1426bada6: mov r8, rsi
    r8 = v18846;

    // 0x1426bada9: shr r8, 0x20
    r8 = t104;

    // 0x1426badad: shr r8, cl
    r8 = t105;

    // 0x1426badb0: xor r8, rsi
    r8 = t106;

    // 0x1426badb3: imul r8, rax
    r8 = t107;

    // 0x1426badb7: xor r8, rdx
    r8 = t108;

    // 0x1426badc9: sete cl
    rcx = t109;

    // 0x1426badcc: mov r11d, ecx
    r11 = t110;

    // 0x1426baddf: mov rsi, r15
    rsi = v18837;

    // 0x1426bade2: xor rsi, rax
    rsi = t111;

    // 0x1426bade5: imul rsi, rax
    rsi = t112;

    // 0x1426bade9: mov rcx, rsi
    rcx = v18933;

    // 0x1426badec: shr rcx, 0x3c
    rcx = t113;

    // 0x1426badf0: mov r8, rsi
    r8 = v18933;

    // 0x1426badf3: shr r8, 0x20
    r8 = t114;

    // 0x1426badf7: shr r8, cl
    r8 = t115;

    // 0x1426badfa: xor r8, rsi
    r8 = t116;

    // 0x1426badfd: imul r8, rax
    r8 = t117;

    // 0x1426bae01: xor r8, rdx
    r8 = t118;

    // 0x1426bae16: sete cl
    rcx = t119;

    // 0x1426bae1f: mov eax, r11d
    rax = t110;

    // 0x1426bae22: and al, dil
    rax = t120;

    // 0x1426bae28: movzx eax, al
    rax = t121;

    // 0x1426bae2d: mov r8, rcx
    r8 = v19021;

    // 0x1426bae41: mov rsi, r15
    rsi = v18837;

    // 0x1426bae44: xor rsi, rax
    rsi = t122;

    // 0x1426bae47: imul rsi, rax
    rsi = t123;

    // 0x1426bae4b: mov rcx, rsi
    rcx = v19052;

    // 0x1426bae4e: shr rcx, 0x3c
    rcx = t124;

    // 0x1426bae52: mov rdi, rsi
    rdi = v19052;

    // 0x1426bae55: shr rdi, 0x20
    rdi = t125;

    // 0x1426bae59: shr rdi, cl
    rdi = t126;

    // 0x1426bae5c: xor rdi, rsi
    rdi = t127;

    // 0x1426bae5f: imul rdi, rax
    rdi = t128;

    // 0x1426bae63: xor rdi, rdx
    rdi = t129;

    // 0x1426bae6d: mov rax, rdi
    rax = v19092;

    // 0x1426bae70: sub rax, rbx
    rax = t130;

    // 0x1426bae73: sub rax, r9
    rax = v19112;

    // 0x1426bae80: add rdx, rax
    rdx = t131;

    // 0x1426bae8d: mov r13, qword ptr [rbp - 0x18]
    r13 = v17226;

    // 0x1426bae91: mov rax, r13
    rax = v19140;

    // 0x1426bae94: xor rax, rsi
    rax = t132;

    // 0x1426bae97: imul rax, rsi
    rax = t133;

    // 0x1426bae9b: mov rcx, rax
    rcx = v19151;

    // 0x1426bae9e: shr rcx, 0x3c
    rcx = t134;

    // 0x1426baea2: mov r14, rax
    r14 = v19151;

    // 0x1426baea5: shr r14, 0x20
    r14 = t135;

    // 0x1426baea9: shr r14, cl
    r14 = t136;

    // 0x1426baeac: xor r14, rax
    r14 = t137;

    // 0x1426baeb9: mov r12, r13
    r12 = v19140;

    // 0x1426baebc: xor r12, r15
    r12 = t138;

    // 0x1426baebf: imul r12, r15
    r12 = t139;

    // 0x1426baec3: mov rcx, r12
    rcx = v19198;

    // 0x1426baec6: shr rcx, 0x3c
    rcx = t140;

    // 0x1426baeca: mov rax, r12
    rax = v19198;

    // 0x1426baecd: shr rax, 0x20
    rax = t141;

    // 0x1426baed1: shr rax, cl
    rax = t142;

    // 0x1426baed4: imul r14, rsi
    r14 = t143;

    // 0x1426baed8: xor rax, r12
    rax = t144;

    // 0x1426baedb: imul rax, r15
    rax = t145;

    // 0x1426baee3: mov r11, qword ptr [rbp - 0xc0]
    r11 = v16394;

    // 0x1426baef4: add rdi, rbx
    rdi = v18687;

    // 0x1426baf12: xor r14, rax
    r14 = t146;

    // 0x1426baf30: mov r15, r13
    r15 = v19140;

    // 0x1426baf33: xor r15, r14
    r15 = t147;

    // 0x1426baf36: imul r15, r14
    r15 = t148;

    // 0x1426baf3a: mov rcx, r15
    rcx = v19326;

    // 0x1426baf3d: shr rcx, 0x3c
    rcx = t149;

    // 0x1426baf41: mov r12, r15
    r12 = v19326;

    // 0x1426baf44: shr r12, 0x20
    r12 = t150;

    // 0x1426baf48: shr r12, cl
    r12 = t151;

    // 0x1426baf4b: xor r12, r15
    r12 = t152;

    // 0x1426baf4e: imul r12, r14
    r12 = t153;

    // 0x1426baf52: xor r12, rax
    r12 = t154;

    // 0x1426baf62: sete r8b
    r8 = t155;

    // 0x1426baf74: mov r15, r13
    r15 = v19140;

    // 0x1426baf77: xor r15, r14
    r15 = t156;

    // 0x1426baf7a: imul r15, r14
    r15 = t157;

    // 0x1426baf7e: mov rcx, r15
    rcx = v19400;

    // 0x1426baf81: shr rcx, 0x3c
    rcx = t158;

    // 0x1426baf85: mov r12, r15
    r12 = v19400;

    // 0x1426baf88: shr r12, 0x20
    r12 = t159;

    // 0x1426baf8c: shr r12, cl
    r12 = t160;

    // 0x1426baf8f: xor r12, r15
    r12 = t161;

    // 0x1426baf92: imul r12, r14
    r12 = t162;

    // 0x1426baf96: xor r12, rax
    r12 = t163;

    // 0x1426bafb8: sete r15b
    r15 = t164;

    // 0x1426bafca: xor r13, r10
    r13 = t165;

    // 0x1426bafcd: imul r13, r10
    r13 = t166;

    // 0x1426bafd1: mov rcx, r13
    rcx = v19487;

    // 0x1426bafd4: shr rcx, 0x3c
    rcx = t167;

    // 0x1426bafd8: mov r12, r13
    r12 = v19487;

    // 0x1426bafdb: shr r12, 0x20
    r12 = t168;

    // 0x1426bafdf: shr r12, cl
    r12 = t169;

    // 0x1426bafe2: xor r12, r13
    r12 = t170;

    // 0x1426bafe5: imul r12, r10
    r12 = t171;

    // 0x1426bafe9: xor r12, rax
    r12 = t172;

    // 0x1426baff3: mov rax, r12
    rax = v19527;

    // 0x1426baff6: sub rax, rbx
    rax = t173;

    // 0x1426baff9: sub rax, r9
    rax = v19547;

    // 0x1426baffc: sub rax, rdx
    rax = v19555;

    // 0x1426bafff: sub rax, rsi
    rax = v19563;

    // 0x1426bb00c: add rcx, rax
    rcx = t174;

    // 0x1426bb013: add rdi, rsi
    rdi = v19589;

    // 0x1426bb016: and r8b, byte ptr [rbp - 0x50]
    r8 = t175;

    // 0x1426bb01a: and r8b, r15b
    r8 = t176;

    // 0x1426bb01d: movzx eax, r8b
    rax = t177;

    // 0x1426bb028: mov rsi, rax
    rsi = v19623;

    // 0x1426bb03f: add rdi, rcx
    rdi = v19649;

    // 0x1426bb049: mov rcx, qword ptr [rbp - 0x80]
    rcx = v16921;

    // 0x1426bb051: mov rax, qword ptr [rbp - 0x90]
    rax = v16620;

    // 0x1426bb058: mov rdx, qword ptr [rbp - 0x30]
    rdx = v17200;

    // 0x1426bb05c: sub rax, rdx
    rax = t178;

    // 0x1426bb05f: add rax, rcx
    rax = v19689;

    // 0x1426bb062: mov r11, qword ptr [rbp - 0xd8]
    r11 = v19277;

    // 0x1426bb069: or rsi, r11
    rsi = v19705;

    // 0x1426bb077: add rax, rdx
    rax = v19687;

    // 0x1426bb07a: mov rcx, rax
    rcx = v19729;

    // 0x1426bb07d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v18402;

    // 0x1426bb08b: mov r15, qword ptr [rbp - 0x78]
    r15 = v17213;

    // 0x1426bb08f: sub r15, qword ptr [rbp - 0x48]
    r15 = v19748;

    // 0x1426bb093: mov rax, qword ptr [rbp - 0x10]
    rax = v16246;

    // 0x1426bb09b: mov r13b, byte ptr [rbp - 0xa0]
    r13 = t179;

    // 0x1426bb0b6: mov rsi, qword ptr [rbp - 0x138]
    rsi = v17585;

    // 0x1426bb0cf: mov rsi, qword ptr [rbp - 0x130]
    rsi = v17645;

    // 0x1426bb0e8: mov rsi, qword ptr [rbp - 0x128]
    rsi = v17743;

    // 0x1426bb0f7: mov r9, qword ptr [rbp - 0x70]
    r9 = v15394;

    // 0x1426bb106: mov r8, qword ptr [rbp - 0xe8]
    r8 = v19021;

    // 0x1426bb10d: or r8, qword ptr [rbp - 0xf0]
    r8 = v18780;

    // 0x1426bb114: mov r14, qword ptr [rbp - 0x98]
    r14 = v17172;

    // 0x1426bb11b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v17304;

    // 0x1426bb122: sub r14, rcx
    r14 = t180;

    // 0x1426bb125: mov r10, qword ptr [rbp - 0x28]
    r10 = v18168;

    // 0x1426bb12d: add r14, rcx
    r14 = v19868;

    // 0x1426bb130: mov r12, qword ptr [rbp - 0x110]
    r12 = v18260;

    // 0x1426bb137: or r12, qword ptr [rbp - 0x40]
    r12 = v19892;

    // 0x1426bb145: mov rdx, qword ptr [rbp - 0x38]
    rdx = v16473;

    // 0x1426bb14d: sub rsi, r14
    rsi = t181;

    // 0x1426bb150: imul rsi, r12
    rsi = v19909;

    // 0x1426bb16c: add rax, rcx
    rax = v19927;

    // 0x1426bb16f: imul rax, r12
    rax = v19929;

    // 0x1426bb180: sub rdx, r14
    rdx = t181;

    // 0x1426bb183: sub rdx, rsi
    rdx = t182;

    // 0x1426bb1ac: or r8, r11
    r8 = v19705;

    // 0x1426bb1af: or r8, qword ptr [rbp - 0xe0]
    r8 = v19623;

    // 0x1426bb1ba: or r8, rax
    r8 = v20044;

    // 0x1426bb1bd: mov rax, r15
    rax = v19750;

    // 0x1426bb1c4: add rax, qword ptr [rbp - 0x48]
    rax = v19459;

    // 0x1426bb1c8: mov rdi, r9
    rdi = v19831;

    // 0x1426bb1cf: mov rax, qword ptr [rbp - 0x18]
    rax = v17226;

    // 0x1426bb1d3: mov r13, qword ptr [rbp - 0x78]
    r13 = v19784;

    // 0x1426bb1d7: sub rax, r13
    rax = v20080;

    // 0x1426bb1de: add rax, r13
    rax = v20082;

    // 0x1426bb1e5: mov rax, qword ptr [rbp - 0x170]
    rax = v17239;

    // 0x1426bb1ec: mov r9, qword ptr [rbp - 0x150]
    r9 = v18203;

    // 0x1426bb1f3: sub rax, r9
    rax = v20115;

    // 0x1426bb1fa: add rax, r9
    rax = v20117;

    // 0x1426bb204: mov r9, qword ptr [rbp - 0xb0]
    r9 = v17106;

    // 0x1426bb20b: sub r9, r14
    r9 = t183;

    // 0x1426bb20e: lea rax, [r14 + rsi]
    rax = t184;

    // 0x1426bb212: sub r9, rsi
    r9 = t185;

    // 0x1426bb215: add rax, rdx
    rax = v20160;

    // 0x1426bb218: sub r9, rdx
    r9 = v20162;

    // 0x1426bb223: add r9, rax
    r9 = v20170;

    // 0x1426bb22d: mov rax, qword ptr [rbp - 0x178]
    rax = v17265;

    // 0x1426bb234: mov r13, qword ptr [rbp - 0x80]
    r13 = v19801;

    // 0x1426bb238: sub rax, r13
    rax = v20209;

    // 0x1426bb23f: add rax, r13
    rax = v20211;

    // 0x1426bb249: mov rax, qword ptr [rbp - 0x180]
    rax = v17278;

    // 0x1426bb250: mov rcx, qword ptr [rbp - 0x158]
    rcx = v18090;

    // 0x1426bb257: sub rax, rcx
    rax = v20244;

    // 0x1426bb25e: add rax, rcx
    rax = v20246;

    // 0x1426bb268: mov rax, qword ptr [rbp - 0xa8]
    rax = v17291;

    // 0x1426bb26f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v18105;

    // 0x1426bb276: sub rax, rcx
    rax = v20279;

    // 0x1426bb27d: add rax, rcx
    rax = v20281;

    // 0x1426bb291: add rcx, qword ptr [rbp - 0xb8]
    rcx = t186;

    // 0x1426bb2a2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16246;

    // 0x1426bb2a9: add rcx, rax
    rcx = t187;

    // 0x1426bb2b0: mov rax, qword ptr [rbp - 0x68]
    rax = v17252;

    // 0x1426bb2b4: mov r8, qword ptr [rbp - 0x20]
    r8 = v17187;

    // 0x1426bb342: mov rdx, qword ptr [rbp - 0x40]
    rdx = v18524;

    // 0x1426bb36f: mov r8d, dword ptr [rbp - 0xc8]
    r8 = t188;

    // 0x1426bb376: and r8d, dword ptr [rbp - 0xc4]
    r8 = t189;

    // 0x1426bb382: mov edi, dword ptr [rbp - 0xcc]
    rdi = t190;

    // 0x1426bb3a7: add r8, qword ptr [rbp - 0x140]
    r8 = t191;

    // 0x1426bb3b9: mov rsi, r14
    rsi = v20358;

    // 0x1426bb409: mov r9d, r8d
    r9 = t192;

    // 0x1426bb40c: sub r9d, r14d
    r9 = t193;

    // 0x1426bb40f: sub r9d, edx
    r9 = t194;

    // 0x1426bb412: sub r9d, r15d
    r9 = t194;

    // 0x1426bb43a: shr r8, 0x20
    r8 = t195;

    // 0x1426bb43e: sub r8d, r11d
    r8 = t196;

    // 0x1426bb441: sub r8d, r12d
    r8 = t197;

    // 0x1426bb444: sub r8d, r10d
    r8 = t197;

    // 0x1426bb461: mov al, byte ptr [rbp - 1]
    rax = t198;

    // 0x1426bb464: and al, byte ptr [rbp - 2]
    rax = t199;

    // 0x1426bb467: and al, byte ptr [rbp - 0x50]
    rax = t200;

    // 0x1426bb46a: movzx eax, al
    rax = t201;

    // 0x1426bb487: add rdx, qword ptr [rbp - 0x118]
    rdx = t202;

    // 0x1426bb493: mov rax, qword ptr [rbp - 0x38]
    rax = v20335;

    // 0x1426bb497: sub ecx, eax
    rcx = t203;

    // 0x1426bb49d: add ecx, eax
    rcx = t204;

    // 0x1426bb49f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v19818;

    // 0x1426bb4a3: sub edi, ecx
    rdi = t205;

    // 0x1426bb4a5: imul edi, esi
    rdi = t205;

    // 0x1426bb4aa: sub esi, ecx
    rsi = t206;

    // 0x1426bb4ac: mov eax, edx
    rax = t207;

    // 0x1426bb4ae: sub eax, ecx
    rax = t208;

    // 0x1426bb4b0: add ecx, edi
    rcx = t209;

    // 0x1426bb4b2: sub esi, edi
    rsi = t210;

    // 0x1426bb4b4: sub eax, edi
    rax = t211;

    // 0x1426bb4bc: add ecx, esi
    rcx = t209;

    // 0x1426bb4be: sub eax, esi
    rax = t211;

    // 0x1426bb4c4: add eax, ecx
    rax = t209;

    // 0x1426bb4c6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15394;

    // 0x1426bb4d0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v20335;

    // 0x1426bb4d4: shr rsi, 0x20
    rsi = t212;

    // 0x1426bb4dd: sub eax, esi
    rax = t213;

    // 0x1426bb4e3: add eax, esi
    rax = t214;

    // 0x1426bb4e5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v19818;

    // 0x1426bb4ed: sub ecx, eax
    rcx = t215;

    // 0x1426bb4ef: imul ecx, dword ptr [rbp - 0xa8]
    rcx = t215;

    // 0x1426bb4fa: sub ebx, eax
    rbx = t216;

    // 0x1426bb4fc: sub ebx, ecx
    rbx = t217;

    // 0x1426bb501: shr rdx, 0x20
    rdx = t218;

    // 0x1426bb505: sub edx, eax
    rdx = t219;

    // 0x1426bb507: add eax, ecx
    rax = t220;

    // 0x1426bb509: sub edx, ecx
    rdx = t221;

    // 0x1426bb50b: add eax, ebx
    rax = t220;

    // 0x1426bb50d: sub edx, ebx
    rdx = t221;

    // 0x1426bb513: add edx, eax
    rdx = t220;

    // 0x1426bb515: mov rcx, qword ptr [rbp - 0x70]
    rcx = v15394;

    // 0x1426bb51f: mov rax, qword ptr [rbp - 0x58]
    rax = v20737;

    // 0x1426bb544: mov rax, qword ptr [rbp - 0x60]
    rax = v20441;

    // 0x1426bb548: mov rdx, qword ptr [rbp - 0x20]
    rdx = v20505;

    // 0x1426bb564: mov rax, qword ptr [rbp - 0x18]
    rax = v20484;

    // 0x1426bb572: mov r12, rcx
    r12 = v21257;

    // 0x1426bb58b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v19986;

    // 0x1426bb592: mov rdi, qword ptr [rbp - 0x88]
    rdi = v20015;

    // 0x1426bb599: sub rcx, rdi
    rcx = v21398;

    // 0x1426bb5b1: sub rcx, rax
    rcx = v21402;

    // 0x1426bb5b4: mov rsi, rcx
    rsi = v21424;

    // 0x1426bb5cc: add rdx, qword ptr [rbp - 0x68]
    rdx = v17252;

    // 0x1426bb5d7: add rdx, rdi
    rdx = v21456;

    // 0x1426bb5da: add rdx, rax
    rdx = v21464;

    // 0x1426bb5dd: add rdx, rcx
    rdx = v21472;

    // 0x1426bb5fb: pop rbp
    rbp = v16193;

    // 0x14038d65a: mov rsp, r12
    rsp = v21382;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t222;
    zmm0 = t223;
    zmm0 = t224;
    zmm0 = t225;
    zmm0 = t226;
    zmm0 = t227;
    zmm0 = t228;

    // 0x14038d691: mov r12, rsp
    r12 = v22323;

    // 0x1400d2a6f: mov rbp, rsp
    rbp = v22415;

    // 0x1400d2a72: sub rsp, 0x30
    rsp = 0x7fff001ff100;

    // 0x1400d2a7e: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v20190;

    // 0x1400d2a86: mov r8, qword ptr [r12 + 0x1a0]
    r8 = v22376;

    // 0x1400d2ab2: mov rdi, rsi
    rdi = v22474;

    // 0x1400d2ad9: mov r10, rcx
    r10 = v22507;

    // 0x1400d2adc: mov eax, edx
    rax = t229;

    // 0x1400d2ade: mov r9, rdx
    r9 = v22439;

    // 0x1400d2af1: imul rsi, rax
    rsi = t230;

    // 0x1400d2b02: shl rsi, cl
    rsi = t231;

    // 0x1400d2b0d: mov rbx, rdi
    rbx = v22476;

    // 0x1400d2b10: mov rdi, rax
    rdi = v22518;

    // 0x1400d2b13: mov rax, r9
    rax = v22520;

    // 0x1400d2b16: shr rax, cl
    rax = t232;

    // 0x1400d2b19: imul rax, rdx
    rax = t233;

    // 0x1400d2b1d: shl rax, cl
    rax = t234;

    // 0x1400d2b20: imul rdi, rdx
    rdi = t235;

    // 0x1400d2b24: add rsi, rdi
    rsi = t236;

    // 0x1400d2b27: add rax, rsi
    rax = t237;

    // 0x1400d2b34: mov rdx, rax
    rdx = v22627;

    // 0x1400d2b37: and rdx, rsi
    rdx = t238;

    // 0x1400d2b44: mov rdi, rax
    rdi = v22627;

    // 0x1400d2b47: and rdi, rcx
    rdi = t239;

    // 0x1400d2b4a: add rdi, rdi
    rdi = t240;

    // 0x1400d2b4d: add rcx, rax
    rcx = t241;

    // 0x1400d2b50: mov r11, rcx
    r11 = v22665;

    // 0x1400d2b53: and r11, rsi
    r11 = t242;

    // 0x1400d2b56: sub rcx, rdi
    rcx = t243;

    // 0x1400d2b59: mov r9, rax
    r9 = v22627;

    // 0x1400d2b5c: shr r9, 0x29
    r9 = t244;

    // 0x1400d2b60: shr rax, 0x28
    rax = t245;

    // 0x1400d2b64: and eax, 0x57ffbe
    rax = t246;

    // 0x1400d2b69: and rcx, rsi
    rcx = t247;

    // 0x1400d2b71: seta sil
    rsi = t248;

    // 0x1400d2b75: or esi, eax
    rsi = t249;

    // 0x1400d2b77: mov r10, qword ptr [r12 + 0xf8]
    r10 = v2053;

    // 0x1400d2b82: adc r9d, 0
    r9 = t250;

    // 0x1400d2b86: sub r9d, esi
    r9 = t251;

    // 0x1400d2b89: add r9d, 0x6bffdf
    r9 = t252;

    // 0x1400d2b90: shl r9, 0x29
    r9 = t253;

    // 0x1400d2b94: or r9, rcx
    r9 = t254;

    // 0x1400d2ba1: mov rdx, r10
    rdx = v22746;

    // 0x1400d2ba4: xor rdx, rax
    rdx = t255;

    // 0x1400d2ba7: imul rdx, rax
    rdx = t256;

    // 0x1400d2bab: mov rcx, rdx
    rcx = v22808;

    // 0x1400d2bae: shr rcx, 0x3c
    rcx = t257;

    // 0x1400d2bb2: mov r11, rdx
    r11 = v22808;

    // 0x1400d2bb5: shr r11, 0x20
    r11 = t258;

    // 0x1400d2bb9: shr r11, cl
    r11 = t259;

    // 0x1400d2bc6: mov rdi, r10
    rdi = v22746;

    // 0x1400d2bc9: xor rdi, rsi
    rdi = t260;

    // 0x1400d2bcc: imul rdi, rsi
    rdi = t261;

    // 0x1400d2bd0: mov rcx, rdi
    rcx = v22848;

    // 0x1400d2bd3: shr rcx, 0x3c
    rcx = t262;

    // 0x1400d2bd7: mov r15, rdi
    r15 = v22848;

    // 0x1400d2bda: shr r15, 0x20
    r15 = t263;

    // 0x1400d2bde: shr r15, cl
    r15 = t264;

    // 0x1400d2be1: xor r11, rdx
    r11 = t265;

    // 0x1400d2be4: imul r11, rax
    r11 = t266;

    // 0x1400d2be8: xor r15, rdi
    r15 = t267;

    // 0x1400d2beb: imul r15, rsi
    r15 = t268;

    // 0x1400d2bef: xor r15, r11
    r15 = t269;

    // 0x1400d2bfc: add r14, r15
    r14 = t270;

    // 0x1400d2c09: mov rdx, r10
    rdx = v22746;

    // 0x1400d2c0c: xor rdx, rax
    rdx = t271;

    // 0x1400d2c0f: imul rdx, rax
    rdx = t272;

    // 0x1400d2c13: mov rcx, rdx
    rcx = v22927;

    // 0x1400d2c16: shr rcx, 0x3c
    rcx = t273;

    // 0x1400d2c1a: mov rsi, rdx
    rsi = v22927;

    // 0x1400d2c1d: shr rsi, 0x20
    rsi = t274;

    // 0x1400d2c21: shr rsi, cl
    rsi = t275;

    // 0x1400d2c24: xor rsi, rdx
    rsi = t276;

    // 0x1400d2c27: imul rsi, rax
    rsi = t277;

    // 0x1400d2c2b: xor rsi, r11
    rsi = t278;

    // 0x1400d2c38: xor rax, rsi
    rax = t279;

    // 0x1400d2c45: mov rsi, r10
    rsi = v22746;

    // 0x1400d2c48: xor rsi, rdx
    rsi = t280;

    // 0x1400d2c4b: imul rsi, rdx
    rsi = t281;

    // 0x1400d2c4f: mov rcx, rsi
    rcx = v22994;

    // 0x1400d2c52: shr rcx, 0x3c
    rcx = t282;

    // 0x1400d2c56: mov rdi, rsi
    rdi = v22994;

    // 0x1400d2c59: shr rdi, 0x20
    rdi = t283;

    // 0x1400d2c5d: shr rdi, cl
    rdi = t284;

    // 0x1400d2c60: xor rdi, rsi
    rdi = t285;

    // 0x1400d2c63: imul rdi, rdx
    rdi = t286;

    // 0x1400d2c67: xor rdi, r11
    rdi = t287;

    // 0x1400d2c74: xor rcx, rdi
    rcx = t288;

    // 0x1400d2c79: or rcx, rax
    rcx = t289;

    // 0x1400d2c7c: sete dl
    rdx = t290;

    // 0x1400d2c89: xor r10, rax
    r10 = t291;

    // 0x1400d2c8c: imul r10, rax
    r10 = t292;

    // 0x1400d2c90: mov rcx, r10
    rcx = v23075;

    // 0x1400d2c93: shr rcx, 0x3c
    rcx = t293;

    // 0x1400d2c97: mov rsi, r10
    rsi = v23075;

    // 0x1400d2c9a: shr rsi, 0x20
    rsi = t294;

    // 0x1400d2c9e: shr rsi, cl
    rsi = t295;

    // 0x1400d2ca1: xor rsi, r10
    rsi = t296;

    // 0x1400d2ca4: imul rsi, rax
    rsi = t297;

    // 0x1400d2ca8: xor rsi, r11
    rsi = t298;

    // 0x1400d2cc3: sete r10b
    r10 = t299;

    // 0x1400d2cc7: and r10d, edx
    r10 = t300;

    // 0x1400d2cd4: mov rsi, rax
    rsi = v23139;

    // 0x1400d2cd7: xor rsi, rdx
    rsi = v23151;

    // 0x1400d2cde: mov rcx, rsi
    rcx = v23162;

    // 0x1400d2ce5: mov r15, rsi
    r15 = v23162;

    // 0x1400d2cec: shr r15, cl
    r15 = v23177;

    // 0x1400d2cef: imul r10, r14
    r10 = t301;

    // 0x1400d2d04: mov rsi, rax
    rsi = v23139;

    // 0x1400d2d07: xor rsi, rdx
    rsi = v23206;

    // 0x1400d2d0e: mov rcx, rsi
    rcx = v23217;

    // 0x1400d2d15: mov rdi, rsi
    rdi = v23217;

    // 0x1400d2d40: mov rdi, rax
    rdi = v23139;

    // 0x1400d2d43: xor rdi, rdx
    rdi = v23273;

    // 0x1400d2d4a: mov rcx, rdi
    rcx = v23284;

    // 0x1400d2d51: mov r11, rdi
    r11 = v23284;

    // 0x1400d2d75: and r14d, ebx
    r14 = 0x0;

    // 0x1400d2d82: sub rdx, r10
    rdx = t302;

    // 0x1400d2d9a: mov r13, rax
    r13 = v23139;

    // 0x1400d2d9d: xor r13, rdi
    r13 = v23372;

    // 0x1400d2da4: mov rcx, r13
    rcx = v23383;

    // 0x1400d2dab: mov r11, r13
    r11 = v23383;

    // 0x1400d2de4: xor rax, rsi
    rax = v23467;

    // 0x1400d2deb: mov rcx, rax
    rcx = v23476;

    // 0x1400d2df2: mov r11, rax
    r11 = v23476;

    // 0x1400d2e06: sub r11, r10
    r11 = t303;

    // 0x1400d2e09: add r10, qword ptr [r12]
    r10 = t304;

    // 0x1400d2e0d: mov rax, qword ptr [r12 + 8]
    rax = v19737;

    // 0x1400d2e12: mov rdi, qword ptr [r12 + 0x100]
    rdi = 0x0;

    // 0x1400d2e1a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1400d2e22: mov r15, qword ptr [r12 + 0x198]
    r15 = t305;

    // 0x1400d2e36: mov r8, qword ptr [rbp - 0x20]
    r8 = v22576;

    // 0x1400d2e45: sub r11, rdx
    r11 = v23523;

    // 0x1400d2e52: add rbx, r11
    rbx = t306;

    // 0x1400d2e55: add r10, rdx
    r10 = v23531;

    // 0x1400d2e62: add rdx, r10
    rdx = t307;

    // 0x1400d2e65: imul rbx, r13
    rbx = 0x0;

    // 0x1400d2e69: add rdx, rbx
    rdx = v23601;

    // 0x1400d2e6c: add rsi, rdx
    rsi = t308;

    // 0x1400d2e73: mov rdx, qword ptr [rbp - 0x18]
    rdx = v22441;

    // 0x1400d2e7c: sub rax, rdi
    rax = v23539;

    // 0x1400d2e85: or rdx, r13
    rdx = v23661;

    // 0x1400d2e88: imul rax, rdx
    rax = v23651;

    // 0x1400d2e8c: add rax, rdi
    rax = v23675;

    // 0x1400d2e94: mov rax, qword ptr [rbp - 0x28]
    rax = v22439;

    // 0x1400d2e98: sub rax, r9
    rax = t309;

    // 0x1400d2e9b: imul rax, rdx
    rax = v23700;

    // 0x1400d2e9f: add rax, r9
    rax = t310;

    // 0x1400d2eaa: or r13, r14
    r13 = v23342;

    // 0x1403e3b8e: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1403e3b93;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t311;
    *(uint8_t*)0x7fff001fee4e = t312;
    *(uint8_t*)0x7fff001fee4d = t313;
    *(uint8_t*)0x7fff001fee4c = t314;
    *(uint8_t*)0x7fff001fee4b = t315;
    *(uint8_t*)0x7fff001fee4a = t316;
    *(uint8_t*)0x7fff001fee49 = t317;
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
    *(uint8_t*)0x7fff001fee77 = t318;
    *(uint8_t*)0x7fff001fee76 = t319;
    *(uint8_t*)0x7fff001fee75 = t320;
    *(uint8_t*)0x7fff001fee74 = t321;
    *(uint8_t*)0x7fff001fee73 = t322;
    *(uint8_t*)0x7fff001fee72 = t323;
    *(uint8_t*)0x7fff001fee71 = t324;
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
    *(uint8_t*)0x7fff001fee97 = t325;
    *(uint8_t*)0x7fff001fee96 = t326;
    *(uint8_t*)0x7fff001fee95 = t327;
    *(uint8_t*)0x7fff001fee94 = t328;
    *(uint8_t*)0x7fff001fee93 = t329;
    *(uint8_t*)0x7fff001fee92 = t330;
    *(uint8_t*)0x7fff001fee91 = t331;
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
    *(uint8_t*)0x7fff001feecf = t332;
    *(uint8_t*)0x7fff001feece = t333;
    *(uint8_t*)0x7fff001feecd = t334;
    *(uint8_t*)0x7fff001feecc = t335;
    *(uint8_t*)0x7fff001feecb = t336;
    *(uint8_t*)0x7fff001feeca = t337;
    *(uint8_t*)0x7fff001feec9 = t338;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t339;
    *(uint8_t*)0x7fff001fee26 = t340;
    *(uint8_t*)0x7fff001fee25 = t341;
    *(uint8_t*)0x7fff001fee24 = t342;
    *(uint8_t*)0x7fff001fee23 = t343;
    *(uint8_t*)0x7fff001fee22 = t344;
    *(uint8_t*)0x7fff001fee21 = t345;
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
    *(uint8_t*)0x7fff001fef2f = t346;
    *(uint8_t*)0x7fff001fef2e = t347;
    *(uint8_t*)0x7fff001fef2d = t348;
    *(uint8_t*)0x7fff001fef2c = t349;
    *(uint8_t*)0x7fff001fef2b = t350;
    *(uint8_t*)0x7fff001fef2a = t351;
    *(uint8_t*)0x7fff001fef29 = t352;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t353;
    *(uint8_t*)0x7fff001fef3e = t354;
    *(uint8_t*)0x7fff001fef3d = t355;
    *(uint8_t*)0x7fff001fef3c = t356;
    *(uint8_t*)0x7fff001fef3b = t357;
    *(uint8_t*)0x7fff001fef3a = t358;
    *(uint8_t*)0x7fff001fef39 = t359;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t360;
    *(uint8_t*)0x7fff001fef46 = t361;
    *(uint8_t*)0x7fff001fef45 = t362;
    *(uint8_t*)0x7fff001fef44 = t363;
    *(uint8_t*)0x7fff001fef43 = t364;
    *(uint8_t*)0x7fff001fef42 = t365;
    *(uint8_t*)0x7fff001fef41 = t366;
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
    *(uint8_t*)0x7fff001fef67 = t367;
    *(uint8_t*)0x7fff001fef66 = t368;
    *(uint8_t*)0x7fff001fef65 = t369;
    *(uint8_t*)0x7fff001fef64 = t370;
    *(uint8_t*)0x7fff001fef63 = t371;
    *(uint8_t*)0x7fff001fef62 = t372;
    *(uint8_t*)0x7fff001fef61 = t373;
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
    *(uint8_t*)0x7fff001fef97 = t374;
    *(uint8_t*)0x7fff001fef96 = t375;
    *(uint8_t*)0x7fff001fef95 = t376;
    *(uint8_t*)0x7fff001fef94 = t377;
    *(uint8_t*)0x7fff001fef93 = t378;
    *(uint8_t*)0x7fff001fef92 = t379;
    *(uint8_t*)0x7fff001fef91 = t380;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t381;
    *(uint8_t*)0x7fff001fef9e = t382;
    *(uint8_t*)0x7fff001fef9d = t383;
    *(uint8_t*)0x7fff001fef9c = t384;
    *(uint8_t*)0x7fff001fef9b = t385;
    *(uint8_t*)0x7fff001fef9a = t386;
    *(uint8_t*)0x7fff001fef99 = t387;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t388;
    *(uint8_t*)0x7fff001fefb6 = t389;
    *(uint8_t*)0x7fff001fefb5 = t390;
    *(uint8_t*)0x7fff001fefb4 = t391;
    *(uint8_t*)0x7fff001fefb3 = t392;
    *(uint8_t*)0x7fff001fefb2 = t393;
    *(uint8_t*)0x7fff001fefb1 = t394;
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

    // 0x1403e3b9d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14257127c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142571296: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x1425712a8: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x1425712bd: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x14168dba4: push rbp
    *(uint8_t*)0x7fff001fee37 = t367;
    *(uint8_t*)0x7fff001fee36 = t368;
    *(uint8_t*)0x7fff001fee35 = t369;
    *(uint8_t*)0x7fff001fee34 = t370;
    *(uint8_t*)0x7fff001fee33 = t371;
    *(uint8_t*)0x7fff001fee32 = t372;
    *(uint8_t*)0x7fff001fee31 = t373;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14168dbb3: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2825;

    // 0x14168dbbc: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t395;
    *(uint8_t*)0x7fff001fed56 = t396;
    *(uint8_t*)0x7fff001fed55 = t397;
    *(uint8_t*)0x7fff001fed54 = t398;
    *(uint8_t*)0x7fff001fed53 = t399;
    *(uint8_t*)0x7fff001fed52 = t400;
    *(uint8_t*)0x7fff001fed51 = t401;
    *(uint64_t*)0x7fff001fed50 = v2838;

    // 0x14168dbcb: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v2851;

    // 0x14168dbe2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t402;
    *(uint8_t*)0x7fff001fed36 = t403;
    *(uint8_t*)0x7fff001fed35 = t404;
    *(uint8_t*)0x7fff001fed34 = t405;
    *(uint8_t*)0x7fff001fed33 = t406;
    *(uint8_t*)0x7fff001fed32 = t407;
    *(uint8_t*)0x7fff001fed31 = t408;
    *(uint64_t*)0x7fff001fed30 = v2866;

    // 0x14168dc08: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc49a5a2c70e1978f;

    // 0x14168dc1b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc49a5a2c70e19790;

    // 0x14168dc1e: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v2879;

    // 0x14168dc2e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v2934;

    // 0x14168dc4c: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x14168dc58: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v2986;

    // 0x14168dc6e: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3013;

    // 0x14168dca7: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168dcb0: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168dce0: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168dce6: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168dcf7: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168dddb: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v3520;

    // 0x14168ddfe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x285f942ee21f8068;

    // 0x14168de04: mov dword ptr [rbp - 0x6c], ebx
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x14168de43: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xaabf14985dcb091e;

    // 0x14168de4d: mov dword ptr [rbp - 0x70], r8d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x14168de8f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x96c4d867015d66a2;

    // 0x14168df4e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14168df60: mov dword ptr [rbp - 0x64], edx
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x14168dfbe: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v4110;

    // 0x14168dfdf: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v4151;

    // 0x14168dff9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd3a19d371ed0714e;

    // 0x14168e032: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3003;

    // 0x14168e045: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe11c4178851a53d2;

    // 0x14168e058: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v3068;

    // 0x14168e08e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa0b322a5e6b2ae3d;

    // 0x14168e0c0: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4426;

    // 0x14168e0ce: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v4455;

    // 0x14168e164: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4640;

    // 0x14168e1b1: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v4734;

    // 0x14168e1f8: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4814;

    // 0x14168e20f: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4843;

    // 0x14168e23f: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v4912;

    // 0x14168e26e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5c82d9f4a53a0317;

    // 0x14168e281: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5c82d9f4a53a0318;

    // 0x14168e2ea: mov dword ptr [rbp - 0xc], ebx
    *(uint32_t*)0x7fff001fee24 = 0x0;

    // 0x14168e304: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5133;

    // 0x14168e31e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc847dbdc6dbf75a9;

    // 0x14168e36a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x78063cf989bfe0cb;

    // 0x14168e373: mov dword ptr [rbp - 0x5c], esi
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x14168e3af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbc3180121aef88ff;

    // 0x14168e3f6: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v5426;

    // 0x14168e481: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb1f082bafb4c4dbb;

    // 0x14168e4c6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa8a0c91777b2389d;

    // 0x14168e505: cmp r15, rax
    *(bytes<0>*)<sym> = 0x90d31a8946b261fe;

    // 0x14168e544: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v5833;

    // 0x14168e57e: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v5815;

    // 0x14168e58c: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5944;

    // 0x14168e5bb: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v5408;

    // 0x14168e5fb: mov qword ptr [r14], rsi
    *(uint64_t*)0x7fff001fee40 = v5952;

    // 0x14168e5fe: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t409;
    *(uint8_t*)0x7fff001fee4e = t410;
    *(uint8_t*)0x7fff001fee4d = t411;
    *(uint8_t*)0x7fff001fee4c = t412;
    *(uint8_t*)0x7fff001fee4b = t413;
    *(uint8_t*)0x7fff001fee4a = t414;
    *(uint8_t*)0x7fff001fee49 = t415;
    *(uint64_t*)0x7fff001fee48 = v6039;

    // 0x14168e637: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6117;

    // 0x14168e69d: mov qword ptr [r14 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6252;

    // 0x14168e704: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v6363;

    // 0x14168e727: lea r9d, [r10 + rdi]
    *(bytes<0>*)<sym> = t416;

    // 0x14168e72b: add r9d, 0xe3a41476
    *(bytes<0>*)<sym> = t417;

    // 0x14168e736: lea ebx, [r10 + r8]
    *(bytes<0>*)<sym> = t418;

    // 0x14168e73a: add ebx, 0xe3a41476
    *(bytes<0>*)<sym> = t419;

    // 0x14168e7ca: add edi, r9d
    *(bytes<0>*)<sym> = t420;

    // 0x14168e7cd: add edi, 0x86894629
    *(bytes<0>*)<sym> = t421;

    // 0x14168e7db: add r8d, r9d
    *(bytes<0>*)<sym> = t422;

    // 0x14168e7de: add r8d, 0x86894629
    *(bytes<0>*)<sym> = t423;

    // 0x14168eb82: mov dword ptr [r13 + 0x1b4], r9d
    *(uint8_t*)0x7fff001feff7 = 0xfb;
    *(uint8_t*)0x7fff001feff6 = 0xe0;
    *(uint8_t*)0x7fff001feff5 = 0x7;
    *(uint8_t*)0x7fff001feff4 = 0x52;
    *(uint32_t*)0x7fff001feff4 = 0xfbe00752;

    // 0x140a0d6bf: push rbp
    *(uint8_t*)0x7fff001fee37 = t424;
    *(uint8_t*)0x7fff001fee36 = t425;
    *(uint8_t*)0x7fff001fee35 = t426;
    *(uint8_t*)0x7fff001fee34 = t427;
    *(uint8_t*)0x7fff001fee33 = t428;
    *(uint8_t*)0x7fff001fee32 = t429;
    *(uint8_t*)0x7fff001fee31 = t430;
    *(uint64_t*)0x7fff001fee30 = v8188;

    // 0x140a0d6ce: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v8215;

    // 0x140a0d6da: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t431;
    *(uint8_t*)0x7fff001fed8e = t432;
    *(uint8_t*)0x7fff001fed8d = t433;
    *(uint8_t*)0x7fff001fed8c = t434;
    *(uint8_t*)0x7fff001fed8b = t435;
    *(uint8_t*)0x7fff001fed8a = t436;
    *(uint8_t*)0x7fff001fed89 = t437;
    *(uint64_t*)0x7fff001fed88 = v8228;

    // 0x140a0d6e6: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8241;

    // 0x140a0d6f2: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v8254;

    // 0x140a0d701: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t438;
    *(uint8_t*)0x7fff001fee2e = t439;
    *(uint8_t*)0x7fff001fee2d = t440;
    *(uint8_t*)0x7fff001fee2c = t441;
    *(uint8_t*)0x7fff001fee2b = t442;
    *(uint8_t*)0x7fff001fee2a = t443;
    *(uint8_t*)0x7fff001fee29 = t444;
    *(uint64_t*)0x7fff001fee28 = v8267;

    // 0x140a0d719: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2ab10b65a3ed8c8c;

    // 0x140a0d720: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v8299;

    // 0x140a0d772: mov qword ptr [rbp - 0x148], r12
    *(uint64_t*)0x7fff001fece8 = v7780;

    // 0x140a0d781: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v8397;

    // 0x140a0d794: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t445;
    *(uint8_t*)0x7fff001fed86 = t446;
    *(uint8_t*)0x7fff001fed85 = t447;
    *(uint8_t*)0x7fff001fed84 = t448;
    *(uint8_t*)0x7fff001fed83 = t449;
    *(uint8_t*)0x7fff001fed82 = t450;
    *(uint8_t*)0x7fff001fed81 = t451;
    *(uint64_t*)0x7fff001fed80 = v8414;

    // 0x140a0d7a3: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v8427;

    // 0x140a0d7b2: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8440;

    // 0x140a0d82b: mov qword ptr [rbp - 0x130], r9
    *(uint64_t*)0x7fff001fed00 = v8563;

    // 0x140a0d835: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v8578;

    // 0x140a0d848: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x57c7a2e79754ff51;

    // 0x140a0d88a: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1551cf38f0e68c84;

    // 0x140a0d8cb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xb13276d7ea976ddc;

    // 0x140a0d93c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd39fcba1e0ff87fe;

    // 0x140a0d97d: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5e2ac0c89acf2435;

    // 0x140a0d9be: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4388ef4c0c9d2ef9;

    // 0x140a0d9ce: mov dword ptr [rbp - 0xd4], ebx
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x140a0d9ed: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x1ff28;

    // 0x140a0db02: mov qword ptr [rbp - 0x128], r9
    *(uint64_t*)0x7fff001fed08 = v9475;

    // 0x140a0db0f: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v9495;

    // 0x140a0db16: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v9493;

    // 0x140a0db23: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v9528;

    // 0x140a0dba3: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9688;

    // 0x140a0dbe8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9775;

    // 0x140a0dc30: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v9869;

    // 0x140a0dc7f: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v9972;

    // 0x140a0dccc: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10068;

    // 0x140a0dcd6: mov dword ptr [rbp - 0xd0], eax
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140a0dd9e: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v10325;

    // 0x140a0ddb2: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v10101;

    // 0x140a0ddea: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v10423;

    // 0x140a0de4c: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v8280;

    // 0x140a0de76: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v10587;

    // 0x140a0dec2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t452;
    *(uint8_t*)0x7fff001fed9e = t453;
    *(uint8_t*)0x7fff001fed9d = t454;
    *(uint8_t*)0x7fff001fed9c = t455;
    *(uint8_t*)0x7fff001fed9b = t456;
    *(uint8_t*)0x7fff001fed9a = t457;
    *(uint8_t*)0x7fff001fed99 = t458;
    *(uint64_t*)0x7fff001fed98 = v10670;

    // 0x140a0df3e: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t459;
    *(uint8_t*)0x7fff001fee2e = t460;
    *(uint8_t*)0x7fff001fee2d = t461;
    *(uint8_t*)0x7fff001fee2c = t462;
    *(uint8_t*)0x7fff001fee2b = t463;
    *(uint8_t*)0x7fff001fee2a = t464;
    *(uint8_t*)0x7fff001fee29 = t465;
    *(uint64_t*)0x7fff001fee28 = v10815;

    // 0x140a0df52: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x335982106e2987fe;

    // 0x140a0df87: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v10836;

    // 0x140a0df98: cmp r10, rax
    *(bytes<0>*)<sym> = 0xeeb34e407c7c601c;

    // 0x140a0dfab: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v10699;

    // 0x140a0dfdd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1686b5a9f769b9c7;

    // 0x140a0dfe8: mov dword ptr [rbp - 0xc0], eax
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140a0dff8: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140a0e036: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v11053;

    // 0x140a0e08e: cmp eax, edx
    *(bytes<0>*)<sym> = 0x70;

    // 0x140a0e0a5: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a0e0ae: mov qword ptr [r11 + rdi], r15
    *(uint64_t*)0x7fff001fed48 = v10699;

    // 0x140a0e149: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4e74ec2555e0760b;

    // 0x140a0e15a: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v11359;

    // 0x140a0e18f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfaa4b2546abff736;

    // 0x140a0e1d5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf18870a257f4c4e4;

    // 0x140a0e25c: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0xb251cad;

    // 0x140a0e268: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x14dae353;

    // 0x140a0e291: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x6f6bb2b;

    // 0x140a0e29e: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x190944d5;

    // 0x140a0e2af: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x190944d4;

    // 0x140a0e35a: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x140a0e367: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v12074;

    // 0x140a0e390: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v12161;

    // 0x140a0e3e6: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a0e534: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v12795;

    // 0x140a0e55f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x883c56cc2431fefd;

    // 0x140a0e59f: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v12915;

    // 0x140a0e682: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v13174;

    // 0x140a0e695: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v13208;

    // 0x140a0e753: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13430;

    // 0x140a0e764: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v13462;

    // 0x140a0e777: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v13497;

    // 0x140a0e7c9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9294ee8a93689ead;

    // 0x140a0e80a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf6686e8e1afa5362;

    // 0x140a0e84a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa110057640f3e816;

    // 0x140a0e890: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v13834;

    // 0x140a0e8b2: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v13885;

    // 0x140a0e8b6: mov dword ptr [rbp - 0xbc], ebx
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x140a0e8f1: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v13971;

    // 0x140a0e915: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v14037;

    // 0x140a0e93a: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v14068;

    // 0x140a0e97b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v14126;

    // 0x140a0e982: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14210;

    // 0x140a0e9b5: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v14258;

    // 0x140a0e9bf: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v14276;

    // 0x140a0e9d9: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v14165;

    // 0x140a0eb1d: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x140a0eb75: sub edx, r9d
    *(bytes<0>*)<sym> = t466;

    // 0x140a0eb7b: add edx, r9d
    *(bytes<0>*)<sym> = t467;

    // 0x140a0eb81: mov ebx, eax
    *(bytes<0>*)<sym> = t468;

    // 0x140a0eb89: and ebx, r8d
    *(bytes<0>*)<sym> = t469;

    // 0x140a0eb8c: lea ecx, [r10 + r13]
    *(bytes<0>*)<sym> = t470;

    // 0x140a0eb90: and ecx, r8d
    *(bytes<0>*)<sym> = t471;

    // 0x140a0eb97: mov esi, eax
    *(bytes<0>*)<sym> = t472;

    // 0x140a0eb99: and esi, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x140a0eb9c: mov dword ptr [rbp - 0x30], esi
    *(uint8_t*)0x7fff001fee03 = t474;
    *(uint8_t*)0x7fff001fee02 = t475;
    *(uint8_t*)0x7fff001fee01 = t476;
    *(uint32_t*)0x7fff001fee00 = v14926;

    // 0x140a0ebae: cmp ebx, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x140a0ebb4: add edi, r10d
    *(bytes<0>*)<sym> = t478;

    // 0x140a0ebb7: add eax, edi
    *(bytes<0>*)<sym> = t479;

    // 0x140a0ebb9: and esi, eax
    *(bytes<0>*)<sym> = t480;

    // 0x140a0ebbb: mov dword ptr [rbp - 0x68], esi
    *(uint8_t*)0x7fff001fedcb = t481;
    *(uint8_t*)0x7fff001fedca = t482;
    *(uint8_t*)0x7fff001fedc9 = t483;
    *(uint32_t*)0x7fff001fedc8 = v14987;

    // 0x140a0ebbe: shl eax, 0x1d
    *(bytes<0>*)<sym> = t484;

    // 0x140a0ebc1: sub ecx, edx
    *(bytes<0>*)<sym> = t485;

    // 0x140a0ebc3: add ecx, eax
    *(bytes<0>*)<sym> = t486;

    // 0x140a0ebff: mov dword ptr [rbp - 0x14], r11d
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x140a0ec2b: mov dword ptr [rbp - 0x28], eax
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140a0ec40: sub r8d, edx
    *(bytes<0>*)<sym> = t487;

    // 0x140a0ec4e: add edx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x140a0ec50: sub ecx, eax
    *(bytes<0>*)<sym> = t489;

    // 0x140a0ec6d: sub eax, r9d
    *(bytes<0>*)<sym> = t490;

    // 0x140a0ec74: add eax, r9d
    *(bytes<0>*)<sym> = t491;

    // 0x140a0ec8e: shr ecx, 3
    *(bytes<0>*)<sym> = t492;

    // 0x140a0ec91: cmp dword ptr [rbp - 0x30], edx
    *(bytes<0>*)<sym> = t493;

    // 0x140a0ec9f: mov qword ptr [r9], rdx
    *(uint64_t*)0x7fff001fee40 = v15350;

    // 0x140a0eca2: mov qword ptr [r9 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t494;
    *(uint8_t*)0x7fff001fee4e = t495;
    *(uint8_t*)0x7fff001fee4d = t496;
    *(uint8_t*)0x7fff001fee4c = t497;
    *(uint8_t*)0x7fff001fee4b = t498;
    *(uint8_t*)0x7fff001fee4a = t499;
    *(uint8_t*)0x7fff001fee49 = t500;
    *(uint64_t*)0x7fff001fee48 = v14341;

    // 0x140a0eca6: mov qword ptr [r9 + 0xf0], r15
    *(uint64_t*)0x7fff001fef30 = v14637;

    // 0x140a0ecb0: mov dword ptr [r9 + 0x198], r8d
    *(uint8_t*)0x7fff001fefdb = t501;
    *(uint8_t*)0x7fff001fefda = t502;
    *(uint8_t*)0x7fff001fefd9 = t503;
    *(uint8_t*)0x7fff001fefd8 = t504;
    *(uint32_t*)0x7fff001fefd8 = v15215;

    // 0x140a0ecba: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t505;

    // 0x140a0eccd: movzx edx, r10b
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x140a0ecd1: shl edx, 0x1a
    *(bytes<0>*)<sym> = t508;

    // 0x140a0ecd4: sub ecx, eax
    *(bytes<0>*)<sym> = t509;

    // 0x140a0ecd6: add ecx, edx
    *(bytes<0>*)<sym> = t510;

    // 0x140a0ece6: sub edx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x140a0ecee: add eax, esi
    *(bytes<0>*)<sym> = t512;

    // 0x140a0ecf0: sub ecx, esi
    *(bytes<0>*)<sym> = t513;

    // 0x140a0ed06: mov dword ptr [r9 + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t514;
    *(uint8_t*)0x7fff001fefde = t515;
    *(uint8_t*)0x7fff001fefdd = t516;
    *(uint32_t*)0x7fff001fefdc = v15496;

    // 0x140a0ee5f: mov qword ptr [r12 + 0x1ac], rax
    *(uint64_t*)0x7fff001fefec = v16024;

    // 0x1426ba529: push rbp
    *(uint8_t*)0x7fff001fee37 = t517;
    *(uint8_t*)0x7fff001fee36 = t518;
    *(uint8_t*)0x7fff001fee35 = t519;
    *(uint8_t*)0x7fff001fee34 = t520;
    *(uint8_t*)0x7fff001fee33 = t521;
    *(uint8_t*)0x7fff001fee32 = t522;
    *(uint8_t*)0x7fff001fee31 = t523;
    *(uint64_t*)0x7fff001fee30 = v16193;

    // 0x1426ba53c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v16220;

    // 0x1426ba548: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t524;
    *(uint8_t*)0x7fff001fed7e = t525;
    *(uint8_t*)0x7fff001fed7d = t526;
    *(uint8_t*)0x7fff001fed7c = t527;
    *(uint8_t*)0x7fff001fed7b = t528;
    *(uint8_t*)0x7fff001fed7a = t529;
    *(uint8_t*)0x7fff001fed79 = t530;
    *(uint64_t*)0x7fff001fed78 = v16233;

    // 0x1426ba570: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf8787b345c1cda6a;

    // 0x1426ba576: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1426ba585: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x89db154f4298b3c;

    // 0x1426ba58b: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1426ba598: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x89db154f4298b3b;

    // 0x1426ba5a9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v16332;

    // 0x1426ba5d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd10ba2df36ceac94;

    // 0x1426ba5e0: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v16394;

    // 0x1426ba5f4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x32;
    *(uint8_t*)0x7fff001fee26 = 0x10;
    *(uint8_t*)0x7fff001fee25 = 0x9b;
    *(uint8_t*)0x7fff001fee24 = 0x3e;
    *(uint64_t*)0x7fff001fee20 = v16246;

    // 0x1426ba61c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v16473;

    // 0x1426ba646: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v16525;

    // 0x1426ba651: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v15394;

    // 0x1426ba663: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v16567;

    // 0x1426ba6c5: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1426ba6d5: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ba6db: cmp eax, edi
    *(bytes<0>*)<sym> = 0x384751;

    // 0x1426ba72b: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v16620;

    // 0x1426ba73b: cmp qword ptr [rbp - 0x18], r12
    *(bytes<0>*)<sym> = v16567;

    // 0x1426ba742: cmp rsi, r12
    *(bytes<0>*)<sym> = v16620;

    // 0x1426ba748: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v16921;

    // 0x1426ba76d: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ba77b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ba787: cmp r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0xf9e92;

    // 0x1426ba7a9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v17106;

    // 0x1426ba7f5: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t531;
    *(uint8_t*)0x7fff001fed9e = t532;
    *(uint8_t*)0x7fff001fed9d = t533;
    *(uint8_t*)0x7fff001fed9c = t534;
    *(uint8_t*)0x7fff001fed9b = t535;
    *(uint8_t*)0x7fff001fed9a = t536;
    *(uint8_t*)0x7fff001fed99 = t537;
    *(uint64_t*)0x7fff001fed98 = v17172;

    // 0x1426ba7ff: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v17187;

    // 0x1426ba807: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t538;
    *(uint8_t*)0x7fff001fee06 = t539;
    *(uint8_t*)0x7fff001fee05 = t540;
    *(uint8_t*)0x7fff001fee04 = t541;
    *(uint8_t*)0x7fff001fee03 = t542;
    *(uint8_t*)0x7fff001fee02 = t543;
    *(uint8_t*)0x7fff001fee01 = t544;
    *(uint64_t*)0x7fff001fee00 = v17200;

    // 0x1426ba80f: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v17213;

    // 0x1426ba817: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t545;
    *(uint8_t*)0x7fff001fee1e = t546;
    *(uint8_t*)0x7fff001fee1d = t547;
    *(uint8_t*)0x7fff001fee1c = t548;
    *(uint8_t*)0x7fff001fee1b = t549;
    *(uint8_t*)0x7fff001fee1a = t550;
    *(uint8_t*)0x7fff001fee19 = t551;
    *(uint64_t*)0x7fff001fee18 = v17226;

    // 0x1426ba822: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t552;
    *(uint8_t*)0x7fff001fecc6 = t553;
    *(uint8_t*)0x7fff001fecc5 = t554;
    *(uint8_t*)0x7fff001fecc4 = t555;
    *(uint8_t*)0x7fff001fecc3 = t556;
    *(uint8_t*)0x7fff001fecc2 = t557;
    *(uint8_t*)0x7fff001fecc1 = t558;
    *(uint64_t*)0x7fff001fecc0 = v17239;

    // 0x1426ba830: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v17252;

    // 0x1426ba83b: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t559;
    *(uint8_t*)0x7fff001fecbe = t560;
    *(uint8_t*)0x7fff001fecbd = t561;
    *(uint8_t*)0x7fff001fecbc = t562;
    *(uint8_t*)0x7fff001fecbb = t563;
    *(uint8_t*)0x7fff001fecba = t564;
    *(uint8_t*)0x7fff001fecb9 = t565;
    *(uint64_t*)0x7fff001fecb8 = v17265;

    // 0x1426ba849: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t566;
    *(uint8_t*)0x7fff001fecb6 = t567;
    *(uint8_t*)0x7fff001fecb5 = t568;
    *(uint8_t*)0x7fff001fecb4 = t569;
    *(uint8_t*)0x7fff001fecb3 = t570;
    *(uint8_t*)0x7fff001fecb2 = t571;
    *(uint8_t*)0x7fff001fecb1 = t572;
    *(uint64_t*)0x7fff001fecb0 = v17278;

    // 0x1426ba857: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t573;
    *(uint8_t*)0x7fff001fed8e = t574;
    *(uint8_t*)0x7fff001fed8d = t575;
    *(uint8_t*)0x7fff001fed8c = t576;
    *(uint8_t*)0x7fff001fed8b = t577;
    *(uint8_t*)0x7fff001fed8a = t578;
    *(uint8_t*)0x7fff001fed89 = t579;
    *(uint64_t*)0x7fff001fed88 = v17291;

    // 0x1426ba864: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t580;
    *(uint8_t*)0x7fff001fedae = t581;
    *(uint8_t*)0x7fff001fedad = t582;
    *(uint8_t*)0x7fff001fedac = t583;
    *(uint8_t*)0x7fff001fedab = t501;
    *(uint8_t*)0x7fff001fedaa = t502;
    *(uint8_t*)0x7fff001feda9 = t503;
    *(uint64_t*)0x7fff001feda8 = v17304;

    // 0x1426ba87c: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x1e7 = 0x0;
    *(uint8_t*)0x1e6 = 0x0;
    *(uint8_t*)0x1e5 = 0x0;
    *(uint8_t*)0x1e4 = 0x0;
    *(uint8_t*)0x1e3 = 0x0;
    *(uint8_t*)0x1e2 = 0x0;
    *(uint8_t*)0x1e1 = 0x0;
    *(uint64_t*)0x1e0 = v17160;

    // 0x1426ba968: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0x7b;
    *(uint8_t*)0x7fff001fecfd = 0x2b;
    *(uint8_t*)0x7fff001fecfc = 0x5b;
    *(uint8_t*)0x7fff001fecfb = 0x4b;
    *(uint8_t*)0x7fff001fecfa = 0x5b;
    *(uint8_t*)0x7fff001fecf9 = 0xc;
    *(uint64_t*)0x7fff001fecf8 = v17585;

    // 0x1426ba999: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x28;
    *(uint8_t*)0x7fff001fed06 = 0xb3;
    *(uint8_t*)0x7fff001fed05 = 0xad;
    *(uint8_t*)0x7fff001fed04 = 0x47;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x15;
    *(uint8_t*)0x7fff001fed01 = 0xa7;
    *(uint64_t*)0x7fff001fed00 = v17645;

    // 0x1426ba9ec: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x6b;
    *(uint8_t*)0x7fff001fed0e = 0xe0;
    *(uint8_t*)0x7fff001fed0d = 0x13;
    *(uint8_t*)0x7fff001fed0c = 0x14;
    *(uint8_t*)0x7fff001fed0b = 0x3b;
    *(uint8_t*)0x7fff001fed0a = 0x35;
    *(uint8_t*)0x7fff001fed09 = 0x8f;
    *(uint64_t*)0x7fff001fed08 = v17743;

    // 0x1426baa58: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x32;
    *(uint8_t*)0x7fff001fecce = 0xb5;
    *(uint8_t*)0x7fff001feccd = 0xd9;
    *(uint8_t*)0x7fff001feccc = 0x34;
    *(uint8_t*)0x7fff001feccb = 0x99;
    *(uint8_t*)0x7fff001fecca = 0x5b;
    *(uint8_t*)0x7fff001fecc9 = 0x7e;
    *(uint64_t*)0x7fff001fecc8 = v17877;

    // 0x1426baa7b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1c67c46cbd7b9d22;

    // 0x1426baabd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xde7393be5328db02;

    // 0x1426baaff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x702a65d74ad043ca;

    // 0x1426bab10: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v18090;

    // 0x1426bab25: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v18105;

    // 0x1426bab6f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18168;

    // 0x1426babb5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v18260;

    // 0x1426babdf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0x9f;
    *(uint8_t*)0x7fff001fed2d = 0x1e;
    *(uint8_t*)0x7fff001fed2c = 0x95;
    *(uint8_t*)0x7fff001fed2b = 0xab;
    *(uint8_t*)0x7fff001fed2a = 0x4a;
    *(uint8_t*)0x7fff001fed29 = 0x58;
    *(uint64_t*)0x7fff001fed28 = v18308;

    // 0x1426bac2a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xbb;
    *(uint8_t*)0x7fff001fed36 = 0xac;
    *(uint8_t*)0x7fff001fed35 = 0x49;
    *(uint8_t*)0x7fff001fed34 = 0x44;
    *(uint8_t*)0x7fff001fed33 = 0xba;
    *(uint8_t*)0x7fff001fed32 = 0x1a;
    *(uint8_t*)0x7fff001fed31 = 0x29;
    *(uint64_t*)0x7fff001fed30 = v18402;

    // 0x1426bac41: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v18203;

    // 0x1426bac7a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc0;
    *(uint8_t*)0x7fff001fed3e = 0x82;
    *(uint8_t*)0x7fff001fed3d = 0xbd;
    *(uint8_t*)0x7fff001fed3c = 0xcb;
    *(uint8_t*)0x7fff001fed3b = 0x7;
    *(uint8_t*)0x7fff001fed3a = 0x8c;
    *(uint8_t*)0x7fff001fed39 = 0x76;
    *(uint64_t*)0x7fff001fed38 = v18495;

    // 0x1426bac90: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v18524;

    // 0x1426bacc3: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x8e;
    *(uint8_t*)0x7fff001fecee = 0xf9;
    *(uint8_t*)0x7fff001feced = 0xee;
    *(uint8_t*)0x7fff001fecec = 0xf6;
    *(uint8_t*)0x7fff001feceb = 0x90;
    *(uint8_t*)0x7fff001fecea = 0x60;
    *(uint8_t*)0x7fff001fece9 = 0x1a;
    *(uint64_t*)0x7fff001fece8 = v18595;

    // 0x1426bad60: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v18780;

    // 0x1426bad7a: cmp r8, rax
    *(bytes<0>*)<sym> = t584;

    // 0x1426bad80: mov edi, ecx
    *(bytes<0>*)<sym> = t585;

    // 0x1426bad82: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = t585;

    // 0x1426badc6: cmp r8, rax
    *(bytes<0>*)<sym> = t586;

    // 0x1426badcc: mov r11d, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x1426badcf: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t588;
    *(uint32_t*)0x7fff001fed64 = t587;

    // 0x1426bae0e: cmp r8, rax
    *(bytes<0>*)<sym> = t589;

    // 0x1426bae19: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t590;
    *(uint32_t*)0x7fff001fed6c = t591;

    // 0x1426bae28: movzx eax, al
    *(bytes<0>*)<sym> = t592;
    *(bytes<0>*)<sym> = t593;

    // 0x1426bae30: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v19021;

    // 0x1426bae66: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t594;
    *(uint8_t*)0x7fff001fecf6 = t595;
    *(uint8_t*)0x7fff001fecf5 = t596;
    *(uint8_t*)0x7fff001fecf4 = t597;
    *(uint8_t*)0x7fff001fecf3 = t598;
    *(uint8_t*)0x7fff001fecf2 = t599;
    *(uint8_t*)0x7fff001fecf1 = t600;
    *(uint64_t*)0x7fff001fecf0 = v19092;

    // 0x1426baf07: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v19277;

    // 0x1426baf1f: cmp r14, rcx
    *(bytes<0>*)<sym> = t601;

    // 0x1426baf5f: cmp r12, rcx
    *(bytes<0>*)<sym> = t602;

    // 0x1426baf66: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t603;
    *(uint8_t*)0x7fff001fee2e = t603;

    // 0x1426bafa3: cmp r12, rcx
    *(bytes<0>*)<sym> = t604;

    // 0x1426bafb4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v19459;

    // 0x1426bafbc: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t605;
    *(uint8_t*)0x7fff001fee2f = t605;

    // 0x1426bafec: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t606;
    *(uint8_t*)0x7fff001fed1e = t607;
    *(uint8_t*)0x7fff001fed1d = t608;
    *(uint8_t*)0x7fff001fed1c = t609;
    *(uint8_t*)0x7fff001fed1b = t610;
    *(uint8_t*)0x7fff001fed1a = t611;
    *(uint8_t*)0x7fff001fed19 = t612;
    *(uint64_t*)0x7fff001fed18 = v19527;

    // 0x1426bb01d: movzx eax, r8b
    *(bytes<0>*)<sym> = t613;
    *(bytes<0>*)<sym> = t614;

    // 0x1426bb02b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v19623;

    // 0x1426bb042: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xc0;
    *(uint8_t*)0x7fff001fed16 = 0xaa;
    *(uint8_t*)0x7fff001fed15 = 0x7b;
    *(uint8_t*)0x7fff001fed14 = 0xb0;
    *(uint8_t*)0x7fff001fed13 = 0xf1;
    *(uint8_t*)0x7fff001fed12 = 0x81;
    *(uint8_t*)0x7fff001fed11 = 0x27;
    *(uint64_t*)0x7fff001fed10 = v19657;

    // 0x1426bb06c: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v19707;

    // 0x1426bb0c1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v19784;

    // 0x1426bb0da: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v19801;

    // 0x1426bb0f3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v19818;

    // 0x1426bb0fb: mov qword ptr [r9], rdi
    *(uint8_t*)0x7fff001fee47 = 0xc0;
    *(uint8_t*)0x7fff001fee46 = 0xaa;
    *(uint8_t*)0x7fff001fee45 = 0x7b;
    *(uint8_t*)0x7fff001fee44 = 0xb0;
    *(uint8_t*)0x7fff001fee43 = 0xf1;
    *(uint8_t*)0x7fff001fee42 = 0x81;
    *(uint8_t*)0x7fff001fee41 = 0x27;
    *(uint64_t*)0x7fff001fee40 = v19657;

    // 0x1426bb0fe: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t615;
    *(uint8_t*)0x7fff001fee4e = t616;
    *(uint8_t*)0x7fff001fee4d = t617;
    *(uint8_t*)0x7fff001fee4c = t618;
    *(uint8_t*)0x7fff001fee4b = t619;
    *(uint8_t*)0x7fff001fee4a = t620;
    *(uint8_t*)0x7fff001fee49 = t621;
    *(uint64_t*)0x7fff001fee48 = v19737;

    // 0x1426bb173: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x61;
    *(uint8_t*)0x7fff001fed9e = 0xa3;
    *(uint8_t*)0x7fff001fed9d = 0x29;
    *(uint8_t*)0x7fff001fed9c = 0x51;
    *(uint8_t*)0x7fff001fed9b = 0x63;
    *(uint8_t*)0x7fff001fed9a = 0x4f;
    *(uint8_t*)0x7fff001fed99 = 0x83;
    *(uint64_t*)0x7fff001fed98 = v19937;

    // 0x1426bb18d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x9e;
    *(uint8_t*)0x7fff001fed96 = 0x5c;
    *(uint8_t*)0x7fff001fed95 = 0xd6;
    *(uint8_t*)0x7fff001fed94 = 0xae;
    *(uint8_t*)0x7fff001fed93 = 0x9c;
    *(uint8_t*)0x7fff001fed92 = 0xb0;
    *(uint8_t*)0x7fff001fed91 = 0x7c;
    *(uint64_t*)0x7fff001fed90 = v19986;

    // 0x1426bb1a5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v20015;

    // 0x1426bb1cb: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v20059;

    // 0x1426bb1e1: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v20096;

    // 0x1426bb1fd: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v20131;

    // 0x1426bb226: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t622;
    *(uint8_t*)0x7fff001fef36 = t623;
    *(uint8_t*)0x7fff001fef35 = t624;
    *(uint8_t*)0x7fff001fef34 = t625;
    *(uint8_t*)0x7fff001fef33 = t626;
    *(uint8_t*)0x7fff001fef32 = t627;
    *(uint8_t*)0x7fff001fef31 = t628;
    *(uint64_t*)0x7fff001fef30 = v20190;

    // 0x1426bb242: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v20225;

    // 0x1426bb261: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v20260;

    // 0x1426bb280: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v20295;

    // 0x1426bb2ac: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t629;
    *(uint8_t*)0x7fff001fedfe = t630;
    *(uint8_t*)0x7fff001fedfd = t631;
    *(uint8_t*)0x7fff001fedfc = t632;
    *(uint8_t*)0x7fff001fedfb = t633;
    *(uint8_t*)0x7fff001fedfa = t634;
    *(uint8_t*)0x7fff001fedf9 = t635;
    *(uint64_t*)0x7fff001fedf8 = v20335;

    // 0x1426bb2dd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xae;
    *(uint8_t*)0x7fff001fed7e = 0x58;
    *(uint8_t*)0x7fff001fed7d = 0x5b;
    *(uint8_t*)0x7fff001fed7c = 0xa5;
    *(uint8_t*)0x7fff001fed7b = 0x23;
    *(uint8_t*)0x7fff001fed7a = 0xbe;
    *(uint8_t*)0x7fff001fed79 = 0x80;
    *(uint64_t*)0x7fff001fed78 = v20380;

    // 0x1426bb31d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0xf5;
    *(uint8_t*)0x7fff001fedd2 = 0xe3;
    *(uint8_t*)0x7fff001fedd1 = 0xd0;
    *(uint64_t*)0x7fff001fedd0 = v20441;

    // 0x1426bb33e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0xb7;
    *(uint8_t*)0x7fff001fee1e = 0x70;
    *(uint8_t*)0x7fff001fee1d = 0xdb;
    *(uint8_t*)0x7fff001fee1c = 0x9f;
    *(uint8_t*)0x7fff001fee1b = 0xba;
    *(uint8_t*)0x7fff001fee1a = 0x79;
    *(uint8_t*)0x7fff001fee19 = 0x71;
    *(uint64_t*)0x7fff001fee18 = v20484;

    // 0x1426bb34a: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v20505;

    // 0x1426bb35b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v20539;

    // 0x1426bb36f: mov r8d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t585;

    // 0x1426bb376: and r8d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t636;

    // 0x1426bb382: mov edi, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t587;

    // 0x1426bb3bc: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x28;
    *(uint8_t*)0x7fff001fed86 = 0xe;
    *(uint8_t*)0x7fff001fed85 = 0xf5;
    *(uint8_t*)0x7fff001fed84 = 0xe8;
    *(uint8_t*)0x7fff001fed83 = 0x4f;
    *(uint8_t*)0x7fff001fed82 = 0x21;
    *(uint8_t*)0x7fff001fed81 = 0xe5;
    *(uint64_t*)0x7fff001fed80 = v20358;

    // 0x1426bb3f4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xbf;
    *(uint8_t*)0x7fff001fedda = 0xb6;
    *(uint8_t*)0x7fff001fedd9 = 0x37;
    *(uint64_t*)0x7fff001fedd8 = v20737;

    // 0x1426bb409: mov r9d, r8d
    *(bytes<0>*)<sym> = t637;

    // 0x1426bb40c: sub r9d, r14d
    *(bytes<0>*)<sym> = t638;

    // 0x1426bb40f: sub r9d, edx
    *(bytes<0>*)<sym> = t639;

    // 0x1426bb426: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1426bb43e: sub r8d, r11d
    *(bytes<0>*)<sym> = t640;

    // 0x1426bb441: sub r8d, r12d
    *(bytes<0>*)<sym> = t641;

    // 0x1426bb44d: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1426bb46a: movzx eax, al
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x1426bb473: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1426bb497: sub ecx, eax
    *(bytes<0>*)<sym> = t644;

    // 0x1426bb49d: add ecx, eax
    *(bytes<0>*)<sym> = t645;

    // 0x1426bb4a3: sub edi, ecx
    *(bytes<0>*)<sym> = t646;

    // 0x1426bb4aa: sub esi, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x1426bb4ac: mov eax, edx
    *(bytes<0>*)<sym> = t648;

    // 0x1426bb4ae: sub eax, ecx
    *(bytes<0>*)<sym> = t649;

    // 0x1426bb4b0: add ecx, edi
    *(bytes<0>*)<sym> = t650;

    // 0x1426bb4b2: sub esi, edi
    *(bytes<0>*)<sym> = t651;

    // 0x1426bb4b4: sub eax, edi
    *(bytes<0>*)<sym> = t652;

    // 0x1426bb4ca: mov dword ptr [rcx + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t653;
    *(uint8_t*)0x7fff001fefda = t654;
    *(uint8_t*)0x7fff001fefd9 = t655;
    *(uint8_t*)0x7fff001fefd8 = t656;
    *(uint32_t*)0x7fff001fefd8 = v21041;

    // 0x1426bb4dd: sub eax, esi
    *(bytes<0>*)<sym> = t657;

    // 0x1426bb4e3: add eax, esi
    *(bytes<0>*)<sym> = t658;

    // 0x1426bb4ed: sub ecx, eax
    *(bytes<0>*)<sym> = t659;

    // 0x1426bb4fa: sub ebx, eax
    *(bytes<0>*)<sym> = t660;

    // 0x1426bb4fc: sub ebx, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x1426bb505: sub edx, eax
    *(bytes<0>*)<sym> = t662;

    // 0x1426bb507: add eax, ecx
    *(bytes<0>*)<sym> = t663;

    // 0x1426bb509: sub edx, ecx
    *(bytes<0>*)<sym> = t664;

    // 0x1426bb519: mov dword ptr [rcx + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t665;
    *(uint8_t*)0x7fff001fefde = t666;
    *(uint8_t*)0x7fff001fefdd = t667;
    *(uint32_t*)0x7fff001fefdc = v21211;

    // 0x1426bb52c: mov dword ptr [rcx + 0x1a0], r9d
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x3;
    *(uint8_t*)0x7fff001fefe0 = 0x8;
    *(uint32_t*)0x7fff001fefe0 = 0x308;

    // 0x1426bb53d: mov dword ptr [rcx + 0x1a4], r8d
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint32_t*)0x7fff001fefe4 = 0x0;

    // 0x1426bb553: mov dword ptr [rcx + 0x1a8], eax
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0xd4;
    *(uint8_t*)0x7fff001fefe8 = 0xeb;
    *(uint32_t*)0x7fff001fefe8 = 0x4045d4eb;

    // 0x1426bb55d: mov dword ptr [rcx + 0x1ac], r13d
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint32_t*)0x7fff001fefec = 0x1;

    // 0x1426bb56c: mov dword ptr [rcx + 0x1b0], eax
    *(uint8_t*)0x7fff001feff3 = 0xb7;
    *(uint8_t*)0x7fff001feff2 = 0x70;
    *(uint8_t*)0x7fff001feff1 = 0xdb;
    *(uint8_t*)0x7fff001feff0 = 0x9f;
    *(uint32_t*)0x7fff001feff0 = 0xb770db9f;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v21518;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t668;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2e7 = v21260;
    *(uint8_t*)0x7fff001ff2e6 = v21261;
    *(uint8_t*)0x7fff001ff2e5 = v21262;
    *(uint8_t*)0x7fff001ff2e4 = v21263;
    *(uint8_t*)0x7fff001ff2e3 = v21105;
    *(uint8_t*)0x7fff001ff2e2 = v21106;
    *(uint8_t*)0x7fff001ff2e1 = v21107;
    *(uint8_t*)0x7fff001ff2e0 = v21108;
    *(uint8_t*)0x7fff001ff2df = v2655;
    *(uint8_t*)0x7fff001ff2de = v2656;
    *(uint8_t*)0x7fff001ff2dd = v2657;
    *(uint8_t*)0x7fff001ff2dc = v2658;
    *(uint8_t*)0x7fff001ff2db = v2659;
    *(uint8_t*)0x7fff001ff2da = v2660;
    *(uint8_t*)0x7fff001ff2d9 = v2661;
    *(uint128_t*)0x7fff001ff2d8 = v21544;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint8_t*)0x7fff001ff2d0 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t669;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff2c7 = v2644;
    *(uint8_t*)0x7fff001ff2c6 = v2645;
    *(uint8_t*)0x7fff001ff2c5 = v2646;
    *(uint8_t*)0x7fff001ff2c4 = v2647;
    *(uint8_t*)0x7fff001ff2c3 = v2648;
    *(uint8_t*)0x7fff001ff2c2 = v2649;
    *(uint8_t*)0x7fff001ff2c1 = v2650;
    *(uint8_t*)0x7fff001ff2c0 = v2651;
    *(uint8_t*)0x7fff001ff2bf = v2625;
    *(uint8_t*)0x7fff001ff2be = v2626;
    *(uint8_t*)0x7fff001ff2bd = v2627;
    *(uint8_t*)0x7fff001ff2bc = v2628;
    *(uint8_t*)0x7fff001ff2bb = v2629;
    *(uint8_t*)0x7fff001ff2ba = v2630;
    *(uint8_t*)0x7fff001ff2b9 = v2631;
    *(uint128_t*)0x7fff001ff2b8 = v21605;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint8_t*)0x7fff001ff280 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t670;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff277 = v2535;
    *(uint8_t*)0x7fff001ff276 = v2536;
    *(uint8_t*)0x7fff001ff275 = v2537;
    *(uint8_t*)0x7fff001ff274 = v2538;
    *(uint8_t*)0x7fff001ff273 = v2539;
    *(uint8_t*)0x7fff001ff272 = v2540;
    *(uint8_t*)0x7fff001ff271 = v2541;
    *(uint8_t*)0x7fff001ff270 = v2542;
    *(uint8_t*)0x7fff001ff26f = v2524;
    *(uint8_t*)0x7fff001ff26e = v2525;
    *(uint8_t*)0x7fff001ff26d = v2526;
    *(uint8_t*)0x7fff001ff26c = v2527;
    *(uint8_t*)0x7fff001ff26b = v2528;
    *(uint8_t*)0x7fff001ff26a = v2529;
    *(uint8_t*)0x7fff001ff269 = v2530;
    *(uint128_t*)0x7fff001ff268 = v21756;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;
    *(uint8_t*)0x7fff001ff257 = 0x0;
    *(uint8_t*)0x7fff001ff256 = 0x0;
    *(uint8_t*)0x7fff001ff255 = 0x0;
    *(uint8_t*)0x7fff001ff254 = 0x0;
    *(uint8_t*)0x7fff001ff253 = 0x0;
    *(uint8_t*)0x7fff001ff252 = 0x0;
    *(uint8_t*)0x7fff001ff251 = 0x0;
    *(uint8_t*)0x7fff001ff250 = 0x0;
    *(uint8_t*)0x7fff001ff24f = 0x0;
    *(uint8_t*)0x7fff001ff24e = 0x0;
    *(uint8_t*)0x7fff001ff24d = 0x0;
    *(uint8_t*)0x7fff001ff24c = 0x0;
    *(uint8_t*)0x7fff001ff24b = 0x0;
    *(uint8_t*)0x7fff001ff24a = 0x0;
    *(uint8_t*)0x7fff001ff249 = 0x0;
    *(uint128_t*)0x7fff001ff248 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t671;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff247 = v2472;
    *(uint8_t*)0x7fff001ff246 = v2473;
    *(uint8_t*)0x7fff001ff245 = v2474;
    *(uint8_t*)0x7fff001ff244 = v2475;
    *(uint8_t*)0x7fff001ff243 = v2476;
    *(uint8_t*)0x7fff001ff242 = v2477;
    *(uint8_t*)0x7fff001ff241 = v2478;
    *(uint8_t*)0x7fff001ff240 = v2479;
    *(uint8_t*)0x7fff001ff23f = v20199;
    *(uint8_t*)0x7fff001ff23e = v20200;
    *(uint8_t*)0x7fff001ff23d = v20201;
    *(uint8_t*)0x7fff001ff23c = v20202;
    *(uint8_t*)0x7fff001ff23b = v20203;
    *(uint8_t*)0x7fff001ff23a = v20204;
    *(uint8_t*)0x7fff001ff239 = v20205;
    *(uint128_t*)0x7fff001ff238 = v21847;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t672;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff237 = v2450;
    *(uint8_t*)0x7fff001ff236 = v2451;
    *(uint8_t*)0x7fff001ff235 = v2452;
    *(uint8_t*)0x7fff001ff234 = v2453;
    *(uint8_t*)0x7fff001ff233 = v2454;
    *(uint8_t*)0x7fff001ff232 = v2455;
    *(uint8_t*)0x7fff001ff231 = v2456;
    *(uint8_t*)0x7fff001ff230 = v2457;
    *(uint8_t*)0x7fff001ff22f = v2431;
    *(uint8_t*)0x7fff001ff22e = v2432;
    *(uint8_t*)0x7fff001ff22d = v2433;
    *(uint8_t*)0x7fff001ff22c = v2434;
    *(uint8_t*)0x7fff001ff22b = v2435;
    *(uint8_t*)0x7fff001ff22a = v2436;
    *(uint8_t*)0x7fff001ff229 = v2437;
    *(uint128_t*)0x7fff001ff228 = v21878;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;
    *(uint8_t*)0x7fff001ff217 = 0x0;
    *(uint8_t*)0x7fff001ff216 = 0x0;
    *(uint8_t*)0x7fff001ff215 = 0x0;
    *(uint8_t*)0x7fff001ff214 = 0x0;
    *(uint8_t*)0x7fff001ff213 = 0x0;
    *(uint8_t*)0x7fff001ff212 = 0x0;
    *(uint8_t*)0x7fff001ff211 = 0x0;
    *(uint8_t*)0x7fff001ff210 = 0x0;
    *(uint8_t*)0x7fff001ff20f = 0x0;
    *(uint8_t*)0x7fff001ff20e = 0x0;
    *(uint8_t*)0x7fff001ff20d = 0x0;
    *(uint8_t*)0x7fff001ff20c = 0x1;
    *(uint8_t*)0x7fff001ff20b = 0x40;
    *(uint8_t*)0x7fff001ff20a = 0x0;
    *(uint8_t*)0x7fff001ff209 = 0x3d;
    *(uint128_t*)0x7fff001ff208 = 0x140003dc3;
    *(uint8_t*)0x7fff001ff207 = 0x0;
    *(uint8_t*)0x7fff001ff206 = 0x0;
    *(uint8_t*)0x7fff001ff205 = 0x0;
    *(uint8_t*)0x7fff001ff204 = 0x0;
    *(uint8_t*)0x7fff001ff203 = 0x0;
    *(uint8_t*)0x7fff001ff202 = 0x0;
    *(uint8_t*)0x7fff001ff201 = 0x0;
    *(uint8_t*)0x7fff001ff200 = 0x0;
    *(uint8_t*)0x7fff001ff1ff = 0x0;
    *(uint8_t*)0x7fff001ff1fe = 0x0;
    *(uint8_t*)0x7fff001ff1fd = 0x0;
    *(uint8_t*)0x7fff001ff1fc = 0x0;
    *(uint8_t*)0x7fff001ff1fb = 0x0;
    *(uint8_t*)0x7fff001ff1fa = 0x0;
    *(uint8_t*)0x7fff001ff1f9 = 0x0;
    *(uint128_t*)0x7fff001ff1f8 = 0x0;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x7f;
    *(uint8_t*)0x7fff001ff1f4 = 0xff;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x1f;
    *(uint8_t*)0x7fff001ff1f1 = 0xf0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x7fff001ff0000000000000000000;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x0;
    *(uint8_t*)0x7fff001ff1db = 0x0;
    *(uint8_t*)0x7fff001ff1da = 0x0;
    *(uint8_t*)0x7fff001ff1d9 = 0x0;
    *(uint128_t*)0x7fff001ff1d8 = 0x2;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;
    *(uint8_t*)0x7fff001ff1c7 = 0x0;
    *(uint8_t*)0x7fff001ff1c6 = 0x0;
    *(uint8_t*)0x7fff001ff1c5 = 0x0;
    *(uint8_t*)0x7fff001ff1c4 = 0x0;
    *(uint8_t*)0x7fff001ff1c3 = 0x0;
    *(uint8_t*)0x7fff001ff1c2 = 0x0;
    *(uint8_t*)0x7fff001ff1c1 = 0x0;
    *(uint8_t*)0x7fff001ff1c0 = 0x0;
    *(uint8_t*)0x7fff001ff1bf = 0x0;
    *(uint8_t*)0x7fff001ff1be = 0x0;
    *(uint8_t*)0x7fff001ff1bd = 0x0;
    *(uint8_t*)0x7fff001ff1bc = 0x0;
    *(uint8_t*)0x7fff001ff1bb = 0x0;
    *(uint8_t*)0x7fff001ff1ba = 0x0;
    *(uint8_t*)0x7fff001ff1b9 = 0x0;
    *(uint128_t*)0x7fff001ff1b8 = 0x0;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x0;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint8_t*)0x7fff001ff18f = 0x0;
    *(uint8_t*)0x7fff001ff18e = 0x0;
    *(uint8_t*)0x7fff001ff18d = 0x0;
    *(uint8_t*)0x7fff001ff18c = 0x0;
    *(uint8_t*)0x7fff001ff18b = 0x0;
    *(uint8_t*)0x7fff001ff18a = 0x0;
    *(uint8_t*)0x7fff001ff189 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t673;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff187 = v2143;
    *(uint8_t*)0x7fff001ff186 = v2144;
    *(uint8_t*)0x7fff001ff185 = v2145;
    *(uint8_t*)0x7fff001ff184 = v2146;
    *(uint8_t*)0x7fff001ff183 = v2147;
    *(uint8_t*)0x7fff001ff182 = v2148;
    *(uint8_t*)0x7fff001ff181 = v2149;
    *(uint8_t*)0x7fff001ff180 = v2150;
    *(uint8_t*)0x7fff001ff17f = v2124;
    *(uint8_t*)0x7fff001ff17e = v2125;
    *(uint8_t*)0x7fff001ff17d = v2126;
    *(uint8_t*)0x7fff001ff17c = v2127;
    *(uint8_t*)0x7fff001ff17b = v2128;
    *(uint8_t*)0x7fff001ff17a = v2129;
    *(uint8_t*)0x7fff001ff179 = v2130;
    *(uint128_t*)0x7fff001ff178 = v22209;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t674;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff157 = v19845;
    *(uint8_t*)0x7fff001ff156 = v19846;
    *(uint8_t*)0x7fff001ff155 = v19847;
    *(uint8_t*)0x7fff001ff154 = v19848;
    *(uint8_t*)0x7fff001ff153 = v19849;
    *(uint8_t*)0x7fff001ff152 = v19850;
    *(uint8_t*)0x7fff001ff151 = v19851;
    *(uint8_t*)0x7fff001ff14f = v19834;
    *(uint8_t*)0x7fff001ff14e = v19835;
    *(uint8_t*)0x7fff001ff14d = v19836;
    *(uint8_t*)0x7fff001ff14c = v19837;
    *(uint8_t*)0x7fff001ff14b = v19838;
    *(uint8_t*)0x7fff001ff14a = v19839;
    *(uint8_t*)0x7fff001ff149 = v19840;
    *(uint128_t*)0x7fff001ff148 = v22300;

    // 0x14227178f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff148 = v22355;

    // 0x1422717a0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff2ef = 0x95;
    *(uint8_t*)0x7fff001ff2ee = 0xee;
    *(uint8_t*)0x7fff001ff2ed = 0xce;
    *(uint8_t*)0x7fff001ff2ec = 0x9c;
    *(uint8_t*)0x7fff001ff2eb = 0x35;
    *(uint8_t*)0x7fff001ff2ea = 0x2a;
    *(uint8_t*)0x7fff001ff2e9 = 0xea;
    *(uint64_t*)0x7fff001ff2e8 = v22376;

    // 0x1400d2a6e: push rbp
    *(uint8_t*)0x7fff001ff137 = t675;
    *(uint8_t*)0x7fff001ff136 = t676;
    *(uint8_t*)0x7fff001ff135 = t677;
    *(uint8_t*)0x7fff001ff134 = t678;
    *(uint8_t*)0x7fff001ff133 = t679;
    *(uint8_t*)0x7fff001ff132 = t680;
    *(uint8_t*)0x7fff001ff131 = t681;
    *(uint64_t*)0x7fff001ff130 = v21514;

    // 0x1400d2a98: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf976683f7d8dfa2d;

    // 0x1400d2a9b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001ff12f = 0x1;

    // 0x1400d2aab: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf976683f7d8dfa2e;

    // 0x1400d2adc: mov eax, edx
    *(bytes<0>*)<sym> = t682;

    // 0x1400d2ae1: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001ff10f = t683;
    *(uint8_t*)0x7fff001ff10e = t684;
    *(uint8_t*)0x7fff001ff10d = t685;
    *(uint8_t*)0x7fff001ff10c = t686;
    *(uint8_t*)0x7fff001ff10b = t687;
    *(uint8_t*)0x7fff001ff10a = t688;
    *(uint8_t*)0x7fff001ff109 = t689;
    *(uint64_t*)0x7fff001ff108 = v22439;

    // 0x1400d2af8: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001ff11f = 0x95;
    *(uint8_t*)0x7fff001ff11e = 0xee;
    *(uint8_t*)0x7fff001ff11d = 0xce;
    *(uint8_t*)0x7fff001ff11c = 0x9c;
    *(uint8_t*)0x7fff001ff11b = 0x35;
    *(uint8_t*)0x7fff001ff11a = 0x2a;
    *(uint8_t*)0x7fff001ff119 = 0xea;
    *(uint64_t*)0x7fff001ff118 = v22441;

    // 0x1400d2b09: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint64_t*)0x7fff001ff110 = v22576;

    // 0x1400d2b64: and eax, 0x57ffbe
    *(bytes<0>*)<sym> = t690;

    // 0x1400d2b6e: cmp rcx, r11
    *(bytes<0>*)<sym> = t691;

    // 0x1400d2b75: or esi, eax
    *(bytes<0>*)<sym> = t692;

    // 0x1400d2b7f: cmp r11, rdx
    *(bytes<0>*)<sym> = t693;

    // 0x1400d2b82: adc r9d, 0
    *(bytes<0>*)<sym> = t694;

    // 0x1400d2b86: sub r9d, esi
    *(bytes<0>*)<sym> = t695;

    // 0x1400d2b89: add r9d, 0x6bffdf
    *(bytes<0>*)<sym> = t696;

    // 0x1400d2cb8: cmp rsi, rax
    *(bytes<0>*)<sym> = t697;

    // 0x1400d2cc7: and r10d, edx
    *(bytes<0>*)<sym> = t698;

    // 0x1400d2dbf: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v23423;

    // 0x1400d2dd3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa848bd8eb29fdea6;

    // 0x1400d2e3a: mov qword ptr [r8 + rbx], r9
    *(uint8_t*)0x7fff001ff107 = t699;
    *(uint8_t*)0x7fff001ff106 = t700;
    *(uint8_t*)0x7fff001ff105 = t701;
    *(uint8_t*)0x7fff001ff104 = t702;
    *(uint8_t*)0x7fff001ff103 = t703;
    *(uint8_t*)0x7fff001ff102 = t704;
    *(uint8_t*)0x7fff001ff101 = t705;
    *(uint64_t*)0x7fff001ff100 = v22790;

    // 0x1400d2e6f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001ff14f = t706;
    *(uint8_t*)0x7fff001ff14e = t707;
    *(uint8_t*)0x7fff001ff14d = t708;
    *(uint8_t*)0x7fff001ff14c = t709;
    *(uint8_t*)0x7fff001ff14b = t710;
    *(uint8_t*)0x7fff001ff14a = t711;
    *(uint8_t*)0x7fff001ff149 = t712;
    *(uint64_t*)0x7fff001ff148 = v23613;

    // 0x1400d2e8f: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001ff157 = t713;
    *(uint8_t*)0x7fff001ff156 = t714;
    *(uint8_t*)0x7fff001ff155 = t715;
    *(uint8_t*)0x7fff001ff154 = t716;
    *(uint8_t*)0x7fff001ff153 = t717;
    *(uint8_t*)0x7fff001ff152 = t718;
    *(uint8_t*)0x7fff001ff151 = t719;
    *(uint64_t*)0x7fff001ff150 = v23679;

    // 0x1400d2ea2: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001ff23f = t720;
    *(uint8_t*)0x7fff001ff23e = t721;
    *(uint8_t*)0x7fff001ff23d = t722;
    *(uint8_t*)0x7fff001ff23c = t723;
    *(uint8_t*)0x7fff001ff23b = t724;
    *(uint8_t*)0x7fff001ff23a = t725;
    *(uint8_t*)0x7fff001ff239 = t726;
    *(uint64_t*)0x7fff001ff238 = v23712;
```
