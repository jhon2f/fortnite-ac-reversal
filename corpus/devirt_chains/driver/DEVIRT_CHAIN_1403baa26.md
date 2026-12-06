# Devirtualized pseudocode — chain driver_1403baa26

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403baa26` |
| seed | `0x2b87d40b3347dc92` |
| insns_emulated | `4000` |
| expected_insns | `3377` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf23748395b4bb48e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2958 |
| raw mem_writes | 4008 |
| stmts after lifting | 5984 |
| constant-only writes before fold | 4610 |
| constant-only writes after fold  | 4610 |
| byte-stores coalesced | 317 |
| stmts killed by DCE | 3443 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.06 |

## Final register state (meta.final_regs)

```
   rax = 0xf23748395b4bb068
   rcx = 0x1a2a206c7db4c43f
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xf23748395b4bb490
```

## CSE common sub-expressions

```
    t1 = (v12577 + v2058)
    t2 = zext<?>(v12959)
    t3 = zext<?>(v13000)
    t4 = zext<?>(v13008)
    t5 = zext<?>(v13016)
    t6 = zext<?>(v13019)
    t7 = concat(0x0, (extract<15:0>(v13019) + zext<?>(v13059)))
    t8 = zext<?>(v13073)
    t9 = zext<?>(v13082)
   t10 = zext<?>(v13090)
   t11 = (v13385 * v12703)
   t12 = (v13378 + v12677)
   t13 = (v13444 * v13387)
   t14 = (v13446 + v2782)
   t15 = (v13450 + 0xfffffffffffffd90)
   t16 = (v13458 - v13436)
   t17 = (v13474 + v13466)
   t18 = (v13436 + v13400)
   t19 = (v13499 + v13495)
   t20 = (v13400 + v13530)
   t21 = (v13541 & v13528)
   t22 = (v13400 >> 0x24)
   t23 = zext<?>(v13574)
   t24 = (v13575 << 0x24)
   t25 = (v13583 | v13543)
   t26 = (v13608 - v13590)
   t27 = concat(0x2bbaa4f0f9ddc9, v13102)
   t28 = concat(0x2bbaa4f0f9ddc9, (v13102 & 0x1f))
   t29 = concat(0x1a9dcc, (0x24 & v13102))
   t30 = zext<?>(v16475)
   t31 = zext<?>(v16482)
   t32 = concat(extract<63:8>(v16476), (extract<7:0>((v16457 + v16466)) - extract<7:0>((v16468 + v16468))))
   t33 = concat(extract<63:8>(v16480), (extract<7:0>((v16457 + v16466)) & 0x1f))
   t34 = concat(0x2bbaa4f0f9ddc9, (v13102 >> 0x5))
   t35 = concat(0x1a9dcc, ((0x24 & v13102) >> 0x4))
   t36 = concat(0x1a9dcc, ((0x1 + (v13102 >> 0x5)) + zext<?>(v16523)))
   t37 = concat(extract<63:8>(v16476), ((extract<7:0>((v16457 + v16466)) - extract<7:0>((v16468 + v16468))) & 0x1f))
   t38 = concat(0x1a9dcc, (((0x1 + (v13102 >> 0x5)) + zext<?>(v16523)) - (((0x24 & v13102) >> 0x4) + zext<?>(v16546))))
   t39 = concat(0x1a9dcc, ((((0x1 + (v13102 >> 0x5)) + zext<?>(v16523)) - (((0x24 & v13102) >> 0x4) + zext<?>(v16546))) << 0x5))
   t40 = concat(0x1a9dcc, (((((0x1 + (v13102 >> 0x5)) + zext<?>(v16523)) - (((0x24 & v13102) >> 0x4) + zext<?>(v16546))) << 0x5) | ((extract<7:0>((v16457 + v16466)) - extract<7:0>((v16468 + v16468))) & 0x1f)))
   t41 = (v17893 ^ v17889)
   t42 = (v17895 * v17889)
   t43 = (v17906 >> 0x3c)
   t44 = (v17915 >> 0x20)
   t45 = (v17917 >> (zext<64>(extract<7:0>(v17908)) & 0x3f))
   t46 = (v17933 ^ v17931)
   t47 = (v17937 * v17931)
   t48 = (v17948 >> 0x3c)
   t49 = (v17957 >> 0x20)
   t50 = (v17959 >> (zext<64>(extract<7:0>(v17950)) & 0x3f))
   t51 = (v17924 ^ v17902)
   t52 = (v17973 * v17889)
   t53 = (v17966 ^ v17944)
   t54 = (v17984 * v17931)
   t55 = (v17991 ^ v17980)
   t56 = (v18002 ^ v17995)
   t57 = (v18013 ^ v18011)
   t58 = (v18015 * v18011)
   t59 = (v18026 >> 0x3c)
   t60 = (v18035 >> 0x20)
   t61 = (v18037 >> (zext<64>(extract<7:0>(v18028)) & 0x3f))
   t62 = (v18044 ^ v18022)
   t63 = (v18051 * v18011)
   t64 = (v18058 ^ v17980)
   t65 = (v18069 ^ v18062)
   t66 = (v18071 | v18004)
   t67 = concat(extract<63:8>(v18004), ((v18146 == 1) ? 0x1 : 0x0))
   t68 = concat(extract<63:8>(v18004), (((v18146 == 1) ? 0x1 : 0x0) & 0x1))
   t69 = (v18159 ^ v18157)
   t70 = (v18161 * v18157)
   t71 = (v18172 >> 0x3c)
   t72 = (v18181 >> 0x20)
   t73 = (v18183 >> (zext<64>(extract<7:0>(v18174)) & 0x3f))
   t74 = (v18190 ^ v18168)
   t75 = (v18197 * v18157)
   t76 = (v18204 ^ v17980)
   t77 = concat(0x0, ((v18230 == 1) ? 0x1 : 0x0))
   t78 = (v18238 ^ v18236)
   t79 = (v18240 * v18236)
   t80 = (v18251 >> 0x3c)
   t81 = (v18260 >> 0x20)
   t82 = (v18262 >> (zext<64>(extract<7:0>(v18253)) & 0x3f))
   t83 = zext<?>(v18277)
   t84 = zext<?>(v18280)
   t85 = (v18269 ^ v18247)
   t86 = (v18288 * v18236)
   t87 = (v18295 ^ v17980)
   t88 = (v18317 - v17460)
   t89 = (v18319 - v17765)
   t90 = (v18335 - v18137)
   t91 = (v18351 + v18343)
   t92 = (v18353 * v18281)
   t93 = (v18369 + v18377)
   t94 = zext<?>(v18411)
   t95 = (v18414 - v18412)
   t96 = (v18468 - v18412)
   t97 = (v18412 + v18462)
   t98 = (v18470 - v18462)
   t99 = (v18416 - v18462)
  t100 = (v18478 + v18502)
  t101 = (v18514 - v18502)
  t102 = (v18516 * v18281)
  t103 = (v18524 + v18506)
  t104 = (v18547 & v18466)
  t105 = (v18549 + v18549)
  t106 = (v18466 + v18564)
  t107 = (v18566 - v18556)
  t108 = (v18568 & v18578)
  t109 = (v18587 >> 0x2a)
  t110 = (v18466 >> 0x29)
  t111 = zext<?>(v18603)
  t112 = zext<?>(v18619)
  t113 = (v18570 & v18578)
  t114 = zext<?>(v18643)
  t115 = zext<?>(v18652)
  t116 = (v18653 << 0x2a)
  t117 = (v18661 | v18628)
  t118 = (v18677 - v18668)
  t119 = (v18668 + v18689)
  t120 = (v18701 * v18675)
  t121 = (v18703 - v18693)
  t122 = (v18679 - v18719)
  t123 = zext<?>(v19127)
  t124 = (0xe8d3d + (v19130 + v19132))
  t125 = (v19236 + v18769)
  t126 = (v19252 * v12634)
  t127 = (v19258 - v19244)
  t128 = (v19254 - v19244)
  t129 = (v19274 - v19270)
  t130 = (v19270 + v19244)
  t131 = (v19282 * v19298)
  t132 = (v19290 + v19300)
  t133 = (v19334 | v19298)
  t134 = (v19370 | v19350)
  t135 = (v19377 * v12583)
  t136 = (v19384 + v19392)
  t137 = (v19426 + v19452)
  t138 = (v19460 * v19452)
  t139 = (v19462 + v19426)
  t140 = (v19466 - v19456)
  t141 = (v19456 + v19417)
  t142 = (v19490 + v19482)
  t143 = (v19474 * v19298)
  t144 = (v19492 + v19500)
  t145 = (v19512 + v19128)
  t146 = zext<?>(v19524)
  t147 = zext<?>(v19532)
  t148 = (v19514 - v19533)
  t149 = (v19541 & v19558)
  t150 = (v19574 * v19567)
  t151 = (v19580 + v19128)
  t152 = zext<?>(v19592)
  t153 = zext<?>(v19600)
  t154 = (v19609 - v19601)
  t155 = -(v19639)
  t156 = concat(0x0, (((~(v19672) & ~(v19676)) == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v19701)
  t158 = (v19613 & v19558)
  t159 = (v19702 << 0x24)
  t160 = (v19710 | v19717)
  t161 = (v19731 * v19724)
  t162 = (v19733 + v19655)
  t163 = -(v19751)
  t164 = (v19759 + v19229)
  t165 = (v19767 - v19818)
  t166 = (v19802 - v19818)
  t167 = (v19810 + v19818)
  t168 = (v19830 - v19846)
  t169 = (v19838 + v19846)
  t170 = (v19850 * v18281)
  t171 = (v19858 + v19866)
  t172 = (v20016 * v20018)
  t173 = (v20024 * v20018)
  t174 = (v20018 - v20041)
  t175 = (v20051 + v20043)
  t176 = (v20196 + v20063)
  t177 = (v20020 - v20198)
  t178 = (v20225 + v20217)
  t179 = (v20227 + v20192)
  t180 = (v20043 - v20247)
  t181 = (v20323 - v20291)
  t182 = (v20341 + v20333)
  t183 = -(v20455)
  t184 = (v20457 - v20416)
  t185 = (v20558 * v12690)
  t186 = (v20560 * v20552)
  t187 = (v20568 - v20455)
  t188 = (v20570 - v20416)
  t189 = (v20586 - v20483)
  t190 = (v20594 * v20552)
  t191 = (v20617 * v20552)
  t192 = (v20530 * v20552)
  t193 = (v20552 | v20538)
  t194 = (v20677 * v20638)
  t195 = (v20685 + v20669)
  t196 = (v20564 + v12690)
  t197 = (v20782 + v20416)
  t198 = (v20790 + v20483)
  t199 = (v20798 + v20602)
  t200 = (v20845 + v20619)
  t201 = (v20965 + v20634)
  t202 = (v20981 + v20973)
  t203 = (v20983 + v19134)
  t204 = (v21167 * v21165)
  t205 = (v21173 >> 0x20)
  t206 = (v21182 >> 0x3c)
  t207 = (v21175 >> (zext<64>(extract<7:0>(v21184)) & 0x3f))
  t208 = (v21191 ^ v21169)
  t209 = (v21198 * v21165)
  t210 = (v21205 ^ v21083)
  t211 = (v21229 * v21209)
  t212 = (v21235 ^ v21083)
  t213 = (v21237 ^ v21231)
  t214 = (v21209 * v21163)
  t215 = (v21255 - v21251)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2050)
  t224 = extract<55:48>(v2050)
  t225 = extract<47:40>(v2050)
  t226 = extract<39:32>(v2050)
  t227 = extract<31:24>(v2050)
  t228 = extract<23:16>(v2050)
  t229 = extract<15:8>(v2050)
  t230 = extract<63:56>(v2054)
  t231 = extract<55:48>(v2054)
  t232 = extract<47:40>(v2054)
  t233 = extract<39:32>(v2054)
  t234 = extract<31:24>(v2054)
  t235 = extract<23:16>(v2054)
  t236 = extract<15:8>(v2054)
  t237 = extract<63:56>(v2058)
  t238 = extract<55:48>(v2058)
  t239 = extract<47:40>(v2058)
  t240 = extract<39:32>(v2058)
  t241 = extract<31:24>(v2058)
  t242 = extract<23:16>(v2058)
  t243 = extract<15:8>(v2058)
  t244 = extract<63:56>(v2056)
  t245 = extract<55:48>(v2056)
  t246 = extract<47:40>(v2056)
  t247 = extract<39:32>(v2056)
  t248 = extract<31:24>(v2056)
  t249 = extract<23:16>(v2056)
  t250 = extract<15:8>(v2056)
  t251 = extract<63:56>(v2051)
  t252 = extract<55:48>(v2051)
  t253 = extract<47:40>(v2051)
  t254 = extract<39:32>(v2051)
  t255 = extract<31:24>(v2051)
  t256 = extract<23:16>(v2051)
  t257 = extract<15:8>(v2051)
  t258 = extract<63:56>(v2053)
  t259 = extract<55:48>(v2053)
  t260 = extract<47:40>(v2053)
  t261 = extract<39:32>(v2053)
  t262 = extract<31:24>(v2053)
  t263 = extract<23:16>(v2053)
  t264 = extract<15:8>(v2053)
  t265 = extract<63:56>(v2055)
  t266 = extract<55:48>(v2055)
  t267 = extract<47:40>(v2055)
  t268 = extract<39:32>(v2055)
  t269 = extract<31:24>(v2055)
  t270 = extract<23:16>(v2055)
  t271 = extract<15:8>(v2055)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2403)
  t280 = extract<55:48>(v2403)
  t281 = extract<47:40>(v2403)
  t282 = extract<39:32>(v2403)
  t283 = extract<31:24>(v2403)
  t284 = extract<23:16>(v2403)
  t285 = extract<15:8>(v2403)
  t286 = extract<63:56>(v2059)
  t287 = extract<55:48>(v2059)
  t288 = extract<47:40>(v2059)
  t289 = extract<39:32>(v2059)
  t290 = extract<31:24>(v2059)
  t291 = extract<23:16>(v2059)
  t292 = extract<15:8>(v2059)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v12583)
  t301 = extract<55:48>(v12583)
  t302 = extract<47:40>(v12583)
  t303 = extract<39:32>(v12583)
  t304 = extract<31:24>(v12583)
  t305 = extract<23:16>(v12583)
  t306 = extract<15:8>(v12583)
  t307 = extract<63:56>(v12621)
  t308 = extract<55:48>(v12621)
  t309 = extract<47:40>(v12621)
  t310 = extract<39:32>(v12621)
  t311 = extract<31:24>(v12621)
  t312 = extract<23:16>(v12621)
  t313 = extract<15:8>(v12621)
  t314 = extract<63:56>(v12636)
  t315 = extract<55:48>(v12636)
  t316 = extract<47:40>(v12636)
  t317 = extract<39:32>(v12636)
  t318 = extract<31:24>(v12636)
  t319 = extract<23:16>(v12636)
  t320 = extract<15:8>(v12636)
  t321 = extract<63:56>(v12664)
  t322 = extract<55:48>(v12664)
  t323 = extract<47:40>(v12664)
  t324 = extract<39:32>(v12664)
  t325 = extract<31:24>(v12664)
  t326 = extract<23:16>(v12664)
  t327 = extract<15:8>(v12664)
  t328 = extract<63:56>(v12677)
  t329 = extract<55:48>(v12677)
  t330 = extract<47:40>(v12677)
  t331 = extract<39:32>(v12677)
  t332 = extract<31:24>(v12677)
  t333 = extract<23:16>(v12677)
  t334 = extract<15:8>(v12677)
  t335 = extract<63:56>(v12690)
  t336 = extract<55:48>(v12690)
  t337 = extract<47:40>(v12690)
  t338 = extract<39:32>(v12690)
  t339 = extract<31:24>(v12690)
  t340 = extract<23:16>(v12690)
  t341 = extract<15:8>(v12690)
  t342 = extract<31:0>(v12634)
  t343 = extract<63:56>(v12634)
  t344 = extract<55:48>(v12634)
  t345 = extract<47:40>(v12634)
  t346 = extract<39:32>(v12634)
  t347 = extract<31:24>(v12634)
  t348 = extract<23:16>(v12634)
  t349 = extract<15:8>(v12634)
  t350 = (v12959 & 0x1ffff)
  t351 = (v13016 >> 0x11)
  t352 = extract<31:0>(v13065)
  t353 = (v13073 << 0x11)
  t354 = (v13082 | v13008)
  t355 = extract<31:24>(v13090)
  t356 = extract<23:16>(v13090)
  t357 = extract<15:8>(v13090)
  t358 = extract<7:0>(v13090)
  t359 = extract<63:56>(v12703)
  t360 = extract<55:48>(v12703)
  t361 = extract<47:40>(v12703)
  t362 = extract<39:32>(v12703)
  t363 = extract<31:24>(v12703)
  t364 = extract<23:16>(v12703)
  t365 = extract<15:8>(v12703)
  t366 = extract<63:56>(v13507)
  t367 = extract<55:48>(v13507)
  t368 = extract<47:40>(v13507)
  t369 = extract<39:32>(v13507)
  t370 = extract<31:24>(v13507)
  t371 = extract<23:16>(v13507)
  t372 = extract<15:8>(v13507)
  t373 = (v13543 - v13534)
  t374 = ((extract<31:0>(v13559) + 0x600) + zext<?>(v13568))
  t375 = extract<63:56>(v13590)
  t376 = extract<55:48>(v13590)
  t377 = extract<47:40>(v13590)
  t378 = extract<39:32>(v13590)
  t379 = extract<31:24>(v13590)
  t380 = extract<23:16>(v13590)
  t381 = extract<15:8>(v13590)
  t382 = extract<63:56>(v13618)
  t383 = extract<55:48>(v13618)
  t384 = extract<47:40>(v13618)
  t385 = extract<39:32>(v13618)
  t386 = extract<31:24>(v13618)
  t387 = extract<23:16>(v13618)
  t388 = extract<15:8>(v13618)
  t389 = extract<31:0>((v16457 + v16466))
  t390 = extract<31:0>((v16468 + v16468))
  t391 = ((extract<7:0>((v16457 + v16466)) & 0x1f) - (v13102 & 0x1f))
  t392 = ((extract<7:0>((v16457 + v16466)) & 0x1f) - ((extract<7:0>((v16457 + v16466)) - extract<7:0>((v16468 + v16468))) & 0x1f))
  t393 = (v18208 - v18215)
  t394 = (((v18146 == 1) ? 0x1 : 0x0) & 0x1)
  t395 = zext<?>(v18276)
  t396 = (extract<31:0>(v18234) & v18277)
  t397 = extract<63:56>(v18299)
  t398 = extract<55:48>(v18299)
  t399 = extract<47:40>(v18299)
  t400 = extract<39:32>(v18299)
  t401 = extract<31:24>(v18299)
  t402 = extract<23:16>(v18299)
  t403 = extract<15:8>(v18299)
  t404 = extract<63:56>(v18281)
  t405 = extract<55:48>(v18281)
  t406 = extract<47:40>(v18281)
  t407 = extract<39:32>(v18281)
  t408 = extract<31:24>(v18280)
  t409 = extract<23:16>(v18280)
  t410 = extract<15:8>(v18280)
  t411 = extract<63:56>(v18392)
  t412 = extract<55:48>(v18392)
  t413 = extract<47:40>(v18392)
  t414 = extract<39:32>(v18392)
  t415 = extract<31:24>(v18392)
  t416 = extract<23:16>(v18392)
  t417 = extract<15:8>(v18392)
  t418 = extract<31:0>(v12664)
  t419 = extract<63:56>(v18528)
  t420 = extract<55:48>(v18528)
  t421 = extract<47:40>(v18528)
  t422 = extract<39:32>(v18528)
  t423 = extract<31:24>(v18528)
  t424 = extract<23:16>(v18528)
  t425 = extract<15:8>(v18528)
  t426 = (extract<31:0>(v18596) & 0x126ea9)
  t427 = (v18580 - v18564)
  t428 = (extract<31:0>(v18589) + zext<?>(v18613))
  t429 = (v18580 - v18628)
  t430 = (v18619 - (v18603 + zext<?>(v18637)))
  t431 = (v18643 + 0x293754)
  t432 = (((((0x1 + (v13102 >> 0x5)) + zext<?>(v16523)) - (((0x24 & v13102) >> 0x4) + zext<?>(v16546))) << 0x5) | ((extract<7:0>((v16457 + v16466)) - extract<7:0>((v16468 + v16468))) & 0x1f))
  t433 = zext<?>(v19126)
  t434 = extract<63:56>(v19134)
  t435 = extract<55:48>(v19134)
  t436 = extract<47:40>(v19134)
  t437 = extract<39:32>(v19134)
  t438 = extract<31:24>(v19134)
  t439 = extract<23:16>(v19134)
  t440 = extract<15:8>(v19134)
  t441 = extract<63:56>(v19162)
  t442 = extract<55:48>(v19162)
  t443 = extract<47:40>(v19162)
  t444 = extract<39:32>(v19162)
  t445 = extract<31:24>(v19162)
  t446 = extract<23:16>(v19162)
  t447 = extract<15:8>(v19162)
  t448 = extract<63:56>(v19304)
  t449 = extract<55:48>(v19304)
  t450 = extract<47:40>(v19304)
  t451 = extract<39:32>(v19304)
  t452 = extract<31:24>(v19304)
  t453 = extract<23:16>(v19304)
  t454 = extract<15:8>(v19304)
  t455 = extract<63:56>(v19396)
  t456 = extract<55:48>(v19396)
  t457 = extract<47:40>(v19396)
  t458 = extract<39:32>(v19396)
  t459 = extract<31:24>(v19396)
  t460 = extract<23:16>(v19396)
  t461 = extract<15:8>(v19396)
  t462 = (0x2fb1cc24 & v19127)
  t463 = (v19524 + v19524)
  t464 = (0x14d2c4 & v19127)
  t465 = (v19592 + v19592)
  t466 = (v19128 - v19611)
  t467 = extract<63:56>(v19504)
  t468 = extract<55:48>(v19504)
  t469 = extract<47:40>(v19504)
  t470 = extract<39:32>(v19504)
  t471 = extract<31:24>(v19504)
  t472 = extract<23:16>(v19504)
  t473 = extract<15:8>(v19504)
  t474 = (v19611 - v19613)
  t475 = (extract<31:0>(v19678) - zext<?>(v19695))
  t476 = extract<63:56>(v19870)
  t477 = extract<55:48>(v19870)
  t478 = extract<47:40>(v19870)
  t479 = extract<39:32>(v19870)
  t480 = extract<31:24>(v19870)
  t481 = extract<23:16>(v19870)
  t482 = extract<15:8>(v19870)
  t483 = extract<63:56>(v20026)
  t484 = extract<55:48>(v20026)
  t485 = extract<47:40>(v20026)
  t486 = extract<39:32>(v20026)
  t487 = extract<31:24>(v20026)
  t488 = extract<23:16>(v20026)
  t489 = extract<15:8>(v20026)
  t490 = extract<63:56>(v20198)
  t491 = extract<55:48>(v20198)
  t492 = extract<47:40>(v20198)
  t493 = extract<39:32>(v20198)
  t494 = extract<31:24>(v20198)
  t495 = extract<23:16>(v20198)
  t496 = extract<15:8>(v20198)
  t497 = extract<63:56>(v20343)
  t498 = extract<55:48>(v20343)
  t499 = extract<47:40>(v20343)
  t500 = extract<39:32>(v20343)
  t501 = extract<31:24>(v20343)
  t502 = extract<23:16>(v20343)
  t503 = extract<15:8>(v20343)
  t504 = extract<63:56>(v20416)
  t505 = extract<55:48>(v20416)
  t506 = extract<47:40>(v20416)
  t507 = extract<39:32>(v20416)
  t508 = extract<31:24>(v20416)
  t509 = extract<23:16>(v20416)
  t510 = extract<15:8>(v20416)
  t511 = extract<63:56>(v20483)
  t512 = extract<55:48>(v20483)
  t513 = extract<47:40>(v20483)
  t514 = extract<39:32>(v20483)
  t515 = extract<31:24>(v20483)
  t516 = extract<23:16>(v20483)
  t517 = extract<15:8>(v20483)
  t518 = extract<63:56>(v20602)
  t519 = extract<55:48>(v20602)
  t520 = extract<47:40>(v20602)
  t521 = extract<39:32>(v20602)
  t522 = extract<31:24>(v20602)
  t523 = extract<23:16>(v20602)
  t524 = extract<15:8>(v20602)
  t525 = extract<63:56>(v20619)
  t526 = extract<55:48>(v20619)
  t527 = extract<47:40>(v20619)
  t528 = extract<39:32>(v20619)
  t529 = extract<31:24>(v20619)
  t530 = extract<23:16>(v20619)
  t531 = extract<15:8>(v20619)
  t532 = extract<63:56>(v20689)
  t533 = extract<55:48>(v20689)
  t534 = extract<47:40>(v20689)
  t535 = extract<39:32>(v20689)
  t536 = extract<31:24>(v20689)
  t537 = extract<23:16>(v20689)
  t538 = extract<15:8>(v20689)
  t539 = extract<63:56>(v20763)
  t540 = extract<55:48>(v20763)
  t541 = extract<47:40>(v20763)
  t542 = extract<39:32>(v20763)
  t543 = extract<31:24>(v20763)
  t544 = extract<23:16>(v20763)
  t545 = extract<15:8>(v20763)
  t546 = extract<63:56>(v20806)
  t547 = extract<55:48>(v20806)
  t548 = extract<47:40>(v20806)
  t549 = extract<39:32>(v20806)
  t550 = extract<31:24>(v20806)
  t551 = extract<23:16>(v20806)
  t552 = extract<15:8>(v20806)
  t553 = extract<63:56>(v20853)
  t554 = extract<55:48>(v20853)
  t555 = extract<47:40>(v20853)
  t556 = extract<39:32>(v20853)
  t557 = extract<31:24>(v20853)
  t558 = extract<23:16>(v20853)
  t559 = extract<15:8>(v20853)
  t560 = extract<63:56>(v21039)
  t561 = extract<55:48>(v21039)
  t562 = extract<47:40>(v21039)
  t563 = extract<39:32>(v21039)
  t564 = extract<31:24>(v21039)
  t565 = extract<23:16>(v21039)
  t566 = extract<15:8>(v21039)
  t567 = extract<63:56>(v21047)
  t568 = extract<55:48>(v21047)
  t569 = extract<47:40>(v21047)
  t570 = extract<39:32>(v21047)
  t571 = extract<31:24>(v21047)
  t572 = extract<23:16>(v21047)
  t573 = extract<15:8>(v21047)
  t574 = extract<63:56>(v21079)
  t575 = extract<55:48>(v21079)
  t576 = extract<47:40>(v21079)
  t577 = extract<39:32>(v21079)
  t578 = extract<31:24>(v21079)
  t579 = extract<23:16>(v21079)
  t580 = extract<15:8>(v21079)
  t581 = extract<63:56>(v21077)
  t582 = extract<55:48>(v21077)
  t583 = extract<47:40>(v21077)
  t584 = extract<39:32>(v21077)
  t585 = extract<31:24>(v21077)
  t586 = extract<23:16>(v21077)
  t587 = extract<15:8>(v21077)
  t588 = extract<63:56>(v21033)
  t589 = extract<55:48>(v21033)
  t590 = extract<47:40>(v21033)
  t591 = extract<39:32>(v21033)
  t592 = extract<31:24>(v21033)
  t593 = extract<23:16>(v21033)
  t594 = extract<15:8>(v21033)
  t595 = extract<7:0>(v21257)
  t596 = (0x2 * extract<7:0>(v21257))
  t597 = (0x3 * extract<7:0>(v21257))
  t598 = (0x4 * extract<7:0>(v21257))
  t599 = (0x5 * extract<7:0>(v21257))
  t600 = (0x6 * extract<7:0>(v21257))
  t601 = (0x7 * extract<7:0>(v21257))
  t602 = (0x8 * extract<7:0>(v21257))
  t603 = (0x9 * extract<7:0>(v21257))
  t604 = (0xa * extract<7:0>(v21257))
  t605 = (0xb * extract<7:0>(v21257))
  t606 = (0xc * extract<7:0>(v21257))
  t607 = (0xd * extract<7:0>(v21257))
  t608 = (0xe * extract<7:0>(v21257))
  t609 = (0xf * extract<7:0>(v21257))
  t610 = (0x10 * extract<7:0>(v21257))
  t611 = (0x11 * extract<7:0>(v21257))
  t612 = (0x12 * extract<7:0>(v21257))
  t613 = (0x13 * extract<7:0>(v21257))
  t614 = (0x14 * extract<7:0>(v21257))
  t615 = (0x15 * extract<7:0>(v21257))
  t616 = (0x16 * extract<7:0>(v21257))
  t617 = (0x17 * extract<7:0>(v21257))
  t618 = (0x18 * extract<7:0>(v21257))
  t619 = (0x19 * extract<7:0>(v21257))
  t620 = (0x1a * extract<7:0>(v21257))
  t621 = (0x1b * extract<7:0>(v21257))
  t622 = (0x1c * extract<7:0>(v21257))
  t623 = (0x1d * extract<7:0>(v21257))
  t624 = (0x1e * extract<7:0>(v21257))
  t625 = (0x1f * extract<7:0>(v21257))
  t626 = (0x20 * extract<7:0>(v21257))
  t627 = (0x21 * extract<7:0>(v21257))
  t628 = (0x22 * extract<7:0>(v21257))
  t629 = (0x23 * extract<7:0>(v21257))
  t630 = (0x24 * extract<7:0>(v21257))
  t631 = (0x25 * extract<7:0>(v21257))
  t632 = (0x26 * extract<7:0>(v21257))
  t633 = (0x27 * extract<7:0>(v21257))
  t634 = (0x28 * extract<7:0>(v21257))
  t635 = (0x29 * extract<7:0>(v21257))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402274cb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1404df648: mov rbp, rsp
    rbp = v2770;

    // 0x1404df652: mov r10, r12
    r10 = v2673;

    // 0x1404df686: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x1404df698: mov r9, rdi
    r9 = v2805;

    // 0x1404df6ac: mov rsi, rdi
    rsi = v2805;

    // 0x1404df704: mov r15, rsi
    r15 = v2998;

    // 0x1404df72a: add rdi, rax
    rdi = v3015;

    // 0x1404df737: mov rsi, rdi
    rsi = v3025;

    // 0x1404df741: xor rsi, rdx
    rsi = v3033;

    // 0x1404df748: mov rcx, rsi
    rcx = v3055;

    // 0x1404df74f: mov rax, rsi
    rax = v3055;

    // 0x1404df76a: mov rsi, rdi
    rsi = v3025;

    // 0x1404df76d: xor rsi, rdx
    rsi = v3095;

    // 0x1404df774: mov rcx, rsi
    rcx = v3106;

    // 0x1404df77b: mov r12, rsi
    r12 = v3106;

    // 0x1404df78c: mov rcx, r12
    rcx = v3142;

    // 0x1404df7af: mov r13, rdx
    r13 = v3173;

    // 0x1404df7d3: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x1404df7ef: mov rax, rdi
    rax = v3228;

    // 0x1404df7ff: mov r8, rax
    r8 = v3252;

    // 0x1404df809: mov rax, rcx
    rax = v3148;

    // 0x1404df819: mov rsi, rcx
    rsi = v3148;

    // 0x1404df847: imul rcx, r15
    rcx = v3346;

    // 0x1404df8ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v2844;

    // 0x1404df919: mov rax, r11
    rax = v3205;

    // 0x1404df9ac: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3389;

    // 0x1404dfa38: mov rax, qword ptr [rbp - 0x158]
    rax = v3439;

    // 0x1404dfa3f: mov r8, qword ptr [rbp - 8]
    r8 = v3996;

    // 0x1404dfb03: add r11, rax
    r11 = v4445;

    // 0x1404dfb0a: add r11, rcx
    r11 = v4476;

    // 0x1404dfb0d: mov rax, qword ptr [rbp - 0x40]
    rax = v3610;

    // 0x1404dfb22: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3148;

    // 0x1404dfb7c: mov r13, rsi
    r13 = v4662;

    // 0x1404dfb82: mov r14, r11
    r14 = v4495;

    // 0x1404dfc37: mov rax, qword ptr [rbp - 0xc8]
    rax = v2844;

    // 0x1404dfc40: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3148;

    // 0x1404dfc5b: mov r10, rcx
    r10 = v5009;

    // 0x1404dfcdc: mov r10, qword ptr [rbp - 0x40]
    r10 = v4605;

    // 0x1404dfdb0: mov r9, qword ptr [rbp - 8]
    r9 = v5105;

    // 0x1404dfe0a: mov rbx, rax
    rbx = v5706;

    // 0x1404dfe3f: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5309;

    // 0x1404dfe4f: mov r15, rcx
    r15 = v5809;

    // 0x1404dfe79: mov rbx, rax
    rbx = v5885;

    // 0x1404dfe91: mov rcx, rsi
    rcx = v5799;

    // 0x1404dfef0: mov rax, qword ptr [rbp - 0x20]
    rax = v5009;

    // 0x1404dfefb: mov rax, rcx
    rax = v5938;

    // 0x1404dff08: mov rax, qword ptr [rbp - 0x10]
    rax = v4626;

    // 0x1404dff0f: mov rdi, qword ptr [rbp - 0x188]
    rdi = v4746;

    // 0x1404dff19: mov rax, qword ptr [rbp - 0xd8]
    rax = v4928;

    // 0x1404dff40: mov r15, rax
    r15 = v6190;

    // 0x1404dff97: mov rax, qword ptr [rbp - 0x88]
    rax = v5520;

    // 0x1404dffa8: mov rcx, qword ptr [rbp - 8]
    rcx = v5599;

    // 0x1404dffb7: mov rax, qword ptr [rbp - 0xa8]
    rax = v6015;

    // 0x1404dffc9: mov rax, qword ptr [rbp - 0xb0]
    rax = v6058;

    // 0x1404e005d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4605;

    // 0x1404e00fc: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6015;

    // 0x1404e0109: mov rax, qword ptr [rbp - 0x68]
    rax = v5834;

    // 0x1404e0197: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6058;

    // 0x1404e01c4: mov rax, qword ptr [rbp - 0x10]
    rax = v6190;

    // 0x1404e01f3: mov rbx, rdx
    rbx = v7173;

    // 0x1404e0208: mov r9, rdx
    r9 = v7203;

    // 0x1404e023c: mov r11, qword ptr [rbp - 0x278]
    r11 = v6395;

    // 0x1404e024a: mov rcx, rax
    rcx = v7291;

    // 0x1404e028b: mov r9, rbx
    r9 = v7177;

    // 0x1404e029b: mov r12, rcx
    r12 = v7293;

    // 0x1404e02ea: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6317;

    // 0x1404e0305: mov rsi, qword ptr [rbp - 8]
    rsi = v6337;

    // 0x1404e0315: mov rax, qword ptr [rbp - 0x140]
    rax = v6651;

    // 0x1404e031c: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6712;

    // 0x1404e032c: mov rax, qword ptr [rbp - 0x128]
    rax = v6742;

    // 0x1404e0351: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5706;

    // 0x1404e035b: mov rax, qword ptr [rbp - 0x10]
    rax = v7114;

    // 0x1404e0375: mov rax, qword ptr [rbp - 0xa8]
    rax = v7203;

    // 0x1404e039d: mov r9, qword ptr [rbp - 0x40]
    r9 = v7430;

    // 0x1404e03a7: mov rax, r9
    rax = v7755;

    // 0x1404e03b7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6474;

    // 0x1404e03d5: mov r9, qword ptr [rbp - 0x298]
    r9 = v4892;

    // 0x1404e03e3: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4928;

    // 0x1404e0598: mov rcx, qword ptr [rbp - 0x190]
    rcx = v6712;

    // 0x1404e05f8: mov r9, qword ptr [rbp - 8]
    r9 = v7557;

    // 0x1404e0639: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v7628;

    // 0x1404e064a: mov r9, qword ptr [rbp - 0x68]
    r9 = v6815;

    // 0x1404e06ea: mov r10, qword ptr [rbp - 0x90]
    r10 = v7796;

    // 0x1404e0700: mov rax, qword ptr [rbp - 0x1e0]
    rax = v5199;

    // 0x1404e0710: mov rcx, rax
    rcx = v8887;

    // 0x1404e0717: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5327;

    // 0x1404e071e: mov r11, qword ptr [rbp - 0x290]
    r11 = v6428;

    // 0x1404e0772: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6449;

    // 0x1404e077c: mov r14, qword ptr [rbp - 0x40]
    r14 = v7755;

    // 0x1404e0827: mov r13, qword ptr [rbp - 0x30]
    r13 = v8829;

    // 0x1404e08ac: mov rax, rcx
    rax = v9556;

    // 0x1404e08bf: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v3173;

    // 0x1404e08c6: mov rdx, rsi
    rdx = v9578;

    // 0x1404e08ee: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3572;

    // 0x1404e09ae: mov rdi, rcx
    rdi = v9626;

    // 0x1404e09b8: mov r13, rdi
    r13 = v9932;

    // 0x1404e0a5e: mov r9, rax
    r9 = v10197;

    // 0x1404e0a65: mov rsi, rcx
    rsi = v10217;

    // 0x1404e0b9f: mov r10, r9
    r10 = v10213;

    // 0x1404e0d58: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10009;

    // 0x1404e0d87: mov r8, rax
    r8 = v11378;

    // 0x1404e0dbf: mov rdx, rax
    rdx = v11469;

    // 0x1404e0e11: mov rax, qword ptr [rbp - 0x18]
    rax = v10213;

    // 0x1404e0e77: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v10705;

    // 0x1404e0e9c: mov r10, qword ptr [rbp - 8]
    r10 = v10806;

    // 0x1404e0ebe: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10213;

    // 0x1404e0f88: mov r9, qword ptr [rbp - 0x10]
    r9 = v11326;

    // 0x1404e0fce: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11271;

    // 0x1404e1073: mov rax, qword ptr [rbp - 0x60]
    rax = v12265;

    // 0x1404e108b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11862;

    // 0x1404e10a3: mov rcx, qword ptr [rbp - 8]
    rcx = v11819;

    // 0x1404e10c2: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v2673;

    // 0x1404e10c9: add rax, qword ptr [rdx + 0x88]
    rax = t1;

    // 0x1404e10e9: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x1404e10f3: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x1404e10fb: mov r14, qword ptr [rdx + 0x30]
    r14 = v2050;

    // 0x1404e10ff: mov rax, qword ptr [rdx + 0x50]
    rax = v2054;

    // 0x1404e110a: mov rcx, qword ptr [rdx + 0xa8]
    rcx = v2315;

    // 0x1404e1111: mov r12, qword ptr [rdx + 0xc0]
    r12 = v2390;

    // 0x1404e111f: mov rax, qword ptr [rdx + 0xe8]
    rax = v2051;

    // 0x1404e112a: mov rax, qword ptr [rdx + 0x100]
    rax = v2055;

    // 0x1404e1135: mov rax, qword ptr [rdx + 0x158]
    rax = v2059;

    // 0x1404e1140: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x1404e1147: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v2922;

    // 0x1404e114e: mov r13, qword ptr [rbp - 0x2a0]
    r13 = v3354;

    // 0x1404e1161: mov rdx, rsi
    rdx = v12604;

    // 0x1404e1169: mov rbx, rdx
    rbx = v12724;

    // 0x1404e11a9: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2805;

    // 0x1404e11c8: mov r15, qword ptr [rbp - 0x2b8]
    r15 = v2879;

    // 0x1404e11e6: mov rsi, r13
    rsi = v12930;

    // 0x1404e11ec: mov r11, qword ptr [rbp - 0x198]
    r11 = v2998;

    // 0x1404e11f3: imul rsi, r11
    rsi = v12934;

    // 0x1404e1201: lea ebx, [rdi + r14]
    rbx = t2;

    // 0x1404e120c: mov r9d, ebx
    r9 = t2;

    // 0x1404e120f: sub ebx, r8d
    rbx = t2;

    // 0x1404e1212: sub ebx, r8d
    rbx = t2;

    // 0x1404e121b: and r9d, edx
    r9 = t3;

    // 0x1404e121e: and ebx, edx
    rbx = t4;

    // 0x1404e1220: mov edx, r14d
    rdx = t5;

    // 0x1404e1223: shr edx, 0x11
    rdx = t6;

    // 0x1404e1238: adc di, dx
    rdi = t7;

    // 0x1404e123b: sub edi, r8d
    rdi = t8;

    // 0x1404e123e: shl edi, 0x11
    rdi = t9;

    // 0x1404e1241: or edi, ebx
    rdi = t10;

    // 0x1404e1254: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2844;

    // 0x1404e127c: mov rdi, r13
    rdi = v12930;

    // 0x1404e1298: mov r9, rcx
    r9 = v12649;

    // 0x1404e12bb: imul rsi, r11
    rsi = v13217;

    // 0x1404e12d2: imul rdi, r14
    rdi = v13239;

    // 0x1404e12f3: mov r9, r10
    r9 = v13114;

    // 0x1404e131d: imul r8, r14
    r8 = v13297;

    // 0x1404e1324: imul rcx, r14
    rcx = v13207;

    // 0x1404e1355: mov rdx, rax
    rdx = v12703;

    // 0x1404e135f: imul r10, rax
    r10 = t11;

    // 0x1404e1375: mov rdi, rax
    rdi = v13421;

    // 0x1404e137c: add rsi, qword ptr [rbp - 0x38]
    rsi = t12;

    // 0x1404e138a: imul rax, rdx
    rax = t13;

    // 0x1404e138e: add rax, rbp
    rax = t14;

    // 0x1404e1391: add rax, -0x270
    rax = t15;

    // 0x1404e1397: sub rax, rsi
    rax = t16;

    // 0x1404e13a4: add rcx, rax
    rcx = t17;

    // 0x1404e13a7: mov rax, qword ptr [rbp - 0x258]
    rax = v2968;

    // 0x1404e13b4: imul rcx, rax
    rcx = v13476;

    // 0x1404e13b8: add rsi, r10
    rsi = t18;

    // 0x1404e13bb: add rsi, rcx
    rsi = t19;

    // 0x1404e13be: mov r8, rsi
    r8 = v13507;

    // 0x1404e13d2: mov rdi, qword ptr [rbp - 0x100]
    rdi = v2805;

    // 0x1404e13d9: mov rcx, rdi
    rcx = v13530;

    // 0x1404e13df: lea rdx, [r10 + rdi]
    rdx = t20;

    // 0x1404e13e3: and rdx, rsi
    rdx = t21;

    // 0x1404e13e6: mov rsi, rdi
    rsi = v13530;

    // 0x1404e13ed: shr r10, 0x24
    r10 = t22;

    // 0x1404e13f4: adc r10d, esi
    r10 = t23;

    // 0x1404e13f7: shl r10, 0x24
    r10 = t24;

    // 0x1404e13fb: or r10, rdx
    r10 = t25;

    // 0x1404e1405: mov rcx, r13
    rcx = v12930;

    // 0x1404e1408: sub rcx, r10
    rcx = t26;

    // 0x1404e140b: imul rcx, rax
    rcx = v13610;

    // 0x1404e1438: mov al, byte ptr [rax + r8]
    rax = t27;

    // 0x1404e1440: and al, 0x1f
    rax = t28;

    // 0x1404e1445: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v3252;

    // 0x1404e1455: mov rdx, rcx
    rdx = v13695;

    // 0x1404e1465: mov rdx, qword ptr [rbp - 0x250]
    rdx = v3228;

    // 0x1404e14a4: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3389;

    // 0x1404e14f3: mov r12, qword ptr [rbp - 0x158]
    r12 = v3439;

    // 0x1404e1552: mov rax, r12
    rax = v13964;

    // 0x1404e155f: mov r12, rax
    r12 = v14130;

    // 0x1404e1615: add rdx, rax
    rdx = v14388;

    // 0x1404e164d: mov r15, rdx
    r15 = v14405;

    // 0x1404e1736: mov r13, rdx
    r13 = v14846;

    // 0x1404e17f8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v14793;

    // 0x1404e1833: mov rax, qword ptr [rbp - 0x38]
    rax = v14775;

    // 0x1404e1846: mov rcx, qword ptr [rbp - 0x168]
    rcx = v14552;

    // 0x1404e1867: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14793;

    // 0x1404e189d: mov r15, qword ptr [rbp - 0x38]
    r15 = v15230;

    // 0x1404e18aa: mov r12, qword ptr [rbp - 0x158]
    r12 = v14846;

    // 0x1404e18cc: mov rsi, r12
    rsi = v15406;

    // 0x1404e18e3: mov r10, rsi
    r10 = v15489;

    // 0x1404e1955: mov r9, qword ptr [rbp - 0x160]
    r9 = v15157;

    // 0x1404e1a0c: mov r15, rdi
    r15 = v15873;

    // 0x1404e1b22: mov rbx, r10
    rbx = v16329;

    // 0x1404e1b41: mov rdx, qword ptr [rbp - 0x70]
    rdx = v13667;

    // 0x1404e1b45: and cl, dl
    rcx = t29;

    // 0x1404e1b47: lea eax, [rbx + rdx]
    rax = t30;

    // 0x1404e1b4a: mov rdi, rdx
    rdi = v16466;

    // 0x1404e1b4d: mov edx, eax
    rdx = t30;

    // 0x1404e1b4f: lea esi, [rcx + rcx]
    rsi = t31;

    // 0x1404e1b52: sub al, sil
    rax = t32;

    // 0x1404e1b55: and dl, 0x1f
    rdx = t33;

    // 0x1404e1b58: shr dil, 5
    rdi = t34;

    // 0x1404e1b5f: shr cl, 4
    rcx = t35;

    // 0x1404e1b65: adc bl, dil
    rbx = t36;

    // 0x1404e1b68: and al, 0x1f
    rax = t37;

    // 0x1404e1b6c: sbb bl, cl
    rbx = t38;

    // 0x1404e1b6e: shl bl, 5
    rbx = t39;

    // 0x1404e1b7b: mov r10, qword ptr [rbp - 0x60]
    r10 = v12709;

    // 0x1404e1b7f: mov rdi, r10
    rdi = v16569;

    // 0x1404e1b82: xor rdi, rsi
    rdi = v16567;

    // 0x1404e1b89: mov rcx, rdi
    rcx = v16580;

    // 0x1404e1b90: mov rdx, rdi
    rdx = v16580;

    // 0x1404e1b97: shr rdx, cl
    rdx = v16595;

    // 0x1404e1b9a: or bl, al
    rbx = t40;

    // 0x1404e1bb4: mov rsi, r10
    rsi = v16569;

    // 0x1404e1bb7: xor rsi, rax
    rsi = v16638;

    // 0x1404e1bbe: mov rcx, rsi
    rcx = v16649;

    // 0x1404e1bc5: mov rdi, rsi
    rdi = v16649;

    // 0x1404e1bf0: mov r8, r10
    r8 = v16569;

    // 0x1404e1bf3: xor r8, rdi
    r8 = v16706;

    // 0x1404e1bfa: mov rcx, r8
    rcx = v16717;

    // 0x1404e1c01: mov rsi, r8
    rsi = v16717;

    // 0x1404e1c1f: mov r8, r10
    r8 = v16569;

    // 0x1404e1c22: xor r8, rdi
    r8 = v16764;

    // 0x1404e1c29: mov rcx, r8
    rcx = v16775;

    // 0x1404e1c30: mov r9, r8
    r9 = v16775;

    // 0x1404e1c71: mov r9, r10
    r9 = v16569;

    // 0x1404e1c74: xor r9, rdi
    r9 = v16856;

    // 0x1404e1c7b: mov rcx, r9
    rcx = v16867;

    // 0x1404e1c82: mov r8, r9
    r8 = v16867;

    // 0x1404e1ca8: mov r9, rdx
    r9 = v16931;

    // 0x1404e1cb5: mov r14, qword ptr [rbp - 0x2c8]
    r14 = v3025;

    // 0x1404e1cbc: mov r8, r14
    r8 = v16937;

    // 0x1404e1cbf: xor r8, rdi
    r8 = v16935;

    // 0x1404e1cc6: mov rcx, r8
    rcx = v16948;

    // 0x1404e1ccd: mov rdx, r8
    rdx = v16948;

    // 0x1404e1cd4: shr rdx, cl
    rdx = v16963;

    // 0x1404e1cef: mov rdi, r14
    rdi = v16937;

    // 0x1404e1cf2: xor rdi, rsi
    rdi = v17006;

    // 0x1404e1cf9: mov rcx, rdi
    rcx = v17017;

    // 0x1404e1d00: mov r8, rdi
    r8 = v17017;

    // 0x1404e1d15: mov r13, qword ptr [rbp - 0xc8]
    r13 = v2844;

    // 0x1404e1d1f: mov r11, qword ptr [rbp - 0x198]
    r11 = v2998;

    // 0x1404e1d37: sub rsi, rax
    rsi = v17085;

    // 0x1404e1d3a: imul rsi, rcx
    rsi = v17087;

    // 0x1404e1d64: mov r9, r14
    r9 = v16937;

    // 0x1404e1d67: xor r9, r8
    r9 = v17135;

    // 0x1404e1d6e: mov rcx, r9
    rcx = v17146;

    // 0x1404e1d75: mov r10, r9
    r10 = v17146;

    // 0x1404e1db5: mov r9, r14
    r9 = v16937;

    // 0x1404e1db8: xor r9, r8
    r9 = v17231;

    // 0x1404e1dbf: mov rcx, r9
    rcx = v17242;

    // 0x1404e1dc6: mov r10, r9
    r10 = v17242;

    // 0x1404e1dd7: mov r8, r11
    r8 = v17065;

    // 0x1404e1e01: mov r11, rdi
    r11 = v17335;

    // 0x1404e1e0e: mov r9, r14
    r9 = v16937;

    // 0x1404e1e11: xor r9, rdi
    r9 = v17339;

    // 0x1404e1e18: mov rcx, r9
    rcx = v17350;

    // 0x1404e1e1f: mov r10, r9
    r10 = v17350;

    // 0x1404e1e45: add rsi, rax
    rsi = v17095;

    // 0x1404e1e48: mov rcx, r10
    rcx = v17410;

    // 0x1404e1e5f: add rbx, rsi
    rbx = v17428;

    // 0x1404e1e6c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2805;

    // 0x1404e1e73: mov r8, rsi
    r8 = v17470;

    // 0x1404e1e7d: mov rcx, r8
    rcx = v17481;

    // 0x1404e1e84: mov rdi, r8
    rdi = v17481;

    // 0x1404e1e98: mov r10, rsi
    r10 = v17470;

    // 0x1404e1e9b: mov r11, rsi
    r11 = v17470;

    // 0x1404e1ea5: mov rcx, r10
    rcx = v17523;

    // 0x1404e1eac: mov rsi, r10
    rsi = v17523;

    // 0x1404e1eb3: shr rsi, cl
    rsi = v17538;

    // 0x1404e1ede: mov r8, r11
    r8 = v17514;

    // 0x1404e1ee8: mov rcx, r8
    rcx = v17601;

    // 0x1404e1eef: mov r9, r8
    r9 = v17601;

    // 0x1404e1f1a: mov r9, r11
    r9 = v17514;

    // 0x1404e1f24: mov rcx, r9
    rcx = v17668;

    // 0x1404e1f2b: mov r10, r9
    r10 = v17668;

    // 0x1404e1f52: mov r12, qword ptr [rbp - 0x48]
    r12 = v13421;

    // 0x1404e1f6e: imul rax, r8
    rax = v17744;

    // 0x1404e1f89: mov r8, r11
    r8 = v17514;

    // 0x1404e1f93: mov rcx, r8
    rcx = v17803;

    // 0x1404e1f9a: mov r9, r8
    r9 = v17803;

    // 0x1404e1fb5: mov rcx, r9
    rcx = v17843;

    // 0x1404e1fd5: mov r14, qword ptr [rbp - 0x40]
    r14 = v12690;

    // 0x1404e1fd9: mov r9, r14
    r9 = v17891;

    // 0x1404e1fdc: xor r9, r8
    r9 = t41;

    // 0x1404e1fdf: imul r9, r8
    r9 = t42;

    // 0x1404e1fe3: mov rcx, r9
    rcx = v17902;

    // 0x1404e1fe6: shr rcx, 0x3c
    rcx = t43;

    // 0x1404e1fea: mov rdi, r9
    rdi = v17902;

    // 0x1404e1fed: shr rdi, 0x20
    rdi = t44;

    // 0x1404e1ff1: shr rdi, cl
    rdi = t45;

    // 0x1404e1ffe: mov r11, r14
    r11 = v17891;

    // 0x1404e2001: mov r15, r14
    r15 = v17891;

    // 0x1404e2004: xor r11, r10
    r11 = t46;

    // 0x1404e2007: imul r11, r10
    r11 = t47;

    // 0x1404e200b: mov rcx, r11
    rcx = v17944;

    // 0x1404e200e: shr rcx, 0x3c
    rcx = t48;

    // 0x1404e2012: mov r14, r11
    r14 = v17944;

    // 0x1404e2015: shr r14, 0x20
    r14 = t49;

    // 0x1404e2019: shr r14, cl
    r14 = t50;

    // 0x1404e201c: xor rdi, r9
    rdi = t51;

    // 0x1404e201f: imul rdi, r8
    rdi = t52;

    // 0x1404e2023: xor r14, r11
    r14 = t53;

    // 0x1404e2026: imul r14, r10
    r14 = t54;

    // 0x1404e202a: xor r14, rdi
    r14 = t55;

    // 0x1404e2037: xor r9, r14
    r9 = t56;

    // 0x1404e2044: mov r10, r15
    r10 = v17935;

    // 0x1404e2047: xor r10, r8
    r10 = t57;

    // 0x1404e204a: imul r10, r8
    r10 = t58;

    // 0x1404e204e: mov rcx, r10
    rcx = v18022;

    // 0x1404e2051: shr rcx, 0x3c
    rcx = t59;

    // 0x1404e2055: mov r11, r10
    r11 = v18022;

    // 0x1404e2058: shr r11, 0x20
    r11 = t60;

    // 0x1404e205c: shr r11, cl
    r11 = t61;

    // 0x1404e205f: xor r11, r10
    r11 = t62;

    // 0x1404e2062: imul r11, r8
    r11 = t63;

    // 0x1404e2066: xor r11, rdi
    r11 = t64;

    // 0x1404e2073: xor rcx, r11
    rcx = t65;

    // 0x1404e2081: mov r11, qword ptr [rbp - 0xb8]
    r11 = v13124;

    // 0x1404e208b: lea rdx, [rax + rsi]
    rdx = v17765;

    // 0x1404e20a7: imul r8, r10
    r8 = v18116;

    // 0x1404e20ab: or rcx, r9
    rcx = t66;

    // 0x1404e20ae: sete r9b
    r9 = t67;

    // 0x1404e20b2: and r9b, r11b
    r9 = t68;

    // 0x1404e20bf: mov r11, r15
    r11 = v17935;

    // 0x1404e20c2: xor r11, r10
    r11 = t69;

    // 0x1404e20c5: imul r11, r10
    r11 = t70;

    // 0x1404e20c9: mov rcx, r11
    rcx = v18168;

    // 0x1404e20cc: shr rcx, 0x3c
    rcx = t71;

    // 0x1404e20d0: mov r14, r11
    r14 = v18168;

    // 0x1404e20d3: shr r14, 0x20
    r14 = t72;

    // 0x1404e20d7: shr r14, cl
    r14 = t73;

    // 0x1404e20da: xor r14, r11
    r14 = t74;

    // 0x1404e20dd: imul r14, r10
    r14 = t75;

    // 0x1404e20e1: xor r14, rdi
    r14 = t76;

    // 0x1404e20f4: sete r10b
    r10 = t77;

    // 0x1404e20f8: mov r13, r10
    r13 = v18232;

    // 0x1404e2105: mov r11, r15
    r11 = v17935;

    // 0x1404e2108: xor r11, r10
    r11 = t78;

    // 0x1404e210b: imul r11, r10
    r11 = t79;

    // 0x1404e210f: mov rcx, r11
    rcx = v18247;

    // 0x1404e2112: shr rcx, 0x3c
    rcx = t80;

    // 0x1404e2116: mov r14, r11
    r14 = v18247;

    // 0x1404e2119: shr r14, 0x20
    r14 = t81;

    // 0x1404e211d: shr r14, cl
    r14 = t82;

    // 0x1404e2120: movzx ecx, r9b
    rcx = t83;

    // 0x1404e2124: and r13d, ecx
    r13 = t84;

    // 0x1404e2127: xor r14, r11
    r14 = t85;

    // 0x1404e212a: imul r14, r10
    r14 = t86;

    // 0x1404e212e: xor r14, rdi
    r14 = t87;

    // 0x1404e2138: mov rcx, r14
    rcx = v18299;

    // 0x1404e213b: sub rcx, rbx
    rcx = t88;

    // 0x1404e213e: sub rcx, rax
    rcx = t89;

    // 0x1404e2141: sub rcx, rsi
    rcx = v18327;

    // 0x1404e2144: sub rcx, r8
    rcx = t90;

    // 0x1404e2151: add rax, rcx
    rax = t91;

    // 0x1404e215e: imul rax, r13
    rax = t92;

    // 0x1404e2166: add rdx, rax
    rdx = t93;

    // 0x1404e2170: mov eax, dword ptr [rbp - 0x68]
    rax = t94;

    // 0x1404e2173: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12621;

    // 0x1404e2177: sub rsi, rax
    rsi = t95;

    // 0x1404e217a: or r12, qword ptr [rbp - 0x50]
    r12 = v17752;

    // 0x1404e217e: mov rcx, r12
    rcx = v18424;

    // 0x1404e2185: mov r9, qword ptr [rbp - 0x10]
    r9 = v17067;

    // 0x1404e218c: mov rbx, qword ptr [rbp - 0x70]
    rbx = v17381;

    // 0x1404e2190: or rcx, rbx
    rcx = v18446;

    // 0x1404e2193: imul rcx, rsi
    rcx = v18416;

    // 0x1404e2197: mov r8, qword ptr [rbp - 0x138]
    r8 = v12636;

    // 0x1404e219e: mov rdx, r8
    rdx = v18466;

    // 0x1404e21a1: sub rdx, rax
    rdx = t96;

    // 0x1404e21a4: add rax, rcx
    rax = t97;

    // 0x1404e21a7: sub rdx, rcx
    rdx = t98;

    // 0x1404e21aa: sub rsi, rcx
    rsi = t99;

    // 0x1404e21ad: imul rdx, qword ptr [rbp - 0x38]
    rdx = v18486;

    // 0x1404e21b2: add rax, rdx
    rax = t100;

    // 0x1404e21b5: mov rcx, rsi
    rcx = v18494;

    // 0x1404e21b8: sub rcx, rdx
    rcx = t101;

    // 0x1404e21bb: imul rcx, r13
    rcx = t102;

    // 0x1404e21bf: add rcx, rax
    rcx = t103;

    // 0x1404e21d0: and rax, r8
    rax = t104;

    // 0x1404e21d3: add rax, rax
    rax = t105;

    // 0x1404e21e0: lea rdx, [r8 + rcx]
    rdx = t106;

    // 0x1404e21e4: mov rdi, rdx
    rdi = v18566;

    // 0x1404e21e7: sub rdx, rax
    rdx = t107;

    // 0x1404e21f4: and rdi, rax
    rdi = t108;

    // 0x1404e21f7: mov rsi, r8
    rsi = v18466;

    // 0x1404e21fa: shr rsi, 0x2a
    rsi = t109;

    // 0x1404e21fe: shr r8, 0x29
    r8 = t110;

    // 0x1404e2202: and r8d, 0x126ea9
    r8 = t111;

    // 0x1404e220c: adc esi, 0
    rsi = t112;

    // 0x1404e220f: and rdx, rax
    rdx = t113;

    // 0x1404e2215: sbb esi, r8d
    rsi = t114;

    // 0x1404e2218: add esi, 0x293754
    rsi = t115;

    // 0x1404e221e: shl rsi, 0x2a
    rsi = t116;

    // 0x1404e2222: or rsi, rdx
    rsi = t117;

    // 0x1404e2225: mov rcx, qword ptr [rbp - 0x98]
    rcx = v12634;

    // 0x1404e222c: mov r11, rcx
    r11 = v18675;

    // 0x1404e222f: sub r11, rsi
    r11 = t118;

    // 0x1404e2232: mov rax, r11
    rax = v18679;

    // 0x1404e2235: imul rax, r9
    rax = v18687;

    // 0x1404e2239: add rsi, rax
    rsi = t119;

    // 0x1404e2246: imul rdi, rcx
    rdi = t120;

    // 0x1404e224a: sub rdi, rsi
    rdi = t121;

    // 0x1404e2251: add rax, rdi
    rax = v18689;

    // 0x1404e2254: sub r11, rax
    r11 = t122;

    // 0x1404e2257: mov r8, qword ptr [rbp - 0x180]
    r8 = v3213;

    // 0x1404e225e: mov rcx, r8
    rcx = v18735;

    // 0x1404e226f: mov rax, rcx
    rax = v18739;

    // 0x1404e2275: mov r9, rax
    r9 = v18750;

    // 0x1404e2280: imul r11, r12
    r11 = v18727;

    // 0x1404e229e: mov r10, rdx
    r10 = v18785;

    // 0x1404e22a1: add rax, r9
    rax = v18755;

    // 0x1404e22a7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v13590;

    // 0x1404e22ae: mov rdx, qword ptr [rbp - 0x130]
    rdx = v13618;

    // 0x1404e22b5: mov r8, qword ptr [rbp - 0x148]
    r8 = v16609;

    // 0x1404e22eb: mov r14, rax
    r14 = v18791;

    // 0x1404e22f2: mov r9, rax
    r9 = v18791;

    // 0x1404e2335: mov rdx, rax
    rdx = v18791;

    // 0x1404e2387: mov r9, qword ptr [rbp - 0xc0]
    r9 = v13507;

    // 0x1404e238e: movzx r9d, byte ptr [r8 + r9]
    r9 = t123;

    // 0x1404e239d: mov r15, qword ptr [rbp - 0x198]
    r15 = v18392;

    // 0x1404e23a4: lea r15, [r8 + r15 + 0xe8d3d]
    r15 = t124;

    // 0x1404e23b3: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v2673;

    // 0x1404e23c0: mov r15, qword ptr [rbp - 0x18]
    r15 = v18528;

    // 0x1404e23ed: add rdi, rsi
    rdi = v18693;

    // 0x1404e23f0: add rdi, r11
    rdi = t125;

    // 0x1404e23fd: imul rax, qword ptr [rbp - 0x98]
    rax = t126;

    // 0x1404e2405: mov rcx, r12
    rcx = v19229;

    // 0x1404e2408: sub rcx, rdi
    rcx = t127;

    // 0x1404e240b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v18124;

    // 0x1404e240f: imul rcx, rsi
    rcx = v19260;

    // 0x1404e2413: sub rax, rdi
    rax = t128;

    // 0x1404e2416: sub rax, rcx
    rax = t129;

    // 0x1404e2419: add rcx, rdi
    rcx = t130;

    // 0x1404e241c: mov r14, qword ptr [rbp - 0x20]
    r14 = v18281;

    // 0x1404e2420: imul rax, r14
    rax = t131;

    // 0x1404e2424: add rcx, rax
    rcx = t132;

    // 0x1404e242b: mov rax, qword ptr [rbp - 0x1a8]
    rax = v17209;

    // 0x1404e2432: or rax, qword ptr [rbp - 0x258]
    rax = v19323;

    // 0x1404e2439: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v17122;

    // 0x1404e2447: mov r10, qword ptr [rbp - 0x28]
    r10 = v18424;

    // 0x1404e2451: mov rsi, r10
    rsi = v19343;

    // 0x1404e245b: or rcx, r14
    rcx = t133;

    // 0x1404e245e: or rcx, rax
    rcx = t134;

    // 0x1404e2461: imul rcx, qword ptr [rbp - 0xf8]
    rcx = t135;

    // 0x1404e2473: mov r10, qword ptr [rbp - 8]
    r10 = v12557;

    // 0x1404e247b: add rcx, rax
    rcx = t136;

    // 0x1404e24a3: mov rbx, qword ptr [rbp - 0x10]
    rbx = v17067;

    // 0x1404e24a7: or rsi, rbx
    rsi = v19357;

    // 0x1404e24aa: mov r13, qword ptr [rbp - 0x70]
    r13 = v17381;

    // 0x1404e24ae: or rsi, r13
    rsi = v19436;

    // 0x1404e24b1: mov r11, qword ptr [rbp - 0x68]
    r11 = v12664;

    // 0x1404e24b5: lea rdi, [rcx + r11]
    rdi = t137;

    // 0x1404e24b9: imul rsi, rdi
    rsi = v19454;

    // 0x1404e24c7: imul r8, r11
    r8 = t138;

    // 0x1404e24cb: add r8, rcx
    r8 = t139;

    // 0x1404e24ce: sub r8, rsi
    r8 = t140;

    // 0x1404e24d1: add rsi, rax
    rsi = t141;

    // 0x1404e24de: add rdi, rsi
    rdi = t142;

    // 0x1404e24e1: imul r8, r14
    r8 = t143;

    // 0x1404e24e5: add rdi, r8
    rdi = t144;

    // 0x1404e24e8: mov rcx, qword ptr [rbp - 0x160]
    rcx = v16437;

    // 0x1404e24ef: add rcx, r9
    rcx = t145;

    // 0x1404e24f2: mov rax, qword ptr [rbp - 0x168]
    rax = v16112;

    // 0x1404e24f9: and eax, r9d
    rax = t146;

    // 0x1404e24fc: add eax, eax
    rax = t147;

    // 0x1404e24fe: sub rcx, rax
    rcx = t148;

    // 0x1404e251c: and rcx, r15
    rcx = t149;

    // 0x1404e251f: or rcx, rax
    rcx = v19560;

    // 0x1404e252c: imul rax, rcx
    rax = t150;

    // 0x1404e2530: mov rsi, r10
    rsi = v19390;

    // 0x1404e2533: add rsi, r9
    rsi = t151;

    // 0x1404e2536: mov rcx, qword ptr [rbp - 0x140]
    rcx = v10217;

    // 0x1404e253d: and ecx, r9d
    rcx = t152;

    // 0x1404e2540: add ecx, ecx
    rcx = t153;

    // 0x1404e2542: mov r8, rsi
    r8 = v19582;

    // 0x1404e2545: mov r14, rsi
    r14 = v19582;

    // 0x1404e2548: sub r8, rcx
    r8 = t154;

    // 0x1404e2555: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3213;

    // 0x1404e255c: mov rcx, rdx
    rcx = v19623;

    // 0x1404e2563: add rax, rcx
    rax = v19576;

    // 0x1404e2566: imul rax, rbx
    rax = v19631;

    // 0x1404e256a: mov rbx, qword ptr [rbp - 0x90]
    rbx = v12724;

    // 0x1404e2571: add rbx, rax
    rbx = v19639;

    // 0x1404e2574: mov r10, rcx
    r10 = v19627;

    // 0x1404e2577: sub r10, rax
    r10 = t155;

    // 0x1404e2580: seta r11b
    r11 = t156;

    // 0x1404e2584: mov r9, qword ptr [rbp - 0x1b8]
    r9 = v2673;

    // 0x1404e2595: sbb r11d, 0
    r11 = t157;

    // 0x1404e2599: and r8, r15
    r8 = t158;

    // 0x1404e259c: shl r11, 0x24
    r11 = t159;

    // 0x1404e25a0: or r8, r11
    r8 = t160;

    // 0x1404e25ad: imul rdi, r8
    rdi = t161;

    // 0x1404e25b1: add rdi, r10
    rdi = t162;

    // 0x1404e25b8: mov r14, r13
    r14 = v19443;

    // 0x1404e25bb: add rax, rdi
    rax = v19639;

    // 0x1404e25be: sub rcx, rax
    rcx = t163;

    // 0x1404e25c1: add rcx, r12
    rcx = t164;

    // 0x1404e25c7: mov r8, rdx
    r8 = v19623;

    // 0x1404e25dc: sub rsi, rax
    rsi = t163;

    // 0x1404e25df: sub rdx, rax
    rdx = t163;

    // 0x1404e25e2: add rdi, rbx
    rdi = v19645;

    // 0x1404e25e5: imul rsi, qword ptr [rbp - 0x28]
    rsi = v19794;

    // 0x1404e25ea: sub rcx, rsi
    rcx = t165;

    // 0x1404e25ed: sub rdx, rsi
    rdx = t166;

    // 0x1404e25f0: add rdi, rsi
    rdi = t167;

    // 0x1404e25f3: imul rcx, qword ptr [rbp - 0x38]
    rcx = v19822;

    // 0x1404e25f8: sub rdx, rcx
    rdx = t168;

    // 0x1404e25fb: add rdi, rcx
    rdi = t169;

    // 0x1404e25fe: imul rdx, qword ptr [rbp - 0x20]
    rdx = t170;

    // 0x1404e2603: add rdi, rdx
    rdi = t171;

    // 0x1404e2617: mov rax, qword ptr [rbp - 0x260]
    rax = v2818;

    // 0x1404e2637: mov rsi, rcx
    rsi = v19910;

    // 0x1404e263e: mov rcx, rax
    rcx = v19891;

    // 0x1404e2659: mov r9, qword ptr [rbp - 0x178]
    r9 = v3148;

    // 0x1404e267b: add rcx, rsi
    rcx = v19952;

    // 0x1404e267e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v17067;

    // 0x1404e2682: imul rcx, rsi
    rcx = v19954;

    // 0x1404e26ae: mov r13, qword ptr [rbp - 0x88]
    r13 = v12703;

    // 0x1404e26b5: imul r8, r13
    r8 = t172;

    // 0x1404e26c3: imul rcx, r13
    rcx = t173;

    // 0x1404e26ce: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2805;

    // 0x1404e26d5: sub r13, rcx
    r13 = t174;

    // 0x1404e26e2: add r15, r13
    r15 = t175;

    // 0x1404e26e5: mov rax, rsi
    rax = v19962;

    // 0x1404e26e8: imul r15, rsi
    r15 = v20053;

    // 0x1404e2705: add rbx, rsi
    rbx = v20073;

    // 0x1404e2708: imul rbx, rax
    rbx = v20075;

    // 0x1404e2713: mov rdx, qword ptr [rbp - 0x268]
    rdx = v2831;

    // 0x1404e2728: mov rdi, rax
    rdi = v20100;

    // 0x1404e274f: add rdi, rax
    rdi = v20131;

    // 0x1404e275a: sub rax, rdi
    rax = v20131;

    // 0x1404e275d: add r11, rax
    r11 = v20151;

    // 0x1404e276e: add r10, rax
    r10 = v20151;

    // 0x1404e278c: mov rax, rcx
    rax = v20041;

    // 0x1404e278f: add rax, r15
    rax = t176;

    // 0x1404e2799: sub r8, rax
    r8 = t177;

    // 0x1404e27a6: add rcx, r8
    rcx = t178;

    // 0x1404e27a9: add rcx, r9
    rcx = t179;

    // 0x1404e27b0: add r15, rcx
    r15 = v20063;

    // 0x1404e27b3: sub r13, r15
    r13 = t180;

    // 0x1404e27d5: sub r15, r8
    r15 = v20277;

    // 0x1404e27d8: imul r15, qword ptr [rbp - 0x50]
    r15 = v20279;

    // 0x1404e27dd: add r15, r8
    r15 = v20287;

    // 0x1404e27e0: mov r8, qword ptr [rbp - 0x158]
    r8 = v17843;

    // 0x1404e27fc: mov r8, qword ptr [rbp - 0x150]
    r8 = v18299;

    // 0x1404e2803: sub r8, r15
    r8 = t181;

    // 0x1404e2806: sub r8, r12
    r8 = v20325;

    // 0x1404e2813: add rax, r8
    rax = t182;

    // 0x1404e281a: mov rax, qword ptr [rbp - 8]
    rax = v19997;

    // 0x1404e2841: mov rdx, qword ptr [rbp - 0x28]
    rdx = v18424;

    // 0x1404e2845: mov r8, r13
    r8 = v20255;

    // 0x1404e2848: imul r8, rdx
    r8 = v20414;

    // 0x1404e2850: sub rsi, rax
    rsi = v20379;

    // 0x1404e2860: imul r13, rdx
    r13 = v20441;

    // 0x1404e2864: mov rax, qword ptr [rbp - 0x30]
    rax = v13350;

    // 0x1404e2868: mov r9, qword ptr [rbp - 0x100]
    r9 = v20198;

    // 0x1404e286f: sub rax, r9
    rax = t183;

    // 0x1404e2872: sub rax, r8
    rax = t184;

    // 0x1404e2875: sub rax, rcx
    rax = v20465;

    // 0x1404e2878: mov rbx, qword ptr [rbp - 0x38]
    rbx = v18124;

    // 0x1404e287c: imul rax, rbx
    rax = v20473;

    // 0x1404e2894: imul r14, rbx
    r14 = v20508;

    // 0x1404e28a8: mov r8, qword ptr [rbp - 0x98]
    r8 = v19343;

    // 0x1404e28b3: sub r10, r11
    r10 = v20173;

    // 0x1404e28b6: mov rdx, qword ptr [rbp - 0x20]
    rdx = v18281;

    // 0x1404e28c8: imul rsi, qword ptr [rbp - 0x40]
    rsi = t185;

    // 0x1404e28cd: imul rsi, rdx
    rsi = t186;

    // 0x1404e28d1: mov rax, qword ptr [rbp - 0xc8]
    rax = v20026;

    // 0x1404e28d8: sub rax, r9
    rax = t187;

    // 0x1404e28db: sub rax, qword ptr [rbp - 0x48]
    rax = t188;

    // 0x1404e28df: sub rax, rcx
    rax = v20578;

    // 0x1404e28e2: sub rax, qword ptr [rbp - 0x30]
    rax = t189;

    // 0x1404e28e6: imul rax, rdx
    rax = t190;

    // 0x1404e28f1: mov rax, qword ptr [rbp - 0x18]
    rax = v20343;

    // 0x1404e28f5: imul rax, rdx
    rax = t191;

    // 0x1404e28fd: imul rbx, rdx
    rbx = t192;

    // 0x1404e2901: or rdx, r8
    rdx = t193;

    // 0x1404e2904: mov r8, qword ptr [rbp - 0x180]
    r8 = v19893;

    // 0x1404e290b: mov r9, qword ptr [rbp - 0x90]
    r9 = v19964;

    // 0x1404e2912: add r8, r9
    r8 = v20647;

    // 0x1404e2915: mov rax, qword ptr [rbp - 0x68]
    rax = v19910;

    // 0x1404e291c: mov r9, qword ptr [rbp - 8]
    r9 = v20364;

    // 0x1404e2920: add r8, r9
    r8 = v20649;

    // 0x1404e2923: sub rax, r9
    rax = v20659;

    // 0x1404e2926: imul rax, rdx
    rax = t194;

    // 0x1404e292a: add rax, r8
    rax = t195;

    // 0x1404e292d: mov r8, qword ptr [rbp - 0x1b8]
    r8 = v2673;

    // 0x1404e2951: mov rax, qword ptr [rbp - 0x10]
    rax = v20108;

    // 0x1404e2955: add rax, rdx
    rax = v20714;

    // 0x1404e2958: add rdi, rax
    rdi = v20720;

    // 0x1404e295b: add rdi, r11
    rdi = v20540;

    // 0x1404e295e: add rdi, r10
    rdi = v20554;

    // 0x1404e2968: add rsi, qword ptr [rbp - 0x40]
    rsi = t196;

    // 0x1404e2973: add rcx, qword ptr [rbp - 0x100]
    rcx = v20198;

    // 0x1404e297a: add rcx, qword ptr [rbp - 0x48]
    rcx = t197;

    // 0x1404e297e: add rcx, qword ptr [rbp - 0x30]
    rcx = t198;

    // 0x1404e2982: add rcx, qword ptr [rbp - 0xc8]
    rcx = t199;

    // 0x1404e2990: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12608;

    // 0x1404e299a: add r15, r12
    r15 = v20827;

    // 0x1404e29aa: add rax, qword ptr [rbp - 0x18]
    rax = t200;

    // 0x1404e2a01: add rax, qword ptr [rbp - 0xe8]
    rax = v12651;

    // 0x1404e2a0f: add rax, qword ptr [rbp - 0x178]
    rax = v20941;

    // 0x1404e2a1c: add rax, rbx
    rax = t201;

    // 0x1404e2a29: add rcx, rax
    rcx = t202;

    // 0x1404e2a2c: add rcx, qword ptr [rbp - 0x148]
    rcx = t203;

    // 0x1404e2a33: mov r12, r8
    r12 = v20697;

    // 0x1404e2a3d: pop rbp
    rbp = v2057;

    // 0x1403a655e: mov rsp, r12
    rsp = v20999;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19162;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19304;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v19396;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v19504;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19870;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v20689;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v20744;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v20763;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v20806;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003ee57: mov rsi, rcx
    rsi = v21027;

    // 0x14003ee64: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14003ee6e: mov r10, rdx
    r10 = v21083;

    // 0x14003ee71: imul r10, r9
    r10 = t204;

    // 0x14003ee75: mov rbx, r10
    rbx = v21169;

    // 0x14003ee78: shr rbx, 0x20
    rbx = t205;

    // 0x14003ee7c: mov rcx, r10
    rcx = v21169;

    // 0x14003ee7f: shr rcx, 0x3c
    rcx = t206;

    // 0x14003ee83: shr rbx, cl
    rbx = t207;

    // 0x14003ee86: xor rbx, r10
    rbx = t208;

    // 0x14003ee89: imul rbx, r9
    rbx = t209;

    // 0x14003ee8d: xor rbx, rdx
    rbx = t210;

    // 0x14003ee93: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14003eea6: imul rcx, rbx
    rcx = t211;

    // 0x14003eeb4: xor rdi, rdx
    rdi = t212;

    // 0x14003eeb7: xor rdi, rcx
    rdi = t213;

    // 0x14003eeba: imul rbx, rax
    rbx = t214;

    // 0x14003eec5: sub rax, rbx
    rax = t215;

    // 0x14003eec8: mov rcx, rdi
    rcx = v21244;

    // 0x14003eecb: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t216;
    *(uint8_t*)0x7fff001fee4e = t217;
    *(uint8_t*)0x7fff001fee4d = t218;
    *(uint8_t*)0x7fff001fee4c = t219;
    *(uint8_t*)0x7fff001fee4b = t220;
    *(uint8_t*)0x7fff001fee4a = t221;
    *(uint8_t*)0x7fff001fee49 = t222;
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
    *(uint8_t*)0x7fff001fee77 = t223;
    *(uint8_t*)0x7fff001fee76 = t224;
    *(uint8_t*)0x7fff001fee75 = t225;
    *(uint8_t*)0x7fff001fee74 = t226;
    *(uint8_t*)0x7fff001fee73 = t227;
    *(uint8_t*)0x7fff001fee72 = t228;
    *(uint8_t*)0x7fff001fee71 = t229;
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
    *(uint8_t*)0x7fff001fee97 = t230;
    *(uint8_t*)0x7fff001fee96 = t231;
    *(uint8_t*)0x7fff001fee95 = t232;
    *(uint8_t*)0x7fff001fee94 = t233;
    *(uint8_t*)0x7fff001fee93 = t234;
    *(uint8_t*)0x7fff001fee92 = t235;
    *(uint8_t*)0x7fff001fee91 = t236;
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
    *(uint8_t*)0x7fff001feecf = t237;
    *(uint8_t*)0x7fff001feece = t238;
    *(uint8_t*)0x7fff001feecd = t239;
    *(uint8_t*)0x7fff001feecc = t240;
    *(uint8_t*)0x7fff001feecb = t241;
    *(uint8_t*)0x7fff001feeca = t242;
    *(uint8_t*)0x7fff001feec9 = t243;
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
    *(uint8_t*)0x7fff001fee27 = t244;
    *(uint8_t*)0x7fff001fee26 = t245;
    *(uint8_t*)0x7fff001fee25 = t246;
    *(uint8_t*)0x7fff001fee24 = t247;
    *(uint8_t*)0x7fff001fee23 = t248;
    *(uint8_t*)0x7fff001fee22 = t249;
    *(uint8_t*)0x7fff001fee21 = t250;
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
    *(uint8_t*)0x7fff001fef2f = t251;
    *(uint8_t*)0x7fff001fef2e = t252;
    *(uint8_t*)0x7fff001fef2d = t253;
    *(uint8_t*)0x7fff001fef2c = t254;
    *(uint8_t*)0x7fff001fef2b = t255;
    *(uint8_t*)0x7fff001fef2a = t256;
    *(uint8_t*)0x7fff001fef29 = t257;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t258;
    *(uint8_t*)0x7fff001fef3e = t259;
    *(uint8_t*)0x7fff001fef3d = t260;
    *(uint8_t*)0x7fff001fef3c = t261;
    *(uint8_t*)0x7fff001fef3b = t262;
    *(uint8_t*)0x7fff001fef3a = t263;
    *(uint8_t*)0x7fff001fef39 = t264;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t265;
    *(uint8_t*)0x7fff001fef46 = t266;
    *(uint8_t*)0x7fff001fef45 = t267;
    *(uint8_t*)0x7fff001fef44 = t268;
    *(uint8_t*)0x7fff001fef43 = t269;
    *(uint8_t*)0x7fff001fef42 = t270;
    *(uint8_t*)0x7fff001fef41 = t271;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t272;
    *(uint8_t*)0x7fff001fef66 = t273;
    *(uint8_t*)0x7fff001fef65 = t274;
    *(uint8_t*)0x7fff001fef64 = t275;
    *(uint8_t*)0x7fff001fef63 = t276;
    *(uint8_t*)0x7fff001fef62 = t277;
    *(uint8_t*)0x7fff001fef61 = t278;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t279;
    *(uint8_t*)0x7fff001fef96 = t280;
    *(uint8_t*)0x7fff001fef95 = t281;
    *(uint8_t*)0x7fff001fef94 = t282;
    *(uint8_t*)0x7fff001fef93 = t283;
    *(uint8_t*)0x7fff001fef92 = t284;
    *(uint8_t*)0x7fff001fef91 = t285;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t286;
    *(uint8_t*)0x7fff001fef9e = t287;
    *(uint8_t*)0x7fff001fef9d = t288;
    *(uint8_t*)0x7fff001fef9c = t289;
    *(uint8_t*)0x7fff001fef9b = t290;
    *(uint8_t*)0x7fff001fef9a = t291;
    *(uint8_t*)0x7fff001fef99 = t292;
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
    *(uint8_t*)0x7fff001fefb7 = t293;
    *(uint8_t*)0x7fff001fefb6 = t294;
    *(uint8_t*)0x7fff001fefb5 = t295;
    *(uint8_t*)0x7fff001fefb4 = t296;
    *(uint8_t*)0x7fff001fefb3 = t297;
    *(uint8_t*)0x7fff001fefb2 = t298;
    *(uint8_t*)0x7fff001fefb1 = t299;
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

    // 0x1403baa3d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1402274dc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1402274ed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1404df647: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1404df655: mov qword ptr [rbp - 0x1b8], r12
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x7f;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x1f;
    *(uint8_t*)0x7fff001fec79 = 0xee;
    *(uint64_t*)0x7fff001fec78 = v2673;

    // 0x1404df661: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x1404df670: mov qword ptr [rbp - 0x260], rdx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v2818;

    // 0x1404df67f: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v2831;

    // 0x1404df69e: mov qword ptr [rbp - 0x2b0], r9
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x4;
    *(uint64_t*)0x7fff001feb80 = v2850;

    // 0x1404df6b3: mov qword ptr [rbp - 0x2b8], rsi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v2879;

    // 0x1404df6ba: cmp rax, r9
    *(bytes<0>*)<sym> = 0x1c;

    // 0x1404df6c9: mov qword ptr [rbp - 0x2a8], rbx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x60;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x4;
    *(uint64_t*)0x7fff001feb88 = v2922;

    // 0x1404df6dc: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v2844;

    // 0x1404df6e3: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8fc8369fcb9b9ae3;

    // 0x1404df6ea: mov qword ptr [rbp - 0x258], rsi
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v2968;

    // 0x1404df6fd: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8fc8369fcb9b9ae4;

    // 0x1404df707: mov qword ptr [rbp - 0x198], rsi
    *(uint64_t*)0x7fff001fec98 = v2998;

    // 0x1404df73a: mov qword ptr [rbp - 0x2c8], rdi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v3025;

    // 0x1404df7b2: mov qword ptr [rbp - 0x1f0], rdx
    *(uint64_t*)0x7fff001fec40 = v3173;

    // 0x1404df7da: mov qword ptr [rbp - 0x180], rax
    *(uint64_t*)0x7fff001fecb0 = v3213;

    // 0x1404df7f6: mov qword ptr [rbp - 0x170], rax
    *(uint64_t*)0x7fff001fecc0 = v3234;

    // 0x1404df802: mov qword ptr [rbp - 0x2c0], rax
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v3252;

    // 0x1404df81c: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v3148;

    // 0x1404df84b: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x1f;
    *(uint8_t*)0x7fff001feb94 = 0xff;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x1f;
    *(uint8_t*)0x7fff001feb91 = 0xe7;
    *(uint64_t*)0x7fff001feb90 = v3354;

    // 0x1404df85d: mov dword ptr [rbp - 0x1a8], eax
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x1404df868: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v3389;

    // 0x1404df872: mov dword ptr [rbp - 0x150], ecx
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1404df87d: mov dword ptr [rbp - 0x1a0], eax
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x1404df888: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v3439;

    // 0x1404df892: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1404df89d: mov dword ptr [rbp - 0x1b0], ecx
    *(uint32_t*)0x7fff001fec80 = 0x0;

    // 0x1404df8a8: mov dword ptr [rbp - 0x168], ecx
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x1404df8d8: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1404df8e7: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3572;

    // 0x1404df8f6: mov qword ptr [rbp - 0x1e8], r13
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3592;

    // 0x1404df904: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3610;

    // 0x1404df91f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3653;

    // 0x1404df93d: cmp r8b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404df948: cmp r14b, cl
    *(bytes<0>*)<sym> = 0xfa;

    // 0x1404df952: cmp r14b, r10b
    *(bytes<0>*)<sym> = 0xfa;

    // 0x1404df968: mov qword ptr [rbp - 0x250], rdi
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3228;

    // 0x1404df997: cmp word ptr [rbp - 0x1a8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404df9a5: cmp dx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404df9d8: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3996;

    // 0x1404df9ed: cmp word ptr [rbp - 0x150], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404df9fd: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfa11: cmp bx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfa24: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfa7c: cmp word ptr [rbp - 0x160], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfa91: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfaa0: cmp r8w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfab4: test r13d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfb4e: cmp word ptr [rbp - 0x18], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfb5c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4605;

    // 0x1404dfb66: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4626;

    // 0x1404dfb8b: cmp r9w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfb96: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfbb3: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4746;

    // 0x1404dfbec: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfbf9: test r10d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfc11: mov qword ptr [rbp - 0x298], rsi
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v4892;

    // 0x1404dfc5e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5009;

    // 0x1404dfc99: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5105;

    // 0x1404dfcd2: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v5199;

    // 0x1404dfcf5: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4928;

    // 0x1404dfd17: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v5309;

    // 0x1404dfd20: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5327;

    // 0x1404dfd3e: mov dword ptr [rbp - 0x140], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1404dfd49: cmp di, r15w
    *(bytes<0>*)<sym> = 0xfd1c;

    // 0x1404dfd74: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5470;

    // 0x1404dfda2: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5520;

    // 0x1404dfdd0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5599;

    // 0x1404dfdd7: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v5614;

    // 0x1404dfdf2: cmp word ptr [rbp - 0x20], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfe0d: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v5706;

    // 0x1404dfe31: cmp word ptr [rbp - 0x18], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfe46: cmp r15w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfe52: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v5809;

    // 0x1404dfe5f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5834;

    // 0x1404dfe7c: mov qword ptr [rbp - 0x1c0], rdi
    *(uint64_t*)0x7fff001fec70 = v5851;

    // 0x1404dfe8d: cmp si, r8w
    *(bytes<0>*)<sym> = 0xfd1c;

    // 0x1404dfea8: mov dword ptr [rbp - 0x1c8], eax
    *(uint32_t*)0x7fff001fec68 = 0x158;

    // 0x1404dfeb0: cmp word ptr [rbp - 0x28], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404dfec8: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v6015;

    // 0x1404dfedf: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6058;

    // 0x1404dff27: mov dword ptr [rbp - 0x234], ecx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint32_t*)0x7fff001febfc = 0x0;

    // 0x1404dff36: mov dword ptr [rbp - 0x22c], esi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x1;
    *(uint8_t*)0x7fff001fec04 = 0x4a;
    *(uint32_t*)0x7fff001fec04 = 0x14a;

    // 0x1404dff43: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6190;

    // 0x1404dff55: mov dword ptr [rbp - 0x214], esi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint32_t*)0x7fff001fec1c = 0x0;

    // 0x1404dff73: mov qword ptr [rbp - 0x138], r13
    *(uint64_t*)0x7fff001fecf8 = v6250;

    // 0x1404dff7a: mov dword ptr [rbp - 0x248], eax
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint8_t*)0x7fff001febe8 = 0x0;
    *(uint32_t*)0x7fff001febe8 = 0x0;

    // 0x1404dff89: mov dword ptr [rbp - 0x244], ecx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint32_t*)0x7fff001febec = 0x0;

    // 0x1404dffa1: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6317;

    // 0x1404dffaf: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6337;

    // 0x1404dffd9: mov qword ptr [rbp - 0x278], r8
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v6395;

    // 0x1404dffee: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x5;
    *(uint8_t*)0x7fff001feba1 = 0x29;
    *(uint64_t*)0x7fff001feba0 = v6428;

    // 0x1404dfffb: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v6449;

    // 0x1404e0008: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v6474;

    // 0x1404e0011: mov dword ptr [rbp - 0x228], ebx
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint8_t*)0x7fff001fec08 = 0x0;
    *(uint32_t*)0x7fff001fec08 = 0x0;

    // 0x1404e001f: mov dword ptr [rbp - 0x23c], r10d
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x1a;
    *(uint32_t*)0x7fff001febf4 = 0x1a;

    // 0x1404e002d: mov dword ptr [rbp - 0x240], ecx
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint8_t*)0x7fff001febf0 = 0x68;
    *(uint32_t*)0x7fff001febf0 = 0x68;

    // 0x1404e0048: cmp word ptr [rbp - 0x140], bx
    *(bytes<0>*)<sym> = 0xfea8;

    // 0x1404e0054: mov dword ptr [rbp - 0x224], eax
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint32_t*)0x7fff001fec0c = 0x0;

    // 0x1404e0063: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x158;

    // 0x1404e0073: mov dword ptr [rbp - 0x220], r8d
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint8_t*)0x7fff001fec10 = 0x0;
    *(uint32_t*)0x7fff001fec10 = 0x0;

    // 0x1404e0093: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v6651;

    // 0x1404e009e: cmp word ptr [rbp - 0xc0], r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e00c1: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v6712;

    // 0x1404e00cf: mov dword ptr [rbp - 0x238], edx
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint8_t*)0x7fff001febf8 = 0x0;
    *(uint32_t*)0x7fff001febf8 = 0x0;

    // 0x1404e00dc: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6742;

    // 0x1404e00e6: mov dword ptr [rbp - 0x230], ecx
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint8_t*)0x7fff001fec00 = 0x0;
    *(uint32_t*)0x7fff001fec00 = 0x0;

    // 0x1404e0110: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v6815;

    // 0x1404e011f: cmp r15w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0126: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v6857;

    // 0x1404e012f: mov dword ptr [rbp - 0x200], eax
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint8_t*)0x7fff001fec30 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x1404e0146: cmp word ptr [rbp - 0x120], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0152: mov dword ptr [rbp - 0x21c], eax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint32_t*)0x7fff001fec14 = 0x0;

    // 0x1404e016a: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0174: mov dword ptr [rbp - 0x218], esi
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint8_t*)0x7fff001fec18 = 0x1;
    *(uint32_t*)0x7fff001fec18 = 0x1;

    // 0x1404e0181: mov dword ptr [rbp - 0x210], esi
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint8_t*)0x7fff001fec20 = 0x0;
    *(uint32_t*)0x7fff001fec20 = 0x0;

    // 0x1404e0189: cmp word ptr [rbp - 0x54], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e01ad: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e01cd: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7114;

    // 0x1404e01e7: mov dword ptr [rbp - 0x1d0], ebx
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint32_t*)0x7fff001fec60 = 0xa;

    // 0x1404e0201: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e020b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7203;

    // 0x1404e0219: mov dword ptr [rbp - 0x10c], edx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint32_t*)0x7fff001fed24 = 0x0;

    // 0x1404e0227: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0xa;
    *(uint32_t*)0x7fff001fed28 = 0xa;

    // 0x1404e0243: cmp r15w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0259: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x158;

    // 0x1404e0264: mov dword ptr [rbp - 0x20c], r15d
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint32_t*)0x7fff001fec24 = 0x0;

    // 0x1404e0276: cmp r11w, dx
    *(bytes<0>*)<sym> = 0xfea8;

    // 0x1404e027f: mov dword ptr [rbp - 0x204], eax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint32_t*)0x7fff001fec2c = 0x0;

    // 0x1404e028e: mov qword ptr [rbp - 0x280], rbx
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v7177;

    // 0x1404e029e: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7293;

    // 0x1404e02ae: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7430;

    // 0x1404e02b7: mov dword ptr [rbp - 0x208], ecx
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x2;
    *(uint8_t*)0x7fff001fec28 = 0x4a;
    *(uint32_t*)0x7fff001fec28 = 0x24a;

    // 0x1404e02c0: cmp word ptr [rbp - 0xf8], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e02cb: mov dword ptr [rbp - 0x1fc], r13d
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint32_t*)0x7fff001fec34 = 0x0;

    // 0x1404e02d5: test dword ptr [rbp - 0x104], 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e02e3: mov dword ptr [rbp - 0x104], r14d
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x1404e0311: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7557;

    // 0x1404e034a: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7628;

    // 0x1404e037f: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7693;

    // 0x1404e03aa: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v7755;

    // 0x1404e03c3: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7796;

    // 0x1404e0431: cmp word ptr [rbp - 0x228], dx
    *(bytes<0>*)<sym> = 0xfeb6;

    // 0x1404e0454: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x14a;

    // 0x1404e0465: cmp word ptr [rbp - 0x54], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e048f: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e04c3: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x14a;

    // 0x1404e04d7: cmp r14w, ax
    *(bytes<0>*)<sym> = 0xfeb6;

    // 0x1404e04e2: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xfe00;

    // 0x1404e04fb: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x200;

    // 0x1404e053f: cmp dx, word ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0588: cmp cx, dx
    *(bytes<0>*)<sym> = 0x100;

    // 0x1404e05b1: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e05c6: cmp cx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e061d: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e062e: cmp word ptr [rbp - 0x280], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0643: cmp dx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0677: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e069d: cmp r9w, bx
    *(bytes<0>*)<sym> = 0xff00;

    // 0x1404e06aa: cmp dx, r14w
    *(bytes<0>*)<sym> = 0xff00;

    // 0x1404e06de: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8829;

    // 0x1404e0750: cmp dx, ax
    *(bytes<0>*)<sym> = 0x11c;

    // 0x1404e075a: cmp di, ax
    *(bytes<0>*)<sym> = 0xfef8;

    // 0x1404e07b0: cmp bx, ax
    *(bytes<0>*)<sym> = 0xfea7;

    // 0x1404e07bd: test r11d, 0x3ff
    *(bytes<0>*)<sym> = 0x159;

    // 0x1404e07d3: cmp dx, ax
    *(bytes<0>*)<sym> = 0xff7f;

    // 0x1404e07dc: mov dword ptr [rbp - 0x18], r15d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1404e07e9: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x37f;

    // 0x1404e084b: cmp word ptr [rbp - 8], ax
    *(bytes<0>*)<sym> = 0xffb6;

    // 0x1404e085d: test r12d, 0x3ff
    *(bytes<0>*)<sym> = 0x4a;

    // 0x1404e086e: cmp dx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0881: test r8d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0910: mov dword ptr [rbp - 0x98], eax
    *(uint32_t*)0x7fff001fed98 = 0x14;

    // 0x1404e0929: mov dword ptr [rbp - 0x68], r14d
    *(uint32_t*)0x7fff001fedc8 = 0x2;

    // 0x1404e0944: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1404e0966: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1404e0985: cmp di, r10w
    *(bytes<0>*)<sym> = 0x342;

    // 0x1404e09c5: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0xff41;

    // 0x1404e09d0: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0xbf;

    // 0x1404e09ed: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v10009;

    // 0x1404e0a1d: cmp r8w, si
    *(bytes<0>*)<sym> = 0xfe67;

    // 0x1404e0a2b: test r9d, 0x3ff
    *(bytes<0>*)<sym> = 0x199;

    // 0x1404e0a68: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x14;
    *(uint8_t*)0x7fff001fecf1 = 0xd2;
    *(uint64_t*)0x7fff001fecf0 = v10217;

    // 0x1404e0a93: mov dword ptr [rbp - 0xe8], r10d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1404e0ac1: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1404e0aed: mov dword ptr [rbp - 8], eax
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1404e0b0b: mov dword ptr [rbp - 0x88], r12d
    *(uint32_t*)0x7fff001feda8 = 0x2;

    // 0x1404e0b52: cmp word ptr [rbp - 0x28], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0b5d: cmp ax, word ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0b7e: mov dword ptr [rbp - 0x118], eax
    *(uint32_t*)0x7fff001fed18 = 0x0;

    // 0x1404e0ba2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v10213;

    // 0x1404e0bb0: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x134;

    // 0x1404e0bba: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v10705;

    // 0x1404e0bc3: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0bca: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1404e0bd2: cmp bx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0bd8: mov dword ptr [rbp - 0x188], ecx
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint32_t*)0x7fff001feca8 = 0x0;

    // 0x1404e0bee: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10806;

    // 0x1404e0c15: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x1;
    *(uint8_t*)0x7fff001fed94 = 0x34;
    *(uint32_t*)0x7fff001fed94 = 0x134;

    // 0x1404e0c22: mov dword ptr [rbp - 0x110], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x1;
    *(uint8_t*)0x7fff001fed20 = 0x34;
    *(uint32_t*)0x7fff001fed20 = 0x134;

    // 0x1404e0c33: mov dword ptr [rbp - 0x130], esi
    *(uint32_t*)0x7fff001fed00 = 0x8;

    // 0x1404e0c46: mov dword ptr [rbp - 0x138], eax
    *(uint32_t*)0x7fff001fecf8 = 0xa0;

    // 0x1404e0c4f: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint32_t*)0x7fff001fed08 = 0x10;

    // 0x1404e0c62: mov dword ptr [rbp - 0x190], edi
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x13;

    // 0x1404e0c6e: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x1;
    *(uint8_t*)0x7fff001feddc = 0x7c;
    *(uint32_t*)0x7fff001feddc = 0x17c;

    // 0x1404e0c76: mov dword ptr [rbp - 0xb8], esi
    *(uint32_t*)0x7fff001fed78 = 0x2f80;

    // 0x1404e0c88: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x2a0;

    // 0x1404e0ca6: mov dword ptr [rbp - 0xc0], esi
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1404e0cbe: mov dword ptr [rbp - 0x120], eax
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1404e0cea: cmp word ptr [rbp - 0xe0], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0d0a: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0d1a: cmp word ptr [rbp - 0x74], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0d22: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1404e0d2e: mov dword ptr [rbp - 0x7c], r11d
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x1404e0d3e: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v11271;

    // 0x1404e0d49: mov dword ptr [rbp - 0xe0], esi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1404e0d61: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v11326;

    // 0x1404e0d71: mov dword ptr [rbp - 0x1f8], eax
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint32_t*)0x7fff001fec38 = 0x0;

    // 0x1404e0d80: cmp r9w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0d8a: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11378;

    // 0x1404e0d97: mov dword ptr [rbp - 0xd8], edi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1404e0dac: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint32_t*)0x7fff001fedbc = 0x0;

    // 0x1404e0db7: cmp word ptr [rbp - 0x50], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0dc2: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v11469;

    // 0x1404e0dcb: cmp r13w, word ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0dd6: mov dword ptr [rbp - 0xa8], eax
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1404e0deb: mov dword ptr [rbp - 0xb0], edi
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x32;
    *(uint32_t*)0x7fff001fed80 = 0x3220;

    // 0x1404e0df8: mov dword ptr [rbp - 0x1e0], ebx
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint32_t*)0x7fff001fec50 = 0x0;

    // 0x1404e0e02: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = 0x0;

    // 0x1404e0e0e: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x220;

    // 0x1404e0e2c: cmp word ptr [rbp - 0x78], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0e40: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0e65: cmp word ptr [rbp - 0x110], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0e85: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0ead: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v11819;

    // 0x1404e0ec5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v11862;

    // 0x1404e0ec9: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x220;

    // 0x1404e0ed6: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0xfde0;

    // 0x1404e0ee1: mov byte ptr [rbp - 0x78], sil
    *(uint8_t*)0x7fff001fedb8 = 0x0;

    // 0x1404e0ee5: cmp ax, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0ef2: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0f49: mov dword ptr [rbp - 0x30], ecx
    *(uint32_t*)0x7fff001fee00 = 0x41;

    // 0x1404e0f65: shr dword ptr [rbp - 0xf8], 5
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x1404e0f79: cmp word ptr [rbp - 0x70], cx
    *(bytes<0>*)<sym> = 0x80;

    // 0x1404e0fb4: cmp word ptr [rbp - 0x1f8], cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0fc7: cmp cx, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e0fe8: mov dword ptr [rbp - 0x48], r8d
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1404e1007: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v12265;

    // 0x1404e1010: cmp r13w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1023: cmp r14w, si
    *(bytes<0>*)<sym> = 0xfde0;

    // 0x1404e102d: cmp di, word ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0xfde0;

    // 0x1404e104f: cmp ax, word ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = 0x200;

    // 0x1404e1060: cmp ax, word ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e106b: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1077: cmp ax, word ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e10b0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v12557;

    // 0x1404e10d0: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t300;
    *(uint8_t*)0x7fff001fed3e = t301;
    *(uint8_t*)0x7fff001fed3d = t302;
    *(uint8_t*)0x7fff001fed3c = t303;
    *(uint8_t*)0x7fff001fed3b = t304;
    *(uint8_t*)0x7fff001fed3a = t305;
    *(uint8_t*)0x7fff001fed39 = t306;
    *(uint64_t*)0x7fff001fed38 = v12583;

    // 0x1404e10ec: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd4;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xb3;
    *(uint8_t*)0x7fff001fed44 = 0x1c;
    *(uint8_t*)0x7fff001fed43 = 0x3e;
    *(uint8_t*)0x7fff001fed42 = 0xc1;
    *(uint8_t*)0x7fff001fed41 = 0x86;
    *(uint64_t*)0x7fff001fed40 = v12608;

    // 0x1404e10f7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t307;
    *(uint8_t*)0x7fff001fee1e = t308;
    *(uint8_t*)0x7fff001fee1d = t309;
    *(uint8_t*)0x7fff001fee1c = t310;
    *(uint8_t*)0x7fff001fee1b = t311;
    *(uint8_t*)0x7fff001fee1a = t312;
    *(uint8_t*)0x7fff001fee19 = t313;
    *(uint64_t*)0x7fff001fee18 = v12621;

    // 0x1404e1103: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t314;
    *(uint8_t*)0x7fff001fecfe = t315;
    *(uint8_t*)0x7fff001fecfd = t316;
    *(uint8_t*)0x7fff001fecfc = t317;
    *(uint8_t*)0x7fff001fecfb = t318;
    *(uint8_t*)0x7fff001fecfa = t319;
    *(uint8_t*)0x7fff001fecf9 = t320;
    *(uint64_t*)0x7fff001fecf8 = v12636;

    // 0x1404e1118: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v12651;

    // 0x1404e1126: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t321;
    *(uint8_t*)0x7fff001fedce = t322;
    *(uint8_t*)0x7fff001fedcd = t323;
    *(uint8_t*)0x7fff001fedcc = t324;
    *(uint8_t*)0x7fff001fedcb = t325;
    *(uint8_t*)0x7fff001fedca = t326;
    *(uint8_t*)0x7fff001fedc9 = t327;
    *(uint64_t*)0x7fff001fedc8 = v12664;

    // 0x1404e1131: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t328;
    *(uint8_t*)0x7fff001fedfe = t329;
    *(uint8_t*)0x7fff001fedfd = t330;
    *(uint8_t*)0x7fff001fedfc = t331;
    *(uint8_t*)0x7fff001fedfb = t332;
    *(uint8_t*)0x7fff001fedfa = t333;
    *(uint8_t*)0x7fff001fedf9 = t334;
    *(uint64_t*)0x7fff001fedf8 = v12677;

    // 0x1404e113c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t335;
    *(uint8_t*)0x7fff001fedf6 = t336;
    *(uint8_t*)0x7fff001fedf5 = t337;
    *(uint8_t*)0x7fff001fedf4 = t338;
    *(uint8_t*)0x7fff001fedf3 = t339;
    *(uint8_t*)0x7fff001fedf2 = t340;
    *(uint8_t*)0x7fff001fedf1 = t341;
    *(uint64_t*)0x7fff001fedf0 = v12690;

    // 0x1404e115a: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v12709;

    // 0x1404e116c: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v12724;

    // 0x1404e1194: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e119b: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e11c1: cmp rsi, qword ptr [rbp - 0x2b0]
    *(bytes<0>*)<sym> = 0x20;

    // 0x1404e1201: lea ebx, [rdi + r14]
    *(bytes<0>*)<sym> = t342;

    // 0x1404e1205: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t343;
    *(uint8_t*)0x7fff001fed9e = t344;
    *(uint8_t*)0x7fff001fed9d = t345;
    *(uint8_t*)0x7fff001fed9c = t346;
    *(uint8_t*)0x7fff001fed9b = t347;
    *(uint8_t*)0x7fff001fed9a = t348;
    *(uint8_t*)0x7fff001fed99 = t349;
    *(uint64_t*)0x7fff001fed98 = v12634;

    // 0x1404e121b: and r9d, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1404e121e: and ebx, edx
    *(bytes<0>*)<sym> = t350;

    // 0x1404e1220: mov edx, r14d
    *(bytes<0>*)<sym> = t342;

    // 0x1404e1223: shr edx, 0x11
    *(bytes<0>*)<sym> = t351;

    // 0x1404e122d: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1235: cmp r9d, r10d
    *(bytes<0>*)<sym> = v13000;

    // 0x1404e123b: sub edi, r8d
    *(bytes<0>*)<sym> = t352;

    // 0x1404e123e: shl edi, 0x11
    *(bytes<0>*)<sym> = t353;

    // 0x1404e1241: or edi, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x1404e1243: mov dword ptr [rsi + r15], edi
    *(uint8_t*)0x7fff001febc3 = t355;
    *(uint8_t*)0x7fff001febc2 = t356;
    *(uint8_t*)0x7fff001febc1 = t357;
    *(uint8_t*)0x7fff001febc0 = t358;
    *(uint32_t*)0x7fff001febc0 = v13090;

    // 0x1404e125b: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x10923fbfd4736f2;

    // 0x1404e1316: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v13124;

    // 0x1404e132c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v13350;

    // 0x1404e133a: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xee;
    *(uint64_t*)0x7fff001ff008 = v13338;

    // 0x1404e1358: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t359;
    *(uint8_t*)0x7fff001fedae = t360;
    *(uint8_t*)0x7fff001fedad = t361;
    *(uint8_t*)0x7fff001fedac = t362;
    *(uint8_t*)0x7fff001fedab = t363;
    *(uint8_t*)0x7fff001fedaa = t364;
    *(uint8_t*)0x7fff001feda9 = t365;
    *(uint64_t*)0x7fff001feda8 = v12703;

    // 0x1404e136f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x473dbf71a41aae28;

    // 0x1404e1378: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v13421;

    // 0x1404e13c1: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t366;
    *(uint8_t*)0x7fff001fed76 = t367;
    *(uint8_t*)0x7fff001fed75 = t368;
    *(uint8_t*)0x7fff001fed74 = t369;
    *(uint8_t*)0x7fff001fed73 = t370;
    *(uint8_t*)0x7fff001fed72 = t371;
    *(uint8_t*)0x7fff001fed71 = t372;
    *(uint64_t*)0x7fff001fed70 = v13507;

    // 0x1404e13f1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x1404e13f4: adc r10d, esi
    *(bytes<0>*)<sym> = t374;

    // 0x1404e13fe: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t375;
    *(uint8_t*)0x7fff001fed56 = t376;
    *(uint8_t*)0x7fff001fed55 = t377;
    *(uint8_t*)0x7fff001fed54 = t378;
    *(uint8_t*)0x7fff001fed53 = t379;
    *(uint8_t*)0x7fff001fed52 = t380;
    *(uint8_t*)0x7fff001fed51 = t381;
    *(uint64_t*)0x7fff001fed50 = v13590;

    // 0x1404e140f: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t382;
    *(uint8_t*)0x7fff001fed06 = t383;
    *(uint8_t*)0x7fff001fed05 = t384;
    *(uint8_t*)0x7fff001fed04 = t385;
    *(uint8_t*)0x7fff001fed03 = t386;
    *(uint8_t*)0x7fff001fed02 = t387;
    *(uint8_t*)0x7fff001fed01 = t388;
    *(uint64_t*)0x7fff001fed00 = v13618;

    // 0x1404e143c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v13667;

    // 0x1404e1452: cmp cl, 0x1f
    *(bytes<0>*)<sym> = 0xe5;

    // 0x1404e145b: cmp dl, al
    *(bytes<0>*)<sym> = 0xff;

    // 0x1404e14af: cmp word ptr [rbp - 0x1a8], si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e14bc: cmp r10w, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e14f0: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1404e1500: cmp word ptr [rbp - 0x150], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1518: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e152d: cmp r14w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1534: mov dword ptr [rbp - 0x10], r13d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1404e1540: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e158c: cmp word ptr [rbp - 0x160], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e15a3: test r15d, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e15b3: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e15c5: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1633: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1657: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1661: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1699: mov dword ptr [rbp - 0x28], r13d
    *(uint32_t*)0x7fff001fee08 = 0x29;

    // 0x1404e16b0: cmp r13w, 0x29
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e16bf: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v14552;

    // 0x1404e16c6: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e16e6: mov dword ptr [rbp - 0x170], edx
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x1404e16fb: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x2b9a;

    // 0x1404e170d: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v14775;

    // 0x1404e1714: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v14793;

    // 0x1404e171d: cmp r10w, ax
    *(bytes<0>*)<sym> = 0xfe55;

    // 0x1404e1739: mov qword ptr [rbp - 0x158], rdx
    *(uint64_t*)0x7fff001fecd8 = v14846;

    // 0x1404e174e: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0xa;

    // 0x1404e1776: cmp bx, dx
    *(bytes<0>*)<sym> = 0xfff6;

    // 0x1404e17ab: cmp si, ax
    *(bytes<0>*)<sym> = 0xffbe;

    // 0x1404e17c9: cmp ax, dx
    *(bytes<0>*)<sym> = 0xffec;

    // 0x1404e17d1: test edi, 0x3ff
    *(bytes<0>*)<sym> = 0x14;

    // 0x1404e1801: mov qword ptr [rbp - 0x160], rdi
    *(uint64_t*)0x7fff001fecd0 = v15157;

    // 0x1404e183a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15230;

    // 0x1404e183e: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e185e: cmp word ptr [rbp - 0x28], r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1889: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e18c8: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x340;

    // 0x1404e18d5: cmp cx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e190e: cmp dx, di
    *(bytes<0>*)<sym> = 0xfc66;

    // 0x1404e192b: cmp di, cx
    *(bytes<0>*)<sym> = 0x4;

    // 0x1404e1948: cmp ebx, 0x151
    *(bytes<0>*)<sym> = 0x2a5;

    // 0x1404e1970: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e198e: cmp ebx, 0x3d7
    *(bytes<0>*)<sym> = 0xffffff69;

    // 0x1404e199e: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e19ee: cmp ax, 0xb
    *(bytes<0>*)<sym> = 0x26c;

    // 0x1404e1a16: cmp dx, 0x28
    *(bytes<0>*)<sym> = 0xfff2;

    // 0x1404e1a21: test ebx, 0x3ff
    *(bytes<0>*)<sym> = 0x3f2;

    // 0x1404e1a5f: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0xffffff4f;

    // 0x1404e1a77: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x2f;
    *(uint8_t*)0x7fff001fecca = 0xb1;
    *(uint8_t*)0x7fff001fecc9 = 0xcc;
    *(uint64_t*)0x7fff001fecc8 = v16112;

    // 0x1404e1a7e: test r14d, 0x3ff
    *(bytes<0>*)<sym> = 0x34f;

    // 0x1404e1ad5: cmp si, bx
    *(bytes<0>*)<sym> = 0x200;

    // 0x1404e1ae1: cmp di, r10w
    *(bytes<0>*)<sym> = 0xfc90;

    // 0x1404e1afa: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e1b06: cmp cx, r11w
    *(bytes<0>*)<sym> = 0xfff7;

    // 0x1404e1b0f: test eax, 0x3ff
    *(bytes<0>*)<sym> = 0x1a9;

    // 0x1404e1b30: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x1a;
    *(uint8_t*)0x7fff001fecd2 = 0x9d;
    *(uint8_t*)0x7fff001fecd1 = 0xcc;
    *(uint64_t*)0x7fff001fecd0 = v16437;

    // 0x1404e1b47: lea eax, [rbx + rdx]
    *(bytes<0>*)<sym> = t389;

    // 0x1404e1b4f: lea esi, [rcx + rcx]
    *(bytes<0>*)<sym> = t390;

    // 0x1404e1b62: cmp dl, byte ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t391;

    // 0x1404e1b6a: cmp dl, al
    *(bytes<0>*)<sym> = t392;

    // 0x1404e1b9c: mov qword ptr [rbp - 0x148], rbx
    *(uint64_t*)0x7fff001fece8 = v16609;

    // 0x1404e1ca2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2a6d0e6f86cad14e;

    // 0x1404e1cda: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v16977;

    // 0x1404e1d29: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v17067;

    // 0x1404e1d53: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v17122;

    // 0x1404e1d9d: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v17209;

    // 0x1404e1def: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x15a4a48be4842ae4;

    // 0x1404e1df6: mov qword ptr [rbp - 0x1a0], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v17322;

    // 0x1404e1e30: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17381;

    // 0x1404e1e3e: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0x86;
    *(uint8_t*)0x7fff001fecc6 = 0x37;
    *(uint8_t*)0x7fff001fecc5 = 0x34;
    *(uint8_t*)0x7fff001fecc4 = 0x3b;
    *(uint8_t*)0x7fff001fecc3 = 0xe7;
    *(uint8_t*)0x7fff001fecc2 = 0x48;
    *(uint8_t*)0x7fff001fecc1 = 0xa0;
    *(uint64_t*)0x7fff001fecc0 = v17410;

    // 0x1404e1f6a: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17752;

    // 0x1404e1fae: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0xa4;
    *(uint8_t*)0x7fff001fecde = 0x3b;
    *(uint8_t*)0x7fff001fecdd = 0x8d;
    *(uint8_t*)0x7fff001fecdc = 0xfd;
    *(uint8_t*)0x7fff001fecdb = 0xf9;
    *(uint8_t*)0x7fff001fecda = 0xe2;
    *(uint8_t*)0x7fff001fecd9 = 0xf1;
    *(uint64_t*)0x7fff001fecd8 = v17843;

    // 0x1404e2076: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v17785;

    // 0x1404e20a3: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18124;

    // 0x1404e20f1: cmp r14, rcx
    *(bytes<0>*)<sym> = t393;

    // 0x1404e2120: movzx ecx, r9b
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x1404e2124: and r13d, ecx
    *(bytes<0>*)<sym> = t396;

    // 0x1404e2131: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = t397;
    *(uint8_t*)0x7fff001fece6 = t398;
    *(uint8_t*)0x7fff001fece5 = t399;
    *(uint8_t*)0x7fff001fece4 = t400;
    *(uint8_t*)0x7fff001fece3 = t401;
    *(uint8_t*)0x7fff001fece2 = t402;
    *(uint8_t*)0x7fff001fece1 = t403;
    *(uint64_t*)0x7fff001fece0 = v18299;

    // 0x1404e2162: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t404;
    *(uint8_t*)0x7fff001fee16 = t405;
    *(uint8_t*)0x7fff001fee15 = t406;
    *(uint8_t*)0x7fff001fee14 = t407;
    *(uint8_t*)0x7fff001fee13 = t408;
    *(uint8_t*)0x7fff001fee12 = t409;
    *(uint8_t*)0x7fff001fee11 = t410;
    *(uint64_t*)0x7fff001fee10 = v18281;

    // 0x1404e2169: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t411;
    *(uint8_t*)0x7fff001fec9e = t412;
    *(uint8_t*)0x7fff001fec9d = t413;
    *(uint8_t*)0x7fff001fec9c = t414;
    *(uint8_t*)0x7fff001fec9b = t415;
    *(uint8_t*)0x7fff001fec9a = t416;
    *(uint8_t*)0x7fff001fec99 = t417;
    *(uint64_t*)0x7fff001fec98 = v18392;

    // 0x1404e2170: mov eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t418;

    // 0x1404e2181: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v18424;

    // 0x1404e21c2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t419;
    *(uint8_t*)0x7fff001fee1e = t420;
    *(uint8_t*)0x7fff001fee1d = t421;
    *(uint8_t*)0x7fff001fee1c = t422;
    *(uint8_t*)0x7fff001fee1b = t423;
    *(uint8_t*)0x7fff001fee1a = t424;
    *(uint8_t*)0x7fff001fee19 = t425;
    *(uint64_t*)0x7fff001fee18 = v18528;

    // 0x1404e2202: and r8d, 0x126ea9
    *(bytes<0>*)<sym> = t426;

    // 0x1404e2209: cmp rdi, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x1404e220c: adc esi, 0
    *(bytes<0>*)<sym> = t428;

    // 0x1404e2212: cmp rdi, rdx
    *(bytes<0>*)<sym> = t429;

    // 0x1404e2215: sbb esi, r8d
    *(bytes<0>*)<sym> = t430;

    // 0x1404e2218: add esi, 0x293754
    *(bytes<0>*)<sym> = t431;

    // 0x1404e22bc: mov byte ptr [rdx + rcx], r8b
    *(uint8_t*)0x7fff001febc0 = t432;
    *(uint8_t*)0x7fff001febc0 = t432;

    // 0x1404e2303: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e230c: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e234e: test r14d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e2364: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e237a: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1404e238e: movzx r9d, byte ptr [r8 + r9]
    *(bytes<0>*)<sym> = t432;
    *(bytes<0>*)<sym> = t433;

    // 0x1404e23ac: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = t434;
    *(uint8_t*)0x7fff001fecee = t435;
    *(uint8_t*)0x7fff001feced = t436;
    *(uint8_t*)0x7fff001fecec = t437;
    *(uint8_t*)0x7fff001feceb = t438;
    *(uint8_t*)0x7fff001fecea = t439;
    *(uint8_t*)0x7fff001fece9 = t440;
    *(uint64_t*)0x7fff001fece8 = v19134;

    // 0x1404e23ba: mov qword ptr [r8], r15
    *(uint8_t*)0x7fff001fee47 = t434;
    *(uint8_t*)0x7fff001fee46 = t435;
    *(uint8_t*)0x7fff001fee45 = t436;
    *(uint8_t*)0x7fff001fee44 = t437;
    *(uint8_t*)0x7fff001fee43 = t438;
    *(uint8_t*)0x7fff001fee42 = t439;
    *(uint8_t*)0x7fff001fee41 = t440;
    *(uint64_t*)0x7fff001fee40 = v19134;

    // 0x1404e23c4: mov qword ptr [r8 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t441;
    *(uint8_t*)0x7fff001fee4e = t442;
    *(uint8_t*)0x7fff001fee4d = t443;
    *(uint8_t*)0x7fff001fee4c = t444;
    *(uint8_t*)0x7fff001fee4b = t445;
    *(uint8_t*)0x7fff001fee4a = t446;
    *(uint8_t*)0x7fff001fee49 = t447;
    *(uint64_t*)0x7fff001fee48 = v19162;

    // 0x1404e2427: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t448;
    *(uint8_t*)0x7fff001fee76 = t449;
    *(uint8_t*)0x7fff001fee75 = t450;
    *(uint8_t*)0x7fff001fee74 = t451;
    *(uint8_t*)0x7fff001fee73 = t452;
    *(uint8_t*)0x7fff001fee72 = t453;
    *(uint8_t*)0x7fff001fee71 = t454;
    *(uint64_t*)0x7fff001fee70 = v19304;

    // 0x1404e2454: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v19343;

    // 0x1404e247e: mov qword ptr [r8 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t455;
    *(uint8_t*)0x7fff001feece = t456;
    *(uint8_t*)0x7fff001feecd = t457;
    *(uint8_t*)0x7fff001feecc = t458;
    *(uint8_t*)0x7fff001feecb = t459;
    *(uint8_t*)0x7fff001feeca = t460;
    *(uint8_t*)0x7fff001feec9 = t461;
    *(uint64_t*)0x7fff001feec8 = v19396;

    // 0x1404e24f9: and eax, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x1404e24fc: add eax, eax
    *(bytes<0>*)<sym> = t463;

    // 0x1404e253d: and ecx, r9d
    *(bytes<0>*)<sym> = t464;

    // 0x1404e2540: add ecx, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x1404e257d: cmp r9, r14
    *(bytes<0>*)<sym> = t466;

    // 0x1404e258b: mov qword ptr [r9 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t467;
    *(uint8_t*)0x7fff001fef2e = t468;
    *(uint8_t*)0x7fff001fef2d = t469;
    *(uint8_t*)0x7fff001fef2c = t470;
    *(uint8_t*)0x7fff001fef2b = t471;
    *(uint8_t*)0x7fff001fef2a = t472;
    *(uint8_t*)0x7fff001fef29 = t473;
    *(uint64_t*)0x7fff001fef28 = v19504;

    // 0x1404e2592: cmp r14, r8
    *(bytes<0>*)<sym> = t474;

    // 0x1404e2595: sbb r11d, 0
    *(bytes<0>*)<sym> = t475;

    // 0x1404e2606: mov qword ptr [r9 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t476;
    *(uint8_t*)0x7fff001fef36 = t477;
    *(uint8_t*)0x7fff001fef35 = t478;
    *(uint8_t*)0x7fff001fef34 = t479;
    *(uint8_t*)0x7fff001fef33 = t480;
    *(uint8_t*)0x7fff001fef32 = t481;
    *(uint8_t*)0x7fff001fef31 = t482;
    *(uint64_t*)0x7fff001fef30 = v19870;

    // 0x1404e2622: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v19893;

    // 0x1404e263a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19910;

    // 0x1404e2686: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x39;
    *(uint8_t*)0x7fff001feda6 = 0x66;
    *(uint8_t*)0x7fff001feda5 = 0x21;
    *(uint8_t*)0x7fff001feda4 = 0xa2;
    *(uint8_t*)0x7fff001feda3 = 0x3b;
    *(uint8_t*)0x7fff001feda2 = 0xb1;
    *(uint8_t*)0x7fff001feda1 = 0x6a;
    *(uint64_t*)0x7fff001feda0 = v19964;

    // 0x1404e26a0: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v19997;

    // 0x1404e26c7: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t483;
    *(uint8_t*)0x7fff001fed6e = t484;
    *(uint8_t*)0x7fff001fed6d = t485;
    *(uint8_t*)0x7fff001fed6c = t486;
    *(uint8_t*)0x7fff001fed6b = t487;
    *(uint8_t*)0x7fff001fed6a = t488;
    *(uint8_t*)0x7fff001fed69 = t489;
    *(uint64_t*)0x7fff001fed68 = v20026;

    // 0x1404e270c: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x9b;
    *(uint8_t*)0x7fff001fedae = 0x1;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0xb3;
    *(uint8_t*)0x7fff001fedab = 0x10;
    *(uint8_t*)0x7fff001fedaa = 0xa3;
    *(uint8_t*)0x7fff001feda9 = 0x42;
    *(uint64_t*)0x7fff001feda8 = v20083;

    // 0x1404e272f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v20108;

    // 0x1404e2792: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t490;
    *(uint8_t*)0x7fff001fed36 = t491;
    *(uint8_t*)0x7fff001fed35 = t492;
    *(uint8_t*)0x7fff001fed34 = t493;
    *(uint8_t*)0x7fff001fed33 = t494;
    *(uint8_t*)0x7fff001fed32 = t495;
    *(uint8_t*)0x7fff001fed31 = t496;
    *(uint64_t*)0x7fff001fed30 = v20198;

    // 0x1404e2816: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t497;
    *(uint8_t*)0x7fff001fee1e = t498;
    *(uint8_t*)0x7fff001fee1d = t499;
    *(uint8_t*)0x7fff001fee1c = t500;
    *(uint8_t*)0x7fff001fee1b = t501;
    *(uint8_t*)0x7fff001fee1a = t502;
    *(uint8_t*)0x7fff001fee19 = t503;
    *(uint64_t*)0x7fff001fee18 = v20343;

    // 0x1404e2822: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v20364;

    // 0x1404e283a: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v20397;

    // 0x1404e284c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t504;
    *(uint8_t*)0x7fff001fedee = t505;
    *(uint8_t*)0x7fff001feded = t506;
    *(uint8_t*)0x7fff001fedec = t507;
    *(uint8_t*)0x7fff001fedeb = t508;
    *(uint8_t*)0x7fff001fedea = t509;
    *(uint8_t*)0x7fff001fede9 = t510;
    *(uint64_t*)0x7fff001fede8 = v20416;

    // 0x1404e2880: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t511;
    *(uint8_t*)0x7fff001fee06 = t512;
    *(uint8_t*)0x7fff001fee05 = t513;
    *(uint8_t*)0x7fff001fee04 = t514;
    *(uint8_t*)0x7fff001fee03 = t515;
    *(uint8_t*)0x7fff001fee02 = t516;
    *(uint8_t*)0x7fff001fee01 = t517;
    *(uint64_t*)0x7fff001fee00 = v20483;

    // 0x1404e28ea: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t518;
    *(uint8_t*)0x7fff001fed6e = t519;
    *(uint8_t*)0x7fff001fed6d = t520;
    *(uint8_t*)0x7fff001fed6c = t521;
    *(uint8_t*)0x7fff001fed6b = t522;
    *(uint8_t*)0x7fff001fed6a = t523;
    *(uint8_t*)0x7fff001fed69 = t524;
    *(uint64_t*)0x7fff001fed68 = v20602;

    // 0x1404e28f9: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t525;
    *(uint8_t*)0x7fff001fee1e = t526;
    *(uint8_t*)0x7fff001fee1d = t527;
    *(uint8_t*)0x7fff001fee1c = t528;
    *(uint8_t*)0x7fff001fee1b = t529;
    *(uint8_t*)0x7fff001fee1a = t530;
    *(uint8_t*)0x7fff001fee19 = t531;
    *(uint64_t*)0x7fff001fee18 = v20619;

    // 0x1404e2934: mov qword ptr [r8 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = t532;
    *(uint8_t*)0x7fff001fef4e = t533;
    *(uint8_t*)0x7fff001fef4d = t534;
    *(uint8_t*)0x7fff001fef4c = t535;
    *(uint8_t*)0x7fff001fef4b = t536;
    *(uint8_t*)0x7fff001fef4a = t537;
    *(uint8_t*)0x7fff001fef49 = t538;
    *(uint64_t*)0x7fff001fef48 = v20689;

    // 0x1404e2961: mov qword ptr [r8 + 0x128], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v20744;

    // 0x1404e296c: mov qword ptr [r8 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t539;
    *(uint8_t*)0x7fff001fef9e = t540;
    *(uint8_t*)0x7fff001fef9d = t541;
    *(uint8_t*)0x7fff001fef9c = t542;
    *(uint8_t*)0x7fff001fef9b = t543;
    *(uint8_t*)0x7fff001fef9a = t544;
    *(uint8_t*)0x7fff001fef99 = t545;
    *(uint64_t*)0x7fff001fef98 = v20763;

    // 0x1404e2989: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t546;
    *(uint8_t*)0x7fff001fefb6 = t547;
    *(uint8_t*)0x7fff001fefb5 = t548;
    *(uint8_t*)0x7fff001fefb4 = t549;
    *(uint8_t*)0x7fff001fefb3 = t550;
    *(uint8_t*)0x7fff001fefb2 = t551;
    *(uint8_t*)0x7fff001fefb1 = t552;
    *(uint64_t*)0x7fff001fefb0 = v20806;

    // 0x1404e29ae: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t553;
    *(uint8_t*)0x7fff001fefde = t554;
    *(uint8_t*)0x7fff001fefdd = t555;
    *(uint8_t*)0x7fff001fefdc = t556;
    *(uint8_t*)0x7fff001fefdb = t557;
    *(uint8_t*)0x7fff001fefda = t558;
    *(uint8_t*)0x7fff001fefd9 = t559;
    *(uint64_t*)0x7fff001fefd8 = v20853;

    // 0x1404e29bf: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v20872;

    // 0x1404e29d0: mov qword ptr [r8 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v20885;

    // 0x1404e29eb: mov qword ptr [r8 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v20908;

    // 0x1403a6561: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x65;
    *(uint64_t*)0x7fff001fee38 = 0x1403a6566;

    // 0x1403a656e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x65;
    *(uint64_t*)0x7fff001feff8 = 0x1403a6572;

    // 0x14003ee4e: push r14
    *(uint8_t*)0x7fff001feff7 = t560;
    *(uint8_t*)0x7fff001feff6 = t561;
    *(uint8_t*)0x7fff001feff5 = t562;
    *(uint8_t*)0x7fff001feff4 = t563;
    *(uint8_t*)0x7fff001feff3 = t564;
    *(uint8_t*)0x7fff001feff2 = t565;
    *(uint8_t*)0x7fff001feff1 = t566;
    *(uint64_t*)0x7fff001feff0 = v21039;

    // 0x14003ee50: push rsi
    *(uint8_t*)0x7fff001fefef = t567;
    *(uint8_t*)0x7fff001fefee = t568;
    *(uint8_t*)0x7fff001fefed = t569;
    *(uint8_t*)0x7fff001fefec = t570;
    *(uint8_t*)0x7fff001fefeb = t571;
    *(uint8_t*)0x7fff001fefea = t572;
    *(uint8_t*)0x7fff001fefe9 = t573;
    *(uint64_t*)0x7fff001fefe8 = v21047;

    // 0x14003ee51: push rdi
    *(uint8_t*)0x7fff001fefe7 = t574;
    *(uint8_t*)0x7fff001fefe6 = t575;
    *(uint8_t*)0x7fff001fefe5 = t576;
    *(uint8_t*)0x7fff001fefe4 = t577;
    *(uint8_t*)0x7fff001fefe3 = t578;
    *(uint8_t*)0x7fff001fefe2 = t579;
    *(uint8_t*)0x7fff001fefe1 = t580;
    *(uint64_t*)0x7fff001fefe0 = v21079;

    // 0x14003ee52: push rbx
    *(uint8_t*)0x7fff001fefdf = t581;
    *(uint8_t*)0x7fff001fefde = t582;
    *(uint8_t*)0x7fff001fefdd = t583;
    *(uint8_t*)0x7fff001fefdc = t584;
    *(uint8_t*)0x7fff001fefdb = t585;
    *(uint8_t*)0x7fff001fefda = t586;
    *(uint8_t*)0x7fff001fefd9 = t587;
    *(uint64_t*)0x7fff001fefd8 = v21077;

    // 0x14003ee90: mov qword ptr [rsi], r8
    *(uint8_t*)0x7 = t588;
    *(uint8_t*)0x6 = t589;
    *(uint8_t*)0x5 = t590;
    *(uint8_t*)0x4 = t591;
    *(uint8_t*)0x3 = t592;
    *(uint8_t*)0x2 = t593;
    *(uint8_t*)0x1 = t594;
    *(uint64_t*)0x0 = v21033;

    // 0x14003eecb: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x3;
    *(uint8_t*)0x7fff001fefa9 = 0xee;
    *(uint64_t*)0x7fff001fefa8 = 0x14003eecd;

    // 0xf23748395b4bb068: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t595;
    *(uint8_t*)0xf23748395b4bb068 = t595;

    // 0xf23748395b4bb06a: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t596;
    *(uint8_t*)0xf23748395b4bb068 = t596;

    // 0xf23748395b4bb06c: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t597;
    *(uint8_t*)0xf23748395b4bb068 = t597;

    // 0xf23748395b4bb06e: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t598;
    *(uint8_t*)0xf23748395b4bb068 = t598;

    // 0xf23748395b4bb070: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t599;
    *(uint8_t*)0xf23748395b4bb068 = t599;

    // 0xf23748395b4bb072: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t600;
    *(uint8_t*)0xf23748395b4bb068 = t600;

    // 0xf23748395b4bb074: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t601;
    *(uint8_t*)0xf23748395b4bb068 = t601;

    // 0xf23748395b4bb076: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t602;
    *(uint8_t*)0xf23748395b4bb068 = t602;

    // 0xf23748395b4bb078: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t603;
    *(uint8_t*)0xf23748395b4bb068 = t603;

    // 0xf23748395b4bb07a: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t604;
    *(uint8_t*)0xf23748395b4bb068 = t604;

    // 0xf23748395b4bb07c: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t605;
    *(uint8_t*)0xf23748395b4bb068 = t605;

    // 0xf23748395b4bb07e: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t606;
    *(uint8_t*)0xf23748395b4bb068 = t606;

    // 0xf23748395b4bb080: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t607;
    *(uint8_t*)0xf23748395b4bb068 = t607;

    // 0xf23748395b4bb082: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t608;
    *(uint8_t*)0xf23748395b4bb068 = t608;

    // 0xf23748395b4bb084: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t609;
    *(uint8_t*)0xf23748395b4bb068 = t609;

    // 0xf23748395b4bb086: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t610;
    *(uint8_t*)0xf23748395b4bb068 = t610;

    // 0xf23748395b4bb088: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t611;
    *(uint8_t*)0xf23748395b4bb068 = t611;

    // 0xf23748395b4bb08a: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t612;
    *(uint8_t*)0xf23748395b4bb068 = t612;

    // 0xf23748395b4bb08c: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t613;
    *(uint8_t*)0xf23748395b4bb068 = t613;

    // 0xf23748395b4bb08e: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t614;
    *(uint8_t*)0xf23748395b4bb068 = t614;

    // 0xf23748395b4bb090: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t615;
    *(uint8_t*)0xf23748395b4bb068 = t615;

    // 0xf23748395b4bb092: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t616;
    *(uint8_t*)0xf23748395b4bb068 = t616;

    // 0xf23748395b4bb094: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t617;
    *(uint8_t*)0xf23748395b4bb068 = t617;

    // 0xf23748395b4bb096: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t618;
    *(uint8_t*)0xf23748395b4bb068 = t618;

    // 0xf23748395b4bb098: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t619;
    *(uint8_t*)0xf23748395b4bb068 = t619;

    // 0xf23748395b4bb09a: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t620;
    *(uint8_t*)0xf23748395b4bb068 = t620;

    // 0xf23748395b4bb09c: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t621;
    *(uint8_t*)0xf23748395b4bb068 = t621;

    // 0xf23748395b4bb09e: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t622;
    *(uint8_t*)0xf23748395b4bb068 = t622;

    // 0xf23748395b4bb0a0: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t623;
    *(uint8_t*)0xf23748395b4bb068 = t623;

    // 0xf23748395b4bb0a2: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t624;
    *(uint8_t*)0xf23748395b4bb068 = t624;

    // 0xf23748395b4bb0a4: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t625;
    *(uint8_t*)0xf23748395b4bb068 = t625;

    // 0xf23748395b4bb0a6: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t626;
    *(uint8_t*)0xf23748395b4bb068 = t626;

    // 0xf23748395b4bb0a8: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t627;
    *(uint8_t*)0xf23748395b4bb068 = t627;

    // 0xf23748395b4bb0aa: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t628;
    *(uint8_t*)0xf23748395b4bb068 = t628;

    // 0xf23748395b4bb0ac: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t629;
    *(uint8_t*)0xf23748395b4bb068 = t629;

    // 0xf23748395b4bb0ae: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t630;
    *(uint8_t*)0xf23748395b4bb068 = t630;

    // 0xf23748395b4bb0b0: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t631;
    *(uint8_t*)0xf23748395b4bb068 = t631;

    // 0xf23748395b4bb0b2: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t632;
    *(uint8_t*)0xf23748395b4bb068 = t632;

    // 0xf23748395b4bb0b4: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t633;
    *(uint8_t*)0xf23748395b4bb068 = t633;

    // 0xf23748395b4bb0b6: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t634;
    *(uint8_t*)0xf23748395b4bb068 = t634;

    // 0xf23748395b4bb0b8: add byte ptr [rax], al
    *(uint8_t*)0xf23748395b4bb068 = t635;
    *(uint8_t*)0xf23748395b4bb068 = t635;
```
