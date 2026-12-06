# Devirtualized pseudocode — chain driver_14046f146

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046f146` |
| seed | `0x89f32ed32c870be6` |
| insns_emulated | `4000` |
| expected_insns | `1314` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142bf6175` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3507 |
| raw mem_writes | 4180 |
| stmts after lifting | 7687 |
| constant-only writes before fold | 5173 |
| constant-only writes after fold  | 5173 |
| byte-stores coalesced | 458 |
| stmts killed by DCE | 4365 |
| CSE duplicate RHS avoided | 40 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xf14bcffe0160fbd7
   rcx = 0xb38b08fdba29c509
   rdx = 0xfffffffffffffcd8
   r12 = 0x7fff001fecd0
   r13 = 0x1
   rsp = 0x7fff001fec30
   rip = 0x142bf6178
```

## CSE common sub-expressions

```
    t1 = (v7129 - v7136)
    t2 = (v7157 + v7149)
    t3 = (v7125 - v7171)
    t4 = zext<?>(v7213)
    t5 = zext<?>(v7218)
    t6 = zext<?>(v7226)
    t7 = zext<?>(v7235)
    t8 = zext<?>(v7244)
    t9 = (v7264 >> 0x1c)
   t10 = zext<?>(v7273)
   t11 = zext<?>(v7292)
   t12 = zext<?>(v7300)
   t13 = (v7315 >> 0x1d)
   t14 = zext<?>(v7324)
   t15 = concat(0x0, (((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0))
   t16 = concat(0x0, (((~(v7360) & ~(v7364)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v7368)
   t18 = zext<?>(v7379)
   t19 = zext<?>(v7387)
   t20 = zext<?>(v7396)
   t21 = zext<?>(v7405)
   t22 = (v7397 << 0x1d)
   t23 = (v7301 | v7413)
   t24 = (v7427 >> 0x39)
   t25 = (v7454 >> 0x3a)
   t26 = concat(0x300, (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v7484)
   t28 = concat(extract<63:8>(v7485), ((v7498 == 1) ? 0x1 : 0x0))
   t29 = concat(0x0, ((((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0) & ((v7498 == 1) ? 0x1 : 0x0)))
   t30 = concat(0x0, (((((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0) & ((v7498 == 1) ? 0x1 : 0x0)) | (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0)))
   t31 = concat(0x300, (((~(v7518) & ~(v7522)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v7526)
   t33 = zext<?>(v7535)
   t34 = concat(extract<63:8>(v7536), ((v7549 == 1) ? 0x1 : 0x0))
   t35 = concat(0x0, ((((~(v7360) & ~(v7364)) == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)))
   t36 = concat(0x0, (((((~(v7360) & ~(v7364)) == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)) | (((~(v7518) & ~(v7522)) == 1) ? 0x1 : 0x0)))
   t37 = concat(0x0, extract<7:0>(v7456))
   t38 = concat(0x0, (extract<7:0>(v7456) + (((((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0) & ((v7498 == 1) ? 0x1 : 0x0)) | (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0))))
   t39 = concat(0x0, ((extract<7:0>(v7456) + (((((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0) & ((v7498 == 1) ? 0x1 : 0x0)) | (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0))) - (((((~(v7360) & ~(v7364)) == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)) | (((~(v7518) & ~(v7522)) == 1) ? 0x1 : 0x0))))
   t40 = (v7599 & v7420)
   t41 = zext<?>(v7609)
   t42 = (v7610 << 0x3a)
   t43 = (v7601 - v7619)
   t44 = (v7621 + v7612)
   t45 = (v7637 * v2805)
   t46 = (v7639 - v7619)
   t47 = (v7772 * v7774)
   t48 = (v7878 - v7843)
   t49 = (v8057 - v8055)
   t50 = (v8145 - v8138)
   t51 = (v8155 + v8147)
   t52 = -(v8572)
   t53 = (v8759 + v8588)
   t54 = (v8790 * v8792)
   t55 = (v8792 + v8782)
   t56 = (v8794 + v8782)
   t57 = -(v8761)
   t58 = (v8950 - v8954)
   t59 = (v8972 + v8964)
   t60 = -(v9006)
   t61 = (v8800 - v9049)
   t62 = (v8808 - v9049)
   t63 = (v8798 - v9049)
   t64 = (v9049 + v8751)
   t65 = (v9143 + v9141)
   t66 = (v12047 - v12002)
   t67 = (v12049 - v12030)
   t68 = (v12145 - v12147)
   t69 = (v12149 + v12138)
   t70 = (v12165 + v12157)
   t71 = (v12175 + v12147)
   t72 = (v12187 * v12189)
   t73 = (v12189 - v12179)
   t74 = (v12191 - v12179)
   t75 = (v12910 * v12912)
   t76 = (v15042 - v15027)
   t77 = (v15044 - v15007)
   t78 = (v15115 + v15052)
   t79 = (v15007 + v15027)
   t80 = (v15385 - v14902)
   t81 = (v15393 - v14928)
   t82 = (v15409 + v15401)
   t83 = (v15411 + v15419)
   t84 = (v15996 & v15998)
   t85 = (v16000 + v16000)
   t86 = (v16015 + v15998)
   t87 = (v16017 - v16007)
   t88 = (v16025 & v16060)
   t89 = (v16069 >> 0x28)
   t90 = (v16078 >> 0x27)
   t91 = zext<?>(v16087)
   t92 = zext<?>(v16105)
   t93 = (v16035 & v16060)
   t94 = zext<?>(v16140)
   t95 = zext<?>(v16264)
   t96 = (v16265 << 0x28)
   t97 = (v16278 | v16114)
   t98 = (v16285 >> 0x2)
   t99 = (v18277 - v18279)
  t100 = (v18331 + v18279)
  t101 = (v18356 - v18085)
  t102 = (v18372 - v18085)
  t103 = (v18368 + v18085)
  t104 = (v18374 - v18368)
  t105 = (v18358 - v18368)
  t106 = zext<?>(v18801)
  t107 = zext<?>(v18809)
  t108 = zext<?>(v18820)
  t109 = zext<?>(v18829)
  t110 = (v18830 << 0x28)
  t111 = (v18848 + v18856)
  t112 = -(v19336)
  t113 = (v19348 + v19336)
  t114 = (v19568 - v19570)
  t115 = (v19580 + v19570)
  t116 = zext<?>(v20026)
  t117 = zext<?>(v20103)
  t118 = zext<?>(v20446)
  t119 = zext<?>(v20485)
  t120 = zext<?>(v20600)
  t121 = zext<?>(v20715)
  t122 = zext<?>(v21622)
  t123 = zext<?>(v22055)
  t124 = zext<?>(v22058)
  t125 = zext<?>(v22066)
  t126 = zext<?>(v22069)
  t127 = (v22077 >> 0x17)
  t128 = zext<?>(v22086)
  t129 = zext<?>(v22089)
  t130 = zext<?>(v22107)
  t131 = zext<?>(v22110)
  t132 = (v22111 << 0x17)
  t133 = (v22070 | v22121)
  t134 = zext<?>(v22135)
  t135 = (v21957 >> 0x2e)
  t136 = zext<?>(v22160)
  t137 = zext<?>(v22163)
  t138 = (v22164 << 0x2e)
  t139 = (v22181 ^ v22179)
  t140 = (v22185 * v22179)
  t141 = (v22196 >> 0x3c)
  t142 = (v22205 >> 0x20)
  t143 = (v22207 >> (zext<64>(extract<7:0>(v22198)) & 0x3f))
  t144 = (v22128 & v22221)
  t145 = (v22223 | v22172)
  t146 = (v22214 ^ v22192)
  t147 = (v22237 * v22179)
  t148 = (v22250 ^ v22248)
  t149 = (v22252 * v22248)
  t150 = (v22263 >> 0x3c)
  t151 = (v22272 >> 0x20)
  t152 = (v22274 >> (zext<64>(extract<7:0>(v22265)) & 0x3f))
  t153 = (v22281 ^ v22259)
  t154 = (v22288 * v22248)
  t155 = (v22295 ^ v22244)
  t156 = (v22308 ^ v22306)
  t157 = (v22310 * v22306)
  t158 = (v22321 >> 0x3c)
  t159 = (v22341 >> 0x20)
  t160 = (v22343 >> (zext<64>(extract<7:0>(v22323)) & 0x3f))
  t161 = (v22357 ^ v22299)
  t162 = (v22350 ^ v22317)
  t163 = (v22366 * v22306)
  t164 = (v22373 ^ v22244)
  t165 = (v22397 ^ v22377)
  t166 = (v22406 - v22230)
  t167 = (v22230 - v22049)
  t168 = (v22399 | v22359)
  t169 = concat(0x0, ((v22436 == 1) ? 0x1 : 0x0))
  t170 = (v22442 ^ v22440)
  t171 = (v22457 * v22440)
  t172 = (v22468 >> 0x3c)
  t173 = (v22477 >> 0x20)
  t174 = (v22479 >> (zext<64>(extract<7:0>(v22470)) & 0x3f))
  t175 = (v22486 ^ v22464)
  t176 = (v22493 * v22440)
  t177 = (v22500 ^ v22384)
  t178 = concat(0x0, ((v22519 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v22525)
  t180 = (v22526 * v22408)
  t181 = (v22544 + v22416)
  t182 = zext<?>(v22564)
  t183 = zext<?>(v22567)
  t184 = zext<?>(v22575)
  t185 = zext<?>(v22578)
  t186 = (v22586 >> 0x1d)
  t187 = zext<?>(v22595)
  t188 = zext<?>(v22598)
  t189 = zext<?>(v22614)
  t190 = zext<?>(v22623)
  t191 = (v22615 << 0x1d)
  t192 = (v22579 | v22631)
  t193 = (v22645 >> 0x3a)
  t194 = concat(extract<63:8>(v22647), (extract<7:0>(v22647) + zext<?>(v22656)))
  t195 = (v22670 & v22638)
  t196 = zext<?>(v22680)
  t197 = (v22681 << 0x3a)
  t198 = (v22672 | v22683)
  t199 = (v22699 - v22690)
  t200 = (v22709 + v22690)
  t201 = zext<?>(v22721)
  t202 = zext<?>(v22726)
  t203 = concat(0x0, ((v22743 == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v22751)
  t205 = (v22760 << 0x17)
  t206 = (v22727 | v22762)
  t207 = concat(0x0, ((v22788 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v22792)
  t209 = zext<?>(v22800)
  t210 = (v22801 << 0x2e)
  t211 = (v22769 & v22816)
  t212 = (v22818 | v22809)
  t213 = (v23043 - v22825)
  t214 = zext<?>(v23453)
  t215 = (v23458 ^ v23456)
  t216 = (v23462 * v23456)
  t217 = (v23473 >> 0x3c)
  t218 = (v23482 >> 0x20)
  t219 = (v23484 >> (zext<64>(extract<7:0>(v23475)) & 0x3f))
  t220 = (v23491 ^ v23469)
  t221 = (v23507 ^ v23505)
  t222 = (v23509 * v23505)
  t223 = (v23520 >> 0x3c)
  t224 = (v23529 >> 0x20)
  t225 = (v23531 >> (zext<64>(extract<7:0>(v23522)) & 0x3f))
  t226 = (v23498 * v23456)
  t227 = (v23538 ^ v23516)
  t228 = (v23549 * v23505)
  t229 = (v23556 ^ v23545)
  t230 = (v23569 ^ v23567)
  t231 = (v23584 * v23567)
  t232 = (v23595 >> 0x3c)
  t233 = (v23604 >> 0x20)
  t234 = (v23606 >> (zext<64>(extract<7:0>(v23597)) & 0x3f))
  t235 = (v23620 ^ v23560)
  t236 = (v23613 ^ v23591)
  t237 = (v23629 * v23567)
  t238 = (v23636 ^ v23545)
  t239 = (v23647 ^ v23640)
  t240 = zext<?>(v23658)
  t241 = (v23649 | v23622)
  t242 = concat(0x0, ((v23678 == 1) ? 0x1 : 0x0))
  t243 = (v23684 ^ v23682)
  t244 = (v23686 * v23682)
  t245 = (v23697 >> 0x3c)
  t246 = (v23706 >> 0x20)
  t247 = (v23708 >> (zext<64>(extract<7:0>(v23699)) & 0x3f))
  t248 = (v23715 ^ v23693)
  t249 = (v23722 * v23682)
  t250 = (v23729 ^ v23545)
  t251 = concat(0x0, ((v23748 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v23754)
  t253 = zext<?>(v23773)
  t254 = (v23045 * v23781)
  t255 = (v22825 - v22713)
  t256 = (v23792 + v23788)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2050)
  t265 = extract<55:48>(v2050)
  t266 = extract<47:40>(v2050)
  t267 = extract<39:32>(v2050)
  t268 = extract<31:24>(v2050)
  t269 = extract<23:16>(v2050)
  t270 = extract<15:8>(v2050)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2051)
  t293 = extract<55:48>(v2051)
  t294 = extract<47:40>(v2051)
  t295 = extract<39:32>(v2051)
  t296 = extract<31:24>(v2051)
  t297 = extract<23:16>(v2051)
  t298 = extract<15:8>(v2051)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v2403)
  t321 = extract<55:48>(v2403)
  t322 = extract<47:40>(v2403)
  t323 = extract<39:32>(v2403)
  t324 = extract<31:24>(v2403)
  t325 = extract<23:16>(v2403)
  t326 = extract<15:8>(v2403)
  t327 = extract<63:56>(v2059)
  t328 = extract<55:48>(v2059)
  t329 = extract<47:40>(v2059)
  t330 = extract<39:32>(v2059)
  t331 = extract<31:24>(v2059)
  t332 = extract<23:16>(v2059)
  t333 = extract<15:8>(v2059)
  t334 = extract<63:56>(v2049)
  t335 = extract<55:48>(v2049)
  t336 = extract<47:40>(v2049)
  t337 = extract<39:32>(v2049)
  t338 = extract<31:24>(v2049)
  t339 = extract<23:16>(v2049)
  t340 = extract<15:8>(v2049)
  t341 = extract<63:56>(v2805)
  t342 = extract<55:48>(v2805)
  t343 = extract<47:40>(v2805)
  t344 = extract<39:32>(v2805)
  t345 = extract<31:24>(v2805)
  t346 = extract<23:16>(v2805)
  t347 = extract<15:8>(v2805)
  t348 = extract<63:56>(v2818)
  t349 = extract<55:48>(v2818)
  t350 = extract<47:40>(v2818)
  t351 = extract<39:32>(v2818)
  t352 = extract<31:24>(v2818)
  t353 = extract<23:16>(v2818)
  t354 = extract<15:8>(v2818)
  t355 = extract<63:56>(v2940)
  t356 = extract<55:48>(v2940)
  t357 = extract<47:40>(v2940)
  t358 = extract<39:32>(v2940)
  t359 = extract<31:24>(v2940)
  t360 = extract<23:16>(v2940)
  t361 = extract<15:8>(v2940)
  t362 = extract<63:56>(v2953)
  t363 = extract<55:48>(v2953)
  t364 = extract<47:40>(v2953)
  t365 = extract<39:32>(v2953)
  t366 = extract<31:24>(v2953)
  t367 = extract<23:16>(v2953)
  t368 = extract<15:8>(v2953)
  t369 = extract<63:56>(v2979)
  t370 = extract<55:48>(v2979)
  t371 = extract<47:40>(v2979)
  t372 = extract<39:32>(v2979)
  t373 = extract<31:24>(v2979)
  t374 = extract<23:16>(v2979)
  t375 = extract<15:8>(v2979)
  t376 = extract<63:56>(v3005)
  t377 = extract<55:48>(v3005)
  t378 = extract<47:40>(v3005)
  t379 = extract<39:32>(v3005)
  t380 = extract<31:24>(v3005)
  t381 = extract<23:16>(v3005)
  t382 = extract<15:8>(v3005)
  t383 = extract<63:56>(v3031)
  t384 = extract<55:48>(v3031)
  t385 = extract<47:40>(v3031)
  t386 = extract<39:32>(v3031)
  t387 = extract<31:24>(v3031)
  t388 = extract<23:16>(v3031)
  t389 = extract<15:8>(v3031)
  t390 = extract<63:56>(v3044)
  t391 = extract<55:48>(v3044)
  t392 = extract<47:40>(v3044)
  t393 = extract<39:32>(v3044)
  t394 = extract<31:24>(v3044)
  t395 = extract<23:16>(v3044)
  t396 = extract<15:8>(v3044)
  t397 = extract<63:56>(v3057)
  t398 = extract<55:48>(v3057)
  t399 = extract<47:40>(v3057)
  t400 = extract<39:32>(v3057)
  t401 = extract<31:24>(v3057)
  t402 = extract<23:16>(v3057)
  t403 = extract<15:8>(v3057)
  t404 = extract<63:56>(v7136)
  t405 = extract<55:48>(v7136)
  t406 = extract<47:40>(v7136)
  t407 = extract<39:32>(v7136)
  t408 = extract<31:24>(v7136)
  t409 = extract<23:16>(v7136)
  t410 = extract<15:8>(v7136)
  t411 = extract<31:0>(v7211)
  t412 = (v7213 & 0x400)
  t413 = (v7218 + v7218)
  t414 = extract<31:0>((v7211 + v7216))
  t415 = (v7235 - v7226)
  t416 = (extract<31:0>(v7266) & 0x60000)
  t417 = (v7235 & 0x1fffffff)
  t418 = (v7244 & 0x1fffffff)
  t419 = extract<31:0>((v7317 + v7308))
  t420 = (0x400 - v7292)
  t421 = (v7300 - v7292)
  t422 = (v7324 + extract<31:0>(v7349))
  t423 = (v7368 & 0x1fffffff)
  t424 = (v7368 - v7273)
  t425 = (v7387 - extract<31:0>(v7366))
  t426 = (0x1fffffff & v7396)
  t427 = (0x30000 - v7379)
  t428 = (extract<31:0>(v7317) + extract<31:0>(v7349))
  t429 = (v7484 & 0x1fffffff)
  t430 = (v7405 - v7379)
  t431 = (v7273 + extract<31:0>(v7366))
  t432 = -(v7526)
  t433 = (v7535 & 0x1fffffff)
  t434 = ((extract<7:0>(v7456) + (((((~(v7343) & ~(v7347)) == 1) ? 0x1 : 0x0) & ((v7498 == 1) ? 0x1 : 0x0)) | (((~(v7476) & ~(v7480)) == 1) ? 0x1 : 0x0))) - (((((~(v7360) & ~(v7364)) == 1) ? 0x1 : 0x0) & ((v7549 == 1) ? 0x1 : 0x0)) | (((~(v7518) & ~(v7522)) == 1) ? 0x1 : 0x0)))
  t435 = zext<?>(v7608)
  t436 = extract<63:56>(v7738)
  t437 = extract<55:48>(v7738)
  t438 = extract<47:40>(v7738)
  t439 = extract<39:32>(v7738)
  t440 = extract<31:24>(v7738)
  t441 = extract<23:16>(v7738)
  t442 = extract<15:8>(v7738)
  t443 = extract<63:56>(v7906)
  t444 = extract<55:48>(v7906)
  t445 = extract<47:40>(v7906)
  t446 = extract<39:32>(v7906)
  t447 = extract<31:24>(v7906)
  t448 = extract<23:16>(v7906)
  t449 = extract<15:8>(v7906)
  t450 = extract<63:56>(v8080)
  t451 = extract<55:48>(v8080)
  t452 = extract<47:40>(v8080)
  t453 = extract<39:32>(v8080)
  t454 = extract<31:24>(v8080)
  t455 = extract<23:16>(v8080)
  t456 = extract<15:8>(v8080)
  t457 = extract<63:56>(v8190)
  t458 = extract<55:48>(v8190)
  t459 = extract<47:40>(v8190)
  t460 = extract<39:32>(v8190)
  t461 = extract<31:24>(v8190)
  t462 = extract<23:16>(v8190)
  t463 = extract<15:8>(v8190)
  t464 = extract<63:56>(v8584)
  t465 = extract<55:48>(v8584)
  t466 = extract<47:40>(v8584)
  t467 = extract<39:32>(v8584)
  t468 = extract<31:24>(v8584)
  t469 = extract<23:16>(v8584)
  t470 = extract<15:8>(v8584)
  t471 = extract<63:56>(v8761)
  t472 = extract<55:48>(v8761)
  t473 = extract<47:40>(v8761)
  t474 = extract<39:32>(v8761)
  t475 = extract<31:24>(v8761)
  t476 = extract<23:16>(v8761)
  t477 = extract<15:8>(v8761)
  t478 = extract<63:56>(v9026)
  t479 = extract<55:48>(v9026)
  t480 = extract<47:40>(v9026)
  t481 = extract<39:32>(v9026)
  t482 = extract<31:24>(v9026)
  t483 = extract<23:16>(v9026)
  t484 = extract<15:8>(v9026)
  t485 = extract<63:56>(v9153)
  t486 = extract<55:48>(v9153)
  t487 = extract<47:40>(v9153)
  t488 = extract<39:32>(v9153)
  t489 = extract<31:24>(v9153)
  t490 = extract<23:16>(v9153)
  t491 = extract<15:8>(v9153)
  t492 = extract<63:56>(v9456)
  t493 = extract<55:48>(v9456)
  t494 = extract<47:40>(v9456)
  t495 = extract<39:32>(v9456)
  t496 = extract<31:24>(v9456)
  t497 = extract<23:16>(v9456)
  t498 = extract<15:8>(v9456)
  t499 = extract<63:56>(v10464)
  t500 = extract<55:48>(v10464)
  t501 = extract<47:40>(v10464)
  t502 = extract<39:32>(v10464)
  t503 = extract<31:24>(v10464)
  t504 = extract<23:16>(v10464)
  t505 = extract<15:8>(v10464)
  t506 = extract<63:56>(v10477)
  t507 = extract<55:48>(v10477)
  t508 = extract<47:40>(v10477)
  t509 = extract<39:32>(v10477)
  t510 = extract<31:24>(v10477)
  t511 = extract<23:16>(v10477)
  t512 = extract<15:8>(v10477)
  t513 = extract<63:56>(v10503)
  t514 = extract<55:48>(v10503)
  t515 = extract<47:40>(v10503)
  t516 = extract<39:32>(v10503)
  t517 = extract<31:24>(v10503)
  t518 = extract<23:16>(v10503)
  t519 = extract<15:8>(v10503)
  t520 = extract<63:56>(v10516)
  t521 = extract<55:48>(v10516)
  t522 = extract<47:40>(v10516)
  t523 = extract<39:32>(v10516)
  t524 = extract<31:24>(v10516)
  t525 = extract<23:16>(v10516)
  t526 = extract<15:8>(v10516)
  t527 = extract<63:56>(v10570)
  t528 = extract<55:48>(v10570)
  t529 = extract<47:40>(v10570)
  t530 = extract<39:32>(v10570)
  t531 = extract<31:24>(v10570)
  t532 = extract<23:16>(v10570)
  t533 = extract<15:8>(v10570)
  t534 = extract<63:56>(v10568)
  t535 = extract<55:48>(v10568)
  t536 = extract<47:40>(v10568)
  t537 = extract<39:32>(v10568)
  t538 = extract<31:24>(v10568)
  t539 = extract<23:16>(v10568)
  t540 = extract<15:8>(v10568)
  t541 = extract<63:56>(v12248)
  t542 = extract<55:48>(v12248)
  t543 = extract<47:40>(v12248)
  t544 = extract<39:32>(v12248)
  t545 = extract<31:24>(v12248)
  t546 = extract<23:16>(v12248)
  t547 = extract<15:8>(v12248)
  t548 = extract<63:56>(v13637)
  t549 = extract<55:48>(v13637)
  t550 = extract<47:40>(v13637)
  t551 = extract<39:32>(v13637)
  t552 = extract<31:24>(v13637)
  t553 = extract<23:16>(v13637)
  t554 = extract<15:8>(v13637)
  t555 = extract<63:56>(v13643)
  t556 = extract<55:48>(v13643)
  t557 = extract<47:40>(v13643)
  t558 = extract<39:32>(v13643)
  t559 = extract<31:24>(v13643)
  t560 = extract<23:16>(v13643)
  t561 = extract<15:8>(v13643)
  t562 = extract<63:56>(v13665)
  t563 = extract<55:48>(v13665)
  t564 = extract<47:40>(v13665)
  t565 = extract<39:32>(v13665)
  t566 = extract<31:24>(v13665)
  t567 = extract<23:16>(v13665)
  t568 = extract<15:8>(v13665)
  t569 = extract<63:56>(v13673)
  t570 = extract<55:48>(v13673)
  t571 = extract<47:40>(v13673)
  t572 = extract<39:32>(v13673)
  t573 = extract<31:24>(v13673)
  t574 = extract<23:16>(v13673)
  t575 = extract<15:8>(v13673)
  t576 = extract<63:56>(v13683)
  t577 = extract<55:48>(v13683)
  t578 = extract<47:40>(v13683)
  t579 = extract<39:32>(v13683)
  t580 = extract<31:24>(v13683)
  t581 = extract<23:16>(v13683)
  t582 = extract<15:8>(v13683)
  t583 = extract<63:56>(v15027)
  t584 = extract<55:48>(v15027)
  t585 = extract<47:40>(v15027)
  t586 = extract<39:32>(v15027)
  t587 = extract<31:24>(v15027)
  t588 = extract<23:16>(v15027)
  t589 = extract<15:8>(v15027)
  t590 = extract<63:56>(v15579)
  t591 = extract<55:48>(v15579)
  t592 = extract<47:40>(v15579)
  t593 = extract<39:32>(v15579)
  t594 = extract<31:24>(v15579)
  t595 = extract<23:16>(v15579)
  t596 = extract<15:8>(v15579)
  t597 = extract<63:56>(v15592)
  t598 = extract<55:48>(v15592)
  t599 = extract<47:40>(v15592)
  t600 = extract<39:32>(v15592)
  t601 = extract<31:24>(v15592)
  t602 = extract<23:16>(v15592)
  t603 = extract<15:8>(v15592)
  t604 = (extract<31:0>(v16080) & 0x2a74eb)
  t605 = (v16062 - v16095)
  t606 = (extract<31:0>(v16071) + zext<?>(v16099))
  t607 = (v16062 - v16114)
  t608 = extract<63:56>(v16114)
  t609 = extract<55:48>(v16114)
  t610 = extract<47:40>(v16114)
  t611 = extract<39:32>(v16114)
  t612 = extract<31:24>(v16114)
  t613 = extract<23:16>(v16114)
  t614 = extract<15:8>(v16114)
  t615 = (v16105 - (v16087 + zext<?>(v16123)))
  t616 = extract<63:56>(v16141)
  t617 = extract<55:48>(v16141)
  t618 = extract<47:40>(v16141)
  t619 = extract<39:32>(v16141)
  t620 = extract<31:24>(v16140)
  t621 = extract<23:16>(v16140)
  t622 = extract<15:8>(v16140)
  t623 = extract<31:0>((0x153a75 + v16149))
  t624 = extract<63:56>(v16265)
  t625 = extract<55:48>(v16265)
  t626 = extract<47:40>(v16265)
  t627 = extract<39:32>(v16265)
  t628 = extract<31:24>((0x153a75 + v16149))
  t629 = extract<23:16>((0x153a75 + v16149))
  t630 = extract<15:8>((0x153a75 + v16149))
  t631 = extract<63:56>(v16292)
  t632 = extract<55:48>(v16292)
  t633 = extract<47:40>(v16292)
  t634 = extract<39:32>(v16292)
  t635 = extract<31:24>(v16292)
  t636 = extract<23:16>(v16292)
  t637 = extract<15:8>(v16292)
  t638 = extract<63:56>(v16299)
  t639 = extract<55:48>(v16299)
  t640 = extract<47:40>(v16299)
  t641 = extract<39:32>(v16299)
  t642 = extract<31:24>(v16299)
  t643 = extract<23:16>(v16299)
  t644 = extract<15:8>(v16299)
  t645 = extract<63:56>(v18335)
  t646 = extract<55:48>(v18335)
  t647 = extract<47:40>(v18335)
  t648 = extract<39:32>(v18335)
  t649 = extract<31:24>(v18335)
  t650 = extract<23:16>(v18335)
  t651 = extract<15:8>(v18335)
  t652 = extract<63:56>(v18406)
  t653 = extract<55:48>(v18406)
  t654 = extract<47:40>(v18406)
  t655 = extract<39:32>(v18406)
  t656 = extract<31:24>(v18406)
  t657 = extract<23:16>(v18406)
  t658 = extract<15:8>(v18406)
  t659 = extract<63:56>(v18425)
  t660 = extract<55:48>(v18425)
  t661 = extract<47:40>(v18425)
  t662 = extract<39:32>(v18425)
  t663 = extract<31:24>(v18425)
  t664 = extract<23:16>(v18425)
  t665 = extract<15:8>(v18425)
  t666 = (v16264 | 0xfff)
  t667 = -(v18801)
  t668 = (v16140 + v18809)
  t669 = (v18820 + 0x154a74)
  t670 = extract<63:56>(v19217)
  t671 = extract<55:48>(v19217)
  t672 = extract<47:40>(v19217)
  t673 = extract<39:32>(v19217)
  t674 = extract<31:24>(v19217)
  t675 = extract<23:16>(v19217)
  t676 = extract<15:8>(v19217)
  t677 = extract<63:56>(v19352)
  t678 = extract<55:48>(v19352)
  t679 = extract<47:40>(v19352)
  t680 = extract<39:32>(v19352)
  t681 = extract<31:24>(v19352)
  t682 = extract<23:16>(v19352)
  t683 = extract<15:8>(v19352)
  t684 = extract<63:56>(v19584)
  t685 = extract<55:48>(v19584)
  t686 = extract<47:40>(v19584)
  t687 = extract<39:32>(v19584)
  t688 = extract<31:24>(v19584)
  t689 = extract<23:16>(v19584)
  t690 = extract<15:8>(v19584)
  t691 = concat(v13793, v13794, v13795, v13796, v13797, v13798, v13799, v13800, v18346, v18347, v18348, v18349, v18350, v18351, v18352, v18353)
  t692 = concat(v13834, v13835, v13836, v13837, v13838, v13839, v13840, v13841, v19228, v19229, v19230, v19231, v19232, v19233, v19234, v19235)
  t693 = concat(v19361, v19362, v19363, v19364, v19365, v19366, v19367, v19368, v14081, v14082, v14083, v14084, v14085, v14086, v14087, v14088)
  t694 = concat(v14122, v14123, v14124, v14125, v14126, v14127, v14128, v14129, v19496, v19497, v19498, v19499, v19500, v19501, v19502, v19503)
  t695 = concat(v14185, v14186, v14187, v14188, v14189, v14190, v14191, v14192, v14174, v14175, v14176, v14177, v14178, v14179, v14180, v14181)
  t696 = concat(v19593, v19594, v19595, v19596, v19597, v19598, v19599, v19600, v19558, v19559, v19560, v19561, v19562, v19563, v19564, v19565)
  t697 = extract<63:56>(v19875)
  t698 = extract<55:48>(v19875)
  t699 = extract<47:40>(v19875)
  t700 = extract<39:32>(v19875)
  t701 = extract<31:24>(v19875)
  t702 = extract<23:16>(v19875)
  t703 = extract<15:8>(v19875)
  t704 = extract<63:56>(v21514)
  t705 = extract<55:48>(v21514)
  t706 = extract<47:40>(v21514)
  t707 = extract<39:32>(v21514)
  t708 = extract<31:24>(v21514)
  t709 = extract<23:16>(v21514)
  t710 = extract<15:8>(v21514)
  t711 = extract<63:56>(v21527)
  t712 = extract<55:48>(v21527)
  t713 = extract<47:40>(v21527)
  t714 = extract<39:32>(v21527)
  t715 = extract<31:24>(v21527)
  t716 = extract<23:16>(v21527)
  t717 = extract<15:8>(v21527)
  t718 = extract<63:56>(v21568)
  t719 = extract<55:48>(v21568)
  t720 = extract<47:40>(v21568)
  t721 = extract<39:32>(v21568)
  t722 = extract<31:24>(v21568)
  t723 = extract<23:16>(v21568)
  t724 = extract<15:8>(v21568)
  t725 = extract<63:56>(v21594)
  t726 = extract<55:48>(v21594)
  t727 = extract<47:40>(v21594)
  t728 = extract<39:32>(v21594)
  t729 = extract<31:24>(v21594)
  t730 = extract<23:16>(v21594)
  t731 = extract<15:8>(v21594)
  t732 = extract<31:0>(v3057)
  t733 = extract<63:56>(v21623)
  t734 = extract<55:48>(v21623)
  t735 = extract<47:40>(v21623)
  t736 = extract<39:32>(v21623)
  t737 = extract<31:0>(v22053)
  t738 = (v22055 & 0x7fffff)
  t739 = extract<31:0>((0x10 + v21957))
  t740 = (v22066 & 0x7fffff)
  t741 = extract<31:0>(v22079)
  t742 = (v22086 & 0x7fffff)
  t743 = (v22069 - v22058)
  t744 = (v22107 + zext<?>(v22101))
  t745 = (v22110 & 0x7fffff)
  t746 = (v22135 - v22089)
  t747 = extract<31:0>(v22145)
  t748 = (v22160 + zext<?>(v22154))
  t749 = extract<63:56>(v22244)
  t750 = extract<55:48>(v22244)
  t751 = extract<47:40>(v22244)
  t752 = extract<39:32>(v22244)
  t753 = extract<31:24>(v22244)
  t754 = extract<23:16>(v22244)
  t755 = extract<15:8>(v22244)
  t756 = extract<63:56>(v22183)
  t757 = extract<55:48>(v22183)
  t758 = extract<47:40>(v22183)
  t759 = extract<39:32>(v22183)
  t760 = extract<31:24>(v22183)
  t761 = extract<23:16>(v22183)
  t762 = extract<15:8>(v22183)
  t763 = (v22504 - v22511)
  t764 = (extract<31:0>(v22523) & extract<31:0>(v22438))
  t765 = extract<63:56>(v22526)
  t766 = extract<55:48>(v22526)
  t767 = extract<47:40>(v22526)
  t768 = extract<39:32>(v22526)
  t769 = extract<31:24>(v22525)
  t770 = extract<23:16>(v22525)
  t771 = extract<15:8>(v22525)
  t772 = extract<31:0>(v22562)
  t773 = (v22564 & 0x1fffffff)
  t774 = extract<31:0>((0x18 + v22562))
  t775 = (v22575 & 0x1fffffff)
  t776 = extract<31:0>(v22588)
  t777 = (v22595 & 0x1fffffff)
  t778 = (v22578 - v22567)
  t779 = (extract<31:0>(v22588) + zext<?>(v22608))
  t780 = (0x1fffffff & v22614)
  t781 = (v22623 - v22598)
  t782 = (extract<7:0>(v22647) + zext<?>(v22656))
  t783 = zext<?>(v22679)
  t784 = extract<31:0>((0x18 + v22444))
  t785 = (v22721 & 0x7fffff)
  t786 = (v22726 - 0x18)
  t787 = (extract<31:0>(v22079) + extract<31:0>(v22749))
  t788 = (v22751 & 0x7fffff)
  t789 = (extract<31:0>(v22790) & extract<31:0>(v22749))
  t790 = (v22792 + extract<31:0>(v22145))
  t791 = extract<31:0>(v21568)
  t792 = extract<63:56>(v23460)
  t793 = extract<55:48>(v23460)
  t794 = extract<47:40>(v23460)
  t795 = extract<39:32>(v23460)
  t796 = (v22525 | 0x1)
  t797 = (v23733 - v23740)
  t798 = (extract<31:0>(v23752) & extract<31:0>(v23680))
  t799 = extract<63:56>(v23755)
  t800 = extract<55:48>(v23755)
  t801 = extract<47:40>(v23755)
  t802 = extract<39:32>(v23755)
  t803 = extract<31:24>(v23754)
  t804 = extract<23:16>(v23754)
  t805 = extract<15:8>(v23754)
  t806 = (v23658 | v23754)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412ad94a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14178db7b: mov rbp, rsp
    rbp = v2770;

    // 0x14178db85: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14178db90: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14178db99: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14178dba5: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14178dbad: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14178dbf0: mov rcx, r14
    rcx = v2879;

    // 0x14178dc13: add rax, rdx
    rax = v2924;

    // 0x14178dc16: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14178dc22: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14178dc31: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14178dc40: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14178dc4f: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14178dc5b: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14178dc79: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14178dc88: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14178dc97: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14178dcc7: mov rcx, r14
    rcx = v2879;

    // 0x14178dce5: add rax, rdx
    rax = v3129;

    // 0x14178dd07: mov rcx, r14
    rcx = v2879;

    // 0x14178dd21: add rax, rdx
    rax = v3193;

    // 0x14178dd3d: mov rdx, r10
    rdx = v3211;

    // 0x14178dd40: xor rdx, rax
    rdx = v3213;

    // 0x14178dd47: mov rcx, rdx
    rcx = v3224;

    // 0x14178dd4e: mov rsi, rdx
    rsi = v3224;

    // 0x14178dd62: mov r8, r10
    r8 = v3211;

    // 0x14178dd65: xor r8, rdi
    r8 = v3253;

    // 0x14178dd6c: mov rcx, r8
    rcx = v3264;

    // 0x14178dd73: mov r9, r8
    r9 = v3264;

    // 0x14178ddb2: mov r15, r9
    r15 = v3311;

    // 0x14178ddd8: mov r8, r10
    r8 = v3211;

    // 0x14178dddf: xor r8, rsi
    r8 = v3382;

    // 0x14178dde6: mov rcx, r8
    rcx = v3404;

    // 0x14178dded: mov r9, r8
    r9 = v3404;

    // 0x14178ddf4: shr r9, cl
    r9 = v3419;

    // 0x14178de21: or rcx, rdi
    rcx = v3362;

    // 0x14178de32: xor r10, rdi
    r10 = v3507;

    // 0x14178de39: mov rcx, r10
    rcx = v3516;

    // 0x14178de40: mov r9, r10
    r9 = v3516;

    // 0x14178de7b: mov r9, rbx
    r9 = v3326;

    // 0x14178de82: imul rcx, r15
    rcx = v3606;

    // 0x14178de90: mov r10, r11
    r10 = v2831;

    // 0x14178de99: mov r11, qword ptr [rbp - 8]
    r11 = v2875;

    // 0x14178deaa: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3147;

    // 0x14178deae: mov rsi, rbx
    rsi = v3680;

    // 0x14178debb: add rax, rdx
    rax = v3649;

    // 0x14178def1: imul rcx, r15
    rcx = v3742;

    // 0x14178df0c: add r8, rax
    r8 = v3794;

    // 0x14178df16: mov rdx, rax
    rdx = v3814;

    // 0x14178df19: or rdx, rcx
    rdx = v3816;

    // 0x14178df1f: add rdx, rax
    rdx = v3827;

    // 0x14178df29: add rax, rcx
    rax = v3816;

    // 0x14178df4c: or rax, rsi
    rax = v3901;

    // 0x14178df60: mov rcx, r10
    rcx = v3639;

    // 0x14178df97: mov rcx, r13
    rcx = v2833;

    // 0x14178dfc5: mov rax, r9
    rax = v3604;

    // 0x14178dfd9: mov rsi, rcx
    rsi = v4044;

    // 0x14178dfdc: mov r9, rcx
    r9 = v4044;

    // 0x14178dfdf: xor rsi, rdx
    rsi = v4046;

    // 0x14178dfe6: mov rcx, rsi
    rcx = v4059;

    // 0x14178dfed: mov r14, rsi
    r14 = v4059;

    // 0x14178e015: mov rdx, r9
    rdx = v4050;

    // 0x14178e018: mov r11, r9
    r11 = v4050;

    // 0x14178e01b: xor rdx, rax
    rdx = v4109;

    // 0x14178e022: mov rcx, rdx
    rcx = v4122;

    // 0x14178e029: mov rsi, rdx
    rsi = v4122;

    // 0x14178e054: mov rax, r11
    rax = v4113;

    // 0x14178e05e: xor rax, rdx
    rax = v4178;

    // 0x14178e065: mov rcx, rax
    rcx = v4200;

    // 0x14178e06c: mov rsi, rax
    rsi = v4200;

    // 0x14178e095: imul rdi, r15
    rdi = v3957;

    // 0x14178e0b5: imul r13, r15
    r13 = v4017;

    // 0x14178e0bb: or rcx, r9
    rcx = v4171;

    // 0x14178e0cc: mov rax, r11
    rax = v4113;

    // 0x14178e0cf: xor rax, r15
    rax = v4334;

    // 0x14178e0d6: mov rcx, rax
    rcx = v4345;

    // 0x14178e0dd: mov r9, rax
    r9 = v4345;

    // 0x14178e0f1: mov r11, qword ptr [rbp - 0x38]
    r11 = v3908;

    // 0x14178e126: imul r10, rax
    r10 = v4090;

    // 0x14178e141: mov r14, qword ptr [rbp - 8]
    r14 = v2875;

    // 0x14178e155: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2833;

    // 0x14178e177: sub rdx, rax
    rdx = v4531;

    // 0x14178e191: add rbx, rax
    rbx = v4565;

    // 0x14178e198: add rbx, rcx
    rbx = v4573;

    // 0x14178e1b3: mov r13, rdi
    r13 = v4499;

    // 0x14178e1c6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3604;

    // 0x14178e1e5: mov r9, rcx
    r9 = v4639;

    // 0x14178e1f2: mov r8, r15
    r8 = v4595;

    // 0x14178e1f5: xor r8, rsi
    r8 = v4649;

    // 0x14178e1fc: mov rcx, r8
    rcx = v4660;

    // 0x14178e203: mov r12, r8
    r12 = v4660;

    // 0x14178e22b: mov r9, r15
    r9 = v4595;

    // 0x14178e22e: xor r9, r8
    r9 = v4710;

    // 0x14178e235: mov rcx, r9
    rcx = v4721;

    // 0x14178e23c: mov rsi, r9
    rsi = v4721;

    // 0x14178e25a: mov r9, r15
    r9 = v4595;

    // 0x14178e25d: xor r9, r8
    r9 = v4768;

    // 0x14178e264: mov rcx, r9
    rcx = v4779;

    // 0x14178e26b: mov r10, r9
    r10 = v4779;

    // 0x14178e29d: mov r12, qword ptr [rbp - 0x40]
    r12 = v3597;

    // 0x14178e2a1: imul rdi, r12
    rdi = v4620;

    // 0x14178e2af: or r9, rcx
    r9 = v4810;

    // 0x14178e2c0: mov r10, r15
    r10 = v4595;

    // 0x14178e2c3: xor r10, r9
    r10 = v4889;

    // 0x14178e2ca: mov rcx, r10
    rcx = v4900;

    // 0x14178e2d1: mov r14, r10
    r14 = v4900;

    // 0x14178e304: imul r11, rcx
    r11 = v4691;

    // 0x14178e30e: sub rdx, rbx
    rdx = v4999;

    // 0x14178e325: add rdi, rbx
    rdi = v5025;

    // 0x14178e328: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4509;

    // 0x14178e330: add rdi, rax
    rdi = v5033;

    // 0x14178e375: add rcx, rdx
    rcx = v5101;

    // 0x14178e38d: sub r8, r15
    r8 = v5134;

    // 0x14178e390: imul r8, qword ptr [rbp - 0x20]
    r8 = v5136;

    // 0x14178e3a2: sub rcx, r15
    rcx = v5157;

    // 0x14178e3b2: imul rcx, rax
    rcx = v5178;

    // 0x14178e3b6: mov rsi, rcx
    rsi = v5188;

    // 0x14178e3c3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3211;

    // 0x14178e3c7: xor rdi, rax
    rdi = v5194;

    // 0x14178e3ce: mov rcx, rdi
    rcx = v5205;

    // 0x14178e3d5: mov rdx, rdi
    rdx = v5205;

    // 0x14178e3df: add r8, r15
    r8 = v5144;

    // 0x14178e3ed: mov r9, rdx
    r9 = v5251;

    // 0x14178e3fa: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3072;

    // 0x14178e401: mov rdi, r8
    rdi = v5259;

    // 0x14178e404: xor rdi, rdx
    rdi = v5257;

    // 0x14178e40b: mov rcx, rdi
    rcx = v5270;

    // 0x14178e412: mov rax, rdi
    rax = v5270;

    // 0x14178e420: mov rbx, r9
    rbx = v5299;

    // 0x14178e43b: mov rdi, r8
    rdi = v5259;

    // 0x14178e43e: mov rsi, r8
    rsi = v5259;

    // 0x14178e441: xor rdi, rdx
    rdi = v5330;

    // 0x14178e448: mov rcx, rdi
    rcx = v5343;

    // 0x14178e44f: mov r8, rdi
    r8 = v5343;

    // 0x14178e47a: mov r9, rsi
    r9 = v5334;

    // 0x14178e47d: xor r9, r8
    r9 = v5399;

    // 0x14178e484: mov rcx, r9
    rcx = v5410;

    // 0x14178e48b: mov rdi, r9
    rdi = v5410;

    // 0x14178e4a9: mov r9, rsi
    r9 = v5334;

    // 0x14178e4ac: xor r9, r8
    r9 = v5457;

    // 0x14178e4b3: mov rcx, r9
    rcx = v5468;

    // 0x14178e4ba: mov r10, r9
    r10 = v5468;

    // 0x14178e4d4: mov rsi, rcx
    rsi = v5506;

    // 0x14178e51c: mov rsi, rcx
    rsi = v5594;

    // 0x14178e52d: mov rdi, r14
    rdi = v5242;

    // 0x14178e530: xor rdi, r8
    rdi = v5614;

    // 0x14178e537: mov rcx, rdi
    rcx = v5625;

    // 0x14178e53e: mov rdx, rdi
    rdx = v5625;

    // 0x14178e555: mov r10, r14
    r10 = v5242;

    // 0x14178e558: xor r10, r9
    r10 = v5661;

    // 0x14178e55f: mov rcx, r10
    rcx = v5672;

    // 0x14178e566: mov rdi, r10
    rdi = v5672;

    // 0x14178e588: mov r9, r14
    r9 = v5242;

    // 0x14178e58b: mov r15, r14
    r15 = v5242;

    // 0x14178e58e: xor r9, r8
    r9 = v5723;

    // 0x14178e595: mov rcx, r9
    rcx = v5736;

    // 0x14178e59c: mov r10, r9
    r10 = v5736;

    // 0x14178e5ca: imul rax, rsi
    rax = v5546;

    // 0x14178e5d1: mov r14, r13
    r14 = v4599;

    // 0x14178e5d4: mov r13, qword ptr [rbp - 8]
    r13 = v2875;

    // 0x14178e5f0: or r8, rcx
    r8 = v5767;

    // 0x14178e600: mov r9, r15
    r9 = v5727;

    // 0x14178e60a: xor r9, r8
    r9 = v5852;

    // 0x14178e611: mov rcx, r9
    rcx = v5874;

    // 0x14178e618: mov r10, r9
    r10 = v5874;

    // 0x14178e646: mov rsi, r9
    rsi = v5947;

    // 0x14178e653: mov r10, r15
    r10 = v5727;

    // 0x14178e656: xor r10, r9
    r10 = v5951;

    // 0x14178e65d: mov rcx, r10
    rcx = v5962;

    // 0x14178e664: mov r11, r10
    r11 = v5962;

    // 0x14178e674: mov rbx, rsi
    rbx = v5993;

    // 0x14178e68c: add rdx, rax
    rdx = v5801;

    // 0x14178e68f: mov rdi, r11
    rdi = v6024;

    // 0x14178e69f: mov r12, qword ptr [rbp - 0x30]
    r12 = v2907;

    // 0x14178e6a3: mov r10, r12
    r10 = v6062;

    // 0x14178e6ad: mov rcx, r10
    rcx = v6073;

    // 0x14178e6b4: mov r8, r10
    r8 = v6073;

    // 0x14178e6dc: mov r10, r12
    r10 = v6062;

    // 0x14178e6e6: mov rcx, r10
    rcx = v6134;

    // 0x14178e6ed: mov rdi, r10
    rdi = v6134;

    // 0x14178e70b: mov r10, r12
    r10 = v6062;

    // 0x14178e715: mov rcx, r10
    rcx = v6192;

    // 0x14178e71c: mov r11, r10
    r11 = v6192;

    // 0x14178e757: mov r10, r12
    r10 = v6062;

    // 0x14178e761: mov rcx, r10
    rcx = v6275;

    // 0x14178e768: mov r11, r10
    r11 = v6275;

    // 0x14178e7a1: mov r8, qword ptr [rbp - 0xe8]
    r8 = v4113;

    // 0x14178e7a8: xor r8, rdi
    r8 = v6351;

    // 0x14178e7af: mov rcx, r8
    rcx = v6362;

    // 0x14178e7b6: mov r10, r8
    r10 = v6362;

    // 0x14178e7c7: mov rax, r9
    rax = v6398;

    // 0x14178e7e0: add rsi, rdx
    rsi = v6042;

    // 0x14178e7e3: mov r8, r10
    r8 = v6429;

    // 0x14178e7f3: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4595;

    // 0x14178e7fa: mov r10, r12
    r10 = v6467;

    // 0x14178e7fd: xor r10, r9
    r10 = v6465;

    // 0x14178e804: mov rcx, r10
    rcx = v6478;

    // 0x14178e80b: mov rdi, r10
    rdi = v6478;

    // 0x14178e833: mov r10, r12
    r10 = v6467;

    // 0x14178e836: xor r10, r8
    r10 = v6528;

    // 0x14178e83d: mov rcx, r10
    rcx = v6539;

    // 0x14178e844: mov r9, r10
    r9 = v6539;

    // 0x14178e862: mov r10, r12
    r10 = v6467;

    // 0x14178e865: xor r10, r8
    r10 = v6586;

    // 0x14178e86c: mov rcx, r10
    rcx = v6597;

    // 0x14178e873: mov r11, r10
    r11 = v6597;

    // 0x14178e8a5: mov r15, qword ptr [rbp - 0x50]
    r15 = v4509;

    // 0x14178e8ac: mov r13, r14
    r13 = v5807;

    // 0x14178e8b2: lea rdi, [rsi + rdx]
    rdi = v6447;

    // 0x14178e8de: mov r11, r12
    r11 = v6467;

    // 0x14178e8e1: xor r11, r10
    r11 = v6717;

    // 0x14178e8e8: mov rcx, r11
    rcx = v6728;

    // 0x14178e8ef: mov r14, r11
    r14 = v6728;

    // 0x14178e924: mov r11, r12
    r11 = v6467;

    // 0x14178e927: xor r11, rax
    r11 = v6801;

    // 0x14178e92e: mov rcx, r11
    rcx = v6812;

    // 0x14178e935: mov r14, r11
    r14 = v6812;

    // 0x14178e945: mov rbx, r10
    rbx = v6843;

    // 0x14178e959: sub r14, rdx
    r14 = v6881;

    // 0x14178e95c: sub r14, r8
    r14 = v6889;

    // 0x14178e96c: mov r14, qword ptr [rbp - 0x10]
    r14 = v4961;

    // 0x14178e981: mov r11, r12
    r11 = v6467;

    // 0x14178e984: xor r11, r10
    r11 = v6935;

    // 0x14178e98b: mov rcx, r11
    rcx = v6946;

    // 0x14178e992: mov rax, r11
    rax = v6946;

    // 0x14178e9ab: mov rcx, rax
    rcx = v6986;

    // 0x14178e9b1: sub rcx, rdx
    rcx = v7006;

    // 0x14178e9b8: sub rcx, r8
    rcx = v7014;

    // 0x14178e9bb: sub rcx, r9
    rcx = v7026;

    // 0x14178e9d2: add rdi, r8
    rdi = v7052;

    // 0x14178e9d5: add rdi, r9
    rdi = v7060;

    // 0x14178e9e9: add rcx, rax
    rcx = v7078;

    // 0x14178e9f0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2805;

    // 0x14178e9f4: sub rdx, r12
    rdx = v7109;

    // 0x14178e9f7: mov rax, qword ptr [rbp - 0x60]
    rax = v5594;

    // 0x14178e9fb: imul rax, rdx
    rax = v7111;

    // 0x14178e9ff: mov rdi, rdx
    rdi = v7111;

    // 0x14178ea0f: lea rcx, [r12 + rax]
    rcx = v7121;

    // 0x14178ea17: sub rdx, rcx
    rdx = t1;

    // 0x14178ea24: add rsi, rdx
    rsi = t2;

    // 0x14178ea2c: add rax, rsi
    rax = v7121;

    // 0x14178ea2f: sub rdi, rax
    rdi = t3;

    // 0x14178ea32: mov rax, qword ptr [rbp - 0x40]
    rax = v5993;

    // 0x14178ea36: or rax, qword ptr [rbp - 8]
    rax = v6398;

    // 0x14178ea42: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2953;

    // 0x14178ea49: mov eax, edx
    rax = t4;

    // 0x14178ea4b: mov r12, qword ptr [rbp - 0x30]
    r12 = v2907;

    // 0x14178ea4f: and eax, r12d
    rax = t5;

    // 0x14178ea52: add eax, eax
    rax = t6;

    // 0x14178ea54: lea r15d, [rdx + r12]
    r15 = t7;

    // 0x14178ea58: mov rdi, r12
    rdi = v7216;

    // 0x14178ea5b: mov r12, rdx
    r12 = v7211;

    // 0x14178ea5e: mov r14d, r15d
    r14 = t7;

    // 0x14178ea61: sub r15d, eax
    r15 = t8;

    // 0x14178ea64: mov rbx, rdi
    rbx = v7238;

    // 0x14178ea67: mov rax, rdi
    rax = v7238;

    // 0x14178ea6e: mov rdi, rdx
    rdi = v7211;

    // 0x14178ea71: shr rdi, 0x1c
    rdi = t9;

    // 0x14178ea75: and edi, eax
    rdi = t10;

    // 0x14178ea82: and r14d, r11d
    r14 = t11;

    // 0x14178ea85: and r15d, r11d
    r15 = t12;

    // 0x14178ea8c: mov r10, rdx
    r10 = v7211;

    // 0x14178ea8f: shr r10, 0x1d
    r10 = t13;

    // 0x14178ea93: lea edx, [r10 + rbx]
    rdx = t14;

    // 0x14178eaa0: seta r8b
    r8 = t15;

    // 0x14178eaaa: seta r9b
    r9 = t16;

    // 0x14178eaae: add edx, r8d
    rdx = t17;

    // 0x14178eab1: mov r13d, edx
    r13 = t17;

    // 0x14178eab4: and r13d, r11d
    r13 = t18;

    // 0x14178eab7: sub edx, edi
    rdx = t19;

    // 0x14178eab9: sub edx, r9d
    rdx = t20;

    // 0x14178eabc: and r11d, edx
    r11 = t21;

    // 0x14178eabf: shl rdx, 0x1d
    rdx = t22;

    // 0x14178eac3: or r15, rdx
    r15 = t23;

    // 0x14178eac6: mov rcx, r12
    rcx = v7240;

    // 0x14178eac9: shr rcx, 0x39
    rcx = t24;

    // 0x14178eacd: mov rax, qword ptr [rbp - 0x30]
    rax = v2907;

    // 0x14178ead1: mov rdx, rax
    rdx = v7436;

    // 0x14178eada: mov rdx, r12
    rdx = v7240;

    // 0x14178eadd: shr rdx, 0x3a
    rdx = t25;

    // 0x14178eae1: mov r14, rax
    r14 = v7436;

    // 0x14178eae4: mov r12, rax
    r12 = v7436;

    // 0x14178eaee: seta bl
    rbx = t26;

    // 0x14178eaf1: add r10d, r8d
    r10 = t27;

    // 0x14178eafb: sete r10b
    r10 = t28;

    // 0x14178eaff: and r8b, r10b
    r8 = t29;

    // 0x14178eb02: or r8b, bl
    r8 = t30;

    // 0x14178eb08: seta bl
    rbx = t31;

    // 0x14178eb0b: add edi, r9d
    rdi = t32;

    // 0x14178eb0e: neg edi
    rdi = t33;

    // 0x14178eb16: sete dil
    rdi = t34;

    // 0x14178eb1a: and r9b, dil
    r9 = t35;

    // 0x14178eb1d: or r9b, bl
    r9 = t36;

    // 0x14178eb20: add r9b, cl
    r9 = t36;

    // 0x14178eb23: add r14b, dl
    r14 = t37;

    // 0x14178eb26: add r14b, r8b
    r14 = t38;

    // 0x14178eb29: sub r14b, r9b
    r14 = t39;

    // 0x14178eb36: and rdi, r15
    rdi = t40;

    // 0x14178eb39: movzx eax, r14b
    rax = t41;

    // 0x14178eb3d: shl rax, 0x3a
    rax = t42;

    // 0x14178eb41: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7136;

    // 0x14178eb45: sub rdi, rcx
    rdi = t43;

    // 0x14178eb48: add rdi, rax
    rdi = t44;

    // 0x14178eb55: imul rax, qword ptr [rbp - 0x28]
    rax = t45;

    // 0x14178eb5a: sub rdi, rsi
    rdi = v7629;

    // 0x14178eb5d: sub rax, rcx
    rax = t46;

    // 0x14178eb60: sub rax, rsi
    rax = v7651;

    // 0x14178eb63: add rsi, rcx
    rsi = v7619;

    // 0x14178eb66: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7196;

    // 0x14178eb6a: sub rdi, rcx
    rdi = v7643;

    // 0x14178eb6d: sub rax, rcx
    rax = v7659;

    // 0x14178eb70: add rsi, rcx
    rsi = v7667;

    // 0x14178eb73: mov r15, qword ptr [rbp - 0x48]
    r15 = v6691;

    // 0x14178eb7b: sub rax, rdi
    rax = v7685;

    // 0x14178eb7e: add rsi, rdi
    rsi = v7693;

    // 0x14178eb81: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6843;

    // 0x14178eb85: or rdx, qword ptr [rbp - 0x10]
    rdx = v6917;

    // 0x14178eb8d: mov r10, rdx
    r10 = v7725;

    // 0x14178eb90: add rsi, rax
    rsi = v7715;

    // 0x14178eb93: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2673;

    // 0x14178eb9a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7090;

    // 0x14178ebaf: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2818;

    // 0x14178ebb6: imul rax, rcx
    rax = t47;

    // 0x14178ebba: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3072;

    // 0x14178ebc1: sub rcx, r14
    rcx = v7774;

    // 0x14178ebc4: mov r9, qword ptr [rbp - 0x40]
    r9 = v5993;

    // 0x14178ebc8: mov rdx, r9
    rdx = v7790;

    // 0x14178ebcb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5811;

    // 0x14178ebcf: or rdx, rsi
    rdx = v7794;

    // 0x14178ebd6: mov r8, qword ptr [rbp - 0x60]
    r8 = v5594;

    // 0x14178ebda: or rdx, r8
    rdx = v7814;

    // 0x14178ebe4: mov rdi, qword ptr [rbp - 8]
    rdi = v6398;

    // 0x14178ebe8: or rdx, rdi
    rdx = v7816;

    // 0x14178ebeb: imul rdx, rcx
    rdx = v7782;

    // 0x14178ebef: mov r11, r10
    r11 = v7736;

    // 0x14178ebf6: or r11, r15
    r11 = v7701;

    // 0x14178ebfd: sub rax, r14
    rax = v7776;

    // 0x14178ec00: sub rax, rdx
    rax = t48;

    // 0x14178ec03: add rdx, r14
    rdx = v7843;

    // 0x14178ec0a: add rax, rdx
    rax = v7894;

    // 0x14178ec11: mov rax, rsi
    rax = v7794;

    // 0x14178ec14: mov r14, rsi
    r14 = v7794;

    // 0x14178ec17: or rax, r15
    rax = v7701;

    // 0x14178ec27: mov rdx, qword ptr [rbp - 0x118]
    rdx = v5570;

    // 0x14178ec30: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3478;

    // 0x14178ec37: or r11, qword ptr [rbp - 0x140]
    r11 = v3369;

    // 0x14178ec3e: or r11, qword ptr [rbp - 0x130]
    r11 = v3580;

    // 0x14178ec45: or r11, rdx
    r11 = v7955;

    // 0x14178ec48: or rax, rdi
    rax = v7834;

    // 0x14178ec4b: or rax, r10
    rax = v7736;

    // 0x14178ec4e: or r11, rax
    r11 = v7992;

    // 0x14178ec51: or r11, r9
    r11 = v7790;

    // 0x14178ec73: add rdx, rcx
    rdx = v8030;

    // 0x14178ec7e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3031;

    // 0x14178ec85: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2940;

    // 0x14178ec8c: sub rcx, rdx
    rcx = t49;

    // 0x14178ec8f: or rax, r9
    rax = v7790;

    // 0x14178ec92: mov r12, r9
    r12 = v7790;

    // 0x14178ec99: add rcx, rdx
    rcx = v8055;

    // 0x14178ec9c: mov r15, rbx
    r15 = v7746;

    // 0x14178eca3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2953;

    // 0x14178ecaa: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3147;

    // 0x14178ecae: sub rcx, rdx
    rcx = v8101;

    // 0x14178ecb5: add rcx, rdx
    rcx = v8103;

    // 0x14178ecd0: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2979;

    // 0x14178ecd7: sub rsi, rcx
    rsi = t50;

    // 0x14178ece4: add rdx, rsi
    rdx = t51;

    // 0x14178ece7: mov rsi, rax
    rsi = v8067;

    // 0x14178ecea: mov r9, r8
    r9 = v7814;

    // 0x14178eced: or rsi, r8
    rsi = v7814;

    // 0x14178ecf0: imul rsi, rdx
    rsi = v8157;

    // 0x14178ed01: add rdx, rsi
    rdx = v8176;

    // 0x14178ed0b: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5727;

    // 0x14178ed17: mov rsi, rdx
    rsi = v8213;

    // 0x14178ed28: mov r11, qword ptr [rbp - 0x70]
    r11 = v2992;

    // 0x14178ed2c: mov rsi, r11
    rsi = v8228;

    // 0x14178ed2f: mov r10, qword ptr [rbp - 0x138]
    r10 = v3684;

    // 0x14178ed36: sub rsi, r10
    rsi = v8230;

    // 0x14178ed39: mov rdi, r8
    rdi = v7814;

    // 0x14178ed40: add r10, rdi
    r10 = v8244;

    // 0x14178ed50: add rdx, rcx
    rdx = v8263;

    // 0x14178ed61: or r8, rdx
    r8 = v8267;

    // 0x14178ed72: sub r13, r10
    r13 = v8308;

    // 0x14178ed79: mov r8, r14
    r8 = v7927;

    // 0x14178ed7c: add rdi, r13
    rdi = v8320;

    // 0x14178ed7f: sub rsi, rdi
    rsi = v8234;

    // 0x14178ed9a: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5299;

    // 0x14178eda4: mov rdi, r8
    rdi = v8324;

    // 0x14178edab: add r14, rdx
    r14 = v8350;

    // 0x14178edae: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6024;

    // 0x14178edc5: mov r11, r8
    r11 = v8386;

    // 0x14178edd2: imul rbx, r9
    rbx = v8396;

    // 0x14178edeb: mov rdx, r12
    rdx = v8074;

    // 0x14178edf6: sub rbx, r8
    rbx = v8398;

    // 0x14178ee12: sub rcx, r10
    rcx = v8344;

    // 0x14178ee15: sub rcx, rdx
    rcx = v8481;

    // 0x14178ee18: sub rcx, r13
    rcx = v8489;

    // 0x14178ee1b: add r13, r10
    r13 = v8248;

    // 0x14178ee1e: sub rsi, rdx
    rsi = v8334;

    // 0x14178ee21: add r13, rdx
    r13 = v8477;

    // 0x14178ee29: sub rsi, rcx
    rsi = v8513;

    // 0x14178ee2c: add r13, rcx
    r13 = v8529;

    // 0x14178ee34: add r13, rsi
    r13 = v8549;

    // 0x14178ee3e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3044;

    // 0x14178ee45: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4417;

    // 0x14178ee49: sub rcx, r12
    rcx = t52;

    // 0x14178ee4c: imul rcx, r9
    rcx = v8576;

    // 0x14178ee50: mov r8, rcx
    r8 = v8584;

    // 0x14178ee61: imul r11, r9
    r11 = v8601;

    // 0x14178ee65: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3072;

    // 0x14178ee7e: add rdx, rsi
    rdx = v8607;

    // 0x14178ee81: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3005;

    // 0x14178ee88: sub rdi, rsi
    rdi = v8627;

    // 0x14178ee99: add rsi, rdi
    rsi = v8629;

    // 0x14178eea0: add rsi, rdx
    rsi = v8619;

    // 0x14178eeb4: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8006;

    // 0x14178eec9: add rcx, rax
    rcx = v8682;

    // 0x14178eedb: mov rax, qword ptr [rbp - 0xe0]
    rax = v3031;

    // 0x14178eee2: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4595;

    // 0x14178eee9: sub rax, rdx
    rax = v8707;

    // 0x14178eef0: add rax, rdx
    rax = v8709;

    // 0x14178ef12: mov rcx, r12
    rcx = v8572;

    // 0x14178ef15: add rcx, r8
    rcx = t53;

    // 0x14178ef36: mov rax, qword ptr [rbp - 0x168]
    rax = v3057;

    // 0x14178ef3d: imul r8, rax
    r8 = t54;

    // 0x14178ef41: lea r9, [rax + r13]
    r9 = t55;

    // 0x14178ef45: add r8, r13
    r8 = t56;

    // 0x14178ef48: add r13, rdx
    r13 = v8782;

    // 0x14178ef4b: sub rdx, rcx
    rdx = t57;

    // 0x14178ef58: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4113;

    // 0x14178ef5f: mov rdi, r10
    rdi = v8826;

    // 0x14178ef62: xor rdi, rcx
    rdi = v8824;

    // 0x14178ef69: mov rcx, rdi
    rcx = v8837;

    // 0x14178ef70: mov rsi, rdi
    rsi = v8837;

    // 0x14178ef89: xor r10, r12
    r10 = v8870;

    // 0x14178ef90: mov rcx, r10
    rcx = v8879;

    // 0x14178ef97: mov rax, r10
    rax = v8879;

    // 0x14178efd7: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8761;

    // 0x14178efde: sub rax, rsi
    rax = t58;

    // 0x14178efe1: sub rax, rdx
    rax = v8956;

    // 0x14178efee: add rcx, rax
    rcx = t59;

    // 0x14178eff1: lea rax, [rsi + rdx]
    rax = v8954;

    // 0x14178eff5: add rdx, qword ptr [rbp - 0x38]
    rdx = v8584;

    // 0x14178eff9: mov rsi, qword ptr [rbp - 8]
    rsi = v6398;

    // 0x14178f001: add rax, rcx
    rax = v8982;

    // 0x14178f004: add rdx, rcx
    rdx = v8984;

    // 0x14178f007: neg rdx
    rdx = t60;

    // 0x14178f00f: add rdx, rax
    rdx = v8998;

    // 0x14178f012: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x14178f021: mov rax, qword ptr [rbp - 0x90]
    rax = v7816;

    // 0x14178f028: imul rax, r9
    rax = v8798;

    // 0x14178f02c: sub r8, rax
    r8 = t61;

    // 0x14178f033: mov rdx, rsi
    rdx = v8992;

    // 0x14178f036: sub r13, rax
    r13 = t62;

    // 0x14178f039: sub r13, r8
    r13 = v9067;

    // 0x14178f03c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6691;

    // 0x14178f044: sub r9, rax
    r9 = t63;

    // 0x14178f047: sub r9, r8
    r9 = v9089;

    // 0x14178f04a: sub r9, r13
    r9 = v9097;

    // 0x14178f052: add rax, r15
    rax = t64;

    // 0x14178f055: add rax, r8
    rax = v9117;

    // 0x14178f058: add rax, r13
    rax = v9125;

    // 0x14178f05b: mov rcx, rax
    rcx = v9133;

    // 0x14178f068: add rax, rcx
    rax = t65;

    // 0x14178f06b: add rax, r9
    rax = v9145;

    // 0x14178f076: mov rax, qword ptr [rbp - 0x128]
    rax = v6429;

    // 0x14178f080: mov r8, qword ptr [rbp - 0x70]
    r8 = v8429;

    // 0x14178f084: sub rax, r8
    rax = v9174;

    // 0x14178f087: mov rcx, rax
    rcx = v9184;

    // 0x14178f09b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6986;

    // 0x14178f0a2: sub rcx, r8
    rcx = v9210;

    // 0x14178f0a5: sub rcx, rax
    rcx = v9218;

    // 0x14178f0a8: mov rsi, rcx
    rsi = v9226;

    // 0x14178f0bf: add r14, r8
    r14 = v9246;

    // 0x14178f0c2: add r14, rax
    r14 = v9254;

    // 0x14178f0d2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6917;

    // 0x14178f0da: add rax, rcx
    rax = v9272;

    // 0x14178f0e5: mov r8, qword ptr [rbp - 0x78]
    r8 = v8462;

    // 0x14178f0e9: sub rbx, r8
    rbx = v8444;

    // 0x14178f0fd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6843;

    // 0x14178f101: or rdx, rdi
    rdx = v9083;

    // 0x14178f104: sub rbx, rax
    rbx = v9307;

    // 0x14178f118: sub rbx, rcx
    rbx = v9338;

    // 0x14178f133: add r11, qword ptr [rbp - 0x30]
    r11 = v9382;

    // 0x14178f137: add r11, r8
    r11 = v9390;

    // 0x14178f13a: add r11, rax
    r11 = v9398;

    // 0x14178f13d: add r11, rcx
    r11 = v9406;

    // 0x14178f140: add r11, rdx
    r11 = v9414;

    // 0x14178f15b: pop rbp
    rbp = v2057;

    // 0x1414a9209: mov rbp, rsp
    rbp = v9461;

    // 0x1414a9213: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1414a921b: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1414a9223: mov r10, qword ptr [r12 + 0x198]
    r10 = v9286;

    // 0x1414a925e: mov rdi, rsi
    rdi = v9531;

    // 0x1414a9268: mov rax, rcx
    rax = v9535;

    // 0x1414a926e: mov rsi, rax
    rsi = v9539;

    // 0x1414a9281: imul r8, rdi
    r8 = v9559;

    // 0x1414a9285: mov rsi, rdi
    rsi = v9533;

    // 0x1414a92b2: mov r15, r11
    r15 = v9615;

    // 0x1414a92d3: mov rbx, r9
    rbx = v9483;

    // 0x1414a92d6: add rdi, r11
    rdi = v9658;

    // 0x1414a92f3: mov r8, rbx
    r8 = v9666;

    // 0x1414a930c: imul rcx, rsi
    rcx = v9722;

    // 0x1414a932d: add r9, r8
    r9 = v9772;

    // 0x1414a935e: mov rax, qword ptr [r12 + 0x88]
    rax = v8117;

    // 0x1414a9371: imul rcx, rsi
    rcx = v9827;

    // 0x1414a939d: add r11, r8
    r11 = v9916;

    // 0x1414a93d5: imul r8, rsi
    r8 = v9997;

    // 0x1414a93d9: mov r9, qword ptr [r12 + 0xf0]
    r9 = v8553;

    // 0x1414a93e1: mov rcx, r9
    rcx = v10009;

    // 0x1414a9418: add rcx, r11
    rcx = v10076;

    // 0x1414a942c: mov r11, r9
    r11 = v10009;

    // 0x1414a942f: xor r11, rax
    r11 = v10107;

    // 0x1414a9436: mov rcx, r11
    rcx = v10118;

    // 0x1414a943d: mov r8, r11
    r8 = v10118;

    // 0x1414a9451: mov r15, r9
    r15 = v10009;

    // 0x1414a9454: xor r15, r14
    r15 = v10147;

    // 0x1414a945b: mov rcx, r15
    rcx = v10158;

    // 0x1414a9462: mov rbx, r15
    rbx = v10158;

    // 0x1414a9494: mov r11, r9
    r11 = v10009;

    // 0x1414a9497: xor r11, r8
    r11 = v10226;

    // 0x1414a949e: mov rcx, r11
    rcx = v10237;

    // 0x1414a94a5: mov r14, r11
    r14 = v10237;

    // 0x1414a94d0: mov r14, r9
    r14 = v10009;

    // 0x1414a94d3: xor r14, r11
    r14 = v10293;

    // 0x1414a94da: mov rcx, r14
    rcx = v10304;

    // 0x1414a94e1: mov r15, r14
    r15 = v10304;

    // 0x1414a9516: mov r14, r9
    r14 = v10009;

    // 0x1414a9519: xor r14, r8
    r14 = v10376;

    // 0x1414a9520: mov rcx, r14
    rcx = v10387;

    // 0x1414a9527: mov r15, r14
    r15 = v10387;

    // 0x1414a954b: mov rcx, qword ptr [r12]
    rcx = v7748;

    // 0x1414a9553: mov rcx, qword ptr [r12 + 8]
    rcx = v7738;

    // 0x1414a955c: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7906;

    // 0x1414a9568: mov rcx, qword ptr [r12 + 0x48]
    rcx = v8040;

    // 0x1414a9571: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v8190;

    // 0x1414a9580: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1414a958f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v8655;

    // 0x1414a95ad: mov rcx, qword ptr [r12 + 0x128]
    rcx = v8692;

    // 0x1414a95bc: mov r8, qword ptr [r12 + 0x158]
    r8 = v9026;

    // 0x1414a95c4: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9153;

    // 0x1414a95dd: mov rcx, qword ptr [rcx + rdx]
    rcx = v6429;

    // 0x1414a95e9: mov r13, r14
    r13 = v10598;

    // 0x1414a95f6: mov r15, r9
    r15 = v10009;

    // 0x1414a95f9: xor r15, rdx
    r15 = v10602;

    // 0x1414a9600: mov rcx, r15
    rcx = v10613;

    // 0x1414a9607: mov r14, r15
    r14 = v10613;

    // 0x1414a962c: mov r15, r9
    r15 = v10009;

    // 0x1414a962f: xor r15, r11
    r15 = v10671;

    // 0x1414a9636: mov rcx, r15
    rcx = v10682;

    // 0x1414a963d: mov rdx, r15
    rdx = v10682;

    // 0x1414a966f: mov r14, r9
    r14 = v10009;

    // 0x1414a9672: xor r14, r11
    r14 = v10749;

    // 0x1414a9679: mov rcx, r14
    rcx = v10760;

    // 0x1414a9680: mov r15, r14
    r15 = v10760;

    // 0x1414a96ac: mov r15, qword ptr [rbp - 0x10]
    r15 = v9571;

    // 0x1414a96c0: sub r11, r10
    r11 = v10842;

    // 0x1414a96ca: imul r11, rax
    r11 = v10844;

    // 0x1414a96e6: mov r12, r9
    r12 = v10009;

    // 0x1414a96e9: xor r12, rax
    r12 = v10878;

    // 0x1414a96f0: mov rcx, r12
    rcx = v10900;

    // 0x1414a96f7: mov r13, r12
    r13 = v10900;

    // 0x1414a973e: mov r8, rax
    r8 = v10993;

    // 0x1414a974f: mov rdi, r9
    rdi = v10009;

    // 0x1414a9752: xor rdi, rsi
    rdi = v11013;

    // 0x1414a9759: mov rcx, rdi
    rcx = v11024;

    // 0x1414a9760: mov rax, rdi
    rax = v11024;

    // 0x1414a977b: add r11, r10
    r11 = v10865;

    // 0x1414a979f: sub r15, rsi
    r15 = v11114;

    // 0x1414a97ac: mov rdx, r9
    rdx = v10009;

    // 0x1414a97af: mov r8, r9
    r8 = v10009;

    // 0x1414a97b2: xor r8, rdi
    r8 = v11130;

    // 0x1414a97b9: mov rcx, r8
    rcx = v11143;

    // 0x1414a97c0: mov rax, r8
    rax = v11143;

    // 0x1414a97eb: mov rbx, r9
    rbx = v10009;

    // 0x1414a97ee: xor rbx, r8
    rbx = v11199;

    // 0x1414a97f5: mov rcx, rbx
    rcx = v11210;

    // 0x1414a97fc: mov r14, rbx
    r14 = v11210;

    // 0x1414a981d: mov r10, qword ptr [rbp - 0x18]
    r10 = v9624;

    // 0x1414a9843: mov r8, r9
    r8 = v10009;

    // 0x1414a9846: xor r8, rdi
    r8 = v11303;

    // 0x1414a984d: mov rcx, r8
    rcx = v11314;

    // 0x1414a9854: mov r14, r8
    r14 = v11314;

    // 0x1414a9889: mov r14, r9
    r14 = v10009;

    // 0x1414a988c: xor r14, r8
    r14 = v11387;

    // 0x1414a9893: mov rcx, r14
    rcx = v11398;

    // 0x1414a989a: mov rdi, r14
    rdi = v11398;

    // 0x1414a98b7: sub rdi, rsi
    rdi = v11454;

    // 0x1414a98ba: sub rdi, r15
    rdi = v11462;

    // 0x1414a98c7: mov r14, r9
    r14 = v10009;

    // 0x1414a98ca: xor r14, r8
    r14 = v11478;

    // 0x1414a98d1: mov rcx, r14
    rcx = v11489;

    // 0x1414a98d8: mov rax, r14
    rax = v11489;

    // 0x1414a9900: mov r8, r9
    r8 = v10009;

    // 0x1414a9903: xor r8, rdi
    r8 = v11539;

    // 0x1414a990a: mov rcx, r8
    rcx = v11550;

    // 0x1414a9911: mov r14, r8
    r14 = v11550;

    // 0x1414a993c: mov r14, r9
    r14 = v10009;

    // 0x1414a993f: xor r14, r8
    r14 = v11606;

    // 0x1414a9946: mov rcx, r14
    rcx = v11617;

    // 0x1414a994d: mov r12, r14
    r12 = v11617;

    // 0x1414a9979: or rcx, rdi
    rcx = v11599;

    // 0x1414a998a: mov r14, r9
    r14 = v10009;

    // 0x1414a9994: xor r14, r8
    r14 = v11697;

    // 0x1414a999b: mov rcx, r14
    rcx = v11719;

    // 0x1414a99a2: mov r12, r14
    r12 = v11719;

    // 0x1414a99cd: mov r14, r8
    r14 = v11790;

    // 0x1414a99da: xor rdx, r8
    rdx = v11794;

    // 0x1414a99e1: mov rcx, rdx
    rcx = v11803;

    // 0x1414a99e8: mov r10, rdx
    r10 = v11803;

    // 0x1414a9a07: mov rax, r10
    rax = v11852;

    // 0x1414a9a0d: sub rax, rsi
    rax = v11872;

    // 0x1414a9a10: sub rax, r15
    rax = v11880;

    // 0x1414a9a13: sub rax, rbx
    rax = v11888;

    // 0x1414a9a27: add r11, rsi
    r11 = v11914;

    // 0x1414a9a2a: add r11, r15
    r11 = v11922;

    // 0x1414a9a2d: add r11, rbx
    r11 = v11930;

    // 0x1414a9a41: add rax, rcx
    rax = v11948;

    // 0x1414a9a48: mov rsi, qword ptr [rbp - 8]
    rsi = v9487;

    // 0x1414a9a54: mov r9, qword ptr [rbp - 0x38]
    r9 = v10585;

    // 0x1414a9a58: mov rax, r9
    rax = v11998;

    // 0x1414a9a5e: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9835;

    // 0x1414a9a65: mov rcx, rdx
    rcx = v12009;

    // 0x1414a9a6b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10993;

    // 0x1414a9a6f: or rdi, qword ptr [rbp - 0x58]
    rdi = v10852;

    // 0x1414a9a73: imul rcx, rdi
    rcx = v12013;

    // 0x1414a9a77: mov rbx, rdi
    rbx = v12023;

    // 0x1414a9a7e: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10464;

    // 0x1414a9a82: sub rdi, rax
    rdi = t66;

    // 0x1414a9a88: sub rdi, rcx
    rdi = t67;

    // 0x1414a9a8b: or r13, qword ptr [rbp - 0x50]
    r13 = v11277;

    // 0x1414a9a8f: mov rcx, r13
    rcx = v12073;

    // 0x1414a9a96: or rcx, r14
    rcx = v11834;

    // 0x1414a9a9d: mov r11, rcx
    r11 = v12093;

    // 0x1414a9aa7: add rdi, rax
    rdi = v12057;

    // 0x1414a9abb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v9666;

    // 0x1414a9abf: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v10516;

    // 0x1414a9ac6: sub rcx, rdi
    rcx = t68;

    // 0x1414a9ac9: add rcx, rax
    rcx = t69;

    // 0x1414a9ad6: add rax, rcx
    rax = t70;

    // 0x1414a9ad9: imul rax, rbx
    rax = v12167;

    // 0x1414a9add: add rax, rdi
    rax = t71;

    // 0x1414a9aea: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10477;

    // 0x1414a9af1: imul r8, rcx
    r8 = t72;

    // 0x1414a9af5: sub rcx, rax
    rcx = t73;

    // 0x1414a9afc: sub r8, rax
    r8 = t74;

    // 0x1414a9aff: add rax, rcx
    rax = v12179;

    // 0x1414a9b02: sub r8, rcx
    r8 = v12207;

    // 0x1414a9b09: mov rbx, r14
    rbx = v11834;

    // 0x1414a9b10: add r8, rax
    r8 = v12215;

    // 0x1414a9b13: mov r10, qword ptr [rbp - 0xa0]
    r10 = v10969;

    // 0x1414a9b21: mov rax, rsi
    rax = v11979;

    // 0x1414a9b2b: mov rdi, rax
    rdi = v12271;

    // 0x1414a9b3f: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9780;

    // 0x1414a9b5a: or r11, rax
    r11 = v12320;

    // 0x1414a9b79: add rcx, rax
    rcx = v12357;

    // 0x1414a9b7c: mov r10, rcx
    r10 = v12359;

    // 0x1414a9b91: add r14, rdx
    r14 = v12009;

    // 0x1414a9b94: mov rdi, r9
    rdi = v11998;

    // 0x1414a9b99: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10490;

    // 0x1414a9bbf: mov rax, rcx
    rax = v12391;

    // 0x1414a9bc6: mov r10, r9
    r10 = v11998;

    // 0x1414a9bc9: mov r12, r9
    r12 = v11998;

    // 0x1414a9c2d: mov r13, qword ptr [rbp - 0x108]
    r13 = v9939;

    // 0x1414a9c34: mov r12, qword ptr [rbp - 0xf0]
    r12 = v10088;

    // 0x1414a9c57: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v9034;

    // 0x1414a9c5e: mov r12, qword ptr [rbp - 0x70]
    r12 = v11960;

    // 0x1414a9c65: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12117;

    // 0x1414a9c71: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12412;

    // 0x1414a9c80: mov r14, rcx
    r14 = v12710;

    // 0x1414a9c9f: mov rax, qword ptr [rbp - 0x38]
    rax = v12596;

    // 0x1414a9cc9: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10529;

    // 0x1414a9cd9: imul rdx, qword ptr [rbp - 0x80]
    rdx = v12890;

    // 0x1414a9ceb: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v10503;

    // 0x1414a9cf2: imul rcx, rsi
    rcx = t75;

    // 0x1414a9cf6: sub rsi, rdx
    rsi = v12912;

    // 0x1414a9cf9: mov r11, qword ptr [rbp - 0x78]
    r11 = v12073;

    // 0x1414a9d01: sub rcx, rdx
    rcx = v12914;

    // 0x1414a9d04: add rdx, rsi
    rdx = v12928;

    // 0x1414a9d07: sub rcx, rsi
    rcx = v12932;

    // 0x1414a9d0a: mov r10, qword ptr [rbp - 0x68]
    r10 = v11834;

    // 0x1414a9d12: add rcx, rdx
    rcx = v12940;

    // 0x1414a9d2f: add rdi, rax
    rdi = v12884;

    // 0x1414a9d3c: mov r9, qword ptr [rbp - 0x98]
    r9 = v10009;

    // 0x1414a9d43: mov rsi, r9
    rsi = v13001;

    // 0x1414a9d46: xor rsi, rax
    rsi = v12999;

    // 0x1414a9d4d: mov rcx, rsi
    rcx = v13012;

    // 0x1414a9d54: mov rdx, rsi
    rdx = v13012;

    // 0x1414a9d6f: xor r9, rdi
    r9 = v13052;

    // 0x1414a9d76: mov rcx, r9
    rcx = v13061;

    // 0x1414a9d7d: mov r8, r9
    r8 = v13061;

    // 0x1414a9db3: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10542;

    // 0x1414a9dba: sub rax, rsi
    rax = v13121;

    // 0x1414a9dca: mov r9, qword ptr [rbp - 0x90]
    r9 = v11429;

    // 0x1414a9dd5: sub rcx, rsi
    rcx = v13130;

    // 0x1414a9ddc: sub rcx, rdx
    rcx = v13160;

    // 0x1414a9df0: add rdx, rax
    rdx = v13168;

    // 0x1414a9dfa: mov rdi, r11
    rdi = v12926;

    // 0x1414a9dfd: or rdi, qword ptr [rbp - 0x30]
    rdi = v12320;

    // 0x1414a9e0f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v10555;

    // 0x1414a9e2c: add rdx, rcx
    rdx = v13226;

    // 0x1414a9e41: add rdi, rcx
    rdi = v13250;

    // 0x1414a9e48: add rdi, rdx
    rdi = v13240;

    // 0x1414a9e52: mov rax, qword ptr [rbp - 0x118]
    rax = v10570;

    // 0x1414a9e59: mov rcx, qword ptr [rbp - 8]
    rcx = v12291;

    // 0x1414a9e5d: sub rax, rcx
    rax = v13289;

    // 0x1414a9e68: add rax, rcx
    rax = v13291;

    // 0x1414a9e7c: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11064;

    // 0x1414a9e86: mov r8, qword ptr [rbp - 0x50]
    r8 = v11277;

    // 0x1414a9e8e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11852;

    // 0x1414a9e95: sub rcx, rax
    rcx = v13344;

    // 0x1414a9e98: mov rsi, rcx
    rsi = v13352;

    // 0x1414a9eac: add rdx, rax
    rdx = v13372;

    // 0x1414a9ec0: add rax, rcx
    rax = v13390;

    // 0x1414a9ed4: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10642;

    // 0x1414a9ef7: add rcx, rdx
    rcx = v13435;

    // 0x1414a9efa: imul rcx, qword ptr [rbp - 0x58]
    rcx = v13437;

    // 0x1414a9f14: sub rdx, rsi
    rdx = v13449;

    // 0x1414a9f28: sub rdx, rdi
    rdx = v13471;

    // 0x1414a9f3c: sub rdx, r8
    rdx = v13493;

    // 0x1414a9f50: add rax, qword ptr [rbp - 0x120]
    rax = v9485;

    // 0x1414a9f5a: add rax, rsi
    rax = v13545;

    // 0x1414a9f5d: add rax, rdi
    rax = v13553;

    // 0x1414a9f60: add rax, r8
    rax = v13561;

    // 0x1414a9f63: add rax, r9
    rax = v13569;

    // 0x1414a9f76: mov r12, r14
    r12 = v12773;

    // 0x1414a9f80: pop rbp
    rbp = v9456;

    // 0x140398065: mov rsp, r12
    rsp = v13603;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12725;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12248;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12749;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8080;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12379;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12962;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8553;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12991;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13192;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13270;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8723;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9026;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13305;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v13663;

    // 0x14038d0c9: pop rax
    rax = v13931;

    // 0x14038d18b: pop rbx
    rbx = v13681;

    // 0x14038d18c: pop rax
    rax = v13978;

    // 0x1414e5a57: mov rax, qword ptr [r12]
    rax = v14327;

    // 0x14101fcb9: mov rbp, rsp
    rbp = v14433;

    // 0x14101fcc3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v13965;

    // 0x14101fccf: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v14394;

    // 0x14101fcf3: mov rax, rdx
    rax = v14474;

    // 0x14101fcfd: mov r10, rdx
    r10 = v14474;

    // 0x14101fd58: mov rcx, r15
    rcx = v14569;

    // 0x14101fd5e: imul rcx, rdi
    rcx = v14603;

    // 0x14101fd82: mov rcx, r15
    rcx = v14569;

    // 0x14101fd88: imul rcx, rdi
    rcx = v14680;

    // 0x14101fdb3: mov rcx, r15
    rcx = v14569;

    // 0x14101fdb9: imul rcx, rdi
    rcx = v14757;

    // 0x14101fde4: mov rcx, r15
    rcx = v14569;

    // 0x14101fdea: imul rcx, rdi
    rcx = v14834;

    // 0x14101fe14: imul r15, rdi
    r15 = v14909;

    // 0x14101fe48: mov rax, r12
    rax = v14323;

    // 0x14101fe58: mov rdx, rax
    rdx = v15003;

    // 0x14101fe62: mov rcx, qword ptr [rax + 0x158]
    rcx = v13683;

    // 0x14101fe77: mov rax, r11
    rax = v15040;

    // 0x14101fe7a: sub rax, rcx
    rax = t76;

    // 0x14101fe7d: sub rax, r12
    rax = t77;

    // 0x14101fe80: mov rcx, qword ptr [rdx + 0xf0]
    rcx = v14056;

    // 0x14101fe9b: mov r13, rdi
    r13 = v15073;

    // 0x14101fe9e: xor r13, rsi
    r13 = v15075;

    // 0x14101fea5: mov rcx, r13
    rcx = v15086;

    // 0x14101feac: mov rdx, r13
    rdx = v15086;

    // 0x14101feb3: shr rdx, cl
    rdx = v15101;

    // 0x14101fec0: add r8, rax
    r8 = t78;

    // 0x14101fed4: mov rsi, rdi
    rsi = v15073;

    // 0x14101fed7: xor rsi, rax
    rsi = v15136;

    // 0x14101fede: mov rcx, rsi
    rcx = v15147;

    // 0x14101fee5: mov r13, rsi
    r13 = v15147;

    // 0x14101ff10: mov rax, rdi
    rax = v15073;

    // 0x14101ff17: xor rax, r9
    rax = v15203;

    // 0x14101ff1e: mov rcx, rax
    rcx = v15225;

    // 0x14101ff25: mov r13, rax
    r13 = v15225;

    // 0x14101ff4f: or rcx, rsi
    rcx = v15196;

    // 0x14101ff5f: xor rdi, rsi
    rdi = v15308;

    // 0x14101ff66: mov rcx, rdi
    rcx = v15317;

    // 0x14101ff6d: mov r13, rdi
    r13 = v15317;

    // 0x14101ff98: add r12, qword ptr [rbp - 0x110]
    r12 = t79;

    // 0x14101ff9f: sub r12, rbx
    r12 = t80;

    // 0x14101ffa2: sub r12, r15
    r12 = t81;

    // 0x14101ffaf: add rax, r12
    rax = t82;

    // 0x14101ffb2: imul r8, rcx
    r8 = v15117;

    // 0x14101ffb6: mov rdi, rcx
    rdi = v15378;

    // 0x14101ffb9: add rax, r8
    rax = t83;

    // 0x14101ffc0: mov r12, qword ptr [rbp - 0x18]
    r12 = v14990;

    // 0x14101ffc8: add rcx, rax
    rcx = v15433;

    // 0x14101ffdc: mov rsi, qword ptr [rbp - 8]
    rsi = v14468;

    // 0x14101ffe7: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14909;

    // 0x14101ffee: sub rcx, rax
    rcx = v15483;

    // 0x14101fffe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v14474;

    // 0x14102001c: mov rax, qword ptr [rbp - 0x98]
    rax = v15003;

    // 0x141020023: mov rdx, qword ptr [rax]
    rdx = v14360;

    // 0x14102002d: mov rdx, qword ptr [rax + 8]
    rdx = v13631;

    // 0x141020035: mov rdx, qword ptr [rax + 0x30]
    rdx = v13637;

    // 0x141020040: mov rdx, qword ptr [rax + 0x50]
    rdx = v13643;

    // 0x14102004b: mov rdx, qword ptr [rax + 0x88]
    rdx = v13651;

    // 0x141020059: mov rdx, qword ptr [rax + 0xc0]
    rdx = v14040;

    // 0x141020067: mov rdx, qword ptr [rax + 0xe8]
    rdx = v13661;

    // 0x141020075: mov rdx, qword ptr [rax + 0x100]
    rdx = v13667;

    // 0x141020083: mov rdx, qword ptr [rax + 0x150]
    rdx = v14053;

    // 0x14102008e: mov rdx, qword ptr [rax + 0x170]
    rdx = v13687;

    // 0x14102009c: mov rax, qword ptr [rax + 0x198]
    rax = v14379;

    // 0x1410200a7: mov rax, qword ptr [rbp - 0x40]
    rax = v14582;

    // 0x1410200ab: mov rdx, qword ptr [rbp - 0x38]
    rdx = v14611;

    // 0x1410200c7: mov r15, rsi
    r15 = v15469;

    // 0x1410200ca: mov r13, qword ptr [rbp - 0x78]
    r13 = v14455;

    // 0x1410200d1: mov rcx, r11
    rcx = v15738;

    // 0x1410200eb: mov r9, r14
    r9 = v15766;

    // 0x1410200f1: mov rcx, r9
    rcx = v15770;

    // 0x1410200f4: imul rcx, qword ptr [rbp - 0x58]
    rcx = v15778;

    // 0x14102010f: mov rbx, rdi
    rbx = v15423;

    // 0x141020112: imul rdx, rdi
    rdx = v15758;

    // 0x141020124: add rax, rsi
    rax = v15832;

    // 0x14102012e: sub r9, rsi
    r9 = v15834;

    // 0x14102014f: imul rdx, rdi
    rdx = v15892;

    // 0x14102015a: mov rsi, r14
    rsi = v15766;

    // 0x14102016d: mov r12, r13
    r12 = v15736;

    // 0x141020173: mov rdi, qword ptr [rbp - 0x48]
    rdi = v14960;

    // 0x14102017e: or rdi, r8
    rdi = v15964;

    // 0x141020181: imul rcx, rdi
    rcx = v15938;

    // 0x141020192: mov r10, qword ptr [rbp - 0x90]
    r10 = v15592;

    // 0x141020199: and rcx, r10
    rcx = t84;

    // 0x14102019c: add rcx, rcx
    rcx = t85;

    // 0x1410201a9: add rsi, r10
    rsi = t86;

    // 0x1410201ac: mov rdx, rsi
    rdx = v16017;

    // 0x1410201af: sub rsi, rcx
    rsi = t87;

    // 0x1410201b2: mov r14, rsi
    r14 = v16027;

    // 0x1410201b9: mov r13, r15
    r13 = v15734;

    // 0x1410201cf: and rdx, r8
    rdx = t88;

    // 0x1410201d2: mov r15, r10
    r15 = v15998;

    // 0x1410201d5: shr r15, 0x28
    r15 = t89;

    // 0x1410201d9: mov rsi, r10
    rsi = v15998;

    // 0x1410201dc: shr rsi, 0x27
    rsi = t90;

    // 0x1410201e0: and esi, 0x2a74eb
    rsi = t91;

    // 0x1410201f3: adc r15d, 0
    r15 = t92;

    // 0x1410201f7: and r14, r8
    r14 = t93;

    // 0x141020201: sbb r15d, esi
    r15 = t94;

    // 0x141020204: mov rsi, r15
    rsi = v16141;

    // 0x14102022c: imul r11, rbx
    r11 = v16181;

    // 0x141020233: imul rdx, rdi
    rdx = v16201;

    // 0x141020261: lea edx, [rsi + 0x153a75]
    rdx = t95;

    // 0x14102026b: shl rdx, 0x28
    rdx = t96;

    // 0x14102026f: or rdx, r14
    rdx = t97;

    // 0x141020272: shr rdx, cl
    rdx = t98;

    // 0x141020275: mov r13, rdx
    r13 = v16292;

    // 0x141020289: mov r10, qword ptr [rbp - 0x108]
    r10 = v15060;

    // 0x141020290: mov r8, r10
    r8 = v16314;

    // 0x141020293: xor r8, rsi
    r8 = v16312;

    // 0x14102029a: mov rcx, r8
    rcx = v16325;

    // 0x1410202a1: mov rdx, r8
    rdx = v16325;

    // 0x1410202b8: mov r14, r10
    r14 = v16314;

    // 0x1410202bb: mov r11, r10
    r11 = v16314;

    // 0x1410202be: xor r14, r8
    r14 = v16361;

    // 0x1410202c5: mov rcx, r14
    rcx = v16374;

    // 0x1410202cc: mov r10, r14
    r10 = v16374;

    // 0x1410202d3: shr r10, cl
    r10 = v16389;

    // 0x1410202ee: mov r14, r11
    r14 = v16365;

    // 0x1410202f1: xor r14, rsi
    r14 = v16425;

    // 0x1410202f8: mov rcx, r14
    rcx = v16436;

    // 0x1410202ff: mov r12, r14
    r12 = v16436;

    // 0x141020337: mov r14, r11
    r14 = v16365;

    // 0x14102033a: xor r14, r10
    r14 = v16502;

    // 0x141020341: mov rcx, r14
    rcx = v16513;

    // 0x141020348: mov r12, r14
    r12 = v16513;

    // 0x14102036f: mov rcx, qword ptr [rbp - 0x70]
    rcx = v14660;

    // 0x141020373: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v14688;

    // 0x14102037a: mov rcx, qword ptr [rsi + rcx]
    rcx = v15696;

    // 0x141020385: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v14737;

    // 0x14102038c: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v14765;

    // 0x141020393: mov rcx, qword ptr [rsi + rcx]
    rcx = v15696;

    // 0x14102039e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v14814;

    // 0x1410203a5: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14842;

    // 0x1410203a9: mov rcx, qword ptr [rsi + rcx]
    rcx = v15696;

    // 0x1410203b4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v15441;

    // 0x1410203b8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15499;

    // 0x1410203bc: mov rcx, qword ptr [rsi + rcx]
    rcx = v15696;

    // 0x1410203c7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v15846;

    // 0x1410203ce: mov rcx, qword ptr [r9 + rcx]
    rcx = v15696;

    // 0x1410203e4: mov r9, r11
    r9 = v16365;

    // 0x1410203e7: xor r9, rsi
    r9 = v16668;

    // 0x1410203ee: mov rcx, r9
    rcx = v16679;

    // 0x1410203f5: mov r14, r9
    r14 = v16679;

    // 0x141020433: mov r10, rax
    r10 = v16760;

    // 0x141020440: mov r11, qword ptr [rbp - 0x68]
    r11 = v15566;

    // 0x141020444: mov rsi, r11
    rsi = v16768;

    // 0x141020447: xor rsi, rdx
    rsi = v16766;

    // 0x14102044e: mov rcx, rsi
    rcx = v16779;

    // 0x141020455: mov rax, rsi
    rax = v16779;

    // 0x14102046c: mov r9, r11
    r9 = v16768;

    // 0x14102046f: xor r9, r8
    r9 = v16815;

    // 0x141020476: mov rcx, r9
    rcx = v16826;

    // 0x14102047d: mov rsi, r9
    rsi = v16826;

    // 0x14102049f: mov r8, r11
    r8 = v16768;

    // 0x1410204a2: xor r8, rdx
    r8 = v16877;

    // 0x1410204a9: mov rcx, r8
    rcx = v16888;

    // 0x1410204b0: mov r9, r8
    r9 = v16888;

    // 0x1410204eb: mov rsi, r11
    rsi = v16768;

    // 0x1410204ee: mov rbx, r11
    rbx = v16768;

    // 0x1410204f1: xor rsi, rdx
    rsi = v16960;

    // 0x1410204f8: mov rcx, rsi
    rcx = v16973;

    // 0x1410204ff: mov r9, rsi
    r9 = v16973;

    // 0x141020520: mov r14, qword ptr [rbp - 0x58]
    r14 = v14567;

    // 0x141020527: mov r11, qword ptr [rbp - 8]
    r11 = v14468;

    // 0x141020538: mov r9, r10
    r9 = v16764;

    // 0x141020542: sub rdx, r10
    rdx = v17042;

    // 0x14102054d: imul rdx, rsi
    rdx = v17057;

    // 0x14102055a: mov r10, rsi
    r10 = v17096;

    // 0x141020567: mov r8, rbx
    r8 = v16964;

    // 0x14102056a: xor r8, rsi
    r8 = v17100;

    // 0x141020571: mov rcx, r8
    rcx = v17111;

    // 0x141020578: mov r13, r8
    r13 = v17111;

    // 0x1410205a1: add rdx, r9
    rdx = v17078;

    // 0x1410205a4: mov rax, r13
    rax = v17182;

    // 0x1410205bb: add r8, rdx
    r8 = v17189;

    // 0x1410205c8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v15073;

    // 0x1410205cc: xor rdx, rax
    rdx = v17229;

    // 0x1410205d3: mov rcx, rdx
    rcx = v17240;

    // 0x1410205da: mov rsi, rdx
    rsi = v17240;

    // 0x1410205f6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v15423;

    // 0x1410205fd: mov rax, qword ptr [rbp - 0x18]
    rax = v14990;

    // 0x14102060f: mov rbx, r11
    rbx = v17033;

    // 0x14102062a: mov rcx, rsi
    rcx = v17280;

    // 0x141020630: sub rcx, r9
    rcx = v17360;

    // 0x14102064a: mov r12, qword ptr [rbp - 0x60]
    r12 = v15683;

    // 0x14102064e: mov r11, r12
    r11 = v17388;

    // 0x141020658: mov rcx, r11
    rcx = v17399;

    // 0x14102065f: mov rsi, r11
    rsi = v17399;

    // 0x141020676: mov r15, r12
    r15 = v17388;

    // 0x141020680: mov rcx, r15
    rcx = v17446;

    // 0x141020687: mov r11, r15
    r11 = v17446;

    // 0x1410206a9: mov r14, r12
    r14 = v17388;

    // 0x1410206b3: mov rcx, r14
    rcx = v17508;

    // 0x1410206ba: mov r15, r14
    r15 = v17508;

    // 0x1410206ef: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v15479;

    // 0x1410206fd: add rdx, r8
    rdx = v17221;

    // 0x14102072d: mov r15, r12
    r15 = v17388;

    // 0x141020730: mov rax, r12
    rax = v17388;

    // 0x14102073a: mov rcx, r15
    rcx = v17654;

    // 0x141020741: mov r12, r15
    r12 = v17654;

    // 0x141020773: mov r12, r14
    r12 = v17717;

    // 0x141020787: mov rcx, rax
    rcx = v17735;

    // 0x14102078e: mov r15, rax
    r15 = v17735;

    // 0x1410207a5: sub r15, r9
    r15 = v17782;

    // 0x1410207a8: sub r15, r10
    r15 = v17790;

    // 0x1410207ab: sub r15, rdi
    r15 = v17798;

    // 0x1410207bb: mov rcx, qword ptr [rbp - 0x100]
    rcx = v15553;

    // 0x1410207c5: add rdx, rdi
    rdx = v17826;

    // 0x1410207d9: add rdx, rax
    rdx = v17848;

    // 0x1410207dc: mov r11, rdx
    r11 = v17856;

    // 0x1410207f0: mov r9, qword ptr [rbp - 8]
    r9 = v14468;

    // 0x1410207f7: mov rdx, rax
    rdx = v17881;

    // 0x141020801: mov rax, qword ptr [rbp - 0xf0]
    rax = v15618;

    // 0x141020832: mov rcx, qword ptr [rbp - 0x28]
    rcx = v17065;

    // 0x141020836: imul rdx, rcx
    rdx = v17942;

    // 0x141020851: mov r10, qword ptr [rbp - 0x10]
    r10 = v17341;

    // 0x141020855: mov rax, r10
    rax = v17993;

    // 0x141020858: or rax, rcx
    rax = v17958;

    // 0x14102085b: mov r14, qword ptr [rbp - 0x20]
    r14 = v17153;

    // 0x14102085f: or rax, r14
    rax = v17997;

    // 0x14102086d: or r14, rcx
    r14 = v17958;

    // 0x14102087e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v15566;

    // 0x141020886: mov rsi, r14
    rsi = v18028;

    // 0x141020897: mov r8, rsi
    r8 = v18047;

    // 0x14102089e: add r8, rdx
    r8 = v18041;

    // 0x1410208ad: add rcx, rsi
    rcx = v18067;

    // 0x1410208b0: mov r15, qword ptr [rbp - 0xb8]
    r15 = v16638;

    // 0x1410208b7: add rcx, r15
    rcx = v18085;

    // 0x1410208be: add r8, rcx
    r8 = v18095;

    // 0x1410208c1: sub rsi, rcx
    rsi = v18067;

    // 0x1410208c4: or r12, qword ptr [rbp - 0x18]
    r12 = v17608;

    // 0x1410208da: add rcx, rsi
    rcx = v18107;

    // 0x1410208dd: add rbx, rsi
    rbx = v18107;

    // 0x1410208e0: mov rsi, qword ptr [rbp - 0x88]
    rsi = v17302;

    // 0x1410208eb: add r8, rcx
    r8 = v18150;

    // 0x1410208ee: sub rbx, rcx
    rbx = v18140;

    // 0x1410208f5: add rbx, r8
    rbx = v18154;

    // 0x1410208f8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v15003;

    // 0x141020906: mov r11, rcx
    r11 = v18182;

    // 0x141020913: mov rdx, r9
    rdx = v17879;

    // 0x141020945: or r8, qword ptr [rbp - 0x48]
    r8 = v14960;

    // 0x141020949: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v15579;

    // 0x141020950: mov rdi, qword ptr [rbp - 0x70]
    rdi = v16653;

    // 0x141020954: sub rdx, rdi
    rdx = t99;

    // 0x141020957: mov rbx, r12
    rbx = v18115;

    // 0x14102095e: or rbx, r8
    rbx = v18270;

    // 0x141020961: mov r10, r8
    r10 = v18270;

    // 0x141020964: or rbx, rsi
    rbx = v18302;

    // 0x14102096b: mov r9, rsi
    r9 = v18148;

    // 0x14102096e: imul rdx, rbx
    rdx = v18281;

    // 0x141020972: add rdx, rdi
    rdx = t100;

    // 0x141020975: mov rbx, rdi
    rbx = v18279;

    // 0x14102097c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v15592;

    // 0x141020983: sub rsi, r15
    rsi = t101;

    // 0x141020986: mov rdx, rsi
    rdx = v18358;

    // 0x141020989: imul rdx, r14
    rdx = v18366;

    // 0x14102098d: mov rdi, qword ptr [rbp - 0x138]
    rdi = v16292;

    // 0x141020994: sub rdi, r15
    rdi = t102;

    // 0x141020997: lea r8, [rdx + r15]
    r8 = t103;

    // 0x14102099b: sub rdi, rdx
    rdi = t104;

    // 0x14102099e: sub rsi, rdx
    rsi = t105;

    // 0x1410209a1: mov r15, qword ptr [rbp - 0x10]
    r15 = v17341;

    // 0x1410209a9: add r8, rdi
    r8 = v18382;

    // 0x1410209b3: sub rsi, rdi
    rsi = v18392;

    // 0x1410209bd: mov rdx, r12
    rdx = v18115;

    // 0x1410209c0: or rdx, rax
    rdx = v18006;

    // 0x1410209c7: mov r8, qword ptr [rbp - 0x78]
    r8 = v14455;

    // 0x1410209cb: imul rax, r8
    rax = v18464;

    // 0x1410209cf: mov r12, rax
    r12 = v18466;

    // 0x141020a02: mov rax, qword ptr [rbp - 0xe8]
    rax = v15644;

    // 0x141020a0c: or r10, r9
    r10 = v18309;

    // 0x141020a0f: imul r10, rax
    r10 = v18508;

    // 0x141020a17: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15657;

    // 0x141020a25: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v16587;

    // 0x141020a2f: mov rax, r14
    rax = v18028;

    // 0x141020a32: mov rsi, r14
    rsi = v18028;

    // 0x141020a35: imul rax, rdx
    rax = v18557;

    // 0x141020a39: mov r14, rdx
    r14 = v18557;

    // 0x141020a3f: sub rcx, rbx
    rcx = v18232;

    // 0x141020a59: mov r13, qword ptr [rbp - 0x80]
    r13 = v15073;

    // 0x141020a5d: mov r9, r13
    r9 = v18603;

    // 0x141020a60: xor r9, rdi
    r9 = v18601;

    // 0x141020a67: mov rcx, r9
    rcx = v18614;

    // 0x141020a6e: mov r10, r9
    r10 = v18614;

    // 0x141020a75: shr r10, cl
    r10 = v18629;

    // 0x141020a89: mov r9, r13
    r9 = v18603;

    // 0x141020a8c: xor r9, rdi
    r9 = v18654;

    // 0x141020a93: mov rcx, r9
    rcx = v18665;

    // 0x141020a96: mov r13, r9
    r13 = v18665;

    // 0x141020ac9: mov r10, r15
    r10 = v18400;

    // 0x141020ad0: sub rdi, rbx
    rdi = v18723;

    // 0x141020ad3: sub rdi, rdx
    rdi = v18733;

    // 0x141020aeb: add rdx, rax
    rdx = v18569;

    // 0x141020af5: mov rax, qword ptr [rbp - 0x30]
    rax = v16265;

    // 0x141020af9: or eax, 0xfff
    rax = t106;

    // 0x141020afe: neg eax
    rax = t107;

    // 0x141020b00: mov rcx, qword ptr [rbp - 0x38]
    rcx = v16141;

    // 0x141020b04: add ecx, eax
    rcx = t108;

    // 0x141020b06: add ecx, 0x154a74
    rcx = t109;

    // 0x141020b1a: mov r9, qword ptr [rbp - 0xf8]
    r9 = v15670;

    // 0x141020b25: add rdi, qword ptr [rbp - 0x40]
    rdi = v16114;

    // 0x141020b29: shl rcx, 0x28
    rcx = t110;

    // 0x141020b2d: add rdi, rcx
    rdi = t111;

    // 0x141020b30: mov rdx, rsi
    rdx = v18567;

    // 0x141020b3a: mov rcx, rsi
    rcx = v18567;

    // 0x141020b4b: mov rbx, rcx
    rbx = v18886;

    // 0x141020b5d: add rdi, rcx
    rdi = v18863;

    // 0x141020b72: sub rcx, rdi
    rcx = v18894;

    // 0x141020b75: add rsi, rcx
    rsi = v18938;

    // 0x141020b7c: add r9, rcx
    r9 = v18938;

    // 0x141020b8f: imul rax, rdx
    rax = v18968;

    // 0x141020bab: sub rax, rcx
    rax = v18975;

    // 0x141020bc2: mov r10, qword ptr [rbp - 0x88]
    r10 = v17302;

    // 0x141020bd1: sub rax, rcx
    rax = v19004;

    // 0x141020be1: mov rdx, rcx
    rdx = v19057;

    // 0x141020be8: sub r8, r11
    r8 = v18498;

    // 0x141020beb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18115;

    // 0x141020bf3: mov r13, qword ptr [rbp - 0x60]
    r13 = v15683;

    // 0x141020bf7: mov r14, qword ptr [rbp - 0x70]
    r14 = v16653;

    // 0x141020c11: mov rax, qword ptr [rbp - 0x50]
    rax = v18780;

    // 0x141020c15: sub rax, r15
    rax = v19124;

    // 0x141020c28: sub r9, rsi
    r9 = v18958;

    // 0x141020c3e: mov r9, rcx
    r9 = v19079;

    // 0x141020c41: or r9, r10
    r9 = v19030;

    // 0x141020c44: mov rax, qword ptr [rbp - 0x90]
    rax = v18425;

    // 0x141020c4f: add rax, qword ptr [rbp - 0xe0]
    rax = v18406;

    // 0x141020c56: mov rdx, qword ptr [rbp - 0x98]
    rdx = v15003;

    // 0x141020c61: mov rax, qword ptr [rbp - 0x140]
    rax = v15605;

    // 0x141020c68: mov r15, qword ptr [rbp - 0xd0]
    r15 = v16621;

    // 0x141020c72: mov rcx, qword ptr [rbp - 8]
    rcx = v18446;

    // 0x141020c76: or rcx, r10
    rcx = v19250;

    // 0x141020c7d: imul rax, rcx
    rax = v19242;

    // 0x141020ca0: add r12, r11
    r12 = v19299;

    // 0x141020ca3: add r8, r12
    r8 = v19307;

    // 0x141020ca6: mov rax, rdx
    rax = v19225;

    // 0x141020cb0: mov rdx, qword ptr [rbp - 0x110]
    rdx = v15027;

    // 0x141020cb7: mov r8, qword ptr [rbp - 0x148]
    r8 = v15631;

    // 0x141020cbe: sub r8, rdx
    r8 = t112;

    // 0x141020cc1: imul r8, qword ptr [rbp - 0x28]
    r8 = v19340;

    // 0x141020cc6: add r8, rdx
    r8 = t113;

    // 0x141020cd0: mov rax, r14
    rax = v19087;

    // 0x141020cd3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v18241;

    // 0x141020ce7: mov r11, qword ptr [rbp - 0x120]
    r11 = v18567;

    // 0x141020cee: imul r8, r11
    r8 = v19385;

    // 0x141020cfc: imul rsi, r11
    rsi = v19399;

    // 0x141020d00: mov r14, qword ptr [rbp - 0x108]
    r14 = v15060;

    // 0x141020d07: mov rcx, qword ptr [rbp - 0x78]
    rcx = v18540;

    // 0x141020d0b: sub r14, rcx
    r14 = v19405;

    // 0x141020d12: mov r15, qword ptr [rbp - 0x68]
    r15 = v18212;

    // 0x141020d16: sub r15, rcx
    r15 = v19421;

    // 0x141020d19: sub r15, r11
    r15 = v19423;

    // 0x141020d1c: mov r12, r15
    r12 = v19431;

    // 0x141020d35: sub r14, r11
    r14 = v19409;

    // 0x141020d38: add r12, r15
    r12 = v19451;

    // 0x141020d3b: sub r14, r15
    r14 = v19457;

    // 0x141020d42: add r14, r12
    r14 = v19465;

    // 0x141020d45: mov r12, qword ptr [rbp - 0x98]
    r12 = v15003;

    // 0x141020d54: mov rcx, qword ptr [rbp - 0x48]
    rcx = v18523;

    // 0x141020d5b: mov r11, rax
    r11 = v19371;

    // 0x141020d5e: add r13, rcx
    r13 = v19508;

    // 0x141020d69: mov rax, qword ptr [rbp - 0x80]
    rax = v18759;

    // 0x141020d6d: add rax, qword ptr [rbp - 0xc0]
    rax = v19109;

    // 0x141020d74: mov rcx, qword ptr [rbp - 0x50]
    rcx = v19134;

    // 0x141020d78: add rcx, rax
    rcx = v19539;

    // 0x141020d83: mov rcx, rdx
    rcx = v19336;

    // 0x141020d86: mov rax, qword ptr [rbp - 0xd8]
    rax = v16604;

    // 0x141020d8d: sub rcx, rax
    rcx = t114;

    // 0x141020d90: imul rcx, qword ptr [rbp - 8]
    rcx = v19572;

    // 0x141020d95: add rcx, rax
    rcx = t115;

    // 0x141020dae: add rbx, qword ptr [rbp - 0x38]
    rbx = v18905;

    // 0x141020db2: add rbx, rdi
    rbx = v18928;

    // 0x141020db5: add rbx, qword ptr [rbp - 0x30]
    rbx = v19149;

    // 0x141020db9: mov rax, qword ptr [rbp - 0xf8]
    rax = v19172;

    // 0x141020dc0: add rax, rbx
    rax = v19625;

    // 0x141020ddf: add rax, r8
    rax = v19654;

    // 0x141020dea: mov rax, qword ptr [rbp - 0x100]
    rax = v15553;

    // 0x141020df1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v17881;

    // 0x141020dff: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v17960;

    // 0x141020e09: mov r8, qword ptr [rbp - 0x130]
    r8 = v18013;

    // 0x141020e10: sub rax, r8
    rax = v19717;

    // 0x141020e13: mov rcx, rax
    rcx = v19727;

    // 0x141020e2a: add rdi, r8
    rdi = v19751;

    // 0x141020e3a: add rcx, rax
    rcx = v19769;

    // 0x141020e45: mov rax, qword ptr [rbp - 0xb0]
    rax = v17913;

    // 0x141020e4c: add rax, qword ptr [rbp - 0xc8]
    rax = v19796;

    // 0x141020e62: add rsi, qword ptr [rbp - 0xe8]
    rsi = v19817;

    // 0x141020e69: add rsi, qword ptr [rbp - 0x40]
    rsi = v19825;

    // 0x141020e6d: add rsi, qword ptr [rbp - 0x60]
    rsi = v19833;

    // 0x141020e8c: pop rbp
    rbp = v13673;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v19676;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v19777;

    // 0x14038d534: mov rsp, r12
    rsp = v19493;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t116;
    zmm0 = t117;
    zmm0 = t118;
    zmm0 = t119;
    zmm0 = t120;
    zmm0 = t121;
    zmm0 = 0xffffffffffffff780000000000000000;

    // 0x14038d56b: mov r12, rsp
    r12 = v19897;

    // 0x142bf575f: mov rbp, rsp
    rbp = v20989;

    // 0x142bf5762: sub rsp, 0x170
    rsp = 0x7fff001fec30;

    // 0x142bf5780: mov r8, qword ptr [r12 + 0x198]
    r8 = v20950;

    // 0x142bf57ac: mov rdi, rcx
    rdi = v21039;

    // 0x142bf57af: mov r10, rcx
    r10 = v21039;

    // 0x142bf57b2: xor rdi, rsi
    rdi = v21041;

    // 0x142bf57b9: mov rcx, rdi
    rcx = v21054;

    // 0x142bf57c0: mov r9, rdi
    r9 = v21054;

    // 0x142bf57ca: sub rdx, rbx
    rdx = v21037;

    // 0x142bf57de: mov rdi, r10
    rdi = v21045;

    // 0x142bf57e1: mov r14, r10
    r14 = v21045;

    // 0x142bf57e4: xor rdi, rsi
    rdi = v21102;

    // 0x142bf57eb: mov rcx, rdi
    rcx = v21115;

    // 0x142bf57f2: mov r10, rdi
    r10 = v21115;

    // 0x142bf5806: mov r11, r9
    r11 = v21098;

    // 0x142bf5820: mov rsi, r14
    rsi = v21106;

    // 0x142bf5827: xor rsi, rdi
    rsi = v21173;

    // 0x142bf582e: mov rcx, rsi
    rcx = v21195;

    // 0x142bf5835: mov r10, rsi
    r10 = v21195;

    // 0x142bf5857: mov r15, r11
    r15 = v21162;

    // 0x142bf586d: or rcx, r9
    rcx = v21166;

    // 0x142bf587e: mov r10, r14
    r10 = v21106;

    // 0x142bf5881: xor r10, r9
    r10 = v21292;

    // 0x142bf5888: mov rcx, r10
    rcx = v21303;

    // 0x142bf588f: mov r11, r10
    r11 = v21303;

    // 0x142bf58be: imul rsi, rcx
    rsi = v21235;

    // 0x142bf58e3: mov r9, r8
    r9 = v21026;

    // 0x142bf58fa: mov r8, rbx
    r8 = v21024;

    // 0x142bf5901: add rax, rbx
    rax = v21030;

    // 0x142bf5907: imul rdx, r10
    rdx = v21439;

    // 0x142bf590e: mov rcx, qword ptr [r12]
    rcx = v20929;

    // 0x142bf5922: mov rcx, qword ptr [r12 + 0x30]
    rcx = v18335;

    // 0x142bf592e: mov rsi, qword ptr [r12 + 0x50]
    rsi = v19217;

    // 0x142bf595d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v19352;

    // 0x142bf5978: mov r13, qword ptr [r12 + 0x158]
    r13 = v19584;

    // 0x142bf59a0: mov eax, dword ptr [rcx + rax]
    rax = t122;

    // 0x142bf59b7: mov rbx, r14
    rbx = v21553;

    // 0x142bf59c1: sub rbx, r15
    rbx = 0x330;

    // 0x142bf59d4: imul rcx, r10
    rcx = v21676;

    // 0x142bf59f9: imul rcx, r10
    rcx = v21718;

    // 0x142bf5a1e: imul rcx, r10
    rcx = v21760;

    // 0x142bf5a43: imul rcx, r10
    rcx = v21802;

    // 0x142bf5a68: imul rcx, r10
    rcx = v21844;

    // 0x142bf5ab7: mov r8, r9
    r8 = v21417;

    // 0x142bf5acb: imul rcx, r10
    rcx = v21886;

    // 0x142bf5acf: mov r9, qword ptr [rcx + r15]
    r9 = v10568;

    // 0x142bf5ad3: mov rcx, rax
    rcx = v21913;

    // 0x142bf5ad9: imul rcx, r10
    rcx = v21961;

    // 0x142bf5aee: mov rdx, rdi
    rdx = v21555;

    // 0x142bf5b04: imul rcx, r10
    rcx = v22013;

    // 0x142bf5b08: mov r11, r10
    r11 = v21419;

    // 0x142bf5b13: mov rdi, r15
    rdi = v21421;

    // 0x142bf5b1c: mov rdx, r9
    rdx = v21957;

    // 0x142bf5b1f: mov ecx, edx
    rcx = t123;

    // 0x142bf5b21: and ecx, r14d
    rcx = t124;

    // 0x142bf5b24: lea eax, [r9 + 0x10]
    rax = t125;

    // 0x142bf5b28: and eax, r14d
    rax = t126;

    // 0x142bf5b2b: mov rsi, r9
    rsi = v21957;

    // 0x142bf5b2e: shr rsi, 0x17
    rsi = t127;

    // 0x142bf5b32: mov edx, esi
    rdx = t128;

    // 0x142bf5b34: and edx, r14d
    rdx = t129;

    // 0x142bf5b3f: mov ecx, esi
    rcx = t130;

    // 0x142bf5b41: adc ecx, 0
    rcx = t131;

    // 0x142bf5b44: mov r14d, ecx
    r14 = t131;

    // 0x142bf5b47: shl rcx, 0x17
    rcx = t132;

    // 0x142bf5b4b: or rax, rcx
    rax = t133;

    // 0x142bf5b4e: and r14d, r8d
    r14 = t134;

    // 0x142bf5b51: mov rcx, r9
    rcx = v21957;

    // 0x142bf5b54: shr r9, 0x2e
    r9 = t135;

    // 0x142bf5b5b: mov edx, r9d
    rdx = t136;

    // 0x142bf5b5e: adc edx, 0
    rdx = t137;

    // 0x142bf5b61: shl rdx, 0x2e
    rdx = t138;

    // 0x142bf5b6f: mov r15, rcx
    r15 = v22143;

    // 0x142bf5b72: mov r13, rcx
    r13 = v22143;

    // 0x142bf5b75: xor r15, r14
    r15 = t139;

    // 0x142bf5b78: imul r15, r14
    r15 = t140;

    // 0x142bf5b7c: mov rcx, r15
    rcx = v22192;

    // 0x142bf5b7f: shr rcx, 0x3c
    rcx = t141;

    // 0x142bf5b83: mov r8, r15
    r8 = v22192;

    // 0x142bf5b86: shr r8, 0x20
    r8 = t142;

    // 0x142bf5b8a: shr r8, cl
    r8 = t143;

    // 0x142bf5b97: and rax, rcx
    rax = t144;

    // 0x142bf5b9a: or rax, rdx
    rax = t145;

    // 0x142bf5b9d: xor r8, r15
    r8 = t146;

    // 0x142bf5ba0: imul r8, r14
    r8 = t147;

    // 0x142bf5bae: mov r15, r13
    r15 = v22183;

    // 0x142bf5bb1: xor r15, r14
    r15 = t148;

    // 0x142bf5bb4: imul r15, r14
    r15 = t149;

    // 0x142bf5bb8: mov rcx, r15
    rcx = v22259;

    // 0x142bf5bbb: shr rcx, 0x3c
    rcx = t150;

    // 0x142bf5bbf: mov rdx, r15
    rdx = v22259;

    // 0x142bf5bc2: shr rdx, 0x20
    rdx = t151;

    // 0x142bf5bc6: shr rdx, cl
    rdx = t152;

    // 0x142bf5bc9: xor rdx, r15
    rdx = t153;

    // 0x142bf5bcc: imul rdx, r14
    rdx = t154;

    // 0x142bf5bd0: xor rdx, r8
    rdx = t155;

    // 0x142bf5bdd: mov r15, r13
    r15 = v22183;

    // 0x142bf5be0: xor r15, r14
    r15 = t156;

    // 0x142bf5be3: imul r15, r14
    r15 = t157;

    // 0x142bf5be7: mov rcx, r15
    rcx = v22317;

    // 0x142bf5bea: shr rcx, 0x3c
    rcx = t158;

    // 0x142bf5bf5: mov r12, r15
    r12 = v22317;

    // 0x142bf5bf8: shr r12, 0x20
    r12 = t159;

    // 0x142bf5bfc: shr r12, cl
    r12 = t160;

    // 0x142bf5c09: xor rcx, rdx
    rcx = t161;

    // 0x142bf5c0c: xor r12, r15
    r12 = t162;

    // 0x142bf5c0f: imul r12, r14
    r12 = t163;

    // 0x142bf5c13: xor r12, r8
    r12 = t164;

    // 0x142bf5c16: mov r10, r8
    r10 = v22244;

    // 0x142bf5c2a: xor r15, r12
    r15 = t165;

    // 0x142bf5c34: sub rdx, rax
    rdx = t166;

    // 0x142bf5c37: sub rax, rdi
    rax = t167;

    // 0x142bf5c3d: or r15, rcx
    r15 = t168;

    // 0x142bf5c40: sete r14b
    r14 = t169;

    // 0x142bf5c4e: mov r12, r13
    r12 = v22183;

    // 0x142bf5c51: mov r8, r13
    r8 = v22183;

    // 0x142bf5c5b: xor r12, r15
    r12 = t170;

    // 0x142bf5c5e: imul r12, r15
    r12 = t171;

    // 0x142bf5c62: mov rcx, r12
    rcx = v22464;

    // 0x142bf5c65: shr rcx, 0x3c
    rcx = t172;

    // 0x142bf5c69: mov r13, r12
    r13 = v22464;

    // 0x142bf5c6c: shr r13, 0x20
    r13 = t173;

    // 0x142bf5c70: shr r13, cl
    r13 = t174;

    // 0x142bf5c73: xor r13, r12
    r13 = t175;

    // 0x142bf5c76: imul r13, r15
    r13 = t176;

    // 0x142bf5c7a: xor r13, r10
    r13 = t177;

    // 0x142bf5c8f: sete cl
    rcx = t178;

    // 0x142bf5c92: and ecx, r14d
    rcx = t179;

    // 0x142bf5c99: imul rcx, rdx
    rcx = t180;

    // 0x142bf5c9d: add rcx, rax
    rcx = t181;

    // 0x142bf5ca0: imul rcx, r11
    rcx = v22548;

    // 0x142bf5ca9: mov rdi, qword ptr [rbp - 0x108]
    rdi = v21594;

    // 0x142bf5cb0: mov r14d, edi
    r14 = t182;

    // 0x142bf5cb3: and r14d, edx
    r14 = t183;

    // 0x142bf5cb6: lea eax, [rdi + 0x18]
    rax = t184;

    // 0x142bf5cb9: and eax, edx
    rax = t185;

    // 0x142bf5cbb: mov r15, rdi
    r15 = v22562;

    // 0x142bf5cbe: shr r15, 0x1d
    r15 = t186;

    // 0x142bf5cc2: mov r12d, r15d
    r12 = t187;

    // 0x142bf5cc5: and r12d, edx
    r12 = t188;

    // 0x142bf5ccb: adc r15d, 0
    r15 = t189;

    // 0x142bf5ccf: and edx, r15d
    rdx = t190;

    // 0x142bf5cd2: shl r15, 0x1d
    r15 = t191;

    // 0x142bf5cd6: or rax, r15
    rax = t192;

    // 0x142bf5cd9: mov r14, rdi
    r14 = v22562;

    // 0x142bf5cdc: shr r14, 0x3a
    r14 = t193;

    // 0x142bf5ce3: adc r14b, 0
    r14 = t194;

    // 0x142bf5cf1: and rdx, rax
    rdx = t195;

    // 0x142bf5cf4: movzx eax, r14b
    rax = t196;

    // 0x142bf5cf8: shl rax, 0x3a
    rax = t197;

    // 0x142bf5cfc: or rdx, rax
    rdx = t198;

    // 0x142bf5d06: mov r10, r11
    r10 = v22697;

    // 0x142bf5d09: sub r10, rdx
    r10 = t199;

    // 0x142bf5d0c: imul r10, qword ptr [rbp - 0x10]
    r10 = v22701;

    // 0x142bf5d11: add r10, rdx
    r10 = t200;

    // 0x142bf5d14: lea edi, [r8 + 0x18]
    rdi = t201;

    // 0x142bf5d1d: and edi, eax
    rdi = t202;

    // 0x142bf5d25: setb r14b
    r14 = t203;

    // 0x142bf5d29: add esi, r14d
    rsi = t204;

    // 0x142bf5d2c: mov r15, rsi
    r15 = v22752;

    // 0x142bf5d2f: shl r15, 0x17
    r15 = t205;

    // 0x142bf5d33: or rdi, r15
    rdi = t206;

    // 0x142bf5d3f: sete r15b
    r15 = t207;

    // 0x142bf5d43: and r15d, r14d
    r15 = t208;

    // 0x142bf5d46: add r15d, r9d
    r15 = t209;

    // 0x142bf5d49: shl r15, 0x2e
    r15 = t210;

    // 0x142bf5d57: and rdi, rax
    rdi = t211;

    // 0x142bf5d5a: or rdi, r15
    rdi = t212;

    // 0x142bf5d64: mov rax, qword ptr [rcx + rax]
    rax = v16256;

    // 0x142bf5d72: mov r9, rax
    r9 = v22834;

    // 0x142bf5d7c: mov rcx, r9
    rcx = v22847;

    // 0x142bf5d83: mov rsi, r9
    rsi = v22847;

    // 0x142bf5d9a: mov r12, rax
    r12 = v22834;

    // 0x142bf5da4: mov rcx, r12
    rcx = v22894;

    // 0x142bf5dab: mov rdx, r12
    rdx = v22894;

    // 0x142bf5dcd: mov r15, rax
    r15 = v22834;

    // 0x142bf5dde: mov rcx, r15
    rcx = v22967;

    // 0x142bf5de5: mov r12, r15
    r12 = v22967;

    // 0x142bf5e1a: mov r9, r11
    r9 = v22697;

    // 0x142bf5e1d: sub r9, rdi
    r9 = t213;

    // 0x142bf5e34: mov r12, rax
    r12 = v22834;

    // 0x142bf5e3e: mov rcx, r12
    rcx = v23080;

    // 0x142bf5e45: mov r13, r12
    r13 = v23080;

    // 0x142bf5e77: mov rdx, qword ptr [rbp - 0x20]
    rdx = v21501;

    // 0x142bf5e7b: mov r13, rdx
    r13 = v23148;

    // 0x142bf5e7e: xor r13, r12
    r13 = v23146;

    // 0x142bf5e85: mov rcx, r13
    rcx = v23159;

    // 0x142bf5e8c: mov r14, r13
    r14 = v23159;

    // 0x142bf5eae: mov r12, rdx
    r12 = v23148;

    // 0x142bf5eb1: xor r12, r15
    r12 = v23217;

    // 0x142bf5eb8: mov rcx, r12
    rcx = v23228;

    // 0x142bf5ebf: mov r13, r12
    r13 = v23228;

    // 0x142bf5eea: mov rax, rdx
    rax = v23148;

    // 0x142bf5eed: xor rax, r15
    rax = v23284;

    // 0x142bf5ef4: mov rcx, rax
    rcx = v23295;

    // 0x142bf5efb: mov r13, rax
    r13 = v23295;

    // 0x142bf5f1f: or rax, r12
    rax = v23277;

    // 0x142bf5f30: mov r12, rdx
    r12 = v23148;

    // 0x142bf5f33: xor r12, rax
    r12 = v23367;

    // 0x142bf5f3a: mov rcx, r12
    rcx = v23378;

    // 0x142bf5f41: mov r13, r12
    r13 = v23378;

    // 0x142bf5f71: mov ecx, dword ptr [rbp - 0x48]
    rcx = t214;

    // 0x142bf5f7e: mov rax, rcx
    rax = v23454;

    // 0x142bf5f81: mov rdx, rcx
    rdx = v23454;

    // 0x142bf5f84: xor rax, r15
    rax = t215;

    // 0x142bf5f87: imul rax, r15
    rax = t216;

    // 0x142bf5f8b: mov rcx, rax
    rcx = v23469;

    // 0x142bf5f8e: shr rcx, 0x3c
    rcx = t217;

    // 0x142bf5f92: mov r14, rax
    r14 = v23469;

    // 0x142bf5f95: shr r14, 0x20
    r14 = t218;

    // 0x142bf5f99: shr r14, cl
    r14 = t219;

    // 0x142bf5f9c: xor r14, rax
    r14 = t220;

    // 0x142bf5fa9: mov r13, rdx
    r13 = v23460;

    // 0x142bf5fac: xor r13, rax
    r13 = t221;

    // 0x142bf5faf: imul r13, rax
    r13 = t222;

    // 0x142bf5fb3: mov rcx, r13
    rcx = v23516;

    // 0x142bf5fb6: shr rcx, 0x3c
    rcx = t223;

    // 0x142bf5fba: mov r12, r13
    r12 = v23516;

    // 0x142bf5fbd: shr r12, 0x20
    r12 = t224;

    // 0x142bf5fc1: shr r12, cl
    r12 = t225;

    // 0x142bf5fc4: imul r14, r15
    r14 = t226;

    // 0x142bf5fc8: xor r12, r13
    r12 = t227;

    // 0x142bf5fcb: imul r12, rax
    r12 = t228;

    // 0x142bf5fcf: xor r12, r14
    r12 = t229;

    // 0x142bf5fdc: mov r15, rdx
    r15 = v23460;

    // 0x142bf5fdf: mov r8, rdx
    r8 = v23460;

    // 0x142bf5fe6: xor r15, rax
    r15 = t230;

    // 0x142bf5fe9: imul r15, rax
    r15 = t231;

    // 0x142bf5fed: mov rcx, r15
    rcx = v23591;

    // 0x142bf5ff0: shr rcx, 0x3c
    rcx = t232;

    // 0x142bf5ff4: mov r13, r15
    r13 = v23591;

    // 0x142bf5ff7: shr r13, 0x20
    r13 = t233;

    // 0x142bf5ffb: shr r13, cl
    r13 = t234;

    // 0x142bf6008: xor rcx, r12
    rcx = t235;

    // 0x142bf600b: xor r13, r15
    r13 = t236;

    // 0x142bf600e: imul r13, rax
    r13 = t237;

    // 0x142bf6012: xor r13, r14
    r13 = t238;

    // 0x142bf601f: xor rax, r13
    rax = t239;

    // 0x142bf6022: mov r13, qword ptr [rbp - 0x18]
    r13 = v22526;

    // 0x142bf6026: or r13d, esi
    r13 = t240;

    // 0x142bf602c: or rax, rcx
    rax = t241;

    // 0x142bf602f: sete r15b
    r15 = t242;

    // 0x142bf603d: mov rax, r8
    rax = v23571;

    // 0x142bf6040: xor rax, rdx
    rax = t243;

    // 0x142bf6043: imul rax, rdx
    rax = t244;

    // 0x142bf6047: mov rcx, rax
    rcx = v23693;

    // 0x142bf604a: shr rcx, 0x3c
    rcx = t245;

    // 0x142bf604e: mov r12, rax
    r12 = v23693;

    // 0x142bf6051: shr r12, 0x20
    r12 = t246;

    // 0x142bf6055: shr r12, cl
    r12 = t247;

    // 0x142bf6058: xor r12, rax
    r12 = t248;

    // 0x142bf605b: imul r12, rdx
    r12 = t249;

    // 0x142bf605f: xor r12, r14
    r12 = t250;

    // 0x142bf6074: sete al
    rax = t251;

    // 0x142bf6077: and eax, r15d
    rax = t252;

    // 0x142bf607e: or r13d, eax
    r13 = t253;

    // 0x142bf6081: or r13d, r11d
    r13 = t253;

    // 0x142bf6084: imul r9, r13
    r9 = t254;

    // 0x142bf6088: sub rdi, r10
    rdi = t255;

    // 0x142bf608b: add rdi, r9
    rdi = t256;

    // 0x142bf608e: mov r11, qword ptr [rbp - 0x70]
    r11 = v21419;

    // 0x142bf6092: imul rdi, r11
    rdi = v23800;

    // 0x142bf60a4: mov rsi, rcx
    rsi = v23814;

    // 0x142bf60a7: mov r8, rcx
    r8 = v23814;

    // 0x142bf60b1: mov rcx, rsi
    rcx = v23829;

    // 0x142bf60b8: mov rdx, rsi
    rdx = v23829;

    // 0x142bf60d3: mov rdi, r8
    rdi = v23820;

    // 0x142bf60dd: mov rcx, rdi
    rcx = v23880;

    // 0x142bf60e4: mov rax, rdi
    rax = v23880;

    // 0x142bf60f1: imul rax, rsi
    rax = 0xf14bcffe0160fbd7;

    // 0x142bf6102: mov rdi, r8
    rdi = v23820;

    // 0x142bf6105: mov r10, r8
    r10 = v23820;

    // 0x142bf6116: mov rcx, rdi
    rcx = v23951;

    // 0x142bf611d: mov r8, rdi
    r8 = v23951;

    // 0x142bf6131: xor rcx, rdx
    rcx = 0xb38b08fdba29c509;

    // 0x142bf614b: lea r12, [rbp - 0xd0]
    r12 = 0x7fff001fecd0;

    // 0x142bf6152: mov rdx, r12
    rdx = v24016;

    // 0x142bf6155: mov r9, qword ptr [rbp - 0xa0]
    r9 = v21553;

    // 0x142bf615c: sub rdx, r9
    rdx = 0xfffffffffffffcd8;

    // 0x142bf6164: sete sil
    rsi = 0x0;

    // 0x142bf6168: movabs rdi, 0x77315d19575d9b45
    rdi = 0x77315d19575d9b45;

    // 0x142bf6172: mov r8, r10
    r8 = v23931;

    // 0x142bf6175: xor r8, rdi
    r8 = 0x77315d19ffd86aae;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t264;
    *(uint8_t*)0x7fff001fee76 = t265;
    *(uint8_t*)0x7fff001fee75 = t266;
    *(uint8_t*)0x7fff001fee74 = t267;
    *(uint8_t*)0x7fff001fee73 = t268;
    *(uint8_t*)0x7fff001fee72 = t269;
    *(uint8_t*)0x7fff001fee71 = t270;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t271;
    *(uint8_t*)0x7fff001fee96 = t272;
    *(uint8_t*)0x7fff001fee95 = t273;
    *(uint8_t*)0x7fff001fee94 = t274;
    *(uint8_t*)0x7fff001fee93 = t275;
    *(uint8_t*)0x7fff001fee92 = t276;
    *(uint8_t*)0x7fff001fee91 = t277;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t278;
    *(uint8_t*)0x7fff001feece = t279;
    *(uint8_t*)0x7fff001feecd = t280;
    *(uint8_t*)0x7fff001feecc = t281;
    *(uint8_t*)0x7fff001feecb = t282;
    *(uint8_t*)0x7fff001feeca = t283;
    *(uint8_t*)0x7fff001feec9 = t284;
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
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t292;
    *(uint8_t*)0x7fff001fef2e = t293;
    *(uint8_t*)0x7fff001fef2d = t294;
    *(uint8_t*)0x7fff001fef2c = t295;
    *(uint8_t*)0x7fff001fef2b = t296;
    *(uint8_t*)0x7fff001fef2a = t297;
    *(uint8_t*)0x7fff001fef29 = t298;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t299;
    *(uint8_t*)0x7fff001fef3e = t300;
    *(uint8_t*)0x7fff001fef3d = t301;
    *(uint8_t*)0x7fff001fef3c = t302;
    *(uint8_t*)0x7fff001fef3b = t303;
    *(uint8_t*)0x7fff001fef3a = t304;
    *(uint8_t*)0x7fff001fef39 = t305;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t306;
    *(uint8_t*)0x7fff001fef46 = t307;
    *(uint8_t*)0x7fff001fef45 = t308;
    *(uint8_t*)0x7fff001fef44 = t309;
    *(uint8_t*)0x7fff001fef43 = t310;
    *(uint8_t*)0x7fff001fef42 = t311;
    *(uint8_t*)0x7fff001fef41 = t312;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14046f15d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412ad95b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412ad96c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14178db7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14178db89: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x14178db95: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t341;
    *(uint8_t*)0x7fff001fee0e = t342;
    *(uint8_t*)0x7fff001fee0d = t343;
    *(uint8_t*)0x7fff001fee0c = t344;
    *(uint8_t*)0x7fff001fee0b = t345;
    *(uint8_t*)0x7fff001fee0a = t346;
    *(uint8_t*)0x7fff001fee09 = t347;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x14178db9e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t348;
    *(uint8_t*)0x7fff001feda6 = t349;
    *(uint8_t*)0x7fff001feda5 = t350;
    *(uint8_t*)0x7fff001feda4 = t351;
    *(uint8_t*)0x7fff001feda3 = t352;
    *(uint8_t*)0x7fff001feda2 = t353;
    *(uint8_t*)0x7fff001feda1 = t354;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x14178dbcc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc777814f144c9af7;

    // 0x14178dbdf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xc777814f144c9af8;

    // 0x14178dc08: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2907;

    // 0x14178dc1b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t355;
    *(uint8_t*)0x7fff001fecee = t356;
    *(uint8_t*)0x7fff001feced = t357;
    *(uint8_t*)0x7fff001fecec = t358;
    *(uint8_t*)0x7fff001feceb = t359;
    *(uint8_t*)0x7fff001fecea = t360;
    *(uint8_t*)0x7fff001fece9 = t361;
    *(uint64_t*)0x7fff001fece8 = v2940;

    // 0x14178dc2a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t362;
    *(uint8_t*)0x7fff001fed5e = t363;
    *(uint8_t*)0x7fff001fed5d = t364;
    *(uint8_t*)0x7fff001fed5c = t365;
    *(uint8_t*)0x7fff001fed5b = t366;
    *(uint8_t*)0x7fff001fed5a = t367;
    *(uint8_t*)0x7fff001fed59 = t368;
    *(uint64_t*)0x7fff001fed58 = v2953;

    // 0x14178dc39: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v2966;

    // 0x14178dc48: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t369;
    *(uint8_t*)0x7fff001fece6 = t370;
    *(uint8_t*)0x7fff001fece5 = t371;
    *(uint8_t*)0x7fff001fece4 = t372;
    *(uint8_t*)0x7fff001fece3 = t373;
    *(uint8_t*)0x7fff001fece2 = t374;
    *(uint8_t*)0x7fff001fece1 = t375;
    *(uint64_t*)0x7fff001fece0 = v2979;

    // 0x14178dc57: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v2992;

    // 0x14178dc63: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t376;
    *(uint8_t*)0x7fff001fecde = t377;
    *(uint8_t*)0x7fff001fecdd = t378;
    *(uint8_t*)0x7fff001fecdc = t379;
    *(uint8_t*)0x7fff001fecdb = t380;
    *(uint8_t*)0x7fff001fecda = t381;
    *(uint8_t*)0x7fff001fecd9 = t382;
    *(uint64_t*)0x7fff001fecd8 = v3005;

    // 0x14178dc72: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v3018;

    // 0x14178dc81: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t383;
    *(uint8_t*)0x7fff001fed56 = t384;
    *(uint8_t*)0x7fff001fed55 = t385;
    *(uint8_t*)0x7fff001fed54 = t386;
    *(uint8_t*)0x7fff001fed53 = t387;
    *(uint8_t*)0x7fff001fed52 = t388;
    *(uint8_t*)0x7fff001fed51 = t389;
    *(uint64_t*)0x7fff001fed50 = v3031;

    // 0x14178dc90: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t390;
    *(uint8_t*)0x7fff001fed7e = t391;
    *(uint8_t*)0x7fff001fed7d = t392;
    *(uint8_t*)0x7fff001fed7c = t393;
    *(uint8_t*)0x7fff001fed7b = t394;
    *(uint8_t*)0x7fff001fed7a = t395;
    *(uint8_t*)0x7fff001fed79 = t396;
    *(uint64_t*)0x7fff001fed78 = v3044;

    // 0x14178dc9f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t397;
    *(uint8_t*)0x7fff001fecce = t398;
    *(uint8_t*)0x7fff001feccd = t399;
    *(uint8_t*)0x7fff001feccc = t400;
    *(uint8_t*)0x7fff001feccb = t401;
    *(uint8_t*)0x7fff001fecca = t402;
    *(uint8_t*)0x7fff001fecc9 = t403;
    *(uint64_t*)0x7fff001fecc8 = v3057;

    // 0x14178dcb3: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3072;

    // 0x14178dcda: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2875;

    // 0x14178dcf6: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3147;

    // 0x14178ddc7: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v3369;

    // 0x14178dddb: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3211;

    // 0x14178de01: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3351;

    // 0x14178de18: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v3478;

    // 0x14178de60: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178de67: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3580;

    // 0x14178de86: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v2879;

    // 0x14178deb4: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v3684;

    // 0x14178dec8: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed70 = v3684;

    // 0x14178deea: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v3604;

    // 0x14178defe: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v3639;

    // 0x14178df2e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178df35: cmp rax, rdx
    *(bytes<0>*)<sym> = v3851;

    // 0x14178df4f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3908;

    // 0x14178df9a: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v2833;

    // 0x14178dfa4: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x14178e057: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v4113;

    // 0x14178e080: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4105;

    // 0x14178e091: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3597;

    // 0x14178e0f5: mov qword ptr [rcx + r8], r11
    *(uint64_t*)0x7fff001fed70 = v4376;

    // 0x14178e10d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178e114: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4417;

    // 0x14178e122: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4434;

    // 0x14178e15c: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7650394d6363f69a;

    // 0x14178e163: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v4509;

    // 0x14178e289: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v4757;

    // 0x14178e2ef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178e2fd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4961;

    // 0x14178e382: mov qword ptr [rax + rdi], rcx
    *(uint64_t*)0x7fff001fed70 = v5113;

    // 0x14178e3a5: mov qword ptr [rbp - 0xc8], r15
    *(uint64_t*)0x7fff001fed68 = v4595;

    // 0x14178e423: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v5299;

    // 0x14178e4d7: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v5506;

    // 0x14178e507: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v5570;

    // 0x14178e51f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5594;

    // 0x14178e5db: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5811;

    // 0x14178e603: mov qword ptr [rbp - 0x108], r15
    *(uint64_t*)0x7fff001fed28 = v5727;

    // 0x14178e63f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14178e677: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5993;

    // 0x14178e685: mov qword ptr [rbp - 0x120], r11
    *(uint64_t*)0x7fff001fed10 = v6024;

    // 0x14178e7ca: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6398;

    // 0x14178e7d9: mov qword ptr [rbp - 0x128], r10
    *(uint64_t*)0x7fff001fed08 = v6429;

    // 0x14178e8c6: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6691;

    // 0x14178e913: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf614b83dd3f6812f;

    // 0x14178e948: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v6843;

    // 0x14178e973: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v6917;

    // 0x14178e9a7: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v6986;

    // 0x14178e9ec: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7090;

    // 0x14178ea13: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t404;
    *(uint8_t*)0x7fff001fedb6 = t405;
    *(uint8_t*)0x7fff001fedb5 = t406;
    *(uint8_t*)0x7fff001fedb4 = t407;
    *(uint8_t*)0x7fff001fedb3 = t408;
    *(uint8_t*)0x7fff001fedb2 = t409;
    *(uint8_t*)0x7fff001fedb1 = t410;
    *(uint64_t*)0x7fff001fedb0 = v7136;

    // 0x14178ea3e: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7196;

    // 0x14178ea49: mov eax, edx
    *(bytes<0>*)<sym> = t411;

    // 0x14178ea4f: and eax, r12d
    *(bytes<0>*)<sym> = t412;

    // 0x14178ea52: add eax, eax
    *(bytes<0>*)<sym> = t413;

    // 0x14178ea54: lea r15d, [rdx + r12]
    *(bytes<0>*)<sym> = t414;

    // 0x14178ea61: sub r15d, eax
    *(bytes<0>*)<sym> = t415;

    // 0x14178ea75: and edi, eax
    *(bytes<0>*)<sym> = t416;

    // 0x14178ea82: and r14d, r11d
    *(bytes<0>*)<sym> = t417;

    // 0x14178ea85: and r15d, r11d
    *(bytes<0>*)<sym> = t418;

    // 0x14178ea93: lea edx, [r10 + rbx]
    *(bytes<0>*)<sym> = t419;

    // 0x14178ea9d: cmp eax, r14d
    *(bytes<0>*)<sym> = t420;

    // 0x14178eaa7: cmp r15d, r14d
    *(bytes<0>*)<sym> = t421;

    // 0x14178eaae: add edx, r8d
    *(bytes<0>*)<sym> = t422;

    // 0x14178eab4: and r13d, r11d
    *(bytes<0>*)<sym> = t423;

    // 0x14178eab7: sub edx, edi
    *(bytes<0>*)<sym> = t424;

    // 0x14178eab9: sub edx, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x14178eabc: and r11d, edx
    *(bytes<0>*)<sym> = t426;

    // 0x14178eaeb: cmp ebx, r13d
    *(bytes<0>*)<sym> = t427;

    // 0x14178eaf1: add r10d, r8d
    *(bytes<0>*)<sym> = t428;

    // 0x14178eaf4: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t429;

    // 0x14178eb05: cmp r11d, r13d
    *(bytes<0>*)<sym> = t430;

    // 0x14178eb0b: add edi, r9d
    *(bytes<0>*)<sym> = t431;

    // 0x14178eb0e: neg edi
    *(bytes<0>*)<sym> = t432;

    // 0x14178eb10: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t433;

    // 0x14178eb39: movzx eax, r14b
    *(bytes<0>*)<sym> = t434;
    *(bytes<0>*)<sym> = t435;

    // 0x14178eb9e: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fee40 = v7748;

    // 0x14178eba1: mov qword ptr [rbx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t436;
    *(uint8_t*)0x7fff001fee4e = t437;
    *(uint8_t*)0x7fff001fee4d = t438;
    *(uint8_t*)0x7fff001fee4c = t439;
    *(uint8_t*)0x7fff001fee4b = t440;
    *(uint8_t*)0x7fff001fee4a = t441;
    *(uint8_t*)0x7fff001fee49 = t442;
    *(uint64_t*)0x7fff001fee48 = v7738;

    // 0x14178ebd2: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v7796;

    // 0x14178ebdd: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v7816;

    // 0x14178ebf2: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v7736;

    // 0x14178ebf9: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v7860;

    // 0x14178ec0d: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t443;
    *(uint8_t*)0x7fff001fee76 = t444;
    *(uint8_t*)0x7fff001fee75 = t445;
    *(uint8_t*)0x7fff001fee74 = t446;
    *(uint8_t*)0x7fff001fee73 = t447;
    *(uint8_t*)0x7fff001fee72 = t448;
    *(uint8_t*)0x7fff001fee71 = t449;
    *(uint64_t*)0x7fff001fee70 = v7906;

    // 0x14178ec1c: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v5506;

    // 0x14178ec54: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v8006;

    // 0x14178ec7a: mov qword ptr [rbx + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v8040;

    // 0x14178ec9f: mov qword ptr [rbx + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t450;
    *(uint8_t*)0x7fff001fee96 = t451;
    *(uint8_t*)0x7fff001fee95 = t452;
    *(uint8_t*)0x7fff001fee94 = t453;
    *(uint8_t*)0x7fff001fee93 = t454;
    *(uint8_t*)0x7fff001fee92 = t455;
    *(uint8_t*)0x7fff001fee91 = t456;
    *(uint64_t*)0x7fff001fee90 = v8080;

    // 0x14178ecb8: mov qword ptr [rbx + 0x88], rcx
    *(uint64_t*)0x7fff001feec8 = v8117;

    // 0x14178ed04: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t457;
    *(uint8_t*)0x7fff001fef2e = t458;
    *(uint8_t*)0x7fff001fef2d = t459;
    *(uint8_t*)0x7fff001fef2c = t460;
    *(uint8_t*)0x7fff001fef2b = t461;
    *(uint8_t*)0x7fff001fef2a = t462;
    *(uint8_t*)0x7fff001fef29 = t463;
    *(uint64_t*)0x7fff001fef28 = v8190;

    // 0x14178ed56: cmp rcx, rdx
    *(bytes<0>*)<sym> = v8263;

    // 0x14178ede7: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8412;

    // 0x14178edf2: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v8429;

    // 0x14178ee0a: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v8462;

    // 0x14178ee37: mov qword ptr [r15 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v8553;

    // 0x14178ee53: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t464;
    *(uint8_t*)0x7fff001fedfe = t465;
    *(uint8_t*)0x7fff001fedfd = t466;
    *(uint8_t*)0x7fff001fedfc = t467;
    *(uint8_t*)0x7fff001fedfb = t468;
    *(uint8_t*)0x7fff001fedfa = t469;
    *(uint8_t*)0x7fff001fedf9 = t470;
    *(uint64_t*)0x7fff001fedf8 = v8584;

    // 0x14178eea3: mov qword ptr [r15 + 0x100], rsi
    *(uint64_t*)0x7fff001fef40 = v8655;

    // 0x14178eed4: mov qword ptr [r15 + 0x128], rcx
    *(uint64_t*)0x7fff001fef68 = v8692;

    // 0x14178eef3: mov qword ptr [r15 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v8723;

    // 0x14178ef18: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t471;
    *(uint8_t*)0x7fff001fed7e = t472;
    *(uint8_t*)0x7fff001fed7d = t473;
    *(uint8_t*)0x7fff001fed7c = t474;
    *(uint8_t*)0x7fff001fed7b = t475;
    *(uint8_t*)0x7fff001fed7a = t476;
    *(uint8_t*)0x7fff001fed79 = t477;
    *(uint64_t*)0x7fff001fed78 = v8761;

    // 0x14178f019: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t478;
    *(uint8_t*)0x7fff001fef9e = t479;
    *(uint8_t*)0x7fff001fef9d = t480;
    *(uint8_t*)0x7fff001fef9c = t481;
    *(uint8_t*)0x7fff001fef9b = t482;
    *(uint8_t*)0x7fff001fef9a = t483;
    *(uint8_t*)0x7fff001fef99 = t484;
    *(uint64_t*)0x7fff001fef98 = v9026;

    // 0x14178f06e: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t485;
    *(uint8_t*)0x7fff001fefb6 = t486;
    *(uint8_t*)0x7fff001fefb5 = t487;
    *(uint8_t*)0x7fff001fefb4 = t488;
    *(uint8_t*)0x7fff001fefb3 = t489;
    *(uint8_t*)0x7fff001fefb2 = t490;
    *(uint8_t*)0x7fff001fefb1 = t491;
    *(uint64_t*)0x7fff001fefb0 = v9153;

    // 0x14178f0dd: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9286;

    // 0x1414a9208: push rbp
    *(uint8_t*)0x7fff001fee37 = t492;
    *(uint8_t*)0x7fff001fee36 = t493;
    *(uint8_t*)0x7fff001fee35 = t494;
    *(uint8_t*)0x7fff001fee34 = t495;
    *(uint8_t*)0x7fff001fee33 = t496;
    *(uint8_t*)0x7fff001fee32 = t497;
    *(uint8_t*)0x7fff001fee31 = t498;
    *(uint64_t*)0x7fff001fee30 = v9456;

    // 0x1414a9242: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1f3de25506a9a92b;

    // 0x1414a9257: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1f3de25506a9a92c;

    // 0x1414a92a8: cmp r10, r8
    *(bytes<0>*)<sym> = 0xd890d854d2355c4e;

    // 0x1414a9330: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v9780;

    // 0x1414a9366: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v9835;

    // 0x1414a936d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9571;

    // 0x1414a9375: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v9666;

    // 0x1414a9395: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v9624;

    // 0x1414a93a0: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v9939;

    // 0x1414a93b1: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v9487;

    // 0x1414a93e4: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v9485;

    // 0x1414a941b: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10088;

    // 0x1414a9548: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1879a1299a6da329;

    // 0x1414a954f: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10451;

    // 0x1414a9558: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t499;
    *(uint8_t*)0x7fff001fedf6 = t500;
    *(uint8_t*)0x7fff001fedf5 = t501;
    *(uint8_t*)0x7fff001fedf4 = t502;
    *(uint8_t*)0x7fff001fedf3 = t503;
    *(uint8_t*)0x7fff001fedf2 = t504;
    *(uint8_t*)0x7fff001fedf1 = t505;
    *(uint64_t*)0x7fff001fedf0 = v10464;

    // 0x1414a9561: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t506;
    *(uint8_t*)0x7fff001fed76 = t507;
    *(uint8_t*)0x7fff001fed75 = t508;
    *(uint8_t*)0x7fff001fed74 = t509;
    *(uint8_t*)0x7fff001fed73 = t510;
    *(uint8_t*)0x7fff001fed72 = t511;
    *(uint8_t*)0x7fff001fed71 = t512;
    *(uint64_t*)0x7fff001fed70 = v10477;

    // 0x1414a956d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v10490;

    // 0x1414a9579: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t513;
    *(uint8_t*)0x7fff001fed4e = t514;
    *(uint8_t*)0x7fff001fed4d = t515;
    *(uint8_t*)0x7fff001fed4c = t516;
    *(uint8_t*)0x7fff001fed4b = t517;
    *(uint8_t*)0x7fff001fed4a = t518;
    *(uint8_t*)0x7fff001fed49 = t519;
    *(uint64_t*)0x7fff001fed48 = v10503;

    // 0x1414a9588: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t520;
    *(uint8_t*)0x7fff001fed7e = t521;
    *(uint8_t*)0x7fff001fed7d = t522;
    *(uint8_t*)0x7fff001fed7c = t523;
    *(uint8_t*)0x7fff001fed7b = t524;
    *(uint8_t*)0x7fff001fed7a = t525;
    *(uint8_t*)0x7fff001fed79 = t526;
    *(uint64_t*)0x7fff001fed78 = v10516;

    // 0x1414a9597: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v10529;

    // 0x1414a95a6: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v10542;

    // 0x1414a95b5: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v10555;

    // 0x1414a95cc: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t527;
    *(uint8_t*)0x7fff001fed1e = t528;
    *(uint8_t*)0x7fff001fed1d = t529;
    *(uint8_t*)0x7fff001fed1c = t530;
    *(uint8_t*)0x7fff001fed1b = t531;
    *(uint8_t*)0x7fff001fed1a = t532;
    *(uint8_t*)0x7fff001fed19 = t533;
    *(uint64_t*)0x7fff001fed18 = v10570;

    // 0x1414a95e1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v10585;

    // 0x1414a9614: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v10642;

    // 0x1414a965e: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v10731;

    // 0x1414a96a1: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v10809;

    // 0x1414a96c6: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10852;

    // 0x1414a96df: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v9034;

    // 0x1414a970b: mov qword ptr [rcx + rdi], r8
    *(uint8_t*)0x7fff001ff027 = t534;
    *(uint8_t*)0x7fff001ff026 = t535;
    *(uint8_t*)0x7fff001ff025 = t536;
    *(uint8_t*)0x7fff001ff024 = t537;
    *(uint8_t*)0x7fff001ff023 = t538;
    *(uint8_t*)0x7fff001ff022 = t539;
    *(uint8_t*)0x7fff001ff021 = t540;
    *(uint64_t*)0x7fff001ff020 = v10568;

    // 0x1414a9729: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v10969;

    // 0x1414a9741: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v10993;

    // 0x1414a9774: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v11064;

    // 0x1414a982b: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v11277;

    // 0x1414a9878: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd185adfe1b8bd44;

    // 0x1414a9972: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v11429;

    // 0x1414a998d: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v10009;

    // 0x1414a99c6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414a9a03: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v11852;

    // 0x1414a9a44: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11960;

    // 0x1414a9a7a: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v12023;

    // 0x1414a9a92: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v12073;

    // 0x1414a9aa0: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v12093;

    // 0x1414a9aaa: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v12117;

    // 0x1414a9b0c: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v11834;

    // 0x1414a9b47: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v12291;

    // 0x1414a9b56: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v12320;

    // 0x1414a9b5d: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v12333;

    // 0x1414a9bad: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v12412;

    // 0x1414a9bdf: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x40ec00;

    // 0x1414a9be7: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x6915;

    // 0x1414a9c09: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v12578;

    // 0x1414a9c11: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v12596;

    // 0x1414a9c1d: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xfe763627;

    // 0x1414a9c3b: mov qword ptr [r9 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0x37;
    *(uint64_t*)0x7fff001ff008 = v12644;

    // 0x1414a9c44: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x189c9d9;

    // 0x1414a9c55: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfe523400;

    // 0x1414a9c62: mov qword ptr [rcx], r12
    *(uint64_t*)0x7fff001fee40 = v12712;

    // 0x1414a9c69: mov qword ptr [rcx + 8], rdx
    *(uint64_t*)0x7fff001fee48 = v12725;

    // 0x1414a9c6d: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t541;
    *(uint8_t*)0x7fff001fee76 = t542;
    *(uint8_t*)0x7fff001fee75 = t543;
    *(uint8_t*)0x7fff001fee74 = t544;
    *(uint8_t*)0x7fff001fee73 = t545;
    *(uint8_t*)0x7fff001fee72 = t546;
    *(uint8_t*)0x7fff001fee71 = t547;
    *(uint64_t*)0x7fff001fee70 = v12248;

    // 0x1414a9c75: mov qword ptr [rcx + 0x48], rdx
    *(uint64_t*)0x7fff001fee88 = v12749;

    // 0x1414a9c79: mov qword ptr [rcx + 0x88], r14
    *(uint64_t*)0x7fff001feec8 = v12379;

    // 0x1414a9c8e: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x523400;

    // 0x1414a9d15: mov qword ptr [r14 + 0xe8], rcx
    *(uint64_t*)0x7fff001fef28 = v12962;

    // 0x1414a9d5e: mov qword ptr [r14 + 0x100], rdi
    *(uint64_t*)0x7fff001fef40 = v12991;

    // 0x1414a9df3: mov qword ptr [r14 + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v13192;

    // 0x1414a9e4b: mov qword ptr [r14 + 0x128], rdi
    *(uint64_t*)0x7fff001fef68 = v13270;

    // 0x1414a9e6b: mov qword ptr [r14 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v13305;

    // 0x1414a9ec3: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13402;

    // 0x140398075: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x140398079;

    // 0x1404074a2: call 0x14038d063
    *(uint64_t*)0x7fff001fee30 = 0x1404074a7;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee40 = v13631;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t548;
    *(uint8_t*)0x7fff001fee6e = t549;
    *(uint8_t*)0x7fff001fee6d = t550;
    *(uint8_t*)0x7fff001fee6c = t551;
    *(uint8_t*)0x7fff001fee6b = t552;
    *(uint8_t*)0x7fff001fee6a = t553;
    *(uint8_t*)0x7fff001fee69 = t554;
    *(uint64_t*)0x7fff001fee68 = v13637;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee80 = v13641;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t555;
    *(uint8_t*)0x7fff001fee8e = t556;
    *(uint8_t*)0x7fff001fee8d = t557;
    *(uint8_t*)0x7fff001fee8c = t558;
    *(uint8_t*)0x7fff001fee8b = t559;
    *(uint8_t*)0x7fff001fee8a = t560;
    *(uint8_t*)0x7fff001fee89 = t561;
    *(uint64_t*)0x7fff001fee88 = v13643;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint64_t*)0x7fff001feec0 = v13651;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v13663;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feec8 = v13917;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v13931;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee0 = v13965;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee20 = v13978;

    // 0x14038d172: push rbx
    *(uint64_t*)0x7fff001fee18 = v13681;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001feef8 = v14040;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef20 = v13661;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef28 = v14056;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t562;
    *(uint8_t*)0x7fff001fef36 = t563;
    *(uint8_t*)0x7fff001fef35 = t564;
    *(uint8_t*)0x7fff001fef34 = t565;
    *(uint8_t*)0x7fff001fef33 = t566;
    *(uint8_t*)0x7fff001fef32 = t567;
    *(uint8_t*)0x7fff001fef31 = t568;
    *(uint64_t*)0x7fff001fef30 = v13665;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint64_t*)0x7fff001fef38 = v13667;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef40 = v13669;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t569;
    *(uint8_t*)0x7fff001fef5e = t570;
    *(uint8_t*)0x7fff001fef5d = t571;
    *(uint8_t*)0x7fff001fef5c = t572;
    *(uint8_t*)0x7fff001fef5b = t573;
    *(uint8_t*)0x7fff001fef5a = t574;
    *(uint8_t*)0x7fff001fef59 = t575;
    *(uint64_t*)0x7fff001fef58 = v13673;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v13675;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint64_t*)0x7fff001fef88 = v14053;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t576;
    *(uint8_t*)0x7fff001fef96 = t577;
    *(uint8_t*)0x7fff001fef95 = t578;
    *(uint8_t*)0x7fff001fef94 = t579;
    *(uint8_t*)0x7fff001fef93 = t580;
    *(uint8_t*)0x7fff001fef92 = t581;
    *(uint8_t*)0x7fff001fef91 = t582;
    *(uint64_t*)0x7fff001fef90 = v13683;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefa8 = v13687;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1404074b1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v14327;

    // 0x1414e5a68: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v14360;

    // 0x1414e5a76: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd0 = v14379;

    // 0x1414e5a8b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefd8 = v14394;

    // 0x14101fcb8: push rbp
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
    *(uint64_t*)0x7fff001fee20 = v13673;

    // 0x14101fccb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001feda8 = v14455;

    // 0x14101fd00: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed08 = v14474;

    // 0x14101fd0e: cmp rcx, 0x58
    *(bytes<0>*)<sym> = 0xf4f90b5e8;

    // 0x14101fd2c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1fa70e3a4cd36a30;

    // 0x14101fd54: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fede0 = v14582;

    // 0x14101fd62: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fede8 = v14611;

    // 0x14101fd6d: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x60;

    // 0x14101fd7e: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedb0 = v14660;

    // 0x14101fd8c: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed48 = v14688;

    // 0x14101fd9a: cmp rcx, 0x68
    *(bytes<0>*)<sym> = 0xf4f90b5e8;

    // 0x14101fdac: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed50 = v14737;

    // 0x14101fdbd: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed58 = v14765;

    // 0x14101fdcb: cmp rcx, 0x70
    *(bytes<0>*)<sym> = 0xf4f90b5e8;

    // 0x14101fddd: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed68 = v14814;

    // 0x14101fdee: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fedf8 = v14842;

    // 0x14101fdf2: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedc8 = v14567;

    // 0x14101fdfd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x78;

    // 0x14101fe10: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee10 = v14909;

    // 0x14101fe24: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee18 = v14468;

    // 0x14101fe28: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdc10f60bc71b2137;

    // 0x14101fe2e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fedd8 = v14960;

    // 0x14101fe3e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdc10f60bc71b2138;

    // 0x14101fe44: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee08 = v14990;

    // 0x14101fe5b: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed88 = v15003;

    // 0x14101fe69: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed17 = t583;
    *(uint8_t*)0x7fff001fed16 = t584;
    *(uint8_t*)0x7fff001fed15 = t585;
    *(uint8_t*)0x7fff001fed14 = t586;
    *(uint8_t*)0x7fff001fed13 = t587;
    *(uint8_t*)0x7fff001fed12 = t588;
    *(uint8_t*)0x7fff001fed11 = t589;
    *(uint64_t*)0x7fff001fed10 = v15027;

    // 0x14101fe87: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed18 = v15060;

    // 0x14101ff13: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001feda0 = v15073;

    // 0x14101ff39: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed70 = v15132;

    // 0x14101ff8b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14101ffcb: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee00 = v15441;

    // 0x14101ffe0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x642283092a9a9fa6;

    // 0x14101fff5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee10 = v15499;

    // 0x141020015: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf4f90b5e8;

    // 0x141020026: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed27 = 0x60;
    *(uint8_t*)0x7fff001fed26 = 0x13;
    *(uint8_t*)0x7fff001fed25 = 0xe2;
    *(uint8_t*)0x7fff001fed24 = 0x16;
    *(uint64_t*)0x7fff001fed20 = v15553;

    // 0x141020031: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedb8 = v15566;

    // 0x141020039: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed47 = t590;
    *(uint8_t*)0x7fff001fed46 = t591;
    *(uint8_t*)0x7fff001fed45 = t592;
    *(uint8_t*)0x7fff001fed44 = t593;
    *(uint8_t*)0x7fff001fed43 = t594;
    *(uint8_t*)0x7fff001fed42 = t595;
    *(uint8_t*)0x7fff001fed41 = t596;
    *(uint64_t*)0x7fff001fed40 = v15579;

    // 0x141020044: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001fed97 = t597;
    *(uint8_t*)0x7fff001fed96 = t598;
    *(uint8_t*)0x7fff001fed95 = t599;
    *(uint8_t*)0x7fff001fed94 = t600;
    *(uint8_t*)0x7fff001fed93 = t601;
    *(uint8_t*)0x7fff001fed92 = t602;
    *(uint8_t*)0x7fff001fed91 = t603;
    *(uint64_t*)0x7fff001fed90 = v15592;

    // 0x141020052: mov qword ptr [rbp - 0x140], rdx
    *(uint64_t*)0x7fff001fece0 = v15605;

    // 0x141020060: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed30 = v15618;

    // 0x14102006e: mov qword ptr [rbp - 0x148], rdx
    *(uint64_t*)0x7fff001fecd8 = v15631;

    // 0x14102007c: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed38 = v15644;

    // 0x14102008a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fedd0 = v15657;

    // 0x141020095: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed28 = v15670;

    // 0x1410200a3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedc0 = v15683;

    // 0x1410200af: mov qword ptr [rdx + r14], rax
    *(uint64_t*)0x7fff001fecd0 = v15696;

    // 0x141020127: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed80 = v15846;

    // 0x141020153: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001fed98 = v15423;

    // 0x141020160: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fedf0 = v15911;

    // 0x141020177: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed78 = v15479;

    // 0x1410201e0: and esi, 0x2a74eb
    *(bytes<0>*)<sym> = t604;

    // 0x1410201f0: cmp rdx, r10
    *(bytes<0>*)<sym> = t605;

    // 0x1410201f3: adc r15d, 0
    *(bytes<0>*)<sym> = t606;

    // 0x1410201fa: cmp rdx, r14
    *(bytes<0>*)<sym> = t607;

    // 0x1410201fd: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fede7 = t608;
    *(uint8_t*)0x7fff001fede6 = t609;
    *(uint8_t*)0x7fff001fede5 = t610;
    *(uint8_t*)0x7fff001fede4 = t611;
    *(uint8_t*)0x7fff001fede3 = t612;
    *(uint8_t*)0x7fff001fede2 = t613;
    *(uint8_t*)0x7fff001fede1 = t614;
    *(uint64_t*)0x7fff001fede0 = v16114;

    // 0x141020201: sbb r15d, esi
    *(bytes<0>*)<sym> = t615;

    // 0x141020207: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedef = t616;
    *(uint8_t*)0x7fff001fedee = t617;
    *(uint8_t*)0x7fff001feded = t618;
    *(uint8_t*)0x7fff001fedec = t619;
    *(uint8_t*)0x7fff001fedeb = t620;
    *(uint8_t*)0x7fff001fedea = t621;
    *(uint8_t*)0x7fff001fede9 = t622;
    *(uint64_t*)0x7fff001fede8 = v16141;

    // 0x141020261: lea edx, [rsi + 0x153a75]
    *(bytes<0>*)<sym> = t623;

    // 0x141020267: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fedf7 = t624;
    *(uint8_t*)0x7fff001fedf6 = t625;
    *(uint8_t*)0x7fff001fedf5 = t626;
    *(uint8_t*)0x7fff001fedf4 = t627;
    *(uint8_t*)0x7fff001fedf3 = t628;
    *(uint8_t*)0x7fff001fedf2 = t629;
    *(uint8_t*)0x7fff001fedf1 = t630;
    *(uint64_t*)0x7fff001fedf0 = v16265;

    // 0x141020278: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecef = t631;
    *(uint8_t*)0x7fff001fecee = t632;
    *(uint8_t*)0x7fff001feced = t633;
    *(uint8_t*)0x7fff001fecec = t634;
    *(uint8_t*)0x7fff001feceb = t635;
    *(uint8_t*)0x7fff001fecea = t636;
    *(uint8_t*)0x7fff001fece9 = t637;
    *(uint64_t*)0x7fff001fece8 = v16292;

    // 0x14102037e: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed60 = v16587;

    // 0x141020397: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed48 = v16604;

    // 0x1410203ad: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed50 = v16621;

    // 0x1410203c0: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed68 = v16638;

    // 0x1410203d2: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedb0 = v16653;

    // 0x141020409: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fecd7 = t638;
    *(uint8_t*)0x7fff001fecd6 = t639;
    *(uint8_t*)0x7fff001fecd5 = t640;
    *(uint8_t*)0x7fff001fecd4 = t641;
    *(uint8_t*)0x7fff001fecd3 = t642;
    *(uint8_t*)0x7fff001fecd2 = t643;
    *(uint8_t*)0x7fff001fecd1 = t644;
    *(uint64_t*)0x7fff001fecd0 = v16299;

    // 0x141020421: cmp r14, rax
    *(bytes<0>*)<sym> = 0xb887cbd8fa8e76f;

    // 0x14102053b: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed58 = v16764;

    // 0x141020549: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fedf8 = v17065;

    // 0x14102058c: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x56;
    *(uint8_t*)0x7fff001fecd6 = 0x4;
    *(uint8_t*)0x7fff001fecd5 = 0x2;
    *(uint8_t*)0x7fff001fecd4 = 0x47;
    *(uint8_t*)0x7fff001fecd3 = 0xa8;
    *(uint8_t*)0x7fff001fecd2 = 0x85;
    *(uint8_t*)0x7fff001fecd1 = 0xf1;
    *(uint64_t*)0x7fff001fecd0 = v16256;

    // 0x141020593: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee00 = v17153;

    // 0x1410205f2: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedc8 = v17280;

    // 0x141020603: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v17302;

    // 0x141020622: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee10 = v17341;

    // 0x141020711: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee08 = v17608;

    // 0x14102075f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe8aac98d6df64fc4;

    // 0x1410207df: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fecf8 = v17856;

    // 0x1410207fa: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed78 = v17881;

    // 0x141020818: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed70 = v17913;

    // 0x14102083a: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed80 = v17960;

    // 0x141020866: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fecf0 = v18013;

    // 0x1410208ff: mov qword ptr [rcx], r11
    *(uint64_t*)0x7fff001fee38 = v17864;

    // 0x141020902: mov qword ptr [rcx + 8], rbx
    *(uint64_t*)0x7fff001fee40 = v18174;

    // 0x141020919: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedb8 = v18212;

    // 0x141020937: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee08 = v18241;

    // 0x14102095a: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee00 = v18115;

    // 0x141020967: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fedf8 = v18311;

    // 0x141020978: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee6f = t645;
    *(uint8_t*)0x7fff001fee6e = t646;
    *(uint8_t*)0x7fff001fee6d = t647;
    *(uint8_t*)0x7fff001fee6c = t648;
    *(uint8_t*)0x7fff001fee6b = t649;
    *(uint8_t*)0x7fff001fee6a = t650;
    *(uint8_t*)0x7fff001fee69 = t651;
    *(uint64_t*)0x7fff001fee68 = v18335;

    // 0x1410209ac: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed47 = t652;
    *(uint8_t*)0x7fff001fed46 = t653;
    *(uint8_t*)0x7fff001fed45 = t654;
    *(uint8_t*)0x7fff001fed44 = t655;
    *(uint8_t*)0x7fff001fed43 = t656;
    *(uint8_t*)0x7fff001fed42 = t657;
    *(uint8_t*)0x7fff001fed41 = t658;
    *(uint64_t*)0x7fff001fed40 = v18406;

    // 0x1410209b6: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001fed97 = t659;
    *(uint8_t*)0x7fff001fed96 = t660;
    *(uint8_t*)0x7fff001fed95 = t661;
    *(uint8_t*)0x7fff001fed94 = t662;
    *(uint8_t*)0x7fff001fed93 = t663;
    *(uint8_t*)0x7fff001fed92 = t664;
    *(uint8_t*)0x7fff001fed91 = t665;
    *(uint64_t*)0x7fff001fed90 = v18425;

    // 0x1410209c3: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee18 = v18446;

    // 0x141020a13: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fedd8 = v18523;

    // 0x141020a21: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v18540;

    // 0x141020ae7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001feda0 = v18759;

    // 0x141020af1: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fedd0 = v18780;

    // 0x141020af9: or eax, 0xfff
    *(bytes<0>*)<sym> = t666;

    // 0x141020afe: neg eax
    *(bytes<0>*)<sym> = t667;

    // 0x141020b04: add ecx, eax
    *(bytes<0>*)<sym> = t668;

    // 0x141020b06: add ecx, 0x154a74
    *(bytes<0>*)<sym> = t669;

    // 0x141020b33: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed00 = v18567;

    // 0x141020b59: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fede8 = v18905;

    // 0x141020ba4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v18989;

    // 0x141020bcd: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fede0 = v19032;

    // 0x141020c0a: mov qword ptr [rbp - 0xc0], r15
    *(uint64_t*)0x7fff001fed60 = v19109;

    // 0x141020c1c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fedd0 = v19134;

    // 0x141020c24: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fedf0 = v19149;

    // 0x141020c2f: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed28 = v19172;

    // 0x141020c3a: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedc0 = v19187;

    // 0x141020c5d: mov qword ptr [rdx + 0x50], rax
    *(uint8_t*)0x7fff001fee8f = t670;
    *(uint8_t*)0x7fff001fee8e = t671;
    *(uint8_t*)0x7fff001fee8d = t672;
    *(uint8_t*)0x7fff001fee8c = t673;
    *(uint8_t*)0x7fff001fee8b = t674;
    *(uint8_t*)0x7fff001fee8a = t675;
    *(uint8_t*)0x7fff001fee89 = t676;
    *(uint64_t*)0x7fff001fee88 = v19217;

    // 0x141020c79: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee18 = v19252;

    // 0x141020c84: mov qword ptr [rdx + 0x88], rax
    *(uint64_t*)0x7fff001feec0 = v19274;

    // 0x141020ca9: mov qword ptr [rdx + 0xa8], r8
    *(uint64_t*)0x7fff001feee0 = v19315;

    // 0x141020cc9: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef27 = t677;
    *(uint8_t*)0x7fff001fef26 = t678;
    *(uint8_t*)0x7fff001fef25 = t679;
    *(uint8_t*)0x7fff001fef24 = t680;
    *(uint8_t*)0x7fff001fef23 = t681;
    *(uint8_t*)0x7fff001fef22 = t682;
    *(uint8_t*)0x7fff001fef21 = t683;
    *(uint64_t*)0x7fff001fef20 = v19352;

    // 0x141020d4c: mov qword ptr [r12 + 0xf0], r14
    *(uint64_t*)0x7fff001fef28 = v19485;

    // 0x141020d61: mov qword ptr [r12 + 0x100], r13
    *(uint64_t*)0x7fff001fef38 = v19518;

    // 0x141020d7b: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v19549;

    // 0x141020d98: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef97 = t684;
    *(uint8_t*)0x7fff001fef96 = t685;
    *(uint8_t*)0x7fff001fef95 = t686;
    *(uint8_t*)0x7fff001fef94 = t687;
    *(uint8_t*)0x7fff001fef93 = t688;
    *(uint8_t*)0x7fff001fef92 = t689;
    *(uint8_t*)0x7fff001fef91 = t690;
    *(uint64_t*)0x7fff001fef90 = v19584;

    // 0x141020dc3: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v19635;

    // 0x141020de2: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd0 = v19676;

    // 0x141020e3d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefd8 = v19777;

    // 0x141020e53: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe0 = v19798;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v19879;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x59988c6129e46ed6;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t691;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v13793;
    *(uint8_t*)0x7fff001fedee = v13794;
    *(uint8_t*)0x7fff001feded = v13795;
    *(uint8_t*)0x7fff001fedec = v13796;
    *(uint8_t*)0x7fff001fedeb = v13797;
    *(uint8_t*)0x7fff001fedea = v13798;
    *(uint8_t*)0x7fff001fede9 = v13799;
    *(uint8_t*)0x7fff001fede7 = v18346;
    *(uint8_t*)0x7fff001fede6 = v18347;
    *(uint8_t*)0x7fff001fede5 = v18348;
    *(uint8_t*)0x7fff001fede4 = v18349;
    *(uint8_t*)0x7fff001fede3 = v18350;
    *(uint8_t*)0x7fff001fede2 = v18351;
    *(uint8_t*)0x7fff001fede1 = v18352;
    *(uint128_t*)0x7fff001fede0 = v20026;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x60;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x4;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t692;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = v13834;
    *(uint8_t*)0x7fff001fee0e = v13835;
    *(uint8_t*)0x7fff001fee0d = v13836;
    *(uint8_t*)0x7fff001fee0c = v13837;
    *(uint8_t*)0x7fff001fee0b = v13838;
    *(uint8_t*)0x7fff001fee0a = v13839;
    *(uint8_t*)0x7fff001fee09 = v13840;
    *(uint8_t*)0x7fff001fee07 = v19228;
    *(uint8_t*)0x7fff001fee06 = v19229;
    *(uint8_t*)0x7fff001fee05 = v19230;
    *(uint8_t*)0x7fff001fee04 = v19231;
    *(uint8_t*)0x7fff001fee03 = v19232;
    *(uint8_t*)0x7fff001fee02 = v19233;
    *(uint8_t*)0x7fff001fee01 = v19234;
    *(uint128_t*)0x7fff001fee00 = v20103;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint128_t*)0x7fff001fee40 = 0x16;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xef;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x7fff001feff80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x3d;
    *(uint128_t*)0x7fff001fee70 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t693;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v19361;
    *(uint8_t*)0x7fff001fee9e = v19362;
    *(uint8_t*)0x7fff001fee9d = v19363;
    *(uint8_t*)0x7fff001fee9c = v19364;
    *(uint8_t*)0x7fff001fee9b = v19365;
    *(uint8_t*)0x7fff001fee9a = v19366;
    *(uint8_t*)0x7fff001fee99 = v19367;
    *(uint8_t*)0x7fff001fee97 = v14081;
    *(uint8_t*)0x7fff001fee96 = v14082;
    *(uint8_t*)0x7fff001fee95 = v14083;
    *(uint8_t*)0x7fff001fee94 = v14084;
    *(uint8_t*)0x7fff001fee93 = v14085;
    *(uint8_t*)0x7fff001fee92 = v14086;
    *(uint8_t*)0x7fff001fee91 = v14087;
    *(uint128_t*)0x7fff001fee90 = v20446;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t694;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v14122;
    *(uint8_t*)0x7fff001feeae = v14123;
    *(uint8_t*)0x7fff001feead = v14124;
    *(uint8_t*)0x7fff001feeac = v14125;
    *(uint8_t*)0x7fff001feeab = v14126;
    *(uint8_t*)0x7fff001feeaa = v14127;
    *(uint8_t*)0x7fff001feea9 = v14128;
    *(uint8_t*)0x7fff001feea7 = v19496;
    *(uint8_t*)0x7fff001feea6 = v19497;
    *(uint8_t*)0x7fff001feea5 = v19498;
    *(uint8_t*)0x7fff001feea4 = v19499;
    *(uint8_t*)0x7fff001feea3 = v19500;
    *(uint8_t*)0x7fff001feea2 = v19501;
    *(uint8_t*)0x7fff001feea1 = v19502;
    *(uint128_t*)0x7fff001feea0 = v20485;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t695;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v14185;
    *(uint8_t*)0x7fff001feede = v14186;
    *(uint8_t*)0x7fff001feedd = v14187;
    *(uint8_t*)0x7fff001feedc = v14188;
    *(uint8_t*)0x7fff001feedb = v14189;
    *(uint8_t*)0x7fff001feeda = v14190;
    *(uint8_t*)0x7fff001feed9 = v14191;
    *(uint8_t*)0x7fff001feed7 = v14174;
    *(uint8_t*)0x7fff001feed6 = v14175;
    *(uint8_t*)0x7fff001feed5 = v14176;
    *(uint8_t*)0x7fff001feed4 = v14177;
    *(uint8_t*)0x7fff001feed3 = v14178;
    *(uint8_t*)0x7fff001feed2 = v14179;
    *(uint8_t*)0x7fff001feed1 = v14180;
    *(uint128_t*)0x7fff001feed0 = v20600;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t696;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v19593;
    *(uint8_t*)0x7fff001fef0e = v19594;
    *(uint8_t*)0x7fff001fef0d = v19595;
    *(uint8_t*)0x7fff001fef0c = v19596;
    *(uint8_t*)0x7fff001fef0b = v19597;
    *(uint8_t*)0x7fff001fef0a = v19598;
    *(uint8_t*)0x7fff001fef09 = v19599;
    *(uint8_t*)0x7fff001fef07 = v19558;
    *(uint8_t*)0x7fff001fef06 = v19559;
    *(uint8_t*)0x7fff001fef05 = v19560;
    *(uint8_t*)0x7fff001fef04 = v19561;
    *(uint8_t*)0x7fff001fef03 = v19562;
    *(uint8_t*)0x7fff001fef02 = v19563;
    *(uint8_t*)0x7fff001fef01 = v19564;
    *(uint128_t*)0x7fff001fef00 = v20715;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0xffffffffffffff780000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14299fa37: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xf7;
    *(uint8_t*)0x7fff001fedb6 = 0x8e;
    *(uint8_t*)0x7fff001fedb5 = 0x83;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x19;
    *(uint8_t*)0x7fff001fedb2 = 0x31;
    *(uint8_t*)0x7fff001fedb1 = 0xa9;
    *(uint64_t*)0x7fff001fedb0 = v20929;

    // 0x14299fa48: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fef4f = 0xe0;
    *(uint8_t*)0x7fff001fef4e = 0x14;
    *(uint8_t*)0x7fff001fef4d = 0x30;
    *(uint8_t*)0x7fff001fef4c = 0xae;
    *(uint8_t*)0x7fff001fef4b = 0x5f;
    *(uint8_t*)0x7fff001fef4a = 0x4b;
    *(uint8_t*)0x7fff001fef49 = 0x6f;
    *(uint64_t*)0x7fff001fef48 = v20950;

    // 0x142bf575e: push rbp
    *(uint8_t*)0x7fff001feda7 = t697;
    *(uint8_t*)0x7fff001feda6 = t698;
    *(uint8_t*)0x7fff001feda5 = t699;
    *(uint8_t*)0x7fff001feda4 = t700;
    *(uint8_t*)0x7fff001feda3 = t701;
    *(uint8_t*)0x7fff001feda2 = t702;
    *(uint8_t*)0x7fff001feda1 = t703;
    *(uint64_t*)0x7fff001feda0 = v19875;

    // 0x142bf5771: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v21011;

    // 0x142bf5823: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21106;

    // 0x142bf585a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fed7f = 0x14;
    *(uint8_t*)0x7fff001fed7e = 0x1;
    *(uint8_t*)0x7fff001fed7d = 0x4e;
    *(uint8_t*)0x7fff001fed7c = 0xf8;
    *(uint8_t*)0x7fff001fed7b = 0xe6;
    *(uint8_t*)0x7fff001fed7a = 0xcc;
    *(uint8_t*)0x7fff001fed79 = 0x4c;
    *(uint64_t*)0x7fff001fed78 = v21162;

    // 0x142bf58ad: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf58ba: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v21364;

    // 0x142bf58cc: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x21ff774e943fcd1b;

    // 0x142bf58cf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fed9f = 0x0;

    // 0x142bf58e0: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x21ff774e943fcd1c;

    // 0x142bf58fd: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v21024;

    // 0x142bf5912: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fecf7 = 0xf7;
    *(uint8_t*)0x7fff001fecf6 = 0x8e;
    *(uint8_t*)0x7fff001fecf5 = 0x83;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x19;
    *(uint8_t*)0x7fff001fecf2 = 0x31;
    *(uint8_t*)0x7fff001fecf1 = 0xa9;
    *(uint64_t*)0x7fff001fecf0 = v21488;

    // 0x142bf591e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v21501;

    // 0x142bf5927: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed0f = t704;
    *(uint8_t*)0x7fff001fed0e = t705;
    *(uint8_t*)0x7fff001fed0d = t706;
    *(uint8_t*)0x7fff001fed0c = t707;
    *(uint8_t*)0x7fff001fed0b = t708;
    *(uint8_t*)0x7fff001fed0a = t709;
    *(uint8_t*)0x7fff001fed09 = t710;
    *(uint64_t*)0x7fff001fed08 = v21514;

    // 0x142bf5933: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fece7 = t711;
    *(uint8_t*)0x7fff001fece6 = t712;
    *(uint8_t*)0x7fff001fece5 = t713;
    *(uint8_t*)0x7fff001fece4 = t714;
    *(uint8_t*)0x7fff001fece3 = t715;
    *(uint8_t*)0x7fff001fece2 = t716;
    *(uint8_t*)0x7fff001fece1 = t717;
    *(uint64_t*)0x7fff001fece0 = v21527;

    // 0x142bf5942: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v21540;

    // 0x142bf5956: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v21555;

    // 0x142bf5965: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fed5f = t718;
    *(uint8_t*)0x7fff001fed5e = t719;
    *(uint8_t*)0x7fff001fed5d = t720;
    *(uint8_t*)0x7fff001fed5c = t721;
    *(uint8_t*)0x7fff001fed5b = t722;
    *(uint8_t*)0x7fff001fed5a = t723;
    *(uint8_t*)0x7fff001fed59 = t724;
    *(uint64_t*)0x7fff001fed58 = v21568;

    // 0x142bf5971: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v21581;

    // 0x142bf5980: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fec9f = t725;
    *(uint8_t*)0x7fff001fec9e = t726;
    *(uint8_t*)0x7fff001fec9d = t727;
    *(uint8_t*)0x7fff001fec9c = t728;
    *(uint8_t*)0x7fff001fec9b = t729;
    *(uint8_t*)0x7fff001fec9a = t730;
    *(uint8_t*)0x7fff001fec99 = t731;
    *(uint64_t*)0x7fff001fec98 = v21594;

    // 0x142bf598f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v21607;

    // 0x142bf59a0: mov eax, dword ptr [rcx + rax]
    *(bytes<0>*)<sym> = t732;

    // 0x142bf59a3: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fecaf = t733;
    *(uint8_t*)0x7fff001fecae = t734;
    *(uint8_t*)0x7fff001fecad = t735;
    *(uint8_t*)0x7fff001fecac = t736;
    *(uint8_t*)0x7fff001fecab = t401;
    *(uint8_t*)0x7fff001fecaa = t402;
    *(uint8_t*)0x7fff001feca9 = t403;
    *(uint64_t*)0x7fff001feca8 = v21623;

    // 0x142bf59ba: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xef;
    *(uint64_t*)0x7fff001fed00 = v21553;

    // 0x142bf59d8: mov qword ptr [rcx + r15], r8
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v21447;

    // 0x142bf59fd: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001fefef = t711;
    *(uint8_t*)0x7fff001fefee = t712;
    *(uint8_t*)0x7fff001fefed = t713;
    *(uint8_t*)0x7fff001fefec = t714;
    *(uint8_t*)0x7fff001fefeb = t715;
    *(uint8_t*)0x7fff001fefea = t716;
    *(uint8_t*)0x7fff001fefe9 = t717;
    *(uint64_t*)0x7fff001fefe8 = v21527;

    // 0x142bf5a22: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v21540;

    // 0x142bf5a47: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001fefdf = t725;
    *(uint8_t*)0x7fff001fefde = t726;
    *(uint8_t*)0x7fff001fefdd = t727;
    *(uint8_t*)0x7fff001fefdc = t728;
    *(uint8_t*)0x7fff001fefdb = t729;
    *(uint8_t*)0x7fff001fefda = t730;
    *(uint8_t*)0x7fff001fefd9 = t731;
    *(uint64_t*)0x7fff001fefd8 = v21594;

    // 0x142bf5a6c: mov qword ptr [rcx + r15], rdx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v21581;

    // 0x142bf5aba: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fed77 = 0xe0;
    *(uint8_t*)0x7fff001fed76 = 0x14;
    *(uint8_t*)0x7fff001fed75 = 0x30;
    *(uint8_t*)0x7fff001fed74 = 0xae;
    *(uint8_t*)0x7fff001fed73 = 0x5f;
    *(uint8_t*)0x7fff001fed72 = 0x4b;
    *(uint8_t*)0x7fff001fed71 = 0x6f;
    *(uint64_t*)0x7fff001fed70 = v21417;

    // 0x142bf5add: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xe;
    *(uint8_t*)0x7fff001fefca = 0xac;
    *(uint8_t*)0x7fff001fefc9 = 0xfe;
    *(uint64_t*)0x7fff001fefc8 = v21945;

    // 0x142bf5b0b: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v21419;

    // 0x142bf5b0f: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v21913;

    // 0x142bf5b1f: mov ecx, edx
    *(bytes<0>*)<sym> = t737;

    // 0x142bf5b21: and ecx, r14d
    *(bytes<0>*)<sym> = t738;

    // 0x142bf5b24: lea eax, [r9 + 0x10]
    *(bytes<0>*)<sym> = t739;

    // 0x142bf5b28: and eax, r14d
    *(bytes<0>*)<sym> = t740;

    // 0x142bf5b32: mov edx, esi
    *(bytes<0>*)<sym> = t741;

    // 0x142bf5b34: and edx, r14d
    *(bytes<0>*)<sym> = t742;

    // 0x142bf5b3d: cmp eax, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x142bf5b3f: mov ecx, esi
    *(bytes<0>*)<sym> = t741;

    // 0x142bf5b41: adc ecx, 0
    *(bytes<0>*)<sym> = t744;

    // 0x142bf5b4e: and r14d, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x142bf5b58: cmp r14d, edx
    *(bytes<0>*)<sym> = t746;

    // 0x142bf5b5b: mov edx, r9d
    *(bytes<0>*)<sym> = t747;

    // 0x142bf5b5e: adc edx, 0
    *(bytes<0>*)<sym> = t748;

    // 0x142bf5bee: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x7f;
    *(uint8_t*)0x7fff001fec34 = 0xff;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x1f;
    *(uint8_t*)0x7fff001fec31 = 0xed;
    *(uint64_t*)0x7fff001fec30 = v20906;

    // 0x142bf5c19: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001fed17 = t749;
    *(uint8_t*)0x7fff001fed16 = t750;
    *(uint8_t*)0x7fff001fed15 = t751;
    *(uint8_t*)0x7fff001fed14 = t752;
    *(uint8_t*)0x7fff001fed13 = t753;
    *(uint8_t*)0x7fff001fed12 = t754;
    *(uint8_t*)0x7fff001fed11 = t755;
    *(uint64_t*)0x7fff001fed10 = v22244;

    // 0x142bf5c54: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fecff = t756;
    *(uint8_t*)0x7fff001fecfe = t757;
    *(uint8_t*)0x7fff001fecfd = t758;
    *(uint8_t*)0x7fff001fecfc = t759;
    *(uint8_t*)0x7fff001fecfb = t760;
    *(uint8_t*)0x7fff001fecfa = t761;
    *(uint8_t*)0x7fff001fecf9 = t762;
    *(uint64_t*)0x7fff001fecf8 = v22183;

    // 0x142bf5c87: cmp r13, rcx
    *(bytes<0>*)<sym> = t763;

    // 0x142bf5c92: and ecx, r14d
    *(bytes<0>*)<sym> = t764;

    // 0x142bf5c95: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fed8f = t765;
    *(uint8_t*)0x7fff001fed8e = t766;
    *(uint8_t*)0x7fff001fed8d = t767;
    *(uint8_t*)0x7fff001fed8c = t768;
    *(uint8_t*)0x7fff001fed8b = t769;
    *(uint8_t*)0x7fff001fed8a = t770;
    *(uint8_t*)0x7fff001fed89 = t771;
    *(uint64_t*)0x7fff001fed88 = v22526;

    // 0x142bf5cb0: mov r14d, edi
    *(bytes<0>*)<sym> = t772;

    // 0x142bf5cb3: and r14d, edx
    *(bytes<0>*)<sym> = t773;

    // 0x142bf5cb6: lea eax, [rdi + 0x18]
    *(bytes<0>*)<sym> = t774;

    // 0x142bf5cb9: and eax, edx
    *(bytes<0>*)<sym> = t775;

    // 0x142bf5cc2: mov r12d, r15d
    *(bytes<0>*)<sym> = t776;

    // 0x142bf5cc5: and r12d, edx
    *(bytes<0>*)<sym> = t777;

    // 0x142bf5cc8: cmp eax, r14d
    *(bytes<0>*)<sym> = t778;

    // 0x142bf5ccb: adc r15d, 0
    *(bytes<0>*)<sym> = t779;

    // 0x142bf5ccf: and edx, r15d
    *(bytes<0>*)<sym> = t780;

    // 0x142bf5ce0: cmp edx, r12d
    *(bytes<0>*)<sym> = t781;

    // 0x142bf5cf4: movzx eax, r14b
    *(bytes<0>*)<sym> = t782;
    *(bytes<0>*)<sym> = t783;

    // 0x142bf5d14: lea edi, [r8 + 0x18]
    *(bytes<0>*)<sym> = t784;

    // 0x142bf5d1d: and edi, eax
    *(bytes<0>*)<sym> = t785;

    // 0x142bf5d22: cmp edi, 0x18
    *(bytes<0>*)<sym> = t786;

    // 0x142bf5d29: add esi, r14d
    *(bytes<0>*)<sym> = t787;

    // 0x142bf5d39: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t788;

    // 0x142bf5d43: and r15d, r14d
    *(bytes<0>*)<sym> = t789;

    // 0x142bf5d46: add r15d, r9d
    *(bytes<0>*)<sym> = t790;

    // 0x142bf5dd0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001feca7 = 0x56;
    *(uint8_t*)0x7fff001feca6 = 0x4;
    *(uint8_t*)0x7fff001feca5 = 0x2;
    *(uint8_t*)0x7fff001feca4 = 0x47;
    *(uint8_t*)0x7fff001feca3 = 0xa8;
    *(uint8_t*)0x7fff001feca2 = 0x85;
    *(uint8_t*)0x7fff001feca1 = 0xf1;
    *(uint64_t*)0x7fff001feca0 = v22834;

    // 0x142bf5e06: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fed1f = 0xef;
    *(uint8_t*)0x7fff001fed1e = 0xf6;
    *(uint8_t*)0x7fff001fed1d = 0xe;
    *(uint8_t*)0x7fff001fed1c = 0x9a;
    *(uint8_t*)0x7fff001fed1b = 0x2e;
    *(uint8_t*)0x7fff001fed1a = 0x46;
    *(uint8_t*)0x7fff001fed19 = 0xb9;
    *(uint64_t*)0x7fff001fed18 = v22934;

    // 0x142bf5e66: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x87c53aa26be8ffe3;

    // 0x142bf5e99: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23188;

    // 0x142bf5f5f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142bf5f6e: mov dword ptr [rbp - 0x80], esi
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint32_t*)0x7fff001fed20 = 0x1;

    // 0x142bf5f71: mov ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t791;

    // 0x142bf5fe2: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fed2f = t792;
    *(uint8_t*)0x7fff001fed2e = t793;
    *(uint8_t*)0x7fff001fed2d = t794;
    *(uint8_t*)0x7fff001fed2c = t795;
    *(uint8_t*)0x7fff001fed2b = t722;
    *(uint8_t*)0x7fff001fed2a = t723;
    *(uint8_t*)0x7fff001fed29 = t724;
    *(uint64_t*)0x7fff001fed28 = v23460;

    // 0x142bf6026: or r13d, esi
    *(bytes<0>*)<sym> = t796;

    // 0x142bf606c: cmp r12, rax
    *(bytes<0>*)<sym> = t797;

    // 0x142bf6077: and eax, r15d
    *(bytes<0>*)<sym> = t798;

    // 0x142bf607a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fed57 = t799;
    *(uint8_t*)0x7fff001fed56 = t800;
    *(uint8_t*)0x7fff001fed55 = t801;
    *(uint8_t*)0x7fff001fed54 = t802;
    *(uint8_t*)0x7fff001fed53 = t803;
    *(uint8_t*)0x7fff001fed52 = t804;
    *(uint8_t*)0x7fff001fed51 = t805;
    *(uint64_t*)0x7fff001fed50 = v23755;

    // 0x142bf607e: or r13d, eax
    *(bytes<0>*)<sym> = t806;

    // 0x142bf6108: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0xa8;
    *(uint8_t*)0x7fff001fecb2 = 0x85;
    *(uint8_t*)0x7fff001fecb1 = 0xf1;
    *(uint64_t*)0x7fff001fecb0 = v23820;
```
