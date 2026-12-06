# Devirtualized pseudocode — chain driver_1404542c0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404542c0` |
| seed | `0xc357ddb0724b0da9` |
| insns_emulated | `4000` |
| expected_insns | `2316` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6f94ed83b95b5e3c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2215 |
| raw mem_writes | 5167 |
| stmts after lifting | 4328 |
| constant-only writes before fold | 2525 |
| constant-only writes after fold  | 2525 |
| byte-stores coalesced | 208 |
| stmts killed by DCE | 1863 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.09 |

## Final register state (meta.final_regs)

```
   rax = 0x6f94ed83b95b51fe
   rcx = 0x0
   rdx = 0x0
   r12 = 0xffffffffffff
   r13 = 0xf4564d1da27e4ac2
   rsp = 0x7fff001fef58
   rip = 0x6f94ed83b95b5e3e
```

## CSE common sub-expressions

```
    t1 = (v3279 + v3258)
    t2 = (v3258 + v2049)
    t3 = (v6416 * v6442)
    t4 = (v6462 * v6442)
    t5 = (v6468 - v6458)
    t6 = (v6448 - v6458)
    t7 = (v6512 - v6508)
    t8 = (v6528 - v6458)
    t9 = (v6536 - v6508)
   t10 = (v6568 + v6508)
   t11 = (v6560 - v6586)
   t12 = (v6520 - v6586)
   t13 = (v6576 + v6586)
   t14 = zext<?>(v6926)
   t15 = zext<?>(v6929)
   t16 = zext<?>(v6937)
   t17 = zext<?>(v6948)
   t18 = zext<?>(v6953)
   t19 = zext<?>(v6961)
   t20 = zext<?>(v6970)
   t21 = zext<?>(v6973)
   t22 = zext<?>(v6982)
   t23 = (v6992 >> 0x1c)
   t24 = (v7001 >> 0x1b)
   t25 = zext<?>(v7010)
   t26 = concat(0x0, ((v7027 == 1) ? 0x1 : 0x0))
   t27 = concat(0x0, (((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v7052)
   t29 = zext<?>(v7063)
   t30 = zext<?>(v7068)
   t31 = zext<?>(v7077)
   t32 = (v7078 << 0x1c)
   t33 = (v6983 | v7088)
   t34 = zext<?>(v7102)
   t35 = zext<?>(v7110)
   t36 = (v7118 >> 0x38)
   t37 = (v6924 >> 0x37)
   t38 = concat(extract<63:8>(v7127), (extract<7:0>(v7127) & 0x1d))
   t39 = concat(0xc451c, ((v7160 == 1) ? 0x1 : 0x0))
   t40 = concat(extract<63:8>(v7053), ((v7173 == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, (((v7027 == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0)))
   t42 = concat(0x0, ((((v7027 == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0)) | ((v7160 == 1) ? 0x1 : 0x0)))
   t43 = concat(extract<63:8>(v7053), (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v7201)
   t45 = zext<?>(v7210)
   t46 = concat(extract<63:8>(v7103), ((v7224 == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, ((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7224 == 1) ? 0x1 : 0x0)))
   t48 = concat(0x0, (((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7224 == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, ((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7224 == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x1d)))
   t50 = concat(0x0, (zext<16>(((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7224 == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x1d))) * 0xff))
   t51 = concat(0x0, (((((v7027 == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0)) | ((v7160 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7120)))
   t52 = concat(0x0, ((((((v7027 == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0)) | ((v7160 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7120)) + extract<7:0>((zext<16>(((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7224 == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x1d))) * 0xff))))
   t53 = concat(0x0, (((((((v7027 == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0)) | ((v7160 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7120)) + extract<7:0>((zext<16>(((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7224 == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x1d))) * 0xff))) + 0xe))
   t54 = zext<?>(v7279)
   t55 = (v7280 << 0x38)
   t56 = (v7095 & v7289)
   t57 = (v7291 | v7282)
   t58 = (v7339 - v7298)
   t59 = (v7349 + v7298)
   t60 = zext<?>(v7363)
   t61 = zext<?>(v7368)
   t62 = zext<?>(v7376)
   t63 = zext<?>(v7379)
   t64 = (v7387 >> 0x1c)
   t65 = zext<?>(v7398)
   t66 = zext<?>(v7401)
   t67 = zext<?>(v7417)
   t68 = zext<?>(v7426)
   t69 = (v7418 << 0x1c)
   t70 = (v7380 | v7434)
   t71 = (v7389 >> 0x38)
   t72 = concat(extract<63:8>(v7448), (extract<7:0>(v7448) + zext<?>(v7457)))
   t73 = (v7441 & v7289)
   t74 = zext<?>(v7540)
   t75 = (v7541 << 0x38)
   t76 = (v7532 | v7585)
   t77 = (v7679 - v7592)
   t78 = (v7691 + v7683)
   t79 = (v7701 + v7592)
   t80 = (v7833 - v7705)
   t81 = (v7887 + v7837)
   t82 = (v7985 * v7987)
   t83 = (v7987 - v7705)
   t84 = (v7993 - v7981)
   t85 = (v7975 - v7705)
   t86 = (v8017 - v7981)
   t87 = (v8041 + v8033)
   t88 = (v7705 + v7981)
   t89 = (v8057 + v8059)
   t90 = (v8001 - v8059)
   t91 = (v7989 - v7705)
   t92 = (v8077 - v7981)
   t93 = (v8093 - v8053)
   t94 = (v8061 + v8111)
   t95 = (v8101 - v8111)
   t96 = -(v8168)
   t97 = (v8240 - v8223)
   t98 = (v8250 + v8254)
   t99 = (v8281 - v8223)
  t100 = (v8291 + v8254)
  t101 = (v9523 * v9000)
  t102 = (v9525 + v8899)
  t103 = (v9705 & v9690)
  t104 = (v9677 + v9000)
  t105 = (v9714 & v9690)
  t106 = (v9692 >> 0x26)
  t107 = zext<?>(v9745)
  t108 = (v9746 << 0x26)
  t109 = (v9754 | v9716)
  t110 = (v10071 - v9761)
  t111 = (v12484 & v12486)
  t112 = (v12488 + v12488)
  t113 = (v12482 + v12486)
  t114 = (v12503 - v12495)
  t115 = (v12515 >> 0x25)
  t116 = (v12526 >> 0x25)
  t117 = zext<?>(v12535)
  t118 = (v12553 * v12549)
  t119 = (v12559 & v12561)
  t120 = (v12505 & v12561)
  t121 = (v12517 >> 0x26)
  t122 = (v12584 >> 0x26)
  t123 = zext<?>(v12601)
  t124 = (v12507 & v12561)
  t125 = zext<?>(v12625)
  t126 = (v12634 * v12549)
  t127 = (v12626 << 0x26)
  t128 = (v12640 + v12610)
  t129 = (v12655 - v12547)
  t130 = (v12555 + v12547)
  t131 = (v12647 + v12657)
  t132 = (v12703 - v12739)
  t133 = (v12711 + v12739)
  t134 = (v12751 + v12792)
  t135 = (v12819 * v12815)
  t136 = (v12855 * v12847)
  t137 = (v12857 + v12821)
  t138 = (v12869 * v12847)
  t139 = (v12875 * v12851)
  t140 = (v12851 * v12853)
  t141 = (v12877 + v12871)
  t142 = (v12881 + v12871)
  t143 = (v12861 + v12972)
  t144 = (v12956 - v12972)
  t145 = (v12962 - v12972)
  t146 = (v12976 + v13000)
  t147 = (v12992 - v13000)
  t148 = (v13192 - v13194)
  t149 = (v13245 - v13247)
  t150 = (v13257 + v13247)
  t151 = (v13282 + v13194)
  t152 = (v13311 * v13307)
  t153 = (v13341 * v13333)
  t154 = (v13343 + v13313)
  t155 = (v13355 * v13333)
  t156 = (v13361 * v13337)
  t157 = (v13363 * v13339)
  t158 = (v13365 + v13357)
  t159 = (v13373 + v13357)
  t160 = (v13409 + v13394)
  t161 = (v13419 + v13409)
  t162 = (v13347 + v13433)
  t163 = (v13417 - v13433)
  t164 = (v13423 - v13433)
  t165 = (v13437 + v13461)
  t166 = (v13453 - v13461)
  t167 = zext<?>(v13495)
  t168 = (v13500 - v13329)
  t169 = (v13516 + v13329)
  t170 = -(v13520)
  t171 = (v13546 + v13528)
  t172 = (v13560 * v13562)
  t173 = (v13592 * v13574)
  t174 = (v13580 + v13616)
  t175 = (v13608 - v13616)
  t176 = (v13638 + v13622)
  t177 = (v13661 - v13663)
  t178 = (v13673 + v13663)
  t179 = (v13696 - v13698)
  t180 = (v13708 + v13698)
  t181 = (v13731 - v13733)
  t182 = (v13743 + v13733)
  t183 = (v13776 * v13770)
  t184 = (v13784 * v13770)
  t185 = (v13774 * v13768)
  t186 = (v13790 + v13786)
  t187 = (v13810 * v13768)
  t188 = (v13816 + v13812)
  t189 = (v13836 & v13832)
  t190 = (v13838 + v13838)
  t191 = (v13832 + v13834)
  t192 = (v13853 - v13845)
  t193 = (v13873 & v13871)
  t194 = (v13861 & v13871)
  t195 = (v13863 & v13871)
  t196 = (v13768 * v13896)
  t197 = (v13906 >> 0x22)
  t198 = (v13834 >> 0x21)
  t199 = zext<?>(v13922)
  t200 = concat(0x0, (((~(v13941) & ~(v13945)) == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v13949)
  t202 = zext<?>(v14119)
  t203 = zext<?>(v14128)
  t204 = zext<?>(v14137)
  t205 = (v14138 << 0x22)
  t206 = (v14146 | v13889)
  t207 = (v13794 + v14153)
  t208 = (v14153 * v14162)
  t209 = (v14164 + v13794)
  t210 = (v13778 + v13898)
  t211 = (v14184 - v13902)
  t212 = (v14192 - v13902)
  t213 = (v14200 + v13902)
  t214 = (v14216 - v14234)
  t215 = (v14224 + v14234)
  t216 = (v14741 * v14871)
  t217 = (v14877 >> 0x20)
  t218 = (v14886 >> 0x3c)
  t219 = (v14879 >> (zext<64>(extract<7:0>(v14888)) & 0x3f))
  t220 = (v14895 ^ v14873)
  t221 = (v14902 * v14871)
  t222 = (v14909 ^ v14867)
  t223 = (v14922 * v14913)
  t224 = (v14928 ^ v14924)
  t225 = (v14953 * v14913)
  t226 = -(v14955)
  t227 = (v14971 * v14913)
  t228 = -(v14973)
  t229 = (v14989 * v14913)
  t230 = (v14995 ^ v14867)
  t231 = (v14997 ^ v14991)
  t232 = (v14949 * v14913)
  t233 = (v15031 - v15027)
  t234 = extract<63:56>(v2048)
  t235 = extract<55:48>(v2048)
  t236 = extract<47:40>(v2048)
  t237 = extract<39:32>(v2048)
  t238 = extract<31:24>(v2048)
  t239 = extract<23:16>(v2048)
  t240 = extract<15:8>(v2048)
  t241 = extract<63:56>(v2050)
  t242 = extract<55:48>(v2050)
  t243 = extract<47:40>(v2050)
  t244 = extract<39:32>(v2050)
  t245 = extract<31:24>(v2050)
  t246 = extract<23:16>(v2050)
  t247 = extract<15:8>(v2050)
  t248 = extract<63:56>(v2054)
  t249 = extract<55:48>(v2054)
  t250 = extract<47:40>(v2054)
  t251 = extract<39:32>(v2054)
  t252 = extract<31:24>(v2054)
  t253 = extract<23:16>(v2054)
  t254 = extract<15:8>(v2054)
  t255 = extract<63:56>(v2058)
  t256 = extract<55:48>(v2058)
  t257 = extract<47:40>(v2058)
  t258 = extract<39:32>(v2058)
  t259 = extract<31:24>(v2058)
  t260 = extract<23:16>(v2058)
  t261 = extract<15:8>(v2058)
  t262 = extract<63:56>(v2056)
  t263 = extract<55:48>(v2056)
  t264 = extract<47:40>(v2056)
  t265 = extract<39:32>(v2056)
  t266 = extract<31:24>(v2056)
  t267 = extract<23:16>(v2056)
  t268 = extract<15:8>(v2056)
  t269 = extract<63:56>(v2051)
  t270 = extract<55:48>(v2051)
  t271 = extract<47:40>(v2051)
  t272 = extract<39:32>(v2051)
  t273 = extract<31:24>(v2051)
  t274 = extract<23:16>(v2051)
  t275 = extract<15:8>(v2051)
  t276 = extract<63:56>(v2053)
  t277 = extract<55:48>(v2053)
  t278 = extract<47:40>(v2053)
  t279 = extract<39:32>(v2053)
  t280 = extract<31:24>(v2053)
  t281 = extract<23:16>(v2053)
  t282 = extract<15:8>(v2053)
  t283 = extract<63:56>(v2055)
  t284 = extract<55:48>(v2055)
  t285 = extract<47:40>(v2055)
  t286 = extract<39:32>(v2055)
  t287 = extract<31:24>(v2055)
  t288 = extract<23:16>(v2055)
  t289 = extract<15:8>(v2055)
  t290 = extract<63:56>(v2057)
  t291 = extract<55:48>(v2057)
  t292 = extract<47:40>(v2057)
  t293 = extract<39:32>(v2057)
  t294 = extract<31:24>(v2057)
  t295 = extract<23:16>(v2057)
  t296 = extract<15:8>(v2057)
  t297 = extract<63:56>(v2403)
  t298 = extract<55:48>(v2403)
  t299 = extract<47:40>(v2403)
  t300 = extract<39:32>(v2403)
  t301 = extract<31:24>(v2403)
  t302 = extract<23:16>(v2403)
  t303 = extract<15:8>(v2403)
  t304 = extract<63:56>(v2059)
  t305 = extract<55:48>(v2059)
  t306 = extract<47:40>(v2059)
  t307 = extract<39:32>(v2059)
  t308 = extract<31:24>(v2059)
  t309 = extract<23:16>(v2059)
  t310 = extract<15:8>(v2059)
  t311 = extract<63:56>(v2049)
  t312 = extract<55:48>(v2049)
  t313 = extract<47:40>(v2049)
  t314 = extract<39:32>(v2049)
  t315 = extract<31:24>(v2049)
  t316 = extract<23:16>(v2049)
  t317 = extract<15:8>(v2049)
  t318 = extract<63:56>(v3281)
  t319 = extract<55:48>(v3281)
  t320 = extract<47:40>(v3281)
  t321 = extract<39:32>(v3281)
  t322 = extract<31:24>(v3281)
  t323 = extract<23:16>(v3281)
  t324 = extract<15:8>(v3281)
  t325 = extract<63:56>(v3300)
  t326 = extract<55:48>(v3300)
  t327 = extract<47:40>(v3300)
  t328 = extract<39:32>(v3300)
  t329 = extract<31:24>(v3300)
  t330 = extract<23:16>(v3300)
  t331 = extract<15:8>(v3300)
  t332 = extract<63:56>(v3340)
  t333 = extract<55:48>(v3340)
  t334 = extract<47:40>(v3340)
  t335 = extract<39:32>(v3340)
  t336 = extract<31:24>(v3340)
  t337 = extract<23:16>(v3340)
  t338 = extract<15:8>(v3340)
  t339 = extract<63:56>(v3353)
  t340 = extract<55:48>(v3353)
  t341 = extract<47:40>(v3353)
  t342 = extract<39:32>(v3353)
  t343 = extract<31:24>(v3353)
  t344 = extract<23:16>(v3353)
  t345 = extract<15:8>(v3353)
  t346 = extract<63:56>(v3379)
  t347 = extract<55:48>(v3379)
  t348 = extract<47:40>(v3379)
  t349 = extract<39:32>(v3379)
  t350 = extract<31:24>(v3379)
  t351 = extract<23:16>(v3379)
  t352 = extract<15:8>(v3379)
  t353 = extract<63:56>(v3392)
  t354 = extract<55:48>(v3392)
  t355 = extract<47:40>(v3392)
  t356 = extract<39:32>(v3392)
  t357 = extract<31:24>(v3392)
  t358 = extract<23:16>(v3392)
  t359 = extract<15:8>(v3392)
  t360 = extract<63:56>(v3418)
  t361 = extract<55:48>(v3418)
  t362 = extract<47:40>(v3418)
  t363 = extract<39:32>(v3418)
  t364 = extract<31:24>(v3418)
  t365 = extract<23:16>(v3418)
  t366 = extract<15:8>(v3418)
  t367 = extract<63:56>(v3431)
  t368 = extract<55:48>(v3431)
  t369 = extract<47:40>(v3431)
  t370 = extract<39:32>(v3431)
  t371 = extract<31:24>(v3431)
  t372 = extract<23:16>(v3431)
  t373 = extract<15:8>(v3431)
  t374 = extract<63:56>(v3444)
  t375 = extract<55:48>(v3444)
  t376 = extract<47:40>(v3444)
  t377 = extract<39:32>(v3444)
  t378 = extract<31:24>(v3444)
  t379 = extract<23:16>(v3444)
  t380 = extract<15:8>(v3444)
  t381 = extract<31:0>(v6924)
  t382 = (v6926 & 0x731a0d6)
  t383 = (v6929 + v6929)
  t384 = extract<31:0>((v6924 + v6946))
  t385 = (v6948 & 0xfffffff)
  t386 = -(v6937)
  t387 = extract<31:0>((v6924 + v6962))
  t388 = (v6970 + 0xf31a0d6)
  t389 = (v6973 & 0xfffffff)
  t390 = (extract<31:0>(v7003) & 0x88a39dd)
  t391 = (v6953 - 0xf31a0d6)
  t392 = (v6982 - v6953)
  t393 = (extract<31:0>(v6994) + extract<31:0>(v7033))
  t394 = extract<31:0>((v7053 + v7061))
  t395 = (v7063 - v7010)
  t396 = (v7068 - extract<31:0>(v7050))
  t397 = (v7063 & 0xfffffff)
  t398 = (v7077 & 0xfffffff)
  t399 = (v7102 - 0xc451cee)
  t400 = (v7052 & 0xfffffff)
  t401 = (v7110 - v7102)
  t402 = (v7010 + extract<31:0>(v7050))
  t403 = -(v7201)
  t404 = (v7210 & 0xfffffff)
  t405 = (((((((v7027 == 1) ? 0x1 : 0x0) & ((v7173 == 1) ? 0x1 : 0x0)) | ((v7160 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7120)) + extract<7:0>((zext<16>(((((((~(v7044) & ~(v7048)) == 1) ? 0x1 : 0x0) & ((v7224 == 1) ? 0x1 : 0x0)) | (((~(v7193) & ~(v7197)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v7127) & 0x1d))) * 0xff))) + 0xe)
  t406 = zext<?>(v7278)
  t407 = extract<31:0>(v7361)
  t408 = (v7363 & 0xfffffff)
  t409 = extract<31:0>((0x23e + v7361))
  t410 = (v7376 & 0xfffffff)
  t411 = extract<31:0>(v7391)
  t412 = (v7398 & 0xfffffff)
  t413 = (v7379 - v7368)
  t414 = (extract<31:0>(v7391) + zext<?>(v7411))
  t415 = (0xfffffff & v7417)
  t416 = (v7426 - v7401)
  t417 = extract<63:56>(v6640)
  t418 = extract<55:48>(v6640)
  t419 = extract<47:40>(v6640)
  t420 = extract<39:32>(v6640)
  t421 = extract<31:24>(v6640)
  t422 = extract<23:16>(v6640)
  t423 = extract<15:8>(v6640)
  t424 = extract<63:56>(v6767)
  t425 = extract<55:48>(v6767)
  t426 = extract<47:40>(v6767)
  t427 = extract<39:32>(v6767)
  t428 = extract<31:24>(v6767)
  t429 = extract<23:16>(v6767)
  t430 = extract<15:8>(v6767)
  t431 = extract<63:56>(v7353)
  t432 = extract<55:48>(v7353)
  t433 = extract<47:40>(v7353)
  t434 = extract<39:32>(v7353)
  t435 = extract<31:24>(v7353)
  t436 = extract<23:16>(v7353)
  t437 = extract<15:8>(v7353)
  t438 = (extract<7:0>(v7448) + zext<?>(v7457))
  t439 = zext<?>(v7539)
  t440 = extract<63:56>(v8137)
  t441 = extract<55:48>(v8137)
  t442 = extract<47:40>(v8137)
  t443 = extract<39:32>(v8137)
  t444 = extract<31:24>(v8137)
  t445 = extract<23:16>(v8137)
  t446 = extract<15:8>(v8137)
  t447 = extract<63:56>(v8202)
  t448 = extract<55:48>(v8202)
  t449 = extract<47:40>(v8202)
  t450 = extract<39:32>(v8202)
  t451 = extract<31:24>(v8202)
  t452 = extract<23:16>(v8202)
  t453 = extract<15:8>(v8202)
  t454 = extract<63:56>(v8262)
  t455 = extract<55:48>(v8262)
  t456 = extract<47:40>(v8262)
  t457 = extract<39:32>(v8262)
  t458 = extract<31:24>(v8262)
  t459 = extract<23:16>(v8262)
  t460 = extract<15:8>(v8262)
  t461 = extract<63:56>(v8295)
  t462 = extract<55:48>(v8295)
  t463 = extract<47:40>(v8295)
  t464 = extract<39:32>(v8295)
  t465 = extract<31:24>(v8295)
  t466 = extract<23:16>(v8295)
  t467 = extract<15:8>(v8295)
  t468 = extract<63:56>(v8692)
  t469 = extract<55:48>(v8692)
  t470 = extract<47:40>(v8692)
  t471 = extract<39:32>(v8692)
  t472 = extract<31:24>(v8692)
  t473 = extract<23:16>(v8692)
  t474 = extract<15:8>(v8692)
  t475 = extract<63:56>(v8907)
  t476 = extract<55:48>(v8907)
  t477 = extract<47:40>(v8907)
  t478 = extract<39:32>(v8907)
  t479 = extract<31:24>(v8907)
  t480 = extract<23:16>(v8907)
  t481 = extract<15:8>(v8907)
  t482 = extract<63:56>(v8920)
  t483 = extract<55:48>(v8920)
  t484 = extract<47:40>(v8920)
  t485 = extract<39:32>(v8920)
  t486 = extract<31:24>(v8920)
  t487 = extract<23:16>(v8920)
  t488 = extract<15:8>(v8920)
  t489 = extract<63:56>(v8935)
  t490 = extract<55:48>(v8935)
  t491 = extract<47:40>(v8935)
  t492 = extract<39:32>(v8935)
  t493 = extract<31:24>(v8935)
  t494 = extract<23:16>(v8935)
  t495 = extract<15:8>(v8935)
  t496 = extract<63:56>(v8948)
  t497 = extract<55:48>(v8948)
  t498 = extract<47:40>(v8948)
  t499 = extract<39:32>(v8948)
  t500 = extract<31:24>(v8948)
  t501 = extract<23:16>(v8948)
  t502 = extract<15:8>(v8948)
  t503 = extract<63:56>(v8974)
  t504 = extract<55:48>(v8974)
  t505 = extract<47:40>(v8974)
  t506 = extract<39:32>(v8974)
  t507 = extract<31:24>(v8974)
  t508 = extract<23:16>(v8974)
  t509 = extract<15:8>(v8974)
  t510 = extract<63:56>(v9002)
  t511 = extract<55:48>(v9002)
  t512 = extract<47:40>(v9002)
  t513 = extract<39:32>(v9002)
  t514 = extract<31:24>(v9002)
  t515 = extract<23:16>(v9002)
  t516 = extract<15:8>(v9002)
  t517 = extract<63:56>(v9015)
  t518 = extract<55:48>(v9015)
  t519 = extract<47:40>(v9015)
  t520 = extract<39:32>(v9015)
  t521 = extract<31:24>(v9015)
  t522 = extract<23:16>(v9015)
  t523 = extract<15:8>(v9015)
  t524 = extract<63:56>(v9028)
  t525 = extract<55:48>(v9028)
  t526 = extract<47:40>(v9028)
  t527 = extract<39:32>(v9028)
  t528 = extract<31:24>(v9028)
  t529 = extract<23:16>(v9028)
  t530 = extract<15:8>(v9028)
  t531 = extract<63:56>(v9041)
  t532 = extract<55:48>(v9041)
  t533 = extract<47:40>(v9041)
  t534 = extract<39:32>(v9041)
  t535 = extract<31:24>(v9041)
  t536 = extract<23:16>(v9041)
  t537 = extract<15:8>(v9041)
  t538 = extract<63:56>(v9531)
  t539 = extract<55:48>(v9531)
  t540 = extract<47:40>(v9531)
  t541 = extract<39:32>(v9531)
  t542 = extract<31:24>(v9531)
  t543 = extract<23:16>(v9531)
  t544 = extract<15:8>(v9531)
  t545 = extract<63:56>(v9000)
  t546 = extract<55:48>(v9000)
  t547 = extract<47:40>(v9000)
  t548 = extract<39:32>(v9000)
  t549 = extract<31:24>(v9000)
  t550 = extract<23:16>(v9000)
  t551 = extract<15:8>(v9000)
  t552 = (v9716 - v9707)
  t553 = ((extract<31:0>(v9730) + 0x35e35c6) + zext<?>(v9739))
  t554 = (extract<31:0>(v12519) & extract<31:0>(v12528))
  t555 = (v12570 - v12563)
  t556 = ((extract<31:0>(v12586) + extract<31:0>(v12577)) + zext<?>(v12595))
  t557 = (v12570 - v12610)
  t558 = (v12601 - (v12535 + zext<?>(v12619)))
  t559 = extract<63:56>(v12796)
  t560 = extract<55:48>(v12796)
  t561 = extract<47:40>(v12796)
  t562 = extract<39:32>(v12796)
  t563 = extract<31:24>(v12796)
  t564 = extract<23:16>(v12796)
  t565 = extract<15:8>(v12796)
  t566 = extract<63:56>(v13261)
  t567 = extract<55:48>(v13261)
  t568 = extract<47:40>(v13261)
  t569 = extract<39:32>(v13261)
  t570 = extract<31:24>(v13261)
  t571 = extract<23:16>(v13261)
  t572 = extract<15:8>(v13261)
  t573 = extract<63:56>(v13286)
  t574 = extract<55:48>(v13286)
  t575 = extract<47:40>(v13286)
  t576 = extract<39:32>(v13286)
  t577 = extract<31:24>(v13286)
  t578 = extract<23:16>(v13286)
  t579 = extract<15:8>(v13286)
  t580 = extract<31:0>(v13493)
  t581 = extract<63:56>(v13642)
  t582 = extract<55:48>(v13642)
  t583 = extract<47:40>(v13642)
  t584 = extract<39:32>(v13642)
  t585 = extract<31:24>(v13642)
  t586 = extract<23:16>(v13642)
  t587 = extract<15:8>(v13642)
  t588 = extract<63:56>(v13677)
  t589 = extract<55:48>(v13677)
  t590 = extract<47:40>(v13677)
  t591 = extract<39:32>(v13677)
  t592 = extract<31:24>(v13677)
  t593 = extract<23:16>(v13677)
  t594 = extract<15:8>(v13677)
  t595 = extract<63:56>(v13712)
  t596 = extract<55:48>(v13712)
  t597 = extract<47:40>(v13712)
  t598 = extract<39:32>(v13712)
  t599 = extract<31:24>(v13712)
  t600 = extract<23:16>(v13712)
  t601 = extract<15:8>(v13712)
  t602 = extract<63:56>(v13747)
  t603 = extract<55:48>(v13747)
  t604 = extract<47:40>(v13747)
  t605 = extract<39:32>(v13747)
  t606 = extract<31:24>(v13747)
  t607 = extract<23:16>(v13747)
  t608 = extract<15:8>(v13747)
  t609 = (extract<31:0>(v13915) & 0x3d474a3a)
  t610 = (v13889 - v13882)
  t611 = (extract<31:0>(v13947) | v13922)
  t612 = (v13882 - v13875)
  t613 = extract<63:56>(v13980)
  t614 = extract<55:48>(v13980)
  t615 = extract<47:40>(v13980)
  t616 = extract<39:32>(v13980)
  t617 = extract<31:24>(v13980)
  t618 = extract<23:16>(v13980)
  t619 = extract<15:8>(v13980)
  t620 = extract<63:56>(v13024)
  t621 = extract<55:48>(v13024)
  t622 = extract<47:40>(v13024)
  t623 = extract<39:32>(v13024)
  t624 = extract<31:24>(v13024)
  t625 = extract<23:16>(v13024)
  t626 = extract<15:8>(v13024)
  t627 = extract<63:56>(v14017)
  t628 = extract<55:48>(v14017)
  t629 = extract<47:40>(v14017)
  t630 = extract<39:32>(v14017)
  t631 = extract<31:24>(v14017)
  t632 = extract<23:16>(v14017)
  t633 = extract<15:8>(v14017)
  t634 = extract<63:56>(v14030)
  t635 = extract<55:48>(v14030)
  t636 = extract<47:40>(v14030)
  t637 = extract<39:32>(v14030)
  t638 = extract<31:24>(v14030)
  t639 = extract<23:16>(v14030)
  t640 = extract<15:8>(v14030)
  t641 = extract<63:56>(v13485)
  t642 = extract<55:48>(v13485)
  t643 = extract<47:40>(v13485)
  t644 = extract<39:32>(v13485)
  t645 = extract<31:24>(v13485)
  t646 = extract<23:16>(v13485)
  t647 = extract<15:8>(v13485)
  t648 = extract<63:56>(v13550)
  t649 = extract<55:48>(v13550)
  t650 = extract<47:40>(v13550)
  t651 = extract<39:32>(v13550)
  t652 = extract<31:24>(v13550)
  t653 = extract<23:16>(v13550)
  t654 = extract<15:8>(v13550)
  t655 = extract<63:56>(v14065)
  t656 = extract<55:48>(v14065)
  t657 = extract<47:40>(v14065)
  t658 = extract<39:32>(v14065)
  t659 = extract<31:24>(v14065)
  t660 = extract<23:16>(v14065)
  t661 = extract<15:8>(v14065)
  t662 = extract<63:56>(v14078)
  t663 = extract<55:48>(v14078)
  t664 = extract<47:40>(v14078)
  t665 = extract<39:32>(v14078)
  t666 = extract<31:24>(v14078)
  t667 = extract<23:16>(v14078)
  t668 = extract<15:8>(v14078)
  t669 = extract<63:56>(v14091)
  t670 = extract<55:48>(v14091)
  t671 = extract<47:40>(v14091)
  t672 = extract<39:32>(v14091)
  t673 = extract<31:24>(v14091)
  t674 = extract<23:16>(v14091)
  t675 = extract<15:8>(v14091)
  t676 = extract<63:56>(v14104)
  t677 = extract<55:48>(v14104)
  t678 = extract<47:40>(v14104)
  t679 = extract<39:32>(v14104)
  t680 = extract<31:24>(v14104)
  t681 = extract<23:16>(v14104)
  t682 = extract<15:8>(v14104)
  t683 = (extract<31:0>(v13908) + zext<?>(v13959))
  t684 = (v14119 - v13949)
  t685 = (v14128 + 0x1ea3a51d)
  t686 = extract<63:56>(v14260)
  t687 = extract<55:48>(v14260)
  t688 = extract<47:40>(v14260)
  t689 = extract<39:32>(v14260)
  t690 = extract<31:24>(v14260)
  t691 = extract<23:16>(v14260)
  t692 = extract<15:8>(v14260)
  t693 = extract<63:56>(v14721)
  t694 = extract<55:48>(v14721)
  t695 = extract<47:40>(v14721)
  t696 = extract<39:32>(v14721)
  t697 = extract<31:24>(v14721)
  t698 = extract<23:16>(v14721)
  t699 = extract<15:8>(v14721)
  t700 = extract<63:56>(v14697)
  t701 = extract<55:48>(v14697)
  t702 = extract<47:40>(v14697)
  t703 = extract<39:32>(v14697)
  t704 = extract<31:24>(v14697)
  t705 = extract<23:16>(v14697)
  t706 = extract<15:8>(v14697)
  t707 = extract<63:56>(v14719)
  t708 = extract<55:48>(v14719)
  t709 = extract<47:40>(v14719)
  t710 = extract<39:32>(v14719)
  t711 = extract<31:24>(v14719)
  t712 = extract<23:16>(v14719)
  t713 = extract<15:8>(v14719)
  t714 = extract<63:56>(v14705)
  t715 = extract<55:48>(v14705)
  t716 = extract<47:40>(v14705)
  t717 = extract<39:32>(v14705)
  t718 = extract<31:24>(v14705)
  t719 = extract<23:16>(v14705)
  t720 = extract<15:8>(v14705)
  t721 = extract<63:56>(v14737)
  t722 = extract<55:48>(v14737)
  t723 = extract<47:40>(v14737)
  t724 = extract<39:32>(v14737)
  t725 = extract<31:24>(v14737)
  t726 = extract<23:16>(v14737)
  t727 = extract<15:8>(v14737)
  t728 = extract<63:56>(v14727)
  t729 = extract<55:48>(v14727)
  t730 = extract<47:40>(v14727)
  t731 = extract<39:32>(v14727)
  t732 = extract<31:24>(v14727)
  t733 = extract<23:16>(v14727)
  t734 = extract<15:8>(v14727)
  t735 = extract<63:56>(v14735)
  t736 = extract<55:48>(v14735)
  t737 = extract<47:40>(v14735)
  t738 = extract<39:32>(v14735)
  t739 = extract<31:24>(v14735)
  t740 = extract<23:16>(v14735)
  t741 = extract<15:8>(v14735)
  t742 = extract<7:0>(v15033)
  t743 = (0x2 * extract<7:0>(v15033))
  t744 = (0x3 * extract<7:0>(v15033))
  t745 = (0x4 * extract<7:0>(v15033))
  t746 = (0x5 * extract<7:0>(v15033))
  t747 = (0x6 * extract<7:0>(v15033))
  t748 = (0x7 * extract<7:0>(v15033))
  t749 = (0x8 * extract<7:0>(v15033))
  t750 = (0x9 * extract<7:0>(v15033))
  t751 = (0xa * extract<7:0>(v15033))
  t752 = (0xb * extract<7:0>(v15033))
  t753 = (0xc * extract<7:0>(v15033))
  t754 = (0xd * extract<7:0>(v15033))
  t755 = (0xe * extract<7:0>(v15033))
  t756 = (0xf * extract<7:0>(v15033))
  t757 = (0x10 * extract<7:0>(v15033))
  t758 = (0x11 * extract<7:0>(v15033))
  t759 = (0x12 * extract<7:0>(v15033))
  t760 = (0x13 * extract<7:0>(v15033))
  t761 = (0x14 * extract<7:0>(v15033))
  t762 = (0x15 * extract<7:0>(v15033))
  t763 = (0x16 * extract<7:0>(v15033))
  t764 = (0x17 * extract<7:0>(v15033))
  t765 = (0x18 * extract<7:0>(v15033))
  t766 = (0x19 * extract<7:0>(v15033))
  t767 = (0x1a * extract<7:0>(v15033))
  t768 = (0x1b * extract<7:0>(v15033))
  t769 = (0x1c * extract<7:0>(v15033))
  t770 = (0x1d * extract<7:0>(v15033))
  t771 = (0x1e * extract<7:0>(v15033))
  t772 = (0x1f * extract<7:0>(v15033))
  t773 = (0x20 * extract<7:0>(v15033))
  t774 = (0x21 * extract<7:0>(v15033))
  t775 = (0x22 * extract<7:0>(v15033))
  t776 = (0x23 * extract<7:0>(v15033))
  t777 = (0x24 * extract<7:0>(v15033))
  t778 = (0x25 * extract<7:0>(v15033))
  t779 = (0x26 * extract<7:0>(v15033))
  t780 = (0x27 * extract<7:0>(v15033))
  t781 = (0x28 * extract<7:0>(v15033))
  t782 = (0x29 * extract<7:0>(v15033))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e5c2e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416b4d72: mov rbp, rsp
    rbp = v2770;

    // 0x1416b4d7c: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1416b4d8d: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1416b4db0: mov rax, rcx
    rax = v2794;

    // 0x1416b4db3: mov rbx, rcx
    rbx = v2794;

    // 0x1416b4db6: xor rax, r8
    rax = v2809;

    // 0x1416b4dbd: mov rcx, rax
    rcx = v2822;

    // 0x1416b4dc4: mov rdi, rax
    rdi = v2822;

    // 0x1416b4dce: mov rcx, rdx
    rcx = v2807;

    // 0x1416b4dd4: mov r14, rcx
    r14 = v2853;

    // 0x1416b4de8: mov r10, rbx
    r10 = v2813;

    // 0x1416b4deb: mov rdx, rbx
    rdx = v2813;

    // 0x1416b4dee: xor r10, r9
    r10 = v2881;

    // 0x1416b4df5: mov rcx, r10
    rcx = v2894;

    // 0x1416b4dfc: mov rbx, r10
    rbx = v2894;

    // 0x1416b4e3c: mov r9, rdx
    r9 = v2885;

    // 0x1416b4e3f: xor r9, rdi
    r9 = v2964;

    // 0x1416b4e46: mov rcx, r9
    rcx = v2986;

    // 0x1416b4e4d: mov r10, r9
    r10 = v2986;

    // 0x1416b4e74: or rcx, r8
    rcx = v2957;

    // 0x1416b4e85: mov r9, rdx
    r9 = v2885;

    // 0x1416b4e88: xor r9, r8
    r9 = v3069;

    // 0x1416b4e8f: mov rcx, r9
    rcx = v3080;

    // 0x1416b4e96: mov r10, r9
    r10 = v3080;

    // 0x1416b4ec8: imul rcx, r8
    rcx = v3137;

    // 0x1416b4ecc: mov r14, r8
    r14 = v3143;

    // 0x1416b4f09: mov r15, r8
    r15 = v3195;

    // 0x1416b4f19: mov r10, r11
    r10 = v2792;

    // 0x1416b4f20: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1416b4f28: add rdi, rcx
    rdi = t1;

    // 0x1416b4f32: add rcx, qword ptr [r12 + 0x170]
    rcx = t2;

    // 0x1416b4f41: add rsi, rax
    rsi = v3242;

    // 0x1416b4f44: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1416b4f4f: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1416b4f58: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1416b4f6d: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1416b4f79: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1416b4f88: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1416b4f97: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1416b4fa6: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1416b4fb5: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1416b4fe1: mov r9, rcx
    r9 = v3459;

    // 0x1416b4fe4: mov rbx, rcx
    rbx = v3459;

    // 0x1416b4ff7: mov r8, rdi
    r8 = v3502;

    // 0x1416b4ffe: or rax, r8
    rax = v3465;

    // 0x1416b5001: mov r11, rbx
    r11 = v3476;

    // 0x1416b5004: mov r8, rbx
    r8 = v3476;

    // 0x1416b502d: or rax, rcx
    rax = v3566;

    // 0x1416b5037: imul rcx, r14
    rcx = v3582;

    // 0x1416b5065: mov r13, r15
    r13 = v3254;

    // 0x1416b5070: mov r15, r8
    r15 = v3522;

    // 0x1416b5088: mov r8, rcx
    r8 = v3692;

    // 0x1416b508f: or rdi, r8
    rdi = v3668;

    // 0x1416b50b1: mov r10, r14
    r10 = v3651;

    // 0x1416b50b4: xor r10, r8
    r10 = v3743;

    // 0x1416b50bb: mov rcx, r10
    rcx = v3754;

    // 0x1416b50c2: mov rsi, r10
    rsi = v3754;

    // 0x1416b50cf: or rdi, rax
    rdi = v3783;

    // 0x1416b50e3: mov r10, r14
    r10 = v3651;

    // 0x1416b50e6: xor r10, r8
    r10 = v3808;

    // 0x1416b50ed: mov rcx, r10
    rcx = v3819;

    // 0x1416b50f4: mov rax, r10
    rax = v3819;

    // 0x1416b5112: mov r10, r14
    r10 = v3651;

    // 0x1416b5119: xor r10, r8
    r10 = v3866;

    // 0x1416b5120: mov rcx, r10
    rcx = v3888;

    // 0x1416b5127: mov rbx, r10
    rbx = v3888;

    // 0x1416b5170: or rcx, rdx
    rcx = v3919;

    // 0x1416b5180: xor r14, r8
    r14 = v4012;

    // 0x1416b5187: mov rcx, r14
    rcx = v4021;

    // 0x1416b5195: mov r12, r14
    r12 = v4021;

    // 0x1416b51cb: mov r8, rcx
    r8 = v4103;

    // 0x1416b51d2: imul rax, r8
    rax = v3988;

    // 0x1416b51d6: mov r14, r8
    r14 = v4123;

    // 0x1416b51e7: mov rcx, r12
    rcx = v4147;

    // 0x1416b5211: mov rcx, r9
    rcx = v4209;

    // 0x1416b5218: or rdi, rcx
    rdi = v4185;

    // 0x1416b523b: mov r10, rdx
    r10 = v4179;

    // 0x1416b523e: xor r10, r8
    r10 = v4266;

    // 0x1416b5245: mov rcx, r10
    rcx = v4277;

    // 0x1416b524c: mov rax, r10
    rax = v4277;

    // 0x1416b5263: or rdi, rsi
    rdi = v4308;

    // 0x1416b5277: mov r8, rdx
    r8 = v4179;

    // 0x1416b527a: xor r8, rsi
    r8 = v4333;

    // 0x1416b5281: mov rcx, r8
    rcx = v4344;

    // 0x1416b5288: mov rbx, r8
    rbx = v4344;

    // 0x1416b52a6: mov r8, rdx
    r8 = v4179;

    // 0x1416b52a9: mov r11, rdx
    r11 = v4179;

    // 0x1416b52b0: xor r8, rsi
    r8 = v4391;

    // 0x1416b52b7: mov rcx, r8
    rcx = v4415;

    // 0x1416b52be: mov r10, r8
    r10 = v4415;

    // 0x1416b52d5: mov rdx, rcx
    rdx = v4446;

    // 0x1416b5306: or rcx, rdx
    rcx = v4453;

    // 0x1416b5316: mov r8, r11
    r8 = v4395;

    // 0x1416b5319: xor r8, rsi
    r8 = v4530;

    // 0x1416b5320: mov rcx, r8
    rcx = v4541;

    // 0x1416b5327: mov r10, r8
    r10 = v4541;

    // 0x1416b535d: mov rsi, r14
    rsi = v4134;

    // 0x1416b5363: mov rax, r9
    rax = v4506;

    // 0x1416b5366: imul rax, rsi
    rax = v4639;

    // 0x1416b536a: mov rdx, r12
    rdx = v4147;

    // 0x1416b5377: mov r15, r13
    r15 = v3649;

    // 0x1416b5391: mov rdi, r11
    rdi = v4682;

    // 0x1416b5394: xor rdi, rax
    rdi = v4684;

    // 0x1416b539b: mov rcx, rdi
    rcx = v4695;

    // 0x1416b53a2: mov rdx, rdi
    rdx = v4695;

    // 0x1416b53b9: mov rdi, r11
    rdi = v4682;

    // 0x1416b53bc: xor rdi, r9
    rdi = v4731;

    // 0x1416b53c3: mov rcx, rdi
    rcx = v4742;

    // 0x1416b53ca: mov r8, rdi
    r8 = v4742;

    // 0x1416b53ec: mov rdi, r11
    rdi = v4682;

    // 0x1416b53ef: xor rdi, rax
    rdi = v4793;

    // 0x1416b53f6: mov rcx, rdi
    rcx = v4804;

    // 0x1416b53fd: mov r9, rdi
    r9 = v4804;

    // 0x1416b5414: mov r10, rcx
    r10 = v4835;

    // 0x1416b5446: mov r12, qword ptr [rbp - 0x30]
    r12 = v2796;

    // 0x1416b545a: mov rax, qword ptr [rbp - 0x10]
    rax = v2853;

    // 0x1416b5463: or rcx, r10
    rcx = v4842;

    // 0x1416b5474: mov r10, r11
    r10 = v4682;

    // 0x1416b5477: xor r10, r9
    r10 = v4940;

    // 0x1416b547e: mov rcx, r10
    rcx = v4951;

    // 0x1416b5485: mov r13, r10
    r13 = v4951;

    // 0x1416b548c: shr r13, cl
    r13 = v4966;

    // 0x1416b54b7: or rsi, rcx
    rsi = v4632;

    // 0x1416b54ba: mov r10, rcx
    r10 = v5022;

    // 0x1416b54c1: imul rsi, rax
    rsi = v4916;

    // 0x1416b54d7: add r14, rdx
    r14 = v5077;

    // 0x1416b5505: mov rdx, r11
    rdx = v4682;

    // 0x1416b5508: xor rdx, rax
    rdx = v5124;

    // 0x1416b550f: mov rcx, rdx
    rcx = v5135;

    // 0x1416b5516: mov r9, rdx
    r9 = v5135;

    // 0x1416b5523: mov r15, r9
    r15 = v5164;

    // 0x1416b5530: mov r9, qword ptr [rbp - 0x60]
    r9 = v4179;

    // 0x1416b5534: xor r9, rdx
    r9 = v5173;

    // 0x1416b553b: mov rcx, r9
    rcx = v5184;

    // 0x1416b5542: mov r12, r9
    r12 = v5184;

    // 0x1416b5578: imul rbx, r10
    rbx = v5266;

    // 0x1416b557c: mov rax, r12
    rax = v5246;

    // 0x1416b5599: mov r9, r11
    r9 = v4682;

    // 0x1416b559c: xor r9, r8
    r9 = v5298;

    // 0x1416b55a3: mov rcx, r9
    rcx = v5309;

    // 0x1416b55aa: mov rax, r9
    rax = v5309;

    // 0x1416b55be: mov r12, r11
    r12 = v4682;

    // 0x1416b55c1: xor r12, r10
    r12 = v5338;

    // 0x1416b55c8: mov rcx, r12
    rcx = v5349;

    // 0x1416b55cf: mov r13, r12
    r13 = v5349;

    // 0x1416b5601: mov r10, r11
    r10 = v4682;

    // 0x1416b5604: xor r10, r8
    r10 = v5416;

    // 0x1416b560b: mov rcx, r10
    rcx = v5427;

    // 0x1416b5612: mov r12, r10
    r12 = v5427;

    // 0x1416b564c: mov r10, r11
    r10 = v4682;

    // 0x1416b5656: xor r10, r9
    r10 = v5503;

    // 0x1416b565d: mov rcx, r10
    rcx = v5525;

    // 0x1416b5664: mov r12, r10
    r12 = v5525;

    // 0x1416b568c: mov rsi, r9
    rsi = v5589;

    // 0x1416b5699: mov r10, r11
    r10 = v4682;

    // 0x1416b569c: xor r10, r9
    r10 = v5593;

    // 0x1416b56a3: mov rcx, r10
    rcx = v5604;

    // 0x1416b56aa: mov r11, r10
    r11 = v5604;

    // 0x1416b56c5: mov r14, rsi
    r14 = v5646;

    // 0x1416b56dd: add rdx, rbx
    rdx = v5274;

    // 0x1416b56e0: mov rax, r11
    rax = v5677;

    // 0x1416b56f0: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3651;

    // 0x1416b56f4: xor rdi, rsi
    rdi = v5713;

    // 0x1416b56fb: mov rcx, rdi
    rcx = v5724;

    // 0x1416b5702: mov r8, rdi
    r8 = v5724;

    // 0x1416b572c: add rbx, rdx
    rbx = v5695;

    // 0x1416b572f: mov rax, r8
    rax = v5774;

    // 0x1416b573f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2885;

    // 0x1416b5743: xor rdx, rsi
    rdx = v5814;

    // 0x1416b574a: mov rcx, rdx
    rcx = v5825;

    // 0x1416b5751: mov r8, rdx
    r8 = v5825;

    // 0x1416b5754: mov rdi, rdx
    rdi = v5825;

    // 0x1416b575b: shr r8, cl
    r8 = v5842;

    // 0x1416b577d: mov rax, qword ptr [rbp - 0x50]
    rax = v4103;

    // 0x1416b5785: lea rax, [rbx + rdx]
    rax = v5796;

    // 0x1416b5789: mov rcx, r8
    rcx = v5877;

    // 0x1416b57a6: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3366;

    // 0x1416b57ad: mov r8, r13
    r8 = v5925;

    // 0x1416b57b7: mov rcx, r8
    rcx = v5936;

    // 0x1416b57be: mov rsi, r8
    rsi = v5936;

    // 0x1416b57cf: mov r8, r13
    r8 = v5925;

    // 0x1416b57e3: mov rcx, r8
    rcx = v5987;

    // 0x1416b57ea: mov rdi, r8
    rdi = v5987;

    // 0x1416b5808: mov r9, r13
    r9 = v5925;

    // 0x1416b5812: mov rcx, r9
    rcx = v6045;

    // 0x1416b5819: mov r10, r9
    r10 = v6045;

    // 0x1416b5854: mov r9, r13
    r9 = v5925;

    // 0x1416b585e: mov rcx, r9
    rcx = v6128;

    // 0x1416b5865: mov r10, r9
    r10 = v6128;

    // 0x1416b5886: mov r12, qword ptr [rbp - 0x68]
    r12 = v3143;

    // 0x1416b588a: imul r15, r12
    r15 = v5915;

    // 0x1416b588e: mov r11, qword ptr [rbp - 0x30]
    r11 = v2796;

    // 0x1416b5895: mov r9, qword ptr [rbp - 0x38]
    r9 = v3649;

    // 0x1416b58ce: mov r9, r13
    r9 = v5925;

    // 0x1416b58d8: mov rcx, r9
    rcx = v6265;

    // 0x1416b58df: mov r10, r9
    r10 = v6265;

    // 0x1416b58f6: sub r10, rdx
    r10 = v6312;

    // 0x1416b58fc: sub r10, rsi
    r10 = v6328;

    // 0x1416b5913: add rax, rsi
    rax = v6354;

    // 0x1416b5927: add rdx, rcx
    rdx = v6372;

    // 0x1416b5932: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4179;

    // 0x1416b5948: sub rdx, rsi
    rdx = v6418;

    // 0x1416b5950: add rdx, rsi
    rdx = v6409;

    // 0x1416b5953: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3340;

    // 0x1416b5957: imul rax, rcx
    rax = t3;

    // 0x1416b595b: sub rax, rdx
    rax = v6444;

    // 0x1416b595e: mov r11, qword ptr [rbp - 0x58]
    r11 = v4612;

    // 0x1416b5962: imul r11, rax
    r11 = v6448;

    // 0x1416b5970: imul rdi, rcx
    rdi = t4;

    // 0x1416b5974: sub rcx, rdx
    rcx = v6442;

    // 0x1416b5977: sub rcx, r11
    rcx = t5;

    // 0x1416b597a: mov rsi, rcx
    rsi = v6476;

    // 0x1416b597d: mov r10, qword ptr [rbp - 8]
    r10 = v5646;

    // 0x1416b5985: sub rax, r11
    rax = t6;

    // 0x1416b5988: sub rax, rsi
    rax = v6492;

    // 0x1416b598b: imul rax, qword ptr [rbp - 0x50]
    rax = v6500;

    // 0x1416b5990: sub rcx, rsi
    rcx = v6476;

    // 0x1416b5993: sub rcx, rax
    rcx = t7;

    // 0x1416b5996: sub rdi, rdx
    rdi = v6464;

    // 0x1416b5999: sub rdi, r11
    rdi = t8;

    // 0x1416b599c: add r11, rdx
    r11 = v6458;

    // 0x1416b599f: sub rdi, rax
    rdi = t9;

    // 0x1416b59a2: sub rdi, rsi
    rdi = v6552;

    // 0x1416b59a5: add r11, rsi
    r11 = v6544;

    // 0x1416b59a8: add r11, rax
    r11 = t10;

    // 0x1416b59ab: mov rax, rcx
    rax = v6520;

    // 0x1416b59ae: imul rax, r12
    rax = v6584;

    // 0x1416b59b2: sub rdi, rax
    rdi = t11;

    // 0x1416b59b5: sub rcx, rax
    rcx = t12;

    // 0x1416b59b8: add r11, rax
    r11 = t13;

    // 0x1416b59bb: mov r9, qword ptr [rbp - 0x20]
    r9 = v6196;

    // 0x1416b59c3: sub rcx, rdi
    rcx = v6598;

    // 0x1416b59c6: add r11, rdi
    r11 = v6606;

    // 0x1416b59cd: add r11, rcx
    r11 = v6628;

    // 0x1416b59d0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4081;

    // 0x1416b59d7: or rsi, qword ptr [rbp - 0xf0]
    rsi = v3919;

    // 0x1416b59de: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3651;

    // 0x1416b59e2: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3353;

    // 0x1416b59e6: sub rdx, rcx
    rdx = v6659;

    // 0x1416b59e9: mov rdi, r14
    rdi = v6247;

    // 0x1416b59f0: or rdi, r9
    rdi = v6614;

    // 0x1416b59f3: mov r8, rdi
    r8 = v6682;

    // 0x1416b59fc: or rsi, qword ptr [rbp - 0xf8]
    rsi = v3968;

    // 0x1416b5a06: mov rdi, r10
    rdi = v6486;

    // 0x1416b5a16: or r15, r8
    r15 = v6729;

    // 0x1416b5a19: imul r15, rdx
    r15 = v6661;

    // 0x1416b5a1d: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4590;

    // 0x1416b5a24: or rdx, qword ptr [rbp - 0xc0]
    rdx = v4446;

    // 0x1416b5a2b: add r15, rcx
    r15 = v6754;

    // 0x1416b5a40: or rdx, qword ptr [rbp - 0xc8]
    rdx = v4486;

    // 0x1416b5a4a: mov r8, qword ptr [rbp - 0x98]
    r8 = v5000;

    // 0x1416b5a51: or r8, qword ptr [rbp - 0xa0]
    r8 = v4835;

    // 0x1416b5a58: or r8, qword ptr [rbp - 0xa8]
    r8 = v4875;

    // 0x1416b5a6e: mov r12, r13
    r12 = v5925;

    // 0x1416b5a71: imul rdx, r13
    rdx = v5925;

    // 0x1416b5a7f: mov rax, rdx
    rax = v6842;

    // 0x1416b5aa9: add rax, rcx
    rax = v6854;

    // 0x1416b5aac: sub r12, rcx
    r12 = v6884;

    // 0x1416b5ab3: add r12, rax
    r12 = v6896;

    // 0x1416b5ab6: mov r9, qword ptr [rbp - 0x120]
    r9 = v3392;

    // 0x1416b5abd: mov eax, r9d
    rax = t14;

    // 0x1416b5ac0: and eax, 0x731a0d6
    rax = t15;

    // 0x1416b5ac5: add eax, eax
    rax = t16;

    // 0x1416b5acc: lea ebx, [r9 + rcx]
    rbx = t17;

    // 0x1416b5ad5: and ebx, edx
    rbx = t18;

    // 0x1416b5ad7: neg eax
    rax = t19;

    // 0x1416b5ad9: lea esi, [r9 + rax]
    rsi = t20;

    // 0x1416b5add: add esi, 0xf31a0d6
    rsi = t21;

    // 0x1416b5ae3: and esi, edx
    rsi = t22;

    // 0x1416b5aeb: mov rdx, r9
    rdx = v6924;

    // 0x1416b5aee: shr rdx, 0x1c
    rdx = t23;

    // 0x1416b5af2: mov r13, r9
    r13 = v6924;

    // 0x1416b5af5: shr r13, 0x1b
    r13 = t24;

    // 0x1416b5af9: and r13d, 0x88a39dd
    r13 = t25;

    // 0x1416b5b04: setb dil
    rdi = t26;

    // 0x1416b5b0c: seta al
    rax = t27;

    // 0x1416b5b0f: add edx, edi
    rdx = t28;

    // 0x1416b5b17: lea ecx, [rdx + r14]
    rcx = t29;

    // 0x1416b5b1b: mov ebx, ecx
    rbx = t29;

    // 0x1416b5b1d: sub ecx, r13d
    rcx = t30;

    // 0x1416b5b20: sub ecx, eax
    rcx = t31;

    // 0x1416b5b22: mov r8d, ecx
    r8 = t31;

    // 0x1416b5b25: shl rcx, 0x1c
    rcx = t32;

    // 0x1416b5b29: or rsi, rcx
    rsi = t33;

    // 0x1416b5b2c: and ebx, r10d
    rbx = t34;

    // 0x1416b5b2f: and r8d, r10d
    r8 = t35;

    // 0x1416b5b32: mov r10, r9
    r10 = v6924;

    // 0x1416b5b35: shr r10, 0x38
    r10 = t36;

    // 0x1416b5b39: shr r9, 0x37
    r9 = t37;

    // 0x1416b5b3d: and r9b, 0x1d
    r9 = t38;

    // 0x1416b5b41: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2796;

    // 0x1416b5b4e: setb r14b
    r14 = t39;

    // 0x1416b5b58: sete dl
    rdx = t40;

    // 0x1416b5b5b: and dil, dl
    rdi = t41;

    // 0x1416b5b5e: or dil, r14b
    rdi = t42;

    // 0x1416b5b64: seta dl
    rdx = t43;

    // 0x1416b5b67: add r13d, eax
    r13 = t44;

    // 0x1416b5b6a: neg r13d
    r13 = t45;

    // 0x1416b5b74: sete bl
    rbx = t46;

    // 0x1416b5b77: and al, bl
    rax = t47;

    // 0x1416b5b79: or al, dl
    rax = t48;

    // 0x1416b5b7b: add al, r9b
    rax = t49;

    // 0x1416b5b7e: mul cl
    rax = t50;

    // 0x1416b5b80: add dil, r10b
    rdi = t51;

    // 0x1416b5b83: add dil, al
    rdi = t52;

    // 0x1416b5b86: add dil, 0xe
    rdi = t53;

    // 0x1416b5b8a: movzx eax, dil
    rax = t54;

    // 0x1416b5b8e: shl rax, 0x38
    rax = t55;

    // 0x1416b5b9c: and rsi, r9
    rsi = t56;

    // 0x1416b5b9f: or rsi, rax
    rsi = t57;

    // 0x1416b5ba2: mov r13, qword ptr [rbp - 0x100]
    r13 = v4123;

    // 0x1416b5ba9: or r13, qword ptr [rbp - 0x18]
    r13 = v7305;

    // 0x1416b5bad: mov r14, qword ptr [rbp - 0x58]
    r14 = v4612;

    // 0x1416b5bb4: mov r10, qword ptr [rbp - 0x10]
    r10 = v5022;

    // 0x1416b5bbb: or r13, qword ptr [rbp - 8]
    r13 = v7325;

    // 0x1416b5bbf: mov r8, qword ptr [rbp - 0x128]
    r8 = v3418;

    // 0x1416b5bc6: sub r8, rsi
    r8 = t58;

    // 0x1416b5bc9: imul r8, r13
    r8 = v7341;

    // 0x1416b5bcd: add r8, rsi
    r8 = t59;

    // 0x1416b5bd0: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3379;

    // 0x1416b5bd7: mov eax, edx
    rax = t60;

    // 0x1416b5bde: and eax, ebx
    rax = t61;

    // 0x1416b5be0: lea edi, [rdx + 0x23e]
    rdi = t62;

    // 0x1416b5be6: and edi, ebx
    rdi = t63;

    // 0x1416b5be8: mov rcx, rdx
    rcx = v7361;

    // 0x1416b5beb: mov rsi, rdx
    rsi = v7361;

    // 0x1416b5bee: shr rcx, 0x1c
    rcx = t64;

    // 0x1416b5bf2: mov edx, ecx
    rdx = t65;

    // 0x1416b5bf4: and edx, ebx
    rdx = t66;

    // 0x1416b5bf8: adc ecx, 0
    rcx = t67;

    // 0x1416b5bfb: and ebx, ecx
    rbx = t68;

    // 0x1416b5bfd: shl rcx, 0x1c
    rcx = t69;

    // 0x1416b5c01: or rdi, rcx
    rdi = t70;

    // 0x1416b5c04: shr rsi, 0x38
    rsi = t71;

    // 0x1416b5c0a: mov rax, qword ptr [rbp - 0x118]
    rax = v2673;

    // 0x1416b5c11: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6384;

    // 0x1416b5c2b: mov r12, rax
    r12 = v7463;

    // 0x1416b5c2e: adc sil, 0
    rsi = t72;

    // 0x1416b5c32: and rdi, r9
    rdi = t73;

    // 0x1416b5c35: movzx edx, sil
    rdx = t74;

    // 0x1416b5c43: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4682;

    // 0x1416b5c4a: mov r8, r9
    r8 = v7545;

    // 0x1416b5c4d: xor r8, rsi
    r8 = v7543;

    // 0x1416b5c54: mov rcx, r8
    rcx = v7556;

    // 0x1416b5c5b: mov rax, r8
    rax = v7556;

    // 0x1416b5c65: shl rdx, 0x38
    rdx = t75;

    // 0x1416b5c69: or rdi, rdx
    rdi = t76;

    // 0x1416b5c7d: mov r8, r9
    r8 = v7545;

    // 0x1416b5c80: xor r8, rdx
    r8 = v7610;

    // 0x1416b5c87: mov rcx, r8
    rcx = v7621;

    // 0x1416b5c8e: mov rsi, r8
    rsi = v7621;

    // 0x1416b5cbd: sub rcx, rdi
    rcx = t77;

    // 0x1416b5cca: add rax, rcx
    rax = t78;

    // 0x1416b5ccd: imul rax, r10
    rax = v7693;

    // 0x1416b5cd1: add rax, rdi
    rax = t79;

    // 0x1416b5cde: mov r9, qword ptr [rbp - 0x60]
    r9 = v4179;

    // 0x1416b5ce2: mov rdi, r9
    rdi = v7715;

    // 0x1416b5ce5: xor rdi, rsi
    rdi = v7713;

    // 0x1416b5cec: mov rcx, rdi
    rcx = v7726;

    // 0x1416b5cf3: mov r8, rdi
    r8 = v7726;

    // 0x1416b5d0e: mov rdi, r9
    rdi = v7715;

    // 0x1416b5d11: xor rdi, rsi
    rdi = v7766;

    // 0x1416b5d18: mov rcx, rdi
    rcx = v7777;

    // 0x1416b5d1b: mov r9, rdi
    r9 = v7777;

    // 0x1416b5d44: sub rsi, rax
    rsi = t80;

    // 0x1416b5d51: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3651;

    // 0x1416b5d55: mov r10, rbx
    r10 = v7847;

    // 0x1416b5d58: xor r10, r9
    r10 = v7845;

    // 0x1416b5d5f: mov rcx, r10
    rcx = v7858;

    // 0x1416b5d66: mov r8, r10
    r8 = v7858;

    // 0x1416b5d7a: add rdi, rsi
    rdi = t81;

    // 0x1416b5d8e: mov r9, rbx
    r9 = v7847;

    // 0x1416b5d91: xor r9, rsi
    r9 = v7908;

    // 0x1416b5d98: mov rcx, r9
    rcx = v7919;

    // 0x1416b5d9f: mov r10, r9
    r10 = v7919;

    // 0x1416b5dc4: mov r15, r14
    r15 = v7314;

    // 0x1416b5dc7: imul rdi, r14
    rdi = v7889;

    // 0x1416b5dd5: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3431;

    // 0x1416b5ddc: imul rdx, rsi
    rdx = t82;

    // 0x1416b5de0: sub rsi, rax
    rsi = t83;

    // 0x1416b5de3: sub rsi, rdi
    rsi = t84;

    // 0x1416b5de6: mov r8, rsi
    r8 = v8001;

    // 0x1416b5de9: mov r11, qword ptr [rbp - 8]
    r11 = v5646;

    // 0x1416b5df1: sub rcx, rax
    rcx = t85;

    // 0x1416b5df4: sub rcx, rdi
    rcx = t86;

    // 0x1416b5df7: sub rcx, r8
    rcx = v8025;

    // 0x1416b5e04: add r9, rcx
    r9 = t87;

    // 0x1416b5e07: mov r14, qword ptr [rbp - 0x50]
    r14 = v4103;

    // 0x1416b5e0b: imul r9, r14
    r9 = v8043;

    // 0x1416b5e0f: lea rcx, [rax + rdi]
    rcx = t88;

    // 0x1416b5e13: lea r10, [r8 + r9]
    r10 = v8053;

    // 0x1416b5e17: add rcx, r10
    rcx = t89;

    // 0x1416b5e1a: sub rsi, r10
    rsi = t90;

    // 0x1416b5e1d: sub rdx, rax
    rdx = t91;

    // 0x1416b5e20: sub rdx, rdi
    rdx = t92;

    // 0x1416b5e23: sub rdx, r8
    rdx = v8085;

    // 0x1416b5e26: sub rdx, r9
    rdx = t93;

    // 0x1416b5e29: mov r8, qword ptr [rbp - 0x68]
    r8 = v3143;

    // 0x1416b5e2d: imul rsi, r8
    rsi = v8069;

    // 0x1416b5e31: add rcx, rsi
    rcx = t94;

    // 0x1416b5e34: sub rdx, rsi
    rdx = t95;

    // 0x1416b5e37: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6682;

    // 0x1416b5e3f: add rdx, rcx
    rdx = v8115;

    // 0x1416b5e4a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3444;

    // 0x1416b5e51: mov rax, qword ptr [rbp - 0x138]
    rax = v3522;

    // 0x1416b5e58: sub rcx, rax
    rcx = v8156;

    // 0x1416b5e5b: imul rcx, qword ptr [rbp - 0x48]
    rcx = v8160;

    // 0x1416b5e60: mov rdx, rbx
    rdx = v7847;

    // 0x1416b5e63: sub rdx, rax
    rdx = v8172;

    // 0x1416b5e66: add rax, rcx
    rax = v8168;

    // 0x1416b5e69: sub rdx, rcx
    rdx = t96;

    // 0x1416b5e70: add rdx, rax
    rdx = v8182;

    // 0x1416b5e97: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3281;

    // 0x1416b5e9e: sub rdx, rax
    rdx = t97;

    // 0x1416b5ea1: imul rdx, r13
    rdx = v8242;

    // 0x1416b5ea8: add rdx, rcx
    rdx = t98;

    // 0x1416b5eb3: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3300;

    // 0x1416b5eba: sub rdx, rax
    rdx = t99;

    // 0x1416b5ebd: imul rdx, r13
    rdx = v8283;

    // 0x1416b5ec1: add rdx, rcx
    rdx = t100;

    // 0x1416b5ecc: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5217;

    // 0x1416b5ed3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5246;

    // 0x1416b5eee: add rax, rcx
    rax = v8314;

    // 0x1416b5ef1: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5677;

    // 0x1416b5f0c: add rcx, rax
    rcx = v8340;

    // 0x1416b5f0f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5774;

    // 0x1416b5f27: add rax, rcx
    rax = v8372;

    // 0x1416b5f2a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5877;

    // 0x1416b5f41: imul rcx, r8
    rcx = v8424;

    // 0x1416b5f69: mov r9, qword ptr [rbp - 0x20]
    r9 = v6196;

    // 0x1416b5f71: add rdx, rax
    rdx = v8464;

    // 0x1416b5f7c: mov rax, qword ptr [rbp - 0x10]
    rax = v5022;

    // 0x1416b5f8d: imul rdx, rax
    rdx = v8506;

    // 0x1416b5fac: imul rax, rsi
    rax = v8526;

    // 0x1416b5fb0: sub rdx, rcx
    rdx = v8508;

    // 0x1416b5fba: sub rdx, rsi
    rdx = v8532;

    // 0x1416b5fca: imul rdi, r8
    rdi = v8562;

    // 0x1416b5fe2: sub rdx, r8
    rdx = v8574;

    // 0x1416b5ffe: add rax, rcx
    rax = v8618;

    // 0x1416b6001: add rax, rsi
    rax = v8626;

    // 0x1416b6007: add rax, r8
    rax = v8642;

    // 0x1416b600a: add rax, r9
    rax = v8650;

    // 0x1416b6025: pop rbp
    rbp = v2057;

    // 0x140a0c2b5: mov rbp, rsp
    rbp = v8697;

    // 0x140a0c2bf: mov rax, qword ptr [r12]
    rax = v7465;

    // 0x140a0c2ca: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140a0c2d2: mov rcx, qword ptr [r12 + 0x198]
    rcx = v8478;

    // 0x140a0c2f9: mov rdi, rdx
    rdi = v8762;

    // 0x140a0c30e: mov rbx, rdx
    rbx = v8783;

    // 0x140a0c322: mov rdx, rcx
    rdx = v8734;

    // 0x140a0c32e: mov r13, rdi
    r13 = v8764;

    // 0x140a0c33f: mov rdi, rcx
    rdi = v8840;

    // 0x140a0c352: imul r8, rax
    r8 = v8860;

    // 0x140a0c376: mov rdi, qword ptr [r12 + 8]
    rdi = v6640;

    // 0x140a0c37f: mov rdi, qword ptr [r12 + 0x30]
    rdi = v6767;

    // 0x140a0c38b: mov r10, qword ptr [r12 + 0x48]
    r10 = v6916;

    // 0x140a0c390: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140a0c39c: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x140a0c3ab: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140a0c3ba: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7353;

    // 0x140a0c3c9: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140a0c3d8: mov r14, qword ptr [r12 + 0xf8]
    r14 = v8137;

    // 0x140a0c3e0: mov rdi, qword ptr [r12 + 0x120]
    rdi = v8262;

    // 0x140a0c3ef: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x140a0c3fe: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x140a0c40a: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8295;

    // 0x140a0c434: mov rdi, rcx
    rdi = v8840;

    // 0x140a0c447: imul r8, rax
    r8 = v9088;

    // 0x140a0c45b: mov rsi, qword ptr [rdi + rsi]
    rsi = v8899;

    // 0x140a0c473: mov rdi, rcx
    rdi = v8840;

    // 0x140a0c486: imul r8, rax
    r8 = v9152;

    // 0x140a0c49a: mov rsi, qword ptr [rdi + rsi]
    rsi = v8899;

    // 0x140a0c4b2: mov rdi, rcx
    rdi = v8840;

    // 0x140a0c4c5: imul r8, rax
    r8 = v9216;

    // 0x140a0c4d9: mov rsi, qword ptr [rdi + rsi]
    rsi = v8899;

    // 0x140a0c4f1: mov rdi, rcx
    rdi = v8840;

    // 0x140a0c504: imul r8, rax
    r8 = v9280;

    // 0x140a0c518: mov rsi, qword ptr [rdi + rsi]
    rsi = v8899;

    // 0x140a0c530: mov rdi, rcx
    rdi = v8840;

    // 0x140a0c543: imul r8, rax
    r8 = v9344;

    // 0x140a0c56a: imul r8, rax
    r8 = v9391;

    // 0x140a0c59c: mov r15, rax
    r15 = v9466;

    // 0x140a0c5df: imul rsi, r14
    rsi = t101;

    // 0x140a0c5ed: add rsi, qword ptr [rcx + rdi]
    rsi = t102;

    // 0x140a0c5f8: mov rax, r9
    rax = v8732;

    // 0x140a0c602: mov r11, r9
    r11 = v8732;

    // 0x140a0c616: mov r9, rdx
    r9 = v8808;

    // 0x140a0c62c: imul rsi, r15
    rsi = v9596;

    // 0x140a0c650: imul rdi, rbx
    rdi = v9635;

    // 0x140a0c662: imul rdi, r13
    rdi = v9665;

    // 0x140a0c666: mov rdi, qword ptr [rdi + rcx]
    rdi = v8899;

    // 0x140a0c67b: mov rbx, r14
    rbx = v9000;

    // 0x140a0c685: mov rcx, r14
    rcx = v9000;

    // 0x140a0c688: and rcx, rdx
    rcx = t103;

    // 0x140a0c68b: lea rsi, [rdi + r14]
    rsi = t104;

    // 0x140a0c68f: and rsi, rdx
    rsi = t105;

    // 0x140a0c696: shr rbx, 0x26
    rbx = t106;

    // 0x140a0c69d: adc ebx, edi
    rbx = t107;

    // 0x140a0c69f: shl rbx, 0x26
    rbx = t108;

    // 0x140a0c6a3: or rbx, rsi
    rbx = t109;

    // 0x140a0c6e7: mov r15, r8
    r15 = v9838;

    // 0x140a0c6ea: xor r15, r14
    r15 = v9840;

    // 0x140a0c6f1: mov rcx, r15
    rcx = v9851;

    // 0x140a0c6f8: mov rdi, r15
    rdi = v9851;

    // 0x140a0c716: mov r13, r8
    r13 = v9838;

    // 0x140a0c719: xor r13, r12
    r13 = v9898;

    // 0x140a0c720: mov rcx, r13
    rcx = v9909;

    // 0x140a0c727: mov r15, r13
    r15 = v9909;

    // 0x140a0c749: mov r12, r8
    r12 = v9838;

    // 0x140a0c750: xor r12, r14
    r12 = v9960;

    // 0x140a0c757: mov rcx, r12
    rcx = v9982;

    // 0x140a0c75e: mov r13, r12
    r13 = v9982;

    // 0x140a0c790: mov r14, qword ptr [rbp - 0x58]
    r14 = v9436;

    // 0x140a0c794: mov r10, qword ptr [rbp - 0x10]
    r10 = v8783;

    // 0x140a0c798: or r14, r10
    r14 = v10060;

    // 0x140a0c79f: mov r13, rsi
    r13 = v10069;

    // 0x140a0c7a2: sub r13, rbx
    r13 = t110;

    // 0x140a0c7a5: imul r13, r14
    r13 = v10073;

    // 0x140a0c7d0: xor r8, r9
    r8 = v10128;

    // 0x140a0c7d7: mov rcx, r8
    rcx = v10137;

    // 0x140a0c7de: mov rsi, r8
    rsi = v10137;

    // 0x140a0c80f: mov r9, qword ptr [rbp - 0x28]
    r9 = v9819;

    // 0x140a0c817: mov rsi, rax
    rsi = v10202;

    // 0x140a0c81e: add r9, r15
    r9 = v10104;

    // 0x140a0c82b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9577;

    // 0x140a0c83f: mov r13, qword ptr [rbp - 0xa0]
    r13 = v9466;

    // 0x140a0c846: imul r9, r13
    r9 = v10228;

    // 0x140a0c867: imul rcx, r10
    rcx = v10271;

    // 0x140a0c88b: mov r8, qword ptr [rbp - 0x30]
    r8 = v9770;

    // 0x140a0c8a3: mov rax, rdi
    rax = v10296;

    // 0x140a0c8b0: sub rax, rcx
    rax = v10373;

    // 0x140a0c8b3: imul rax, r14
    rax = v10381;

    // 0x140a0c8b7: mov rdi, rax
    rdi = v10389;

    // 0x140a0c8ca: add rsi, rcx
    rsi = v10371;

    // 0x140a0c8cd: sub rax, rcx
    rax = v10404;

    // 0x140a0c928: mov rdx, rcx
    rdx = v10511;

    // 0x140a0c935: mov r10, qword ptr [rbp - 0x60]
    r10 = v8933;

    // 0x140a0c939: mov rdi, r10
    rdi = v10523;

    // 0x140a0c943: mov rcx, rdi
    rcx = v10534;

    // 0x140a0c94a: mov rbx, rdi
    rbx = v10534;

    // 0x140a0c954: mov r8, qword ptr [rbp - 0x20]
    r8 = v8764;

    // 0x140a0c958: imul rsi, r8
    rsi = v10493;

    // 0x140a0c977: mov rsi, r10
    rsi = v10523;

    // 0x140a0c981: mov rcx, rsi
    rcx = v10610;

    // 0x140a0c988: mov r11, rsi
    r11 = v10610;

    // 0x140a0c9a6: mov rsi, r10
    rsi = v10523;

    // 0x140a0c9a9: mov rdx, r10
    rdx = v10523;

    // 0x140a0c9b3: mov rcx, rsi
    rcx = v10670;

    // 0x140a0c9ba: mov r14, rsi
    r14 = v10670;

    // 0x140a0c9e5: mov rsi, rdx
    rsi = v10661;

    // 0x140a0c9ef: mov rcx, rsi
    rcx = v10738;

    // 0x140a0c9f6: mov rdi, rsi
    rdi = v10738;

    // 0x140a0ca24: imul r15, r8
    r15 = v10328;

    // 0x140a0ca28: imul r12, r8
    r12 = v10457;

    // 0x140a0ca45: mov rsi, rdx
    rsi = v10661;

    // 0x140a0ca4f: mov rcx, rsi
    rcx = v10849;

    // 0x140a0ca56: mov rdi, rsi
    rdi = v10849;

    // 0x140a0ca8c: mov rsi, r11
    rsi = v10913;

    // 0x140a0ca8f: xor rsi, rax
    rsi = v10917;

    // 0x140a0ca96: mov rcx, rsi
    rcx = v10928;

    // 0x140a0ca9d: mov r8, rsi
    r8 = v10928;

    // 0x140a0cabf: mov rsi, r11
    rsi = v10913;

    // 0x140a0cac2: xor rsi, rax
    rsi = v10979;

    // 0x140a0cac9: mov rcx, rsi
    rcx = v10990;

    // 0x140a0cad0: mov r10, rsi
    r10 = v10990;

    // 0x140a0caee: mov rsi, r11
    rsi = v10913;

    // 0x140a0caf1: xor rsi, rax
    rsi = v11037;

    // 0x140a0caf8: mov rcx, rsi
    rcx = v11048;

    // 0x140a0caff: mov rdi, rsi
    rdi = v11048;

    // 0x140a0cb43: mov rsi, r11
    rsi = v10913;

    // 0x140a0cb46: xor rsi, rax
    rsi = v11133;

    // 0x140a0cb4d: mov rcx, rsi
    rcx = v11144;

    // 0x140a0cb54: mov rdi, rsi
    rdi = v11144;

    // 0x140a0cb8a: mov r15, rax
    r15 = v11234;

    // 0x140a0cb91: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10202;

    // 0x140a0cba6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9838;

    // 0x140a0cbaa: xor rsi, rax
    rsi = v11274;

    // 0x140a0cbb1: mov rcx, rsi
    rcx = v11285;

    // 0x140a0cbb8: mov r8, rsi
    r8 = v11285;

    // 0x140a0cbd7: mov r9, r11
    r9 = v10913;

    // 0x140a0cbda: xor r9, rdi
    r9 = v11332;

    // 0x140a0cbe1: mov rcx, r9
    rcx = v11343;

    // 0x140a0cbe8: mov rsi, r9
    rsi = v11343;

    // 0x140a0cc10: mov r9, r11
    r9 = v10913;

    // 0x140a0cc13: xor r9, r8
    r9 = v11393;

    // 0x140a0cc1a: mov rcx, r9
    rcx = v11404;

    // 0x140a0cc21: mov rdi, r9
    rdi = v11404;

    // 0x140a0cc28: shr rdi, cl
    rdi = v11419;

    // 0x140a0cc42: mov rbx, rcx
    rbx = v11453;

    // 0x140a0cc56: mov r8, r11
    r8 = v10913;

    // 0x140a0cc59: mov r10, r11
    r10 = v10913;

    // 0x140a0cc5c: xor r8, rsi
    r8 = v11473;

    // 0x140a0cc63: mov rcx, r8
    rcx = v11486;

    // 0x140a0cc6a: mov r9, r8
    r9 = v11486;

    // 0x140a0cc71: shr r9, cl
    r9 = v11501;

    // 0x140a0cc8b: mov r8, rcx
    r8 = v11535;

    // 0x140a0cc9c: mov r11, r14
    r11 = v10964;

    // 0x140a0ccb3: sub r12, r14
    r12 = v11587;

    // 0x140a0ccb6: imul r12, r15
    r12 = v11589;

    // 0x140a0ccbd: mov rcx, rax
    rcx = v11374;

    // 0x140a0cccb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v9577;

    // 0x140a0ccd1: mov r14, qword ptr [rbp - 0x10]
    r14 = v8783;

    // 0x140a0ccdc: sub r11, rcx
    r11 = v11601;

    // 0x140a0ccec: imul rsi, rax
    rsi = v11668;

    // 0x140a0ccf0: mov rcx, rbx
    rcx = v11460;

    // 0x140a0cd03: mov r9, r10
    r9 = v11477;

    // 0x140a0cd06: mov r15, r10
    r15 = v11477;

    // 0x140a0cd0d: xor r9, r8
    r9 = v11691;

    // 0x140a0cd14: mov rcx, r9
    rcx = v11715;

    // 0x140a0cd1b: mov r10, r9
    r10 = v11715;

    // 0x140a0cd4b: mov r10, rcx
    r10 = v11796;

    // 0x140a0cd58: mov r9, r15
    r9 = v11695;

    // 0x140a0cd5b: xor r9, r8
    r9 = v11800;

    // 0x140a0cd62: mov rcx, r9
    rcx = v11811;

    // 0x140a0cd69: mov rbx, r9
    rbx = v11811;

    // 0x140a0cd70: shr rbx, cl
    rbx = v11826;

    // 0x140a0cda7: lea rax, [rsi + r8]
    rax = v11676;

    // 0x140a0cdbc: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8987;

    // 0x140a0cdc3: mov r14, r13
    r14 = v11936;

    // 0x140a0cdc6: xor r14, rbx
    r14 = v11934;

    // 0x140a0cdcd: mov rcx, r14
    rcx = v11947;

    // 0x140a0cdd4: mov r10, r14
    r10 = v11947;

    // 0x140a0cdfc: mov r14, r13
    r14 = v11936;

    // 0x140a0cdff: xor r14, rbx
    r14 = v11997;

    // 0x140a0ce06: mov rcx, r14
    rcx = v12008;

    // 0x140a0ce0d: mov r11, r14
    r11 = v12008;

    // 0x140a0ce2b: mov r14, r13
    r14 = v11936;

    // 0x140a0ce2e: xor r14, rbx
    r14 = v12055;

    // 0x140a0ce35: mov rcx, r14
    rcx = v12066;

    // 0x140a0ce3c: mov r15, r14
    r15 = v12066;

    // 0x140a0ce6c: mov rax, qword ptr [rbp - 0x20]
    rax = v8764;

    // 0x140a0ce79: imul r9, rdx
    r9 = v11978;

    // 0x140a0ce8d: mov r14, r13
    r14 = v11936;

    // 0x140a0ce90: xor r14, r10
    r14 = v12168;

    // 0x140a0ce97: mov rcx, r14
    rcx = v12179;

    // 0x140a0ce9e: mov r15, r14
    r15 = v12179;

    // 0x140a0cea8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v10428;

    // 0x140a0ceaf: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10569;

    // 0x140a0ceb6: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10807;

    // 0x140a0cef4: mov r10, r13
    r10 = v11936;

    // 0x140a0cef7: xor r10, rdx
    r10 = v12273;

    // 0x140a0cefe: mov rcx, r10
    rcx = v12284;

    // 0x140a0cf05: mov rbx, r10
    rbx = v12284;

    // 0x140a0cf19: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10964;

    // 0x140a0cf20: sub rbx, r10
    rbx = v12324;

    // 0x140a0cf2a: mov rax, qword ptr [rbp - 0x80]
    rax = v11619;

    // 0x140a0cf2e: mov rdx, rbx
    rdx = v12333;

    // 0x140a0cf34: sub rdx, rax
    rdx = v12356;

    // 0x140a0cf3a: sub rdx, r8
    rdx = v12372;

    // 0x140a0cf3d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8719;

    // 0x140a0cf44: add rcx, r10
    rcx = v12388;

    // 0x140a0cf51: add r12, rax
    r12 = v12409;

    // 0x140a0cf6f: add r12, rdx
    r12 = v12441;

    // 0x140a0cf79: mov r14, qword ptr [rbp - 0x68]
    r14 = v9028;

    // 0x140a0cf7d: mov rax, r14
    rax = v12482;

    // 0x140a0cf80: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8948;

    // 0x140a0cf87: and rax, r12
    rax = t111;

    // 0x140a0cf8a: add rax, rax
    rax = t112;

    // 0x140a0cf8d: lea rcx, [r14 + r12]
    rcx = t113;

    // 0x140a0cf91: mov rdx, rcx
    rdx = v12503;

    // 0x140a0cf94: sub rcx, rax
    rcx = t114;

    // 0x140a0cf97: mov rsi, r14
    rsi = v12482;

    // 0x140a0cf9a: mov r9, r14
    r9 = v12482;

    // 0x140a0cf9d: shr rsi, 0x25
    rsi = t115;

    // 0x140a0cfa1: mov rax, r12
    rax = v12486;

    // 0x140a0cfa4: shr rax, 0x25
    rax = t116;

    // 0x140a0cfa8: and esi, eax
    rsi = t117;

    // 0x140a0cfaa: mov r11, qword ptr [rbp - 0x28]
    r11 = v11234;

    // 0x140a0cfae: mov rdi, r11
    rdi = v12543;

    // 0x140a0cfb1: mov r10, qword ptr [rbp - 0x48]
    r10 = v8907;

    // 0x140a0cfb5: imul rdi, r10
    rdi = v12547;

    // 0x140a0cfc3: imul r14, rdi
    r14 = t118;

    // 0x140a0cfc7: mov r8, r12
    r8 = v12486;

    // 0x140a0cfd4: and r8, rbx
    r8 = t119;

    // 0x140a0cfd7: and rdx, rbx
    rdx = t120;

    // 0x140a0cfda: shr r9, 0x26
    r9 = t121;

    // 0x140a0cfde: mov rax, r12
    rax = v12486;

    // 0x140a0cfe1: shr rax, 0x26
    rax = t122;

    // 0x140a0cfe8: adc eax, r9d
    rax = t123;

    // 0x140a0cfeb: and rcx, rbx
    rcx = t124;

    // 0x140a0cff1: sbb eax, esi
    rax = t125;

    // 0x140a0cffd: imul rdx, rdi
    rdx = t126;

    // 0x140a0d001: shl rax, 0x26
    rax = t127;

    // 0x140a0d005: add rax, rcx
    rax = t128;

    // 0x140a0d008: mov rcx, rdx
    rcx = v12636;

    // 0x140a0d00b: sub rcx, r10
    rcx = t129;

    // 0x140a0d00e: add r14, r10
    r14 = t130;

    // 0x140a0d011: add rax, rcx
    rax = t131;

    // 0x140a0d014: mov r12, qword ptr [rbp - 0x40]
    r12 = v11256;

    // 0x140a0d01c: sub rdx, rax
    rdx = v12636;

    // 0x140a0d01f: add rcx, qword ptr [rbp - 0x30]
    rcx = v12657;

    // 0x140a0d023: sub rcx, rax
    rcx = v12695;

    // 0x140a0d026: add r14, rax
    r14 = v12665;

    // 0x140a0d029: mov rax, qword ptr [rbp - 0x18]
    rax = v11640;

    // 0x140a0d02d: or rax, qword ptr [rbp - 0x50]
    rax = v12719;

    // 0x140a0d035: imul rdx, rax
    rdx = v12687;

    // 0x140a0d039: sub rcx, rdx
    rcx = t132;

    // 0x140a0d03c: add r14, rdx
    r14 = t133;

    // 0x140a0d03f: mov rax, r15
    rax = v12266;

    // 0x140a0d046: mov rbx, qword ptr [rbp - 0x10]
    rbx = v12142;

    // 0x140a0d04a: or rax, rbx
    rax = v12772;

    // 0x140a0d051: imul rcx, rax
    rcx = v12743;

    // 0x140a0d055: add r14, rcx
    r14 = t134;

    // 0x140a0d066: mov rax, qword ptr [rbp - 0x140]
    rax = v8920;

    // 0x140a0d06d: mov rcx, rax
    rcx = v12817;

    // 0x140a0d070: imul rcx, rdx
    rcx = t135;

    // 0x140a0d074: mov rsi, r11
    rsi = v12543;

    // 0x140a0d077: or rsi, r12
    rsi = v12825;

    // 0x140a0d07e: mov r14, r12
    r14 = v12681;

    // 0x140a0d081: imul rsi, rax
    rsi = v12817;

    // 0x140a0d085: mov r11, rax
    r11 = v12817;

    // 0x140a0d096: imul rax, rsi
    rax = t136;

    // 0x140a0d09a: add rax, rcx
    rax = t137;

    // 0x140a0d0a1: imul rcx, rsi
    rcx = t138;

    // 0x140a0d0af: imul rdi, r11
    rdi = t139;

    // 0x140a0d0b3: imul r11, r9
    r11 = t140;

    // 0x140a0d0d2: mov r8, qword ptr [rbp - 0x38]
    r8 = v9577;

    // 0x140a0d0dc: add rdi, rcx
    rdi = t141;

    // 0x140a0d0df: add r11, rcx
    r11 = t142;

    // 0x140a0d0eb: mov r12, r13
    r12 = v12906;

    // 0x140a0d0f1: lea rcx, [r11 + r12]
    rcx = v12922;

    // 0x140a0d0f9: add r12, r11
    r12 = v12922;

    // 0x140a0d0fc: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12721;

    // 0x140a0d100: imul rdi, rsi
    rdi = v12914;

    // 0x140a0d104: add rax, rdi
    rax = t143;

    // 0x140a0d107: sub rcx, rdi
    rcx = t144;

    // 0x140a0d10a: sub r12, rdi
    r12 = t145;

    // 0x140a0d10d: imul rcx, rbx
    rcx = v12984;

    // 0x140a0d111: add rax, rcx
    rax = t146;

    // 0x140a0d114: sub r12, rcx
    r12 = t147;

    // 0x140a0d11b: add r12, rax
    r12 = v13004;

    // 0x140a0d12c: mov r9, qword ptr [rbp - 0x60]
    r9 = v8933;

    // 0x140a0d141: mov rdi, qword ptr [rbp - 0x118]
    rdi = v11120;

    // 0x140a0d14a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v9436;

    // 0x140a0d14e: or rbx, r14
    rbx = v12845;

    // 0x140a0d151: or rbx, rdi
    rbx = v13061;

    // 0x140a0d154: mov rdx, rbx
    rdx = v13077;

    // 0x140a0d15b: mov rdi, rdx
    rdi = v13086;

    // 0x140a0d16c: add rdi, rcx
    rdi = v13038;

    // 0x140a0d177: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9502;

    // 0x140a0d17e: add rcx, rdx
    rcx = v13114;

    // 0x140a0d181: add r9, rdx
    r9 = v13110;

    // 0x140a0d184: mov rax, r9
    rax = v13124;

    // 0x140a0d187: imul rcx, rsi
    rcx = v13116;

    // 0x140a0d191: mov r10, qword ptr [rbp - 0x48]
    r10 = v12774;

    // 0x140a0d195: imul rax, r10
    rax = v13146;

    // 0x140a0d1a0: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v11778;

    // 0x140a0d1b3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8935;

    // 0x140a0d1ba: mov r9, qword ptr [rbp - 0x130]
    r9 = v9677;

    // 0x140a0d1c1: sub rdi, r9
    rdi = t148;

    // 0x140a0d1db: or r11, r10
    r11 = v13154;

    // 0x140a0d1de: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8948;

    // 0x140a0d1e5: mov rax, qword ptr [rbp - 0x148]
    rax = v9310;

    // 0x140a0d1ec: sub rcx, rax
    rcx = t149;

    // 0x140a0d1ef: imul rcx, r11
    rcx = v13249;

    // 0x140a0d1f3: add rcx, rax
    rcx = t150;

    // 0x140a0d1fa: mov rax, rdi
    rax = v13196;

    // 0x140a0d1fd: imul rax, r11
    rax = v13280;

    // 0x140a0d201: add rax, r9
    rax = t151;

    // 0x140a0d20b: mov rcx, r9
    rcx = v13194;

    // 0x140a0d218: mov rdi, qword ptr [rbp - 0x160]
    rdi = v8974;

    // 0x140a0d21f: mov rdx, rdi
    rdx = v13309;

    // 0x140a0d222: imul rdx, rax
    rdx = t152;

    // 0x140a0d226: mov r14, qword ptr [rbp - 0xd8]
    r14 = v8987;

    // 0x140a0d22d: sub rcx, r14
    rcx = v13305;

    // 0x140a0d230: mov r8, qword ptr [rbp - 0x78]
    r8 = v12827;

    // 0x140a0d234: imul rcx, r8
    rcx = v13319;

    // 0x140a0d238: imul r8, rdi
    r8 = v13309;

    // 0x140a0d23c: mov r15, rdi
    r15 = v13309;

    // 0x140a0d24d: imul r9, r8
    r9 = t153;

    // 0x140a0d251: add r9, rdx
    r9 = t154;

    // 0x140a0d258: imul rdx, r8
    rdx = t155;

    // 0x140a0d266: mov r8, r15
    r8 = v13337;

    // 0x140a0d269: imul r10, r15
    r10 = t156;

    // 0x140a0d26d: imul r8, rdi
    r8 = t157;

    // 0x140a0d271: mov r15, r8
    r15 = v13369;

    // 0x140a0d292: add r10, rdx
    r10 = t158;

    // 0x140a0d295: add r15, rdx
    r15 = t159;

    // 0x140a0d298: lea rdx, [r15 + r8]
    rdx = t160;

    // 0x140a0d2a0: add r8, r15
    r8 = t161;

    // 0x140a0d2a3: mov r13, rsi
    r13 = v12970;

    // 0x140a0d2a6: imul r10, rsi
    r10 = v13401;

    // 0x140a0d2aa: add r9, r10
    r9 = t162;

    // 0x140a0d2ad: sub rdx, r10
    rdx = t163;

    // 0x140a0d2b0: sub r8, r10
    r8 = t164;

    // 0x140a0d2b3: imul rdx, qword ptr [rbp - 0x10]
    rdx = v13445;

    // 0x140a0d2b8: add r9, rdx
    r9 = t165;

    // 0x140a0d2bb: sub r8, rdx
    r8 = t166;

    // 0x140a0d2c3: add r8, r9
    r8 = v13465;

    // 0x140a0d2c6: mov r15, qword ptr [rbp - 0x68]
    r15 = v9028;

    // 0x140a0d2ca: mov esi, r15d
    rsi = t167;

    // 0x140a0d2cd: mov rax, r14
    rax = v13317;

    // 0x140a0d2d0: sub rsi, r14
    rsi = v13496;

    // 0x140a0d2d3: sub rsi, rcx
    rsi = t168;

    // 0x140a0d2d6: imul rsi, r13
    rsi = v13508;

    // 0x140a0d2da: add rsi, rcx
    rsi = t169;

    // 0x140a0d2dd: add rax, rsi
    rax = v13520;

    // 0x140a0d2e0: neg rsi
    rsi = t170;

    // 0x140a0d2e3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12774;

    // 0x140a0d2e7: imul rsi, rcx
    rsi = v13536;

    // 0x140a0d2eb: add rsi, rax
    rsi = t171;

    // 0x140a0d2fc: mov r10, qword ptr [rbp - 0xb0]
    r10 = v9000;

    // 0x140a0d303: imul rdx, r10
    rdx = t172;

    // 0x140a0d30b: mov rdi, rbx
    rdi = v13568;

    // 0x140a0d31c: add rdi, rdx
    rdi = v13564;

    // 0x140a0d323: mov rax, r10
    rax = v13562;

    // 0x140a0d326: imul rax, r9
    rax = t173;

    // 0x140a0d32a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9531;

    // 0x140a0d331: add rdx, rbx
    rdx = v13598;

    // 0x140a0d334: add rax, rbx
    rax = v13594;

    // 0x140a0d337: imul rdx, r13
    rdx = v13600;

    // 0x140a0d33b: mov rbx, r13
    rbx = v13431;

    // 0x140a0d33e: add rdi, rdx
    rdi = t174;

    // 0x140a0d341: sub rax, rdx
    rax = t175;

    // 0x140a0d344: imul rax, rcx
    rax = v13630;

    // 0x140a0d348: add rax, rdi
    rax = t176;

    // 0x140a0d352: mov rax, qword ptr [rbp - 0xc0]
    rax = v9002;

    // 0x140a0d359: mov rdx, qword ptr [rbp - 0x170]
    rdx = v9182;

    // 0x140a0d360: sub rax, rdx
    rax = t177;

    // 0x140a0d363: imul rax, r11
    rax = v13665;

    // 0x140a0d367: add rax, rdx
    rax = t178;

    // 0x140a0d371: mov rax, qword ptr [rbp - 0xc8]
    rax = v9015;

    // 0x140a0d378: mov rdx, qword ptr [rbp - 0x178]
    rdx = v9118;

    // 0x140a0d37f: sub rax, rdx
    rax = t179;

    // 0x140a0d382: imul rax, r11
    rax = v13700;

    // 0x140a0d386: add rax, rdx
    rax = t180;

    // 0x140a0d390: mov rax, r15
    rax = v13493;

    // 0x140a0d393: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9246;

    // 0x140a0d39a: sub rax, rdx
    rax = t181;

    // 0x140a0d39d: imul rax, r11
    rax = v13735;

    // 0x140a0d3a1: add rax, rdx
    rax = t182;

    // 0x140a0d3a8: mov rax, qword ptr [rbp - 0x28]
    rax = v11234;

    // 0x140a0d3ac: mov r15, qword ptr [rbp - 0x180]
    r15 = v9041;

    // 0x140a0d3b3: imul rax, r15
    rax = v13768;

    // 0x140a0d3c5: imul rdi, rax
    rdi = t183;

    // 0x140a0d3d7: imul r11, rax
    r11 = t184;

    // 0x140a0d3db: imul r10, r15
    r10 = t185;

    // 0x140a0d3df: add r10, r11
    r10 = t186;

    // 0x140a0d3e2: mov rax, qword ptr [rbp - 0x30]
    rax = v11477;

    // 0x140a0d3e6: lea r14, [r10 + rax]
    r14 = v13794;

    // 0x140a0d3f9: imul rax, r15
    rax = t187;

    // 0x140a0d3fd: sub r11, r14
    r11 = v13786;

    // 0x140a0d400: add r11, rax
    r11 = t188;

    // 0x140a0d40d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8948;

    // 0x140a0d414: mov rax, rcx
    rax = v13834;

    // 0x140a0d417: and rax, r13
    rax = t189;

    // 0x140a0d41a: add rax, rax
    rax = t190;

    // 0x140a0d41d: add r13, rcx
    r13 = t191;

    // 0x140a0d420: mov rdx, r13
    rdx = v13853;

    // 0x140a0d423: sub r13, rax
    r13 = t192;

    // 0x140a0d430: mov r9, rcx
    r9 = v13834;

    // 0x140a0d433: and r9, rax
    r9 = t193;

    // 0x140a0d436: and rdx, rax
    rdx = t194;

    // 0x140a0d439: and r13, rax
    r13 = t195;

    // 0x140a0d446: imul r15, rax
    r15 = t196;

    // 0x140a0d44a: imul r11, rbx
    r11 = v13824;

    // 0x140a0d44e: mov rax, rcx
    rax = v13834;

    // 0x140a0d451: shr rax, 0x22
    rax = t197;

    // 0x140a0d455: shr rcx, 0x21
    rcx = t198;

    // 0x140a0d459: and ecx, 0x3d474a3a
    rcx = t199;

    // 0x140a0d45f: mov rbx, rcx
    rbx = v13923;

    // 0x140a0d467: seta cl
    rcx = t200;

    // 0x140a0d46a: or ecx, ebx
    rcx = t201;

    // 0x140a0d46f: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7522;

    // 0x140a0d476: mov rbx, qword ptr [rbp - 0x88]
    rbx = v12463;

    // 0x140a0d480: mov r9, qword ptr [rbp - 0x80]
    r9 = v12796;

    // 0x140a0d48c: mov r9, qword ptr [rbp - 0x60]
    r9 = v13160;

    // 0x140a0d494: mov r9, qword ptr [rbp - 0xb8]
    r9 = v13286;

    // 0x140a0d49f: mov r9, qword ptr [rbp - 0x58]
    r9 = v13261;

    // 0x140a0d4b8: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v13642;

    // 0x140a0d4c6: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v13677;

    // 0x140a0d4d4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v13712;

    // 0x140a0d4e2: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13747;

    // 0x140a0d4ed: mov r12, rdx
    r12 = v13965;

    // 0x140a0d4f0: adc eax, 0
    rax = t202;

    // 0x140a0d4f3: sub eax, ecx
    rax = t203;

    // 0x140a0d4f5: add eax, 0x1ea3a51d
    rax = t204;

    // 0x140a0d4fa: shl rax, 0x22
    rax = t205;

    // 0x140a0d4fe: or rax, r13
    rax = t206;

    // 0x140a0d501: lea rdx, [r10 + rax]
    rdx = t207;

    // 0x140a0d50f: imul rax, rcx
    rax = t208;

    // 0x140a0d513: add rax, r10
    rax = t209;

    // 0x140a0d516: add rdi, r15
    rdi = t210;

    // 0x140a0d519: sub rdx, r14
    rdx = v14160;

    // 0x140a0d51c: sub rax, r14
    rax = v14168;

    // 0x140a0d51f: add rdi, r14
    rdi = v14176;

    // 0x140a0d522: sub rdx, r11
    rdx = t211;

    // 0x140a0d525: sub rax, r11
    rax = t212;

    // 0x140a0d528: add rdi, r11
    rdi = t213;

    // 0x140a0d52b: mov r11, qword ptr [rbp - 0x10]
    r11 = v12142;

    // 0x140a0d52f: imul rdx, r11
    rdx = v14208;

    // 0x140a0d533: sub rax, rdx
    rax = t214;

    // 0x140a0d536: add rdi, rdx
    rdi = t215;

    // 0x140a0d539: mov r10, qword ptr [rbp - 0x20]
    r10 = v12266;

    // 0x140a0d541: add rdi, rax
    rdi = v14246;

    // 0x140a0d556: sub rax, qword ptr [rbp - 0xd0]
    rax = v14279;

    // 0x140a0d55d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8719;

    // 0x140a0d564: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11568;

    // 0x140a0d56e: add rcx, qword ptr [rbp - 0x30]
    rcx = v14293;

    // 0x140a0d572: mov rsi, qword ptr [rbp - 0x28]
    rsi = v11234;

    // 0x140a0d576: imul rax, rsi
    rax = v14281;

    // 0x140a0d57d: mov rdi, rcx
    rdi = v14315;

    // 0x140a0d58d: mov r14, qword ptr [rbp - 0x18]
    r14 = v12721;

    // 0x140a0d591: imul rcx, r14
    rcx = v14327;

    // 0x140a0d595: mov rdi, qword ptr [rbp - 0x98]
    rdi = v12333;

    // 0x140a0d5ca: add rcx, rdi
    rcx = v14395;

    // 0x140a0d60e: mov rcx, rdx
    rcx = v14289;

    // 0x140a0d611: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8961;

    // 0x140a0d61b: add rcx, rax
    rcx = v14466;

    // 0x140a0d61e: mov rax, rcx
    rax = v14474;

    // 0x140a0d646: imul rax, rsi
    rax = v14513;

    // 0x140a0d65b: imul r9, rsi
    r9 = v14521;

    // 0x140a0d671: sub r9, rdx
    r9 = v14529;

    // 0x140a0d681: imul rsi, r14
    rsi = v14557;

    // 0x140a0d695: imul rdi, r11
    rdi = v14579;

    // 0x140a0d6a3: add rax, rdx
    rax = v14603;

    // 0x140a0d6ac: add rax, r9
    rax = v14627;

    // 0x140a0d6bc: pop rbp
    rbp = v8692;

    // 0x1403e4ac1: mov rsp, r12
    rsp = v14117;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13980;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13024;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14004;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14017;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14030;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13485;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13550;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14065;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8202;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v14078;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v14091;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14104;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14260;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400d1bba: mov rsi, rdx
    rsi = v14741;

    // 0x1400d1bbd: mov r14, rcx
    r14 = v14685;

    // 0x1400d1bca: imul rdx, rax
    rdx = t216;

    // 0x1400d1bce: mov r15, rdx
    r15 = v14873;

    // 0x1400d1bd1: shr r15, 0x20
    r15 = t217;

    // 0x1400d1bd5: mov rcx, rdx
    rcx = v14873;

    // 0x1400d1bd8: shr rcx, 0x3c
    rcx = t218;

    // 0x1400d1bdc: shr r15, cl
    r15 = t219;

    // 0x1400d1bdf: xor r15, rdx
    r15 = t220;

    // 0x1400d1be2: imul r15, rax
    r15 = t221;

    // 0x1400d1be6: xor r15, rsi
    r15 = t222;

    // 0x1400d1bf7: imul rcx, r15
    rcx = t223;

    // 0x1400d1c05: xor rdx, rcx
    rdx = t224;

    // 0x1400d1c11: mov rdi, r9
    rdi = v14715;

    // 0x1400d1c14: mov rbx, r8
    rbx = v14691;

    // 0x1400d1c21: movabs r12, 0xffffffffffff
    r12 = 0xffffffffffff;

    // 0x1400d1c35: imul rax, r15
    rax = t225;

    // 0x1400d1c40: neg rax
    rax = t226;

    // 0x1400d1c51: imul rax, r15
    rax = t227;

    // 0x1400d1c5c: neg rax
    rax = t228;

    // 0x1400d1c5f: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1400d1c6d: imul rax, r15
    rax = t229;

    // 0x1400d1c7b: xor r13, rsi
    r13 = t230;

    // 0x1400d1c7e: xor r13, rax
    r13 = t231;

    // 0x1400d1c81: mov r9, rcx
    r9 = v14969;

    // 0x1400d1c84: and r9, r12
    r9 = 0x0;

    // 0x1400d1c87: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400d1c8b: imul rbp, r15
    rbp = t232;

    // 0x1400d1c96: sub rax, rbp
    rax = t233;

    // 0x1400d1c99: mov r8, r13
    r8 = v15004;

    // 0x1400d1c9c: call rax
    rsp = 0x7fff001fef58;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t234;
    *(uint8_t*)0x7fff001fee4e = t235;
    *(uint8_t*)0x7fff001fee4d = t236;
    *(uint8_t*)0x7fff001fee4c = t237;
    *(uint8_t*)0x7fff001fee4b = t238;
    *(uint8_t*)0x7fff001fee4a = t239;
    *(uint8_t*)0x7fff001fee49 = t240;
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
    *(uint8_t*)0x7fff001fee77 = t241;
    *(uint8_t*)0x7fff001fee76 = t242;
    *(uint8_t*)0x7fff001fee75 = t243;
    *(uint8_t*)0x7fff001fee74 = t244;
    *(uint8_t*)0x7fff001fee73 = t245;
    *(uint8_t*)0x7fff001fee72 = t246;
    *(uint8_t*)0x7fff001fee71 = t247;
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
    *(uint8_t*)0x7fff001fee97 = t248;
    *(uint8_t*)0x7fff001fee96 = t249;
    *(uint8_t*)0x7fff001fee95 = t250;
    *(uint8_t*)0x7fff001fee94 = t251;
    *(uint8_t*)0x7fff001fee93 = t252;
    *(uint8_t*)0x7fff001fee92 = t253;
    *(uint8_t*)0x7fff001fee91 = t254;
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
    *(uint8_t*)0x7fff001feecf = t255;
    *(uint8_t*)0x7fff001feece = t256;
    *(uint8_t*)0x7fff001feecd = t257;
    *(uint8_t*)0x7fff001feecc = t258;
    *(uint8_t*)0x7fff001feecb = t259;
    *(uint8_t*)0x7fff001feeca = t260;
    *(uint8_t*)0x7fff001feec9 = t261;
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
    *(uint8_t*)0x7fff001fee27 = t262;
    *(uint8_t*)0x7fff001fee26 = t263;
    *(uint8_t*)0x7fff001fee25 = t264;
    *(uint8_t*)0x7fff001fee24 = t265;
    *(uint8_t*)0x7fff001fee23 = t266;
    *(uint8_t*)0x7fff001fee22 = t267;
    *(uint8_t*)0x7fff001fee21 = t268;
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
    *(uint8_t*)0x7fff001fef2f = t269;
    *(uint8_t*)0x7fff001fef2e = t270;
    *(uint8_t*)0x7fff001fef2d = t271;
    *(uint8_t*)0x7fff001fef2c = t272;
    *(uint8_t*)0x7fff001fef2b = t273;
    *(uint8_t*)0x7fff001fef2a = t274;
    *(uint8_t*)0x7fff001fef29 = t275;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t276;
    *(uint8_t*)0x7fff001fef3e = t277;
    *(uint8_t*)0x7fff001fef3d = t278;
    *(uint8_t*)0x7fff001fef3c = t279;
    *(uint8_t*)0x7fff001fef3b = t280;
    *(uint8_t*)0x7fff001fef3a = t281;
    *(uint8_t*)0x7fff001fef39 = t282;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t283;
    *(uint8_t*)0x7fff001fef46 = t284;
    *(uint8_t*)0x7fff001fef45 = t285;
    *(uint8_t*)0x7fff001fef44 = t286;
    *(uint8_t*)0x7fff001fef43 = t287;
    *(uint8_t*)0x7fff001fef42 = t288;
    *(uint8_t*)0x7fff001fef41 = t289;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t290;
    *(uint8_t*)0x7fff001fef66 = t291;
    *(uint8_t*)0x7fff001fef65 = t292;
    *(uint8_t*)0x7fff001fef64 = t293;
    *(uint8_t*)0x7fff001fef63 = t294;
    *(uint8_t*)0x7fff001fef62 = t295;
    *(uint8_t*)0x7fff001fef61 = t296;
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
    *(uint8_t*)0x7fff001fef97 = t297;
    *(uint8_t*)0x7fff001fef96 = t298;
    *(uint8_t*)0x7fff001fef95 = t299;
    *(uint8_t*)0x7fff001fef94 = t300;
    *(uint8_t*)0x7fff001fef93 = t301;
    *(uint8_t*)0x7fff001fef92 = t302;
    *(uint8_t*)0x7fff001fef91 = t303;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t304;
    *(uint8_t*)0x7fff001fef9e = t305;
    *(uint8_t*)0x7fff001fef9d = t306;
    *(uint8_t*)0x7fff001fef9c = t307;
    *(uint8_t*)0x7fff001fef9b = t308;
    *(uint8_t*)0x7fff001fef9a = t309;
    *(uint8_t*)0x7fff001fef99 = t310;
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
    *(uint8_t*)0x7fff001fefb7 = t311;
    *(uint8_t*)0x7fff001fefb6 = t312;
    *(uint8_t*)0x7fff001fefb5 = t313;
    *(uint8_t*)0x7fff001fefb4 = t314;
    *(uint8_t*)0x7fff001fefb3 = t315;
    *(uint8_t*)0x7fff001fefb2 = t316;
    *(uint8_t*)0x7fff001fefb1 = t317;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404542d7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e5c2f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e5c30a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416b4d71: push rbp
    *(uint8_t*)0x7fff001fee37 = t290;
    *(uint8_t*)0x7fff001fee36 = t291;
    *(uint8_t*)0x7fff001fee35 = t292;
    *(uint8_t*)0x7fff001fee34 = t293;
    *(uint8_t*)0x7fff001fee33 = t294;
    *(uint8_t*)0x7fff001fee32 = t295;
    *(uint8_t*)0x7fff001fee31 = t296;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416b4dd7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2853;

    // 0x1416b4e38: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2885;

    // 0x1416b4e61: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2944;

    // 0x1416b4eb4: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b4ecf: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3143;

    // 0x1416b4ee0: cmp r13, rdi
    *(bytes<0>*)<sym> = 0xf7c0c99cd91d45b6;

    // 0x1416b4ee3: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x1416b4ef5: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v3199;

    // 0x1416b4f1c: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1416b4f2b: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t318;
    *(uint8_t*)0x7fff001fece6 = t319;
    *(uint8_t*)0x7fff001fece5 = t320;
    *(uint8_t*)0x7fff001fece4 = t321;
    *(uint8_t*)0x7fff001fece3 = t322;
    *(uint8_t*)0x7fff001fece2 = t323;
    *(uint8_t*)0x7fff001fece1 = t324;
    *(uint64_t*)0x7fff001fece0 = v3281;

    // 0x1416b4f3a: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t325;
    *(uint8_t*)0x7fff001fecde = t326;
    *(uint8_t*)0x7fff001fecdd = t327;
    *(uint8_t*)0x7fff001fecdc = t328;
    *(uint8_t*)0x7fff001fecdb = t329;
    *(uint8_t*)0x7fff001fecda = t330;
    *(uint8_t*)0x7fff001fecd9 = t331;
    *(uint64_t*)0x7fff001fecd8 = v3300;

    // 0x1416b4f48: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3327;

    // 0x1416b4f54: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t332;
    *(uint8_t*)0x7fff001fedee = t333;
    *(uint8_t*)0x7fff001feded = t334;
    *(uint8_t*)0x7fff001fedec = t335;
    *(uint8_t*)0x7fff001fedeb = t336;
    *(uint8_t*)0x7fff001fedea = t337;
    *(uint8_t*)0x7fff001fede9 = t338;
    *(uint64_t*)0x7fff001fede8 = v3340;

    // 0x1416b4f5d: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t339;
    *(uint8_t*)0x7fff001fee1e = t340;
    *(uint8_t*)0x7fff001fee1d = t341;
    *(uint8_t*)0x7fff001fee1c = t342;
    *(uint8_t*)0x7fff001fee1b = t343;
    *(uint8_t*)0x7fff001fee1a = t344;
    *(uint8_t*)0x7fff001fee19 = t345;
    *(uint64_t*)0x7fff001fee18 = v3353;

    // 0x1416b4f66: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v3366;

    // 0x1416b4f72: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t346;
    *(uint8_t*)0x7fff001fed06 = t347;
    *(uint8_t*)0x7fff001fed05 = t348;
    *(uint8_t*)0x7fff001fed04 = t349;
    *(uint8_t*)0x7fff001fed03 = t350;
    *(uint8_t*)0x7fff001fed02 = t351;
    *(uint8_t*)0x7fff001fed01 = t352;
    *(uint64_t*)0x7fff001fed00 = v3379;

    // 0x1416b4f81: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t353;
    *(uint8_t*)0x7fff001fed16 = t354;
    *(uint8_t*)0x7fff001fed15 = t355;
    *(uint8_t*)0x7fff001fed14 = t356;
    *(uint8_t*)0x7fff001fed13 = t357;
    *(uint8_t*)0x7fff001fed12 = t358;
    *(uint8_t*)0x7fff001fed11 = t359;
    *(uint64_t*)0x7fff001fed10 = v3392;

    // 0x1416b4f90: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3405;

    // 0x1416b4f9f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t360;
    *(uint8_t*)0x7fff001fed0e = t361;
    *(uint8_t*)0x7fff001fed0d = t362;
    *(uint8_t*)0x7fff001fed0c = t363;
    *(uint8_t*)0x7fff001fed0b = t364;
    *(uint8_t*)0x7fff001fed0a = t365;
    *(uint8_t*)0x7fff001fed09 = t366;
    *(uint64_t*)0x7fff001fed08 = v3418;

    // 0x1416b4fae: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t367;
    *(uint8_t*)0x7fff001fecf6 = t368;
    *(uint8_t*)0x7fff001fecf5 = t369;
    *(uint8_t*)0x7fff001fecf4 = t370;
    *(uint8_t*)0x7fff001fecf3 = t371;
    *(uint8_t*)0x7fff001fecf2 = t372;
    *(uint8_t*)0x7fff001fecf1 = t373;
    *(uint64_t*)0x7fff001fecf0 = v3431;

    // 0x1416b4fbd: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t374;
    *(uint8_t*)0x7fff001fecee = t375;
    *(uint8_t*)0x7fff001feced = t376;
    *(uint8_t*)0x7fff001fecec = t377;
    *(uint8_t*)0x7fff001feceb = t378;
    *(uint8_t*)0x7fff001fecea = t379;
    *(uint8_t*)0x7fff001fece9 = t380;
    *(uint64_t*)0x7fff001fece8 = v3444;

    // 0x1416b4fed: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b500b: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b5073: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v3522;

    // 0x1416b507e: cmp edi, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b5092: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b5115: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3651;

    // 0x1416b513e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3919;

    // 0x1416b514f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3804;

    // 0x1416b5160: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3968;

    // 0x1416b518e: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x1416b51b6: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v4081;

    // 0x1416b51c7: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4103;

    // 0x1416b51d9: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v4123;

    // 0x1416b5208: cmp edi, 0x12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b521b: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416b52ac: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4179;

    // 0x1416b52d8: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v4446;

    // 0x1416b52f6: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4486;

    // 0x1416b5348: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4590;

    // 0x1416b5359: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4612;

    // 0x1416b537a: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3649;

    // 0x1416b5417: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4835;

    // 0x1416b5435: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v4875;

    // 0x1416b54a6: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5000;

    // 0x1416b54bd: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5022;

    // 0x1416b5553: mov qword ptr [rbp - 0x110], r15
    *(uint64_t*)0x7fff001fed20 = v5217;

    // 0x1416b5564: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v5246;

    // 0x1416b564f: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4682;

    // 0x1416b5685: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6fa45786021e98f4;

    // 0x1416b56be: mov qword ptr [rcx + r14], rdi
    *(uint64_t*)0x7fff001fedb8 = v5116;

    // 0x1416b56c8: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5646;

    // 0x1416b56d6: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v5677;

    // 0x1416b5724: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v5774;

    // 0x1416b5776: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v5877;

    // 0x1416b589c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6196;

    // 0x1416b592a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6384;

    // 0x1416b59ec: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v6247;

    // 0x1416b59f6: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6682;

    // 0x1416b5a12: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v6729;

    // 0x1416b5abd: mov eax, r9d
    *(bytes<0>*)<sym> = t381;

    // 0x1416b5ac0: and eax, 0x731a0d6
    *(bytes<0>*)<sym> = t382;

    // 0x1416b5ac5: add eax, eax
    *(bytes<0>*)<sym> = t383;

    // 0x1416b5acc: lea ebx, [r9 + rcx]
    *(bytes<0>*)<sym> = t384;

    // 0x1416b5ad5: and ebx, edx
    *(bytes<0>*)<sym> = t385;

    // 0x1416b5ad7: neg eax
    *(bytes<0>*)<sym> = t386;

    // 0x1416b5ad9: lea esi, [r9 + rax]
    *(bytes<0>*)<sym> = t387;

    // 0x1416b5add: add esi, 0xf31a0d6
    *(bytes<0>*)<sym> = t388;

    // 0x1416b5ae3: and esi, edx
    *(bytes<0>*)<sym> = t389;

    // 0x1416b5af9: and r13d, 0x88a39dd
    *(bytes<0>*)<sym> = t390;

    // 0x1416b5b02: cmp ebx, ecx
    *(bytes<0>*)<sym> = t391;

    // 0x1416b5b0a: cmp esi, ebx
    *(bytes<0>*)<sym> = t392;

    // 0x1416b5b0f: add edx, edi
    *(bytes<0>*)<sym> = t393;

    // 0x1416b5b17: lea ecx, [rdx + r14]
    *(bytes<0>*)<sym> = t394;

    // 0x1416b5b1d: sub ecx, r13d
    *(bytes<0>*)<sym> = t395;

    // 0x1416b5b20: sub ecx, eax
    *(bytes<0>*)<sym> = t396;

    // 0x1416b5b2c: and ebx, r10d
    *(bytes<0>*)<sym> = t397;

    // 0x1416b5b2f: and r8d, r10d
    *(bytes<0>*)<sym> = t398;

    // 0x1416b5b4b: cmp ebx, r14d
    *(bytes<0>*)<sym> = t399;

    // 0x1416b5b52: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t400;

    // 0x1416b5b61: cmp r8d, ebx
    *(bytes<0>*)<sym> = t401;

    // 0x1416b5b67: add r13d, eax
    *(bytes<0>*)<sym> = t402;

    // 0x1416b5b6a: neg r13d
    *(bytes<0>*)<sym> = t403;

    // 0x1416b5b6d: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = t404;

    // 0x1416b5b8a: movzx eax, dil
    *(bytes<0>*)<sym> = t405;
    *(bytes<0>*)<sym> = t406;

    // 0x1416b5bd7: mov eax, edx
    *(bytes<0>*)<sym> = t407;

    // 0x1416b5bde: and eax, ebx
    *(bytes<0>*)<sym> = t408;

    // 0x1416b5be0: lea edi, [rdx + 0x23e]
    *(bytes<0>*)<sym> = t409;

    // 0x1416b5be6: and edi, ebx
    *(bytes<0>*)<sym> = t410;

    // 0x1416b5bf2: mov edx, ecx
    *(bytes<0>*)<sym> = t411;

    // 0x1416b5bf4: and edx, ebx
    *(bytes<0>*)<sym> = t412;

    // 0x1416b5bf6: cmp edi, eax
    *(bytes<0>*)<sym> = t413;

    // 0x1416b5bf8: adc ecx, 0
    *(bytes<0>*)<sym> = t414;

    // 0x1416b5bfb: and ebx, ecx
    *(bytes<0>*)<sym> = t415;

    // 0x1416b5c08: cmp ebx, edx
    *(bytes<0>*)<sym> = t416;

    // 0x1416b5c15: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v7465;

    // 0x1416b5c18: mov qword ptr [rax + 8], r11
    *(uint8_t*)0x7fff001fee4f = t417;
    *(uint8_t*)0x7fff001fee4e = t418;
    *(uint8_t*)0x7fff001fee4d = t419;
    *(uint8_t*)0x7fff001fee4c = t420;
    *(uint8_t*)0x7fff001fee4b = t421;
    *(uint8_t*)0x7fff001fee4a = t422;
    *(uint8_t*)0x7fff001fee49 = t423;
    *(uint64_t*)0x7fff001fee48 = v6640;

    // 0x1416b5c1c: mov qword ptr [rax + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t424;
    *(uint8_t*)0x7fff001fee76 = t425;
    *(uint8_t*)0x7fff001fee75 = t426;
    *(uint8_t*)0x7fff001fee74 = t427;
    *(uint8_t*)0x7fff001fee73 = t428;
    *(uint8_t*)0x7fff001fee72 = t429;
    *(uint8_t*)0x7fff001fee71 = t430;
    *(uint64_t*)0x7fff001fee70 = v6767;

    // 0x1416b5c20: mov qword ptr [rax + 0x48], r12
    *(uint64_t*)0x7fff001fee88 = v6916;

    // 0x1416b5c24: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t431;
    *(uint8_t*)0x7fff001fef2e = t432;
    *(uint8_t*)0x7fff001fef2d = t433;
    *(uint8_t*)0x7fff001fef2c = t434;
    *(uint8_t*)0x7fff001fef2b = t435;
    *(uint8_t*)0x7fff001fef2a = t436;
    *(uint8_t*)0x7fff001fef29 = t437;
    *(uint64_t*)0x7fff001fef28 = v7353;

    // 0x1416b5c35: movzx edx, sil
    *(bytes<0>*)<sym> = t438;
    *(bytes<0>*)<sym> = t439;

    // 0x1416b5e42: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t440;
    *(uint8_t*)0x7fff001fef3e = t441;
    *(uint8_t*)0x7fff001fef3d = t442;
    *(uint8_t*)0x7fff001fef3c = t443;
    *(uint8_t*)0x7fff001fef3b = t444;
    *(uint8_t*)0x7fff001fef3a = t445;
    *(uint8_t*)0x7fff001fef39 = t446;
    *(uint64_t*)0x7fff001fef38 = v8137;

    // 0x1416b5e73: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t447;
    *(uint8_t*)0x7fff001fef46 = t448;
    *(uint8_t*)0x7fff001fef45 = t449;
    *(uint8_t*)0x7fff001fef44 = t450;
    *(uint8_t*)0x7fff001fef43 = t451;
    *(uint8_t*)0x7fff001fef42 = t452;
    *(uint8_t*)0x7fff001fef41 = t453;
    *(uint64_t*)0x7fff001fef40 = v8202;

    // 0x1416b5eab: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t454;
    *(uint8_t*)0x7fff001fef66 = t455;
    *(uint8_t*)0x7fff001fef65 = t456;
    *(uint8_t*)0x7fff001fef64 = t457;
    *(uint8_t*)0x7fff001fef63 = t458;
    *(uint8_t*)0x7fff001fef62 = t459;
    *(uint8_t*)0x7fff001fef61 = t460;
    *(uint64_t*)0x7fff001fef60 = v8262;

    // 0x1416b5ec4: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t461;
    *(uint8_t*)0x7fff001fefb6 = t462;
    *(uint8_t*)0x7fff001fefb5 = t463;
    *(uint8_t*)0x7fff001fefb4 = t464;
    *(uint8_t*)0x7fff001fefb3 = t465;
    *(uint8_t*)0x7fff001fefb2 = t466;
    *(uint8_t*)0x7fff001fefb1 = t467;
    *(uint64_t*)0x7fff001fefb0 = v8295;

    // 0x1416b5f74: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8478;

    // 0x140a0c2b4: push rbp
    *(uint8_t*)0x7fff001fee37 = t468;
    *(uint8_t*)0x7fff001fee36 = t469;
    *(uint8_t*)0x7fff001fee35 = t470;
    *(uint8_t*)0x7fff001fee34 = t471;
    *(uint8_t*)0x7fff001fee33 = t472;
    *(uint8_t*)0x7fff001fee32 = t473;
    *(uint8_t*)0x7fff001fee31 = t474;
    *(uint64_t*)0x7fff001fee30 = v8692;

    // 0x140a0c2c3: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xe5;
    *(uint8_t*)0x7fff001fed4e = 0x87;
    *(uint8_t*)0x7fff001fed4d = 0x9f;
    *(uint8_t*)0x7fff001fed4c = 0xfe;
    *(uint8_t*)0x7fff001fed4b = 0x95;
    *(uint8_t*)0x7fff001fed4a = 0xb3;
    *(uint8_t*)0x7fff001fed49 = 0xc1;
    *(uint64_t*)0x7fff001fed48 = v8719;

    // 0x140a0c2f3: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x275f00a16b375a12;

    // 0x140a0c308: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4ceaa44d32a81250;

    // 0x140a0c311: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8783;

    // 0x140a0c31f: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x4ceaa44d32a8124f;

    // 0x140a0c328: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140a0c331: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8764;

    // 0x140a0c37b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t475;
    *(uint8_t*)0x7fff001fedee = t476;
    *(uint8_t*)0x7fff001feded = t477;
    *(uint8_t*)0x7fff001fedec = t478;
    *(uint8_t*)0x7fff001fedeb = t479;
    *(uint8_t*)0x7fff001fedea = t480;
    *(uint8_t*)0x7fff001fede9 = t481;
    *(uint64_t*)0x7fff001fede8 = v8907;

    // 0x140a0c384: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t482;
    *(uint8_t*)0x7fff001fecf6 = t483;
    *(uint8_t*)0x7fff001fecf5 = t484;
    *(uint8_t*)0x7fff001fecf4 = t485;
    *(uint8_t*)0x7fff001fecf3 = t486;
    *(uint8_t*)0x7fff001fecf2 = t487;
    *(uint8_t*)0x7fff001fecf1 = t488;
    *(uint64_t*)0x7fff001fecf0 = v8920;

    // 0x140a0c395: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t489;
    *(uint8_t*)0x7fff001fed7e = t490;
    *(uint8_t*)0x7fff001fed7d = t491;
    *(uint8_t*)0x7fff001fed7c = t492;
    *(uint8_t*)0x7fff001fed7b = t493;
    *(uint8_t*)0x7fff001fed7a = t494;
    *(uint8_t*)0x7fff001fed79 = t495;
    *(uint64_t*)0x7fff001fed78 = v8935;

    // 0x140a0c3a4: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t496;
    *(uint8_t*)0x7fff001fed8e = t497;
    *(uint8_t*)0x7fff001fed8d = t498;
    *(uint8_t*)0x7fff001fed8c = t499;
    *(uint8_t*)0x7fff001fed8b = t500;
    *(uint8_t*)0x7fff001fed8a = t501;
    *(uint8_t*)0x7fff001fed89 = t502;
    *(uint64_t*)0x7fff001fed88 = v8948;

    // 0x140a0c3b3: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v8961;

    // 0x140a0c3c2: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t503;
    *(uint8_t*)0x7fff001fecd6 = t504;
    *(uint8_t*)0x7fff001fecd5 = t505;
    *(uint8_t*)0x7fff001fecd4 = t506;
    *(uint8_t*)0x7fff001fecd3 = t507;
    *(uint8_t*)0x7fff001fecd2 = t508;
    *(uint8_t*)0x7fff001fecd1 = t509;
    *(uint64_t*)0x7fff001fecd0 = v8974;

    // 0x140a0c3d1: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8987;

    // 0x140a0c3e8: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t510;
    *(uint8_t*)0x7fff001fed76 = t511;
    *(uint8_t*)0x7fff001fed75 = t512;
    *(uint8_t*)0x7fff001fed74 = t513;
    *(uint8_t*)0x7fff001fed73 = t514;
    *(uint8_t*)0x7fff001fed72 = t515;
    *(uint8_t*)0x7fff001fed71 = t516;
    *(uint64_t*)0x7fff001fed70 = v9002;

    // 0x140a0c3f7: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t517;
    *(uint8_t*)0x7fff001fed6e = t518;
    *(uint8_t*)0x7fff001fed6d = t519;
    *(uint8_t*)0x7fff001fed6c = t520;
    *(uint8_t*)0x7fff001fed6b = t521;
    *(uint8_t*)0x7fff001fed6a = t522;
    *(uint8_t*)0x7fff001fed69 = t523;
    *(uint64_t*)0x7fff001fed68 = v9015;

    // 0x140a0c406: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t524;
    *(uint8_t*)0x7fff001fedce = t525;
    *(uint8_t*)0x7fff001fedcd = t526;
    *(uint8_t*)0x7fff001fedcc = t527;
    *(uint8_t*)0x7fff001fedcb = t528;
    *(uint8_t*)0x7fff001fedca = t529;
    *(uint8_t*)0x7fff001fedc9 = t530;
    *(uint64_t*)0x7fff001fedc8 = v9028;

    // 0x140a0c412: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t531;
    *(uint8_t*)0x7fff001fecb6 = t532;
    *(uint8_t*)0x7fff001fecb5 = t533;
    *(uint8_t*)0x7fff001fecb4 = t534;
    *(uint8_t*)0x7fff001fecb3 = t535;
    *(uint8_t*)0x7fff001fecb2 = t536;
    *(uint8_t*)0x7fff001fecb1 = t537;
    *(uint64_t*)0x7fff001fecb0 = v9041;

    // 0x140a0c423: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fedc7 = 0xd7;
    *(uint8_t*)0x7fff001fedc6 = 0x8d;
    *(uint8_t*)0x7fff001fedc5 = 0x71;
    *(uint8_t*)0x7fff001fedc4 = 0x94;
    *(uint8_t*)0x7fff001fedc3 = 0x71;
    *(uint8_t*)0x7fff001fedc2 = 0xe7;
    *(uint8_t*)0x7fff001fedc1 = 0xc3;
    *(uint64_t*)0x7fff001fedc0 = v8899;

    // 0x140a0c45f: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0xd7;
    *(uint8_t*)0x7fff001fecbe = 0x8d;
    *(uint8_t*)0x7fff001fecbd = 0x71;
    *(uint8_t*)0x7fff001fecbc = 0x94;
    *(uint8_t*)0x7fff001fecbb = 0x71;
    *(uint8_t*)0x7fff001fecba = 0xe7;
    *(uint8_t*)0x7fff001fecb9 = 0xc3;
    *(uint64_t*)0x7fff001fecb8 = v9118;

    // 0x140a0c49e: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xd7;
    *(uint8_t*)0x7fff001fecc6 = 0x8d;
    *(uint8_t*)0x7fff001fecc5 = 0x71;
    *(uint8_t*)0x7fff001fecc4 = 0x94;
    *(uint8_t*)0x7fff001fecc3 = 0x71;
    *(uint8_t*)0x7fff001fecc2 = 0xe7;
    *(uint8_t*)0x7fff001fecc1 = 0xc3;
    *(uint64_t*)0x7fff001fecc0 = v9182;

    // 0x140a0c4dd: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xd7;
    *(uint8_t*)0x7fff001fecce = 0x8d;
    *(uint8_t*)0x7fff001feccd = 0x71;
    *(uint8_t*)0x7fff001feccc = 0x94;
    *(uint8_t*)0x7fff001feccb = 0x71;
    *(uint8_t*)0x7fff001fecca = 0xe7;
    *(uint8_t*)0x7fff001fecc9 = 0xc3;
    *(uint64_t*)0x7fff001fecc8 = v9246;

    // 0x140a0c51c: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xd7;
    *(uint8_t*)0x7fff001fecee = 0x8d;
    *(uint8_t*)0x7fff001feced = 0x71;
    *(uint8_t*)0x7fff001fecec = 0x94;
    *(uint8_t*)0x7fff001feceb = 0x71;
    *(uint8_t*)0x7fff001fecea = 0xe7;
    *(uint8_t*)0x7fff001fece9 = 0xc3;
    *(uint64_t*)0x7fff001fece8 = v9310;

    // 0x140a0c580: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x7e7511c302e107cf;

    // 0x140a0c586: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9436;

    // 0x140a0c596: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7e7511c302e107d0;

    // 0x140a0c59f: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v9466;

    // 0x140a0c5b8: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v8933;

    // 0x140a0c5ca: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x2e;
    *(uint8_t*)0x7fff001fecfe = 0x11;
    *(uint8_t*)0x7fff001fecfd = 0x19;
    *(uint8_t*)0x7fff001fecfc = 0xc5;
    *(uint8_t*)0x7fff001fecfb = 0x3b;
    *(uint8_t*)0x7fff001fecfa = 0x28;
    *(uint8_t*)0x7fff001fecf9 = 0xa7;
    *(uint64_t*)0x7fff001fecf8 = v9502;

    // 0x140a0c5f1: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t538;
    *(uint8_t*)0x7fff001fece6 = t539;
    *(uint8_t*)0x7fff001fece5 = t540;
    *(uint8_t*)0x7fff001fece4 = t541;
    *(uint8_t*)0x7fff001fece3 = t542;
    *(uint8_t*)0x7fff001fece2 = t543;
    *(uint8_t*)0x7fff001fece1 = t544;
    *(uint64_t*)0x7fff001fece0 = v9531;

    // 0x140a0c5fb: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v8732;

    // 0x140a0c66a: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0xd7;
    *(uint8_t*)0x7fff001fed06 = 0x8d;
    *(uint8_t*)0x7fff001fed05 = 0x71;
    *(uint8_t*)0x7fff001fed04 = 0x94;
    *(uint8_t*)0x7fff001fed03 = 0x71;
    *(uint8_t*)0x7fff001fed02 = 0xe7;
    *(uint8_t*)0x7fff001fed01 = 0xc3;
    *(uint64_t*)0x7fff001fed00 = v9677;

    // 0x140a0c67e: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t545;
    *(uint8_t*)0x7fff001fed86 = t546;
    *(uint8_t*)0x7fff001fed85 = t547;
    *(uint8_t*)0x7fff001fed84 = t548;
    *(uint8_t*)0x7fff001fed83 = t549;
    *(uint8_t*)0x7fff001fed82 = t550;
    *(uint8_t*)0x7fff001fed81 = t551;
    *(uint64_t*)0x7fff001fed80 = v9000;

    // 0x140a0c69a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x140a0c69d: adc ebx, edi
    *(bytes<0>*)<sym> = t553;

    // 0x140a0c6b0: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9770;

    // 0x140a0c6c1: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xbb;
    *(uint8_t*)0x7fff001fedfe = 0xe5;
    *(uint8_t*)0x7fff001fedfd = 0x29;
    *(uint8_t*)0x7fff001fedfc = 0xfc;
    *(uint8_t*)0x7fff001fedfb = 0xc5;
    *(uint8_t*)0x7fff001fedfa = 0xf4;
    *(uint8_t*)0x7fff001fedf9 = 0x27;
    *(uint64_t*)0x7fff001fedf8 = v9577;

    // 0x140a0c6d5: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9819;

    // 0x140a0c705: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v7522;

    // 0x140a0c74c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v9838;

    // 0x140a0c77f: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v9938;

    // 0x140a0c801: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x54ae371678bb8c0a;

    // 0x140a0c81a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10202;

    // 0x140a0c8d3: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v10428;

    // 0x140a0c95f: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v10569;

    // 0x140a0ca2c: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v10807;

    // 0x140a0ca77: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8fc47693b0f98f36;

    // 0x140a0cb32: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11120;

    // 0x140a0cb78: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf7;
    *(uint8_t*)0x7fff001fed26 = 0xff;
    *(uint8_t*)0x7fff001fed25 = 0xbd;
    *(uint8_t*)0x7fff001fed24 = 0xda;
    *(uint8_t*)0x7fff001fed23 = 0xb7;
    *(uint8_t*)0x7fff001fed22 = 0x5e;
    *(uint8_t*)0x7fff001fed21 = 0x9b;
    *(uint64_t*)0x7fff001fed20 = v11200;

    // 0x140a0cb8d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11234;

    // 0x140a0cb98: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11256;

    // 0x140a0cc45: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xca;
    *(uint8_t*)0x7fff001fed36 = 0x20;
    *(uint8_t*)0x7fff001fed35 = 0x91;
    *(uint8_t*)0x7fff001fed34 = 0x22;
    *(uint8_t*)0x7fff001fed33 = 0xd;
    *(uint8_t*)0x7fff001fed32 = 0x5a;
    *(uint8_t*)0x7fff001fed31 = 0xbf;
    *(uint64_t*)0x7fff001fed30 = v11453;

    // 0x140a0cc8e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x55;
    *(uint8_t*)0x7fff001fed2e = 0x7c;
    *(uint8_t*)0x7fff001fed2d = 0x32;
    *(uint8_t*)0x7fff001fed2c = 0x7d;
    *(uint8_t*)0x7fff001fed2b = 0xf2;
    *(uint8_t*)0x7fff001fed2a = 0x60;
    *(uint8_t*)0x7fff001fed29 = 0x20;
    *(uint64_t*)0x7fff001fed28 = v11535;

    // 0x140a0cc95: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10964;

    // 0x140a0cca2: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11568;

    // 0x140a0ccc7: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v11619;

    // 0x140a0ccd8: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11640;

    // 0x140a0cd09: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11477;

    // 0x140a0cd41: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x8c;
    *(uint8_t*)0x7fff001fed3e = 0x30;
    *(uint8_t*)0x7fff001fed3d = 0x66;
    *(uint8_t*)0x7fff001fed3c = 0x36;
    *(uint8_t*)0x7fff001fed3b = 0x8e;
    *(uint8_t*)0x7fff001fed3a = 0x43;
    *(uint8_t*)0x7fff001fed39 = 0xf5;
    *(uint64_t*)0x7fff001fed38 = v11778;

    // 0x140a0cd7a: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11842;

    // 0x140a0cd88: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0xf6;
    *(uint8_t*)0x7fff001fed16 = 0x23;
    *(uint8_t*)0x7fff001fed15 = 0x65;
    *(uint8_t*)0x7fff001fed14 = 0xc;
    *(uint8_t*)0x7fff001fed13 = 0x3;
    *(uint8_t*)0x7fff001fed12 = 0xaa;
    *(uint8_t*)0x7fff001fed11 = 0x50;
    *(uint64_t*)0x7fff001fed10 = v11871;

    // 0x140a0cdab: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v11913;

    // 0x140a0ce75: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12142;

    // 0x140a0cebd: mov qword ptr [rdi + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xd;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v12210;

    // 0x140a0ced7: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x75ffa6012628a336;

    // 0x140a0cf23: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0xcc;
    *(uint8_t*)0x7fff001fed9e = 0x38;
    *(uint8_t*)0x7fff001fed9d = 0x1e;
    *(uint8_t*)0x7fff001fed9c = 0xf4;
    *(uint8_t*)0x7fff001fed9b = 0x16;
    *(uint8_t*)0x7fff001fed9a = 0x8e;
    *(uint8_t*)0x7fff001fed99 = 0x85;
    *(uint64_t*)0x7fff001fed98 = v12333;

    // 0x140a0cf47: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xe5;
    *(uint8_t*)0x7fff001feda6 = 0x87;
    *(uint8_t*)0x7fff001feda5 = 0x9f;
    *(uint8_t*)0x7fff001feda4 = 0xfe;
    *(uint8_t*)0x7fff001feda3 = 0x95;
    *(uint8_t*)0x7fff001feda2 = 0xb3;
    *(uint8_t*)0x7fff001feda1 = 0xc1;
    *(uint64_t*)0x7fff001feda0 = v12390;

    // 0x140a0cf72: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x2e;
    *(uint8_t*)0x7fff001fedae = 0x83;
    *(uint8_t*)0x7fff001fedad = 0xc5;
    *(uint8_t*)0x7fff001fedac = 0x79;
    *(uint8_t*)0x7fff001fedab = 0x7;
    *(uint8_t*)0x7fff001fedaa = 0x24;
    *(uint8_t*)0x7fff001feda9 = 0x48;
    *(uint64_t*)0x7fff001feda8 = v12463;

    // 0x140a0cfa8: and esi, eax
    *(bytes<0>*)<sym> = t554;

    // 0x140a0cfe5: cmp rdx, r8
    *(bytes<0>*)<sym> = t555;

    // 0x140a0cfe8: adc eax, r9d
    *(bytes<0>*)<sym> = t556;

    // 0x140a0cfee: cmp rdx, rcx
    *(bytes<0>*)<sym> = t557;

    // 0x140a0cff1: sbb eax, esi
    *(bytes<0>*)<sym> = t558;

    // 0x140a0d031: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12721;

    // 0x140a0d042: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12266;

    // 0x140a0d04d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12774;

    // 0x140a0d058: mov qword ptr [rbp - 0x80], r14
    *(uint8_t*)0x7fff001fedb7 = t559;
    *(uint8_t*)0x7fff001fedb6 = t560;
    *(uint8_t*)0x7fff001fedb5 = t561;
    *(uint8_t*)0x7fff001fedb4 = t562;
    *(uint8_t*)0x7fff001fedb3 = t563;
    *(uint8_t*)0x7fff001fedb2 = t564;
    *(uint8_t*)0x7fff001fedb1 = t565;
    *(uint64_t*)0x7fff001fedb0 = v12796;

    // 0x140a0d07a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12827;

    // 0x140a0d136: cmp qword ptr [rbp - 0x110], 0
    *(bytes<0>*)<sym> = v11200;

    // 0x140a0d19c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v13160;

    // 0x140a0d1f6: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t566;
    *(uint8_t*)0x7fff001fedde = t567;
    *(uint8_t*)0x7fff001feddd = t568;
    *(uint8_t*)0x7fff001feddc = t569;
    *(uint8_t*)0x7fff001feddb = t570;
    *(uint8_t*)0x7fff001fedda = t571;
    *(uint8_t*)0x7fff001fedd9 = t572;
    *(uint64_t*)0x7fff001fedd8 = v13261;

    // 0x140a0d204: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t573;
    *(uint8_t*)0x7fff001fed7e = t574;
    *(uint8_t*)0x7fff001fed7d = t575;
    *(uint8_t*)0x7fff001fed7c = t576;
    *(uint8_t*)0x7fff001fed7b = t577;
    *(uint8_t*)0x7fff001fed7a = t578;
    *(uint8_t*)0x7fff001fed79 = t579;
    *(uint64_t*)0x7fff001fed78 = v13286;

    // 0x140a0d2ca: mov esi, r15d
    *(bytes<0>*)<sym> = t580;

    // 0x140a0d34b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t581;
    *(uint8_t*)0x7fff001fed86 = t582;
    *(uint8_t*)0x7fff001fed85 = t583;
    *(uint8_t*)0x7fff001fed84 = t584;
    *(uint8_t*)0x7fff001fed83 = t585;
    *(uint8_t*)0x7fff001fed82 = t586;
    *(uint8_t*)0x7fff001fed81 = t587;
    *(uint64_t*)0x7fff001fed80 = v13642;

    // 0x140a0d36a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t588;
    *(uint8_t*)0x7fff001fed76 = t589;
    *(uint8_t*)0x7fff001fed75 = t590;
    *(uint8_t*)0x7fff001fed74 = t591;
    *(uint8_t*)0x7fff001fed73 = t592;
    *(uint8_t*)0x7fff001fed72 = t593;
    *(uint8_t*)0x7fff001fed71 = t594;
    *(uint64_t*)0x7fff001fed70 = v13677;

    // 0x140a0d389: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t595;
    *(uint8_t*)0x7fff001fed6e = t596;
    *(uint8_t*)0x7fff001fed6d = t597;
    *(uint8_t*)0x7fff001fed6c = t598;
    *(uint8_t*)0x7fff001fed6b = t599;
    *(uint8_t*)0x7fff001fed6a = t600;
    *(uint8_t*)0x7fff001fed69 = t601;
    *(uint64_t*)0x7fff001fed68 = v13712;

    // 0x140a0d3a4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t602;
    *(uint8_t*)0x7fff001fedce = t603;
    *(uint8_t*)0x7fff001fedcd = t604;
    *(uint8_t*)0x7fff001fedcc = t605;
    *(uint8_t*)0x7fff001fedcb = t606;
    *(uint8_t*)0x7fff001fedca = t607;
    *(uint8_t*)0x7fff001fedc9 = t608;
    *(uint64_t*)0x7fff001fedc8 = v13747;

    // 0x140a0d459: and ecx, 0x3d474a3a
    *(bytes<0>*)<sym> = t609;

    // 0x140a0d464: cmp r13, rdx
    *(bytes<0>*)<sym> = t610;

    // 0x140a0d46a: or ecx, ebx
    *(bytes<0>*)<sym> = t611;

    // 0x140a0d46c: cmp rdx, r9
    *(bytes<0>*)<sym> = t612;

    // 0x140a0d47d: mov qword ptr [rdx], rbx
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0x83;
    *(uint8_t*)0x7fff001fee45 = 0xc5;
    *(uint8_t*)0x7fff001fee44 = 0x79;
    *(uint8_t*)0x7fff001fee43 = 0x7;
    *(uint8_t*)0x7fff001fee42 = 0x24;
    *(uint8_t*)0x7fff001fee41 = 0x48;
    *(uint64_t*)0x7fff001fee40 = v13967;

    // 0x140a0d484: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t613;
    *(uint8_t*)0x7fff001fee4e = t614;
    *(uint8_t*)0x7fff001fee4d = t615;
    *(uint8_t*)0x7fff001fee4c = t616;
    *(uint8_t*)0x7fff001fee4b = t617;
    *(uint8_t*)0x7fff001fee4a = t618;
    *(uint8_t*)0x7fff001fee49 = t619;
    *(uint64_t*)0x7fff001fee48 = v13980;

    // 0x140a0d488: mov qword ptr [rdx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t620;
    *(uint8_t*)0x7fff001fee76 = t621;
    *(uint8_t*)0x7fff001fee75 = t622;
    *(uint8_t*)0x7fff001fee74 = t623;
    *(uint8_t*)0x7fff001fee73 = t624;
    *(uint8_t*)0x7fff001fee72 = t625;
    *(uint8_t*)0x7fff001fee71 = t626;
    *(uint64_t*)0x7fff001fee70 = v13024;

    // 0x140a0d490: mov qword ptr [rdx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v14004;

    // 0x140a0d49b: mov qword ptr [rdx + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t627;
    *(uint8_t*)0x7fff001fee96 = t628;
    *(uint8_t*)0x7fff001fee95 = t629;
    *(uint8_t*)0x7fff001fee94 = t630;
    *(uint8_t*)0x7fff001fee93 = t631;
    *(uint8_t*)0x7fff001fee92 = t632;
    *(uint8_t*)0x7fff001fee91 = t633;
    *(uint64_t*)0x7fff001fee90 = v14017;

    // 0x140a0d4a3: mov qword ptr [rdx + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t634;
    *(uint8_t*)0x7fff001feece = t635;
    *(uint8_t*)0x7fff001feecd = t636;
    *(uint8_t*)0x7fff001feecc = t637;
    *(uint8_t*)0x7fff001feecb = t638;
    *(uint8_t*)0x7fff001feeca = t639;
    *(uint8_t*)0x7fff001feec9 = t640;
    *(uint64_t*)0x7fff001feec8 = v14030;

    // 0x140a0d4aa: mov qword ptr [rdx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t641;
    *(uint8_t*)0x7fff001fef2e = t642;
    *(uint8_t*)0x7fff001fef2d = t643;
    *(uint8_t*)0x7fff001fef2c = t644;
    *(uint8_t*)0x7fff001fef2b = t645;
    *(uint8_t*)0x7fff001fef2a = t646;
    *(uint8_t*)0x7fff001fef29 = t647;
    *(uint64_t*)0x7fff001fef28 = v13485;

    // 0x140a0d4b1: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t648;
    *(uint8_t*)0x7fff001fef36 = t649;
    *(uint8_t*)0x7fff001fef35 = t650;
    *(uint8_t*)0x7fff001fef34 = t651;
    *(uint8_t*)0x7fff001fef33 = t652;
    *(uint8_t*)0x7fff001fef32 = t653;
    *(uint8_t*)0x7fff001fef31 = t654;
    *(uint64_t*)0x7fff001fef30 = v13550;

    // 0x140a0d4bf: mov qword ptr [rdx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t655;
    *(uint8_t*)0x7fff001fef3e = t656;
    *(uint8_t*)0x7fff001fef3d = t657;
    *(uint8_t*)0x7fff001fef3c = t658;
    *(uint8_t*)0x7fff001fef3b = t659;
    *(uint8_t*)0x7fff001fef3a = t660;
    *(uint8_t*)0x7fff001fef39 = t661;
    *(uint64_t*)0x7fff001fef38 = v14065;

    // 0x140a0d4cd: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t662;
    *(uint8_t*)0x7fff001fef66 = t663;
    *(uint8_t*)0x7fff001fef65 = t664;
    *(uint8_t*)0x7fff001fef64 = t665;
    *(uint8_t*)0x7fff001fef63 = t666;
    *(uint8_t*)0x7fff001fef62 = t667;
    *(uint8_t*)0x7fff001fef61 = t668;
    *(uint64_t*)0x7fff001fef60 = v14078;

    // 0x140a0d4db: mov qword ptr [rdx + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t669;
    *(uint8_t*)0x7fff001fef96 = t670;
    *(uint8_t*)0x7fff001fef95 = t671;
    *(uint8_t*)0x7fff001fef94 = t672;
    *(uint8_t*)0x7fff001fef93 = t673;
    *(uint8_t*)0x7fff001fef92 = t674;
    *(uint8_t*)0x7fff001fef91 = t675;
    *(uint64_t*)0x7fff001fef90 = v14091;

    // 0x140a0d4e6: mov qword ptr [rdx + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t676;
    *(uint8_t*)0x7fff001fef9e = t677;
    *(uint8_t*)0x7fff001fef9d = t678;
    *(uint8_t*)0x7fff001fef9c = t679;
    *(uint8_t*)0x7fff001fef9b = t680;
    *(uint8_t*)0x7fff001fef9a = t681;
    *(uint8_t*)0x7fff001fef99 = t682;
    *(uint64_t*)0x7fff001fef98 = v14104;

    // 0x140a0d4f0: adc eax, 0
    *(bytes<0>*)<sym> = t683;

    // 0x140a0d4f3: sub eax, ecx
    *(bytes<0>*)<sym> = t684;

    // 0x140a0d4f5: add eax, 0x1ea3a51d
    *(bytes<0>*)<sym> = t685;

    // 0x140a0d544: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v14260;

    // 0x140a0d5cd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v14399;

    // 0x140a0d5f0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14429;

    // 0x140a0d634: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14494;

    // 0x1403e4ac4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x4a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e4ac9;

    // 0x1403e4ad1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x4a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e4ad5;

    // 0x1400d1baa: push r15
    *(uint8_t*)0x7fff001feff7 = t693;
    *(uint8_t*)0x7fff001feff6 = t694;
    *(uint8_t*)0x7fff001feff5 = t695;
    *(uint8_t*)0x7fff001feff4 = t696;
    *(uint8_t*)0x7fff001feff3 = t697;
    *(uint8_t*)0x7fff001feff2 = t698;
    *(uint8_t*)0x7fff001feff1 = t699;
    *(uint64_t*)0x7fff001feff0 = v14721;

    // 0x1400d1bac: push r14
    *(uint8_t*)0x7fff001fefef = t700;
    *(uint8_t*)0x7fff001fefee = t701;
    *(uint8_t*)0x7fff001fefed = t702;
    *(uint8_t*)0x7fff001fefec = t703;
    *(uint8_t*)0x7fff001fefeb = t704;
    *(uint8_t*)0x7fff001fefea = t705;
    *(uint8_t*)0x7fff001fefe9 = t706;
    *(uint64_t*)0x7fff001fefe8 = v14697;

    // 0x1400d1bae: push r13
    *(uint8_t*)0x7fff001fefe7 = t707;
    *(uint8_t*)0x7fff001fefe6 = t708;
    *(uint8_t*)0x7fff001fefe5 = t709;
    *(uint8_t*)0x7fff001fefe4 = t710;
    *(uint8_t*)0x7fff001fefe3 = t711;
    *(uint8_t*)0x7fff001fefe2 = t712;
    *(uint8_t*)0x7fff001fefe1 = t713;
    *(uint64_t*)0x7fff001fefe0 = v14719;

    // 0x1400d1bb0: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v14695;

    // 0x1400d1bb2: push rsi
    *(uint8_t*)0x7fff001fefd7 = t714;
    *(uint8_t*)0x7fff001fefd6 = t715;
    *(uint8_t*)0x7fff001fefd5 = t716;
    *(uint8_t*)0x7fff001fefd4 = t717;
    *(uint8_t*)0x7fff001fefd3 = t718;
    *(uint8_t*)0x7fff001fefd2 = t719;
    *(uint8_t*)0x7fff001fefd1 = t720;
    *(uint64_t*)0x7fff001fefd0 = v14705;

    // 0x1400d1bb3: push rdi
    *(uint8_t*)0x7fff001fefcf = t721;
    *(uint8_t*)0x7fff001fefce = t722;
    *(uint8_t*)0x7fff001fefcd = t723;
    *(uint8_t*)0x7fff001fefcc = t724;
    *(uint8_t*)0x7fff001fefcb = t725;
    *(uint8_t*)0x7fff001fefca = t726;
    *(uint8_t*)0x7fff001fefc9 = t727;
    *(uint64_t*)0x7fff001fefc8 = v14737;

    // 0x1400d1bb4: push rbp
    *(uint8_t*)0x7fff001fefc7 = t728;
    *(uint8_t*)0x7fff001fefc6 = t729;
    *(uint8_t*)0x7fff001fefc5 = t730;
    *(uint8_t*)0x7fff001fefc4 = t731;
    *(uint8_t*)0x7fff001fefc3 = t732;
    *(uint8_t*)0x7fff001fefc2 = t733;
    *(uint8_t*)0x7fff001fefc1 = t734;
    *(uint64_t*)0x7fff001fefc0 = v14727;

    // 0x1400d1bb5: push rbx
    *(uint8_t*)0x7fff001fefbf = t735;
    *(uint8_t*)0x7fff001fefbe = t736;
    *(uint8_t*)0x7fff001fefbd = t737;
    *(uint8_t*)0x7fff001fefbc = t738;
    *(uint8_t*)0x7fff001fefbb = t739;
    *(uint8_t*)0x7fff001fefba = t740;
    *(uint8_t*)0x7fff001fefb9 = t741;
    *(uint64_t*)0x7fff001fefb8 = v14735;

    // 0x1400d1c08: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400d1c9c: call rax
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0xd;
    *(uint8_t*)0x7fff001fef59 = 0x1c;
    *(uint64_t*)0x7fff001fef58 = 0x1400d1c9e;

    // 0x6f94ed83b95b51fe: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t742;
    *(uint8_t*)0x6f94ed83b95b51fe = t742;

    // 0x6f94ed83b95b5200: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t743;
    *(uint8_t*)0x6f94ed83b95b51fe = t743;

    // 0x6f94ed83b95b5202: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t744;
    *(uint8_t*)0x6f94ed83b95b51fe = t744;

    // 0x6f94ed83b95b5204: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t745;
    *(uint8_t*)0x6f94ed83b95b51fe = t745;

    // 0x6f94ed83b95b5206: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t746;
    *(uint8_t*)0x6f94ed83b95b51fe = t746;

    // 0x6f94ed83b95b5208: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t747;
    *(uint8_t*)0x6f94ed83b95b51fe = t747;

    // 0x6f94ed83b95b520a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t748;
    *(uint8_t*)0x6f94ed83b95b51fe = t748;

    // 0x6f94ed83b95b520c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t749;
    *(uint8_t*)0x6f94ed83b95b51fe = t749;

    // 0x6f94ed83b95b520e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t750;
    *(uint8_t*)0x6f94ed83b95b51fe = t750;

    // 0x6f94ed83b95b5210: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t751;
    *(uint8_t*)0x6f94ed83b95b51fe = t751;

    // 0x6f94ed83b95b5212: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t752;
    *(uint8_t*)0x6f94ed83b95b51fe = t752;

    // 0x6f94ed83b95b5214: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t753;
    *(uint8_t*)0x6f94ed83b95b51fe = t753;

    // 0x6f94ed83b95b5216: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t754;
    *(uint8_t*)0x6f94ed83b95b51fe = t754;

    // 0x6f94ed83b95b5218: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t755;
    *(uint8_t*)0x6f94ed83b95b51fe = t755;

    // 0x6f94ed83b95b521a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t756;
    *(uint8_t*)0x6f94ed83b95b51fe = t756;

    // 0x6f94ed83b95b521c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t757;
    *(uint8_t*)0x6f94ed83b95b51fe = t757;

    // 0x6f94ed83b95b521e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t758;
    *(uint8_t*)0x6f94ed83b95b51fe = t758;

    // 0x6f94ed83b95b5220: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t759;
    *(uint8_t*)0x6f94ed83b95b51fe = t759;

    // 0x6f94ed83b95b5222: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t760;
    *(uint8_t*)0x6f94ed83b95b51fe = t760;

    // 0x6f94ed83b95b5224: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t761;
    *(uint8_t*)0x6f94ed83b95b51fe = t761;

    // 0x6f94ed83b95b5226: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t762;
    *(uint8_t*)0x6f94ed83b95b51fe = t762;

    // 0x6f94ed83b95b5228: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t763;
    *(uint8_t*)0x6f94ed83b95b51fe = t763;

    // 0x6f94ed83b95b522a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t764;
    *(uint8_t*)0x6f94ed83b95b51fe = t764;

    // 0x6f94ed83b95b522c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t765;
    *(uint8_t*)0x6f94ed83b95b51fe = t765;

    // 0x6f94ed83b95b522e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t766;
    *(uint8_t*)0x6f94ed83b95b51fe = t766;

    // 0x6f94ed83b95b5230: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t767;
    *(uint8_t*)0x6f94ed83b95b51fe = t767;

    // 0x6f94ed83b95b5232: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t768;
    *(uint8_t*)0x6f94ed83b95b51fe = t768;

    // 0x6f94ed83b95b5234: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t769;
    *(uint8_t*)0x6f94ed83b95b51fe = t769;

    // 0x6f94ed83b95b5236: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t770;
    *(uint8_t*)0x6f94ed83b95b51fe = t770;

    // 0x6f94ed83b95b5238: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t771;
    *(uint8_t*)0x6f94ed83b95b51fe = t771;

    // 0x6f94ed83b95b523a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t772;
    *(uint8_t*)0x6f94ed83b95b51fe = t772;

    // 0x6f94ed83b95b523c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t773;
    *(uint8_t*)0x6f94ed83b95b51fe = t773;

    // 0x6f94ed83b95b523e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t774;
    *(uint8_t*)0x6f94ed83b95b51fe = t774;

    // 0x6f94ed83b95b5240: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t775;
    *(uint8_t*)0x6f94ed83b95b51fe = t775;

    // 0x6f94ed83b95b5242: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t776;
    *(uint8_t*)0x6f94ed83b95b51fe = t776;

    // 0x6f94ed83b95b5244: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t777;
    *(uint8_t*)0x6f94ed83b95b51fe = t777;

    // 0x6f94ed83b95b5246: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t778;
    *(uint8_t*)0x6f94ed83b95b51fe = t778;

    // 0x6f94ed83b95b5248: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t779;
    *(uint8_t*)0x6f94ed83b95b51fe = t779;

    // 0x6f94ed83b95b524a: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t780;
    *(uint8_t*)0x6f94ed83b95b51fe = t780;

    // 0x6f94ed83b95b524c: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t781;
    *(uint8_t*)0x6f94ed83b95b51fe = t781;

    // 0x6f94ed83b95b524e: add byte ptr [rax], al
    *(uint8_t*)0x6f94ed83b95b51fe = t782;
    *(uint8_t*)0x6f94ed83b95b51fe = t782;
```
